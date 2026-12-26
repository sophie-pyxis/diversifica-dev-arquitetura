"""Gera as páginas do curso a partir de conteudo/. Nenhum HTML de aula é escrito à mão.

Uso: python ferramentas/gerar.py            gera tudo
     python ferramentas/gerar.py --conferir falha se alguma página estiver desatualizada
"""

from __future__ import annotations

import html
import io
import json
import keyword
import re
import sys
import tokenize
import tomllib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import mapa
from executar import executar

RAIZ = mapa.RAIZ
SECOES = [
    ("ideia", "A ideia"),
    ("imagine", "Imagine"),
    ("preveja", "Preveja"),
    ("rodar", "Veja rodar"),
    ("linhas", "Linha a linha"),
    ("quebre", "Quebre de propósito"),
    ("agora", "Agora você"),
    ("lembrar", "Para lembrar"),
    ("fontes", "Fontes"),
]
TIPOS_DE_FONTE = {
    "cientifica": "Artigo científico",
    "tese": "Tese ou dissertação",
    "norma": "Norma ou lei",
    "oficial": "Documentação oficial",
    "tecnica": "Artigo ou livro técnico",
    "autora": "Artigo da Sophie",
}


def e(texto: object) -> str:
    return html.escape(str(texto), quote=True)


def rico(texto: str) -> str:
    """Parágrafos com `código`, **negrito** e [link](url). Nada além disso."""
    saida = []
    for bloco in re.split(r"\n\s*\n", texto.strip()):
        t = e(" ".join(bloco.split()))
        t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
        t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
        t = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', t)
        saida.append(f"<p>{t}</p>")
    return "".join(saida)


def linha_rica(texto: str) -> str:
    return rico(texto).removeprefix("<p>").removesuffix("</p>")


PALAVRAS = {
    "sql": r"\b(?:select|from|where|group|by|order|having|join|left|right|full|inner|outer|cross|on|using|as|and|or|not|in|is|null|case|when|then|else|end|with|insert|into|values|update|set|delete|create|table|view|index|primary|key|foreign|references|unique|check|default|over|partition|rows|between|limit|distinct|union|all|exists|begin|commit|rollback|explain|desc|asc|if|qualify)\b",
    "js": r"\b(?:const|let|var|function|return|if|else|for|of|in|while|new|class|extends|import|export|from|async|await|try|catch|finally|throw|switch|case|break|continue|typeof|null|undefined|true|false|this)\b",
    "shell": r"\b(?:cd|mkdir|ls|cat|echo|rm|cp|mv|git|python|pip|if|then|fi|for|do|done|export|grep|touch|pwd)\b",
}
COMENTARIO = {"sql": r"--.*", "js": r"//.*", "shell": r"(?:^|(?<=\s))#.*"}


def colorir_outra(codigo: str, linguagem: str) -> list[str]:
    """Cores para o que não é Python. O texto nunca muda, só ganha destaque."""
    if linguagem == "html":
        padrao = re.compile(r"(?P<c><!--.*?-->)|(?P<s>\"[^\"]*\")|(?P<k></?[a-zA-Z][\w-]*|/?>)")
    else:
        aspas = r"'[^']*'" if linguagem == "sql" else r"\"[^\"]*\"|'[^']*'|`[^`]*`"
        padrao = re.compile(
            f"(?P<c>{COMENTARIO[linguagem]})|(?P<s>{aspas})|(?P<k>{PALAVRAS[linguagem]})|(?P<n>\\b\\d[\\d._]*\\b)",
            re.I if linguagem == "sql" else 0,
        )
    prontas = []
    for linha in codigo.rstrip("\n").split("\n"):
        texto, fim = "", 0
        for m in padrao.finditer(linha):
            texto += e(linha[fim : m.start()]) + f'<span class="{m.lastgroup}">{e(m[0])}</span>'
            fim = m.end()
        prontas.append(texto + e(linha[fim:]))
    return prontas


