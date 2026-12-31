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
from functools import cache
from pathlib import Path

import caminhos
import desenhar
import mapa
import oficio
import prancha
import pratica
import profundo
import quadros
import trilha as trilha_fatura
from executar import executar
from textos import CONTEUDO, IDIOMAS, TEXTOS

RAIZ = mapa.RAIZ
SECOES = ("ideia", "imagine", "preveja", "rodar", "linhas", "quebre", "agora", "lembrar", "fontes")
SITE = "https://sophie-pyxis.github.io/sopa-architecture-formation/"
PERFIL = "https://github.com/sophie-pyxis/"
NIVEL_DE_MARCAS = 22  # aulas que citam produtos de empresas levam a nota de marcas
TIPOS_DE_PROVA = ("tecnica", "entrevista", "bloco")
TIPOS_DE_FONTE = ("cientifica", "tese", "norma", "oficial", "tecnica", "autora")
IDIOMA = "en"


def usar(idioma: str) -> None:
    """Troca a língua dos textos fixos. A geração das páginas é uma por vez."""
    global IDIOMA
    IDIOMA = idioma


def t(chave: str, **valores: object) -> str:
    texto = TEXTOS[chave][IDIOMA]
    return texto.format(**valores) if valores else texto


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
PALAVRAS["ts"] = PALAVRAS["js"].replace(
    "|this)", "|this|type|interface|readonly|as|enum|implements|unknown|never)"
)
PALAVRAS["c"] = (
    r"\b(?:int|char|long|short|unsigned|signed|double|float|void|struct|union|enum|typedef|static|const|volatile"
    r"|return|if|else|for|while|do|switch|case|break|continue|default|sizeof|goto|include|define)\b"
)
COMENTARIO = {
    "sql": r"--.*",
    "js": r"//.*",
    "ts": r"//.*",
    "c": r"//.*|/\*.*?\*/",
    "shell": r"(?:^|(?<=\s))#.*",
}


