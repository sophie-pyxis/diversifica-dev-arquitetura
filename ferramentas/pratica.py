"""Exercícios de código de uma aula: ponto de partida, solução e casos que conferem o resultado.

Cada aula de código tem conteudo/pratica/<chave>.toml, com 15 exercícios nossos e pelo menos 10
katas de fora. O código é escrito uma vez, com nomes em português; `nomes` troca cada palavra
na versão em inglês. Só usa a biblioteca padrão, para rodar na máquina de quem estuda.
"""

from __future__ import annotations

import ast
import json
import re
import subprocess
import sys
import tomllib
from pathlib import Path

import pratica_outras

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "conteudo" / "pratica"
FASES = ("fixar", "variar", "consertar", "juntar", "criar")
# Final do arquivo e como se escreve um comentário em cada linguagem.
ARQUIVO = {
    "python": (".py", "# {}"), "sql": (".sql", "-- {}"), "js": (".mjs", "// {}"),
    "shell": (".sh", "# {}"), "html": (".html", "<!-- {} -->"),
}  # fmt: skip
PASTA_DA_PESSOA = {"pt": "pratica", "en": "practice"}
FALA = {
    "pt": {
        "criado": "Criei {n} exercícios em {pasta}. Abra o primeiro, resolva e rode este comando de novo.",
        "certo": "resolvido", "falta": "ainda não", "placar": "{a} de {b} resolvidos.",
        "caso": "Com {da}, {expr} deveria ser {quer}, e foi {veio}.", "normal": "os dados do arquivo",
        "usa": "O resultado está certo, mas o programa ainda precisa ter: {trecho}", "evita": "Resolva sem escrever: {trecho}",
        "erro": "O programa parou: {erro}", "nao_ha": "Não há exercícios para '{k}'. Há para: {lista}.",
    },
    "en": {
        "criado": "I created {n} exercises in {pasta}. Open the first one, solve it and run this command again.",
        "certo": "solved", "falta": "not yet", "placar": "{a} of {b} solved.",
        "caso": "With {da}, {expr} should be {quer}, and it was {veio}.", "normal": "the data in the file",
        "usa": "The result is right, but the program still needs: {trecho}", "evita": "Solve it without writing: {trecho}",
        "erro": "The program stopped: {erro}", "nao_ha": "There are no exercises for '{k}'. There are for: {lista}.",
    },
}  # fmt: skip


def trocar(texto: str, nomes: dict[str, str]) -> str:
    """Troca palavras inteiras de uma vez só, para que uma troca não alcance a outra."""
    if not nomes:
        return texto
    padrao = "|".join(re.escape(x) for x in sorted(nomes, key=len, reverse=True))
    return re.sub(rf"(?:(?<!\w)|(?<=\\[nt]))(?:{padrao})(?!\w)", lambda m: nomes[m[0]], texto)


def carregar(chave: str, idioma: str) -> dict | None:
    caminho = PASTA / f"{chave}.toml"
    if not caminho.exists():
        return None
    dados = tomllib.loads(caminho.read_text(encoding="utf-8"))
    comuns = dados.get("nomes", {})
    prontos = []
    for n, x in enumerate(dados["exercicios"], 1):
        nomes = comuns | x.get("nomes", {}) if idioma == "en" else {}
        lingua = x.get("linguagem", dados.get("linguagem", "python"))
        fixas = (
            {"linhas", "colunas", "saida", "codigo_de_saida"}
            if lingua in ("sql", "shell")
            else {"saida"}
        )
        casos = [
            {
                "da": {trocar(k, nomes): trocar(v, nomes) for k, v in c.get("da", {}).items()},
                "espera": {
                    k if k in fixas else trocar(k, nomes): trocar(v, nomes)
                    for k, v in c["espera"].items()
                },
                "preparo": trocar(c.get("preparo", ""), nomes),
            }
            for c in x["casos"]
        ]
        prontos.append(
            {"n": n, "fase": x["fase"], "casos": casos, **x[idioma]}
            | {"linguagem": lingua}
            | {"preparo": trocar(x.get("preparo", ""), nomes).strip("\n")}
            | {k: [trocar(v, nomes) for v in x.get(k, [])] for k in ("usa", "evita")}
            | {p: trocar(x[p].strip("\n"), nomes) + "\n" for p in ("inicio", "solucao")}
        )
    return {"exercicios": prontos, "katas": dados["katas"]}


CONFERE = r"""
import ast, contextlib, io, json, sys
pedido = json.load(sys.stdin)
respostas = []
for caso in pedido["casos"]:
    arvore, faltam = ast.parse(pedido["codigo"]), dict(caso["da"])
    for no in arvore.body:  # troca os dados do começo do programa pelos do caso
        if isinstance(no, ast.Assign) and isinstance(no.targets[0], ast.Name) and no.targets[0].id in faltam:
            no.value = ast.parse(faltam.pop(no.targets[0].id), mode="eval").body
    casa = {"__name__": "__main__"}
    try:
        if faltam:
            raise NameError(", ".join(faltam) + " = ?")
        impresso = io.StringIO()
        with contextlib.redirect_stdout(impresso):
            exec(compile(ast.fix_missing_locations(arvore), "exercicio.py", "exec"), casa)
        for expr, quer in caso["espera"].items():
            if expr == "saida":  # o que apareceu na tela, sem contar espaços no fim das linhas
                limpo = "\n".join(x.rstrip() for x in impresso.getvalue().strip().splitlines())
                respostas.append({"da": caso["da"], "expr": expr, "quer": quer, "veio": limpo,
                                  "passou": limpo == quer.strip()})
                continue
            with contextlib.redirect_stdout(io.StringIO()):  # um print dentro da função não atrapalha a nota
                veio, certo = eval(expr, casa), eval(quer)
                texto, igual = repr(veio), type(veio) is type(certo) and bool(veio == certo)
            respostas.append({"da": caso["da"], "expr": expr, "quer": quer, "veio": texto, "passou": igual})
    except (Exception, SystemExit) as erro:
        respostas.append({"da": caso["da"], "passou": False, "erro": f"{type(erro).__name__}: {erro}"})
json.dump(respostas, sys.stdout)
"""


