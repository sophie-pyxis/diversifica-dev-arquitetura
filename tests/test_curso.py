"""Percorre todas as aulas. Uma aula só conta como pronta se passar por aqui."""

import ast
import difflib
import html
import json
import re
import sys
import tomllib
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path

import pytest

RAIZ = Path(__file__).parents[1]
sys.path.insert(0, str(RAIZ / "ferramentas"))

import desenhar  # noqa: E402
import fontes as banco  # noqa: E402
import gerar  # noqa: E402
import mapa  # noqa: E402
import prancha  # noqa: E402
import pratica  # noqa: E402
import profundo  # noqa: E402
import quadros  # noqa: E402
from executar import executar  # noqa: E402
from textos import CONTEUDO, TEXTOS  # noqa: E402


def idioma(caminho):
    return "en" if caminho.parent.name.endswith("-en") else "pt"


AULAS = [
    p for pasta in CONTEUDO.values() for p in sorted((RAIZ / "conteudo" / pasta).glob("*.toml"))
]
PAGINAS = [
    p
    for chave in ("pagina_trilha", "pagina_mapa", "pagina_leituras", "pasta_aulas", "pasta_provas")
    for alvo in TEXTOS[chave].values()
    for p in ([RAIZ / alvo] if alvo.endswith(".html") else sorted((RAIZ / alvo).glob("*.html")))
]
aulas = pytest.mark.parametrize("caminho", AULAS, ids=lambda p: f"{idioma(p)}-{p.stem}")
paginas = pytest.mark.parametrize("pagina", PAGINAS, ids=lambda p: str(p.relative_to(RAIZ)))


@aulas
def test_codigo_da_aula(caminho):
    a = gerar.carregar_aula(caminho)
    if a["linguagem"] in ("html", "texto"):
        assert a["quebre"]["codigo"].strip() != a["quebre"]["conserto"].strip()
        return
    for parte in ("_rodada", "_quebra", "_conserto", "_solucao"):
        assert "passos demais" not in str(a[parte]["erro"]), (
            f"{parte}: laço longo no nível principal"
        )
    assert a["_rodada"]["erro"] is None, a["_rodada"]["erro"]
    assert a["_conserto"]["erro"] is None, a["_conserto"]["erro"]
    assert a["_solucao"]["erro"] is None, a["_solucao"]["erro"]
    assert a["_solucao"]["saida"].strip(), "a solução não mostra nada"
    # Exemplo quebrado falha, ou mostra um resultado diferente do conserto.
    assert a["_quebra"]["erro"] or a["_quebra"]["saida"] != a["_conserto"]["saida"]


@aulas
def test_execucao_se_repete(caminho):
    """Ordem de leitura ou sorteio não pode mudar a página de uma geração para outra."""
    a = gerar.carregar_aula(caminho)
    codigo, lingua, preparo = a["preveja"]["codigo"], a["linguagem"], a.get("preparo", "")
    with ThreadPoolExecutor(3) as fila:
        novas = fila.map(
            lambda _: executar(codigo, lingua, preparo, idioma(caminho), novo=True), range(3)
        )
        assert all(r == a["_rodada"] for r in novas)


@aulas
def test_toda_linha_tem_explicacao(caminho):
    a = tomllib.loads(caminho.read_text(encoding="utf-8"))
    codigo = a["preveja"]["codigo"]
    fecha = re.compile(r"[\s)\]};,]*|\s*(</[\w-]+>\s*)+|\s*(EOF|fi|done|esac)\s*")
    com_texto = [i for i, t in enumerate(codigo.splitlines(), 1) if not fecha.fullmatch(t)]
    assert [x["n"] for x in a["linhas"]] == com_texto


