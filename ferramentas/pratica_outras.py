"""Confere exercícios que não são de Python: SQL, JavaScript, terminal e páginas HTML com CSS.

Cada função recebe o código da pessoa e um caso, e devolve [(o que foi olhado, o que veio)].
`linhas`, `colunas` e `saida` são palavras reservadas; o resto é uma expressão da própria linguagem.
"""

from __future__ import annotations

import ast
import datetime
import json
import os
import re
import shutil
import subprocess
import tempfile
from decimal import Decimal
from html.parser import HTMLParser
from pathlib import Path

from isolar import ambiente

# Segundos por exercício. Uma máquina ocupada pode pedir mais, pela variável de ambiente.
LIMITE = int(os.environ.get("LIMITE_EXERCICIO", "20"))

AQUI = Path(__file__).resolve().parent
VAZIAS = {"img", "br", "hr", "input", "meta", "link", "source", "area", "base", "col", "wbr"}


class Parou(Exception):
    """O programa da pessoa não chegou ao fim. O texto explica por quê."""


def _rodar(comando: list[str], pasta: Path) -> subprocess.CompletedProcess:
    if not shutil.which(comando[0]):
        raise Parou(f"{comando[0]}?")
    try:
        return subprocess.run(comando, cwd=pasta, env=ambiente(str(pasta)) | {"NO_COLOR": "1"}, text=True,
                              capture_output=True, timeout=LIMITE, check=False, encoding="utf-8")  # fmt: skip
    except subprocess.TimeoutExpired:
        raise Parou(f"{LIMITE} s") from None


def _trocar_dados(codigo: str, da: dict[str, str], padrao: str, novo: str) -> str:
    """Troca o valor da primeira linha que cria cada dado, como o conferidor de Python faz."""
    for nome, valor in da.items():
        codigo, n = re.subn(padrao.format(re.escape(nome)), lambda m, v=valor: novo.format(m=m, v=v),
                            codigo, count=1, flags=re.M | re.S)  # fmt: skip
        if not n:
            raise Parou(f"{nome}?")
    return codigo


def _simples(valor):
    if isinstance(valor, Decimal):
        return float(valor)
    if isinstance(valor, (datetime.date, datetime.time, datetime.datetime)):
        return str(valor)
    if isinstance(valor, (list, tuple)):
        return type(valor)(_simples(v) for v in valor)
    return valor


def sql(codigo: str, caso: dict, preparo: str) -> list[tuple]:
    try:
        import duckdb
    except ModuleNotFoundError:
        raise Parou("python -m pip install duckdb") from None
    banco = duckdb.connect(":memory:", config={"enable_external_access": "false"})
    try:
        banco.execute(preparo + "\n" + caso.get("preparo", "") + "\nSELECT 1")
        ultima = None
        for comando in duckdb.extract_statements(codigo):
            ultima = banco.execute(comando)
        colunas = [c[0] for c in ultima.description or []] if ultima else []
        linhas = _simples(ultima.fetchall()) if colunas else []
        vistos = {"linhas": linhas, "colunas": colunas}
        return [
            (
                x,
                vistos[x] if x in vistos else _simples(banco.execute(x).fetchall()),
                ast.literal_eval(q),
            )
            for x, q in caso["espera"].items()
        ]
    except duckdb.Error as erro:
        raise Parou(str(erro).split("\n\n")[0]) from None


def js(codigo: str, caso: dict, _: str) -> list[tuple]:
    codigo = _trocar_dados(codigo, caso.get("da", {}), r"^((?:const|let|var)\s+{}\s*=).*?;[ \t]*$", "{m[1]} {v};")  # fmt: skip
    olhar = [x for x in caso["espera"] if x != "saida"]
    pares = ", ".join(f"[() => ({x}), () => ({caso['espera'][x]})]" for x in olhar)
    fim = f"""
;{{ const ver = (v) => v === undefined ? "undefined" : typeof v === "number" && !Number.isFinite(v) ? String(v) : JSON.stringify(v);
process.stdout.write("\\u0001" + JSON.stringify([{pares}].map((p) => p.map((f) => ver(f()))))); }}"""
    with tempfile.TemporaryDirectory() as casa:
        arquivo = Path(casa) / "exercicio.mjs"
        arquivo.write_text(codigo + fim, encoding="utf-8")
        r = _rodar(
            ["node", "--require", str(AQUI / "isolar.cjs"), str(arquivo)], Path(os.path.realpath(casa))
        )  # fmt: skip
    if r.returncode:
        achado = re.search(r"^\w*Error.*$", r.stderr, re.M)
        raise Parou(achado[0] if achado else r.stderr.strip()[-200:])
    impresso, _, visto = r.stdout.partition("\x01")
    saida = [(x, veio, quer) for x, (veio, quer) in zip(olhar, json.loads(visto), strict=True)]
    if "saida" in caso["espera"]:
        saida.append(("saida", impresso.strip(), caso["espera"]["saida"].strip()))
    return saida


