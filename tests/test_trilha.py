"""A trilha da fatura: mesmas telas nas duas línguas, aulas que existem e falas que batem com o texto."""

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

import pytest

RAIZ = Path(__file__).parents[1]
sys.path.insert(0, str(RAIZ / "ferramentas"))

import mapa  # noqa: E402
import trilha  # noqa: E402

LINGUAS = ("en", "pt")
lingua = pytest.mark.parametrize("idioma", LINGUAS)
CAMPOS = {"k": 3, "q": 4, "c": 4, "u": 3}  # os outros tipos têm dois textos
DESENHO = re.compile(r"(st|[sdfjvon]):.+")
PROIBIDAS = {
    "pt": r"é fácil|é simples|\bbasta\b|\bsimplesmente\b|\bobviamente\b|—",
    "en": r"\b(?:easy|easily|simply|obviously|just)\b|—|\b(?:colors?|behaviors?|favorites?|centers?"
    r"|(?:organiz|recogniz|summariz|prioritiz|normaliz|optimiz)\w*|analyz\w*|labeled|canceled|modeling|fulfill|catalogs?)\b",
}
NOME_DE_PRODUTO = re.compile(r"(?:Data|Unity) Catalog|Records Catalog")


def icones(tela):
    """O tipo do desenho e as figuras, sem os rótulos, que mudam de língua."""
    tipo, _, resto = tela["desenho"].partition(":")
    itens = resto.split(">")
    return tipo, len(itens), [] if tipo == "st" else [x.partition("=")[0] for x in itens]


def forma(tela):
    if tela["tipo"] == "#":
        return tela["parada"], tela["campos"][1]
    base = [tela[k] for k in ("tipo", "essencial", "aula", "parada")] + [len(tela["campos"])]
    c = tela["campos"]
    if tela["tipo"] == "q":
        base += [len(c[1].split("//")), c[2]]
    elif tela["tipo"] == "z":
        base += [len(c[1].split("//"))]
    elif tela["tipo"] in "sm":
        base += [c[0]]
    elif tela["tipo"] == "c":
        base += [c[0], c[2]]
    elif tela["tipo"] == "u":
        base += [[x.partition("=")[2] for x in c[2].split(" ;; ")]]
    return base, icones(tela)


def test_mesmas_telas_nas_duas_linguas():
    """Mesma ordem, mesma aula, mesma resposta certa, mesmo desenho e a mesma frase inglesa."""
    en, pt = (trilha.telas(i) for i in LINGUAS)
    assert len(en) == len(pt)
    for a, b in zip(en, pt, strict=True):
        assert forma(a) == forma(b)


@lingua
def test_telas_completas(idioma):
    for x in trilha.telas(idioma):
        if x["tipo"] == "#":
            assert len(x["campos"]) == 3 and re.fullmatch(r"#[0-9a-fA-F]{6}", x["campos"][1])
            continue
        assert x["tipo"] in trilha.TELA["tags"][idioma], x
        assert len(x["campos"]) == CAMPOS.get(x["tipo"], 2), x
        vazio = [i for i, c in enumerate(x["campos"]) if not c.strip()]
        assert not vazio or (x["tipo"], vazio) == ("c", [2]), x
        assert x["tipo"] in "ku" or DESENHO.fullmatch(x["desenho"]), x


@lingua
def test_figuras_existem(idioma):
    molde = (trilha.PASTA / "molde.html").read_text(encoding="utf-8")
    prontas = set(re.findall(r"(?m)^(\w+):", molde[molde.index("const O_={") :]))
    for x in trilha.telas(idioma):
        if x["tipo"] not in "#ku" and icones(x)[0] not in ("st", "n"):
            assert set(icones(x)[2]) <= prontas, x["desenho"]


@lingua
def test_toda_aula_citada_existe(idioma):
    fichas = mapa.todas(mapa.carregar(idioma))
    for chave, (numero, titulo, endereco) in trilha.aulas(idioma, "").items():
        assert (numero, titulo) == (fichas[chave].numero, fichas[chave].titulo)
        assert (RAIZ / endereco).exists(), endereco


