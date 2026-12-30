"""Gera a trilha da fatura (trail.html e pt/trilha.html) a partir de conteudo/trilha/.

Uso: python ferramentas/trilha.py              gera as duas páginas
     python ferramentas/trilha.py --conferir   falha se alguma estiver desatualizada
     python ferramentas/trilha.py --voz PASTA  refaz as vozes com as falas que a trilha usa

O roteiro tem uma tela por linha: tipo, id e aula ligada, textos e desenho, separados por " | ".
O asterisco marca o caminho essencial. O número da aula nunca é escrito: sai da chave depois do @.
"""

from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

import mapa
from textos import CONTEUDO, IDIOMAS, TEXTOS

RAIZ = mapa.RAIZ
PASTA = RAIZ / "conteudo" / "trilha"
SITE = "https://sophie-pyxis.github.io/sopa-architecture-formation/"
ROTEIRO = {"en": "roteiro-en.txt", "pt": "roteiro.txt"}
PAGINA = {"en": "trail.html", "pt": "pt/trilha.html"}
CABECA = re.compile(r"(\*?)(\w)(?:@(\w+))?")

FIXOS: dict[str, dict[str, str]] = {
    "titulo": {"en": "The invoice trail", "pt": "Trilha da fatura"},
    "descricao": {
        "en": "Follow one invoice through finance systems, data platforms and decisions, one idea per screen, with tests, spoken English and real cases from the author.",
        "pt": "Siga uma fatura por sistemas financeiros, plataformas de dados e decisões, uma ideia por tela, com testes, falas em inglês e casos reais da autora.",
    },
    "paradas": {"en": "Stops", "pt": "Paradas"},
    "telas": {"en": "Screens of the trail", "pt": "Telas da trilha"},
    "voltar": {"en": "Back", "pt": "Voltar"},
    "avancar": {"en": "Next", "pt": "Avançar"},
    "escolha": {"en": "Choose your route", "pt": "Escolha o caminho"},
    "fechar": {"en": "Close", "pt": "Fechar"},
    "va_direto": {"en": "Or go straight to a stop", "pt": "Ou vá direto a uma parada"},
    "ao_curso": {"en": "Go to the course", "pt": "Ir para o curso"},
    "mov_sim": {"en": "Motion: on", "pt": "Movimento: ligado"},
    "mov_nao": {"en": "Motion: off", "pt": "Movimento: parado"},
    "sem_js": {
        "en": "This trail needs JavaScript to show its screens. The lessons of the course work without it.",
        "pt": "Esta trilha precisa de JavaScript para mostrar as telas. As aulas do curso funcionam sem ele.",
    },
    "sem_js_link": {"en": "Go to the course lessons", "pt": "Ir para as aulas do curso"},
}  # fmt: skip