def colorir(codigo: str, linguagem: str = "python") -> list[str]:
    """Uma string HTML por linha. Código que não compila volta sem cor."""
    if linguagem != "python":
        return colorir_outra(codigo, linguagem)
    linhas = codigo.rstrip("\n").split("\n")
    marcas: list[list[tuple[int, int, str]]] = [[] for _ in linhas]
    try:
        for t in tokenize.generate_tokens(io.StringIO(codigo).readline):
            nome = tokenize.tok_name[t.type]
            classe = {"NUMBER": "n", "COMMENT": "c"}.get(nome)
            if nome == "STRING" or nome.startswith("FSTRING"):
                classe = "s"
            if t.type == tokenize.NAME and keyword.iskeyword(t.string):
                classe = "k"
            if classe and t.start[0] == t.end[0] and t.start[1] < t.end[1]:
                marcas[t.start[0] - 1].append((t.start[1], t.end[1], classe))
    except (tokenize.TokenError, SyntaxError, IndexError):
        marcas = [[] for _ in linhas]
    prontas = []
    for linha, pedacos in zip(linhas, marcas, strict=True):
        texto, fim = "", 0
        for a, b, classe in pedacos:
            texto += e(linha[fim:a]) + f'<span class="{classe}">{e(linha[a:b])}</span>'
            fim = b
        prontas.append(texto + e(linha[fim:]))
    return prontas


def bloco_codigo(
    codigo: str, rotulo: str = "Código", par: str = "", linguagem: str = "python"
) -> str:
    itens = "".join(
        f'<li data-linha="{i}"{f" data-par={par}" if par else ""}><code>{t or " "}</code></li>'
        for i, t in enumerate(colorir(codigo, linguagem), 1)
    )
    return f'<ol class="codigo" aria-label="{e(rotulo)}" tabindex="0">{itens}</ol>'


def terminal(texto: str, rotulo: str = "Tela") -> str:
    return (
        f'<div class="tela"><span class="rotulo">{e(rotulo)}</span>'
        f'<pre tabindex="0">{e(texto) or " "}</pre></div>'
    )


def esconder(botao: str, corpo: str) -> str:
    return f'<details class="esconde"><summary>{linha_rica(botao)}</summary><div>{corpo}</div></details>'


def navegador(codigo: str, rotulo: str = "Navegador", altura: int = 220) -> str:
    """A página da aula rodando de verdade, sem acesso ao site nem à internet."""
    base = (
        '<!doctype html><html lang="pt-BR"><meta http-equiv="Content-Security-Policy" content="default-src '
        "'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:\">"
        "<style>:root{color-scheme:dark}body{font:16px system-ui;margin:14px}</style>"
    )
    return (
        f'<div class="navegador"><span class="rotulo">{e(rotulo)}</span><iframe sandbox="allow-scripts" '
        f'loading="lazy" title="{e(rotulo)}" height="{altura}" srcdoc="{e(base + codigo)}"></iframe></div>'
    )


def resultado(aula: dict, codigo: str, rodada: dict, rotulo: str = "Tela") -> str:
    if aula["linguagem"] == "html":
        return navegador(codigo, "Navegador", aula.get("altura", 220))
    return terminal(rodada["erro"]["texto"] if rodada["erro"] else rodada["saida"], rotulo)


def visual(aula: dict, v: dict) -> str:
    nome = f"{aula['chave']}-{v['id']}"
    if "imagem" in v:
        arte = f'<img src="../assets/{e(v["imagem"])}" alt="{e(v["alt"])}" loading="lazy">'
    elif "svg" in v:
        arte = v["svg"].strip().replace("<svg ", f'<svg role="img" aria-label="{e(v["alt"])}" ', 1)
    else:
        arte = (RAIZ / "assets" / "diagramas" / f"{nome}.svg").read_text(encoding="utf-8")
    titulo = f"<strong>{linha_rica(v['titulo'])}</strong>" if v.get("titulo") else ""
    credito = f'<span class="credito">{linha_rica(v["credito"])}</span>' if v.get("credito") else ""
    return (
        f'<figure class="visual" id="v-{e(v["id"])}">'
        f'<div class="arte" tabindex="0" role="group" aria-label="{e(v["alt"])}">{arte}</div>'
        f'<figcaption>{titulo}<span class="como">{linha_rica(v["como"])}</span>{credito}</figcaption></figure>'
    )


