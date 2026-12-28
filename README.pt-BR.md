![A trilha do curso, do primeiro print à arquitetura](assets/img/trilha.svg)

[Read in English](README.md)

# Sopa Architecture Formation

**Do primeiro print à arquitetura**

<!-- portfolio:top -->
[![Abrir o curso](https://img.shields.io/badge/Abrir%20o%20curso-14181b?style=for-the-badge&logo=html5&logoColor=b8f5d0)](https://sophie-pyxis.github.io/sopa-architecture-formation/pt/)
[![In English](https://img.shields.io/badge/In%20English-14181b?style=for-the-badge&logo=googletranslate&logoColor=8fd3ff)](https://sophie-pyxis.github.io/sopa-architecture-formation/)
[![Testes](https://img.shields.io/github/actions/workflow/status/sophie-pyxis/sopa-architecture-formation/ci.yml?branch=main&style=for-the-badge&label=testes&labelColor=14181b)](https://github.com/sophie-pyxis/sopa-architecture-formation/actions/workflows/ci.yml)
[![Livre para estudar](https://img.shields.io/badge/Livre%20para%20estudar-14181b?style=for-the-badge)](LICENSE)
<!-- /portfolio:top -->

Curso gratuito, em português e em inglês britânico, para quem nunca programou. Começa em uma linha de Python e termina na defesa de uma arquitetura corporativa.

**[Abrir o curso](https://sophie-pyxis.github.io/sopa-architecture-formation/pt/)** · [Ver o mapa das aulas](https://sophie-pyxis.github.io/sopa-architecture-formation/pt/mapa.html)

O curso tem 1.278 aulas em 20 níveis, cada uma com uma primeira passada de 10 a 20 minutos. Algumas vão muito além, até a pesquisa atual, e estamos aprofundando as outras, nível por nível. Cada conjunto de níveis tem uma prova com casos, e as aulas com código estão ganhando 15 exercícios corrigidos na sua máquina e links para praticar em plataformas conhecidas. Você não precisa fazer todas. Escolha o nível que combina com o que você já sabe.

## Como estudar

1. Abra a aula 1, ou a primeira aula do seu nível, e leia a ideia.
2. Responda à previsão antes de ver o resultado.
3. Rode passo a passo e veja a memória mudar.
4. Quebre o código de propósito e leia o erro.
5. Volte às perguntas em 1, 7 e 21 dias.

As aulas são páginas HTML. Elas também abrem sem internet: baixe o repositório e abra `pt/index.html`.

## Como rodar e testar

Use Python 3.13 e Node 26.8.1, as versões que geraram as páginas.

```sh
pip install -r requirements-dev.txt
pytest -n auto
```

Os [laboratórios](docs/laboratorios.pt-BR.md) rodam na sua máquina com emuladores. Nenhum pede conta em nuvem.

## Como uma aula é feita

O texto fica em `conteudo/aulas` (português) e `conteudo/aulas-en` (inglês). O comando `python ferramentas/gerar.py` executa o código, grava cada passo e monta a página. Valores, saídas e mensagens de erro vêm dessa execução.

## Fontes

Cada aula cita ao menos um artigo científico, uma tese ou uma norma, com DOI quando existe, e mostra o que a fonte apoia. Documentação oficial e artigos técnicos completam. Wikipédia e fóruns não entram, e um teste confere isso.

## Leitura complementar

O curso leva a [100 artigos de Sophie Pyxis](https://sophie-pyxis.github.io/sopa-architecture-formation/pt/leituras.html), publicados no DEV Community. A aula mostra os que aprofundam o assunto dela, quando há algum. A leitura é opcional.

## Cadernos

Quatro cadernos curtos em [`cadernos/pt`](cadernos/pt) vão da primeira linha a funções e classes, com exercícios e respostas.

<!-- portfolio:bottom -->
## Mais deste portfólio

<table><tr>
<td width="33%" valign="top"><a href="https://github.com/sophie-pyxis/adr_hub/blob/main/README.pt-BR.md"><img src="https://raw.githubusercontent.com/sophie-pyxis/adr_hub/main/docs/img/pt/hero.svg" width="100%" alt="À noite, um observatório ilumina a única ficha em vigor, acima de uma parede de gavetas"></a><br><b><a href="https://github.com/sophie-pyxis/adr_hub/blob/main/README.pt-BR.md">ADR Hub</a></b></td>
<td width="33%" valign="top"><a href="https://github.com/sophie-pyxis/azure-architecture-reference/blob/main/README.pt-BR.md"><img src="https://raw.githubusercontent.com/sophie-pyxis/azure-architecture-reference/main/docs/img/pt/hero.svg" width="100%" alt="Quatro ilhas flutuantes, uma por arquitetura; o porto se apaga e volta"></a><br><b><a href="https://github.com/sophie-pyxis/azure-architecture-reference/blob/main/README.pt-BR.md">Arquiteturas de referência na Azure</a></b></td>
<td width="33%" valign="top"><a href="https://github.com/sophie-pyxis/sopa-ontology-graph/blob/main/README.pt-BR.md"><img src="https://raw.githubusercontent.com/sophie-pyxis/sopa-ontology-graph/main/docs/img/pt/hero.svg" width="100%" alt="À noite, à beira de um porto, papéis caem numa panela acesa de sopa de letrinhas, e o vapor vira uma constelação de fatos ligados"></a><br><b><a href="https://github.com/sophie-pyxis/sopa-ontology-graph/blob/main/README.pt-BR.md">SOPA Ontology Graph</a></b></td>
</tr></table>

[Todos os projetos](https://github.com/sophie-pyxis/sophie-pyxis/blob/main/README.pt-BR.md#projetos-em-destaque) · [Site](https://sophie-pyxis.github.io/?lang=pt) · [LinkedIn](https://www.linkedin.com/in/sophie-pyxis/) · [Artigos](https://dev.to/sophie-pyxis)
<!-- /portfolio:bottom -->

## Autoria e direitos

**Sophie Pyxis** escreveu este curso. É Principal Data Architect, com mais de 12 anos em dados, arquitetura e IA, em saúde, tecnologia de marketing, serviços financeiros e tecnologia jurídica.

- MBA em Data & AI Management, Universität für Weiterbildung Krems, Áustria
- MBA Executivo em Governança, Riscos e Compliance, Trevisan Escola de Negócios, em andamento
- Bacharelado em Geofísica, Universidade de São Paulo (USP)

[Portfólio](https://sophie-pyxis.github.io/) · [LinkedIn](https://www.linkedin.com/in/sophie-pyxis/) · [Artigos](https://dev.to/sophie-pyxis)

© 2026 Sophie Pyxis. Todos os direitos reservados. Você pode ler o curso e fazer os exercícios para o seu próprio estudo. Qualquer outro uso pede autorização por escrito: veja a [LICENSE](LICENSE).