def colorir_outra(codigo: str, linguagem: str) -> list[str]:
    """Cores para o que não é Python. O texto nunca muda, só ganha destaque."""
    if linguagem == "html":
        padrao = re.compile(r"(?P<c><!--.*?-->)|(?P<s>\"[^\"]*\")|(?P<k></?[a-zA-Z][\w-]*|/?>)")
    else:
        aspas = r"'[^']*'" if linguagem == "sql" else r"\"[^\"]*\"|'[^']*'|`[^`]*`"
        padrao = re.compile(
            f"(?P<c>{COMENTARIO.get(linguagem, COMENTARIO['shell'])})|(?P<s>{aspas})"
            f"|(?P<k>{PALAVRAS.get(linguagem, '(?!)')})|(?P<n>\\b\\d[\\d._]*\\b)",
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


def bloco_codigo(codigo: str, rotulo: str = "", par: str = "", linguagem: str = "python") -> str:
    if linguagem == "texto":
        frases = "".join(
            f'<li data-linha="{i}"{f" data-par={par}" if par else ""}>{linha_rica(x)}</li>'
            for i, x in enumerate(codigo.strip("\n").split("\n"), 1)
            if x.strip()
        )
        return f'<ol class="leitura" aria-label="{t("texto_lido")}" tabindex="0">{frases}</ol>'
    itens = "".join(
        f'<li data-linha="{i}"{f" data-par={par}" if par else ""}><code>{t or " "}</code></li>'
        for i, t in enumerate(colorir(codigo, linguagem), 1)
    )
    return f'<ol class="codigo" aria-label="{e(rotulo or t("codigo"))}" tabindex="0">{itens}</ol>'


def terminal(texto: str, rotulo: str = "") -> str:
    return (
        f'<div class="tela"><span class="rotulo">{e(rotulo or t("tela"))}</span>'
        f'<pre tabindex="0">{e(texto) or " "}</pre></div>'
    )


def esconder(botao: str, corpo: str) -> str:
    return f'<details class="esconde"><summary>{linha_rica(botao)}</summary><div>{corpo}</div></details>'


def navegador(codigo: str, altura: int = 220) -> str:
    """A página da aula rodando de verdade, sem acesso ao site nem à internet."""
    base = (
        f'<!doctype html><html lang="{t("lang")}"><meta http-equiv="Content-Security-Policy" content="default-src '
        "'none'; style-src 'unsafe-inline'; script-src 'unsafe-inline'; img-src data:; form-action 'none'\">"
        "<style>:root{color-scheme:dark}body{font:16px system-ui;margin:14px}</style>"
    )
    return (
        f'<div class="navegador"><span class="rotulo">{t("navegador")}</span><iframe sandbox="allow-scripts allow-forms" '
        f'loading="lazy" title="{t("navegador")}" height="{altura}" srcdoc="{e(base + codigo)}"></iframe></div>'
    )


def resultado(aula: dict, codigo: str, rodada: dict, rotulo: str = "") -> str:
    if aula["linguagem"] == "texto":
        return ""
    if aula["linguagem"] == "html":
        return navegador(codigo, aula.get("altura", 220))
    if not rodada["erro"]:
        return terminal(rodada["saida"], rotulo)
    # Como no terminal de verdade, o que saiu antes do erro continua na tela.
    antes = rodada["saida"] if aula["linguagem"] in ("python", "sql") else ""
    return terminal(antes + rodada["erro"]["texto"], rotulo)


def visual(aula: dict, v: dict) -> str:
    nome = f"{aula['chave']}-{v['id']}"
    if "imagem" in v:
        medida = f' width="{v["largura"]}" height="{v["altura"]}"' if "largura" in v else ""
        arte = f'<img src="{SUBIR[IDIOMA]}assets/{e(v["imagem"])}" alt="{e(v["alt"])}"{medida} loading="lazy">'
    elif "svg" in v:
        arte = v["svg"].strip().replace("<svg ", f'<svg role="img" aria-label="{e(v["alt"])}" ', 1)
    elif "quadro" in v:
        arte = quadros.desenhar(json.loads(v["quadro"])).replace(
            "<svg ", f'<svg role="img" aria-label="{e(v["alt"])}" ', 1
        )
    else:
        arte = desenhar.destino(IDIOMA, nome).read_text(encoding="utf-8")
    titulo = f"<strong>{linha_rica(v['titulo'])}</strong>" if v.get("titulo") else ""
    credito = f'<span class="credito">{linha_rica(v["credito"])}</span>' if v.get("credito") else ""
    return (
        f'<figure class="visual" id="v-{e(v["id"])}">'
        f'<div class="arte" tabindex="0" role="group" aria-label="{e(v["alt"])}">{arte}</div>'
        f'<figcaption>{titulo}<span class="como">{linha_rica(v["como"])}</span>{credito}</figcaption></figure>'
    )


def ilustracoes(chave: str) -> list[dict]:
    """Fotos e ilustrações dos artigos da autora escolhidas para esta aula, com o crédito."""
    arts = mapa.artigos()
    return [
        {
            "id": f"arte-{x['id']}", "secao": x["secao"], "imagem": f"artigos/{x['id']}.webp",
            "largura": x["largura"], "altura": x["altura"], **x[IDIOMA],
            "credito": t("credito_arte", titulo=arts[x["artigo"]]["titulo_en" if IDIOMA == "en" else "titulo"], url=arts[x["artigo"]]["url"]),
        }
        for x in mapa.imagens()
        if x["aula"] == chave
    ]  # fmt: skip


def carregar_aula(caminho: Path) -> dict:
    idioma = next(i for i, p in CONTEUDO.items() if caminho.parent.name == p)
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
        aula[nome] = executar(codigo, lingua, preparo, idioma)
    if (texto := profundo.caminho(aula["chave"], idioma)).exists():
        for lingua_, codigo in re.findall(
            r"(?ms)^```(\w+) rodar[^\n]*\n(.*?)^```", texto.read_text(encoding="utf-8")
        ):
            executar(codigo, lingua_, "", idioma)
    return aula


def secao_rodar(aula: dict, figuras: str) -> str:
    codigo, lingua = aula["preveja"]["codigo"], aula["linguagem"]
    if lingua == "texto":
        passos = "".join(
            f"<li><strong>{linha_rica(p['titulo'])}</strong>{rico(p['texto'])}</li>"
            for p in aula["rodar"]["passos"]
        )
        return rico(aula["rodar"]["intro"]) + figuras + f'<ol class="etapas">{passos}</ol>'
    if not aula["_rodada"]["passos"]:
        return (
            rico(aula["rodar"]["intro"])
            + figuras
            + f'<div class="duas"><div>{bloco_codigo(codigo, "", "", lingua)}</div>'
            + f"<div>{resultado(aula, codigo, aula['_rodada'])}</div></div>"
        )
    dados = json.dumps(aula["_rodada"]["passos"], ensure_ascii=False).replace("</", "<\\/")
    arquivos = any("arquivos" in p for p in aula["_rodada"]["passos"])
    disco = (
        '<div class="disco"><span class="rotulo">' + t("disco") + "</span><ul></ul></div>"
        if arquivos
        else ""
    )
    return f"""{rico(aula["rodar"]["intro"])}{figuras}
<div class="palco" data-palco>
<div class="controles" role="group" aria-label="{t("controles")}">
<button type="button" data-acao="anterior">{t("anterior")}</button>
<button type="button" data-acao="tocar" class="principal">{t("tocar")}</button>
<button type="button" data-acao="proximo">{t("proximo")}</button>
<input type="range" min="0" value="0" aria-label="{t("passo")}"><output>{t("passo0")}</output></div>
<div class="duas"><div>{bloco_codigo(codigo, t("codigo_rodando"), "", lingua)}</div>
<div class="lado"><div class="memoria"><span class="rotulo">{t("tabelas" if lingua == "sql" else "memoria")}</span><dl></dl></div>{disco}
<div class="tela"><span class="rotulo">{t("tela")}</span><pre tabindex="0"> </pre></div></div></div>
<p class="agora" aria-live="polite"></p>
<script type="application/json">{dados}</script></div>"""


def pagina_aula(
    aula: dict, ficha: mapa.Aula, vizinhas: tuple, prontas: dict, nivel: mapa.Nivel, outra: str = ""
) -> str:
    por_secao: dict[str, str] = {}
    for v in [*aula.get("visuais", []), *ilustracoes(ficha.chave)]:
        por_secao[v["secao"]] = por_secao.get(v["secao"], "") + visual(aula, v)
    fig = lambda s: por_secao.get(s, "")  # noqa: E731

    explica = "".join(
        f'<li data-linha="{x["n"]}" tabindex="0"><span class="num">{x["n"]}</span>'
        f"<div><strong>{linha_rica(x['faz'])}</strong><p>{linha_rica(x['porque'])}</p></div></li>"
        for x in aula["linhas"]
    )
    q, a = aula["quebre"], aula["agora"]
    lingua, codigo = aula["linguagem"], aula["preveja"]["codigo"]
    visto = resultado(
        aula,
        q["codigo"],
        aula["_quebra"],
        t(f"msg_{lingua}") if aula["_quebra"]["erro"] else "",
    )
    dados = (
        esconder(t("ver_dados"), bloco_codigo(aula["preparo"], t("preparacao"), "", lingua))
        if aula.get("preparo")
        else ""
    )
    bloco = lambda c, r="", par="": bloco_codigo(c, r, par, lingua)  # noqa: E731
    corpo = {
        "ideia": f'<div class="lema">{rico(aula["ideia"])}</div>' + fig("ideia"),
        "imagine": rico(aula["imagine"]) + fig("imagine"),
        "preveja": rico(aula["preveja"].get("intro", t("leia_caso" if lingua == "texto" else "leia_antes")))
        + dados + bloco(codigo)
        + f'<div class="pergunta">{rico(aula["preveja"]["pergunta"])}</div>'
        + fig("preveja")
        + esconder(t("ver_resposta"), resultado(aula, codigo, aula["_rodada"]) + rico(aula["preveja"]["resposta"])),
        "rodar": secao_rodar(aula, fig("rodar")),
        "linhas": f'<div class="duas pares">{bloco(codigo, "", "1")}'
        f'<ol class="explica">{explica}</ol></div>' + fig("linhas"),
        "quebre": rico(q["intro"]) + bloco(q["codigo"], t("codigo_erro")) + visto
        + fig("quebre") + f"<h3>{t('como_ler')}</h3>" + rico(q["ler"]) + f"<h3>{t('como_corrigir' if lingua == 'texto' else 'como_consertar')}</h3>"
        + bloco(q["conserto"], t("codigo_certo")) + resultado(aula, q["conserto"], aula["_conserto"])
        + rico(q["porque"]),
        "agora": rico(a["pedido"]) + fig("agora") + esconder(t("ver_dica"), rico(a["dica"]))
        + esconder(
            t("ver_solucao"),
            bloco(a["solucao"], t("solucao")) + resultado(aula, a["solucao"], aula["_solucao"]) + rico(a["explica"]),
        )
        + casos_da_aula(ficha.chave),
        "lembrar": f'<div class="lema">{rico(aula["lembrar"]["resumo"])}</div>' + fig("lembrar")
        + "".join(esconder(p["p"], rico(p["r"])) for p in aula["lembrar"]["perguntas"]),
        "fontes": "<ul class='fontes'>" + "".join(
            f'<li><span class="rotulo">{t(f["tipo"])}</span>'
            f'<a href="{e(f["url"])}">{e(f["texto"])}</a><small>{linha_rica(f["apoia"])} '
            f'{t("conferida", data=data(aula["conferido"]))}</small></li>' for f in aula["fontes"] if f["tipo"] != "autora"
        )
        + (
            f'<li><span class="rotulo">{t("base")}</span>{t("manual", secoes=e(", ".join(ficha.secoes)))}</li>'
            if ficha.secoes else ""
        ) + "</ul>" + (f"<p><small>{t('marcas')}</small></p>" if ficha.nivel == NIVEL_DE_MARCAS else "") + leituras(ficha, aula["fontes"]),
    }  # fmt: skip
    fundo = ler_fundo(ficha.chave)
    tempo, tudo = t("minutos", n=aula["minutos"]), ""
    if aula.get("lab"):
        corpo["agora"] = laboratorio(aula) + corpo["agora"]
    if "decida" in aula:
        corpo["rodar"] += decidir(aula["decida"])
    corpo["agora"] += pratique(ficha.chave)
    if caso := aula.get("arquitetura"):
        linhas = "".join(
            f'<tr{" class=escolhida" if o.get("escolhida") else ""}><th scope="row">{linha_rica(o["nome"])}</th>'
            f'<td data-r="{t("ganha")}">{linha_rica(o["ganha"])}</td><td data-r="{t("custa")}">{linha_rica(o["custa"])}</td>'
            f'<td data-r="{t("por_que")}">{linha_rica(o["motivo"])}</td></tr>'
            for o in caso["opcoes"]
        )
        corpo["linhas"] += (
            f"<h3>{t('decisao')}</h3>{rico(caso['decisao'])}"
            f'<div class="rola" tabindex="0" role="region" aria-label="{t("opcoes")}"><table class="opcoes"><thead><tr>'
            f'<th scope="col">{t("opcao")}</th><th scope="col">{t("ganha")}</th><th scope="col">{t("custa")}</th>'
            f'<th scope="col">{t("por_que")}</th></tr></thead><tbody>{linhas}</tbody></table></div>'
            f"<h3>{t('validade')}</h3>{rico(caso['validade'])}"
        )
    if fundo:
        for parte, texto in fundo.partes.items():
            corpo[parte] += texto
        corpo["fontes"] += fundo.bibliografia(t("citadas"), t("volta_texto"))
        minutos = aula["minutos"] + fundo.palavras // 200
        total = f"{minutos // 60} h {minutos % 60:02d} min" if minutos >= 60 else f"{minutos} min"
        tempo = t("tempo_longo", curto=aula["minutos"], total=total)
        tudo = indice_completo(fundo)
    nome = lambda i: t("rodar_texto" if i == "rodar" and lingua == "texto" else i)  # noqa: E731
    secoes = "".join(
        f'<section id="{i}" class="passo s-{i}"><h2><span class="ordem" aria-hidden="true">{n}</span>{nome(i)}</h2>{corpo[i]}</section>'
        for n, i in enumerate(SECOES, 1)
    )
    ligadas = lambda chaves: ", ".join(  # noqa: E731
        f'<a href="{prontas[p].arquivo}">{e(prontas[p].titulo)}</a>'
        if p in prontas
        else e(TODAS[IDIOMA][p].titulo)
        for p in chaves
    )
    pre, depois = ligadas(ficha.pre), ligadas(ficha.depois)
    ant, prox = vizinhas
    seta = lambda x, r, c: (  # noqa: E731
        f'<a class="{c}" href="{x.arquivo}"><small>{r}</small>{e(x.titulo)}</a>'
        if x
        else "<span></span>"
    )
    menu = "".join(f'<li><a href="#{i}">{nome(i)}</a></li>' for i in SECOES)
    navegar = f'<nav class="vizinhas" aria-label="{t("vizinhas")}">{seta(ant, t("volta"), "a")}{seta(prox, t("segue"), "p")}</nav>'
    degrau_k = prancha.degrau_da_aula()[ficha.chave]
    q_, proprio = prancha.quadro_da_aula(ficha.chave, IDIOMA)
    tela = prancha.imagem(q_["id"], IDIOMA, SUBIR[IDIOMA], preguica=False)
    legenda = f"<strong>{e(q_[IDIOMA]['titulo'])}</strong>" + (
        f" {linha_rica(q_[IDIOMA]['como'])}" if proprio else ""
    )
    chave_ler = (
        f'<fieldset class="ler" hidden><legend>{prancha.f("ler", IDIOMA)}</legend>'
        f'<label><input type="radio" name="ler" value="curta"><span>{prancha.f("passada", IDIOMA)} <small>{aula["minutos"]} min</small></span></label>'
        f'<label><input type="radio" name="ler" value="tudo" checked><span>{prancha.f("inteiro", IDIOMA)} <small>{total}</small></span></label></fieldset>'
        if fundo
        else ""
    )
    miolo = f"""<div class="aula" data-aula="{ficha.chave}" data-prox="{prox.arquivo if prox else ""}" data-ant="{ant.arquivo if ant else ""}">
<header class="abre abre-aula"><div><p class="trilho"><a href="../index.html#n{nivel.numero}">{t("nivel")} {nivel.numero}: {e(nivel.titulo)}</a><a class="de d{degrau_k}" href="../index.html#passo-{degrau_k + 1}">{e(prancha.nome_do_degrau(degrau_k, IDIOMA))}</a></p>
<h1>{e(ficha.titulo)}</h1><p class="objetivo">{e(ficha.objetivo)}.</p>
<p class="meta">{t("aula")} {ficha.numero} · {tempo}{f" · {t('antes')}: {pre}" if pre else ""}{f" · {t('adiante')}: {depois}" if depois else ""}</p></div>
<figure class="estampa"><button type="button" class="ver" data-amplia>{tela}</button><figcaption>{legenda}</figcaption></figure></header>
<div class="corpo-aula"><aside class="trilho-aula"><nav class="indice" aria-label="{t("partes")}"><ol>{menu}</ol></nav>{chave_ler}</aside><div class="texto">{prancha.faixa(ficha, IDIOMA)}{tudo}
{secoes}
<div class="fecha"><button type="button" class="principal" data-concluir>{t("concluir")}</button></div>
{navegar}</div></div></div>"""
    return casca(ficha.titulo, ficha.objetivo, miolo, SUBIR[IDIOMA], outra, "p-aula")


OLHAR = ("linhas", "colunas", "saida", "codigo_de_saida")


def pratique(chave: str) -> str:
    """Os exercícios da aula, por fase, e os katas de fora. Tudo opcional e sem conta para os nossos."""
    dados = pratica.carregar(chave, IDIOMA)
    if not dados:
        return ""
    cartoes = ""
    for fase in pratica.FASES:
        for x in (y for y in dados["exercicios"] if y["fase"] == fase):
            casos = "".join(
                f"<tr><td>{'<br>'.join(f'<code>{e(k)} = {e(v)}</code>' for k, v in c['da'].items()) or (f'<pre><code>{e(c['preparo'].strip())}</code></pre>' if c['preparo'] else t('caso_do_arquivo'))}</td>"
                f"<td>{'<br>'.join(f'<code>{e(t('olhar_' + k) if k in OLHAR else k)}</code> → <code>{e(v)}</code>' for k, v in c['espera'].items())}</td></tr>"
                for c in x["casos"]
            )
            cartoes += (
                f'<details class="esconde treino" data-n="{x["n"]}"><summary><span class="ordem">{x["n"]}</span>'
                f'<span>{e(x["titulo"])}</span><small class="fase f-{fase}">{t("fase_" + fase)}</small></summary><div>'
                f"{rico(x['pedido'])}{bloco_codigo(x['preparo'], t('preparo_' + x['linguagem'])) if x['preparo'] else ''}{bloco_codigo(x['inicio'], t('ponto_partida'))}"
                f'<div class="rola"><table><thead><tr><th scope="col">{t("se_dado")}</th><th scope="col">{t("deve_dar")}</th></tr></thead>'
                f"<tbody>{casos}</tbody></table></div>{esconder(t('ver_dica'), rico(x['dica']))}"
                f"{esconder(t('ver_solucao'), bloco_codigo(x['solucao'], t('solucao')) + rico(x['explica']))}"
                f'<button type="button" data-treino="{x["n"]}">{t("resolvi")}</button></div></details>'
            )
    katas = "".join(
        f'<li><a href="{e(k["url"])}">{e(k["titulo"])}</a> <span class="rotulo">{e(k["plataforma"])} · {t("dificuldade")} '
        f"{'●' * k['nivel']}{'○' * (3 - k['nivel'])}</span><small>{linha_rica(k[IDIOMA])}</small></li>"
        for k in dados["katas"]
    )
    comando = f"python praticar.py {chave}" + (" --pt" if IDIOMA == "pt" else "")
    return (
        f'<div class="pratique" data-pratique="{chave}"><h3>{t("pratique_h", n=len(dados["exercicios"]))}</h3>{rico(t("pratique_p"))}'
        f'{terminal(comando, t("no_terminal"))}<p class="placar" aria-live="polite" data-total="{len(dados["exercicios"])}"></p>{cartoes}'
        f'<h3>{t("katas_h", n=len(dados["katas"]))}</h3>{rico(t("katas_p"))}<ul class="fontes katas">{katas}</ul></div>'
    )


def decidir(caso: dict) -> str:
    """Uma decisão com consequência: a pessoa escolhe e vê o que acontece com cada indicador."""
    opcoes = "".join(
        f'<details class="esconde escolha" name="decida"><summary>{linha_rica(o["nome"])}</summary><div>{rico(o["acontece"])}'
        f'<ul class="efeitos">{"".join(f"<li class={chr(34)}ef-{x[0]}{chr(34)}><strong>{linha_rica(x[1])}</strong> {linha_rica(x[2])}</li>" for x in o["efeitos"])}</ul>'
        f"{rico(o['leitura'])}</div></details>"
        for o in caso["opcoes"]
    )
    return f'<div class="decida"><h3>{t("decida_h")}</h3>{rico(caso["situacao"])}<div class="pergunta">{rico(caso["pergunta"])}</div>{opcoes}{rico(caso["volta"])}<p class="nota-caso">{t("decida_nota")}</p></div>'


def ler_fundo(chave: str) -> profundo.Leitor | None:
    if not profundo.caminho(chave, IDIOMA).exists():
        return None

    def codigo(texto: str, lingua: str) -> str:
        return bloco_codigo(texto, "", "", lingua)

    return profundo.Leitor(chave, IDIOMA, lambda c, lingua: executar(c, lingua, "", IDIOMA),
                          codigo, terminal, lambda c: (TODAS[IDIOMA][c].arquivo if (RAIZ / "conteudo/aulas" / f"{c}.toml").exists() else "", TODAS[IDIOMA][c].titulo))  # fmt: skip


def indice_completo(fundo: profundo.Leitor) -> str:
    """Os subtítulos do texto longo, agrupados pelas partes da aula."""
    itens = ""
    for parte in SECOES:
        dentro = "".join(
            f'<li><a href="#{alvo}">{fundo.linha(titulo)}</a></li>'
            for p, alvo, titulo in fundo.titulos
            if p == parte and alvo
        )
        if dentro:
            itens += f'<li><a href="#{parte}">{t(parte)}</a><ul>{dentro}</ul></li>'
    if not itens:
        return ""
    return f'<details class="esconde tudo"><summary>{t("indice_completo")}</summary><ol>{itens}</ol></details>'


@cache
def casos() -> list[dict]:
    """Projetos públicos da autora, com as aulas em que cada um serve de caso de base."""
    caminho = RAIZ / "conteudo" / "casos.toml"
    return tomllib.loads(caminho.read_text(encoding="utf-8"))["casos"] if caminho.exists() else []


def no_repositorio(caso: dict, ligacao: dict) -> str:
    arquivo = (ligacao.get("arquivo_pt") if IDIOMA == "pt" else None) or ligacao.get("arquivo", "")
    return f"{PERFIL}{caso['repo']}" + (f"/blob/main/{arquivo}" if arquivo else "")


def casos_da_aula(chave: str) -> str:
    itens = ""
    for caso in casos():
        for x in caso.get("aulas", []):
            if x["chave"] == chave:
                fala, onde = caso[IDIOMA], x.get("arquivo", "").split("/")[-1]
                itens += (
                    f'<li><strong><a href="{PERFIL}{caso["repo"]}">{e(fala["titulo"])}</a></strong><small>{e(fala["resumo"])}</small>'
                    f"<p>{t('caso_olhe')} {linha_rica(x[IDIOMA]['olhe'])}"
                    + (
                        f' <a href="{no_repositorio(caso, x)}">{t("caso_abrir")} <code>{e(onde)}</code></a>.'
                        if onde
                        else ""
                    )
                    + f"</p><p>{t('caso_faca')} {linha_rica(x[IDIOMA]['faca'])}</p></li>"
                )
    return (
        f'<h3>{t("caso_h")}</h3><p>{t("caso_p")}</p><ul class="fontes casos">{itens}</ul>'
        if itens
        else ""
    )


def lista_de_casos() -> str:
    """Os dez projetos na página inicial, com as aulas que usam cada um."""
    if not any(c.get("aulas") for c in casos()):
        return ""
    pasta, itens = t("pasta_aulas").split("/")[-1], ""
    for c in casos():
        usam = [TODAS[IDIOMA][x["chave"]] for x in c.get("aulas", [])]
        aulas = ", ".join(
            f'<a href="{pasta}/{a.arquivo}">{e(a.titulo)}</a>'
            for a in sorted(usam, key=lambda a: a.numero)
        )
        itens += (
            f'<li><strong><a href="{PERFIL}{c["repo"]}">{e(c[IDIOMA]["titulo"])}</a></strong><small>{e(c[IDIOMA]["resumo"])}</small>'
            + (f"<small>{t('caso_nas_aulas')}: {aulas}</small>" if aulas else "")
            + "</li>"
        )
    return (
        f'<details class="nivel provas" id="casos"><summary><span class="n" aria-hidden="true">✦</span>'
        f'<span class="t"><strong>{t("casos_h")}</strong><small>{t("casos_para")}</small></span>'
        f'<span class="conta">{t("n_casos", n=len(casos()))}</span></summary><ul class="fontes casos dentro">{itens}</ul></details>'
    )


def leituras(ficha: mapa.Aula, fontes: list[dict]) -> str:
    """Artigos da autora ligados à aula pelo mapa ou citados nela, com autoria, data e língua."""
    notas = {f["url"]: f["apoia"] for f in fontes if f["tipo"] == "autora"}
    itens = ""
    for i, artigo in enumerate(mapa.artigos()):
        if i in ficha.artigos or artigo["url"] in notas:
            itens += f"<li>{artigo_da_autora(artigo, notas.get(artigo['url'], ''))}</li>"
    if not itens:
        return ""
    return f'<h3>{t("leituras_h")}</h3><p>{t("leituras_p")}</p><ul class="fontes leituras">{itens}</ul>'


def artigo_da_autora(artigo: dict, nota: str = "") -> str:
    ingles = f"<small>{e(artigo['titulo_en'])}</small>" if IDIOMA == "en" else ""
    nota = f"<small>{linha_rica(nota)}</small>" if nota else ""
    return (
        f'<a href="{e(artigo["url"])}" lang="pt-BR" hreflang="pt-BR">{e(artigo["titulo"])}</a>{ingles}{nota}'
        f'<small class="autoria">{t("autoria", data=data(artigo["data"]))}</small>'
    )


def pagina_leituras(prontas: dict) -> str:
    """Todos os artigos da autora, do mais novo ao mais antigo, com as aulas que cada um completa."""
    arts, pasta = mapa.artigos(), t("pasta_aulas").split("/")[-1]
    itens = ""
    for i, artigo in enumerate(arts):
        aulas = ", ".join(
            f'<a href="{pasta}/{a.arquivo}">{e(a.titulo)}</a>'
            if a.chave in prontas
            else e(a.titulo)
            for a in TODAS[IDIOMA].values()
            if i in a.artigos
        )
        itens += f"<li>{artigo_da_autora(artigo)}<small>{t('aulas_ligadas')}: {aulas}</small></li>"
    miolo = f"""<header class="abre"><h1>{t("titulo_leituras")}</h1>
<p class="objetivo">{t("sub_leituras", n=len(arts))}</p></header>
<ul class="fontes leituras">{itens}</ul>"""
    raiz = "" if IDIOMA == "en" else "../"
    return casca(t("titulo_leituras"), t("desc_leituras"), miolo, raiz, OUTRA["leituras"][IDIOMA])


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
        f"<h3>{t('lab_titulo')}</h3>" + rico(t("lab_como", arquivo=lab["arquivo"], pasta=pasta))
        + terminal(unix, t("lab_unix")) + terminal(win, t("lab_win"))
        + (rico(t("lab_de_novo", apagar=lab["apagar"])) if lab.get("apagar") else "")
        + f"<h3>{t('lab_limite')}</h3>" + rico(lab["nao_reproduz"]) + f"<h3>{t('desafio')}</h3>"
    )  # fmt: skip


