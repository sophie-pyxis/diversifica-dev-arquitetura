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
from pathlib import Path

from mapa import RAIZ
from textos import CONTEUDO

DESTINO = RAIZ / "assets" / "diagramas"
LARGURAS = Path(__file__).with_name("larguras.json")
NOMES = {
    "person": "Pessoa", "app": "Peça em foco", "external": "Sistema antigo", "platform": "Plataforma",
    "source": "Origem", "ingestion": "Registro", "bronze": "Arquivo antigo", "silver": "Passo",
    "intermediate": "Pergunta", "gold": "Resultado", "consumer": "Sistema novo", "process": "Passo",
    "decision": "Decisão", "control": "Conferência", "risk": "Risco", "note": "Nota",
}  # fmt: skip
NAMES = {
    "person": "Person", "app": "In focus", "external": "Old system", "platform": "Platform",
    "source": "Source", "ingestion": "Record", "bronze": "Old file", "silver": "Step",
    "intermediate": "Question", "gold": "Result", "consumer": "New system", "process": "Step",
    "decision": "Decision", "control": "Check", "risk": "Risk", "note": "Note", "env": "Setting",
}  # fmt: skip


def impressao(spec: dict) -> str:
    return hashlib.sha256(json.dumps(spec, sort_keys=True).encode()).hexdigest()[:16]


def specs(pedidas: set[str] | None = None):
    """Devolve (idioma, nome do arquivo, spec) de cada diagrama feito pelo motor."""
    for idioma, pasta in CONTEUDO.items():
        for caminho in sorted((RAIZ / "conteudo" / pasta).glob("*.toml")):
            if pedidas and caminho.stem not in pedidas:
                continue
            for visual in tomllib.loads(caminho.read_text(encoding="utf-8")).get("visuais", []):
                if "spec" in visual:
                    yield idioma, f"{caminho.stem}-{visual['id']}", json.loads(visual["spec"])


def destino(idioma: str, nome: str) -> Path:
    return DESTINO / ("en" if idioma == "en" else "") / f"{nome}.svg"


COM_ETIQUETA = (None, "tree", "sequence", "er", "timeline")


def sem_nome(spec: dict) -> set[str]:
    """Tipos usados em um desenho com etiquetas que não ganharam nome em `tipos`."""
    if spec.get("type") not in COM_ETIQUETA:
        return set()
    caixas = spec.get("nodes", []) + spec.get("participants", [])
    return {c["kind"] for c in caixas if c.get("kind")} - set(spec.get("tipos", {}))


def desenhar(motor, nome: str, spec: dict, idioma: str = "pt") -> str:
    marca = f"<!-- spec {impressao(spec)} -->"
    spec = dict(spec)
    for tipo, rotulo in spec.pop("tipos", {}).items():
        motor.KIND_PT[tipo] = rotulo
        motor.KINDS[tipo] = (rotulo, *motor.KINDS[tipo][1:])
    # O título e a legenda ficam no HTML da página, perto do desenho.
    svg = motor.figure_svg(motor.load({"lang": idioma, "width": 640, "icons": False, **spec}))
    svg = re.search(r"<svg.*</svg>", svg, re.S).group(0)
    svg = svg.replace(">fluxo de dados<", ">segue para<").replace(">data flow<", ">leads to<")
    svg = re.sub(r"\bah-", f"{nome}-", svg).replace("udp-", "")
    pulsos = []
    for i, d in enumerate(re.findall(r'<path class="(?:e|tr)[^"]*"[^>]*? d="([^"]+)"', svg)):
        for atraso in (0, 1.3):
            pulsos.append(
                f'<circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.6s" begin="-{atraso + i * 0.35:.2f}s" '
                f'repeatCount="indefinite" path="{d}"/></circle>'
            )
    return (
        svg.replace("</svg>\n", "</svg>").removesuffix("</svg>")
        + "".join(pulsos)
        + marca
        + "</svg>\n"
    )


def abrir_motor():
    pasta = os.environ.get("MOTOR_DIAGRAMAS")
    if not pasta:
        sys.exit("Defina MOTOR_DIAGRAMAS com a pasta do motor de diagramas.")
    sys.path.insert(0, pasta)
    import diagram as motor

    motor.add_key = lambda svg, *_, **__: svg  # a legenda fica no HTML da página
    return motor


def main() -> None:
    pedidas = set(sys.argv[1:]) - {"--limpar"}
    if "--limpar" in sys.argv:
        usados = {destino(idioma, nome) for idioma, nome, _ in specs()}
        for sobra in set(DESTINO.rglob("*.svg")) - usados:
            sobra.unlink()
        return
    motor = abrir_motor()
    larguras = json.loads(LARGURAS.read_text("utf-8")) if LARGURAS.exists() else {}
    DESTINO.mkdir(parents=True, exist_ok=True)
    (DESTINO / "en").mkdir(exist_ok=True)
    for idioma, nome, spec in specs(pedidas):
        motor.KIND_PT.update(NOMES)
        for tipo, resto in list(motor.KINDS.items()):
            motor.KINDS[tipo] = (NAMES.get(tipo, resto[0]), *resto[1:])
        largura = larguras.get(f"{idioma}/{nome}")
        svg = desenhar(motor, nome, {**spec, "width": largura} if largura else spec, idioma)
        # A marca continua sendo a da ficha: a largura é escolha do desenho, e não do conteúdo.
        svg = re.sub(r"<!-- spec \w+ -->", f"<!-- spec {impressao(spec)} -->", svg)
        destino(idioma, nome).write_text(svg, encoding="utf-8")
        print("desenhado", nome)


if __name__ == "__main__":
    main()
