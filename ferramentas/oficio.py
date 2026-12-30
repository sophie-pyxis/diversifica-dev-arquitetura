"""Gera "O trabalho de arquitetura" (craft.html e pt/oficio.html) a partir de conteudo/oficio/.

Uso: python ferramentas/oficio.py              gera as duas páginas
     python ferramentas/oficio.py --conferir   falha se alguma estiver desatualizada

Os textos ficam em pt.toml e en.toml, na mesma ordem. O que não muda de língua fica em comum.toml.
O nível de cada decisão é calculado, e o número da aula sai da chave: nenhum dos dois é escrito à mão.
"""

from __future__ import annotations

import json
import sys
import tomllib
from functools import cache
from pathlib import Path
from types import ModuleType

import mapa
from textos import CONTEUDO, IDIOMAS, TEXTOS

RAIZ = mapa.RAIZ
PASTA = RAIZ / "conteudo" / "oficio"
PAGINA = {"en": "craft.html", "pt": "pt/oficio.html"}
PAPEIS = ("solucoes", "corporativa", "dominio", "tecnica", "nuvem")
PARTES = ("dia", "ritmo", "niveis", "influencia", "noventa", "ficha")
CORES = {
    "ouvir": "#6aaeff",
    "desenhar": "#c084fc",
    "escrever": "#34d399",
    "decidir": "#facc15",
}
VOLTA_DIFICIL = 3

FIXOS: dict[str, dict[str, str]] = {
    "titulo": {"en": "The architect's work", "pt": "O trabalho de arquitetura"},
    "descricao": {
        "en": "What people who do architecture do from Monday to Friday, who decides what, and how to work without being anyone's boss, told through one invented case.",
        "pt": "O que quem faz arquitetura faz de segunda a sexta, quem decide o quê e como se trabalha sem mandar em ninguém, contado em um caso inventado.",
    },
    "partes": {"en": "Parts of this page", "pt": "Partes desta página"},
    "gente": {"en": "People in the case", "pt": "Pessoas do caso"},
    "modelo": {"en": "Author's model", "pt": "Modelo da autora"},
    "pesquisa": {"en": "Research", "pt": "Pesquisa"},
    "limite": {"en": "Limit", "pt": "Limite"},
    "aulas": {"en": "Go deeper in the course", "pt": "Para aprofundar no curso"},
    "aula": {"en": "Lesson {n}", "pt": "Aula {n}"},
    "fontes": {"en": "Sources", "pt": "Fontes"},
    "consulta": {"en": "Consulted on 30 December 2026. Where we read only the abstract, the entry says so.", "pt": "Consultadas em 30/12/2026. Onde lemos só o resumo, a ficha avisa."},
    "autora_projeto": {"en": "The author's open project", "pt": "Projeto aberto da autora"},
    "escolha_papel": {"en": "Choose a role", "pt": "Escolha um papel"},
    "segunda": {"en": "{quem}'s Monday", "pt": "A segunda-feira de {quem}"},
    "olha": {"en": "Looks at", "pt": "Olha para"},
    "bom": {"en": "Sign of a good day", "pt": "Sinal de um bom dia"},
    "dia_figura": {
        "en": "{parte} of the {total} on this Monday go on listening or writing",
        "pt": "Nesta segunda, {parte} das {total} são de ouvir ou escrever",
    },
    "dia_como": {
        "en": "Each row is a kind of work. Each number is an item in the list below. The gap in the middle is lunch.",
        "pt": "Cada faixa é um tipo de trabalho. Cada número é um item da lista abaixo. O vão do meio é o almoço.",
    },
    "dia_alt": {"en": "The day in four rows. {itens}.", "pt": "O dia em quatro faixas. {itens}."},
    "minutos": {"en": "{n} minutes", "pt": "{n} minutos"},
    "ouvir": {"en": "Listen", "pt": "Ouvir"},
    "desenhar": {"en": "Draw", "pt": "Desenhar"},
    "escrever": {"en": "Write", "pt": "Escrever"},
    "decidir": {"en": "Decide", "pt": "Decidir"},
    "decidiu": {"en": "Decided", "pt": "Decidiu"},
    "escreveu": {"en": "Wrote", "pt": "Escreveu"},
    "ouviu": {"en": "Heard", "pt": "Ouviu"},
    "papel": {"en": "Role", "pt": "Papel"},
    "pergunta": {"en": "Question", "pt": "Pergunta"},
    "decide": {"en": "Decides", "pt": "Decide"},
    "nao": {"en": "Leaves to others", "pt": "Deixa para outros"},
    "propria": {"en": "O", "pt": "P"},
    "conversa": {"en": "C", "pt": "C"},
    "nivel": {"en": "Level", "pt": "Nível"},
    "alcance": {"en": "Reach", "pt": "Alcance"},
    "desfaz": {"en": "Undone", "pt": "Desfaz"},
    "responda": {"en": "Answer both questions to see the level.", "pt": "Responda às duas perguntas para ver o nível."},
    "pelo_alcance": {"en": "The reach sets this level.", "pt": "O alcance define este nível."},
    "subiu": {"en": "The reach alone would give level {0}. As it is hard to undo, it goes up one step.", "pt": "Só pelo alcance seria nível {0}. Como quase não tem volta, sobe um degrau."},
    "teto": {"en": "This is already the highest level, so the hard way back adds nothing.", "pt": "Já é o nível mais alto, então a volta difícil não soma nada."},
    "decisao_n": {"en": "Decision {n}", "pt": "Decisão {n}"},
    "seu_nivel": {"en": "Your answer", "pt": "Sua resposta"},
    "certo": {"en": "Right: level {0}.", "pt": "Certo: nível {0}."},
    "quase": {"en": "Not yet: you chose {0}. Open the answer or try again.", "pt": "Ainda não: você marcou {0}. Abra a resposta ou tente de novo."},
    "ver": {"en": "Show the answer", "pt": "Ver a resposta"},
    "cena_n": {"en": "Scene {n}", "pt": "Cena {n}"},
    "bom_r": {"en": "Good path", "pt": "Bom caminho"},
    "parte_r": {"en": "Works in part", "pt": "Funciona em parte"},
    "risco_r": {"en": "Risky", "pt": "Arriscado"},
    "guardado": {"en": "Saved on this device.", "pt": "Guardado neste aparelho."},
    "sem_guarda": {"en": "This browser did not let us save. Copy your text before you leave.", "pt": "Este navegador não deixou guardar. Copie o texto antes de sair."},
    "apagar": {"en": "Delete everything I wrote", "pt": "Apagar tudo o que escrevi"},
    "confirma": {"en": "Delete the whole sheet from this device? There is no way to recover it.", "pt": "Apagar a ficha inteira deste aparelho? Não há como recuperar."},
    "apagado": {"en": "Deleted. Nothing is stored any more.", "pt": "Apagado. Nada mais está guardado."},
}  # fmt: skip


