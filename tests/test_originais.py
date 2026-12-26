"""As aulas precisam funcionar do começo ao fim, e os erros de propósito precisam falhar."""

import json
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).parents[1] / "originais"
sys.path.insert(0, str(RAIZ / "solucoes"))

from exercicios import (  # noqa: E402
    FilaHospital,
    Paciente,
    resumo,
    taxas_de_conversao,
    total_do_carrinho,
)


@pytest.mark.parametrize("aula", sorted((RAIZ / "aulas").glob("*.ipynb")), ids=lambda p: p.stem)
def test_a_aula_roda_na_ordem(aula):
    espaco = {}
    for celula in json.loads(aula.read_text(encoding="utf-8"))["cells"]:
        if celula["cell_type"] != "code":
            continue
        codigo = "".join(celula["source"])
        if "erro-de-proposito" in celula["metadata"].get("tags", []):
            with pytest.raises(SyntaxError):
                compile(codigo, aula.name, "exec")
        else:
            exec(compile(codigo, aula.name, "exec"), espaco)


def test_carrinho():
    assert total_do_carrinho([{"quantidade": 3, "preco_unitario": 1.5}]) == 4.5


def test_conversao_e_resumo():
    canais = {
        "Eventos": {"visitas": 2000, "conversoes": 250},
        "Blog": {"visitas": 14000, "conversoes": 560},
        "Novo": {"visitas": 0, "conversoes": 0},
    }
    taxas = taxas_de_conversao(canais)
    assert taxas == {"Eventos": 12.5, "Blog": 4.0, "Novo": 0.0}
    assert resumo(taxas) == {"Excelente": 1, "Precisa Melhorar": 2}


def test_fila():
    fila = FilaHospital()
    chegada = [("Lucas", 50, "média"), ("Rui", 30, "alta"), ("Maria", 72, "alta")]
    for nome, idade, urgencia in chegada:
        fila.adicionar_paciente(Paciente(nome, idade, urgencia))
    assert [fila.proximo_paciente().nome for _ in range(3)] == ["Maria", "Rui", "Lucas"]
    assert fila.proximo_paciente() is None
