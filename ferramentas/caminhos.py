"""O caminho de cada degrau: a virada, a história em cinco cenas, os seis eixos e o treino da semana.

Os textos ficam em conteudo/caminhos/<degrau>.toml e o espelho "em que degrau eu estou" em conteudo/caminhos/teste.toml.
"""

from __future__ import annotations

import json
import tomllib
from functools import cache
from math import cos, pi, sin
from pathlib import Path

import mapa
import prancha

RAIZ = mapa.RAIZ
PASTA = {"en": "steps", "pt": "pt/degraus"}
NOMES = {
    "en": ("intern", "junior", "mid-level", "senior", "tech-lead", "staff", "principal", "manager", "director"),
    "pt": ("estagio", "junior", "pleno", "senior", "tech-lead", "staff", "principal", "gerencia", "diretoria"),
}  # fmt: skip
ESPELHO = {"en": "find-your-step", "pt": "meu-degrau"}
DIZ = {
    "caminho": {"en": "The path of this step", "pt": "O caminho deste degrau"},
    "de": {"en": "From", "pt": "De"},
    "para": {"en": "To", "pt": "Para"},
    "historia": {"en": "The story", "pt": "A história"},
    "historia_h": {"en": "Five scenes, one change", "pt": "Cinco cenas, uma mudança"},
    "cena": {"en": "Scene {n}", "pt": "Cena {n}"},
    "abrir": {"en": "Go deeper: {t}", "pt": "Aprofundar: {t}"},
    "eixos": {"en": "Six axes", "pt": "Seis eixos"},
    "eixos_h": {"en": "What grows in you here", "pt": "O que cresce em você aqui"},
    "eixos_p": {
        "en": "The same six axes run through all nine steps. What changes is the reach. The dashed shape is how you arrive; the full one is how you leave.",
        "pt": "Os mesmos seis eixos atravessam os nove degraus. O que muda é o alcance. O contorno tracejado é como você chega; o cheio é como você sai.",
    },
    "entra": {"en": "You arrive", "pt": "Você chega"},
    "sai": {"en": "You leave", "pt": "Você sai"},
    "prova": {"en": "Someone else can see it", "pt": "Outra pessoa consegue ver"},
    "treino": {"en": "Practice", "pt": "Treino"},
    "treino_h": {"en": "Three habits, every week", "pt": "Três hábitos, toda semana"},
    "minutos": {"en": "{n} min", "pt": "{n} min"},
    "armadilha": {"en": "The trap", "pt": "A armadilha"},
    "frase": {"en": "What you can say now", "pt": "O que você já consegue dizer"},
    "estudar": {"en": "What you study here", "pt": "O que você estuda aqui"},
    "ver_aulas": {"en": "See the lessons of this step", "pt": "Ver as aulas deste degrau"},
    "antes": {"en": "The step before", "pt": "O degrau antes"},
    "depois": {"en": "The next step", "pt": "O degrau seguinte"},
    "espelho": {"en": "Which step am I on?", "pt": "Em que degrau eu estou?"},
    "espelho_ver": {"en": "See my step", "pt": "Ver o meu degrau"},
    "espelho_falta": {"en": "Answer all six to see the result.", "pt": "Responda às seis para ver o resultado."},
    "espelho_eixos": {"en": "Your six axes", "pt": "Os seus seis eixos"},
    "comece": {"en": "Start here", "pt": "Comece por aqui"},
}  # fmt: skip


def diz(chave: str, idioma: str, **v: object) -> str:
    return DIZ[chave][idioma].format(**v)


@cache
def dados(nome: str) -> dict:
    caminho = RAIZ / "conteudo" / "caminhos" / f"{nome}.toml"
    return tomllib.loads(caminho.read_text(encoding="utf-8")) if caminho.exists() else {}


def sem_rotulo(texto: str, idioma: str) -> str:
    """O rótulo já diz "De" e "Para": tira a palavra repetida do começo da frase."""
    for r in ("de", "para"):
        inicio = diz(r, idioma) + " "
        if texto.startswith(inicio):
            return texto[len(inicio) :]
    return texto


def endereco(k: int, idioma: str) -> str:
    return f"{PASTA[idioma]}/{NOMES[idioma][k]}.html"


def tem(k: int) -> bool:
    return bool(dados(prancha.escada()[k]["chave"]))


def _ponto(eixo: int, valor: float) -> tuple[float, float]:
    a = 2 * pi * eixo / 6
    r = 18 + 122 * valor / 9
    return 200 + r * sin(a), 178 - r * cos(a)


def _forma(valor: float) -> str:
    return " ".join(f"{x:.1f},{y:.1f}" for x, y in (_ponto(i, valor) for i in range(6)))


