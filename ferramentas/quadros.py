"""Visualizações para aulas sem código: pessoas, indicadores, multidão, mapa de calor, espera e medidor.

Cada uma nasce de uma ficha JSON em `quadro`, dentro de [[visuais]]. O desenho tem 400 de largura e
letra de 15 para cima, para ser lido no celular sem ampliar. Cor nunca é o único sinal.
"""

from __future__ import annotations

import html
import textwrap

FUNDO, PAINEL, LINHA, TINTA, TINTA2 = "#0f1419", "#17202c", "#475569", "#e6edf3", "#b9c5d2"
COR = {
    "azul": "#6aaeff", "verde": "#34d399", "ouro": "#facc15", "vermelho": "#fb8b8b", "roxo": "#c084fc",
    "rosa": "#f472b6", "cinza": "#94a3b8",
}  # fmt: skip
PELES = ("#8d5524", "#f1c27d", "#5c3a21", "#c68642", "#ffdbac", "#a1665e")
CABELOS = ("#1f1511", "#5a3825", "#0d0d0d", "#b5651d", "#d9d9d9", "#2b1b17")


def txt(x, y, s, tam=15, cor=TINTA, peso=400, onde="start") -> str:
    return (
        f'<text x="{x:g}" y="{y:g}" font-size="{tam}" fill="{cor}" font-weight="{peso}" '
        f'text-anchor="{onde}">{html.escape(str(s))}</text>'
    )


def folha(altura: float, miolo: str) -> str:
    return (
        f'<svg viewBox="0 0 400 {altura:g}" font-family="system-ui"><rect width="400" height="{altura:g}" '
        f'fill="{FUNDO}"/>{miolo}</svg>'
    )


def gente(x, y, i, cor, escala=1.0, longo=None) -> str:
    """Uma pessoa de busto. Pele e cabelo variam pela posição, sem ligação com o papel."""
    pele, cabelo = PELES[i % 6], CABELOS[(i * 5 + 1) % 6]
    longo = i % 3 == 0 if longo is None else longo
    corte = (
        f'<path d="M-15 4C-19-20 19-20 15 4L17 20H-17Z" fill="{cabelo}"/>' if longo else ""
    )  # fmt: skip
    return (
        f'<g transform="translate({x:g} {y:g}) scale({escala:g})">{corte}'
        f'<path d="M-24 44C-24 22 24 22 24 44Z" fill="{cor}"/><rect x="-5" y="12" width="10" height="13" fill="{pele}"/>'
        f'<circle r="14" fill="{pele}"/><path d="M-14-2C-14-20 14-20 14-2C7-9-7-9-14-2Z" fill="{cabelo}"/>'
        f'<circle cx="-5" cy="1" r="1.7" fill="#14181d"/><circle cx="5" cy="1" r="1.7" fill="#14181d"/></g>'
    )


def pessoas(d: dict) -> str:
    """Quem está na conversa e o que cada pessoa diz: {"falas": [{nome, papel, cor, fala}]}"""
    y, saida = 14.0, ""
    nomes = list(dict.fromkeys(p["nome"] for p in d["falas"]))
    # Quem fala duas vezes mantém o rosto. `cabelo`: longo ou curto, para quem escreve escolher.
    cabelos = {p["nome"]: p["cabelo"] == "longo" for p in d["falas"] if "cabelo" in p}
    for p in d["falas"]:
        i = nomes.index(p["nome"])
        linhas = textwrap.wrap(p["fala"], 33)
        alto = max(92, 50 + 20 * len(linhas))
        cor = COR[p.get("cor", "azul")]
        saida += gente(40, y + 26, i, cor, longo=cabelos.get(p["nome"]))
        saida += (
            f'<path d="M84 {y + 22}l-12 8l12 8z" fill="{PAINEL}" stroke="{cor}" stroke-width="2"/>'
        )
        saida += f'<rect x="84" y="{y:g}" width="304" height="{alto - 12:g}" rx="10" fill="{PAINEL}" stroke="{cor}" stroke-width="2"/>'
        saida += f'<rect x="83" y="{y + 23:g}" width="4" height="14" fill="{PAINEL}"/>'
        saida += txt(98, y + 24, p["nome"], 16, cor, 700) + txt(
            376, y + 24, p["papel"], 14, TINTA2, 400, "end"
        )
        saida += "".join(txt(98, y + 47 + 20 * k, s) for k, s in enumerate(linhas))
        y += alto
    return folha(y + 4, saida)