def shell(codigo: str, caso: dict, preparo: str) -> list[tuple]:
    codigo = _trocar_dados(codigo, caso.get("da", {}), r"^({}=)[^\n]*$", "{m[1]}{v}")
    with tempfile.TemporaryDirectory() as casa:
        base = Path(os.path.realpath(casa))
        pasta = base / "pasta"
        pasta.mkdir()
        antes = _rodar(["bash", "-ec", preparo + "\n" + caso.get("preparo", "") + "\ntrue"], pasta)
        if antes.returncode:
            raise Parou(antes.stderr.strip())
        arquivo = base / "exercicio.sh"
        arquivo.write_text(codigo, encoding="utf-8")
        r = _rodar(["bash", str(arquivo)], pasta)
        achados = []
        for x, quer in caso["espera"].items():
            if x == "codigo_de_saida":
                veio = str(r.returncode)
            else:
                veio = r.stdout if x == "saida" else _rodar(["bash", "-c", x], pasta).stdout
            achados.append((x, veio.strip(), quer.strip()))
        if r.returncode and r.stderr and "codigo_de_saida" not in caso["espera"]:
            raise Parou(r.stderr.strip().replace(str(arquivo), "exercicio.sh")[-200:])
        return achados


class No:
    def __init__(self, nome: str, atributos: dict, pai: No | None):
        self.nome, self.atributos, self.pai, self.filhos = nome, atributos, pai, []

    def texto(self) -> str:
        partes = [f if isinstance(f, str) else f.texto() for f in self.filhos]
        return re.sub(r"\s+", " ", "".join(partes)).strip()

    def todos(self):
        for f in self.filhos:
            if isinstance(f, No):
                yield f
                yield from f.todos()

    def serve(self, simples: str) -> bool:
        """Um pedaço de seletor: etiqueta, .classe, #id, [atributo] e [atributo="valor"]."""
        partes = re.findall(r"""^[\w*-]+|[.#][\w-]+|\[[\w-]+(?:=["']?[^\]"']*["']?)?\]""", simples)
        if not partes or "".join(partes) != simples:
            raise Parou(f"seletor que este conferidor não entende: {simples}")
        for p in partes:
            if p[0] == ".":
                ok = p[1:] in (self.atributos.get("class") or "").split()
            elif p[0] == "#":
                ok = self.atributos.get("id") == p[1:]
            elif p[0] == "[":
                nome, igual, valor = p[1:-1].partition("=")
                ok = nome in self.atributos and (
                    not igual or self.atributos[nome] == valor.strip("\"'")
                )
            else:
                ok = p in ("*", self.nome)
            if not ok:
                return False
        return True


class Leitor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.raiz = self.aqui = No("", {}, None)

    def handle_starttag(self, tag, attrs):
        no = No(tag, {k: v if v is not None else "" for k, v in attrs}, self.aqui)
        self.aqui.filhos.append(no)
        if tag not in VAZIAS:
            self.aqui = no

    def handle_startendtag(self, tag, attrs):
        self.aqui.filhos.append(
            No(tag, {k: v if v is not None else "" for k, v in attrs}, self.aqui)
        )

    def handle_endtag(self, tag):
        no = self.aqui
        while no.pai and no.nome != tag:
            no = no.pai
        if no.pai:
            self.aqui = no.pai

    def handle_data(self, data):
        self.aqui.filhos.append(data)


def ache(raiz: No, seletor: str) -> list[No]:
    """`a b` (dentro), `a > b` (filho direto) e listas com vírgula."""
    achados = []
    for um in seletor.split(","):
        partes = um.replace(">", " > ").split()
        for no in raiz.todos():
            if not no.serve(partes[-1]):
                continue
            atual, resto, certo = no, partes[:-1], True
            while resto and certo:
                direto = resto[-1] == ">"
                resto = resto[:-1] if direto else resto
                alvo, atual = resto[-1], atual.pai
                while atual and atual.nome and not atual.serve(alvo) and not direto:
                    atual = atual.pai
                certo = bool(atual and atual.nome and atual.serve(alvo))
                resto = resto[:-1]
            if certo and no not in achados:
                achados.append(no)
    return achados


