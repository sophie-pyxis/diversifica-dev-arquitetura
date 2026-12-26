"""Desenha os diagramas das aulas a partir das especificações em conteudo/aulas/*.toml.

O motor é um programa à parte, apontado pela variável MOTOR_DIAGRAMAS. Só quem edita
um diagrama precisa dele: os SVG prontos ficam em assets/diagramas.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import tomllib

from mapa import RAIZ

DESTINO = RAIZ / "assets" / "diagramas"
NOMES = {
    "person": "Pessoa", "app": "Peça em foco", "external": "Sistema antigo", "platform": "Plataforma",
    "source": "Origem", "ingestion": "Registro", "bronze": "Arquivo antigo", "silver": "Passo",
    "intermediate": "Pergunta", "gold": "Resultado", "consumer": "Sistema novo", "process": "Passo",
    "decision": "Decisão", "control": "Conferência", "risk": "Risco", "note": "Nota",
}  # fmt: skip


def impressao(spec: dict) -> str:
    return hashlib.sha256(json.dumps(spec, sort_keys=True).encode()).hexdigest()[:16]


def specs(pedidas: set[str] | None = None):
    for caminho in sorted((RAIZ / "conteudo" / "aulas").glob("*.toml")):
        if pedidas and caminho.stem not in pedidas:
            continue
        for visual in tomllib.loads(caminho.read_text(encoding="utf-8")).get("visuais", []):
            if "spec" in visual:
                yield f"{caminho.stem}-{visual['id']}", json.loads(visual["spec"])


def desenhar(motor, nome: str, spec: dict) -> str:
    # O título e a legenda ficam no HTML da página, perto do desenho.
    svg = motor.figure_svg(motor.load({"lang": "pt", "width": 640, "icons": False, **spec}))
    svg = re.search(r"<svg.*</svg>", svg, re.S).group(0)
    svg = re.sub(r"\bah-", f"{nome}-", svg).replace("udp-", "")
    pulsos = []
    for i, d in enumerate(re.findall(r'<path class="(?:e|tr)[^"]*"[^>]*? d="([^"]+)"', svg)):
        for atraso in (0, 1.3):
            pulsos.append(
                f'<circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.6s" begin="-{atraso + i * 0.35:.2f}s" '
                f'repeatCount="indefinite" path="{d}"/></circle>'
            )
    marca = f"<!-- spec {impressao(spec)} -->"
    return (
        svg.replace("</svg>\n", "</svg>").removesuffix("</svg>")
        + "".join(pulsos)
        + marca
        + "</svg>\n"
    )


def main() -> None:
    pasta = os.environ.get("MOTOR_DIAGRAMAS")
    if not pasta:
        sys.exit("Defina MOTOR_DIAGRAMAS com a pasta do motor de diagramas.")
    sys.path.insert(0, pasta)
    import diagram as motor

    motor.KIND_PT.update(NOMES)
    motor.add_key = lambda svg, *_, **__: svg  # a legenda fica no HTML da página
    DESTINO.mkdir(parents=True, exist_ok=True)
    pedidas = set(sys.argv[1:])
    for nome, spec in specs(pedidas):
        (DESTINO / f"{nome}.svg").write_text(desenhar(motor, nome, spec), encoding="utf-8")
        print("desenhado", nome)


if __name__ == "__main__":
    main()