@aulas
def test_partes_da_aula(caminho):
    a = tomllib.loads(caminho.read_text(encoding="utf-8"))
    ficha = mapa.todas()[caminho.stem]
    assert 10 <= a["minutos"] <= 20
    assert 2 <= len(a["lembrar"]["perguntas"]) <= 4
    assert len(a["visuais"]) >= 2
    assert (
        len(
            {
                v.get("spec") and json.loads(v["spec"]).get("type", "fluxo") or v["id"]
                for v in a["visuais"]
            }
        )
        >= 2
    )
    assert all(v["alt"] and v["como"] for v in a["visuais"])
    assert {v["secao"] for v in a["visuais"]} <= set(gerar.SECOES[:-1]), "secao desconhecida"
    assert "arquitetura" in a or ficha.tipo != "arquitetura"
    if a.get("linguagem", "python") == "python":
        ast.parse(a["agora"]["solucao"])


FORA_DO_TEXTO = {"codigo", "conserto", "solucao", "preparo", "svg", "spec", "url", "fontes", "id"}
PROIBIDAS = {
    "pt": r"é fácil|é simples|\bbasta\b|\bsimplesmente\b|\bobviamente\b|—",
    "en": r"\b(?:easy|easily|simply|obviously|just(?! culture))\b|—"
    r"|\b(?:colors?|behaviors?|favorites?|centers?|(?:organiz|recogniz|summariz|prioritiz|normaliz|optimiz)\w*"
    r"|analyz\w*|labeled|canceled|modeling|fulfill|catalogs?|dialog)\b",
}


def prosa(parte):
    """Só o que a pessoa lê como texto, sem código nem nomes entre crases."""
    if isinstance(parte, dict):
        return " ".join(prosa(v) for k, v in parte.items() if k not in FORA_DO_TEXTO)
    if isinstance(parte, list):
        return " ".join(map(prosa, parte))
    return re.sub(r"`[^`]*`", "", parte) if isinstance(parte, str) else ""


@aulas
def test_texto(caminho):
    texto = prosa(tomllib.loads(caminho.read_text(encoding="utf-8")))
    assert not re.findall(PROIBIDAS[idioma(caminho)], texto, re.I)


def forma(a):
    """O que as duas línguas precisam ter em comum."""
    return {
        "campos": sorted(a), "minutos": a["minutos"], "linguagem": a.get("linguagem", "python"),
        "linhas": [x["n"] for x in a["linhas"]], "passos": len(a["rodar"].get("passos", [])), "perguntas": len(a["lembrar"]["perguntas"]),
        "visuais": [(v["id"], v["secao"], sorted(set(v) & {"svg", "spec", "imagem"})) for v in a["visuais"]],
        "opcoes": [o.get("escolhida") for o in a.get("arquitetura", {}).get("opcoes", [])],
        "fontes": [(f["tipo"], f["url"].replace("python.org/pt-br/", "python.org/")) for f in a["fontes"]],
    }  # fmt: skip


@aulas
def test_duas_linguas(caminho):
    """Toda aula existe em inglês e em português, com a mesma estrutura."""
    par = RAIZ / "conteudo" / CONTEUDO["pt" if idioma(caminho) == "en" else "en"] / caminho.name
    assert par.exists(), f"falta {par.relative_to(RAIZ)}"
    uma, outra = (tomllib.loads(p.read_text(encoding="utf-8")) for p in (caminho, par))
    assert forma(uma) == forma(outra)
    assert uma["ideia"] != outra["ideia"]


def test_diagramas_em_dia():
    for lingua, nome, spec in desenhar.specs():
        svg = desenhar.destino(lingua, nome).read_text(encoding="utf-8")
        assert f"spec {desenhar.impressao(spec)}" in svg, f"{nome}: rode ferramentas/desenhar.py"


def test_paginas_em_dia():
    velhas, mudou = [], []
    for p, t in gerar.paginas().items():
        antes = p.read_text(encoding="utf-8")
        if antes != t:
            velhas.append(p.name)
            linhas = difflib.unified_diff(antes.splitlines(), t.splitlines(), lineterm="", n=0)
            mudou += [x[:300] for x in list(linhas)[2:12]]
    assert not velhas, f"rode ferramentas/gerar.py: {velhas}\n" + "\n".join(mudou[:30])


