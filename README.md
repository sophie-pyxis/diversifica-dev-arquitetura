![The course path, from first print to architecture](assets/img/trilha.svg)

[Ler em português](README.pt-BR.md)

# Sopa Architecture Formation

**From first print to architecture**

A free course, in British English and Brazilian Portuguese, for people who have never programmed. It starts with one line of Python and ends with defending an enterprise architecture.

**[Open the course](https://sophie-pyxis.github.io/sopa-architecture-formation/)** · [See the lesson map](https://sophie-pyxis.github.io/sopa-architecture-formation/map.html)

The course is complete: 1,246 lessons in 19 levels, each one opening with a first pass of 10 to 20 minutes. Some go much further, up to current research, and we are deepening the others level by level. You do not need to take them all. Pick the level that matches what you know today.

## How to study

1. Open lesson 1, or the first lesson of your level, and read the idea.
2. Answer the prediction before you see the result.
3. Run it step by step and watch memory change.
4. Break the code on purpose and read the error.
5. Come back to the questions after 1, 7 and 21 days.

Lessons are HTML pages. They also open offline: download the repository and open `index.html`. The button at the top switches language.

## Run and test

Use Python 3.13 and Node 26.8.1, the versions the pages were built with.

```sh
pip install -r requirements-dev.txt
pytest -n auto
```

The [labs](docs/labs.md) run on your computer with emulators. None of them asks for a cloud account.

## How a lesson is made

The text lives in `conteudo/aulas-en` (English) and `conteudo/aulas` (Portuguese). `python ferramentas/gerar.py` runs the code, records each step and builds the page. Values, output and error messages come from that run.

## Sources

Every lesson cites at least one scientific paper, thesis or standard, with a DOI when there is one, and says what the source supports. Official documentation and technical articles complete the list. Wikipedia and forums are not used, and a test checks this.

## Further reading

The course links to [100 articles by Sophie Pyxis](https://sophie-pyxis.github.io/sopa-architecture-formation/reading.html), published on DEV Community in Portuguese. A lesson lists the articles that go further into its topic, when there are any. They are optional.

## Notebooks

Four short notebooks in [`cadernos/en`](cadernos/en) go from the first line to functions and classes, with exercises and answers.

## Author and rights

**Sophie Pyxis** wrote this course. She is a Principal Data Architect with more than 12 years in data, architecture and AI, in healthcare, marketing technology, fintech and legal technology.

- MBA in Data & AI Management, Universität für Weiterbildung Krems, Austria
- Executive MBA in Governance, Risk and Compliance, Trevisan Escola de Negócios, Brazil, in progress
- BSc in Geophysics, University of São Paulo (USP), Brazil

[Portfolio](https://sophie-pyxis.github.io/) · [LinkedIn](https://www.linkedin.com/in/sophie-pyxis/) · [Articles](https://dev.to/sophie-pyxis)

© 2026 Sophie Pyxis. All rights reserved. You may read the course and do its exercises for your own study. Any other use needs written permission: see [LICENSE](LICENSE).
