"""Fórmula gravada por script pode perder a barra: \\times vira tabulação + "imes"."""

import re
from pathlib import Path

CONTEUDO = Path(__file__).parents[1] / "conteudo"

INVISIVEL = re.compile(r"[\x00-\x08\x0b-\x1f\t]")


def test_sem_caractere_de_controle():
    ruins = []
    for f in sorted([*CONTEUDO.rglob("*.md"), *CONTEUDO.rglob("*.toml")]):
        texto = f.read_text(encoding="utf-8")
        if achado := INVISIVEL.search(texto):
            trecho = texto[max(0, achado.start() - 30) : achado.end() + 20]
            ruins.append(f"{f.name}: {trecho!r}")
    assert not ruins, "\n".join(ruins)