def carregar_aula(caminho: Path) -> dict:
    aula = tomllib.loads(caminho.read_text(encoding="utf-8"))
    aula["chave"] = caminho.stem
    lingua = aula.setdefault("linguagem", "python")
    preparo = aula.get("preparo", "")
    partes = {
        "_rodada": aula["preveja"]["codigo"],
        "_quebra": aula["quebre"]["codigo"],
        "_conserto": aula["quebre"]["conserto"],
        "_solucao": aula["agora"]["solucao"],
    }
    for nome, codigo in partes.items():
        aula[nome] = executar(codigo, lingua, preparo)
    return aula


def secao_rodar(aula: dict, figuras: str) -> str:
    codigo, lingua = aula["preveja"]["codigo"], aula["linguagem"]
    if not aula["_rodada"]["passos"]:
        return (
            rico(aula["rodar"]["intro"])
            + figuras
            + f'<div class="duas"><div>{bloco_codigo(codigo, "Código executado", "", lingua)}</div>'
            + f"<div>{resultado(aula, codigo, aula['_rodada'])}</div></div>"
        )
    dados = json.dumps(aula["_rodada"]["passos"], ensure_ascii=False).replace("</", "<\\/")
    arquivos = any("arquivos" in p for p in aula["_rodada"]["passos"])
    disco = (
        '<div class="disco"><span class="rotulo">Disco</span><ul></ul></div>' if arquivos else ""
    )
    return f"""{rico(aula["rodar"]["intro"])}{figuras}
<div class="palco" data-palco>
<div class="controles" role="group" aria-label="Controles da execução">
<button type="button" data-acao="anterior">◀ Anterior</button>
<button type="button" data-acao="tocar" class="principal">▶ Tocar</button>
<button type="button" data-acao="proximo">Próximo ▶</button>
<input type="range" min="0" value="0" aria-label="Passo da execução"><output>passo 0</output></div>
<div class="duas"><div>{bloco_codigo(codigo, "Código em execução", "", lingua)}</div>
<div class="lado"><div class="memoria"><span class="rotulo">{"Tabelas" if lingua == "sql" else "Memória"}</span><dl></dl></div>{disco}
<div class="tela"><span class="rotulo">Tela</span><pre tabindex="0"> </pre></div></div></div>
<p class="agora" aria-live="polite"></p>
<script type="application/json">{dados}</script></div>"""


