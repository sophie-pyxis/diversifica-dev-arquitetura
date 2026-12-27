"""Uma resposta possível para cada exercício. Tente antes de abrir."""


def copias_da_caixa():
    """Caderno 2."""
    caixa = [
        {"titulo": "Mar aberto", "copias": 2},
        {"titulo": "Contos do rio", "copias": 1},
        {"titulo": "Atlas de aves", "copias": 5},
    ]
    caixa.pop(0)
    caixa.append({"titulo": "Receitas de feira", "copias": 3})
    total = 0
    for doacao in caixa:
        total = total + doacao["copias"]
    return total


def frequencia(veio, ensaios):
    """Caderno 3, passo 1."""
    if ensaios == 0:
        return 0
    return 100 * veio / ensaios


def grupo(porcentagem):
    """Caderno 3, passo 2."""
    if porcentagem >= 80:
        return "firme"
    if porcentagem >= 50:
        return "atenção"
    return "conversar"


def contar_grupos(presencas):
    """Caderno 3, passo 3."""
    contagem = {"firme": 0, "atenção": 0, "conversar": 0}
    for dados in presencas.values():
        nome = grupo(frequencia(dados["veio"], dados["ensaios"]))
        contagem[nome] = contagem[nome] + 1
    return contagem


class Oficina:
    """Caderno 4."""

    def __init__(self):
        self.pecas = []

    def receber(self, peca, dias):
        if dias < 0:
            raise ValueError("o prazo não pode ser negativo")
        self.pecas.append((dias, peca))

    def proxima(self):
        if not self.pecas:
            return None
        escolhida = self.pecas[0]
        for candidata in self.pecas:
            if candidata[0] < escolhida[0]:  # no empate, fica a que chegou antes
                escolhida = candidata
        self.pecas.remove(escolhida)
        return escolhida[1]

    def quantas(self):
        return len(self.pecas)