# Textos que o programa da página usa. {0} e {1} são preenchidos lá.
TELA: dict[str, dict[str, object]] = {
    "avancar": FIXOS["avancar"],
    "mov_sim": FIXOS["mov_sim"],
    "mov_nao": FIXOS["mov_nao"],
    "concluir": {"en": "Finish", "pt": "Concluir"},
    "trem": {"en": "Invoice train", "pt": "Trem da fatura"},
    "parada_n": {"en": "Stop {0} of {1}", "pt": "Parada {0} de {1}"},
    "tela_n": {"en": "Screen {0} of {1}", "pt": "Tela {0} de {1}"},
    "de_n": {"en": "{0} of {1}", "pt": "{0} de {1}"},
    "falta": {"en": "{0} left at this stop", "pt": "Falta {0} nesta parada"},
    "faltam": {"en": "{0} left at this stop", "pt": "Faltam {0} nesta parada"},
    "proxima": {"en": "Next: {0}", "pt": "Próxima: {0}"},
    "fim": {"en": "You have reached the end", "pt": "Você chegou ao fim"},
    "vistas": {"en": "{0} of {1} screens seen", "pt": "{0} de {1} telas vistas"},
    "telas_n": {"en": "{0} screens", "pt": "{0} telas"},
    "tela_1": {"en": "{0} screen", "pt": "{0} tela"},
    "nada": {"en": "Nothing to review", "pt": "Nada para rever"},
    "aprofundar": {"en": "Go deeper in lesson {0}: {1}", "pt": "Aprofundar na aula {0}: {1}"},
    "como_ler": {"en": "How to read it:", "pt": "Como ler:"},
    "por_que": {"en": "Why:", "pt": "Por quê:"},
    "certo": {"en": "Right", "pt": "Certo"},
    "ainda": {"en": "Not yet", "pt": "Ainda não"},
    "e_esta": {"en": "It is this one", "pt": "É esta"},
    "ver_resposta": {"en": "Show the answer", "pt": "Ver a resposta"},
    "ver_uma": {"en": "Show the author's answer", "pt": "Ver a resposta da autora"},
    "ver_dica": {"en": "Show the guidance", "pt": "Ver a orientação"},
    "ouvir": {"en": "Listen", "pt": "Ouvir em inglês"},
    "ouvir_p": {"en": "Listen to the question", "pt": "Ouvir a pergunta"},
    "ouvir_r": {"en": "Listen to the answer", "pt": "Ouvir a resposta"},
    "devagar": {"en": "Slower", "pt": "Mais devagar"},
    "carregando": {"en": "Loading the voice", "pt": "Carregando a voz"},
    "de_novo": {"en": "Press again", "pt": "Toque de novo"},
    "escreva": {
        "en": "Write here. The text stays only in this browser.",
        "pt": "Escreva aqui. O texto fica só neste navegador.",
    },
    "como": {
        "en": {
            "d": "follow the point of light, from left to right.",
            "f": "one starting point leads to several destinations.",
            "j": "several paths reach the same place.",
            "v": "compare the left side with the right.",
            "st": "climb one step at a time.",
            "o": "the point goes round and starts again.",
        },
        "pt": {
            "d": "siga o ponto de luz, da esquerda para a direita.",
            "f": "um ponto de partida leva a vários destinos.",
            "j": "vários caminhos chegam ao mesmo lugar.",
            "v": "compare o lado esquerdo com o direito.",
            "st": "suba um degrau por vez.",
            "o": "o ponto dá a volta e recomeça.",
        },
    },
    "tags": {
        "en": {
            "i": "Idea", "a": "Imagine", "e": "Example", "g": "Real example, from the author", "w": "Take care",
            "k": "Code", "q": "Test", "r": "Remember without looking", "s": "Say it aloud", "m": "The author's words",
            "v": "Your turn", "c": "Conversation", "z": "Take this with you", "u": "Sources", "o": "New stop",
        },
        "pt": {
            "i": "Ideia", "a": "Imagine", "e": "No exemplo", "g": "Exemplo real, da autora", "w": "Cuidado",
            "k": "Código", "q": "Teste", "r": "Lembre sem olhar", "s": "Diga em inglês", "m": "Fala da autora",
            "v": "Sua vez", "c": "Conversa", "z": "Leve daqui", "u": "Fontes", "o": "Nova parada",
        },
    },
    "modos": {
        "en": {
            "essencial": ["Essential", "The backbone of the subject"],
            "tudo": ["Complete", "Every stop, at your own pace"],
            "falas": ["Spoken lines", "Only what you say aloud"],
            "conversa": ["Conversation", "George asks, you answer"],
            "testes": ["Tests", "Questions and reminders"],
            "rever": ["Review", "What you missed"],
        },
        "pt": {
            "essencial": ["Essencial", "A espinha do assunto"],
            "tudo": ["Completo", "Todas as paradas, sem pressa"],
            "falas": ["Falas em inglês", "Só o que se diz em voz alta"],
            "conversa": ["Conversa", "O George pergunta, você responde"],
            "testes": ["Testes", "Perguntas e lembranças"],
            "rever": ["Revisar", "O que você errou"],
        },
    },
}  # fmt: skip


def roteiro(idioma: str) -> str:
    return (PASTA / ROTEIRO[idioma]).read_text(encoding="utf-8").strip()


def telas(idioma: str) -> list[dict]:
    """As telas na ordem. Em cada parada (tipo "#") os campos são nome, cor e meta."""
    saida, parada = [], ""
    for linha in filter(None, (x.strip() for x in roteiro(idioma).split("\n"))):
        campos = linha.split(" | ")
        if linha[0] == "#":
            parada = campos[0][1:].strip()
            saida.append({"tipo": "#", "parada": parada, "campos": campos[1:]})
            continue
        achado = CABECA.fullmatch(campos[0])
        if not achado:
            raise ValueError(f"tela sem tipo: {linha[:60]}")
        saida.append({
            "tipo": achado[2], "essencial": bool(achado[1]), "aula": achado[3], "parada": parada,
            "campos": campos[1:-1], "desenho": campos[-1],
        })  # fmt: skip
        if achado[2] == "u":
            saida[-1]["campos"], saida[-1]["desenho"] = campos[1:], ""
    return saida


def resumo(texto: str) -> str:
    """A mesma conta que a página faz para achar a gravação de uma frase (FNV-1a de 32 bits)."""
    h = 2166136261
    for letra in texto:
        h = (h ^ ord(letra)) * 16777619 % 2**32
    return f"{h:x}"


def falas(idioma: str = "en") -> dict[str, list[str]]:
    """Tudo o que cada voz diz, sem repetir. Na conversa, a pergunta é do George e a resposta, da Emma."""
    voz: dict[str, dict[str, None]] = {"emma": {}, "george": {}}
    for x in telas(idioma):
        if x["tipo"] in "sm":
            voz["emma"][x["campos"][0]] = None
        elif x["tipo"] == "c":
            voz["george"][x["campos"][0]] = None
            if x["campos"][2]:
                voz["emma"][x["campos"][2]] = None
    return {v: list(f) for v, f in voz.items()}


