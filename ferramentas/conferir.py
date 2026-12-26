"""Confere aulas uma a uma, sem mexer nas páginas do site.

python ferramentas/conferir.py CHAVE [CHAVE ...] [--so pt|en] [--foto PASTA]

Desenha os diagramas, executa o código, roda os testes da aula e, com --foto, salva a página
e uma imagem dela para olhar. A foto usa o Chrome apontado por NAVEGADOR.
"""

from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import gerar
import mapa
import profundo

RAIZ = mapa.RAIZ
POR_AULA = ("test_codigo_da_aula", "test_execucao_se_repete", "test_toda_linha_tem_explicacao",
            "test_partes_da_aula", "test_texto", "test_fontes", "test_duas_linguas",
            "test_texto_longo")  # fmt: skip


def particulares(texto: str) -> list[str]:
    lista = RAIZ / ".privado" / "proibidos.txt"
    termos = lista.read_text(encoding="utf-8").split("\n") if lista.exists() else []
    return [
        t
        for t in termos
        if t.strip() and re.search(rf"(?<!\w){re.escape(t.strip())}(?!\w)", texto, re.I)
    ]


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


def conferir_uma(
    lingua: str, chave: str, prontas: dict, pasta: Path | None, ruins: list[str]
) -> None:
    nome = f"{lingua}-{chave}"
    caminho = RAIZ / "conteudo" / gerar.CONTEUDO[lingua] / f"{chave}.toml"
    ficha = gerar.TODAS[lingua][chave]
    try:
        if achados := particulares(caminho.read_text(encoding="utf-8")):
            ruins.append(f"{nome}: tire do texto {achados}")
        longo = profundo.caminho(chave, lingua)
        if longo.exists():
            texto = longo.read_text(encoding="utf-8")
            print(f"{nome}: {profundo.palavras(texto)} palavras no texto longo")
            notas = RAIZ / "conteudo" / "referencias" / f"{chave}.toml"
            if achados := particulares(
                texto + (notas.read_text(encoding="utf-8") if notas.exists() else "")
            ):
                ruins.append(f"{nome}: tire do texto longo {achados}")
            if [x for x in re.findall(r'font-size="([\d.]+)"', texto) if float(x) < 14]:
                ruins.append(f"{nome}: letra menor que 14 em desenho do texto longo")
        aula = gerar.carregar_aula(caminho)
        nivel = gerar.NIVEIS[lingua][ficha.nivel - 1]
        html = gerar.pagina_aula(aula, ficha, (None, None), prontas, nivel)
    except Exception as erro:  # noqa: BLE001
        ruins.append(f"{nome}: {type(erro).__name__}: {str(erro)[-500:]}")
        return
    for v in aula["visuais"]:
        if "spec" in v and (faltam := gerar.desenhar.sem_nome(json.loads(v["spec"]))):
            ruins.append(
                f"{nome}: dê nome aos tipos {sorted(faltam)} em `tipos` no desenho {v['id']}"
            )
        letras = [float(x) for x in re.findall(r'font-size="([\d.]+)"', v.get("svg", ""))]
        if letras and min(letras) < 14:
            ruins.append(f"{nome}: letra menor que 14 no desenho {v['id']}")
    if pasta:
        pasta.mkdir(parents=True, exist_ok=True)
        pagina = pasta / f"{nome}.html"
        texto = html.replace(f"{gerar.SUBIR[lingua]}assets/", f"{RAIZ.as_uri()}/assets/")
        pagina.write_text(texto, encoding="utf-8")
        figuras = "".join(re.findall(r"<figure.*?</figure>", texto, re.S))
        folha = pasta / f"{nome}-desenhos.html"
        estilo = f'<link rel="stylesheet" href="{RAIZ.as_uri()}/assets/css/curso.css">'
        grade = "display:grid;grid-template-columns:1fr 1fr;gap:24px;padding:16px;align-items:start"
        folha.write_text(
            f'<meta charset="utf-8">{estilo}<body style="{grade}">{figuras}', encoding="utf-8"
        )
        fotografar(folha, (("", 1360, 760 * ((figuras.count("<figure") + 1) // 2)),))
        fotografar(pagina)
    quebra = aula["_quebra"]
    print(
        f"== {nome}\n{aula['_rodada']['saida']}-- quebra\n{(quebra['erro'] or {}).get('texto') or quebra['saida']}"
    )
    print(f"-- conserto\n{aula['_conserto']['saida']}-- solução\n{aula['_solucao']['saida']}")
    for parte in ("_rodada", "_conserto", "_solucao"):
        if aula[parte]["erro"]:
            ruins.append(f"{nome}{parte}: {aula[parte]['erro']['texto']}")


def main() -> None:
    args = sys.argv[1:]
    pasta = None
    if "--foto" in args:
        i = args.index("--foto")
        pasta, args = Path(args[i + 1]).resolve(), args[:i] + args[i + 2 :]
    linguas = list(gerar.IDIOMAS)
    if "--so" in args:
        i = args.index("--so")
        linguas, args = [args[i + 1]], args[:i] + args[i + 2 :]
    ruins = []
    if os.environ.get("MOTOR_DIAGRAMAS"):
        r = subprocess.run([sys.executable, str(RAIZ / "ferramentas" / "desenhar.py"), *args],
                           capture_output=True, text=True, check=False)  # fmt: skip
        if r.returncode:
            ruins.append("diagrama: " + r.stderr.strip()[-600:])
    for lingua in linguas:
        gerar.usar(lingua)
        for chave in args:
            conferir_uma(lingua, chave, {c: gerar.TODAS[lingua][c] for c in args}, pasta, ruins)
    alvos = [
        f"tests/test_curso.py::{t}[{i}-{c}]"
        for i in linguas for c in args for t in POR_AULA
        if len(linguas) == 2 or t not in ("test_duas_linguas", "test_texto_longo")
    ]  # fmt: skip
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "--tb=short", "-p", "no:cacheprovider", *alvos],
                       cwd=RAIZ, capture_output=True, text=True, check=False)  # fmt: skip
    print(r.stdout[-3500:])
    if r.returncode:
        ruins.append("há teste falhando, veja acima")
    print("\n".join(ruins) or "tudo certo")
    sys.exit(bool(ruins or r.returncode))


if __name__ == "__main__":
    main()
