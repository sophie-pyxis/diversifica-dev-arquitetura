"""A prancha da formação, a escada de senioridade, a galeria e o índice da busca.

A prancha é uma gravura feita com os dados do curso: cada traço do aro é uma aula, e cada corda liga
dois níveis em que uma aula de um depende de uma aula do outro. As imagens são da autora (conteudo/imagens.json).
"""

from __future__ import annotations

import html
import json
import re
import tomllib
from functools import cache
from itertools import groupby
from math import cos, pi, sin

import mapa

RAIZ = mapa.RAIZ
# Uma imagem por módulo.
IMAGEM_DO_NIVEL = {
    1: "66-4", 2: "15-4", 3: "23-5", 4: "73-1", 5: "37-1", 6: "14-0", 7: "02-4", 8: "84-3",
    9: "05-0", 10: "39-1", 11: "46-1", 12: "41-0", 13: "61-1", 14: "65-0", 15: "49-1", 16: "89-5",
    17: "00-5", 18: "75-3", 19: "73-0", 20: "02-0", 21: "07-0", 22: "01-0", 23: "00-2", 24: "96-1",
    25: "00-0", 26: "55-0", 27: "22-4", 28: "13-2", 29: "88-1", 30: "45-0", 31: "13-4", 32: "35-1",
}  # fmt: skip
FRASES = {
    "sobre": {"en": "Nine steps, {aulas} lessons, one method", "pt": "Nove degraus, {aulas} aulas, um método"},
    "titulo": {"en": "From the technical decision to the boardroom.", "pt": "Da decisão técnica à mesa da diretoria."},
    "convite": {
        "en": "An open programme in architecture and technology leadership, by Sophie Pyxis. It goes step by step, from intern to specialist, staff, principal, manager and director, with the source of every claim within reach.",
        "pt": "Formação aberta em arquitetura e liderança de tecnologia, de Sophie Pyxis. Sobe degrau por degrau, do estágio a especialista, staff, principal, gerência e diretoria, com a fonte de cada afirmação à mão.",
    },
    "ir": {"en": "Find my step", "pt": "Achar o meu degrau"},
    "ver_niveis": {"en": "See every lesson", "pt": "Ver todas as aulas"},
    "livre": {"en": "Free, with no sign-up. Your progress stays on your device.", "pt": "Gratuita e sem cadastro. O seu progresso fica no seu aparelho."},
    "prancha": {"en": "Engraved plate of the programme. {aulas} marks on the rim, one for each lesson, in {niveis} modules and nine seniority steps. The lines link modules that depend on each other.",
                "pt": "Prancha gravada da formação. {aulas} traços no aro, um para cada aula, em {niveis} módulos e nove degraus de senioridade. As linhas ligam módulos que dependem um do outro."},
    "como_ler": {"en": "Each mark on the rim is a lesson, and each colour is a step of the ladder. Each line links two modules that depend on each other. The marks turn white as you finish lessons.",
                 "pt": "Cada traço do aro é uma aula, e cada cor é um degrau da escada. Cada linha liga dois módulos que dependem um do outro. Os traços ficam brancos conforme você conclui as aulas."},
    "placa": {"en": "Architecture and leadership", "pt": "Arquitetura e direção"},
    "n_aulas": {"en": "lessons", "pt": "aulas"},
    "n_fundas": {"en": "up to current research", "pt": "até a pesquisa atual"},
    "n_obras": {"en": "sources checked", "pt": "fontes conferidas"},
    "n_questoes": {"en": "exam questions", "pt": "questões de prova"},
    "de_onde": {"en": "See where each number comes from", "pt": "Ver de onde vem cada número"},
    "escada": {"en": "Nine steps, from internship to director", "pt": "Nove degraus, do estágio à diretoria"},
    "escada_r": {"en": "Seniority ladder", "pt": "Escada de senioridade"},
    "escada_p": {
        "en": "Find the step you are on today. Each one says what you answer for, what changes with people and what you need to show to move up. Titles and order vary between companies; what each step asks for varies much less.",
        "pt": "Ache o degrau em que você está hoje. Cada um diz pelo que você responde, o que muda com as pessoas e o que mostrar para subir. Os nomes e a ordem variam entre empresas; o que cada degrau cobra varia bem menos.",
    },
    "ou": {"en": "or", "pt": "ou"},
    "responde": {"en": "What you answer for", "pt": "Pelo que você responde"},
    "gente": {"en": "People and politics", "pt": "Pessoas e política"},
    "ainda": {"en": "Not yours yet, and that is fine", "pt": "Ainda não é com você, e tudo bem"},
    "deixa": {"en": "No longer yours", "pt": "Deixa de ser com você"},
    "subir": {"en": "To move up, show that", "pt": "Para subir, mostre que"},
    "subir_fim": {"en": "You are doing it well when", "pt": "Você está indo bem quando"},
    "estuda": {"en": "What you study here", "pt": "O que você estuda aqui"},
    "comecar_degrau": {"en": "See the lessons of this step", "pt": "Ver as aulas deste degrau"},
    "faixa": {"en": "This subject, by step", "pt": "Este assunto, por degrau"},
    "dirige_pergunta": {"en": "A director asks", "pt": "Quem dirige pergunta"},
    "conselho": {"en": "The board asks", "pt": "O conselho pergunta"},
    "deixa_time": {"en": "You leave to the team", "pt": "Você deixa com o time"},
    "time_espera": {"en": "The team expects of you", "pt": "O time espera de você"},
    "ate_senior": {"en": "From intern to senior", "pt": "Do estágio ao sênior"},
    "ate_principal": {"en": "From specialist to principal", "pt": "De especialista a principal"},
    "quem_dirige": {"en": "Management and direction", "pt": "Gerência e diretoria"},
    "ver_caminho": {"en": "Follow the path of this step", "pt": "Seguir o caminho deste degrau"},
    "espelho": {"en": "Not sure? Find your step in six questions", "pt": "Em dúvida? Ache o seu degrau em seis perguntas"},
    "fazer_prova": {"en": "Take the interview", "pt": "Fazer a entrevista"},
    "fazer_projeto": {"en": "Do the project", "pt": "Fazer o projeto"},
    "trecho_r": {"en": "From inside a lesson", "pt": "De dentro de uma aula"},
    "trecho_h": {"en": "The decision, the price and who pays it.", "pt": "A decisão, o preço e quem o paga."},
    "trecho_p": {"en": "The in-depth lessons have scenes with people who are partly right, a choice with a cost, what research says and where it stops.",
                 "pt": "As aulas aprofundadas têm cenas com pessoas que têm razão em parte, uma escolha com custo, o que a pesquisa diz e onde ela para."},
    "trecho": {"en": "Vicente called Dagoberto to his office on a bad-tempered day, and has received green dashboards ever since. He told nobody to lie. He showed the price, and people did the sum.",
               "pt": "Vicente chamou Dagoberto à sala dele em um dia de mau humor, e desde então recebe painéis verdes. Ele não mandou ninguém mentir. Mostrou o preço, e as pessoas fizeram a conta."},
    "trecho_ir": {"en": "Read this lesson", "pt": "Ler esta aula"},
    "niveis_r": {"en": "Contents", "pt": "Sumário"},
    "niveis_h": {"en": "The course, step by step", "pt": "O curso, degrau por degrau"},
    "nivel": {"en": "Module", "pt": "Módulo"},
    "galeria": {"en": "Gallery", "pt": "Galeria"},
    "galeria_h": {"en": "{n} images, one idea in each", "pt": "{n} imagens, uma ideia em cada"},
    "galeria_p": {"en": "They come from the author's articles. Each one comes with the idea it carries and the lesson it belongs to. Open an image to see it larger.",
                  "pt": "Elas vêm dos artigos da autora. Cada uma vem com a ideia que carrega e a aula a que pertence. Abra uma imagem para vê-la maior."},
    "galeria_ver": {"en": "Open the gallery", "pt": "Abrir a galeria"},
    "todos": {"en": "All modules", "pt": "Todos os módulos"},
    "da_aula": {"en": "Lesson {n}: {titulo}", "pt": "Aula {n}: {titulo}"},
    "treinar_r": {"en": "Practice", "pt": "Prática"},
    "treinar": {"en": "Exams, interviews and real projects", "pt": "Provas, entrevistas e projetos reais"},
    "ler": {"en": "How much to read", "pt": "Quanto ler"},
    "passada": {"en": "First pass", "pt": "Primeira passada"},
    "inteiro": {"en": "Full text", "pt": "Texto completo"},
}  # fmt: skip


