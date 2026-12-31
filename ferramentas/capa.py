"""Desenha a capa do curso para os READMEs: a prancha dos nove degraus, nas duas línguas.

python ferramentas/capa.py   escreve assets/img/trilha.svg (inglês) e assets/img/trilha-pt.svg

O arco de cada degrau tem o tamanho do número de aulas dele. A fonte vai dentro do arquivo, porque
uma imagem de README não pode buscar nada de fora.
"""

import base64
from collections import Counter
from math import cos, pi, sin
from pathlib import Path

import prancha

RAIZ = Path(__file__).resolve().parents[1]
CORES = [
    "#8ab4ff",
    "#4fb3f6",
    "#22d3ee",
    "#2dd4bf",
    "#8fe06a",
    "#e2d44a",
    "#fbab3c",
    "#fb7f5b",
    "#ee79d8",
    "#d9cfc4",
]
FONTE = RAIZ / "assets/fontes/cormorant-garamond-latin-600-normal.woff2"
X, Y, R = 292, 240, 186
DESCRICAO = {
    "en": "A coloured ring with one arc for each of nine career steps, and a staircase that climbs from Intern to Director",
    "pt": "Um anel colorido com um arco para cada um dos nove degraus de carreira, e uma escada que sobe do Estágio à Diretoria",
}


def ponto(raio: float, a: float) -> str:
    """Ponto do anel; o ângulo zero fica no alto e cresce no sentido do relógio."""
    return f"{X + raio * sin(a):.1f} {Y - raio * cos(a):.1f}"


def arco(raio: float, a: float, b: float) -> str:
    return f"M{ponto(raio, a)}A{raio} {raio} 0 {int(b - a > pi)} 1 {ponto(raio, b)}"


def capa(idioma: str) -> str:
    """Devolve o desenho inteiro, com o anel à esquerda e a escada à direita."""
    conta = Counter(prancha.degrau_da_aula().values())
    total, folga, a, partes = sum(conta.values()), 0.035, 0.0, []
    for k in range(10):
        largura = 2 * pi * conta[k] / total
        partes.append((a + folga / 2, a + largura - folga / 2))
        a += largura
    o = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 480" width="1200" role="img" aria-labelledby="t d">',
        f'<title id="t">Sopa Architecture Formation</title><desc id="d">{DESCRICAO[idioma]}</desc>',
        "<style>@font-face{font-family:Cormorant;font-weight:600;src:url(data:font/woff2;base64,"
        + base64.b64encode(FONTE.read_bytes()).decode()
        + ") format('woff2')}text{font:600 24px Cormorant,Georgia,serif}"
        ".v{animation:v 5s ease-in-out infinite;animation-delay:var(--e)}@keyframes v{50%{opacity:.5}}"
        ".c{stroke-dasharray:3 60;animation:c 6s linear infinite;animation-delay:var(--e)}@keyframes c{to{stroke-dashoffset:-126}}"
        "@media(prefers-reduced-motion:reduce){.v{animation:none}.c,.luz{display:none}}</style>",
        '<defs><linearGradient id="n" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff7ed"/><stop offset="1" stop-color="#f3904f"/></linearGradient>'
        '<radialGradient id="h"><stop stop-color="#f97316" stop-opacity=".2"/><stop offset="1" stop-color="#f97316" stop-opacity="0"/></radialGradient></defs>',
        '<rect width="1200" height="480" rx="6" fill="#0b0a09"/><rect x=".5" y=".5" width="1199" height="479" rx="6" fill="none" stroke="#f97316" stroke-opacity=".6"/>'
        '<path d="M6.5 6.5H1193.5V473.5H6.5z" fill="none" stroke="#f97316" stroke-opacity=".3"/><path d="M13 13H1187V467H13z" fill="none" stroke="#faf6f1" stroke-opacity=".45"/>',
        "".join(
            f'<path d="M{x} {y - 4}l4 4-4 4-4-4z" fill="#0b0a09" stroke="#f97316"/>'
            for x in (13, 1187)
            for y in (13, 467)
        ),
        f'<circle cx="{X}" cy="{Y}" r="235" fill="url(#h)"/>',
        f'<g fill="none" stroke="#efe6dc"><circle cx="{X}" cy="{Y}" r="{R + 12}" stroke-opacity=".8"/><circle cx="{X}" cy="{Y}" r="{R - 33}" stroke-opacity=".8"/></g>',
    ]
    for i in range(10):
        for j in range(i + 1, 10):
            m, n = (sum(partes[i]) / 2, sum(partes[j]) / 2)
            m, n = m + (j - 4.5) * 0.012, n + (i - 4.5) * 0.012
            curva = f"M{ponto(R - 33, m)}Q{X} {Y} {ponto(R - 33, n)}"
            o.append(f'<path d="{curva}" fill="none" stroke="{CORES[i]}" stroke-opacity=".34"/>')
            if (i * 3 + j) % 4 == 0:
                o.append(
                    f'<path class="c" style="--e:-{(i + j) * 0.7:.1f}s" d="{curva}" fill="none" stroke="{CORES[j]}" stroke-width="2.4" stroke-linecap="round"/>'
                )
    for k, (de, ate) in enumerate(partes):
        passos = max(3, round((ate - de) / 0.021))
        tracos = "".join(
            f"M{ponto(R - 18, de + (ate - de) * t / passos)}L{ponto(R + 5, de + (ate - de) * t / passos)}"
            for t in range(passos + 1)
        )
        o.append(
            f'<g class="v" style="--e:-{k * 0.5}s" fill="none" stroke="{CORES[k]}"><path d="{tracos}" stroke-width="1.5"/><path d="{arco(R - 25, de, ate)}" stroke-width="5"/></g>'
        )
    # A escada: cada degrau sobe um pouco e avança um pouco. A luz passa por todos.
    caminho = []
    for k in range(9):
        x, y = 566 + k * 45, 432 - k * 42
        caminho.append(f"{x} {y}H{x + 45}")
        o.append(
            f'<path d="M{x} {y}H{x + 196}" stroke="{CORES[k]}" stroke-width="3"/><path d="M{x} {y}v14" stroke="{CORES[k]}" stroke-opacity=".5" stroke-width="3"/>'
            f'<text x="{x + 12}" y="{y - 10}" fill="{CORES[k]}">{prancha.nome_do_degrau(k, idioma)}</text>'
        )
    o.append(
        f'<circle class="luz" r="5" fill="#fff7ed"><animateMotion dur="9s" repeatCount="indefinite" path="M{"L".join(caminho)}"/></circle>'
    )
    for n, palavra in enumerate(("Sopa", "Architecture", "Formation")):
        o.append(
            f'<text x="566" y="{84 + n * 46}" style="font-size:47px" fill="url(#n)">{palavra}</text>'
        )
    return "\n".join([*o, "</svg>"]) + "\n"


if __name__ == "__main__":
    for idioma, nome in (("en", "trilha.svg"), ("pt", "trilha-pt.svg")):
        (RAIZ / "assets/img" / nome).write_text(capa(idioma), encoding="utf-8")
