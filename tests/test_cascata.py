"""O corretor de CSS responde o valor que chega à tela, e não o seletor que a pessoa escolheu."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1] / "ferramentas"))
from pratica_outras import html  # noqa: E402

CORPO = '<main class="guia"><h2 id="a" class="tit">Oi</h2><p style="gap: 3px">x</p></main>'


@pytest.mark.parametrize(
    ("css", "pergunta", "valor"),
    [
        ("main h2 {gap: 1px}", 'estilo(".tit", "gap")', "1px"),  # outro seletor, mesmo elemento
        (".tit {gap: 1px} h2 {gap: 2px}", 'estilo("h2", "gap")', "1px"),  # a classe pesa mais
        ("h2 {gap: 1px} h2 {gap: 2px}", 'estilo("h2", "gap")', "2px"),  # no empate, a última
        ("#a {gap: 1px} h2 {gap: 2px !important}", 'estilo("#a", "gap")', "2px"),
        ("p {gap: 1px}", 'estilo("p", "gap")', "3px"),  # o estilo no elemento vence
        (".guia {color: red; gap: 1px}", 'estilo("h2", "color")', "red"),  # a cor é herdada
        (".guia {color: red; gap: 1px}", 'estilo("h2", "gap")', None),  # o espaço, não
        ("h2 {gap: 1px} .tit {gap: 2px}", 'regra("h2", "gap")', "1px"),  # o que está escrito
        ("h2:hover {gap: 1px}", 'estilo("h2:hover", "gap")', "1px"),
        ("h2 {gap: 1px}", 'estilo("h2", "gap", "@media (width > 40rem)")', None),
        (
            "h2 {gap: 1px} @media (width > 40rem) {main h2 {gap: 5px}}",
            'estilo("h2", "gap", "@media (width > 40rem)")',
            "5px",
        ),
    ],
)
def test_vence_a_regra_que_o_navegador_escolhe(css, pergunta, valor):
    caso = {"espera": {pergunta: repr(valor)}}
    [(_, veio, quer)] = html(f"<style>{css}</style>{CORPO}", caso, "")
    assert veio == quer