def test_mapa():
    fichas = mapa.todas()
    inglesas = mapa.todas(mapa.carregar("en"))
    assert list(fichas) == list(inglesas)
    for grupo in (fichas, inglesas):
        titulos = [a.titulo for a in grupo.values()]
        assert not {t for t in titulos if titulos.count(t) > 1}
    assert len(fichas) == sum(len(n.aulas) for n in mapa.carregar())
    for a in fichas.values():
        for p in a.pre:
            assert fichas[p].numero < a.numero, f"{a.chave} usa {p} antes da hora"


def test_endereco_antigo_leva_ao_novo():
    """O número muda quando os níveis mudam de ordem. O resto do nome precisa achar uma aula só."""
    for idioma in ("pt", "en"):
        nomes = [a.arquivo.split("-", 1)[1] for a in mapa.todas(mapa.carregar(idioma)).values()]
        assert len(nomes) == len(set(nomes))
    for a in mapa.todas().values():
        for p in a.depois:
            assert mapa.todas()[p].numero > a.numero, f"{a.chave} manda para trás em {p}"


def test_casos_de_base():
    """Cada caso aponta para um projeto público, com o que olhar e o que entregar nas duas línguas."""
    casos = gerar.casos()
    assert len({c["id"] for c in casos}) == len(casos) == len({c["repo"] for c in casos})
    for c in casos:
        ligadas = [x["chave"] for x in c.get("aulas", [])]
        assert set(ligadas) <= set(mapa.todas()) and len(ligadas) == len(set(ligadas)), c["id"]
        for lingua in ("pt", "en"):
            textos = [
                *c[lingua].values(),
                *(v for x in c.get("aulas", []) for v in x[lingua].values()),
            ]
            assert all(textos) and not re.findall(PROIBIDAS[lingua], " ".join(textos), re.I), c[
                "id"
            ]


def test_tipos_de_prova():
    niveis = {n.numero for n in mapa.carregar()}
    for p in gerar.provas():
        assert p["tipo"] in gerar.TIPOS_DE_PROVA and set(p["niveis"]) <= niveis
        assert p["tipo"] == "bloco" or len(p["niveis"]) == 1, p["chave"]


def test_cobertura_do_manual():
    """Toda seção e todo bloco do manual têm ao menos uma aula no mapa."""
    secoes, blocos = mapa.cobertura()
    assert len(secoes) == mapa.manual()["total"] and len(blocos) == mapa.manual()["blocos"]
    assert not [s for s, aulas in secoes.items() if not aulas]
    assert not [b for b, aulas in blocos.items() if not aulas]


@aulas
def test_fontes(caminho):
    """Artigo, tese ou norma em toda aula. Nada de enciclopédia aberta, fórum ou agregador."""
    fontes = tomllib.loads(caminho.read_text(encoding="utf-8"))["fontes"]
    assert {f["tipo"] for f in fontes} <= set(gerar.TIPOS_DE_FONTE)
    assert any(f["tipo"] in ("cientifica", "tese", "norma") for f in fontes)
    conferidas = banco.banco()
    for f in fontes:
        assert f["apoia"] and f["url"].startswith("https://")
        assert not any(d in f["url"].lower() for d in banco.RECUSADAS), f["url"]
        if "doi.org/" in f["url"]:
            doi = f["url"].split("doi.org/")[1].lower()
            ficha = conferidas.get(f"https://doi.org/{doi}")
            assert ficha, f"{doi}: rode ferramentas/fontes.py doi"
            assert doi in f["apoia"].lower(), "escreva o DOI"
            assert str(ficha["ano"]) in f["texto"], f"{doi} é de {ficha['ano']}"
            assert not ficha["autores"] or ficha["autores"][0].lower() in f["texto"].lower(), ficha
        elif f["tipo"] != "autora":
            assert f["url"] in conferidas, f"{f['url']}: rode ferramentas/fontes.py url"


