"""Os cadernos rodam do começo ao fim, os erros de propósito falham e as respostas estão certas."""

import importlib.util
import json
from pathlib import Path

import pytest

RAIZ = Path(__file__).parents[1] / "cadernos"


def abrir(caminho):
    ficha = importlib.util.spec_from_file_location(caminho.stem, caminho)
    modulo = importlib.util.module_from_spec(ficha)
    ficha.loader.exec_module(modulo)
    return modulo


@pytest.mark.parametrize(
    "caderno", sorted(RAIZ.glob("*/*.ipynb")), ids=lambda p: f"{p.parent.name}-{p.stem}"
)
def test_o_caderno_roda_na_ordem(caderno):
    espaco = {}
    for celula in json.loads(caderno.read_text(encoding="utf-8"))["cells"]:
        if celula["cell_type"] != "code":
            continue
        codigo = "".join(celula["source"])
        if "erro-de-proposito" in celula["metadata"].get("tags", []):
            with pytest.raises(SyntaxError):
                compile(codigo, caderno.name, "exec")
        else:
            exec(compile(codigo, caderno.name, "exec"), espaco)


def test_ha_quatro_cadernos_em_cada_lingua():
    assert [len(list((RAIZ / lingua).glob("*.ipynb"))) for lingua in ("pt", "en")] == [4, 4]


@pytest.mark.parametrize("lingua", ["pt", "en"])
def test_respostas(lingua):
    if lingua == "pt":
        r = abrir(RAIZ / "pt" / "solucoes.py")
        total, contar, oficina = r.copias_da_caixa(), r.contar_grupos, r.Oficina()
        receber, proxima, quantas = oficina.receber, oficina.proxima, oficina.quantas
        veio, ensaios = "veio", "ensaios"
    else:
        r = abrir(RAIZ / "en" / "solutions.py")
        total, contar, oficina = r.copies_in_the_box(), r.count_groups, r.Workshop()
        receber, proxima, quantas = oficina.receive, oficina.next_item, oficina.waiting
        veio, ensaios = "came", "rehearsals"
    assert total == 9
    naipes = {
        n: {veio: v, ensaios: e}
        for n, v, e in [("s", 18, 20), ("c", 11, 20), ("t", 6, 20), ("b", 0, 0)]
    }
    assert list(contar(naipes).values()) == [1, 1, 2]
    for peca, dias in [("radio", 5), ("lamp", 2), ("clock", 2)]:
        receber(peca, dias)
    assert quantas() == 3
    assert [proxima() for _ in range(4)] == ["lamp", "clock", "radio", None]
    with pytest.raises(ValueError):
        receber("x", -1)