def lab_codigo(aula: dict) -> str:
    return aula["preveja"]["codigo"]


SUBIR = {"en": "../", "pt": "../../"}


def data(iso: str) -> str:
    ano, mes, dia = iso.split("-")
    if IDIOMA == "pt":
        return f"{dia}/{mes}/{ano}"
    meses = "January February March April May June July August September October November December"
    return f"{int(dia)} {meses.split()[int(mes) - 1]} {ano}"


def abertura(nome: str) -> str:
    """Ilustração com a descrição na língua da página."""
    arquivo = "trilha" if nome == "trilha" else f"nivel-{nome}"
    svg = (RAIZ / "assets" / "img" / f"{arquivo}.svg").read_text(encoding="utf-8")
    alt = json.loads((RAIZ / "conteudo" / "aberturas.json").read_text(encoding="utf-8"))[nome]
    return re.sub(r'aria-label="[^"]*"', lambda _: f'aria-label="{e(alt[IDIOMA])}"', svg, count=1)


def heroi(nivel: int) -> str:
    return abertura(f"{nivel:02d}")


MARCA = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="7.6"/><path d="M8.6 15.2V9.4L12 7.6l3.4 1.8v5.8M7.4 15.2h9.2M12 7.6v7.6"/></svg>'
LUPA = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m15.5 15.5 5 5"/></svg>'