def pagina_aula(
    aula: dict, ficha: mapa.Aula, vizinhas: tuple, prontas: dict, nivel: mapa.Nivel
) -> str:
    por_secao: dict[str, str] = {}
    for v in aula.get("visuais", []):
        por_secao[v["secao"]] = por_secao.get(v["secao"], "") + visual(aula, v)
    fig = lambda s: por_secao.get(s, "")  # noqa: E731

    explica = "".join(
        f'<li data-linha="{x["n"]}" tabindex="0"><span class="num">{x["n"]}</span>'
        f"<div><strong>{linha_rica(x['faz'])}</strong><p>{linha_rica(x['porque'])}</p></div></li>"
        for x in aula["linhas"]
    )
    q, a = aula["quebre"], aula["agora"]
    lingua, codigo = aula["linguagem"], aula["preveja"]["codigo"]
    quem = {"python": "Python", "sql": "banco", "js": "JavaScript", "shell": "terminal"}.get(lingua)
    visto = resultado(
        aula,
        q["codigo"],
        aula["_quebra"],
        f"Mensagem do {quem}" if aula["_quebra"]["erro"] else "Tela",
    )
    dados = (
        esconder("Ver os dados usados", bloco_codigo(aula["preparo"], "Preparação", "", lingua))
        if aula.get("preparo")
        else ""
    )
    bloco = lambda c, r="Código", par="": bloco_codigo(c, r, par, lingua)  # noqa: E731
    corpo = {
        "ideia": f'<div class="lema">{rico(aula["ideia"])}</div>' + fig("ideia"),
        "imagine": rico(aula["imagine"]) + fig("imagine"),
        "preveja": rico(aula["preveja"].get("intro", "Leia o código e responda antes de clicar."))
        + dados + bloco(codigo)
        + f'<div class="pergunta">{rico(aula["preveja"]["pergunta"])}</div>'
        + fig("preveja")
        + esconder("Ver a resposta", resultado(aula, codigo, aula["_rodada"]) + rico(aula["preveja"]["resposta"])),
        "rodar": secao_rodar(aula, fig("rodar")),
        "linhas": f'<div class="duas pares">{bloco(codigo, "Código", "1")}'
        f'<ol class="explica">{explica}</ol></div>' + fig("linhas"),
        "quebre": rico(q["intro"]) + bloco(q["codigo"], "Código com erro") + visto
        + fig("quebre") + "<h3>Como ler</h3>" + rico(q["ler"]) + "<h3>Como consertar</h3>"
        + bloco(q["conserto"], "Código consertado") + resultado(aula, q["conserto"], aula["_conserto"])
        + rico(q["porque"]),
        "agora": rico(a["pedido"]) + fig("agora") + esconder("Ver uma dica", rico(a["dica"]))
        + esconder(
            "Ver uma solução",
            bloco(a["solucao"], "Solução") + resultado(aula, a["solucao"], aula["_solucao"]) + rico(a["explica"]),
        ),
        "lembrar": f'<div class="lema">{rico(aula["lembrar"]["resumo"])}</div>' + fig("lembrar")
        + "".join(esconder(p["p"], rico(p["r"])) for p in aula["lembrar"]["perguntas"]),
        "fontes": "<ul class='fontes'>" + "".join(
            f'<li><span class="rotulo">{TIPOS_DE_FONTE[f["tipo"]]}</span>'
            f'<a href="{e(f["url"])}">{e(f["texto"])}</a><small>{linha_rica(f["apoia"])} '
            f'Conferida em {e(aula["conferido"])}.</small></li>' for f in aula["fontes"]
        )
        + (
            f'<li><span class="rotulo">Material de base</span>Manual da autora, '
            f"{'seção' if len(ficha.secoes) == 1 else 'seções'} {e(', '.join(ficha.secoes))}.</li>"
            if ficha.secoes else ""
        ) + "</ul>",
    }  # fmt: skip
    if aula.get("lab"):
        corpo["agora"] = laboratorio(aula) + corpo["agora"]
    if caso := aula.get("arquitetura"):
        linhas = "".join(
            f'<tr{" class=escolhida" if o.get("escolhida") else ""}><th scope="row">{e(o["nome"])}</th>'
            f"<td>{linha_rica(o['ganha'])}</td><td>{linha_rica(o['custa'])}</td>"
            f"<td>{linha_rica(o['motivo'])}</td></tr>"
            for o in caso["opcoes"]
        )
        corpo["linhas"] += (
            f"<h3>A decisão e as opções recusadas</h3>{rico(caso['decisao'])}"
            '<div class="rola" tabindex="0" role="region" aria-label="Opções comparadas"><table><thead><tr>'
            '<th scope="col">Opção</th><th scope="col">Ganha</th><th scope="col">Custa</th>'
            f'<th scope="col">Por quê</th></tr></thead><tbody>{linhas}</tbody></table></div>'
            f"<h3>Quando esta decisão deixa de valer</h3>{rico(caso['validade'])}"
        )
    secoes = "".join(
        f'<section id="{i}" class="passo s-{i}"><h2><span class="ordem" aria-hidden="true">{n}</span>{t}</h2>{corpo[i]}</section>'
        for n, (i, t) in enumerate(SECOES, 1)
    )
    pre = ", ".join(
        f'<a href="{prontas[p].arquivo}">{e(prontas[p].titulo)}</a>'
        if p in prontas
        else e(TODAS[p].titulo)
        for p in ficha.pre
    )
    ant, prox = vizinhas
    seta = lambda x, r, c: (  # noqa: E731
        f'<a class="{c}" href="{x.arquivo}"><small>{r}</small>{e(x.titulo)}</a>'
        if x
        else "<span></span>"
    )
    menu = "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in SECOES)
    navegar = f'<nav class="vizinhas" aria-label="Aulas vizinhas">{seta(ant, "Anterior", "a")}{seta(prox, "Próxima", "p")}</nav>'
    miolo = f"""<div class="aula" data-aula="{ficha.chave}">
<header class="abre"><p class="trilho"><a href="../index.html#n{nivel.numero}">Nível {nivel.numero}: {e(nivel.titulo)}</a></p>
<h1>{e(ficha.titulo)}</h1><p class="objetivo">{e(ficha.objetivo)}.</p>
<p class="meta">Aula {ficha.numero} · cerca de {aula["minutos"]} minutos{f" · antes desta: {pre}" if pre else ""}</p></header>
<div class="capa">{heroi(nivel.numero)}</div>
<nav class="indice" aria-label="Partes da aula"><ol>{menu}</ol></nav>
{secoes}
<div class="fecha"><button type="button" class="principal" data-concluir>Marcar como concluída</button></div>
{navegar}</div>"""
    return casca(ficha.titulo, ficha.objetivo, miolo, "../")


