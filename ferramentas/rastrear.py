"""Executa o código de uma aula de verdade e grava cada passo.

Nada aqui é escrito à mão: valores, saída e mensagens de erro vêm da execução.
Uso: python rastrear.py ARQUIVO.py   (imprime JSON)
"""

from __future__ import annotations

import ast
import contextlib
import io
import json
import os
import re
import sys
import tempfile
import traceback
from pathlib import Path
from types import FunctionType, ModuleType

LIMITE = 400
INGLES = os.environ.get("CURSO_IDIOMA") == "en"
PASTA = "your/folder" if INGLES else "sua/pasta"
ARQUIVO = "lesson.py" if INGLES else "aula.py"
SEM_VALOR = (ModuleType, FunctionType, type)


def _mostrar(valor: object) -> str:
    """Texto curto do valor. Objetos sem representação útil viram o nome do tipo."""
    texto = repr(valor)
    if re.search(r" at 0x[0-9a-f]+>|\n", texto):
        colunas = getattr(valor, "to_pydict", None)
        texto = repr(colunas()) if callable(colunas) else f"<{type(valor).__name__}>"
    if len(texto) > 160:
        texto = texto[:150].rstrip() + " …"
    return texto


class Pasta:
    """Fotografa os arquivos criados e, se houver, o que o log da tabela considera ativo."""

    def __init__(self, raiz: Path) -> None:
        self.raiz, self.apelidos = raiz, {}

    def _apelido(self, nome: str) -> str:
        # O nome real tem um código sorteado. O apelido deixa a página estável entre execuções.
        if nome not in self.apelidos:
            self.apelidos[nome] = (
                f"{'data' if INGLES else 'dados'}-{'ABCDEFGHIJ'[len(self.apelidos)]}.parquet"
            )
        return self.apelidos[nome]

    def foto(self) -> list[dict]:
        ativos: set[str] = set()
        logs = sorted(self.raiz.rglob("_delta_log/*.json"))
        for log in logs:
            for linha in log.read_text().splitlines():
                acao = json.loads(linha)
                if "add" in acao:
                    self._apelido(acao["add"]["path"])
                    ativos.add(acao["add"]["path"])
                if "remove" in acao:
                    ativos.discard(acao["remove"]["path"])
        dados = [p for p in self.raiz.rglob("*.parquet") if "_delta_log" not in p.parts]
        itens = [{"nome": self._apelido(p.name), "vivo": p.name in ativos} for p in dados]
        itens.sort(key=lambda i: i["nome"])
        return [{"nome": f"_delta_log/{p.name}", "vivo": True} for p in logs] + itens


def _lacos(codigo: str) -> dict[int, tuple[int, int]]:
    return {
        no.lineno: (no.body[0].lineno, no.body[-1].end_lineno)
        for no in ast.walk(ast.parse(codigo))
        if isinstance(no, ast.For | ast.While)
    }


def rastrear(codigo: str) -> dict:
    passos: list[dict] = []
    saida, lacos = io.StringIO(), {}
    espaco: dict = {"__name__": "__main__"}
    pendente: list[int] = []
    antes: dict[str, str] = {}
    original = os.getcwd()

    with tempfile.TemporaryDirectory() as tmp:
        tmp = os.path.realpath(tmp)
        os.chdir(tmp)
        pasta = Pasta(Path(tmp))

        def fechar(proxima: int | None) -> None:
            nonlocal antes
            if not pendente:
                return
            linha = pendente.pop()
            agora = {
                k: _mostrar(v)
                for k, v in espaco.items()
                if not k.startswith("__") and not isinstance(v, SEM_VALOR) and k != "annotations"
            }
            mudou = [k for k in agora if antes.get(k) != agora[k]]
            passo = {
                "linha": linha, "vars": agora, "mudou": mudou,
                "antes": {k: antes[k] for k in mudou if k in antes}, "saida": saida.getvalue(),
            }  # fmt: skip
            if linha in lacos:
                inicio, fim = lacos[linha]
                passo["laco"] = "entra" if proxima and inicio <= proxima <= fim else "sai"
            arquivos = pasta.foto()
            if arquivos:
                passo["arquivos"] = arquivos
            passos.append(passo)
            antes = agora
            if len(passos) > LIMITE:
                raise RuntimeError("passos demais para uma animação")

        def seguir(quadro, evento, _arg):
            if quadro.f_code.co_filename != ARQUIVO:
                return None
            if evento == "line" and quadro.f_code.co_name == "<module>":
                fechar(quadro.f_lineno)
                pendente.append(quadro.f_lineno)
            return seguir

        erro = None
        try:
            compilado = compile(codigo, ARQUIVO, "exec", dont_inherit=True)
            lacos.update(_lacos(codigo))
            with contextlib.redirect_stdout(saida):
                sys.settrace(seguir)
                try:
                    exec(compilado, espaco)
                finally:
                    sys.settrace(None)
            fechar(None)
        except Exception as e:
            erro = _mensagem(e, codigo, tmp)
        finally:
            os.chdir(original)
    return {"passos": passos, "saida": saida.getvalue(), "erro": erro}


def _mensagem(e: Exception, codigo: str, tmp: str) -> dict:
    """A mensagem como o Python mostra. Só a pasta temporária é trocada por um caminho neutro."""
    linhas = codigo.splitlines()
    texto = ["Traceback (most recent call last):"]
    linha = None
    if isinstance(e, SyntaxError):
        texto, linha = traceback.format_exception_only(e), e.lineno
        texto = "".join(texto).rstrip().splitlines()
    else:
        for quadro in traceback.extract_tb(e.__traceback__):
            if quadro.filename == ARQUIVO:
                linha = quadro.lineno
                texto += [
                    f'  File "{ARQUIVO}", line {linha}, in {quadro.name}',
                    f"    {linhas[linha - 1].strip()}",
                ]
        texto += (
            "".join(traceback.TracebackException.from_exception(e).format_exception_only())
            .rstrip()
            .splitlines()
        )
    neutro = "\n".join(texto).replace(tmp, f"/{PASTA}").replace(f"//{PASTA}", f"///{PASTA}")
    return {"tipo": type(e).__name__, "linha": linha, "texto": neutro.replace("////", "///")}


if __name__ == "__main__":
    print(json.dumps(rastrear(Path(sys.argv[1]).read_text(encoding="utf-8")), ensure_ascii=False))