# Páginas de ferramentas/caminhos.py, a partir da página inicial de cada língua.
CAMINHO = {
    "en": [f"steps/{x}.html" for x in ("intern", "junior", "mid-level", "senior", "tech-lead", "staff", "principal", "manager", "director")],
    "pt": [f"degraus/{x}.html" for x in ("estagio", "junior", "pleno", "senior", "tech-lead", "staff", "principal", "gerencia", "diretoria")],
}  # fmt: skip
ESPELHO = {"en": "steps/find-your-step.html", "pt": "degraus/meu-degrau.html"}


@cache
def escada() -> list[dict]:
    """Os degraus, do estágio à diretoria (conteudo/escada.toml)."""
    return tomllib.loads((mapa.RAIZ / "conteudo" / "escada.toml").read_text(encoding="utf-8"))[
        "degrau"
    ]


@cache
def provar() -> dict:
    """O último módulo não é um degrau: ensina a provar o que se sabe em qualquer um deles."""
    return tomllib.loads((mapa.RAIZ / "conteudo" / "escada.toml").read_text(encoding="utf-8"))[
        "provar"
    ]


@cache
def degrau_da_aula() -> dict[str, int]:
    """Degrau de cada aula. Muda na aula "chegar" + chave do degrau; o último módulo, Provar, fica depois de todos."""
    comeca = {f"chegar{d['chave']}": k for k, d in enumerate(escada())}
    k, saida = 0, {}
    niveis = mapa.carregar()
    for n in niveis:
        for a in n.aulas:
            k = len(escada()) if n is niveis[-1] else comeca.get(a.chave, k)
            saida[a.chave] = k
    return saida


