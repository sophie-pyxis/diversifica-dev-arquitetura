"""Banco de fontes conferidas. Nenhuma aula cita algo que não passou por aqui.

python ferramentas/fontes.py buscar "strangler fig microservice migration"
python ferramentas/fontes.py doi 10.1145/361598.361623
python ferramentas/fontes.py url https://docs.python.org/pt-br/3/tutorial/

`buscar` só procura. `doi` e `url` conferem e guardam em conteudo/fontes.json.
"""

from __future__ import annotations

import fcntl
import html
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from contextlib import contextmanager
from datetime import date
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
BANCO = RAIZ / "conteudo" / "fontes.json"
TRAVA = RAIZ / ".cache" / "fontes.trava"
BLOQUEIO = re.compile(
    r"\b404\b|not found|não encontrad|just a moment|access denied|request rejected"
    r"|not a bot|bloqueio tempor|attention required",
    re.I,
)
API = "https://api.crossref.org/works"
RECUSADAS = ("wikipedia.", "wikimedia.", "medium.com", "stackoverflow.", "stackexchange.", "reddit.",
             "quora.", "w3schools.", "geeksforgeeks.", "youtube.", "towardsdatascience.",
             "linkedin.com", "researchgate.net", "sci-hub", "scribd.", "coursehero.")  # fmt: skip


@contextmanager
def fila(nome: str, pausa: float = 0.0):
    """Uma consulta por vez a cada site, entre todos os processos. O banco tem a própria fila."""
    TRAVA.parent.mkdir(exist_ok=True)
    with TRAVA.with_suffix(f".{nome}").open("a+") as trava:
        fcntl.flock(trava, fcntl.LOCK_EX)
        yield
        time.sleep(pausa)


def abrir(url: str) -> tuple[str, bytes]:
    pedido = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "*/*"})
    for espera in (0, 4, 10, 20):
        time.sleep(espera)
        try:
            with urllib.request.urlopen(pedido, timeout=25) as r:
                return r.url, r.read(400_000)
        except urllib.error.HTTPError as erro:
            if erro.code != 429:
                raise
        except urllib.error.URLError as erro:
            # Alguns sites de universidade não enviam a cadeia inteira. O curl confere pelo sistema.
            if "CERTIFICATE" not in str(erro):
                raise
            r = subprocess.run(["curl", "-sfL", "--max-time", "40", "-w", "\n%{url_effective}", url],
                               capture_output=True, check=False)  # fmt: skip
            if r.returncode:
                raise RuntimeError(f"não abriu, nem pelo curl: {url}") from erro
            corpo, _, final = r.stdout.rpartition(b"\n")
            return final.decode(), corpo[:400_000]
    raise RuntimeError("o serviço pediu para esperar; tente mais tarde")


def sem_assinatura(url: str) -> str:
    """Endereço temporário de download traz chave e assinatura na consulta. Nada disso é guardado."""
    assinado = re.search(
        r"[?&](AWSAccessKeyId|X-Amz-|X-Goog-|Signature|sig|token|access_token)", url, re.I
    )
    return url.split("?")[0] if assinado else url


def banco() -> dict:
    return json.loads(BANCO.read_text(encoding="utf-8")) if BANCO.exists() else {}


def guardar(chave: str, ficha: dict) -> None:
    with fila("banco"):
        dados = banco() | {chave: ficha | {"conferida": date.today().isoformat()}}
        texto = (
            json.dumps(dict(sorted(dados.items())), ensure_ascii=False, indent=1).replace(
                "\u00a0", " "
            )
            + "\n"
        )
        novo = BANCO.with_suffix(".novo")
        novo.write_text(texto, encoding="utf-8")
        novo.replace(BANCO)


def _ficha(obra: dict) -> dict:
    ano = next(
        (
            partes[0][0]
            for campo in ("issued", "published", "approved", "created")
            if (partes := obra.get(campo, {}).get("date-parts")) and partes[0][0]
        ),
        None,
    )
    return {
        "titulo": html.unescape(re.sub(r"<[^>]+>", "", (obra.get("title") or ["?"])[0])),
        "autores": [a.get("family") or a.get("name", "?") for a in obra.get("author", [])][:8],
        "ano": ano,
        "veiculo": html.unescape((obra.get("container-title") or [obra.get("publisher", "")])[0]),
        "tipo": obra.get("type", ""),
    }


def conferir_doi(doi: str) -> dict:
    doi = doi.lower()
    if f"https://doi.org/{doi}" in banco():
        return banco()[f"https://doi.org/{doi}"]
    with fila("api", 0.3):
        try:
            obra = json.loads(abrir(f"{API}/{urllib.parse.quote(doi)}")[1])["message"]
            ficha = _ficha(obra)
        except urllib.error.HTTPError:
            # DataCite registra arXiv, Zenodo e muitas teses.
            url = f"https://api.datacite.org/dois/{urllib.parse.quote(doi)}"
            obra = json.loads(abrir(url)[1])["data"]["attributes"]
            ficha = {
                "titulo": obra["titles"][0]["title"],
                "autores": [
                    c.get("familyName") or c["name"].split(",")[0] for c in obra["creators"]
                ][:8],
                "ano": obra["publicationYear"],
                "veiculo": str(obra.get("publisher") or ""),
                "tipo": obra["types"].get("resourceTypeGeneral", ""),
            }
        guardar(f"https://doi.org/{doi}", ficha)
    return ficha


def conferir_url(url: str) -> dict:
    if any(d in url.lower() for d in RECUSADAS) or not url.startswith("https://"):
        raise SystemExit("Fonte recusada: use artigo, tese, norma ou documentação oficial.")
    if url in banco():
        return banco()[url]
    with fila(urllib.parse.urlsplit(url).netloc, 0.5):
        final, corpo = abrir(url)
        texto = corpo.decode("utf-8", "replace")
        achado = re.search(r"<title[^>]*>(.*?)</title>", texto, re.S | re.I)
        titulo = html.unescape(" ".join(achado[1].split())) if achado else ""
        if BLOQUEIO.search(titulo):
            raise SystemExit(f"A página não mostrou o conteúdo: {titulo!r}")
        ficha = {"titulo": titulo[:200], "tipo": "pagina"}
        if final.rstrip("/") != url.rstrip("/"):
            ficha["final"] = sem_assinatura(final)
        guardar(url, ficha)
    return ficha


def buscar(texto: str) -> None:
    pergunta = urllib.parse.urlencode({
        "rows": 6, "query.bibliographic": texto,
        "select": "DOI,title,author,issued,container-title,type,publisher",
    })  # fmt: skip
    with fila("api", 0.3):
        itens = json.loads(abrir(f"{API}?{pergunta}")[1])["message"]["items"]
    for obra in itens:
        f = _ficha(obra)
        print(
            f"{obra['DOI']} | {', '.join(f['autores'][:3])} ({f['ano']}) {f['titulo']} | {f['veiculo']}"
        )


def main() -> None:
    acao, *valores = sys.argv[1:]
    for valor in valores:
        try:
            if acao == "buscar":
                print(f"== {valor}")
                buscar(valor)
            else:
                ficha = {"doi": conferir_doi, "url": conferir_url}[acao](valor)
                print(json.dumps({valor: ficha}, ensure_ascii=False))
        except (urllib.error.URLError, RuntimeError, SystemExit, OSError, KeyError) as erro:
            print(f"FALHOU {valor}: {erro}")


if __name__ == "__main__":
    main()