def conferir(
    codigo: str, casos: list[dict], linguagem: str = "python", preparo: str = ""
) -> list[dict]:
    """Roda o programa uma vez por caso, com dados diferentes, e compara o que ele guardou."""
    if linguagem != "python":
        respostas = []
        for caso in casos:
            da = caso["da"] | ({"preparo": caso["preparo"]} if caso.get("preparo") else {})
            try:
                olhados = pratica_outras.LINGUAGENS[linguagem](codigo, caso, preparo)
            except pratica_outras.Parou as erro:
                respostas.append({"da": da, "passou": False, "erro": str(erro)})
                continue
            for expr, veio, quer in olhados:
                igual = type(veio) is type(quer) and veio == quer
                respostas.append({"da": da, "expr": expr, "quer": caso["espera"][expr],
                                  "veio": veio if isinstance(veio, str) else repr(veio), "passou": igual})  # fmt: skip
        return respostas
    try:
        ast.parse(codigo)
    except SyntaxError as erro:
        return [{"da": {}, "passou": False, "erro": f"SyntaxError: {erro.msg} (:{erro.lineno})"}]
    try:
        r = subprocess.run([sys.executable, "-I", "-c", CONFERE], input=json.dumps({"codigo": codigo, "casos": casos}),
                           capture_output=True, text=True, timeout=pratica_outras.LIMITE, check=False, encoding="utf-8")  # fmt: skip
    except subprocess.TimeoutExpired:
        return [{"da": {}, "passou": False, "erro": f"{pratica_outras.LIMITE} s"}]
    return (
        json.loads(r.stdout) if r.stdout else [{"da": {}, "passou": False, "erro": r.stderr[-300:]}]
    )


def passou(codigo: str, casos: list[dict], linguagem: str = "python", preparo: str = "") -> bool:
    return all(r["passou"] for r in conferir(codigo, casos, linguagem, preparo))


def avaliar(codigo: str, x: dict) -> list[dict]:
    """Confere o resultado e também o caminho: `usa` precisa estar no texto do programa, `evita` não."""
    respostas = conferir(codigo, x["casos"], x["linguagem"], x["preparo"])
    junto = re.sub(r"\s+", "", codigo)
    for lista, quer in ((x["usa"], True), (x["evita"], False)):
        for trecho in lista:
            tem = re.sub(r"\s+", "", trecho) in junto
            respostas.append({"da": {}, "trecho": trecho, "quer": quer, "passou": tem is quer})
    return respostas


def cabecalho(x: dict) -> str:
    comentario = ARQUIVO[x["linguagem"]][1]
    linhas = [
        f"{x['n']}. {x['titulo']}",
        *x["pedido"].strip().split("\n"),
        *x["preparo"].split("\n"),
    ]
    return "\n".join(comentario.format(p) for p in linhas if p)


def linha_de_comando(args: list[str]) -> int:
    idioma = "pt" if "--pt" in args else "en"
    fala, soltos = FALA[idioma], [a for a in args if not a.startswith("--")]
    chave = soltos[0] if soltos else ""
    aula = carregar(chave, idioma) if re.fullmatch(r"\w+", chave) else None
    if not aula:
        lista = ", ".join(sorted(p.stem for p in PASTA.glob("*.toml")))
        print(fala["nao_ha"].format(k=chave, lista=lista))
        return 2
    pasta = Path.cwd() / PASTA_DA_PESSOA[idioma] / chave
    if not pasta.exists():
        pasta.mkdir(parents=True)
        for x in aula["exercicios"]:
            final = ARQUIVO[x["linguagem"]][0]
            (pasta / f"{x['n']:02}{final}").write_text(
                f"{cabecalho(x)}\n\n{x['inicio']}", encoding="utf-8"
            )
        print(fala["criado"].format(n=len(aula["exercicios"]), pasta=pasta.relative_to(Path.cwd())))
        return 0
    so = int(soltos[1]) if len(soltos) > 1 else None
    certos = 0
    for x in aula["exercicios"]:
        if so and x["n"] != so:
            continue
        arquivo = pasta / f"{x['n']:02}{ARQUIVO[x['linguagem']][0]}"
        # O pedido no topo do arquivo não é resposta da pessoa: sai antes de conferir `usa` e `evita`.
        respostas = avaliar(arquivo.read_text(encoding="utf-8").replace(cabecalho(x), "", 1), x)
        ok = all(r["passou"] for r in respostas)
        certos += ok
        print(f"{x['n']:02}  {fala['certo'] if ok else fala['falta']:<10} {x['titulo']}")
        if so and not ok:
            r = next(r for r in respostas if not r["passou"])
            dados = ", ".join(f"{k} = {v}" for k, v in r["da"].items()) or fala["normal"]
            print(
                "    "
                + (
                    fala["usa" if r["quer"] else "evita"].format(trecho=r["trecho"])
                    if "trecho" in r
                    else fala["erro"].format(erro=r["erro"])
                    if "erro" in r
                    else fala["caso"].format(**{**r, "da": dados})
                )
            )
    if not so:
        print(fala["placar"].format(a=certos, b=len(aula["exercicios"])))
    return 0