def nome_do_degrau(k: int, idioma: str) -> str:
    return (escada()[k] if k < len(escada()) else provar())[idioma]["nome"]


def modulos(niveis: list[mapa.Nivel]) -> list[tuple[int, mapa.Nivel, list[mapa.Aula], str]]:
    """Cada módulo no seu degrau. O que atravessa dois degraus aparece em dois pedaços: (degrau, módulo, aulas, id)."""
    saida = []
    for n in niveis:
        for parte, (k, aulas) in enumerate(groupby(n.aulas, lambda a: degrau_da_aula()[a.chave])):
            saida.append((k, n, list(aulas), f"n{n.numero}" + (f"-{parte + 1}" if parte else "")))
    return saida


def titulo_do_modulo(n: mapa.Nivel, k: int, idioma: str) -> tuple[str, str]:
    """Título e promessa do módulo."""
    return n.titulo, n.promessa


@cache
def _faixas(modulo: int) -> dict:
    caminho = mapa.RAIZ / "conteudo" / "degraus" / f"{modulo:02d}.toml"
    return tomllib.loads(caminho.read_text(encoding="utf-8")) if caminho.exists() else {}


def faixa(ficha: mapa.Aula, idioma: str) -> str:
    """O mesmo assunto visto de três lugares da escada (conteudo/degraus/NN.toml). Sem texto, não aparece."""
    x = _faixas(ficha.nivel).get(ficha.chave)
    if not x:
        return ""
    k = degrau_da_aula()[ficha.chave]
    if k == 9:
        nomes = [f(c, idioma) for c in ("ate_senior", "ate_principal", "quem_dirige")]
        cores = (3, 6, 8)
    elif k == 8:
        nomes = [nome_do_degrau(8, idioma), f("conselho", idioma), f("deixa_time", idioma)]
        cores = (8, 9, 9)
    elif k == 7:
        nomes = [nome_do_degrau(7, idioma), nome_do_degrau(8, idioma), f("time_espera", idioma)]
        cores = (7, 8, 9)
    else:
        nomes = [
            nome_do_degrau(k, idioma),
            nome_do_degrau(k + 1, idioma),
            f("dirige_pergunta", idioma),
        ]
        cores = (k, k + 1, 8)
    itens = "".join(
        f'<div class="d{c}"><dt>{e(n)}</dt><dd>{_com_codigo(t)}</dd></div>'
        for c, n, t in zip(cores, nomes, x[idioma], strict=True)
    )
    return f'<aside class="faixa"><h2>{f("faixa", idioma)}</h2><dl>{itens}</dl></aside>'


def f(chave: str, idioma: str, **valores: object) -> str:
    return FRASES[chave][idioma].format(**valores)


def _com_codigo(texto: str) -> str:
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", e(texto))


def e(texto: object) -> str:
    return html.escape(str(texto), quote=True)


