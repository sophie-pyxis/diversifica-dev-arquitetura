"""Lê o mapa do curso (conteudo/curriculo) e devolve níveis, blocos e aulas."""

from __future__ import annotations

import json
import re
import unicodedata
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
CURRICULO = RAIZ / "conteudo" / "curriculo"


@dataclass
class Aula:
    chave: str
    titulo: str
    objetivo: str
    secoes: list[str]
    artigos: list[int]
    nivel: int
    bloco: str
    numero: int = 0
    tipo: str = ""
    pre: list[str] = field(default_factory=list)
    depois: list[str] = field(default_factory=list)

    @property
    def arquivo(self) -> str:
        texto = unicodedata.normalize("NFKD", self.titulo).encode("ascii", "ignore").decode()
        return f"{self.numero:03d}-{re.sub(r'[^a-z0-9]+', '-', texto.lower()).strip('-')}.html"

    @property
    def capitulos(self) -> list[str]:
        return list(dict.fromkeys(s.split(".")[0] for s in self.secoes))


@dataclass
class Nivel:
    numero: int
    titulo: str
    promessa: str
    aulas: list[Aula] = field(default_factory=list)


def _lista(texto: str) -> list[str]:
    return [p.strip() for p in texto.split(",") if p.strip()]


@cache
def traducao(numero: int) -> dict[str, tuple[str, str]]:
    """Título e objetivo em inglês. O nível usa a chave "#" e cada bloco usa a sua posição."""
    saida, blocos = {}, 0
    for linha in (CURRICULO / "en" / f"{numero:02d}.txt").read_text(encoding="utf-8").splitlines():
        if linha.startswith("## "):
            saida[f"## {blocos}"] = (linha[3:].split("|")[0].strip(), "")
            blocos += 1
        elif linha.startswith("# "):
            saida["#"] = (linha[2:].strip(), "")
        elif linha.startswith("> "):
            saida["#"] = (saida["#"][0], linha[2:].strip())
        elif linha.startswith("["):
            chave, resto = re.match(r"\[(\S+?)\] (.*)", linha).groups()
            titulo, objetivo = (p.strip() for p in resto.split("|")[:2])
            saida[chave] = (titulo, objetivo)
    return saida


def carregar(idioma: str = "pt") -> list[Nivel]:
    niveis: list[Nivel] = []
    anterior: dict[str, str] = {}
    total = 0
    for caminho in sorted(CURRICULO.glob("[0-9][0-9].txt")):
        nivel = Nivel(int(caminho.stem), "", "")
        bloco, tipo, ultima = "", "", None
        for linha in caminho.read_text(encoding="utf-8").splitlines():
            if linha.startswith("## "):
                bloco, tipo = (p.strip() for p in linha[3:].split("|"))
                ultima = None
            elif linha.startswith("# "):
                nivel.titulo = linha[2:].strip()
            elif linha.startswith("> "):
                nivel.promessa = linha[2:].strip()
            elif linha.startswith("["):
                chave, resto = re.match(r"\[(\S+?)\] (.*)", linha).groups()
                titulo, objetivo, secoes, artigos, *proprio = (p.strip() for p in resto.split("|"))
                total += 1
                aula = Aula(
                    chave, titulo, objetivo, _lista(secoes),
                    [int(n) for n in _lista(artigos)], nivel.numero, bloco, total, proprio[0] if proprio else tipo,
                )  # fmt: skip
                if ultima:
                    anterior[chave] = ultima
                ultima = chave
                nivel.aulas.append(aula)
        niveis.append(nivel)

    if idioma == "en":
        for nivel in niveis:
            ingles = traducao(nivel.numero)
            nivel.titulo, nivel.promessa = ingles["#"]
            blocos = list(dict.fromkeys(a.bloco for a in nivel.aulas))
            for aula in nivel.aulas:
                aula.titulo, aula.objetivo = ingles[aula.chave]
                aula.bloco = ingles[f"## {blocos.index(aula.bloco)}"][0]

    extras: dict[str, list[str]] = {}
    adiante: dict[str, list[str]] = {}
    for linha in (CURRICULO / "prereqs.txt").read_text(encoding="utf-8").splitlines():
        if linha and not linha.startswith("#"):
            chave, lista = linha.split(":")
            antes, _, depois = lista.partition(">")
            extras[chave], adiante[chave] = antes.split(), depois.split()
    fim_do_nivel = {n.numero: n.aulas[-1].chave for n in niveis}
    for nivel in niveis:
        for aula in nivel.aulas:
            pre = ([anterior[aula.chave]] if aula.chave in anterior else []) + extras.get(
                aula.chave, []
            )
            # O primeiro assunto de um nível parte do projeto do nível anterior.
            if not pre and nivel.numero > 1:
                pre = [fim_do_nivel[nivel.numero - 1]]
            aula.pre, aula.depois = list(dict.fromkeys(pre)), adiante.get(aula.chave, [])
    return niveis


def todas(niveis: list[Nivel] | None = None) -> dict[str, Aula]:
    return {a.chave: a for n in (niveis or carregar()) for a in n.aulas}


def artigos() -> list[dict]:
    return json.loads((RAIZ / "conteudo" / "artigos.json").read_text(encoding="utf-8"))


def imagens() -> list[dict]:
    """Ilustrações dos artigos da autora e a aula em que cada uma entra."""
    caminho = RAIZ / "conteudo" / "imagens.json"
    return json.loads(caminho.read_text(encoding="utf-8")) if caminho.exists() else []


def manual() -> dict:
    return json.loads((RAIZ / "conteudo" / "manual.json").read_text(encoding="utf-8"))


def cobertura(fichas: dict[str, Aula] | None = None) -> tuple[dict, dict]:
    """Quais aulas cobrem cada seção e cada bloco do manual."""
    dados = json.loads((RAIZ / "conteudo" / "cobertura.json").read_text(encoding="utf-8"))
    secoes: dict[str, list[str]] = {s: [] for s in dados["secoes"]}
    blocos: dict[str, list[str]] = {b: [] for b in dados["blocos"]}
    for aula in (fichas or todas()).values():
        for ref in aula.secoes:
            if ref in blocos:
                blocos[ref].append(aula.chave)
                ref = ref.rsplit(".", 1)[0]
            if aula.chave not in secoes[ref]:
                secoes[ref].append(aula.chave)
    for secao, chave in dados["recorrentes"].items():
        secoes[secao].append(chave)
    for bloco, aulas in blocos.items():
        aulas += [] if aulas else secoes[bloco.rsplit(".", 1)[0]]
    return secoes, blocos