def esqueleto(texto):
    """O que o texto longo precisa ter igual nas duas línguas, na mesma ordem."""
    saida = {}
    for parte, corpo in profundo.separar(texto).items():
        saida[parte] = {
            "titulos": [len(x) for x in re.findall(r"(?m)^(#{2,3}) ", corpo)],
            "quadros": re.findall(r"(?m)^:::[ \t]*(\w+)", corpo),
            "codigos": re.findall(r"(?m)^```(\w+(?: rodar)?)", corpo),
            "citadas": sorted(
                set(re.findall(r"@([\w-]+)", " ".join(re.findall(r"\[@[^\]]+\]", corpo))))
            ),
        }
    return saida


@aulas
def test_texto_longo(caminho):
    """Cresce dentro das partes da aula, cita só obra conferida e diz o que foi lido de cada uma."""
    lingua, chave = idioma(caminho), caminho.stem
    arquivo = profundo.caminho(chave, lingua)
    if not arquivo.exists():
        assert not profundo.caminho(chave, "pt").exists() and not profundo.referencias(chave)
        return
    texto = arquivo.read_text(encoding="utf-8")
    assert set(profundo.separar(texto)) <= set(gerar.SECOES[:-1]), (
        "o texto só cresce nas partes da aula"
    )
    assert profundo.palavras(texto) <= profundo.LIMITE
    par = profundo.caminho(chave, "pt" if lingua == "en" else "en").read_text(encoding="utf-8")
    assert esqueleto(texto) == esqueleto(par)
    assert not re.findall(PROIBIDAS[lingua], profundo.prosa(texto), re.I)
    gerar.usar(lingua)
    fundo = gerar.ler_fundo(chave)
    assert set(fundo.ordem) == set(fundo.refs), "há obra na lista que o texto não cita"
    conferidas = banco.banco()
    for r in fundo.refs.values():
        assert (
            r["tipo"] in gerar.TIPOS_DE_FONTE
            and r["lido"] in profundo.LEITURA
            and r["pt"]
            and r["en"]
        )
        assert not any(d in r["url"].lower() for d in banco.RECUSADAS), r["url"]
        if "doi.org/" in r["url"]:
            ficha = conferidas.get("https://doi.org/" + r["url"].split("doi.org/")[1].lower())
            assert ficha, f"{r['url']}: rode ferramentas/fontes.py doi"
            assert str(ficha["ano"]) in r["texto"], f"{r['url']} é de {ficha['ano']}"
            assert not ficha["autores"] or ficha["autores"][0].lower() in r["texto"].lower(), ficha
        else:
            assert r["url"] in conferidas, f"{r['url']}: rode ferramentas/fontes.py url"


NUVEM = re.compile(
    r"boto3|azure\.|google\.cloud|databricks[._](?:sdk|connect|sql|cli)|import databricks|dbutils|SparkSession"
)
LOCAL = re.compile(r"127\.0\.0\.1|localhost|mock_aws|local\[")
REAL = re.compile(
    r"amazonaws\.com|core\.windows\.net|googleapis\.com|cloud\.databricks\.com|azuredatabricks\.net"
    r"|AWS_PROFILE|profile_name|\.databrickscfg|AKIA[0-9A-Z]{16}"
)


def test_so_a_maquina_local():
    """Aula e laboratório usam emulador local. Nenhum aponta para uma nuvem de verdade."""
    codigos = {p.name: p.read_text(encoding="utf-8") for p in (RAIZ / "labs").rglob("*.py")}
    for p in AULAS:
        a = tomllib.loads(p.read_text(encoding="utf-8"))
        codigos[f"{idioma(p)}-{p.name}"] = "\n".join(
            (a["preveja"]["codigo"], a["quebre"]["codigo"], a["quebre"]["conserto"], a["agora"]["solucao"])
        )  # fmt: skip
    for nome, codigo in codigos.items():
        assert not REAL.search(codigo), nome
        assert not NUVEM.search(codigo) or LOCAL.search(codigo), f"{nome}: use o emulador local"