@cache
def por_id() -> dict[str, dict]:
    return {x["id"]: x for x in mapa.imagens()}


@cache
def _salas(idioma: str) -> dict[str, tuple[str, bool]]:
    """Imagem de cada aula: a dela; se não houver, a da mesma parte do nível; por fim, a do nível."""
    fichas = mapa.todas(mapa.carregar(idioma))
    proprio: dict[str, str] = {}
    for x in mapa.imagens():
        proprio.setdefault(x["aula"], x["id"])
    bloco: dict[tuple, list[str]] = {}
    for a in fichas.values():
        if a.chave in proprio:
            bloco.setdefault((a.nivel, a.bloco), []).append(proprio[a.chave])
    saida, conta = {}, {}
    for a in fichas.values():
        if a.chave in proprio:
            saida[a.chave] = (proprio[a.chave], True)
            continue
        opcoes = bloco.get((a.nivel, a.bloco)) or [IMAGEM_DO_NIVEL[a.nivel]]
        n = conta[a.nivel, a.bloco] = conta.get((a.nivel, a.bloco), -1) + 1
        saida[a.chave] = (opcoes[n % len(opcoes)], False)
    return saida


def quadro_da_aula(chave: str, idioma: str) -> tuple[dict, bool]:
    ident, proprio = _salas(idioma)[chave]
    return por_id()[ident], proprio


def imagem(ident: str, idioma: str, raiz: str, preguica: bool = True, alt: bool = True) -> str:
    x = por_id()[ident]
    return (
        f'<img src="{raiz}assets/artigos/{ident}.webp" width="{x["largura"]}" height="{x["altura"]}" '
        f'alt="{e(x[idioma]["alt"]) if alt else ""}"{" loading=lazy decoding=async" if preguica else " fetchpriority=high"}>'
    )


def _ponto(raio: float, angulo: float) -> str:
    return f"{raio * sin(angulo):.1f} {-raio * cos(angulo):.1f}"


def _arco(raio: float, a: float, b: float, sentido: int = 1) -> str:
    return f"M{_ponto(raio, a)}A{raio} {raio} 0 {int(abs(b - a) > pi)} {sentido} {_ponto(raio, b)}"


def ligacoes(niveis: list[mapa.Nivel]) -> dict[tuple[int, int], int]:
    """Quantas aulas de um nível dependem de aulas de outro, nos dois sentidos."""
    fichas, conta = mapa.todas(niveis), {}
    for a in fichas.values():
        for outra in (*a.pre, *a.depois):
            par = tuple(sorted((a.nivel, fichas[outra].nivel)))
            if par[0] != par[1]:
                conta[par] = conta.get(par, 0) + 1
    return conta


