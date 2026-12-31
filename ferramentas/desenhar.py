"""Desenha os diagramas das aulas a partir das especificações em conteudo/aulas/*.toml.

O motor é um programa à parte, apontado pela variável MOTOR_DIAGRAMAS. Só quem edita
um diagrama precisa dele: os SVG prontos ficam em assets/diagramas.
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import tomllib
from pathlib import Path

from mapa import RAIZ
from textos import CONTEUDO

DESTINO = RAIZ / "assets" / "diagramas"
LARGURAS = Path(__file__).with_name("larguras.json")
NOMES = {
    "person": "Pessoa", "app": "Peça em foco", "external": "Sistema antigo", "platform": "Plataforma",
    "source": "Origem", "ingestion": "Registro", "bronze": "Arquivo antigo", "silver": "Passo",
    "intermediate": "Pergunta", "gold": "Resultado", "consumer": "Sistema novo", "process": "Passo",
    "decision": "Decisão", "control": "Conferência", "risk": "Risco", "note": "Nota",
}  # fmt: skip
NAMES = {
    "person": "Person", "app": "In focus", "external": "Old system", "platform": "Platform",
    "source": "Source", "ingestion": "Record", "bronze": "Old file", "silver": "Step",
    "intermediate": "Question", "gold": "Result", "consumer": "New system", "process": "Step",
    "decision": "Decision", "control": "Check", "risk": "Risk", "note": "Note", "env": "Setting",
}  # fmt: skip


# Ícones (Tabler, licença MIT). A palavra da caixa decide, e depois o nome do tipo dela, nas duas línguas.
# Onde nenhuma palavra serve, a caixa fica sem ícone: ícone errado atrapalha mais do que ajuda.
ICONES = [
    ("ui/users-group", r"equipes?|times?|squads?|teams?|grupos?|groups?|turma|comit[êe]|committee|conselho|board|diretoria"),
    ("ui/scale", r"decis(?:ão|ões)|decide|decisions?|escolhas?|choices?|crit[ée]rio|criterion|quem decide"),
    ("ui/gavel", r"regras?|rules?|leis?|laws?|norma|pol[íi]tica|policy|autoriza|quem aprova|approver?"),
    ("ui/license", r"contratos?|contracts?|termo de uso|licen[çc]a|licen[cs]e"),
    ("ui/file-certificate", r"certificados?|certificates?|selo"),
    ("ui/shield-check", r"seguran[çc]a|security|prote[çc][ãa]o|protection|confer[êe]ncia|confere|checks?|valida[çc][ãa]o"),
    ("ui/key", r"chaves?|keys?|senha|password|token|cofre|vault"),
    ("ui/lock", r"bloqueio|bloqueia|locks?|trava|privado|private|cifrad[oa]|encrypted"),
    ("ui/alert-triangle", r"riscos?|risks?|falhas?|failures?|erros?|errors?|alertas?|alerts?|incidente|incident"),
    ("ui/checklist", r"testes?|tests?|pytest|provas?|proofs?|evid[êe]ncias?|evidence|lista de"),
    ("ui/database", r"bancos? de dados|banco|databases?|postgres\w*|mysql|sqlite|metastore|estoque de dados|aurora|rds|dynamodb"),
    ("ui/table", r"tabelas?|tables?|planilhas?|spreadsheets?|bronze|silver|gold"),
    ("ui/stack-2", r"filas?|queues?|t[óo]picos?|topics?|pilha|stack|backlog"),
    ("ui/history", r"hist[óo]rico|history|logs?|registros?|records?|di[áa]rio|journal|auditoria|audit"),
    ("ui/server", r"servidor(?:es)?|servers?|m[áa]quinas?|machines?|mainframe|nós?|nodes?|r[ée]plicas?|replicas?|cont[êe]iner|container|pod"),
    ("ui/cloud", r"nuvem|cloud|aws|azure|regi[ãa]o|region"),
    ("ui/world", r"internet|web|site|dns|p[úu]blico|public"),
    ("ui/route", r"gateway|roteador|router|rotas?|routes?|caminhos?|paths?|balanceador|load balancer"),
    ("ui/api", r"apis?|endpoint|interface|porta de entrada"),
    ("ui/plug", r"integra[çc][ãa]o|integration|adaptador|adapter|conector|connector|tradutor|translator"),
    ("ui/robot", r"agentes?|agents?|modelos? de linguagem|language models?|llm|assistente|assistant|ia|ai"),
    ("ui/git-merge", r"esteira|pipeline|merge|ci\.yml|integra[çc][ãa]o cont[íi]nua|build|constru[çc][ãa]o"),
    ("ui/git-branch", r"reposit[óo]rio|repository|repo|branch|ramo|github|commit|push"),
    ("ui/rocket", r"produ[çc][ãa]o|production|deploy|publica[çc][ãa]o|publica|release|no ar|live"),
    ("ui/code", r"c[óo]digo|code|script|fun[çc][ãa]o|function|programas?|programs?|python"),
    ("ui/terminal", r"comandos?|commands?|terminal"),
    ("ui/layout-dashboard", r"telas?|screens?|pain[ée]l|dashboard|aplicativos?|apps?|portal|navegador|browser|p[áa]gina|page"),
    ("ui/chart-bar", r"m[ée]tricas?|metrics?|indicador|indicator|relat[óo]rios?|reports?|resultados?|results?"),
    ("ui/target", r"metas?|goals?|objetivos?|objectives?|efeito|outcome"),
    ("ui/clock", r"prazo|deadline|espera|wait(?:s|ing)?|quem demora|tempo|time limit|atraso|delay"),
    ("ui/calendar", r"agenda|calendar|datas?|dates?|trimestre|quarter|semana|week"),
    ("ui/bolt", r"eventos?|events?|gatilho|trigger|cache"),
    ("ui/mail", r"e-?mails?|mensage(?:m|ns)|messages?|convite|comunicado"),
    ("ui/bell", r"avisos?|notifica[çc][ãa]o|notification|quem avisa"),
    ("ui/folder", r"pastas?|folders?|acervo|arquivo morto"),
    ("ui/file-text", r"documentos?|documents?|arquivos?|files?|fichas?|artefatos?|artefacts?|proposta|proposal|csv"),
    ("ui/package", r"pacotes?|packages?|biblioteca|library|lote|batch"),
    ("ui/search", r"busca|search|consultas?|quer(?:y|ies)|perguntas?|questions?|pesquisa"),
    ("ui/filter", r"filtros?|filters?|triagem|triage|amostra|sample"),
    ("ui/sitemap", r"dom[íi]nios?|domains?|cat[áa]logos?|catalogues?|organiza[çc][ãa]o|organisation"),
    ("ui/building-bank", r"regulador|regulator|banco central|central bank"),
    ("ui/building", r"empresas?|compan(?:y|ies)|fornecedor(?:es)?|suppliers?|vendors?|parceiro|partner"),
    ("ui/credit-card", r"pagamentos?|payments?|cart[ãa]o|card|caixa|fatura|invoice"),
    ("ui/refresh", r"tarefas?|tasks?|jobs?|rotinas?|rotina|routine|processos?|process"),
    ("ui/user", r"pessoas?|people|person|clientes?|customers?|usu[áa]ri[oa]s?|users?|quem \w+|who \w+|gestora?|manager|voc[êe]|you|autora?|author"),
]  # fmt: skip
ICONES = [(i, re.compile(rf"(?<!\w)(?:{p})(?!\w)", re.I)) for i, p in ICONES]


def icone(caixa: dict, tipos: dict) -> str | bool:
    """Ícone que a palavra da caixa pede; False quando nenhuma palavra serve."""
    for texto in (caixa.get("label") or "", tipos.get(caixa.get("kind"), "")):
        for ident, regra in ICONES:
            if regra.search(texto):
                return ident
    return False


def com_icones(spec: dict) -> dict:
    """Cópia da ficha com o ícone de cada caixa. A ficha original não muda, nem a marca dela."""
    tipos, novo = spec.get("tipos", {}), dict(spec)
    for lista in ("nodes", "participants"):
        if lista in spec:
            # Na sequência o ícone fica ao lado do nome do tipo: nome comprido não deixa lugar para ele.
            cabe = lambda c, alvo=lista: alvo == "nodes" or len(tipos.get(c.get("kind"), "")) < 17  # noqa: E731
            novo[lista] = [
                {**c, "icon": c.get("icon") or (cabe(c) and icone(c, tipos))} for c in spec[lista]
            ]
    return novo


def impressao(spec: dict) -> str:
    return hashlib.sha256(json.dumps(spec, sort_keys=True).encode()).hexdigest()[:16]


def specs(pedidas: set[str] | None = None):
    """Devolve (idioma, nome do arquivo, spec) de cada diagrama feito pelo motor."""
    for idioma, pasta in CONTEUDO.items():
        for caminho in sorted((RAIZ / "conteudo" / pasta).glob("*.toml")):
            if pedidas and caminho.stem not in pedidas:
                continue
            for visual in tomllib.loads(caminho.read_text(encoding="utf-8")).get("visuais", []):
                if "spec" in visual:
                    yield idioma, f"{caminho.stem}-{visual['id']}", json.loads(visual["spec"])


def destino(idioma: str, nome: str) -> Path:
    return DESTINO / ("en" if idioma == "en" else "") / f"{nome}.svg"


COM_ETIQUETA = (None, "tree", "sequence", "er", "timeline")


def sem_nome(spec: dict) -> set[str]:
    """Tipos usados em um desenho com etiquetas que não ganharam nome em `tipos`."""
    if spec.get("type") not in COM_ETIQUETA:
        return set()
    caixas = spec.get("nodes", []) + spec.get("participants", [])
    return {c["kind"] for c in caixas if c.get("kind")} - set(spec.get("tipos", {}))


def desenhar(motor, nome: str, spec: dict, idioma: str = "pt") -> str:
    marca = f"<!-- spec {impressao(spec)} -->"
    spec = com_icones(spec)
    for tipo, rotulo in spec.pop("tipos", {}).items():
        motor.KIND_PT[tipo] = rotulo
        motor.KINDS[tipo] = (rotulo, *motor.KINDS[tipo][1:])
    # O título e a legenda ficam no HTML da página, perto do desenho.
    svg = motor.figure_svg(motor.load({"lang": idioma, "width": 640, "icons": True, **spec}))
    svg = re.search(r"<svg.*</svg>", svg, re.S).group(0)
    svg = svg.replace(">fluxo de dados<", ">segue para<").replace(">data flow<", ">leads to<")
    svg = re.sub(r"\bah-", f"{nome}-", svg).replace("udp-", "")
    pulsos = []
    for i, d in enumerate(re.findall(r'<path class="(?:e|tr)[^"]*"[^>]*? d="([^"]+)"', svg)):
        for atraso in (0, 1.3):
            pulsos.append(
                f'<circle class="pulso" r="4" fill="#facc15"><animateMotion dur="2.6s" begin="-{atraso + i * 0.35:.2f}s" '
                f'repeatCount="indefinite" path="{d}"/></circle>'
            )
    return (
        svg.replace("</svg>\n", "</svg>").removesuffix("</svg>")
        + "".join(pulsos)
        + marca
        + "</svg>\n"
    )


def abrir_motor():
    pasta = os.environ.get("MOTOR_DIAGRAMAS")
    if not pasta:
        sys.exit("Defina MOTOR_DIAGRAMAS com a pasta do motor de diagramas.")
    sys.path.insert(0, pasta)
    import diagram as motor

    motor.add_key = lambda svg, *_, **__: svg  # a legenda fica no HTML da página
    return motor


def main() -> None:
    pedidas = set(sys.argv[1:]) - {"--limpar"}
    if "--limpar" in sys.argv:
        usados = {destino(idioma, nome) for idioma, nome, _ in specs()}
        for sobra in set(DESTINO.rglob("*.svg")) - usados:
            sobra.unlink()
        return
    motor = abrir_motor()
    larguras = json.loads(LARGURAS.read_text("utf-8")) if LARGURAS.exists() else {}
    DESTINO.mkdir(parents=True, exist_ok=True)
    (DESTINO / "en").mkdir(exist_ok=True)
    for idioma, nome, spec in specs(pedidas):
        motor.KIND_PT.update(NOMES)
        for tipo, resto in list(motor.KINDS.items()):
            motor.KINDS[tipo] = (NAMES.get(tipo, resto[0]), *resto[1:])
        largura = larguras.get(f"{idioma}/{nome}")
        svg = desenhar(motor, nome, {**spec, "width": largura} if largura else spec, idioma)
        # A marca continua sendo a da ficha: a largura é escolha do desenho, e não do conteúdo.
        svg = re.sub(r"<!-- spec \w+ -->", f"<!-- spec {impressao(spec)} -->", svg)
        destino(idioma, nome).write_text(svg, encoding="utf-8")
        print("desenhado", nome)


if __name__ == "__main__":
    main()