def test_rede_de_fora_fica_fechada():
    r = executar("import socket\nsocket.create_connection(('example.com', 443), 2)")
    assert r["erro"] and r["erro"]["tipo"] == "PermissionError"
    casa = executar(
        "import os\nprint(os.environ.get('AWS_PROFILE'), len(os.listdir(os.path.expanduser('~'))))"
    )
    assert casa["saida"] == "None 0\n"


class Leitor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.sem_alt = [], [], 0

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if "id" in d:
            self.ids.append(d["id"])
        self.links += [d[k] for k in ("href", "src") if d.get(k)]
        self.sem_alt += tag == "img" and not d.get("alt")


@paginas
def test_links_e_ids(pagina):
    texto = pagina.read_text(encoding="utf-8")
    leitor = Leitor()
    leitor.feed(texto)
    assert len(leitor.ids) == len(set(leitor.ids)), "id repetido"
    assert not leitor.sem_alt
    for link in leitor.links:
        if link.startswith("http"):
            continue
        arquivo, _, ancora = link.partition("#")
        alvo = (pagina.parent / arquivo).resolve() if arquivo else pagina
        assert alvo.exists(), link
        if ancora:
            assert f'id="{ancora}"' in alvo.read_text(encoding="utf-8"), link
    assert not re.search(r'<(script|link|img)[^>]+(src|href)="https?:', texto), "recurso de fora"


def test_prancha_nao_depende_da_legenda():
    """Sem largura própria, a moldura encolhia até o texto da legenda e a prancha mudava de tamanho."""
    css = (RAIZ / "assets/css/curso.css").read_text(encoding="utf-8")
    regras = re.findall(r"\.rosto-placa\{([^}]*)\}", css)
    assert regras and all("width:100%" in r.split(";") for r in regras)


def test_estilo_nao_busca_nada_de_fora():
    estilo = (RAIZ / "assets/css/curso.css").read_text(encoding="utf-8")
    assert "@import" not in estilo
    locais = re.findall(r"url\(([^)]+)\)", estilo)
    assert locais and all(re.fullmatch(r"\.\./fontes/[\w-]+\.woff2", u) for u in locais)
    assert all((RAIZ / "assets" / u[3:]).exists() for u in locais)


def test_todo_degrau_tem_as_suas_aulas():
    """Cada degrau abre com três aulas de chegada e fecha com o dossiê e a banca. Nenhuma aula volta um degrau."""
    degraus, fichas, onde = prancha.escada(), mapa.todas(), prancha.degrau_da_aula()
    ordem = [onde[c] for c in fichas]
    assert ordem == sorted(ordem) and set(ordem) == set(range(10))
    for k, d in enumerate(degraus):
        for nome in ("chegar", "semana", "dias", "dossie", "banca"):
            assert onde[nome + d["chave"]] == k
        assert set(d["pt"]) == set(d["en"]) and len(d["pt"]["subir"]) == len(d["en"]["subir"]) == 3
        assert d["projeto"] in fichas
        assert (RAIZ / "conteudo" / "provas" / f"{d['entrevista']}.toml").exists()


def test_faixas():
    """A faixa vê o assunto de três lugares, nas duas línguas, e só fala de aula que existe naquele módulo."""
    modulos = {n.numero: {a.chave for a in n.aulas} for n in mapa.carregar()}
    for caminho in sorted((RAIZ / "conteudo" / "degraus").glob("*.toml")):
        faixas = tomllib.loads(caminho.read_text(encoding="utf-8"))
        assert set(faixas) <= modulos[int(caminho.stem)], caminho.name
        for chave, x in faixas.items():
            assert set(x) == {"pt", "en"} and len(x["pt"]) == len(x["en"]) == 3, chave
            assert all(6 <= len(t.split()) <= 32 for lista in x.values() for t in lista), chave