def desenho(niveis: list[mapa.Nivel], idioma: str, prontas: set[str] | None = None) -> str:
    """A gravura da abertura. O módulo 1 começa no alto e o aro segue no sentido do relógio. A cor é a do degrau."""
    total, vao = sum(len(n.aulas) for n in niveis), 0.018
    feitas = total if prontas is None else len(prontas)
    passo = (2 * pi - vao * len(niveis)) / total
    degrau = degrau_da_aula()
    cor = {n.numero: degrau[n.aulas[0].chave] for n in niveis}
    a, setores, meio, limites = 0.0, "", {}, {}
    for n in niveis:
        ini = a + vao / 2
        tracos, arcos, i = "", "", 0
        for k, grupo in groupby(n.aulas, lambda x: degrau[x.chave]):
            comeco = ini + i * passo
            riscos = ""
            for x in grupo:
                g = ini + (i + 0.5) * passo
                falta = "" if prontas is None or x.chave in prontas else ' class="falta"'
                riscos += f'<path{falta} data-a="{x.chave}" d="M{_ponto(262, g)}L{_ponto(276 if i % 10 else 282, g)}"/>'
                i += 1
            termina = ini + i * passo
            limites[k] = (limites.get(k, (comeco,))[0], termina)
            tracos += f'<g class="d{k}">{riscos}</g>'
            arcos += f'<path class="arco d{k}" d="{_arco(254, comeco, termina)}"/>'
        fim = ini + len(n.aulas) * passo
        meio[n.numero] = (ini + fim) / 2
        setores += (
            f'<a class="setor d{cor[n.numero]}" href="#n{n.numero}" data-n="{n.numero}" aria-label="{e(f("nivel", idioma))} {n.numero}: {e(n.titulo)}">'
            f'<path class="alvo" d="{_arco(286, ini, fim)}"/>{arcos}<g class="tracos">{tracos}</g>'
            f'<text transform="translate({_ponto(303, meio[n.numero])})" dy=".34em">{n.numero}</text></a>'
        )
        a = fim + vao / 2
    cordas = "".join(
        f'<path class="d{cor[x]}" data-de="{x}" data-para="{y}" style="--f:{min(1, 0.16 + q / 22):.2f}" d="M{_ponto(249, meio[x])}Q0 0 {_ponto(249, meio[y])}"/>'
        for (x, y), q in sorted(ligacoes(niveis).items(), key=lambda p: p[1])
    )
    fortes = sorted(ligacoes(niveis).items(), key=lambda p: -p[1])[:14]
    pulsos = "".join(
        f'<path class="d{cor[x]}" pathLength="1" style="--k:{k}" d="M{_ponto(249, meio[x])}Q0 0 {_ponto(249, meio[y])}"/>'
        for k, ((x, y), _) in enumerate(fortes)
    )
    nomes, defs = "", ""
    for k, (ini, fim) in sorted(limites.items()):
        nome = nome_do_degrau(k, idioma)
        centro = (ini + fim) / 2
        embaixo = pi / 2 < centro < 3 * pi / 2
        defs += f'<path id="dom{k}" d="{_arco(338, fim, ini, 0) if embaixo else _arco(330, ini, fim)}"/>'
        nomes += f'<path class="dominio-a d{k}" d="{_arco(320, ini + 0.02, fim - 0.02)}"/><text class="dominio-t d{k}"><textPath href="#dom{k}" startOffset="50%">{e(nome)}</textPath></text>'
    canto = "".join(
        f'<g transform="translate({x} {y})"><circle r="17"/><circle r="12.5"/><path d="{d}"/></g>'
        for x, y, d in (
            (-326, -372, "M-6 5V-5H6V5M-6 0H6"), (326, -372, "M-6 5 0-6 6 5Z"),
            (-326, 482, "M-6-5H6M-6 0H6M-6 5H6"), (326, 482, "M-5-5H5V5H-5ZM0-5V5"),
        )
    )  # fmt: skip
    quantas = {
        k: sum(v == k for c, v in degrau.items() if prontas is None or c in prontas)
        for k in limites
    }
    cartucho = "".join(
        f'<text class="d{k}" x="{-318.6 + k * 70.8:.1f}" y="405">{e(nome_do_degrau(k, idioma))}</text><text class="mono" x="{-318.6 + k * 70.8:.1f}" y="429">{quantas[k]}</text>'
        for k in sorted(limites)
    )
    milhar = f"{feitas:,}".replace(",", "." if idioma == "pt" else ",")
    return (
        f'<svg class="prancha" viewBox="-372 -418 744 948" role="group" aria-label="{e(f("prancha", idioma, aulas=milhar, niveis=len(niveis)))}"><defs>{defs}</defs>'
        f'<g class="fios"><rect x="-364" y="-410" width="728" height="932"/><rect x="-354" y="-400" width="708" height="912"/>{canto}<path d="M-302-372H302M-302 482H-150M150 482H302M-354 374H354M-354 446H354M-283.2 374V446M-212.4 374V446M-141.6 374V446M-70.8 374V446M0.0 374V446M70.8 374V446M141.6 374V446M212.4 374V446M283.2 374V446"/>'
        f'<circle r="288"/><circle r="243"/><circle r="66"/><circle r="60"/></g>'
        f'<g class="cordas">{cordas}</g><g class="pulsos">{pulsos}</g><circle class="miolo" r="60"/>{setores}{nomes}'
        f'<text class="centro" y="8">{milhar}</text><text class="centro-p" y="30">{f("n_aulas", idioma)}</text>'
        f'<g class="cartucho">{cartucho}</g>'
        f'<text class="nome-placa" y="491">{e(f("placa", idioma))}</text></svg>'
    )