def radar(nomes: list[str], k: int, rotulo: str) -> str:
    """Seis eixos e nove anéis: o contorno tracejado é a chegada, o cheio é a saída."""
    e = prancha.e
    aneis = "".join(f'<polygon class="anel" points="{_forma(v)}"/>' for v in range(1, 10))
    raios = "".join(
        f'<path class="anel" d="M200 178L{_ponto(i, 9)[0]:.1f} {_ponto(i, 9)[1]:.1f}"/>'
        for i in range(6)
    )
    textos = ""
    for i, nome in enumerate(nomes):
        x, y = _ponto(i, 10.4)
        lado = "middle" if i in (0, 3) else "start" if i < 3 else "end"
        textos += f'<text x="{x:.0f}" y="{y + 5:.0f}" text-anchor="{lado}">{e(nome)}</text>'
    pontos = "".join(
        f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4"/>'
        for x, y in (_ponto(i, k + 1) for i in range(6))
    )
    return (
        f'<svg class="radar d{k}" viewBox="-50 6 500 348" role="img" aria-label="{e(rotulo)}">{aneis}{raios}'
        f'<polygon class="chega" points="{_forma(max(k, 0.35))}"/>'
        f'<polygon class="sai" points="{_forma(k + 1)}"><animate attributeName="points" dur="7s" repeatCount="indefinite" '
        f'keyTimes="0;.3;.85;1" values="{_forma(max(k, 0.35))};{_forma(k + 1)};{_forma(k + 1)};{_forma(max(k, 0.35))}"/></polygon>'
        f'<g class="pontos">{pontos}</g>{textos}</svg>'
    )


def imagens(cenas: list[dict], k: int) -> list[str]:
    """Uma imagem diferente por cena: a da aula; se já saiu, outra de uma aula do mesmo degrau."""
    onde, saida = prancha.degrau_da_aula(), []
    resto = [
        i["id"] for i in mapa.imagens() if onde[i["aula"]] == k and i["largura"] >= i["altura"]
    ]
    resto += [i["id"] for i in mapa.imagens() if i["largura"] >= i["altura"]]
    for c in cenas:
        ident = prancha.quadro_da_aula(c["aula"], "pt")[0]["id"]
        if ident in saida:
            ident = next(i for i in resto if i not in saida)
        saida.append(ident)
    return saida


def pagina(k: int, idioma: str, niveis: list, prontas: dict, casca) -> str:
    e, chave = prancha.e, prancha.escada()[k]["chave"]
    x, d = dados(chave)[idioma], prancha.escada()[k][idioma]
    raiz = "../" * (PASTA[idioma].count("/") + 1)
    aulas = raiz + {"en": "lessons", "pt": "pt/aulas"}[idioma]
    casa = raiz + ("" if idioma == "en" else "pt/") + "index.html"
    D = lambda c, **v: e(diz(c, idioma, **v))  # noqa: E731

    def liga(c: str, texto: str = "abrir") -> str:
        a = prontas.get(c)
        return f'<a href="{aulas}/{a.arquivo}">{D(texto, t=a.titulo)}</a>' if a else ""

    cenas = "".join(
        f'<li><figure class="estampa">{prancha.imagem(ident, idioma, raiz)}</figure>'
        f'<div><p class="rotulo-m">{D("cena", n=n)}</p><h3>{e(c["titulo"])}</h3><p>{e(c["texto"])}</p><p class="ir">{liga(c["aula"])}</p></div></li>'
        for n, (c, ident) in enumerate(zip(x["cenas"], imagens(x["cenas"], k), strict=True), 1)
    )
    eixos = "".join(
        f"<li><h3>{e(i['nome'])}</h3><dl><div><dt>{D('entra')}</dt><dd>{e(i['entra'])}</dd></div><div><dt>{D('sai')}</dt><dd>{e(i['sai'])}</dd></div>"
        f"<div><dt>{D('prova')}</dt><dd>{e(i['prova'])}</dd></div></dl></li>"
        for i in x["eixos"]
    )
    treino = "".join(
        f'<li><b>{D("minutos", n=h["minutos"])}</b><p>{e(h["gesto"])}</p><p class="ir">{liga(h["aula"])}</p></li>'
        for h in x["treino"]
    )
    modulos = "".join(
        f'<li><a href="{casa}#{ident}"><b>{n.numero}</b><span>{e(n.titulo)}</span></a></li>'
        for g, n, _, ident in prancha.modulos(niveis)
        if g == k
    )
    vizinhos = "".join(
        f'<a class="btn" href="{NOMES[idioma][j]}.html">{D(r)}: {e(prancha.nome_do_degrau(j, idioma))}</a>'
        for j, r in ((k - 1, "antes"), (k + 1, "depois"))
        if 0 <= j < 9 and tem(j)
    )
    nome = d["nome"] + (f" {prancha.f('ou', idioma)} {d['tambem']}" if "tambem" in d else "")
    rotulo = ", ".join(i["nome"] for i in x["eixos"])
    miolo = f"""<section class="virada d{k}"><p class="rotulo-m">{e(nome)}</p><h1>{e(d["titulo"])}</h1>
<dl><div><dt>{D("de")}</dt><dd>{e(sem_rotulo(x["virada_de"], idioma))}</dd></div><div><dt>{D("para")}</dt><dd>{e(sem_rotulo(x["virada_para"], idioma))}</dd></div></dl>
<p class="objetivo">{e(x["protagonista"])}</p></section>
<section class="sec d{k}" id="historia"><p class="rotulo-m">{D("historia")}</p><h2>{D("historia_h")}</h2><ol class="cenas">{cenas}</ol></section>
<section class="sec d{k}" id="eixos"><p class="rotulo-m">{D("eixos")}</p><h2>{D("eixos_h")}</h2><p class="objetivo">{D("eixos_p")}</p>
<div class="eixos"><figure>{radar([i["nome"] for i in x["eixos"]], k, rotulo)}</figure><ul>{eixos}</ul></div></section>
<section class="sec d{k}" id="treino"><p class="rotulo-m">{D("treino")}</p><h2>{D("treino_h")}</h2><ol class="treinos">{treino}</ol>
<div class="fecho"><div><h3>{D("armadilha")}</h3><p>{e(x["armadilha"])}</p></div><div><h3>{D("frase")}</h3><blockquote>{e(x["frase"])}</blockquote></div></div></section>
<section class="sec degrau-estudo d{k}" id="estudar"><p class="rotulo-m">{D("estudar")}</p><h2>{e(nome)}</h2><ol class="estudo">{modulos}</ol>
<p class="acoes"><a class="btn cheio" href="{casa}#passo-{k + 1}">{D("ver_aulas")}</a>{vizinhos}<a class="btn" href="{ESPELHO[idioma]}.html">{D("espelho")}</a></p></section>"""
    outra = "pt" if idioma == "en" else "en"
    return casca(
        f"{nome}: {diz('caminho', idioma)}",
        x["virada_para"],
        miolo,
        raiz,
        endereco(k, outra),
        "p-caminho",
    )