@pytest.mark.parametrize("idioma", ("en", "pt"))
def test_prancha_tem_um_traco_por_aula(idioma):
    desenho = prancha.desenho(mapa.carregar(idioma), idioma)
    assert sorted(re.findall(r'data-a="(\w+)"', desenho)) == sorted(mapa.todas())


def test_todo_artigo_da_autora_tem_aula():
    ligados = {i for a in mapa.todas().values() for i in a.artigos}
    artigos = mapa.artigos()
    assert ligados == set(range(len(artigos)))
    assert all(a["titulo_en"].strip() and a["data"] for a in artigos)
    for arquivo in ("reading.html", "pt/leituras.html"):
        pagina = (RAIZ / arquivo).read_text(encoding="utf-8")
        assert all(html.escape(a["url"]) in pagina for a in artigos)
        assert pagina.count("Sophie Pyxis, DEV Community") == len(artigos)


def test_ilustracoes_da_autora():
    fichas, artigos, vistas = mapa.todas(), mapa.artigos(), set()
    usadas = set()
    for x in mapa.imagens():
        assert x["id"] not in vistas, f"{x['id']} repetida"
        vistas.add(x["id"])
        assert x["aula"] in fichas and x["secao"] in gerar.SECOES[:-1]
        assert 0 <= x["artigo"] < len(artigos)
        assert (RAIZ / "assets" / "artigos" / f"{x['id']}.webp").exists()
        usadas.add(f"{x['id']}.webp")
        for lingua in ("pt", "en"):
            texto = x[lingua]
            assert all(texto[campo].strip() for campo in ("titulo", "como", "alt"))
            assert not re.findall(PROIBIDAS[lingua], " ".join(texto.values()), re.I), x["id"]
    assert usadas == {p.name for p in (RAIZ / "assets" / "artigos").glob("*.webp")}


PRATICAS = sorted((RAIZ / "conteudo" / "pratica").glob("*.toml"))
PROVAS = sorted((RAIZ / "conteudo" / "provas").glob("*.toml"))
PLATAFORMAS = {
    "freeCodeCamp": "freecodecamp.org",
    "MDN": "developer.mozilla.org",
    "Frontend Mentor": "frontendmentor.io",
    "W3C": "w3.org",
    "Exercism": "exercism.org", "Codewars": "codewars.com", "HackerRank": "hackerrank.com", "LeetCode": "leetcode.com",
    "Rosalind": "rosalind.info", "Advent of Code": "adventofcode.com", "Kattis": "open.kattis.com", "CSES": "cses.fi",
}  # fmt: skip


@pytest.mark.parametrize("idioma_", ["pt", "en"])
@pytest.mark.parametrize("caminho", PRATICAS, ids=lambda p: p.stem)
def test_exercicios(caminho, idioma_):
    """A solução passa em todos os casos, e o ponto de partida não: o exercício pede algo de verdade."""
    aula = pratica.carregar(caminho.stem, idioma_)
    exercicios = aula["exercicios"]
    assert caminho.stem in mapa.todas() and len(exercicios) >= 15
    assert [pratica.FASES.index(x["fase"]) for x in exercicios] == sorted(
        pratica.FASES.index(x["fase"]) for x in exercicios
    )
    assert {x["fase"] for x in exercicios} == set(pratica.FASES)
    for x in exercicios:
        onde = f"{idioma_} {x['n']}. {x['titulo']}"
        so_saida = all(set(c["espera"]) == {"saida"} for c in x["casos"])
        assert len(x["casos"]) >= (1 if so_saida else 2), onde
        erros = [r for r in pratica.avaliar(x["solucao"], x) if not r["passou"]]
        assert not erros, f"{onde}: {erros}"
        assert not all(r["passou"] for r in pratica.avaliar(x["inicio"], x)), (
            f"{onde}: já vem resolvido"
        )
        prosa_ = " ".join(x[c] for c in ("titulo", "pedido", "dica", "explica"))
        assert not re.findall(PROIBIDAS[idioma_], prosa_, re.I), onde
    katas = aula["katas"]
    assert len(katas) >= 10 and len({k["url"] for k in katas}) == len(katas)
    assert len({k["plataforma"] for k in katas}) >= 3
    for k in katas:
        assert PLATAFORMAS[k["plataforma"]] in k["url"] and k["nivel"] in (1, 2, 3) and k[idioma_]


