"""O trabalho de arquitetura: mesma estrutura nas duas línguas, níveis calculados e página que se lê sem programa."""

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

import pytest

RAIZ = Path(__file__).parents[1]
sys.path.insert(0, str(RAIZ / "ferramentas"))

import mapa  # noqa: E402
import oficio  # noqa: E402

LINGUAS = ("en", "pt")
lingua = pytest.mark.parametrize("idioma", LINGUAS)
LIGADA = "oficio" in (RAIZ / "ferramentas" / "gerar.py").read_text(encoding="utf-8")
PROIBIDAS = {
    "pt": r"é fácil|é simples|\bbasta\b|\bsimplesmente\b|\bobviamente\b|bússola|—",
    "en": r"\b(?:easy|easily|simply|obviously|just)\b|—|\b(?:colors?|behaviors?|favorites?|centers?"
    r"|(?:organiz|recogniz|summariz|prioritiz|normaliz|optimiz)\w*|analyz\w*|labeled|canceled|modeling|fulfill|catalogs?)\b",
}


def forma(x):
    """A estrutura sem os textos: chaves, tamanhos de lista e tipos."""
    if isinstance(x, dict):
        return {k: forma(v) for k, v in x.items()}
    return [forma(v) for v in x] if isinstance(x, list) else type(x).__name__


def textos(x):
    if isinstance(x, dict | list):
        return [t for v in (x.values() if isinstance(x, dict) else x) for t in textos(v)]
    return [x]