def laboratorio(aula: dict) -> str:
    lab = aula["lab"]
    pasta = f"labs/{lab['pasta']}"
    pacotes = (RAIZ / pasta / "requirements.txt").read_text(encoding="utf-8").strip().splitlines()
    if lab_codigo(aula) != (RAIZ / pasta / lab["arquivo"]).read_text(encoding="utf-8"):
        raise ValueError(f"{pasta}: o arquivo do laboratório difere do código da aula")
    instalar = "python -m pip install " + " ".join(f'"{p}"' for p in pacotes)
    unix = f"python3 -m venv .venv\nsource .venv/bin/activate\n{instalar}\npython {lab['arquivo']}"
    win = f"py -m venv .venv\n.venv\\Scripts\\activate\n{instalar}\npython {lab['arquivo']}"
    return (
        "<h3>Rode no seu computador</h3>"
        + rico(
            f"Crie uma pasta vazia e salve nela o código da parte Preveja, com o nome `{lab['arquivo']}`. "
            f"Ele também está em `{pasta}`. Abra o terminal nessa pasta e rode os comandos do seu sistema. "
            "Não precisa de conta, cartão nem senha."
        )
        + terminal(unix, "macOS ou Linux") + terminal(win, "Windows, no Prompt de Comando")
        + rico("Para começar de novo, apague a pasta `lago` antes de rodar outra vez.")
        + "<h3>O que este laboratório não mostra</h3>" + rico(lab["nao_reproduz"])
        + "<h3>Desafio</h3>"
    )  # fmt: skip


def lab_codigo(aula: dict) -> str:
    return aula["preveja"]["codigo"]


def heroi(nivel: int) -> str:
    caminho = RAIZ / "assets" / "img" / f"nivel-{nivel:02d}.svg"
    return caminho.read_text(encoding="utf-8") if caminho.exists() else ""