@cache
def dados(nome: str) -> dict:
    return tomllib.loads((PASTA / f"{nome}.toml").read_text(encoding="utf-8"))


def nivel(alcance: int, volta: int) -> int:
    """O alcance define o nível, e a volta difícil sobe um degrau, até o 5."""
    return min(5, alcance + (volta == VOLTA_DIFICIL))


def aulas(idioma: str, raiz: str) -> dict[str, list[tuple[int, str, str]]]:
    """Número, título e endereço das aulas de cada parte. Tudo sai do mapa do curso."""
    fichas = mapa.todas(mapa.carregar(idioma))
    pronta = RAIZ / "conteudo" / CONTEUDO[idioma]
    partes = dados("comum")["aulas"]
    chaves = [c for lista in partes.values() for c in lista]
    if faltam := [c for c in chaves if c not in fichas or not (pronta / f"{c}.toml").exists()]:
        raise SystemExit(f"a página cita aulas que não existem: {faltam}")
    pasta = raiz + TEXTOS["pasta_aulas"][idioma]
    return {
        p: [(fichas[c].numero, fichas[c].titulo, f"{pasta}/{fichas[c].arquivo}") for c in lista]
        for p, lista in partes.items()
    }


class Pagina:
    """Uma página em uma língua. `g` é o gerador do curso, de onde vêm a moldura e o texto rico."""

    def __init__(self, idioma: str, g: ModuleType) -> None:
        self.i, self.g, self.d, self.c = idioma, g, dados(idioma), dados("comum")
        self.raiz = "" if idioma == "en" else "../"
        self.aulas = aulas(idioma, self.raiz)

    def t(self, chave: str, **valores: object) -> str:
        texto = FIXOS[chave][self.i]
        return self.g.e(texto.format(**valores) if valores else texto)

    # Peças que se repetem

    def selo(self, tipo: str, texto: str) -> str:
        return f'<div class="of-nota {tipo}"><span class="of-selo">{self.t(tipo)}</span>{self.g.rico(texto)}</div>'

    def titulo(self, texto: str) -> str:
        """Título de um trecho que vem da prática da autora, com a etiqueta logo abaixo."""
        return f'<h3>{self.g.e(texto)}</h3><p class="of-origem"><span class="of-selo modelo">{self.t("modelo")}</span></p>'

    def tabela(self, cab: list[str], linhas: list[list[str]], marca: str = "opcoes") -> str:
        """No celular cada linha vira um cartão, e o nome da coluna aparece em cada parte."""
        e, r = self.g.e, self.g.linha_rica
        corpo = "".join(
            f'<tr><th scope="row">{r(x[0])}</th>'
            + "".join(
                f'<td data-r="{e(c)}">{r(v)}</td>' for c, v in zip(cab[1:], x[1:], strict=True)
            )
            + "</tr>"
            for x in linhas
        )
        topo = "".join(f'<th scope="col">{e(c)}</th>' for c in cab)
        return f'<div class="rola"><table class="{marca}"><thead><tr>{topo}</tr></thead><tbody>{corpo}</tbody></table></div>'

    def lista(self, itens: list[list[str]]) -> str:
        e, r = self.g.e, self.g.linha_rica
        partes = "".join(f"<li><strong>{e(a)}.</strong> {r(b)}</li>" for a, b in itens)
        return f'<ul class="of-lista">{partes}</ul>'

    def figura(self, svg: str, titulo: str, como: str) -> str:
        e = self.g.e
        return f'<figure class="visual"><div class="arte">{svg}</div><figcaption><strong>{e(titulo)}</strong>{e(como)}</figcaption></figure>'

    def svg(self, altura: int, alt: str, miolo: str) -> str:
        return f'<svg viewBox="0 0 400 {altura}" role="img" aria-label="{self.g.e(alt)}" font-family="system-ui,sans-serif" font-size="15"><rect width="400" height="{altura}" fill="#0f1419"/>{miolo}</svg>'

    def letra(self, x: float, y: float, texto: str, cor: str = "#e6edf3", extra: str = "") -> str:
        return f'<text x="{x:g}" y="{y:g}" fill="{cor}" {extra}>{self.g.e(texto)}</text>'

    def para_aprofundar(self, parte: str) -> str:
        itens = "".join(
            f'<li><a href="{url}">{self.t("aula", n=n)}: {self.g.e(titulo)}</a></li>'
            for n, titulo, url in self.aulas[parte]
        )
        return f'<aside class="of-aulas" aria-label="{self.t("aulas")}"><h3>{self.t("aulas")}</h3><ul>{itens}</ul></aside>'

    def parte(self, nome: str, miolo: str) -> str:
        d, n = self.d[nome], PARTES.index(nome) + 1
        return f'<section class="passo" id="{nome}"><h2><span class="ordem">{n}</span>{self.g.e(d["titulo"])}</h2>{self.g.rico(d["intro"])}{miolo}{self.para_aprofundar(nome)}</section>'

    # 1. Um dia, por papel

    def faixas(self, horas: list[list]) -> str:
        """O dia em quatro faixas, uma por tipo de trabalho, com o número de cada item."""
        esq, por_hora = 92, 298 / 9
        pecas, alt = [], []
        for i, tipo in enumerate(CORES):
            y = 12 + i * 34
            pecas.append(f'<rect x="{esq}" y="{y}" width="298" height="28" rx="5" fill="#17202c"/>')
            pecas.append(self.letra(8, y + 19, FIXOS[tipo][self.i], CORES[tipo]))
        for n, (inicio, minutos, tipo) in enumerate(horas, 1):
            h, m = map(int, inicio.split(":"))
            x, largo = esq + (h + m / 60 - 9) * por_hora, minutos / 60 * por_hora
            y = 12 + list(CORES).index(tipo) * 34
            pecas.append(
                f'<rect x="{x + 0.5:.1f}" y="{y}" width="{largo - 1:.1f}" height="28" rx="4" fill="{CORES[tipo]}"/>'
            )
            pecas.append(
                self.letra(
                    round(x + largo / 2, 1),
                    y + 19,
                    str(n),
                    "#0f1419",
                    'text-anchor="middle" font-weight="700"',
                )
            )
            alt.append(
                f"{n}: {inicio}, {FIXOS[tipo][self.i].lower()}, {FIXOS['minutos'][self.i].format(n=minutos)}"
            )
        for h in (9, 12, 15, 18):
            ancora = {9: "start", 18: "end"}.get(h, "middle")
            pecas.append(
                self.letra(
                    round(esq + (h - 9) * por_hora, 1),
                    166,
                    f"{h}h" if self.i == "pt" else f"{h:02d}:00",
                    "#a9b7c6",
                    f'text-anchor="{ancora}"',
                )
            )
        return self.svg(176, FIXOS["dia_alt"][self.i].format(itens="; ".join(alt)), "".join(pecas))

    def tempo(self, minutos: int) -> str:
        h, m = divmod(minutos, 60)
        if self.i == "pt":
            return f"{h}h{m:02d}" if m else f"{h} horas"
        return f"{h} h {m:02d} min" if m else f"{h} hours"

    def um_dia(self, papel: str) -> str:
        e, r, p, horas = (
            self.g.e,
            self.g.linha_rica,
            self.d["dia"]["papeis"][papel],
            self.c["dias"][papel],
        )
        fala = sum(m for _, m, tipo in horas if tipo in ("ouvir", "escrever"))
        titulo = FIXOS["dia_figura"][self.i].format(
            parte=self.tempo(fala), total=self.tempo(sum(m for _, m, _ in horas))
        )
        lista = "".join(
            f'<li><p class="of-hora"><time>{inicio}</time> <span class="of-tipo {tipo}">{self.t(tipo)}</span></p><h4>{e(nome)}</h4><p>{r(texto)}</p></li>'
            for (inicio, _, tipo), (nome, texto) in zip(horas, p["horas"], strict=True)
        )
        resumo = "".join(
            f"<div><dt>{self.t(k)}</dt><dd>{r(x)}</dd></div>"
            for k, x in zip(("decidiu", "escreveu", "ouviu"), p["resumo"], strict=True)
        )
        nota = self.g.rico(p["nota"]) if "nota" in p else ""
        return f"""<section class="of-dia" id="dia-{papel}" aria-labelledby="h-{papel}"><h3 id="h-{papel}">{e(p["nome"])}: {self.t("segunda", quem=p["quem"])}</h3>
<p><strong>{self.t("olha")}:</strong> {e(p["olha"])}.</p>{self.figura(self.faixas(horas), titulo, FIXOS["dia_como"][self.i])}
<ol class="of-horas">{lista}</ol><dl class="of-resumo">{resumo}</dl><p><strong>{self.t("bom")}:</strong> {e(p["bom"])}</p>{nota}</section>"""

    def dia(self) -> str:
        d = self.d["dia"]
        botoes = "".join(
            f'<label><input type="radio" name="papel" value="{p}"{" checked" if not n else ""}><span>{self.g.e(d["papeis"][p]["nome"])}</span></label>'
            for n, p in enumerate(PAPEIS)
        )
        cab = [FIXOS[k][self.i] for k in ("papel", "pergunta", "decide", "nao")]
        linhas = [
            [f"{x['nome']} ({x['quem']})", x["pergunta"], x["decide"], x["nao"]]
            for x in (d["papeis"][p] for p in PAPEIS)
        ]
        return self.parte("dia", f"""{self.selo("pesquisa", d["pesquisa"])}
<fieldset class="of-papeis" data-js hidden><legend>{self.t("escolha_papel")}</legend><div class="of-fila">{botoes}</div></fieldset>
{"".join(map(self.um_dia, PAPEIS))}
<h3>{self.g.e(d["comparar"])}</h3>{self.g.rico(d["comparar_texto"])}{self.tabela(cab, linhas)}
{self.titulo(d["acoes_titulo"])}{self.g.rico(d["acoes_texto"])}{self.tabela(d["acoes_cab"], d["acoes"])}
{self.titulo(d["reuniao_titulo"])}{self.lista(d["reuniao"])}""")  # fmt: skip

    # 2. A semana e os ciclos

    def semana(self) -> str:
        d, pecas = self.d["ritmo"], []
        for i, k in enumerate(("manha", "tarde")):
            pecas.append(self.letra(172 + i * 151, 20, d[k], "#a9b7c6", 'text-anchor="middle"'))
        for n, (dia, tipos) in enumerate(zip(d["dias"], self.c["semana"]["blocos"], strict=True)):
            y = 32 + n * 42
            pecas.append(self.letra(6, y + 23, dia[0], "#e6edf3", 'font-weight="700"'))
            for i, tipo in enumerate(tipos):
                x, cor = (
                    99 + i * 151,
                    {"propria": "#facc15", "conversa": "#6aaeff"}[tipo],
                )
                pecas.append(
                    f'<rect x="{x}" y="{y}" width="147" height="36" rx="6" fill="#17202c" stroke="{cor}" stroke-width="1.5"/>'
                )
                pecas.append(
                    self.letra(x + 7, y + 23, FIXOS[tipo][self.i], cor, 'font-weight="700"')
                )
                pecas.append(self.letra(x + 23, y + 23, dia[1 + i], extra='font-size="14.5"'))
        return self.svg(248, d["figura_alt"], "".join(pecas))

    def ritmo(self) -> str:
        d = self.d["ritmo"]

        return self.parte("ritmo", f"""{self.figura(self.semana(), d["figura"], d["figura_como"])}
{self.lista([(x[0], x[3]) for x in d["dias"]])}{self.selo("modelo", d["regra"])}
{self.titulo(d["bola_titulo"])}{self.g.rico(d["bola_texto"])}{self.tabela(d["bola_cab"], d["bola"])}
{self.titulo(d["carga_titulo"])}{self.g.rico(d["carga"])}
{self.titulo(d["datas_titulo"])}{self.g.rico(d["datas_texto"])}{self.tabela(d["datas_cab"], d["datas"])}
{self.titulo(d["ciclos_titulo"])}{self.tabela(d["ciclos_cab"], d["ciclos"])}
{self.titulo(d["forum_titulo"])}{self.lista(d["forum"])}
{self.titulo(d["documento_titulo"])}{self.g.rico(d["documento"])}""")  # fmt: skip

    # 3. Os cinco níveis

    def barras(self) -> str:
        d, pecas = self.d["niveis"], []
        for n, x in enumerate(d["lista"], 1):
            y, largo = 10 + (5 - n) * 44, 212 + (n - 1) * 42
            pecas.append(
                f'<rect x="10" y="{y}" width="{largo}" height="38" rx="7" fill="#17202c" stroke="#facc15" stroke-width="1.5"/>'
            )
            pecas.append(
                self.letra(24, y + 25, str(n), "#facc15", 'font-weight="700" font-size="18"')
            )
            pecas.append(self.letra(46, y + 24, x["nome"], extra='font-weight="700"'))
            pecas.append(self.letra(largo, y + 24, x["alcance"], "#a9b7c6", 'text-anchor="end"'))
        return self.svg(232, d["figura_alt"], "".join(pecas))

    def escolher(self, nome: str, pergunta: str, opcoes: list[str]) -> str:
        itens = "".join(
            f'<label><input type="radio" name="{nome}" value="{n}"><span>{self.g.e(x)}</span></label>'
            for n, x in enumerate(opcoes, 1)
        )
        return f"<fieldset><legend>{self.g.e(pergunta)}</legend>{itens}</fieldset>"

    def niveis(self) -> str:
        d, e, r = self.d["niveis"], self.g.e, self.g.linha_rica
        linhas = [
            [f"{n}. {x['nome']}", x["assina"], x["exige"], x["exemplo"]]
            for n, x in enumerate(d["lista"], 1)
        ]
        matriz = [
            [a, *(str(nivel(n, v)) for v in (1, 2, 3))] for n, a in enumerate(d["alcances"], 1)
        ]
        cab = [
            FIXOS["alcance"][self.i],
            *(
                f"{FIXOS['desfaz'][self.i]} {x}" if x != d["matriz_curto"][2] else x.capitalize()
                for x in d["matriz_curto"]
            ),
        ]
        cartoes = []
        for n, (x, (alcance, volta)) in enumerate(
            zip(d["decisoes"], self.c["decisoes"]["casos"], strict=True), 1
        ):
            certo = nivel(alcance, volta)
            botoes = "".join(
                f'<button type="button" data-nivel="{k}" aria-pressed="false" aria-label="{self.t("nivel")} {k}">{k}</button>'
                for k in range(1, 6)
            )
            cartoes.append(f"""<li class="of-caso" data-certo="{certo}"><h4>{self.t("decisao_n", n=n)}</h4><p>{r(x["texto"])}</p>
<div class="of-fila" role="group" aria-label="{self.t("seu_nivel")}, {self.t("decisao_n", n=n)}" data-js hidden>{botoes}</div><p class="of-volta" aria-live="polite"></p>
<details class="esconde"><summary>{self.t("ver")}<span class="of-sr">, {self.t("decisao_n", n=n)}</span></summary><div><p><strong>{self.t("nivel")} {certo}, {e(d["lista"][certo - 1]["nome"])}.</strong> {r(x["porque"])}</p></div></details></li>""")
        return self.parte("niveis", f"""{self.figura(self.barras(), d["figura"], d["figura_como"])}
{self.tabela(d["cab"], linhas)}{self.selo("modelo", d["diferenca"])}
<h3>{e(d["seletor_titulo"])}</h3>
<div class="palco of-seletor" data-js hidden><p>{e(d["seletor_texto"])}</p>{self.escolher("alcance", d["alcance_p"], d["alcances"])}{self.escolher("volta", d["volta_p"], d["voltas"])}
<div class="of-resultado" aria-live="polite"><p>{self.t("responda")}</p></div></div>
<h4>{e(d["matriz_titulo"])}</h4>{self.tabela(cab, matriz, "of-matriz")}
{self.selo("pesquisa", d["pesquisa"])}{self.selo("limite", d["limite"])}
<h3>{e(d["decisoes_titulo"])}</h3>{self.g.rico(d["decisoes_texto"])}<ol class="of-casos">{"".join(cartoes)}</ol>""")  # fmt: skip

    # 4. Trabalhar sem cargo de chefia

    def quadro(self) -> str:
        q = self.d["influencia"]["quadro"]
        pecas = [
            self.letra(150 + i * 164, 20, q[2 + i], "#a9b7c6", 'text-anchor="middle"')
            for i in (0, 1)
        ]
        for n, texto in enumerate(q[4:]):
            coluna, linha = n % 2, n // 2
            x, y, destaque = 70 + coluna * 164, 32 + linha * 104, n == 1
            pecas.append(
                f'<rect x="{x}" y="{y}" width="158" height="98" rx="8" fill="{"#12291f" if destaque else "#17202c"}" stroke="{"#34d399" if destaque else "#4a5a6e"}" stroke-width="{2 if destaque else 1}"/>'
            )
            partes = texto.split("|")
            for k, parte in enumerate(partes):
                pecas.append(
                    self.letra(
                        x + 79,
                        y + 54 + (k - (len(partes) - 1) / 2) * 20,
                        parte,
                        extra='text-anchor="middle"',
                    )
                )
        for linha in (0, 1):
            y = 32 + linha * 104 + 49
            palavras = q[linha].split(" ")
            pecas += [
                self.letra(4, y + 5 + (k - (len(palavras) - 1) / 2) * 19, p, "#a9b7c6")
                for k, p in enumerate(palavras)
            ]
        return self.svg(244, self.d["influencia"]["quadro_alt"], "".join(pecas))

    def influencia(self) -> str:
        d, e, r = self.d["influencia"], self.g.e, self.g.linha_rica
        cenas = []
        for n, (x, tipos) in enumerate(
            zip(d["cenas"], self.c["cenas"]["respostas"], strict=True), 1
        ):
            saidas = "".join(
                f'<details class="esconde"><summary>{e(fala)}</summary><div><p><span class="of-selo {tipo}">{self.t(tipo + "_r")}</span> {r(volta)}</p></div></details>'
                for (fala, volta), tipo in zip(x["respostas"], tipos, strict=True)
            )
            cenas.append(
                f'<section class="of-cena"><h4>{self.t("cena_n", n=n)}: {e(x["titulo"])}</h4><p>{r(x["texto"])}</p>{saidas}</section>'
            )
        frases = "".join(f"<div><dt>{e(a)}</dt><dd>{r(b)}</dd></div>" for a, b in d["frases"])
        return self.parte("influencia", f"""{self.selo("pesquisa", d["pesquisa"])}
{self.titulo(d["modos_titulo"])}{self.tabela(d["modos_cab"], d["modos"])}{self.g.rico(d["modos_nota"])}
{self.titulo(d["quadro_titulo"])}{self.figura(self.quadro(), d["quadro_titulo"], d["quadro_como"])}{self.g.rico(d["quadro_texto"])}
{self.titulo(d["conflitos_titulo"])}{self.g.rico(d["conflitos_texto"])}{self.tabela(d["conflitos_cab"], d["conflitos"])}
{self.titulo(d["meu_titulo"])}{self.g.rico(d["meu_texto"])}{self.tabela(d["meu_cab"], d["meu"])}
{self.titulo(d["neutro_titulo"])}{self.g.rico(d["neutro"])}
{self.titulo(d["frases_titulo"])}{self.g.rico(d["frases_texto"])}<dl class="of-frases">{frases}</dl>
<h3>{e(d["cenas_titulo"])}</h3>{self.g.rico(d["cenas_texto"])}{"".join(cenas)}""")  # fmt: skip

    # 5. Os primeiros 90 dias

    def linha(self) -> str:
        d = self.d["noventa"]
        pecas = ['<path d="M122 26V246" stroke="#4a5a6e" stroke-width="3"/>']
        for n, (quando, nome, _) in enumerate(d["marcos"]):
            y = 26 + n * 44
            pecas.append(
                f'<circle cx="122" cy="{y}" r="9" fill="#0f1419" stroke="#34d399" stroke-width="4"/>'
            )
            pecas.append(
                self.letra(102, y + 5, quando, "#34d399", 'text-anchor="end" font-weight="700"')
            )
            pecas.append(self.letra(146, y + 5, nome, extra='font-size="16"'))
        return self.svg(272, d["figura_alt"], "".join(pecas))

    def noventa(self) -> str:
        d, e, r = self.d["noventa"], self.g.e, self.g.linha_rica
        marcos = "".join(
            f'<li><h3><span class="of-quando">{e(a)}</span> {e(b)}</h3><p>{r(c)}</p></li>'
            for a, b, c in d["marcos"]
        )
        return self.parte("noventa", f"""{self.figura(self.linha(), d["figura"], d["figura_como"])}<ol class="of-marcos">{marcos}</ol>
{self.selo("modelo", d["limite"])}{self.selo("pesquisa", d["pesquisa"])}
{self.titulo(d["ausencia_titulo"])}{self.g.rico(d["ausencia"])}""")  # fmt: skip

    # 6. A ficha da semana

    def ficha(self) -> str:
        d, e = self.d["ficha"], self.g.e
        campos = "".join(
            f'<div><label for="f-{c}">{e(nome)}</label><p id="a-{c}">{e(ajuda)}</p><textarea id="f-{c}" name="{c}" rows="3" aria-describedby="a-{c}" autocomplete="off"></textarea></div>'
            for c, (nome, ajuda) in zip(self.c["ficha"]["campos"], d["campos"], strict=True)
        )
        return self.parte("ficha", f"""<div class="of-nota aviso" id="aviso-ficha">{self.g.rico(d["aviso"])}</div><noscript><p>{e(d["sem_js"])}</p></noscript>
<form class="of-ficha" aria-describedby="aviso-ficha">{campos}<div class="controles" data-js hidden><button type="button" data-apagar>{self.t("apagar")}</button><p class="of-volta" role="status"></p></div></form>""")  # fmt: skip

    # A página

    def fontes(self) -> str:
        e, itens = self.g.e, []
        for comum, x in zip(self.c["fontes"], self.d["fontes"], strict=True):
            tipo = (
                FIXOS[comum["tipo"]][self.i]
                if comum["tipo"] in FIXOS
                else TEXTOS[comum["tipo"]][self.i]
            )
            itens.append(
                f'<li><span class="rotulo">{e(tipo)}</span><a href="{e(comum["url"])}">{e(x["texto"])}</a><small>{e(x["apoia"])}</small></li>'
            )
        return f'<section class="passo" id="fontes"><h2>{self.t("fontes")}</h2><p>{self.t("consulta")}</p><ul class="fontes">{"".join(itens)}</ul></section>'

    def programa(self) -> str:
        """O que o programa da página precisa saber. Os textos saem daqui, nas duas línguas."""
        chaves = (
            "nivel",
            "responda",
            "pelo_alcance",
            "subiu",
            "teto",
            "certo",
            "quase",
            "guardado",
            "sem_guarda",
            "confirma",
            "apagado",
        )
        d = self.d["niveis"]
        valor = {
            "t": {k: FIXOS[k][self.i] for k in chaves},
            "cab": d["cab"][1:3],
            "niveis": [[x["nome"], x["assina"], x["exige"]] for x in d["lista"]],
            "regra": [[nivel(a, v) for v in (1, 2, 3)] for a in range(1, 6)],
        }
        texto = json.dumps(valor, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
        return f'<script type="application/json" id="of-dados">{texto}</script>'

    def html(self) -> str:
        d, e, r = self.d, self.g.e, self.g.linha_rica
        menu = "".join(f'<li><a href="#{p}">{e(d[p]["titulo"])}</a></li>' for p in PARTES)
        gente = "".join(
            f"<li><strong>{e(a)}</strong>, {e(b)}</li>" for a, b in d["caso"]["pessoas"]
        )
        miolo = f"""<div class="oficio"><header class="abre"><p class="trilho">{e(d["lema"])}</p><h1>{self.t("titulo")}</h1><p class="objetivo">{e(d["objetivo"])}</p></header>
<nav class="indice" aria-label="{self.t("partes")}"><ol>{menu}</ol></nav>
<ul class="of-legenda"><li><span class="of-selo modelo">{self.t("modelo")}</span> {r(d["modelo"])}</li><li><span class="of-selo pesquisa">{self.t("pesquisa")}</span> {r(d["pesquisa"])}</li></ul>
<section class="passo" id="caso"><h2>{e(d["caso"]["titulo"])}</h2>{self.g.rico(d["caso"]["texto"])}<h3>{self.t("gente")}</h3><ul class="of-gente">{gente}</ul></section>
{"".join(getattr(self, p)() for p in PARTES)}{self.fontes()}</div>{self.programa()}"""
        outra = PAGINA["pt" if self.i == "en" else "en"]
        saida = self.g.casca(
            FIXOS["titulo"][self.i], FIXOS["descricao"][self.i], miolo, self.raiz, outra
        )
        saida = saida.replace(
            "</head>",
            f'<link rel="stylesheet" href="{self.raiz}assets/css/oficio.css">\n</head>',
            1,
        )
        return saida.replace(
            "</body>",
            f'<script src="{self.raiz}assets/js/oficio.js"></script>\n</body>',
            1,
        )


def pagina(idioma: str) -> str:
    # A moldura é a do curso. O import fica aqui porque gerar.py também importa este arquivo.
    import gerar

    antes = gerar.IDIOMA
    gerar.usar(idioma)
    try:
        return Pagina(idioma, gerar).html()
    finally:
        gerar.usar(antes)


def paginas() -> dict[Path, str]:
    return {RAIZ / PAGINA[i]: pagina(i) for i in IDIOMAS}


def main() -> None:
    novas = paginas()
    if "--conferir" in sys.argv:
        velhas = [
            p.name for p, x in novas.items() if not p.exists() or p.read_text(encoding="utf-8") != x
        ]
        sys.exit(f"Desatualizadas: {velhas}" if velhas else 0)
    for caminho, texto in novas.items():
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(texto, encoding="utf-8")
    print(f"{len(novas)} páginas do trabalho de arquitetura geradas")


if __name__ == "__main__":
    main()
