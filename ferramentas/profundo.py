"""O texto longo de cada aula, que cresce dentro das partes que ela já tem.

`conteudo/textos/<chave>.md` (pt) e `conteudo/textos-en/<chave>.md` (en) têm um bloco por parte
da aula (`# ideia`, `# linhas`...). `conteudo/referencias/<chave>.toml` guarda as obras citadas.

Aceita: `## subtítulo`, `### subtítulo menor`, parágrafos, listas, tabelas, `$x$`, `$$ fórmula $$`,
[@id] para citar, ```linguagem rodar``` para código executado, ```svg``` para desenho e quadros
`::: teorema Título` ... `:::`.
"""

from __future__ import annotations

import html
import re
import shlex
import tomllib
from pathlib import Path

from latex2mathml.converter import convert

RAIZ = Path(__file__).resolve().parents[1]
PASTAS = {"pt": "textos", "en": "textos-en"}
LIMITE = 40_000
QUADROS = {
    "definicao": {"pt": "Definição", "en": "Definition"},
    "teorema": {"pt": "Teorema", "en": "Theorem"},
    "lema": {"pt": "Lema", "en": "Lemma"},
    "demonstracao": {"pt": "Demonstração", "en": "Proof"},
    "exemplo": {"pt": "Exemplo", "en": "Example"},
    "experimento": {"pt": "Experimento", "en": "Experiment"},
    "debate": {"pt": "Debate entre autores", "en": "Debate between authors"},
    "limite": {"pt": "Limite do que se sabe", "en": "Limit of what is known"},
    "aberto": {"pt": "Problema em aberto", "en": "Open problem"},
    "exercicio": {"pt": "Exercício", "en": "Exercise"},
    "solucao": {"pt": "Ver a solução", "en": "Show the solution"},
}
LEITURA = {
    "inteira": {"pt": "Li o texto completo.", "en": "I read the full text."},
    "parcial": {"pt": "Li só parte do texto.", "en": "I read only part of the text."},
    "resumo": {"pt": "Li só o resumo.", "en": "I read only the abstract."},
    "ficha": {
        "pt": "Li só a ficha da obra, sem acesso ao texto nem ao resumo.",
        "en": "I read only the record of the work, with no access to the text or abstract.",
    },
}
TRABALHOS = {
    "Tese de doutorado": "PhD thesis",
    "Tese de livre-docência": "Habilitation thesis",
    "Dissertação de mestrado": "Master's dissertation",
    "Trabalho de conclusão de curso": "Undergraduate dissertation",
    "Relatório técnico": "Technical report",
    "Norma internacional": "International standard",
}
EXECUTA = {"python", "sql", "js", "ts", "shell", "c"}


def caminho(chave: str, idioma: str) -> Path:
    return RAIZ / "conteudo" / PASTAS[idioma] / f"{chave}.md"


def referencias(chave: str) -> dict[str, dict]:
    arquivo = RAIZ / "conteudo" / "referencias" / f"{chave}.toml"
    if not arquivo.exists():
        return {}
    lista = tomllib.loads(arquivo.read_text(encoding="utf-8")).get("ref", [])
    fichas = {r["id"]: r for r in lista}
    if len(fichas) != len(lista):
        raise ValueError(f"{chave}: referência com id repetido")
    return fichas


def separar(texto: str) -> dict[str, str]:
    """Um pedaço de texto por parte da aula. Um `#` dentro de código não conta."""
    partes, atual, codigo = {}, None, False
    for linha in texto.splitlines():
        if linha.startswith("```"):
            codigo = not codigo
        if not codigo and (m := re.fullmatch(r"# (\w+)\s*", linha)):
            atual = m[1]
            if atual in partes:
                raise ValueError(f"parte repetida: {atual}")
            partes[atual] = []
        elif atual is not None:
            partes[atual].append(linha)
        elif linha.strip():
            raise ValueError(f"texto antes da primeira parte: {linha[:60]!r}")
    return {k: "\n".join(v).strip("\n") for k, v in partes.items()}


def prosa(texto: str) -> str:
    """O que a pessoa lê, sem código, desenho, fórmula nem citação."""
    texto = re.sub(r"(?ms)^```.*?^```\s*$", " ", texto)
    texto = re.sub(r"(?s)\$\$.*?\$\$", " ", texto)
    texto = re.sub(r"\$[^$\n]+\$", " ", texto)
    texto = re.sub(r"`[^`\n]*`", " ", texto)
    texto = re.sub(r"\[(?:@|aula:)[^\]]+\]", " ", texto)
    texto = re.sub(r"\]\(https?://[^)]*\)", "]", texto)
    return re.sub(r"(?m)^:::[ \t]*\w*", " ", texto)