def indicadores(d: dict) -> str:
    """Placar com tendência: {"itens": [{rotulo, valor, nota, serie, bom}]}. `bom`: sim, nao ou nada."""
    saida, itens = "", d["itens"]
    # Com `mesma_escala`, as linhas podem ser comparadas entre si.
    todos = [v for x in itens for v in x.get("serie", [])] if d.get("mesma_escala") else []
    # Sem nenhuma linha de tendência, o quadro encolhe.
    alto = 136 if any(len(x.get("serie") or []) > 1 for x in itens) else 96
    for i, x in enumerate(itens):
        cx, cy = 10 + (i % 2) * 193, 10 + (i // 2) * (alto + 10)
        cor, sinal = {"sim": (COR["verde"], "✓"), "nao": (COR["vermelho"], "!")}.get(
            x.get("bom"), (COR["ouro"], "●")
        )
        saida += f'<rect x="{cx}" y="{cy}" width="187" height="{alto}" rx="10" fill="{PAINEL}" stroke="{LINHA}"/>'
        saida += f'<rect x="{cx}" y="{cy}" width="5" height="{alto}" rx="2" fill="{cor}"/>'
        saida += txt(cx + 16, cy + 24, x["rotulo"], 15, TINTA2)
        saida += txt(cx + 16, cy + 57, x["valor"], 27, TINTA, 700)
        saida += txt(cx + 16, cy + 80, f"{sinal} {x['nota']}", 14, cor)
        serie = x.get("serie") or []
        if len(serie) > 1:
            lo, hi = (0, max(todos)) if todos else (min(serie), max(serie))
            pontos = [
                (cx + 16 + k * 155 / (len(serie) - 1), cy + 124 - 28 * (v - lo) / ((hi - lo) or 1))
                for k, v in enumerate(serie)
            ]
            saida += f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pontos)}" fill="none" stroke="{cor}" stroke-width="2.5"/>'
            saida += (
                f'<circle cx="{pontos[-1][0]:.1f}" cy="{pontos[-1][1]:.1f}" r="4" fill="{cor}"/>'
            )
    return folha(10 + (alto + 10) * -(-len(itens) // 2), saida)


def multidao(d: dict) -> str:
    """Uma figura por pessoa: {"grupos": [{nome, n, cor, marca}], "por_linha": 20}"""
    por, saida, i = d.get("por_linha", 20), "", 0
    passo = 380 / por
    for g in d["grupos"]:
        cor, cheio = COR[g["cor"]], g.get("marca", "cheio") == "cheio"
        for _ in range(g["n"]):
            x, y = 10 + (i % por + 0.5) * passo, 16 + (i // por) * (passo * 1.55)
            estilo = f'fill="{cor}"' if cheio else f'fill="none" stroke="{cor}" stroke-width="1.6"'
            r = passo * 0.21
            saida += (
                f'<g {estilo}><circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}"/><path d="M{x - r * 1.5:.1f} {y + r * 4:.1f}'
                f'v{-r * 1.5:.1f}a{r * 1.5:.1f} {r * 1.5:.1f} 0 0 1 {r * 3:.1f} 0v{r * 1.5:.1f}z"/></g>'
            )
            i += 1
    y = 16 + (-(-i // por)) * passo * 1.55 + 18
    for g in d["grupos"]:
        cor = COR[g["cor"]]
        estilo = (
            f'fill="{cor}"'
            if g.get("marca", "cheio") == "cheio"
            else f'fill="none" stroke="{cor}" stroke-width="2"'
        )
        saida += f'<circle cx="20" cy="{y - 5:.1f}" r="6" {estilo}/>' + txt(
            36, round(y), f"{g['n']}  {g['nome']}"
        )
        y += 25
    return folha(round(y - 8), saida)


def calor(d: dict) -> str:
    """Capacidades em linhas, critérios em colunas: {"colunas": [...], "linhas": [{nome, notas: [[0-3, texto]]}]}"""
    cores = ("#1d3b30", "#3a3a1c", "#54341f", "#5b2a30")
    bordas = (COR["verde"], COR["ouro"], "#fdba74", COR["vermelho"])
    n = len(d["colunas"])
    # `alto_bom`: colunas (a partir de 0) em que mais bolinhas é melhor. Nelas a cor se inverte.
    bons = set(d.get("alto_bom", []))
    # `neutro`: colunas em que nota alta não é boa nem ruim. Uma cor só, e as bolinhas contam a história.
    neutras = set(d.get("neutro", []))
    largura = (400 - 122) / n
    saida = "".join(
        txt(118 + (k + 0.5) * largura, 24, c, 14, TINTA2, 600, "middle")
        for k, c in enumerate(d["colunas"])
    )
    y = 36
    for lin in d["linhas"]:
        nome = textwrap.wrap(lin["nome"], 13)
        saida += "".join(
            txt(10, y + 32 - 9 * (len(nome) - 1) + 18 * k, s, 15, TINTA, 600)
            for k, s in enumerate(nome)
        )
        for k, (nota, texto) in enumerate(lin["notas"]):
            x = 118 + k * largura
            tom = 3 - nota if k in bons else nota
            fundo, borda = ("#1f3350", "#6aaeff") if k in neutras else (cores[tom], bordas[tom])
            saida += f'<rect x="{x + 2:.1f}" y="{y}" width="{largura - 4:.1f}" height="52" rx="7" fill="{fundo}" stroke="{borda}" stroke-width="1.5"/>'
            saida += "".join(
                f'<circle cx="{x + largura / 2 - 15 + 10 * q:.1f}" cy="{y + 14}" r="3.4" fill="{borda if q <= nota else "none"}" stroke="{borda}"/>'
                for q in range(4)
            )
            saida += txt(round(x + largura / 2, 1), y + 38, texto, 14, TINTA, 600, "middle")
        y += 58
    return folha(y + 6, saida)


def espera(d: dict) -> str:
    """O caminho de um pedido, com trabalho e espera: {"faixas": [{nome, total, partes: [{h, tipo, nome}]}]}"""
    maior = max(sum(p["h"] for p in f["partes"]) for f in d["faixas"])
    saida, y = "", 12
    for f in d["faixas"]:
        saida += txt(10, y + 14, f["nome"], 16, TINTA, 700) + txt(
            390, y + 14, f["total"], 15, COR["ouro"], 700, "end"
        )
        x = 10.0
        for p in f["partes"]:
            w = p["h"] / maior * 380
            trabalho = p["tipo"] == "trabalho"
            saida += (
                f'<rect x="{x:.1f}" y="{y + 24}" width="{max(w, 2):.1f}" height="34" fill="{COR["azul"] if trabalho else "#3f2529"}" '
                f'stroke="{COR["azul"] if trabalho else COR["vermelho"]}" stroke-width="1.5"{"" if trabalho else " stroke-dasharray=" + chr(34) + "5 3" + chr(34)}/>'
            )
            if p.get("nome") and w > 11 * len(p["nome"]) * 0.75:
                saida += txt(
                    round(x + w / 2, 1),
                    y + 46,
                    p["nome"],
                    14,
                    "#0b1220" if trabalho else TINTA,
                    600,
                    "middle",
                )
            x += w
        y += 80
    saida += f'<rect x="10" y="{y}" width="16" height="14" fill="{COR["azul"]}"/>' + txt(
        34, y + 12, d["trabalho"], 14, TINTA2
    )
    saida += (
        f'<rect x="170" y="{y}" width="16" height="14" fill="#3f2529" stroke="{COR["vermelho"]}" stroke-dasharray="4 3"/>'
        + txt(194, y + 12, d["espera"], 14, TINTA2)
    )
    return folha(y + 26, saida)


TIPOS = {
    "pessoas": pessoas,
    "indicadores": indicadores,
    "multidao": multidao,
    "calor": calor,
    "espera": espera,
}


def desenhar(ficha: dict) -> str:
    return TIPOS[ficha["tipo"]](ficha)
