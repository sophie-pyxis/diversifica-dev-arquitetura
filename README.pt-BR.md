![A trilha do curso, do primeiro print à arquitetura](assets/img/trilha.svg)

[Read in English](README.md)

# Diversifica Dev: do primeiro print à arquitetura

Curso gratuito, em português e em inglês britânico, para quem nunca programou. Começa em uma linha de Python e termina na defesa de uma arquitetura corporativa.

**[Abrir o curso](https://sophie-pyxis.github.io/diversifica-dev-arquitetura/pt/)** · [Ver o mapa das aulas](https://sophie-pyxis.github.io/diversifica-dev-arquitetura/pt/mapa.html)

O curso está completo: 1.246 aulas em 19 níveis, cada uma com uma primeira passada de 10 a 20 minutos. Algumas vão muito além, até a pesquisa atual, e estamos aprofundando as outras, nível por nível. Você não precisa fazer todas. Escolha o nível que combina com o que você já sabe.

Continua as aulas de Python que Sophie Pyxis deu no TransDevs, programa da [DiversificaDev](https://diversifica.dev/) que forma pessoas trans para a tecnologia.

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

O curso leva a [100 artigos de Sophie Pyxis](https://sophie-pyxis.github.io/diversifica-dev-arquitetura/pt/leituras.html), publicados no DEV Community. A aula mostra os que aprofundam o assunto dela, quando há algum. A leitura é opcional.

## As aulas originais

As quatro aulas em notebook do TransDevs continuam em [`originais`](originais), com exercícios e soluções.

## Licença e créditos

[MIT](LICENSE). Escrito por Sophie Pyxis. As aulas originais tiveram colaboração de [DuMilo](https://github.com/DuMilo).