def embaralhar(respostas: list, i: int) -> list:
    """Tira as respostas da ordem dos degraus, igual nas duas línguas e em toda geração."""
    pares = list(enumerate(respostas))
    return [pares[(4 * n + 2 * i + 1) % len(pares)] for n in range(len(pares))]


def espelho(idioma: str, prontas: dict, casca) -> str:
    """Seis perguntas, uma por eixo. Mostra o degrau do meio e o desenho dos seis eixos; nada sai do aparelho."""
    e, x = prancha.e, dados("teste")[idioma]
    raiz = "../" * (PASTA[idioma].count("/") + 1)
    D = lambda c, **v: e(diz(c, idioma, **v))  # noqa: E731
    aulas = raiz + {"en": "lessons", "pt": "pt/aulas"}[idioma]
    perguntas = "".join(
        f'<fieldset><legend><span class="rotulo-m">{e(p["eixo"])}</span>{e(p["pergunta"])}</legend>'
        + "".join(
            f'<label><input type="radio" name="e{i}" value="{n}"><span>{e(r)}</span></label>'
            for n, r in embaralhar(p["respostas"], i)
        )
        + "</fieldset>"
        for i, p in enumerate(x["perguntas"])
    )
    leituras = "".join(
        f'<article class="cartao leitura d{k}" data-leitura-do="{k}" hidden><p class="rotulo-m">{e(prancha.nome_do_degrau(k, idioma))}</p><h2>{e(prancha.escada()[k][idioma]["titulo"])}</h2><p>{e(r["texto"])}</p>'
        f"<h3>{D('comece')}</h3><ul>"
        + "".join(
            f'<li><a href="{aulas}/{prontas[c].arquivo}">{e(prontas[c].titulo)}</a></li>'
            for c in r["aulas"]
            if c in prontas
        )
        + f'</ul><p class="acoes"><a class="btn cheio" href="{NOMES[idioma][k]}.html">{D("caminho")}</a></p></article>'
        for k, r in enumerate(x["leituras"])
    )
    nomes = [p["eixo"] for p in x["perguntas"]]
    miolo = f"""<section class="virada"><p class="rotulo-m">{D("eixos")}</p><h1>{D("espelho")}</h1><p class="objetivo">{e(x["como_responder"])}</p><p class="nota">{e(x["aviso"])}</p></section>
<form class="espelho" data-espelho data-falta="{D("espelho_falta")}">{perguntas}<p class="acoes"><button class="btn cheio" type="submit">{D("espelho_ver")}</button></p><p class="nota" role="status"></p></form>
<section class="resultado" hidden><figure><figcaption class="rotulo-m">{D("espelho_eixos")}</figcaption>{radar(nomes, 4, ", ".join(nomes))}</figure><div>{leituras}<p class="nota">{e(x["como_ler"])}</p></div></section>"""
    outra = "pt" if idioma == "en" else "en"
    return casca(
        diz("espelho", idioma),
        x["aviso"],
        miolo,
        raiz,
        f"{PASTA[outra]}/{ESPELHO[outra]}.html",
        "p-caminho",
    )


def paginas(idioma: str, niveis: list, prontas: dict, casca) -> dict[Path, str]:
    saida = {
        RAIZ / endereco(k, idioma): pagina(k, idioma, niveis, prontas, casca)
        for k in range(9)
        if tem(k)
    }
    if dados("teste"):
        saida[RAIZ / PASTA[idioma] / f"{ESPELHO[idioma]}.html"] = espelho(idioma, prontas, casca)
    return saida


if __name__ == "__main__":
    print(json.dumps({k: tem(k) for k in range(9)}))