def degraus(niveis: list[mapa.Nivel], prontas: dict, idioma: str, pasta: str, provas: dict) -> str:
    """A escada de senioridade: botões que sobem e, abaixo, o que cada degrau pede."""
    passos, paineis = "", ""
    for k, d in enumerate(escada()):
        x = d[idioma]
        partes = [m for m in modulos(niveis) if m[0] == k]
        ou = f" {f('ou', idioma)} {e(x['tambem'])}" if "tambem" in x else ""
        outro = f"<em>{ou.strip()}</em>" if ou else ""
        chaves = [a.chave for _, _, aulas, _ in partes for a in aulas if a.chave in prontas]
        passos += (
            f'<li class="d{k}" style="--k:{k}"><button type="button" aria-controls="degrau-{k + 1}" data-degrau="{k}" data-aulas="{" ".join(chaves)}">'
            f"<b>{e(x['nome'])}</b>{outro}<small>{len(chaves)} {f('n_aulas', idioma)}</small><i></i></button></li>"
        )
        lista = "".join(
            f'<li><a href="#{ident}"><b>{n.numero}</b><span>{e(titulo_do_modulo(n, k, idioma)[0])}</span></a></li>'
            for _, n, _, ident in partes
        )
        projeto, prova = prontas.get(d["projeto"]), provas.get(d["entrevista"])
        ligas = f'<a class="btn cheio" href="#passo-{k + 1}">{f("comecar_degrau", idioma)}</a>'
        if (mapa.RAIZ / "conteudo" / "caminhos" / f"{d['chave']}.toml").exists():
            ligas = f'<a class="btn cheio" href="{CAMINHO[idioma][k]}">{f("ver_caminho", idioma)}</a><a class="btn" href="#passo-{k + 1}">{f("comecar_degrau", idioma)}</a>'
        if prova:
            ligas += f'<a class="btn" href="{prova}">{f("fazer_prova", idioma)}</a>'
        if projeto:
            ligas += (
                f'<a class="btn" href="{pasta}/{projeto.arquivo}">{f("fazer_projeto", idioma)}</a>'
            )
        paineis += (
            f'<article class="cartao degrau d{k}" id="degrau-{k + 1}"><div><p class="rotulo-m">{e(x["nome"])}{ou}</p><h3>{e(x["titulo"])}</h3>'
            f"<h4>{f('responde', idioma)}</h4><p>{e(x['responde'])}</p><h4>{f('gente', idioma)}</h4><p>{e(x['gente'])}</p><h4>{f('deixa' if k > 6 else 'ainda', idioma)}</h4><p>{e(x['ainda'])}</p></div>"
            f'<div><h4>{f("subir_fim" if k == len(escada()) - 1 else "subir", idioma)}</h4><ul class="sinais">{"".join(f"<li>{e(i)}</li>" for i in x["subir"])}</ul>'
            f'<h4>{f("estuda", idioma)}</h4><ol>{lista}</ol></div><p class="acoes">{ligas}</p></article>'
        )
    espelho = ""
    if (mapa.RAIZ / "conteudo" / "caminhos" / "teste.toml").exists():
        espelho = f'<p class="acoes"><a class="btn" href="{ESPELHO[idioma]}">{f("espelho", idioma)}</a></p>'
    return f'{espelho}<ol class="escada">{passos}</ol><div class="paineis">{paineis}</div>'