def casca(titulo: str, descricao: str, miolo: str, raiz: str) -> str:
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)} | Do primeiro print à arquitetura</title>
<meta name="description" content="{e(descricao)}">
<meta name="color-scheme" content="dark">
<link rel="icon" href="{raiz}assets/img/icone.svg" type="image/svg+xml">
<link rel="stylesheet" href="{raiz}assets/css/curso.css">
</head>
<body>
<a class="pular" href="#conteudo">Ir para o conteúdo</a>
<header class="topo"><a class="marca" href="{raiz}index.html">Do primeiro print à arquitetura</a>
<nav aria-label="Curso"><a href="{raiz}index.html">Trilha</a><a href="{raiz}docs/curriculo.html">Mapa</a>
<button type="button" data-movimento aria-pressed="false">Pausar movimento</button></nav></header>
<main id="conteudo">
{miolo}
</main>
<footer><p>Escrito por Sophie Pyxis, com colaboração de <a href="https://github.com/DuMilo">DuMilo</a> no material original. Licença MIT.</p></footer>
<script src="{raiz}assets/js/curso.js"></script>
</body>
</html>
"""


def pagina_trilha(niveis: list[mapa.Nivel], prontas: dict) -> str:
    blocos = []
    for n in niveis:
        itens, bloco = [], None
        for a in n.aulas:
            if a.bloco != bloco:
                bloco = a.bloco
                itens.append(f'<li class="bloco">{e(bloco)}</li>')
            texto = f'<span class="num">{a.numero}</span>{e(a.titulo)}'
            busca = e(f"{a.titulo} {a.objetivo} {a.bloco}".lower())
            if a.chave in prontas:
                itens.append(
                    f'<li class="pronta" data-aula="{a.chave}" data-busca="{busca}"><a href="aulas/{a.arquivo}">{texto}</a></li>'
                )
            else:
                itens.append(
                    f'<li data-busca="{busca}"><span>{texto}<em>em produção</em></span></li>'
                )
        feitas = sum(a.chave in prontas for a in n.aulas)
        blocos.append(
            f'<details class="nivel" id="n{n.numero}"{" open" if feitas else ""}><summary><span class="ordem">{n.numero}</span>'
            f"<span><strong>{e(n.titulo)}</strong><small>{e(n.promessa)}</small></span>"
            f'<span class="conta">{feitas} de {len(n.aulas)} prontas</span></summary><ul class="aulas">{"".join(itens)}</ul></details>'
        )
    total = sum(len(n.aulas) for n in niveis)
    miolo = f"""<header class="abre"><h1>Do primeiro print à arquitetura</h1>
<p class="objetivo">Um curso gratuito em português, para quem nunca programou, até a defesa de uma arquitetura corporativa.</p>
<p class="meta">{len(prontas)} de {total} aulas prontas. As outras aparecem como "em produção".</p></header>
<div class="capa">{(RAIZ / "assets/img/trilha.svg").read_text(encoding="utf-8")}</div>
<div class="busca"><label for="busca">Buscar uma aula</label>
<input id="busca" type="search" placeholder="por exemplo: laço, tabela, custo" autocomplete="off">
<p class="achados" aria-live="polite"></p><p class="progresso" data-total="{len(prontas)}"></p></div>
{"".join(blocos)}"""
    return casca(
        "Trilha", "Curso gratuito em português, do primeiro print à arquitetura.", miolo, ""
    )


def pagina_mapa(niveis: list[mapa.Nivel], prontas: dict) -> str:
    man, arts = mapa.manual(), mapa.artigos()
    titulos = man["capitulos"]
    cob_secoes, cob_blocos = mapa.cobertura(TODAS)
    total = sum(len(n.aulas) for n in niveis)
    sem_manual = sum(not a.secoes for n in niveis for a in n.aulas)
    resumo = "".join(
        f'<tr><td><a href="#m{n.numero}">{n.numero}. {e(n.titulo)}</a></td><td>{len(n.aulas)}</td></tr>'
        for n in niveis
    )
    partes = []
    for n in niveis:
        linhas = ""
        for a in n.aulas:
            nome = (
                f'<a href="../aulas/{a.arquivo}">{e(a.titulo)}</a>'
                if a.chave in prontas
                else e(a.titulo)
            )
            pre = ", ".join(str(TODAS[p].numero) for p in a.pre) or "nenhum"
            cap = ", ".join(a.secoes) or "—"
            dev = (
                ", ".join(
                    f'<a href="{e(arts[i]["url"])}">{e(arts[i]["titulo"])}</a>' for i in a.artigos
                )
                or "—"
            )
            linhas += f"<tr><td>{a.numero}</td><th scope=row>{nome}</th><td>{e(a.objetivo)}</td><td>{pre}</td><td>{cap}</td><td>{dev}</td></tr>"
        partes.append(
            f'<h2 id="m{n.numero}">{n.numero}. {e(n.titulo)}</h2><p>{e(n.promessa)}</p>'
            '<div class="rola" tabindex="0" role="region" aria-label="Aulas do nível"><table><thead><tr><th>Nº</th><th>Aula</th>'
            "<th>Objetivo</th><th>Antes desta</th><th>Manual</th><th>Artigo no DEV</th></tr></thead>"
            f"<tbody>{linhas}</tbody></table></div>"
        )
    usos: dict[str, set[int]] = {}
    for secao, chaves in cob_secoes.items():
        usos.setdefault(secao.rsplit(".", 1)[0], set()).update(TODAS[c].numero for c in chaves)
    cobre = "".join(
        f"<tr><td>{c}</td><th scope=row>{e(d['titulo'])}</th><td>{d['secoes']}</td><td>{d['blocos']}</td>"
        f"<td>{', '.join(str(x) for x in sorted(usos[c]))}</td></tr>"
        for c, d in titulos.items()
    )
    secoes_ok = sum(map(bool, cob_secoes.values()))
    blocos_ok = sum(map(bool, cob_blocos.values()))
    miolo = f"""<header class="abre"><h1>O curso tem {total} aulas em {len(niveis)} níveis</h1>
