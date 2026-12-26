"""Confere aulas uma a uma, sem mexer nas páginas do site.

python ferramentas/conferir.py CHAVE [CHAVE ...] [--foto PASTA]

Desenha os diagramas, executa o código, roda os testes da aula e, com --foto, salva a página
e uma imagem dela para olhar. A foto usa o Chrome apontado por NAVEGADOR.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import gerar
import mapa

RAIZ = mapa.RAIZ
POR_AULA = ("test_codigo_da_aula", "test_execucao_se_repete", "test_toda_linha_tem_explicacao",
            "test_partes_da_aula", "test_texto", "test_fontes")  # fmt: skip


def particulares(texto: str) -> list[str]:
    lista = RAIZ / ".privado" / "proibidos.txt"
    termos = lista.read_text(encoding="utf-8").split("\n") if lista.exists() else []
    return [t for t in termos if t.strip() and t.lower() in texto.lower()]


TELAS = (("-computador", 1100, 9000), ("-celular", 390, 13000))


def fotografar(pagina: Path, telas: tuple = TELAS) -> None:
    navegador = os.environ.get("NAVEGADOR")
    if not navegador:
        return
    for nome, largura, altura in telas:
        with tempfile.TemporaryDirectory() as perfil:
            subprocess.run(
                [navegador, "--headless", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                 f"--user-data-dir={perfil}", f"--window-size={largura},{altura}", "--virtual-time-budget=2500",
                 f"--screenshot={pagina.with_name(f'{pagina.stem}{nome}.png')}", pagina.as_uri()],
                check=False, timeout=60, capture_output=True,
            )  # fmt: skip


def main() -> None:
    args = sys.argv[1:]
    pasta = None
    if "--foto" in args:
        i = args.index("--foto")
        pasta, args = Path(args[i + 1]).resolve(), args[:i] + args[i + 2 :]
    todas, ruins = gerar.TODAS, []
    if os.environ.get("MOTOR_DIAGRAMAS"):
        r = subprocess.run([sys.executable, str(RAIZ / "ferramentas" / "desenhar.py"), *args],
                           capture_output=True, text=True, check=False)  # fmt: skip
        if r.returncode:
            ruins.append("diagrama: " + r.stderr.strip()[-600:])
    prontas = {c: todas[c] for c in args}
    for chave in args:
        caminho = RAIZ / "conteudo" / "aulas" / f"{chave}.toml"
        try:
            if achados := particulares(caminho.read_text(encoding="utf-8")):
                ruins.append(f"{chave}: tire do texto {achados}")
            aula, ficha = gerar.carregar_aula(caminho), todas[chave]
            html = gerar.pagina_aula(
                aula, ficha, (None, None), prontas, gerar.NIVEIS[ficha.nivel - 1]
            )
        except Exception as erro:  # noqa: BLE001
            ruins.append(f"{chave}: {type(erro).__name__}: {str(erro)[-500:]}")
            continue
        for v in aula["visuais"]:
            letras = [float(x) for x in re.findall(r'font-size="([\d.]+)"', v.get("svg", ""))]
            if letras and min(letras) < 14:
                ruins.append(f"{chave}: letra menor que 14 no desenho {v['id']}")
        if pasta:
            pasta.mkdir(parents=True, exist_ok=True)
            pagina = pasta / f"{chave}.html"
            pagina.write_text(
                html.replace("../assets/", f"{RAIZ.as_uri()}/assets/"), encoding="utf-8"
            )
            figuras = "".join(
                re.findall(r"<figure.*?</figure>", pagina.read_text(encoding="utf-8"), re.S)
            )
            folha = pasta / f"{chave}-desenhos.html"
            estilo = f'<link rel="stylesheet" href="{RAIZ.as_uri()}/assets/css/curso.css">'
            grade = (
                "display:grid;grid-template-columns:1fr 1fr;gap:24px;padding:16px;align-items:start"
            )
            folha.write_text(
                f'<meta charset="utf-8">{estilo}<body style="{grade}">{figuras}', encoding="utf-8"
            )
            fotografar(folha, (("", 1360, 700 * ((len(aula["visuais"]) + 1) // 2)),))
            fotografar(pagina)
        rodada = aula["_rodada"]
        print(
            f"== {chave}\n{rodada['saida']}-- quebra\n{(aula['_quebra']['erro'] or {}).get('texto') or aula['_quebra']['saida']}"
        )
        print(f"-- conserto\n{aula['_conserto']['saida']}-- solução\n{aula['_solucao']['saida']}")
        for nome in ("_rodada", "_conserto", "_solucao"):
            if aula[nome]["erro"]:
                ruins.append(f"{chave}{nome}: {aula[nome]['erro']['texto']}")
    alvos = [f"tests/test_curso.py::{t}[{c}]" for c in args for t in POR_AULA]
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "--tb=short", "-p", "no:cacheprovider", *alvos],
                       cwd=RAIZ, capture_output=True, text=True, check=False)  # fmt: skip
    print(r.stdout[-3500:])
    print("\n".join(ruins) or "tudo certo")
    sys.exit(bool(ruins or r.returncode))


if __name__ == "__main__":
    main()
