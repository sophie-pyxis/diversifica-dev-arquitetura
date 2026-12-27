"""Escolhe a menor largura em que cada diagrama do motor continua inteiro.

python ferramentas/larguras.py

Um desenho de 640 pontos encolhe para caber no celular, e a letra fica com 6 pixels. Mais estreito,
ele encolhe menos. O navegador desenha cada um em várias larguras e conta os defeitos: letra cortada,
sobreposta ou fora da caixa. Fica a menor largura que não tem mais defeitos do que a original.
Precisa de MOTOR_DIAGRAMAS e de NAVEGADOR. O resultado vai para larguras.json, que desenhar.py lê.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import tempfile
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import desenhar

LARGURAS = (400, 440, 480, 520, 560, 600, 640)
FIXOS = ("er", "sequence", "flow", "tree")  # o motor ignora a largura nestes tipos
POR_PAGINA = 700
MEDIR = """<script>
const notas = {};
for (const caixa of document.querySelectorAll('div')) {
  const svg = caixa.querySelector('svg'), b = svg.getBoundingClientRect();
  let nota = 0;
  const textos = [...svg.querySelectorAll('text')].filter(t => t.textContent.trim())
    .map(t => [t.getBoundingClientRect(), t.textContent]);
  const formas = [...svg.querySelectorAll('rect,circle')].map(c => c.getBoundingClientRect())
    .filter(r => r.width > 14 && r.height > 12 && r.width < b.width * .95);
  textos.forEach(([r, s], i) => {
    if (r.left < b.left + 1 || r.right > b.right - 1 || r.bottom > b.bottom + 1) nota += 5;
    if (s.includes('\\u2026')) nota += 3;
    for (const [q] of textos.slice(i + 1))
      if (Math.min(r.right, q.right) - Math.max(r.left, q.left) > 2 &&
          Math.min(r.bottom, q.bottom) - Math.max(r.top, q.top) > 4) nota += 4;
    const x = (r.left + r.right) / 2, y = (r.top + r.bottom) / 2;
    const dentro = formas.filter(k => x > k.left && x < k.right && y > k.top && y < k.bottom)
      .sort((p, q) => p.width * p.height - q.width * q.height)[0];
    if (dentro && (r.left < dentro.left + 2 || r.right > dentro.right - 2)) nota += 2;
  });
  // Nos gráficos, a etiqueta do valor encosta na barra de propósito.
  if (caixa.dataset.tipo !== 'chart') formas.forEach((k, i) => {
    for (const q of formas.slice(i + 1)) {
      const lado = Math.min(k.right, q.right) - Math.max(k.left, q.left);
      const alto = Math.min(k.bottom, q.bottom) - Math.max(k.top, q.top);
      // Encostar pela metade é defeito; uma caixa inteira dentro da outra, não.
      if (lado > 3 && alto > 3 && lado < Math.min(k.width, q.width) - 3) nota += 4;
    }
  });
  for (const k of formas) if (k.left < b.left - 1 || k.right > b.right + 1) nota += 5;
  notas[caixa.id] = nota;
}
document.body.innerHTML = '<pre>' + JSON.stringify(notas) + '</pre>';
</script>"""


def medir(pagina: Path) -> dict[str, int]:
    comando = [
        os.environ["NAVEGADOR"],
        "--headless",
        "--disable-gpu",
        "--dump-dom",
        pagina.as_uri(),
    ]
    saida = subprocess.run(comando, capture_output=True, text=True, check=True).stdout
    return json.loads(re.search(r"<pre>(.*)</pre>", saida, re.S)[1])


def main() -> None:
    motor = desenhar.abrir_motor()
    itens = []
    for idioma, nome, spec in desenhar.specs():
        if (spec.get("type") or "flow") in FIXOS:
            continue
        base = spec.get("width", 640)
        for largura in sorted({x for x in LARGURAS if x < base} | {base}):
            svg = desenhar.desenhar(motor, nome, {**spec, "width": largura}, idioma)
            svg = re.sub(r'<circle class="pulso".*?</circle>', "", svg)
            itens.append(
                f'<div id="{idioma}/{nome}|{largura}" data-tipo="{spec["type"]}">{svg}</div>'
            )
    notas: dict[str, dict[int, int]] = defaultdict(dict)
    with tempfile.TemporaryDirectory() as pasta:
        paginas = []
        for i in range(0, len(itens), POR_PAGINA):
            paginas.append(Path(pasta) / f"{i}.html")
            estilo = "<meta charset=utf-8><style>svg{height:auto;display:block}</style>"
            paginas[-1].write_text(estilo + "".join(itens[i : i + POR_PAGINA]) + MEDIR, "utf-8")
        with ThreadPoolExecutor(4) as varios:
            for parte in varios.map(medir, paginas):
                for chave, nota in parte.items():
                    quem, largura = chave.split("|")
                    notas[quem][int(largura)] = nota
    escolha = {q: min(w for w, n in v.items() if n <= v[max(v)]) for q, v in sorted(notas.items())}
    desenhar.LARGURAS.write_text(json.dumps(escolha, ensure_ascii=False, indent=0) + "\n", "utf-8")
    print(len(escolha), "diagramas medidos")


if __name__ == "__main__":
    main()