def indice() -> dict[str, dict[str, list[int]]]:
    return json.loads((PASTA / "voz.json").read_text(encoding="utf-8"))["indice"]


def cortar_vozes(origem: Path) -> None:
    """Copia só as falas usadas e refaz o índice. Cada fala é um trecho inteiro do MP3."""
    antigo = json.loads((origem / "voz.json").read_text(encoding="utf-8"))["indice"]
    novo: dict[str, dict[str, list[int]]] = {}
    destino = RAIZ / "assets" / "voz"
    destino.mkdir(parents=True, exist_ok=True)
    for voz, frases in falas().items():
        som, saida, novo[voz] = (origem / "voz" / f"{voz}.mp3").read_bytes(), bytearray(), {}
        for frase in frases:
            if not (onde := antigo[voz].get(resumo(frase))):
                print(f"sem gravação ({voz}): {frase}")
                continue
            novo[voz][resumo(frase)] = [len(saida), len(saida) + onde[1] - onde[0]]
            saida += som[onde[0] : onde[1]]
        (destino / f"trilha-{voz}.mp3").write_bytes(saida)
    dados = {
        "modelo": "Kokoro-82M, Apache 2.0, vozes sintéticas",
        "indice": novo,
        "frases": {
            v: {resumo(f): f for f in fs if resumo(f) in novo[v]} for v, fs in falas().items()
        },
    }
    (PASTA / "voz.json").write_text(
        json.dumps(dados, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )


def aulas(idioma: str, raiz: str) -> dict[str, list]:
    """Número, título e endereço de cada aula citada. Tudo sai do mapa do curso."""
    fichas = mapa.todas(mapa.carregar(idioma))
    chaves = dict.fromkeys(x["aula"] for x in telas(idioma) if x.get("aula"))
    pronta = RAIZ / "conteudo" / CONTEUDO[idioma]
    if faltam := [c for c in chaves if c not in fichas or not (pronta / f"{c}.toml").exists()]:
        raise SystemExit(f"a trilha cita aulas que não existem: {faltam}")
    pasta = raiz + TEXTOS["pasta_aulas"][idioma]
    return {c: [fichas[c].numero, fichas[c].titulo, f"{pasta}/{fichas[c].arquivo}"] for c in chaves}


def pagina(idioma: str) -> str:
    outra, raiz = ("pt", "") if idioma == "en" else ("en", "../")
    t = {k: v[idioma] for k, v in TEXTOS.items() if isinstance(v.get(idioma), str)}
    texto = {
        **{k: html.escape(t[k]) for k in ("lang", "site", "local", "capa_alt", "pular", "curso", "trilha", "mapa",
                                          "leituras", "outra", "outra_rotulo", "pagina_mapa", "pagina_leituras")},
        **{k: html.escape(v[idioma]) for k, v in FIXOS.items()},
        "rodape": t["rodape"], "raiz": raiz, "casa": raiz + t["pagina_trilha"], "capa": f"{SITE}assets/img/capa-{idioma}.png",
        "outra_lang": TEXTOS["lang"][outra], "outra_pagina": PAGINA[outra],
    }  # fmt: skip
    molde = (PASTA / "molde.html").read_text(encoding="utf-8")
    saida = re.sub(r"\{\{(\w+)\}\}", lambda m: texto[m[1]], molde)

    def dados(valor: object) -> str:
        return json.dumps(valor, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

    conteudo = roteiro(idioma)
    if "</script" in conteudo.lower():
        raise SystemExit("o roteiro não pode fechar o script")
    for marca, valor in {
        "@@TEXTOS@@": dados({"raiz": raiz, **{k: v[idioma] for k, v in TELA.items()}}),
        "@@AULA@@": dados(aulas(idioma, raiz)),
        "@@VOZ@@": dados(indice()),
        "@@ROTEIRO@@": conteudo,
    }.items():
        saida = saida.replace(marca, valor)
    return saida


def paginas() -> dict[Path, str]:
    return {RAIZ / PAGINA[i]: pagina(i) for i in IDIOMAS}


def main() -> None:
    if "--voz" in sys.argv:
        cortar_vozes(Path(sys.argv[sys.argv.index("--voz") + 1]))
    novas = paginas()
    if "--conferir" in sys.argv:
        velhas = [
            p.name for p, x in novas.items() if not p.exists() or p.read_text(encoding="utf-8") != x
        ]
        sys.exit(f"Desatualizadas: {velhas}" if velhas else 0)
    for caminho, texto in novas.items():
        caminho.parent.mkdir(parents=True, exist_ok=True)
        caminho.write_text(texto, encoding="utf-8")
    print(f"{len(novas)} páginas da trilha geradas")


if __name__ == "__main__":
    main()