class Leitor(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.links, self.refs, self.tags = [], [], [], []

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        self.tags.append((tag, d))
        self.ids += [d["id"]] if "id" in d else []
        self.links += [d[k] for k in ("href", "src") if d.get(k)]
        for k in ("for", "aria-labelledby", "aria-describedby"):
            self.refs += d.get(k, "").split()


@pytest.fixture(scope="module", params=LINGUAS)
def pagina(request):
    texto = oficio.pagina(request.param)
    leitor = Leitor()
    leitor.feed(texto)
    return request.param, texto, leitor


def test_mesma_estrutura_nas_duas_linguas():
    en, pt = (oficio.dados(i) for i in LINGUAS)
    assert forma(en) == forma(pt)
    iguais = {a for a, b in zip(textos(en), textos(pt), strict=True) if a == b}
    assert not [t for t in iguais if len(t) > 20 and "(20" not in t], "texto sem tradução"
    for chave, valor in oficio.FIXOS.items():
        assert set(valor) == set(LINGUAS) and all(valor.values()), chave


@lingua
def test_textos_completos(idioma):
    assert all(isinstance(t, str) and t.strip() for t in textos(oficio.dados(idioma)))
    tudo = "\n".join([*textos(oficio.dados(idioma)), *(v[idioma] for v in oficio.FIXOS.values())])
    assert not re.findall(PROIBIDAS[idioma], re.sub(r"https://\S+", "", tudo), re.I)


@lingua
def test_listas_do_mesmo_tamanho(idioma):
    d, c = oficio.dados(idioma), oficio.dados("comum")
    assert tuple(d["dia"]["papeis"]) == tuple(c["dias"]) == oficio.PAPEIS
    assert len(d["niveis"]["lista"]) == 5 and len(d["niveis"]["decisoes"]) == 8
    assert len(d["influencia"]["cenas"]) == 4 and len(d["influencia"]["modos"]) == 5
    assert set(c["aulas"]) == set(oficio.PARTES) and all(c["aulas"].values())


def test_dias_sem_sobreposicao():
    for papel, horas in oficio.dados("comum")["dias"].items():
        fim = 0
        for inicio, minutos, tipo in horas:
            h, m = map(int, inicio.split(":"))
            assert tipo in oficio.CORES and h * 60 + m >= fim, (papel, inicio)
            fim = h * 60 + m + minutos
        assert fim <= 18 * 60
        assert {tipo for *_, tipo in horas} == set(oficio.CORES), papel


def test_nivel():
    assert [oficio.nivel(a, 1) for a in range(1, 6)] == [1, 2, 3, 4, 5]
    assert [oficio.nivel(a, 2) for a in range(1, 6)] == [1, 2, 3, 4, 5]
    assert [oficio.nivel(a, 3) for a in range(1, 6)] == [2, 3, 4, 5, 5]
    casos = oficio.dados("comum")["decisoes"]["casos"]
    assert {oficio.nivel(*x) for x in casos} == {1, 2, 3, 4, 5}, "os cinco níveis aparecem"


def test_cada_cena_tem_um_bom_caminho():
    for tipos in oficio.dados("comum")["cenas"]["respostas"]:
        assert sorted(tipos) == ["bom", "parte", "risco"]


@lingua
def test_toda_aula_citada_existe(idioma):
    titulos = {(f.numero, f.titulo) for f in mapa.todas(mapa.carregar(idioma)).values()}
    for lista in oficio.aulas(idioma, "").values():
        for numero, titulo, endereco in lista:
            assert (numero, titulo) in titulos
            assert (RAIZ / endereco).exists(), endereco


def test_numero_de_aula_nunca_e_escrito_a_mao():
    for idioma in LINGUAS:
        tudo = " ".join(textos(oficio.dados(idioma)))
        assert not re.search(r"\b(?:aula|lesson)s? \d", tudo, re.I)


def test_ids_links_e_referencias(pagina):
    idioma, texto, leitor = pagina
    assert len(leitor.ids) == len(set(leitor.ids))
    assert set(leitor.refs) <= set(leitor.ids)
    pasta = (RAIZ / oficio.PAGINA[idioma]).parent
    geradas = {(RAIZ / p).resolve() for p in oficio.PAGINA.values()}
    for link in leitor.links:
        if link.startswith("#"):
            assert link[1:] in leitor.ids, link
        elif not link.startswith("https://"):
            caminho, _, ancora = link.partition("#")
            alvo = (pasta / caminho).resolve()
            assert alvo.exists() or alvo in geradas, link
            assert not ancora or f'id="{ancora}"' in alvo.read_text(encoding="utf-8"), link
    assert not re.search(r'<(script|link|img)[^>]+(src|href)="https?:', texto), "recurso de fora"


def test_le_tudo_sem_programa(pagina):
    """Só os controles ficam escondidos. Todo texto e toda resposta já vêm na página."""
    idioma, texto, leitor = pagina
    escondidos = [d for _, d in leitor.tags if "hidden" in d]
    assert escondidos and all("data-js" in d for d in escondidos)
    limpo = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", texto))
    d = oficio.dados(idioma)
    for x in d["niveis"]["decisoes"]:
        assert oficio_texto(x["porque"]) in limpo
    for cena in d["influencia"]["cenas"]:
        for _, volta in cena["respostas"]:
            assert oficio_texto(volta) in limpo
    for papel in d["dia"]["papeis"].values():
        for _, trecho in papel["horas"]:
            assert oficio_texto(trecho) in limpo


def oficio_texto(t):
    import html

    return html.escape(" ".join(t.replace("**", "").split()), quote=True)


def test_figuras_com_texto_alternativo(pagina):
    _, texto, leitor = pagina
    figuras = [d for tag, d in leitor.tags if tag == "svg" and d.get("aria-hidden") != "true"]
    assert len(figuras) == len(oficio.PAPEIS) + 4
    assert all(d.get("role") == "img" and len(d.get("aria-label", "")) > 60 for d in figuras)
    assert all(float(n) >= 14 for n in re.findall(r'font-size="([\d.]+)"', texto))


def test_ficha_so_no_aparelho(pagina):
    idioma, texto, leitor = pagina
    assert not [d for tag, d in leitor.tags if tag == "form" and ("action" in d or "method" in d)]
    assert [d for tag, d in leitor.tags if tag == "button" and "data-apagar" in d]
    aviso = oficio.dados(idioma)["ficha"]["aviso"]
    assert ("só neste aparelho" if idioma == "pt" else "on this device only") in aviso
    programa = (RAIZ / "assets" / "js" / "oficio.js").read_text(encoding="utf-8")
    assert "removeItem" in programa
    assert not re.search(r"fetch\(|XMLHttpRequest|sendBeacon|WebSocket|https?://", programa)


def test_programa_e_tabela_usam_a_mesma_regra(pagina):
    _, texto, _ = pagina
    dados = json.loads(re.search(r'id="of-dados">(.*?)</script>', texto)[1])
    assert dados["regra"] == [[oficio.nivel(a, v) for v in (1, 2, 3)] for a in range(1, 6)]
    assert len(dados["niveis"]) == 5


@lingua
def test_fontes(idioma):
    comuns, daqui = oficio.dados("comum")["fontes"], oficio.dados(idioma)["fontes"]
    assert len(comuns) == len(daqui)
    assert all(
        re.fullmatch(r"https://\S+", f["url"]) and "wikipedia" not in f["url"] for f in comuns
    )
    assert "https://github.com/sophie-pyxis/adr_hub" in oficio.dados(idioma)["niveis"]["intro"]


@pytest.mark.skipif(not LIGADA, reason="gerar.py ainda não liga esta página")
@lingua
def test_pagina_em_dia(idioma):
    arquivo = RAIZ / oficio.PAGINA[idioma]
    assert arquivo.read_text(encoding="utf-8") == oficio.pagina(idioma), "rode ferramentas/gerar.py"


def test_nada_da_lista_privada(pagina):
    lista = RAIZ / ".privado" / "proibidos.txt"
    if not lista.exists():
        pytest.skip("a lista privada só existe na máquina da autora")
    termos = [t.strip() for t in lista.read_text(encoding="utf-8").split("\n") if t.strip()]
    achados = [t for t in termos if re.search(rf"(?<!\w){re.escape(t)}(?!\w)", pagina[1], re.I)]
    assert not achados