def casca(titulo: str, descricao: str, miolo: str, raiz: str, outra: str, tipo: str = "") -> str:
    """`raiz` leva aos recursos comuns; `outra` é o caminho, a partir da raiz, da página na outra língua."""
    casa = raiz + ("" if IDIOMA == "en" else "pt/")
    trilha, mapa_ = casa + "index.html", raiz + t("pagina_mapa")
    codigo = TEXTOS["lang"]["pt" if IDIOMA == "en" else "en"]
    return f"""<!doctype html>
<html lang="{t("lang")}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)} | {t("site")}</title>
<meta name="description" content="{e(descricao)}">
<meta name="author" content="Sophie Pyxis">
<meta name="copyright" content="© 2026 Sophie Pyxis">
<meta name="color-scheme" content="dark">
<link rel="alternate" hreflang="{codigo}" href="{raiz}{outra}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{t("site")}">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(descricao)}">
<meta property="og:locale" content="{t("local")}">
<meta property="og:image" content="{SITE}assets/img/capa-{IDIOMA}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{t("capa_alt")}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{raiz}assets/img/icone.svg" type="image/svg+xml">
<link rel="preload" href="{raiz}assets/fontes/cormorant-garamond-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{raiz}assets/fontes/manrope-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{raiz}assets/css/curso.css">
</head>
<body{f" class={tipo}" if tipo else ""}>
<a class="pular" href="#conteudo">{t("pular")}</a>
<header class="topo"><a class="marca" href="{trilha}">{MARCA}<span>{t("site")}</span></a>
<nav aria-label="{t("curso")}"><a href="{trilha}#escada">{t("escada")}</a><a href="{trilha}#niveis">{t("niveis")}</a><a href="{raiz}{t("pagina_galeria")}">{t("galeria")}</a>
<a href="{raiz}{oficio.PAGINA[IDIOMA]}">{oficio.FIXOS["titulo"][IDIOMA]}</a>
<details class="mais"><summary>{t("mais")}</summary><div><a href="{raiz}{trilha_fatura.PAGINA[IDIOMA]}">{trilha_fatura.FIXOS["titulo"][IDIOMA]}</a>
<a href="{mapa_}">{t("mapa")}</a><a href="{raiz}{t("pagina_leituras")}">{t("leituras")}</a>
<button type="button" data-movimento aria-pressed="false">{t("pausar")}</button></div></details>
<a class="abre-busca" href="{trilha}#busca" data-busca-em="{raiz}assets/busca-{IDIOMA}.json" data-raiz="{raiz}">{LUPA}<span>{t("buscar")}</span></a>
<a class="lingua" href="{raiz}{outra}" lang="{codigo}" hreflang="{codigo}" aria-label="{t("outra_rotulo")}">{t("outra")}</a></nav></header>
<main id="conteudo">
{miolo}
</main>
<footer><p>{t("rodape")}</p><p>{t("aviso_curto")} <a href="{trilha}#aviso">{t("aviso_ler")}</a></p></footer>
<script src="{raiz}assets/js/curso.js"></script>
</body>
</html>
"""