def regras(css: str, dentro: str = "") -> list[tuple[str, str, dict]]:
    """[(condição do @media, seletor, {propriedade: valor})], na ordem do arquivo."""
    css, saida, i = re.sub(r"/\*.*?\*/", "", css, flags=re.S), [], 0
    while (abre := css.find("{", i)) >= 0:
        cabeca, nivel, j = css[i:abre].split(";")[-1].strip(), 1, abre + 1
        while j < len(css) and nivel:
            nivel += {"{": 1, "}": -1}.get(css[j], 0)
            j += 1
        if nivel:
            raise Parou("CSS: }")
        miolo = css[abre + 1 : j - 1]
        if cabeca.startswith("@"):
            saida += regras(miolo, " ".join(cabeca.split()))
        else:
            valores = {}
            for p in miolo.split(";"):
                nome, dois, valor = p.partition(":")
                if dois:
                    valores[nome.strip().lower()] = " ".join(valor.split())
            for s in cabeca.split(","):
                saida.append((dentro, " ".join(s.replace(">", " > ").split()), valores))
        i = j
    return saida


HERDADAS = {"color", "font", "font-family", "font-size", "font-style", "font-weight",
            "letter-spacing", "line-height", "list-style", "text-align", "visibility"}  # fmt: skip


def peso(seletor: str) -> tuple[int, int, int]:
    """Quantos ids, quantas classes e atributos, quantas etiquetas."""
    return (
        len(re.findall(r"#[\w-]+", seletor)),
        len(re.findall(r"\.[\w-]+|\[[^\]]*\]", seletor)),
        len(re.findall(r"(?:^|[\s>])[a-zA-Z][\w-]*", seletor)),
    )


def vence(css: list, raiz: No, no: No, propriedade: str, media: str) -> str | None:
    """A cascata: `!important`, estilo no elemento, peso do seletor e, no empate, a última regra."""
    candidatas, na_media = [], False
    for ordem, (onde, s, valores) in enumerate(css):
        if onde not in ("", media) or propriedade not in valores or ":" in s:
            continue
        try:
            if no not in ache(raiz, s):
                continue
        except Parou:  # seletor que este conferidor não entende
            continue
        na_media = na_media or onde == media
        valor = valores[propriedade]
        candidatas.append(("!important" in valor, False, peso(s), ordem, valor))
    for p in (no.atributos.get("style") or "").split(";"):
        nome, dois, valor = p.partition(":")
        if dois and nome.strip().lower() == propriedade:
            valor = " ".join(valor.split())
            candidatas.append(("!important" in valor, True, (0, 0, 0), len(css), valor))
    if candidatas:
        return (
            max(candidatas)[-1].replace("!important", "").strip() if na_media or not media else None
        )
    if propriedade in HERDADAS and no.pai and no.pai.nome:
        return vence(css, raiz, no.pai, propriedade, media)
    return None


def html(codigo: str, caso: dict, _: str) -> list[tuple]:
    leitor = Leitor()
    leitor.feed(codigo)
    leitor.close()
    raiz = leitor.raiz
    css = regras("\n".join(no.texto() for no in raiz.todos() if no.nome == "style"))

    def texto(seletor: str) -> list[str]:
        return [no.texto() for no in ache(raiz, seletor)]

    def atributo(seletor: str, nome: str) -> list[str | None]:
        return [no.atributos.get(nome) for no in ache(raiz, seletor)]

    def regra(seletor: str, propriedade: str, media: str = "") -> str | None:
        """O valor escrito na última regra com este seletor, mesmo que ela perca para outra."""
        valor = None
        for onde, s, valores in css:
            if onde == media and s == " ".join(seletor.replace(">", " > ").split()):
                valor = valores.get(propriedade, valor)
        return valor

    def estilo(seletor: str, propriedade: str, media: str = "") -> str | None:
        """O valor que chega à tela, seja qual for o seletor que a pessoa usou para chegar nele."""
        nos = ache(raiz, seletor) if ":" not in seletor else []
        achados = {vence(css, raiz, no, propriedade, media) for no in nos}
        return achados.pop() if len(achados) == 1 else regra(seletor, propriedade, media)

    casa = {"conta": lambda s: len(ache(raiz, s)), "texto": texto, "atributo": atributo,
            "estilo": estilo, "regra": regra, "medias": lambda: sorted({m for m, _, _ in css if m}),
            "ordem": lambda s: [no.nome for no in ache(raiz, s)]}  # fmt: skip
    return [
        (x, eval(x, {"__builtins__": {"len": len, "sorted": sorted, "set": set}}, casa), ast.literal_eval(q))
        for x, q in caso["espera"].items()
    ]  # fmt: skip


LINGUAGENS = {"sql": sql, "js": js, "shell": shell, "html": html}
