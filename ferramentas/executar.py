"""Roda o código de uma aula em processo limpo e isolado. Guarda o resultado para não repetir.

Linguagens: python, sql (DuckDB), js e ts (Node), c (cc), shell (bash), html (o navegador é quem mostra)
e texto (a aula sem código, que não roda nada).
"""

from __future__ import annotations

import hashlib
import json
import os
import platform
import subprocess
import sys
import tempfile
from pathlib import Path

from isolar import ambiente

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
CACHE = RAIZ / ".cache" / "execucoes"
MOTORES = ("rastrear.py", "rastrear_stdin.py", "rastrear_sql.py", "isolar.py", "isolar.cjs",
           "executar.py")  # fmt: skip
VERSAO = hashlib.sha256(
    b"".join((AQUI / m).read_bytes() for m in MOTORES)
    + (RAIZ / "requirements-dev.txt").read_bytes()
    + platform.python_version().encode()
).hexdigest()
FIXO = {
    "GIT_AUTHOR_DATE": "2026-03-02T09:00:00-03:00",
    "GIT_COMMITTER_DATE": "2026-03-02T09:00:00-03:00",
    "GIT_CONFIG_NOSYSTEM": "1",
    "GIT_CONFIG_COUNT": "4",
    "GIT_CONFIG_KEY_0": "user.name",
    "GIT_CONFIG_VALUE_0": "Ana",
    "GIT_CONFIG_KEY_1": "user.email",
    "GIT_CONFIG_VALUE_1": "ana@example.com",
    "GIT_CONFIG_KEY_2": "init.defaultBranch",
    "GIT_CONFIG_VALUE_2": "main",
    "GIT_CONFIG_KEY_3": "advice.detachedHead",
    "GIT_CONFIG_VALUE_3": "false",
    "LC_ALL": "C.UTF-8" if sys.platform != "darwin" else "en_US.UTF-8",
    "TZ": "America/Sao_Paulo",
}


def executar(codigo: str, linguagem: str = "python", preparo: str = "", idioma: str = "pt",
             novo: bool = False) -> dict:  # fmt: skip
    """Devolve {"passos", "saida", "erro"}. Com novo=True, roda outra vez mesmo se houver cache."""
    if linguagem in ("html", "texto"):
        return {"passos": [], "saida": "", "erro": None}
    chave = hashlib.sha256(
        f"{VERSAO}\0{idioma}\0{linguagem}\0{preparo}\0{codigo}".encode()
    ).hexdigest()
    guardado = CACHE / f"{chave}.json"
    if guardado.exists() and not novo:
        return json.loads(guardado.read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory() as casa:
        casa = os.path.realpath(casa)
        resultado = (_programa if linguagem in ("js", "ts", "c", "shell") else _rastreado)(
            codigo, linguagem, preparo, casa, idioma
        )
    CACHE.mkdir(parents=True, exist_ok=True)
    temporario = guardado.with_suffix(f".{os.getpid()}-{id(resultado)}")
    temporario.write_text(json.dumps(resultado, ensure_ascii=False), encoding="utf-8")
    temporario.replace(guardado)
    return resultado


def _rastreado(codigo: str, linguagem: str, preparo: str, casa: str, idioma: str) -> dict:
    script, entrada = "rastrear_stdin.py", codigo
    if linguagem == "sql":
        script, entrada = "rastrear_sql.py", json.dumps({"codigo": codigo, "preparo": preparo})
    r = subprocess.run(
        [sys.executable, "-W", "ignore", str(AQUI / script)],
        input=entrada, capture_output=True, text=True, timeout=90, check=False,
        env=ambiente(casa) | {"CURSO_IDIOMA": idioma},
    )  # fmt: skip
    if r.returncode:
        raise RuntimeError(r.stderr)
    return json.loads(r.stdout)


def _programa(codigo: str, linguagem: str, preparo: str, casa: str, idioma: str) -> dict:
    nome = ("lesson" if idioma == "en" else "aula") + {"js": ".mjs", "ts": ".mts", "c": ".c"}.get(
        linguagem, ".sh"
    )
    pasta = Path(casa) / "aula"
    pasta.mkdir()
    base = Path(casa) / "programa"
    base.mkdir()
    arquivo = base / nome
    arquivo.write_text(codigo.lstrip("\n"), encoding="utf-8")
    env = ambiente(casa) | FIXO | {"NO_COLOR": "1"}
    comando = ["node", "--require", str(AQUI / "isolar.cjs"), str(arquivo)]
    if linguagem == "shell":
        comando = ["bash", str(arquivo)]
        if preparo:
            subprocess.run(["bash", "-ec", preparo], cwd=pasta, env=env, check=True, timeout=30,
                           capture_output=True)  # fmt: skip
    if linguagem == "c":
        binario = base / "programa"
        subprocess.run(["cc", "-std=c17", "-O0", "-pthread", "-o", str(binario), str(arquivo), "-lm"],
                       check=True, timeout=60, capture_output=True, env=env)  # fmt: skip
        comando = [str(binario)]
    r = subprocess.run(comando, cwd=pasta, env=env, text=True, timeout=30, check=False,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)  # fmt: skip
    texto = r.stdout.replace(f"file://{arquivo}", nome).replace(str(arquivo), nome)
    texto = texto.replace(str(pasta), "/your/folder" if idioma == "en" else "/sua/pasta")
    if linguagem in ("js", "ts"):
        # As linhas internas do Node mudam a cada versão e não ajudam quem está aprendendo.
        linhas = [x for x in texto.splitlines() if "node:internal" not in x]
        texto = "\n".join(x for x in linhas if not x.startswith("Node.js v")).strip("\n") + "\n"
    erro = None
    if r.returncode:
        erro = {"tipo": linguagem, "linha": None, "texto": texto.rstrip()}
    return {"passos": [], "saida": texto, "erro": erro}