def test_print_dentro_da_funcao_nao_derruba_a_correcao():
    """Quem deixa um print esquecido recebe a nota, e não uma falha do conferidor."""
    x = {"linguagem": "python", "preparo": "", "usa": [], "evita": []}
    x["casos"] = [{"da": {}, "espera": {"f()": "2"}, "preparo": ""}]
    (nota,) = pratica.avaliar("def f():\n    print('oi')\n    return 2\n", x)
    assert nota["passou"]


NOMES_DE_PRODUTO = (
    "IAM Identity Center", "IAM Access Analyzer", "AWS Organizations", "I/O-Optimized", "Compute Optimizer",
    "Microsoft Defender for Cloud", "Security Command Center", "Log Analytics", "Network Connectivity Center",
)  # fmt: skip


@pytest.mark.parametrize("caminho", PROVAS, ids=lambda p: p.stem)
def test_prova(caminho):
    """Prova difícil não se acerta pela forma: nem pela posição, nem pelo tamanho da resposta."""
    prova = tomllib.loads(caminho.read_text(encoding="utf-8"))
    questoes, melhor = prova["questoes"], max(prova["pontos"])
    for lingua in ("pt", "en"):
        longas, lugares = 0, []
        for q in questoes:
            x = q[lingua]
            assert sorted(o[1] for o in x["opcoes"]) == sorted(prova["pontos"]), x["titulo"]
            assert all(motivo for *_, motivo in x["opcoes"])
            assert (
                set(q["aulas"]) <= set(mapa.todas()) and q["dominio"] in prova["dominios"][lingua]
            )
            certa = next(i for i, o in enumerate(x["opcoes"]) if o[1] == melhor)
            lugares.append(certa)
            longas += len(x["opcoes"][certa][0]) == max(len(o[0]) for o in x["opcoes"])
            texto = " ".join(
                [
                    x["titulo"],
                    x["caso"],
                    x["pergunta"],
                    *(p for o in x["opcoes"] for p in (o[0], o[2])),
                ]
            )
            for nome in NOMES_DE_PRODUTO:  # nome oficial de serviço fica como o fornecedor escreve
                texto = texto.replace(nome, "")
            assert not re.findall(PROIBIDAS[lingua], texto, re.I), x["titulo"]
        assert longas <= len(questoes) * 0.4, (
            f"{lingua}: a melhor resposta é a mais longa em {longas}"
        )
        assert max(lugares.count(i) for i in range(4)) <= len(questoes) / 2 + 1, lugares
    assert [[o[1] for o in q["pt"]["opcoes"]] for q in questoes] == [
        [o[1] for o in q["en"]["opcoes"]] for q in questoes
    ]


def test_quadros_tem_letra_que_se_le():
    for caminho in AULAS:
        for v in tomllib.loads(caminho.read_text(encoding="utf-8"))["visuais"]:
            if "quadro" in v:
                svg = quadros.desenhar(json.loads(v["quadro"]))
                assert min(int(x) for x in re.findall(r'font-size="(\d+)"', svg)) >= 14, (
                    f"{caminho.stem} {v['id']}"
                )


@pytest.mark.parametrize("idioma", ("en", "pt"))
def test_aviso_em_toda_pagina(idioma):
    """Sem certificado e informativo: o aviso inteiro no início, a linha curta em todo rodapé."""
    texto = prancha.aviso(idioma)
    assert 'id="aviso"' in texto and texto.count("<dt>") == 6
    curto = gerar.TEXTOS["aviso_curto"][idioma]
    pagina = RAIZ / gerar.TEXTOS["pagina_trilha"][idioma]
    assert curto in pagina.read_text(encoding="utf-8")