def palavras(texto: str) -> int:
    return len(re.findall(r"\w+(?:[-'’]\w+)*", prosa(texto)))


class Leitor:
    """Transforma o texto de uma aula em HTML. Guarda a ordem das citações e dos subtítulos."""

    def __init__(self, chave: str, idioma: str, executar, colorir, terminal, aula):
        self.chave, self.idioma = chave, idioma
        self.executar, self.colorir, self.terminal = executar, colorir, terminal
        self.aula = aula
        self.refs = referencias(chave)
        self.ordem: list[str] = []
        self.voltas: dict[str, int] = {}
        self.titulos: list[tuple[str, str, str]] = []
        self.contas: dict[str, int] = {}
        texto = caminho(chave, idioma).read_text(encoding="utf-8")
        self.palavras = palavras(texto)
        self.partes = {}
        for parte, corpo in separar(texto).items():
            self.parte = parte
            self.partes[parte] = f'<div class="fundo">{self.blocos(corpo.splitlines())}</div>'

    # texto corrido -----------------------------------------------------------------

    def formula(self, tex: str, bloco: bool = False) -> str:
        saida = convert(tex.strip(), display="block" if bloco else "inline")
        # `1{,}3` é um número só: 1,3.
        virgula = re.compile(
            r"<mn>(\d+)</mn>\s*<mrow>\s*<mo>(?:,|&#x0*2C;)</mo>\s*</mrow>\s*<mn>(\d+)</mn>", re.I
        )
        while (novo := virgula.sub(r"<mn>\1,\2</mn>", saida)) != saida:
            saida = novo
        virgula2 = re.compile(
            r"<mn>([\d,]+)</mn>\s*<mrow>\s*<mo>(?:,|&#x0*2C;)</mo>\s*</mrow>\s*<mn>(\d+)</mn>", re.I
        )
        saida = virgula2.sub(r"<mn>\1,\2</mn>", saida)
        return re.sub(r'\s*xmlns="[^"]+"', "", saida, count=1)

    def na_linha(self, tex: str) -> str:
        """Fórmula no meio da frase. A longa ganha uma caixa que rola no celular, em vez de vazar."""
        pronta = self.formula(tex)
        return f'<span class="flonga">{pronta}</span>' if len(tex) > 34 else pronta

    def citar(self, dentro: str) -> str:
        itens = []
        for pedaco in dentro.split(";"):
            m = re.fullmatch(r"\s*@([\w-]+)\s*(?:,\s*(.+?))?\s*", pedaco)
            if not m or m[1] not in self.refs:
                raise ValueError(f"{self.chave}: citação sem referência: {pedaco!r}")
            nome, onde = m[1], m[2]
            if nome not in self.ordem:
                self.ordem.append(nome)
            n = self.ordem.index(nome) + 1
            self.voltas[nome] = self.voltas.get(nome, 0) + 1
            if onde and self.idioma == "en":  # a página citada é a mesma; muda só o "e"
                onde = re.sub(r"(?<=\d) e (?=\d)", " and ", onde)
            local = f", {html.escape(onde)}" if onde else ""
            itens.append(f'<a href="#ref-{n}" id="cit-{n}-{self.voltas[nome]}">{n}</a>{local}')
        return f'<span class="cita">[{"; ".join(itens)}]</span>'

    def ligar(self, chave: str) -> str:
        arquivo, titulo = self.aula(chave)
        if (
            not arquivo
        ):  # aula ainda em escrita: o título aparece, e o link nasce quando ela entrar no ar
            return f"<em>{html.escape(titulo)}</em>"
        return f'<a href="{arquivo}">{html.escape(titulo)}</a>'

    def linha(self, texto: str) -> str:
        guardados: list[str] = []

        def guardar(pronto: str) -> str:
            guardados.append(pronto)
            return f"\x00{len(guardados) - 1}\x00"

        texto = re.sub(r"`([^`]+)`", lambda m: guardar(f"<code>{html.escape(m[1])}</code>"), texto)
        texto = texto.replace(r"\$", "\x01")
        texto = re.sub(r"\$([^$]+)\$", lambda m: guardar(self.na_linha(m[1])), texto)
        texto = re.sub(r"\[(@[^\]]+)\]", lambda m: guardar(self.citar(m[1])), texto)
        texto = re.sub(r"\[aula:(\w+)\]", lambda m: guardar(self.ligar(m[1])), texto)
        texto = html.escape(texto, quote=False).replace("\x01", "$")
        texto = re.sub(r"\[([^\]]+)\]\((https?://[^)\s]+)\)", r'<a href="\2">\1</a>', texto)
        texto = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", texto)
        texto = re.sub(r"(?<![\w*])\*([^*\s][^*]*)\*(?![\w*])", r"<em>\1</em>", texto)
        return re.sub("\x00(\\d+)\x00", lambda m: guardados[int(m[1])], texto)

    # blocos ------------------------------------------------------------------------

    def blocos(self, linhas: list[str]) -> str:
        saida, i = [], 0
        while i < len(linhas):
            atual = linhas[i]
            if not atual.strip():
                i += 1
            elif atual.startswith("```"):
                fim = self.achar(linhas, i, lambda x: x.rstrip() == "```", "código sem fim")
                saida.append(self.cerca(atual[3:].strip(), "\n".join(linhas[i + 1 : fim])))
                i = fim + 1
            elif atual.startswith(":::"):
                fim = self.fim_do_quadro(linhas, i)
                saida.append(self.quadro(atual[3:].strip(), linhas[i + 1 : fim]))
                i = fim + 1
            elif atual.startswith("$$"):
                if atual.rstrip().endswith("$$") and len(atual.strip()) > 4:
                    fim, tex = i, atual.strip()[2:-2]
                else:
                    fim = self.achar(
                        linhas, i, lambda x: x.rstrip().endswith("$$"), "fórmula sem fim"
                    )
                    tex = "\n".join(linhas[i : fim + 1]).strip()[2:-2]
                saida.append(f'<div class="formula" tabindex="0">{self.formula(tex, True)}</div>')
                i = fim + 1
            elif m := re.match(r"(##|###) (.+)", atual):
                saida.append(self.titulo(m[1], m[2].strip()))
                i += 1
            elif atual.startswith("|"):
                fim = i
                while fim < len(linhas) and linhas[fim].startswith("|"):
                    fim += 1
                saida.append(self.tabela(linhas[i:fim]))
                i = fim
            elif re.match(r"(?:- |\d+\. )", atual):
                html_lista, i = self.lista(linhas, i)
                saida.append(html_lista)
            elif re.match(r"#+ |> ", atual):
                raise ValueError(f"{self.chave}: marca que o leitor não conhece: {atual[:60]!r}")
            else:
                fim = i
                while fim < len(linhas) and linhas[fim].strip() and not re.match(
                    r"```|:::|\$\$|#+ |\||- |\d+\. ", linhas[fim] if fim > i else "x"
                ):  # fmt: skip
                    fim += 1
                saida.append(f"<p>{self.linha(' '.join(x.strip() for x in linhas[i:fim]))}</p>")
                i = fim
        return "".join(saida)

    def achar(self, linhas: list[str], i: int, serve, falha: str) -> int:
        for k in range(i + 1, len(linhas)):
            if serve(linhas[k]):
                return k
        raise ValueError(f"{self.chave}: {falha}: {linhas[i][:60]!r}")

    def fim_do_quadro(self, linhas: list[str], i: int) -> int:
        fundo, codigo = 0, False
        for k in range(i, len(linhas)):
            if linhas[k].startswith("```"):
                codigo = not codigo
            elif not codigo and linhas[k].startswith(":::"):
                fundo += 1 if linhas[k][3:].strip() else -1
                if not fundo:
                    return k
        raise ValueError(f"{self.chave}: quadro sem fim: {linhas[i][:60]!r}")

    def titulo(self, marca: str, texto: str) -> str:
        nivel = len(marca) + 1
        nome = f"{self.parte}-{len(self.titulos) + 1}"
        self.titulos.append((self.parte, nome, texto) if nivel == 3 else (self.parte, "", texto))
        return f'<h{nivel} id="{nome}">{self.linha(texto)}</h{nivel}>'

    def quadro(self, cabeca: str, linhas: list[str]) -> str:
        tipo, _, nome = cabeca.partition(" ")
        if tipo not in QUADROS:
            raise ValueError(f"{self.chave}: quadro desconhecido: {tipo!r}")
        rotulo, corpo = QUADROS[tipo][self.idioma], self.blocos(linhas)
        if tipo == "solucao":
            return (
                f'<details class="esconde"><summary>{rotulo}</summary><div>{corpo}</div></details>'
            )
        if tipo in ("definicao", "teorema", "lema", "exercicio", "experimento"):
            self.contas[tipo] = self.contas.get(tipo, 0) + 1
            rotulo += f" {self.contas[tipo]}"
            # A numeração é automática: um número escrito no título sairia dobrado ("Exercício 4. 4.").
            nome = re.sub(r"^\d+\.\s+", "", nome)
        titulo = f"{rotulo}. {self.linha(nome)}" if nome else rotulo
        return f'<div class="quadro q-{tipo}"><p class="quadro-t">{titulo}</p>{corpo}</div>'

    def tabela(self, linhas: list[str]) -> str:
        celulas = [
            [
                c.strip().replace("\x02", "|")
                for c in x.replace(r"\|", "\x02").strip().strip("|").split("|")
            ]
            for x in linhas
        ]
        if len(celulas) < 3 or not all(re.fullmatch(r":?-+:?", c) for c in celulas[1]):
            raise ValueError(f"{self.chave}: tabela sem linha de separação: {linhas[0][:60]!r}")
        if len({len(c) for c in celulas}) != 1:
            raise ValueError(
                f"{self.chave}: tabela com linhas de tamanhos diferentes: {linhas[0][:60]!r}"
            )
        cabeca = "".join(f'<th scope="col">{self.linha(c)}</th>' for c in celulas[0])
        corpo = "".join(
            f'<tr><th scope="row">{self.linha(x[0])}</th>'
            + "".join(f"<td>{self.linha(c)}</td>" for c in x[1:])
            + "</tr>"
            for x in celulas[2:]
        )
        return (
            f'<div class="rola" tabindex="0"><table><thead><tr>{cabeca}</tr></thead>'
            f"<tbody>{corpo}</tbody></table></div>"
        )

    def lista(self, linhas: list[str], i: int) -> tuple[str, int]:
        numerada = linhas[i][0].isdigit()
        marca = re.compile(r"\d+\. " if numerada else r"- ")
        itens: list[list[str]] = []
        while i < len(linhas):
            if m := marca.match(linhas[i]):
                itens.append([linhas[i][m.end() :]])
            elif linhas[i].startswith("  ") and linhas[i].strip():
                itens[-1].append(linhas[i].strip())
            elif not linhas[i].strip() and i + 1 < len(linhas) and marca.match(linhas[i + 1]):
                pass
            else:
                break
            i += 1
        rotulo = "ol" if numerada else "ul"
        corpo = "".join(f"<li>{self.linha(' '.join(x))}</li>" for x in itens)
        return f"<{rotulo}>{corpo}</{rotulo}>", i

    def cerca(self, cabeca: str, corpo: str) -> str:
        partes = shlex.split(cabeca)
        nome = partes[0] if partes else "texto"
        opcoes = dict(p.split("=", 1) for p in partes[1:] if "=" in p)
        if nome == "svg":
            if not opcoes.get("alt") or not opcoes.get("legenda"):
                raise ValueError(f"{self.chave}: desenho sem alt ou legenda")
            alt = html.escape(opcoes["alt"], quote=True)
            arte = corpo.strip().replace("<svg ", f'<svg role="img" aria-label="{alt}" ', 1)
            return (
                f'<figure class="visual"><div class="arte" tabindex="0" role="group" aria-label="{alt}">{arte}</div>'
                f'<figcaption><span class="como">{self.linha(opcoes["legenda"])}</span></figcaption></figure>'
            )
        bloco = self.colorir(corpo, nome)
        if "rodar" not in partes[1:]:
            return bloco
        if nome not in EXECUTA:
            raise ValueError(f"{self.chave}: não sei rodar {nome}")
        r = self.executar(corpo + "\n", nome)
        if r["erro"] and "falha" not in partes[1:]:
            raise ValueError(f"{self.chave}: código com erro: {r['erro']['texto'][-400:]}")
        saida = (
            r["saida"]
            if not r["erro"]
            else (r["saida"] if nome in ("python", "sql") else "") + r["erro"]["texto"]
        )
        return bloco + self.terminal(saida)

    # fim da aula -------------------------------------------------------------------

    def bibliografia(self, titulo: str, volta: str) -> str:
        itens = ""
        for n, nome in enumerate(self.ordem, 1):
            r = self.refs[nome]
            itens += (
                f'<li id="ref-{n}"><a href="{html.escape(r["url"])}">{html.escape(self.obra(r["texto"]))}</a>'
                f"<small>{self.simples(r[self.idioma])} {LEITURA[r['lido']][self.idioma]} "
                f'<a href="#cit-{n}-1">{volta}</a></small></li>'
            )
        return (
            f'<h3 id="fontes-citadas">{titulo}</h3><ol class="fontes citadas">{itens}</ol>'
            if itens
            else ""
        )

    def obra(self, texto: str) -> str:
        """A ficha da obra é uma só. Em inglês mudam o "e" entre autores e o tipo do trabalho."""
        if self.idioma == "pt":
            return texto
        autores, ano, resto = texto.partition(" (")
        autores = (
            autores.replace(" e outros", " and others")
            .replace(" e outras", " and others")
            .replace(" e ", " and ")
        )
        for pt, en in TRABALHOS.items():
            resto = resto.replace(pt, en)
        return autores + ano + resto

    def simples(self, texto: str) -> str:
        return html.escape(texto, quote=False)