def pagina_trilha(niveis: list[mapa.Nivel], prontas: dict) -> str:
    pasta = t("pasta_aulas").split("/")[-1]
    raiz = "" if IDIOMA == "en" else "../"
    passos: dict[int, str] = {}
    contas: dict[int, int] = {}
    ultimo = {n.numero: ident for _, n, _, ident in prancha.modulos(niveis)}
    for k, n, aulas, ident in prancha.modulos(niveis):
        itens, bloco = [], ""
        for a in aulas:
            if a.bloco != bloco:
                bloco = a.bloco
                itens.append(f'<li class="bloco">{e(bloco)}</li>')
            texto = f'<span class="num">{a.numero}</span>{e(a.titulo)}'
            busca = e(f"{a.titulo} {a.objetivo} {a.bloco}".lower())
            if a.chave in prontas:
                itens.append(
                    f'<li class="pronta" data-aula="{a.chave}" data-busca="{busca}"><a href="{pasta}/{a.arquivo}">{texto}</a></li>'
                )
            else:
                itens.append(
                    f'<li data-busca="{busca}"><span>{texto}<em>{t("producao")}</em></span></li>'
                )
        for prova in provas():
            if n.numero == max(prova["niveis"]) and ident == ultimo[n.numero]:
                alvo = f"{t('pasta_provas').split('/')[-1]}/{prova[IDIOMA]['arquivo']}.html"
                itens.append(
                    f'<li class="bloco">{t(nome_da_prova(prova))}</li><li><a href="{alvo}">{e(prova[IDIOMA]["titulo"])}: {e(prova[IDIOMA]["resumo"])}</a></li>'
                )
        feitas = sum(a.chave in prontas for a in aulas)
        contas[k] = contas.get(k, 0) + feitas
        passos[k] = passos.get(k, "") + (
            f'<details class="nivel" id="{ident}" data-n="{n.numero}"><summary><span class="n">{n.numero}</span><span class="t"><strong>{e(prancha.titulo_do_modulo(n, k, IDIOMA)[0])}</strong><small>{e(prancha.titulo_do_modulo(n, k, IDIOMA)[1])}</small></span>'
            f'<span class="conta" data-total="{feitas}">{t("aulas_total", total=feitas)}</span></summary>'
            f'<div class="dentro-n"><figure class="estampa">{prancha.imagem(prancha.IMAGEM_DO_NIVEL[n.numero], IDIOMA, raiz)}</figure><ul class="aulas">{"".join(itens)}</ul></div></details>'
        )
    falas = [*prancha.escada(), prancha.provar()]
    blocos = [
        f'<section class="passo-c d{k}" id="passo-{k + 1}"><header><h3>{e(falas[k][IDIOMA]["nome"])}</h3><p>{e(falas[k][IDIOMA]["titulo"])}</p>'
        f"<small>{t('aulas_total', total=numero(contas[k]))}</small></header>{miolo_k}</section>"
        for k, miolo_k in sorted(passos.items())
    ]
    total = len(prontas)
    fundas = sum(profundo.caminho(c, IDIOMA).exists() for c in prontas)
    diz = lambda c, **v: prancha.f(c, IDIOMA, **v)  # noqa: E731
    obras = len(json.loads((RAIZ / "conteudo" / "fontes.json").read_text(encoding="utf-8")))
    questoes = sum(len(p["questoes"]) for p in provas())
    prova = "".join(
        f"<div><dt>{diz(c)}</dt><dd>{numero(v)}</dd></div>"
        for c, v in (
            ("n_aulas", total),
            ("n_fundas", fundas),
            ("n_obras", obras),
            ("n_questoes", questoes),
        )
    )
    entrevistas = {
        p["chave"]: f"{t('pasta_provas').split('/')[-1]}/{p[IDIOMA]['arquivo']}.html"
        for p in provas()
    }
    link = lambda c: f"{pasta}/{prontas[c].arquivo}" if c in prontas else "#niveis"  # noqa: E731
    amostra = ("74-0", "40-1", "52-0", "12-1", "71-0", "61-3")
    tira = "".join(f"<li>{prancha.imagem(x, IDIOMA, raiz)}</li>" for x in amostra)
    quadro = prancha.imagem("14-4", IDIOMA, raiz)
    miolo = f"""<section class="rosto"><figure class="rosto-placa">{prancha.desenho(niveis, IDIOMA, set(prontas))}<figcaption data-leitura aria-live="polite">{diz("como_ler")}</figcaption></figure>
<div class="rosto-texto"><p class="rotulo-m">{diz("sobre", niveis=len(niveis), aulas=numero(total))}</p><h1>{diz("titulo")}</h1>
<p class="objetivo">{diz("convite")}</p>
<p class="acoes"><a class="btn cheio" href="#escada" data-continuar>{diz("ir")}</a><a class="btn" href="#niveis">{diz("ver_niveis")}</a></p>
<p class="nota" data-retomar>{diz("livre")}</p></div></section>
<section class="numeros"><dl>{prova}</dl><p><a href="{raiz}{t("pagina_mapa")}">{diz("de_onde")}</a></p></section>
<section class="sec" id="escada"><p class="rotulo-m">{diz("escada_r")}</p><h2>{diz("escada")}</h2><p class="objetivo">{diz("escada_p")}</p>
{prancha.degraus(niveis, prontas, IDIOMA, pasta, entrevistas)}</section>
<section class="sec"><div class="trecho"><div><p class="rotulo-m">{diz("trecho_r")}</p><h2>{diz("trecho_h")}</h2><blockquote>{diz("trecho")}</blockquote>
<p>{diz("trecho_p")}</p><p class="acoes"><a class="btn cheio" href="{link("marcos")}">{diz("trecho_ir")}</a></p></div><figure class="estampa">{quadro}</figure></div></section>
<section class="sec" id="niveis"><p class="rotulo-m">{diz("niveis_r")}</p><h2>{diz("niveis_h")}</h2>
<div class="busca"><label for="busca">{t("buscar")}</label><input id="busca" type="search" placeholder="{t("exemplo_busca")}" autocomplete="off">
<p class="achados" aria-live="polite"></p><p class="progresso" data-total="{len(prontas)}"></p></div>
<div class="sumario">{"".join(blocos)}</div></section>
<section class="sec tira"><p class="rotulo-m">{diz("galeria")}</p><h2>{diz("galeria_h", n=len(mapa.imagens()))}</h2><ul>{tira}</ul><p class="acoes"><a class="btn" href="{raiz}{t("pagina_galeria")}">{diz("galeria_ver")}</a></p></section>
<section class="sec" id="treinar"><p class="rotulo-m">{diz("treinar_r")}</p><h2>{diz("treinar")}</h2><div class="sumario">{lista_de_provas()}{lista_de_casos()}</div></section>
{prancha.aviso(IDIOMA)}"""
    return casca(t("trilha"), t("promessa"), miolo, raiz, OUTRA["trilha"][IDIOMA], "p-inicio")


