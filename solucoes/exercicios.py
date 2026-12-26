"""Uma solução possível para os exercícios. Tente resolver antes de abrir."""

from __future__ import annotations

from collections import Counter
from dataclasses import dataclass

URGENCIAS = ("alta", "média", "baixa")


def total_do_carrinho(carrinho: list[dict]) -> float:
    """Aula 2."""
    return round(sum(item["quantidade"] * item["preco_unitario"] for item in carrinho), 2)


def taxas_de_conversao(canais: dict[str, dict[str, int]]) -> dict[str, float]:
    """Aula 3, parte 1. Um canal sem visitas tem taxa zero, e não um erro."""
    return {
        nome: round(100 * c["conversoes"] / c["visitas"], 2) if c["visitas"] else 0.0
        for nome, c in canais.items()
    }


def classificar(taxa: float) -> str:
    """Aula 3, parte 2."""
    if taxa > 10:
        return "Excelente"
    return "Bom" if taxa >= 5 else "Precisa Melhorar"


def resumo(taxas: dict[str, float]) -> Counter:
    """Aula 3, parte 3."""
    return Counter(classificar(taxa) for taxa in taxas.values())


@dataclass(frozen=True)
class Paciente:
    """Aula 4."""

    nome: str
    idade: int
    urgencia: str

    def __post_init__(self) -> None:
        if self.urgencia not in URGENCIAS:
            raise ValueError(f"urgência deve ser uma de {URGENCIAS}")


class FilaHospital:
    """Aula 4. Ordem: urgência, depois idosos, depois quem chegou primeiro."""

    def __init__(self) -> None:
        self._pacientes: list[Paciente] = []

    def adicionar_paciente(self, paciente: Paciente) -> None:
        self._pacientes.append(paciente)

    def ordem(self) -> list[Paciente]:
        # sorted() mantém a ordem de chegada quando há empate.
        return sorted(self._pacientes, key=lambda p: (URGENCIAS.index(p.urgencia), p.idade < 60))

    def proximo_paciente(self) -> Paciente | None:
        if not self._pacientes:
            return None
        proximo = self.ordem()[0]
        self._pacientes.remove(proximo)
        return proximo