@lingua
def test_todo_teste_tem_uma_resposta_certa(idioma):
    testes = [x["campos"] for x in trilha.telas(idioma) if x["tipo"] == "q"]
    assert testes
    for pergunta, opcoes, certa, _ in testes:
        opcoes = opcoes.split("//")
        assert len(opcoes) == len(set(opcoes)) >= 2, pergunta
        assert certa.isdigit() and int(certa) < len(opcoes), pergunta


def test_falas_batem_com_o_indice():
    """O índice guarda o resumo de cada frase. Frase mudada perde a gravação, e isto avisa."""
    dados = json.loads((trilha.PASTA / "voz.json").read_text(encoding="utf-8"))
    assert trilha.falas("en") == trilha.falas("pt")
    for voz, frases in trilha.falas().items():
        som = (RAIZ / "assets" / "voz" / f"trilha-{voz}.mp3").read_bytes()
        indice = dados["indice"][voz]
        assert {trilha.resumo(f): f for f in frases} == dados["frases"][voz]
        assert set(indice) == set(dados["frases"][voz])
        fim = 0
        for inicio, depois in indice.values():
            assert inicio == fim < depois
            # cada fala é um arquivo inteiro: começa na etiqueta ID3 ou em um quadro de som
            assert som[inicio : inicio + 3] == b"ID3" or som[inicio] == 0xFF
            fim = depois
        assert fim == len(som)


class Leitor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links = [], []

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        self.ids += [d["id"]] if "id" in d else []
        self.links += [d[k] for k in ("href", "src") if d.get(k)]


@lingua
def test_pagina_em_dia_e_sem_link_quebrado(idioma):
    arquivo = RAIZ / trilha.PAGINA[idioma]
    texto = arquivo.read_text(encoding="utf-8")
    assert texto == trilha.pagina(idioma), "rode ferramentas/trilha.py"
    assert "@@" not in texto and "{{" not in texto.split("<script")[0]
    leitor = Leitor()
    leitor.feed(texto)
    assert len(leitor.ids) == len(set(leitor.ids))
    aulas = [x[2] for x in json.loads(re.search(r"(?m)^const AULA=(.*);$", texto)[1]).values()]
    vozes = [f"{'' if idioma == 'en' else '../'}assets/voz/trilha-{v}.mp3" for v in trilha.falas()]
    for link in [*leitor.links, *aulas, *vozes]:
        if not link.startswith(("https://", "#")):
            assert (arquivo.parent / link).resolve().exists(), link
    assert not re.search(r'<(script|link|img)[^>]+(src|href)="https?:', texto), "recurso de fora"
    sem_js = re.search(r"<noscript>(.*?)</noscript>", texto, re.S)[1]
    assert trilha.FIXOS["sem_js"][idioma] in sem_js and "<a href=" in sem_js


@lingua
def test_fontes_com_data(idioma):
    fontes = [x["campos"] for x in trilha.telas(idioma) if x["tipo"] == "u"]
    assert (
        sum("30 December 2026" in f[1] or "30/12/2026" in f[1] for f in fontes) == len(fontes) - 1
    )
    for _, _, links in fontes:
        for link in links.split(" ;; "):
            nome, _, url = link.partition("=")
            assert nome and re.fullmatch(r"https://\S+", url), link


@lingua
def test_texto(idioma):
    texto = NOME_DE_PRODUTO.sub("", trilha.roteiro(idioma))
    assert not re.findall(PROIBIDAS[idioma], re.sub(r"https://\S+", "", texto), re.I)


def test_nada_da_lista_privada():
    lista = RAIZ / ".privado" / "proibidos.txt"
    if not lista.exists():
        pytest.skip("a lista privada só existe na máquina da autora")
    termos = [t.strip() for t in lista.read_text(encoding="utf-8").split("\n") if t.strip()]
    arquivos = [*trilha.PASTA.iterdir(), *(RAIZ / p for p in trilha.PAGINA.values())]
    for a in arquivos:
        texto = a.read_text(encoding="utf-8")
        achados = [t for t in termos if re.search(rf"(?<!\w){re.escape(t)}(?!\w)", texto, re.I)]
        assert not achados, f"{a.name}: {achados}"