@cache
def provas() -> list[dict]:
    """Provas em três tipos: "bloco" (padrão), "tecnica" e "entrevista", estas duas uma por nível."""
    pasta = RAIZ / "conteudo" / "provas"
    lidas = [
        {"tipo": "bloco"} | tomllib.loads(p.read_text(encoding="utf-8")) | {"chave": p.stem}
        for p in sorted(pasta.glob("*.toml"))
    ]
    return sorted(lidas, key=lambda p: (TIPOS_DE_PROVA.index(p["tipo"]), max(p["niveis"])))


def nome_da_prova(prova: dict) -> str:
    return "prova" if prova["tipo"] == "bloco" else f"prova_{prova['tipo']}"


def lista_de_provas() -> str:
    """Todas as provas juntas, no começo da trilha, para quem está treinando para uma entrevista."""
    itens, pasta = [], t("pasta_provas").split("/")[-1]
    for tipo in TIPOS_DE_PROVA:
        do_tipo = [p for p in provas() if p["tipo"] == tipo]
        if do_tipo:
            itens.append(f'<li class="bloco">{t(f"provas_{tipo}")}</li>')
        itens += [
            f'<li><a href="{pasta}/{p[IDIOMA]["arquivo"]}.html">{e(p[IDIOMA]["titulo"])}: {e(p[IDIOMA]["resumo"])}</a></li>'
            for p in do_tipo
        ]
    return (
        f'<details class="nivel provas" id="provas"><summary><span class="n" aria-hidden="true">✦</span>'
        f'<span class="t"><strong>{t("todas_provas")}</strong><small>{t("todas_provas_para")}</small></span>'
        f'<span class="conta">{t("n_provas", n=len(provas()))}</span></summary><ul class="aulas">{"".join(itens)}</ul></details>'
    )


