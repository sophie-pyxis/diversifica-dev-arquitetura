"""Roda SQL no DuckDB, um comando por passo. Lê {"codigo", "preparo"} e devolve os passos."""

from __future__ import annotations

import json
import os
import sys
import tempfile

import duckdb
from isolar import fechar_rede

UMA, VARIAS = ("row", "rows") if os.environ.get("CURSO_IDIOMA") == "en" else ("linha", "linhas")


def _texto(valor: object) -> str:
    if valor is None:
        return "NULL"
    return str(valor).lower() if isinstance(valor, bool) else str(valor)


def _tabela(nomes: list[str], linhas: list[tuple]) -> str:
    corpo = [[_texto(v) for v in linha] for linha in linhas]
    larguras = [max(len(x) for x in coluna) for coluna in zip(nomes, *corpo, strict=True)]
    formata = lambda xs: " | ".join(x.ljust(n) for x, n in zip(xs, larguras, strict=True)).rstrip()  # noqa: E731
    fim = f"({len(linhas)} {UMA if len(linhas) == 1 else VARIAS})"
    return "\n".join(
        [formata(nomes), "-+-".join("-" * n for n in larguras), *map(formata, corpo), fim]
    )


def _estado(banco) -> dict[str, str]:
    nomes = banco.execute(
        "SELECT table_name FROM information_schema.tables WHERE table_type = 'BASE TABLE' ORDER BY 1"
    ).fetchall()
    conta = lambda n: banco.execute(f'SELECT count(*) FROM "{n}"').fetchall()[0][0]  # noqa: E731
    return {n: f"{conta(n)} {UMA if conta(n) == 1 else VARIAS}" for (n,) in nomes}


def rodar(codigo: str, preparo: str) -> dict:
    banco = duckdb.connect(":memory:")
    banco.execute("SET threads = 1")
    if preparo:
        banco.execute(preparo)
    passos, saida, erro, cursor, antes = [], "", None, 0, _estado(banco)
    try:
        comandos = duckdb.extract_statements(codigo)
        for comando in comandos:
            texto = comando.query.strip()
            inicio = codigo.index(texto.splitlines()[0], cursor)
            cursor = inicio + len(texto.splitlines()[0])
            linha = codigo[:inicio].count("\n") + 1
            resultado = banco.execute(comando)
            if resultado.description and comando.type.name in ("SELECT", "EXPLAIN", "PRAGMA"):
                nomes = [d[0] for d in resultado.description]
                saida += _tabela(nomes, resultado.fetchall()) + "\n\n"
            try:
                agora = _estado(banco)
            except duckdb.Error:
                agora = antes  # dentro de uma transação abortada
            mudou = [k for k in agora if agora[k] != antes.get(k)]
            passos.append({"linha": linha, "vars": agora, "mudou": mudou,
                           "antes": {k: antes[k] for k in mudou if k in antes}, "saida": saida})  # fmt: skip
            antes = agora
    except duckdb.Error as e:
        erro = {"tipo": type(e).__name__, "linha": None, "texto": str(e).rstrip()}
    return {"passos": passos, "saida": saida.rstrip("\n") + "\n" if saida else "", "erro": erro}


if __name__ == "__main__":
    fechar_rede()
    pedido = json.load(sys.stdin)
    with tempfile.TemporaryDirectory() as tmp:
        os.chdir(tmp)
        print(
            json.dumps(rodar(pedido["codigo"].lstrip("\n"), pedido["preparo"]), ensure_ascii=False)
        )
        os.chdir("/")