AVISO = {
    "en": {
        "rotulo": "Before you start",
        "titulo": "What this course is, and what it is not",
        "itens": (
            ("There is no certificate", "We do not issue a certificate, diploma or credit, and we are not an accredited institution. Your proof is what you build: projects, written decisions and the way you explain them."),
            ("Where it comes from", "Academic literature, technical articles, standards, official documentation and a great deal of the author's own experience. Studies have limits, and experience is one person's view. Open the sources and disagree when you have a reason to."),
            ("It is for information", "Nothing here is legal, tax, accounting, financial, medical or security advice for your case. People, companies and numbers in the scenes are invented; real cases carry their source."),
            ("Formal study matters", "We always encourage formal degrees: technical courses, bachelor's, master's and doctoral programmes, and official certifications when your field asks for them. This course goes alongside them. It does not replace them."),
            ("The law depends on the place", "Laws and rules change, and differ between countries, states and cities. Much of what is quoted here is Brazilian and carries the date it was read. Check the text in force where you are, with a qualified professional."),
            ("Products and brands", "Prices, versions and features change. Check the maker's documentation before you decide. Brands belong to their owners, and naming them does not mean partnership or endorsement."),
        ),
        "erro": "Found a mistake?",
        "erro_ir": "Tell us on GitHub",
    },
    "pt": {
        "rotulo": "Antes de começar",
        "titulo": "O que este curso é, e o que não é",
        "itens": (
            ("Não há certificado", "Não emitimos certificado, diploma nem crédito, e não somos uma instituição credenciada. A sua prova é o que você constrói: projetos, decisões escritas e o jeito como você as explica."),
            ("De onde vem o conteúdo", "De literatura acadêmica, artigos técnicos, normas, documentação oficial e muita experiência pessoal da autora. Estudos têm limites, e experiência é a visão de uma pessoa. Abra as fontes e discorde quando tiver motivo."),
            ("O curso é informativo", "Nada aqui é orientação jurídica, tributária, contábil, financeira, médica ou de segurança para o seu caso. Pessoas, empresas e números das cenas são inventados; casos reais trazem a fonte."),
            ("A formação formal importa", "Incentivamos sempre a formação formal: curso técnico, graduação, especialização, mestrado, doutorado e as certificações oficiais que a sua área pedir. Este curso caminha ao lado delas. Não as substitui."),
            ("A lei depende do lugar", "Leis e normas mudam e variam entre países, estados e cidades. Muito do que citamos é do Brasil e traz a data da leitura. Confira o texto em vigor onde você está, com uma pessoa habilitada."),
            ("Produtos e marcas", "Preços, versões e recursos mudam. Confira a documentação do fabricante antes de decidir. As marcas são de quem as possui, e citá-las não quer dizer parceria nem recomendação."),
        ),
        "erro": "Achou um erro?",
        "erro_ir": "Conte para nós no GitHub",
    },
}  # fmt: skip


def aviso(idioma: str) -> str:
    """O que o curso não promete: certificado, consultoria e lei de cada lugar."""
    x = AVISO[idioma]
    itens = "".join(f"<div><dt>{e(a)}</dt><dd>{e(b)}</dd></div>" for a, b in x["itens"])
    return (
        f'<section class="sec" id="aviso"><p class="rotulo-m">{e(x["rotulo"])}</p><h2>{e(x["titulo"])}</h2><dl class="aviso">{itens}</dl>'
        f'<p class="nota">{e(x["erro"])} <a href="https://github.com/sophie-pyxis/sopa-architecture-formation/issues">{e(x["erro_ir"])}</a></p></section>'
    )


def busca(prontas: dict, idioma: str) -> str:
    """Índice pequeno, baixado só quando a pessoa abre a busca."""
    pasta = {"en": "lessons", "pt": "pt/aulas"}[idioma]
    linhas = [
        [
            a.numero,
            a.titulo,
            a.objetivo,
            a.nivel,
            f"{pasta}/{a.arquivo}",
            _salas(idioma)[a.chave][0],
        ]
        for a in prontas.values()
    ]
    return json.dumps(linhas, ensure_ascii=False, separators=(",", ":")) + "\n"


def galeria(niveis: list[mapa.Nivel], prontas: dict, idioma: str, raiz: str, pasta: str) -> str:
    por_nivel = {n.numero: n.titulo for n in niveis}
    itens, tem = "", set()
    fichas = mapa.todas(niveis)
    for x in sorted(mapa.imagens(), key=lambda x: fichas[x["aula"]].numero):
        a = fichas[x["aula"]]
        tem.add(a.nivel)
        aula = f("da_aula", idioma, n=a.numero, titulo=a.titulo)
        link = f'<a href="{pasta}/{a.arquivo}">{e(aula)}</a>' if a.chave in prontas else e(aula)
        itens += (
            f'<li data-n="{a.nivel}"><figure><button type="button" class="ver" data-amplia>{imagem(x["id"], idioma, raiz)}</button>'
            f"<figcaption><strong>{e(x[idioma]['titulo'])}</strong><span>{_com_codigo(x[idioma]['como'])}</span>{link}</figcaption></figure></li>"
        )
    opcoes = "".join(f'<option value="{n}">{n}. {e(por_nivel[n])}</option>' for n in sorted(tem))
    return (
        f'<header class="abre"><p class="rotulo-m">{f("galeria", idioma)}</p><h1>{f("galeria_h", idioma, n=len(mapa.imagens()))}</h1><p class="objetivo">{f("galeria_p", idioma)}</p>'
        f'<p class="filtro"><label for="filtro-nivel">{f("nivel", idioma)}</label> <select id="filtro-nivel"><option value="">{f("todos", idioma)}</option>{opcoes}</select></p></header>'
        f'<ul class="galeria">{itens}</ul>'
    )