def pagina_perdida() -> str:
    """O número da aula faz parte do endereço e muda quando os níveis mudam de ordem.
    Esta página acha a aula pelo resto do nome e leva a pessoa ao endereço novo."""
    raiz = "/" + SITE.split("/", 3)[3]
    nomes = {i: [f.arquivo for f in TODAS[i].values()] for i in IDIOMAS}
    dados = json.dumps(
        {TEXTOS["pasta_aulas"][i]: lista for i, lista in nomes.items()}, separators=(",", ":")
    )
    miolo = f"""<header class="abre"><h1>{t("perdida")}</h1><p class="objetivo">{t("perdida_texto")}</p>
<p><a href="{raiz}index.html">{t("trilha")}</a> · <a href="{raiz}pt/index.html" lang="pt-BR">Trilha em português</a></p></header>
<script type="application/json" id="enderecos">{dados}</script>
<script src="{raiz}assets/js/endereco.js"></script>"""
    return casca(t("perdida"), t("perdida_texto"), miolo, raiz, "pt/index.html")


def caso_rico(texto: str) -> str:
    """Como `rico`, e aceita blocos de código: uma linha com ``` e a linguagem, o código e outra linha com ```."""
    saida = ""
    for i, parte in enumerate(
        re.split(r"^```(\w*)\n(.*?)\n```$", texto.strip(), flags=re.S | re.M)
    ):
        if i % 3 == 0:
            saida += rico(parte) if parte.strip() else ""
        elif i % 3 == 1:
            lingua = parte or "python"
        else:
            saida += bloco_codigo(parte, linguagem=lingua)
    return saida


def pagina_prova(prova: dict, prontas: dict) -> str:
    """Prova com tempo, nota por domínio e correção comentada. Sem JavaScript, vira um caderno com gabarito."""
    fala, aulas = prova[IDIOMA], t("pasta_aulas").split("/")[-1]
    ligar = lambda c: f'<a href="../{aulas}/{prontas[c].arquivo}">{e(prontas[c].titulo)}</a>'  # noqa: E731
    questoes, total = "", len(prova["questoes"]) * max(prova["pontos"])
    for n, q in enumerate(prova["questoes"], 1):
        x = q[IDIOMA]
        opcoes = "".join(
            f'<label><input type="radio" name="q{n}" value="{pontos}"><span>{linha_rica(texto)}</span></label>'
            for texto, pontos, _ in x["opcoes"]
        )
        comentarios = "".join(
            f"<li><strong>{t('pontos_n', n=pontos)}</strong> {linha_rica(texto)}<small>{linha_rica(motivo)}</small></li>"
            for texto, pontos, motivo in sorted(x["opcoes"], key=lambda o: -o[1])
        )
        questoes += (
            f'<fieldset data-dominio="{q["dominio"]}"><legend>{n}. {e(x["titulo"])}</legend>{caso_rico(x["caso"])}'
            f'<div class="pergunta">{rico(x["pergunta"])}</div>{opcoes}'
            f'<details class="esconde gabarito"><summary>{t("ver_correcao")}</summary><div><ul class="fontes">{comentarios}</ul>'
            f"<p>{t('para_rever')}: {', '.join(ligar(c) for c in q['aulas'])}</p></div></details></fieldset>"
        )
    dominios = "".join(
        f'<div class="dominio" data-dominio="{k}"><span>{e(v)}</span><div><i></i></div><output></output></div>'
        for k, v in prova["dominios"][IDIOMA].items()
    )
    formato = t(
        "ver_formato" if prova["tipo"] == "bloco" else "ver_altura", data=data(prova["conferido"])
    )
    miolo = f"""<header class="abre"><p class="trilho"><a href="../index.html#provas">{t(nome_da_prova(prova))}</a></p><h1>{e(fala["titulo"])}</h1>
<p class="objetivo">{e(fala["resumo"])}.</p>{rico(fala["calibre"])}
<p class="meta"><a href="{e(prova["modelo"])}">{formato}</a></p>{rico(t("como_entrevista" if prova["tipo"] == "entrevista" else "como_prova"))}</header>
<form class="prova" data-prova="{prova["chave"]}" data-minutos="{prova["minutos"]}" data-corte="{prova["corte"]}" data-total="{total}">
<button type="button" class="principal" data-comecar hidden>{t("comecar", n=prova["minutos"])}</button>
<div class="barra-prova" hidden><span class="relogio" role="timer"></span><span class="respondidas" aria-live="polite"></span>
<button type="submit" class="principal">{t("entregar")}</button></div>
<section class="nota" hidden tabindex="-1"><h2>{t("sua_nota")}</h2><p class="lema"></p>{dominios}<p class="meta">{t("so_aqui")}</p></section>
<div class="caderno">{questoes}</div></form>"""
    outra = "en" if IDIOMA == "pt" else "pt"
    caminho = f"{TEXTOS['pasta_provas'][outra]}/{prova[outra]['arquivo']}.html"
    return casca(fala["titulo"], fala["resumo"], miolo, SUBIR[IDIOMA], caminho)


def numero(n: int) -> str:
    return f"{n:,}" if IDIOMA == "en" else f"{n:,}".replace(",", ".")