<p class="objetivo">Este mapa mostra cada aula, o que vem antes dela e de onde veio o conteúdo.</p></header>
<section><h2>De onde vem o total</h2>
<p>O total foi contado aula por aula, com uma ideia em cada uma. O manual da autora tem {man["total"]} seções e {man["blocos"]} blocos.
{secoes_ok} seções e {blocos_ok} blocos têm aula no mapa. Seções densas viraram mais de uma aula e seções próximas foram unidas.</p>
<p>Outras {sem_manual} aulas não vêm do manual. São a base que ele pressupõe, como Python, ferramentas, front-end e back-end, e boas práticas de engenharia, dados, desenho e escrita.</p>
<p>Cada aula cita artigos científicos e técnicos, teses, normas ou documentação oficial. Wikipédia e fóruns não entram.</p>
<div class="rola"><table><thead><tr><th>Nível</th><th>Aulas</th></tr></thead><tbody>{resumo}</tbody></table></div></section>
<section class="mapa">{"".join(partes)}</section>
<section><h2 id="cobertura">Cobertura do manual</h2><p>Cada capítulo e as aulas que o cobrem. Uma aula planejada só conta como pronta depois de rodar nos testes.</p>
<div class="rola" tabindex="0" role="region" aria-label="Cobertura do manual"><table><thead><tr><th>Cap.</th><th>Título</th><th>Seções</th><th>Blocos</th><th>Aulas</th></tr></thead>
<tbody>{cobre}</tbody></table></div></section>"""
    return casca("Mapa do curso", "Todas as aulas, pré-requisitos e fontes.", miolo, "../")


NIVEIS = mapa.carregar()
TODAS = mapa.todas(NIVEIS)


def paginas() -> dict[Path, str]:
    arquivos = sorted((RAIZ / "conteudo" / "aulas").glob("*.toml"))
    with ThreadPoolExecutor(8) as fila:
        aulas = {a["chave"]: a for a in fila.map(carregar_aula, arquivos)}
    ordem = [f for f in TODAS.values() if f.chave in aulas]
    prontas = {f.chave: f for f in ordem}
    saida = {
        RAIZ / "index.html": pagina_trilha(NIVEIS, prontas),
        RAIZ / "docs" / "curriculo.html": pagina_mapa(NIVEIS, prontas),
    }
    for i, f in enumerate(ordem):
        viz = (ordem[i - 1] if i else None, ordem[i + 1] if i + 1 < len(ordem) else None)
        saida[RAIZ / "aulas" / f.arquivo] = pagina_aula(
            aulas[f.chave], f, viz, prontas, NIVEIS[f.nivel - 1]
        )
    return saida


def main() -> None:
    novas = paginas()
    if "--conferir" in sys.argv:
        velhas = [
            p.name for p, t in novas.items() if not p.exists() or p.read_text(encoding="utf-8") != t
        ]
        sys.exit(f"Desatualizadas: {velhas}" if velhas else 0)
    for sobra in set((RAIZ / "aulas").glob("*.html")) - set(novas):
        sobra.unlink()
    for caminho, texto in novas.items():
        caminho.parent.mkdir(exist_ok=True)
        caminho.write_text(texto, encoding="utf-8")
    print(f"{len(novas)} páginas geradas")


if __name__ == "__main__":
    main()