def pagina_mapa(niveis: list[mapa.Nivel], prontas: dict) -> str:
    man, arts, todas = mapa.manual(), mapa.artigos(), TODAS[IDIOMA]
    titulos, pasta = man["capitulos"], t("pasta_aulas").split("/")[-1]
    cob_secoes, cob_blocos = mapa.cobertura(todas)
    total = len(prontas)
    sem_manual = sum(not a.secoes for n in niveis for a in n.aulas)
    resumo = "".join(
        f'<tr><td><a href="#m{n.numero}">{n.numero}. {e(n.titulo)}</a></td><td>{len(n.aulas)}</td></tr>'
        for n in niveis
    )
    colunas = ("num", "aula", "objetivo", "antes_desta", "manual_curto", "artigo_dev")
    cabeca = "".join(f"<th>{t(c)}</th>" for c in colunas)
    partes = []
    for n in niveis:
        linhas = ""
        for a in n.aulas:
            nome = e(a.titulo)
            if a.chave in prontas:
                nome = f'<a href="{pasta}/{a.arquivo}">{nome}</a>'
            pre = ", ".join(str(todas[p].numero) for p in a.pre) or t("nenhum")
            cap = ", ".join(a.secoes) or "–"
            dev = ", ".join(
                f'<a href="{e(arts[i]["url"])}" lang="pt-BR">{e(arts[i]["titulo"])}</a>'
                for i in a.artigos
            )
            linhas += f"<tr><td>{a.numero}</td><th scope=row>{nome}</th><td>{e(a.objetivo)}</td><td>{pre}</td><td>{cap}</td><td>{dev or '–'}</td></tr>"
        partes.append(
            f'<h2 id="m{n.numero}">{n.numero}. {e(n.titulo)}</h2><p>{e(n.promessa)}</p>'
            f'<div class="rola" tabindex="0" role="region" aria-label="{t("aulas_nivel")} {n.numero}"><table><thead><tr>{cabeca}</tr></thead>'
            f"<tbody>{linhas}</tbody></table></div>"
        )
    usos: dict[str, set[int]] = {}
    for secao, chaves in cob_secoes.items():
        usos.setdefault(secao.rsplit(".", 1)[0], set()).update(todas[c].numero for c in chaves)
    cobre = "".join(
        f"<tr><td>{c}</td><th scope=row>{e(d['titulo_en' if IDIOMA == 'en' else 'titulo'])}</th><td>{d['secoes']}</td>"
        f"<td>{d['blocos']}</td><td>{', '.join(str(x) for x in sorted(usos[c]))}</td></tr>"
        for c, d in titulos.items()
    )
    total1 = t(
        "total1", secoes=numero(man["total"]), blocos=numero(man["blocos"]),
        secoes_ok=numero(sum(map(bool, cob_secoes.values()))), blocos_ok=numero(sum(map(bool, cob_blocos.values()))),
    )  # fmt: skip
    cab_cobre = "".join(f"<th>{t(c)}</th>" for c in ("cap", "titulo", "secoes", "blocos", "aulas"))
    miolo = f"""<header class="abre"><h1>{t("h_mapa", total=numero(total), niveis=len(niveis))}</h1>
<p class="objetivo">{t("sub_mapa")}</p></header>
<section><h2>{t("h_total")}</h2>
<p>{total1}</p>
<p>{t("total2", n=sem_manual)}</p>
<p>{t("total3")}</p>
<div class="rola"><table><thead><tr><th>{t("nivel")}</th><th>{t("aulas")}</th></tr></thead><tbody>{resumo}</tbody></table></div></section>
<section class="mapa">{"".join(partes)}</section>
<section><h2 id="cobertura">{t("h_cobertura")}</h2><p>{t("cobertura")}</p>
<div class="rola" tabindex="0" role="region" aria-label="{t("h_cobertura")}"><table><thead><tr>{cab_cobre}</tr></thead>
<tbody>{cobre}</tbody></table></div></section>"""
    raiz = "" if IDIOMA == "en" else "../"
    return casca(t("titulo_mapa"), t("desc_mapa"), miolo, raiz, OUTRA["mapa"][IDIOMA])


OUTRA = {
    p: {"en": TEXTOS[f"pagina_{p}"]["pt"], "pt": TEXTOS[f"pagina_{p}"]["en"]}
    for p in ("trilha", "mapa", "leituras", "galeria")
}
NIVEIS = {i: mapa.carregar(i) for i in IDIOMAS}
TODAS = {i: mapa.todas(NIVEIS[i]) for i in IDIOMAS}


def endereco(idioma: str, chave: str) -> str:
    return f"{TEXTOS['pasta_aulas'][idioma]}/{TODAS[idioma][chave].arquivo}"


def paginas() -> dict[Path, str]:
    saida: dict[Path, str] = {}
    por_idioma = {}
    with ThreadPoolExecutor(8) as fila:
        for idioma in IDIOMAS:
            arquivos = sorted((RAIZ / "conteudo" / CONTEUDO[idioma]).glob("*.toml"))
            por_idioma[idioma] = {a["chave"]: a for a in fila.map(carregar_aula, arquivos)}
    for idioma, aulas in por_idioma.items():
        usar(idioma)
        contraria = "pt" if idioma == "en" else "en"
        ordem = [f for f in TODAS[idioma].values() if f.chave in aulas]
        prontas = {f.chave: f for f in ordem}
        saida[RAIZ / t("pagina_trilha")] = pagina_trilha(NIVEIS[idioma], prontas)
        saida[RAIZ / t("pagina_mapa")] = pagina_mapa(NIVEIS[idioma], prontas)
        saida[RAIZ / t("pagina_leituras")] = pagina_leituras(prontas)
        saida[RAIZ / t("pagina_galeria")] = casca(
            t("galeria"), prancha.f("galeria_p", idioma), prancha.galeria(NIVEIS[idioma], prontas, idioma, "" if idioma == "en" else "../", t("pasta_aulas").split("/")[-1]),
            "" if idioma == "en" else "../", OUTRA["galeria"][idioma], "p-galeria",
        )  # fmt: skip
        saida[RAIZ / "assets" / f"busca-{idioma}.json"] = prancha.busca(prontas, idioma)
        saida.update(caminhos.paginas(idioma, NIVEIS[idioma], prontas, casca))
        for prova in provas():
            saida[RAIZ / t("pasta_provas") / f"{prova[IDIOMA]['arquivo']}.html"] = pagina_prova(
                prova, prontas
            )
        for i, f in enumerate(ordem):
            viz = (ordem[i - 1] if i else None, ordem[i + 1] if i + 1 < len(ordem) else None)
            outra = (
                endereco(contraria, f.chave)
                if f.chave in por_idioma[contraria]
                else TEXTOS["pagina_trilha"][contraria]
            )
            saida[RAIZ / endereco(idioma, f.chave)] = pagina_aula(
                aulas[f.chave], f, viz, prontas, NIVEIS[idioma][f.nivel - 1], outra
            )
    usar("en")
    saida[RAIZ / "404.html"] = pagina_perdida()
    saida.update(trilha_fatura.paginas())
    saida.update(oficio.paginas())
    return saida


def main() -> None:
    novas = paginas()
    if "--conferir" in sys.argv:
        velhas = [
            p.name for p, x in novas.items() if not p.exists() or p.read_text(encoding="utf-8") != x
        ]
        sys.exit(f"Desatualizadas: {velhas}" if velhas else 0)
    for pasta in (
        *TEXTOS["pasta_aulas"].values(),
        *TEXTOS["pasta_provas"].values(),
        *caminhos.PASTA.values(),
    ):
        for sobra in set((RAIZ / pasta).glob("*.html")) - set(novas):
            sobra.unlink()
    for caminho, texto in novas.items():
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(texto, encoding="utf-8")
    print(f"{len(novas)} páginas geradas")


if __name__ == "__main__":
    main()
