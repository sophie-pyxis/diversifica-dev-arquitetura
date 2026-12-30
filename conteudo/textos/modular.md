# ideia
## Fronteira no código, entrega única
Em um programa comum, qualquer arquivo pode usar qualquer outro. O monólito modular retira essa permissão e a devolve em doses pequenas. Para dizer isso com precisão, são necessárias três listas: de quem é cada arquivo, o que cada módulo mostra e de quem é cada tabela.

::: definicao Monólito modular
Um programa publicado de uma vez, com um mapa que dá a cada arquivo e a cada tabela **um** módulo dono, e quatro regras conferidas de forma automática:

1. **Entrada.** Um arquivo só usa de outro módulo o que esse módulo declarou público.
2. **Declaração.** Um módulo só usa os módulos que declarou usar.
3. **Sentido.** As setas entre módulos não formam círculo.
4. **Dados.** Só o dono lê e escreve a própria tabela.
:::

As três primeiras aparecem, com outras palavras, no que o Spring Modulith confere: nenhum ciclo entre módulos, acesso só pelos pacotes de API e, se a pessoa quiser, uma lista de dependências permitidas [@springverifica]. A quarta não está nessa lista. Ela é o ponto em que os autores mais discordam, e a seção seguinte mostra como.

O que um módulo deve esconder é assunto de [aula:ocultar], e achar a divisa pelo negócio, de [aula:contexto2]. Quando uma peça só é a melhor escolha, e quanto custa separar em serviços, são assuntos de [aula:monolito] e de [aula:micro]. Aqui a pergunta é outra: o que faz uma fronteira interna existir de verdade.

## Os autores concordam no nome e divergem nos dados
Al-Qora’n e Al-Said Ahmad revisaram 15 estudos e concluíram que falta consenso até sobre a definição [@alqoran2025]. A divergência tem lugar certo.

| Fonte | O que diz sobre os dados |
|---|---|
| Su e Li, 2024 | listam, entre as características, um esquema único de banco e a ausência de posse rígida dos dados; na mesma lista, módulos que podem usar bancos diferentes [@su2024, p. 2] |
| Faustino e outros, 2022 | cada módulo tem o próprio modelo, e nenhum depende de um repositório compartilhado; o banco pode ser o mesmo [@faustino2022, p. 2] |
| Carvalho e outros, 2026 | o banco único é o normal; o problema é consultar a tabela de outro módulo, ou duas mãos escreverem a mesma tabela [@carvalho2026, p. 42-43] |
| Richards e Ford, 2020 | um banco só; dividir também as tabelas por módulo fica para quando houver tempo e recursos, porque facilita uma migração futura [@richardsford, p. 271] |

A contradição de Su e Li não é descuido. Eles resumem 64 textos da indústria, e a indústria usa o mesmo nome para coisas diferentes. **Quando alguém disser "aqui é um monólito modular", pergunte de quem é a tabela.** A resposta separa um programa que pode ser dividido de um que só tem pastas arrumadas. Esta aula segue Carvalho e outros: um banco pode servir a todos, e cada tabela tem um dono. Richards e Ford põem a definição em outro lugar: o que marca o estilo é dividir por assunto, e não por camada técnica [@richardsford, p. 102].

## Quatro fronteiras que costumam vir misturadas
Ghemawat e outros, do Google, apontam a confusão de origem: microsserviços juntam a fronteira **lógica**, como o código é escrito, com a **física**, como ele é implantado [@ghemawat2023, p. 1]. Separar as duas permite escolher cada uma pelo próprio motivo.

| Fronteira | Pergunta | Monólito modular | Um serviço por módulo |
|---|---|---|---|
| código | quem pode chamar o quê? | sim, se um teste cobra | sim, a rede obriga |
| dados | quem pode ler esta tabela? | sim, se o banco ou um teste cobra | só se o banco também for separado |
| entrega | dá para publicar só esta parte? | não | sim |
| falha | se isto cair, o resto continua? | não | em parte, se quem chama tolerar |

Leia as duas primeiras linhas com atenção. A rede não resolve os dados: dois serviços que dividem um banco violam a posse em silêncio, e Carvalho e outros fazem questão de dizer que ali a falta de aviso é igual [@carvalho2026, p. 44]. E as duas últimas dizem o que o monólito modular **não** entrega. Quem precisa delas hoje precisa de outra coisa. Ford e coautores chegam a algo parecido por outra conta: serviços ligados a um banco só formam um único *quantum*, a unidade de [aula:estilos], por mais serviços que haja [@ford2022, p. 145].

## De Parnas ao nome atual
A ideia de módulo como unidade de mudança é dos anos 1970. Parnas insistiu, em 1978, que a unidade de mudança não é a função isolada, e sim o conjunto do que é projetado e alterado junto [@parnas1978, p. 275]. O nome composto é recente. Na busca de Su e Li, os textos da indústria começam em 2019 e saltam em 2023 [@su2024, p. 2]. Na de Al-Qora’n e Al-Said Ahmad, o primeiro artigo acadêmico é de 2021 [@alqoran2025].

O salto coincide com a volta de algumas empresas de microsserviços para um programa só. Su, Li e Taibi examinaram 29 textos sobre esse retorno: o custo é a razão mais citada, seguida de complexidade, escala, desempenho e organização. Entre os cuidados que recolheram está manter o desenho modular na volta [@su2023, p. 5].

# imagine
## O que o mercado mostra e o que ele esconde
A imagem acerta em separar o telhado, que é de todos, do balcão, que é de cada banca. E acerta na saída: mudar para a rua é possível porque o balcão já existia.

**Ela esconde a falta de parede.** No mercado, quem dá a volta por trás é visto. No programa, a invasão funciona, não faz barulho e o cliente recebe o queijo. É a diferença central desta aula.

**Ela esconde a luz compartilhada.** Se uma banca sobrecarrega a rede elétrica, todas apagam. Um módulo que consome toda a memória derruba os outros, e nenhum teste de `import` muda isso.

**E ela sugere que as bancas nasceram certas.** No mercado, queijo e peixe já vêm separados. No programa, alguém precisa decidir onde passa a divisa, e o caso da Shopify, adiante, mostra uma equipe experiente errando essa decisão por confiar nos nomes.

# preveja
## O teste acusou um arquivo; a intuição costuma errar em outros três pontos
Muita gente responde "os dois", porque os dois usam `tabelas`. O erro é olhar o que foi usado e esquecer **quem** usou. Há outros três palpites frequentes, e cada um tem resposta nesta aula.

**"Se cada arquivo está limpo, os módulos estão limpos."** Não. Quatro arquivos sem nenhum ciclo podem formar dois módulos em ciclo. O programa que mostra isso está na seção das linhas.

**"Com o teste de `import` verde, a fronteira está respeitada."** Ele vê um dos caminhos. A Shopify levou um pacote a zero violações na ferramenta e descobriu, ao tentar executá-lo sozinho, que ele não funcionava [@shopify2024].

**"O módulo certo é o que tem o nome do assunto."** Na mesma empresa, uma classe com as configurações de cobrança das lojas foi parar no pacote de cobrança. Só que ela também dizia se a loja era fraudulenta, e isso é necessário para atender qualquer pedido. O lugar certo era a base do sistema [@shopify2024]. O nome descreve a origem do dado; a dependência descreve quem precisa dele.

# rodar
## Quanto uma seta a mais espalha
O teste devolve uma lista de invasões. Ele não diz quanto cada uma custa. Para isso existe uma medida que cabe em poucas linhas, proposta por MacCormack, Rusnak e Baldwin: o **custo de propagação**, a proporção de arquivos que podem ser afetados, em média, quando um deles muda, contando os caminhos diretos e indiretos [@maccormack2006, p. 12].

::: definicao Custo de propagação
Seja $n$ o número de arquivos e $R(u)$ o conjunto dos que se alcançam a partir de $u$ seguindo as setas, com o próprio $u$ incluído. Então

$$ P = \frac{1}{n^2} \sum_{u} \lvert R(u) \rvert $$
:::

O programa calcula $P$ para nove arquivos em três módulos. Cobrança e avisos usam a entrada de turmas. Depois, turmas passa a chamar avisos. Por fim, uma tabela passa a chamar a cobrança.

```python rodar
cita = {
    "turmas.api": {"turmas.regras"},
    "turmas.regras": {"turmas.tabelas"},
    "turmas.tabelas": set(),
    "cobranca.api": {"cobranca.regras"},
    "cobranca.regras": {"cobranca.tabelas", "turmas.api"},
    "cobranca.tabelas": set(),
    "avisos.api": {"avisos.regras"},
    "avisos.regras": {"avisos.tabelas", "turmas.api"},
    "avisos.tabelas": set(),
}


def alcance(cita, inicio):
    vistos, pilha = {inicio}, [inicio]
    while pilha:
        novos = cita[pilha.pop()] - vistos
        vistos |= novos
        pilha += sorted(novos)
    return vistos


def propagacao(cita):
    return sum(len(alcance(cita, a)) for a in cita) / len(cita) ** 2


print(f"sem ciclo: {propagacao(cita):.0%}")
cita["turmas.regras"].add("avisos.api")
print(f"turmas chama avisos: {propagacao(cita):.0%}")
cita["turmas.tabelas"].add("cobranca.api")
print(f"e tabelas chama cobranca: {propagacao(cita):.0%}")
```

```svg alt="Três quadrados de nove por nove. No primeiro, 37% das casas estão acesas; com uma seta a mais, 54%; com duas, 80%" legenda="Cada linha é um arquivo, e as casas acesas são os arquivos que ele alcança. As linhas claras separam turmas, cobrança e avisos. Duas setas a mais, em um projeto que tinha oito, dobram o alcance."
<svg viewBox="0 0 400 200" font-family="system-ui"><rect width="400" height="200" fill="#0f1419"/><text x="72" y="26" font-size="15" fill="#e6edf3" text-anchor="middle">sem ciclo</text><rect x="14" y="40" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="27" y="40" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="40" y="40" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="53" y="40" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="66" y="40" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="79" y="40" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="92" y="40" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="105" y="40" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="118" y="40" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="14" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="27" y="53" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="40" y="53" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="53" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="66" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="79" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="92" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="105" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="118" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="14" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="27" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="40" y="66" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="53" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="66" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="79" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="92" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="105" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="118" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="14" y="79" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="27" y="79" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="40" y="79" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="53" y="79" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="66" y="79" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="79" y="79" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="92" y="79" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="105" y="79" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="118" y="79" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="14" y="92" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="27" y="92" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="40" y="92" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="53" y="92" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="66" y="92" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="79" y="92" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="92" y="92" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="105" y="92" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="118" y="92" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="14" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="27" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="40" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="53" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="66" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="79" y="105" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="92" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="105" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="118" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="14" y="118" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="27" y="118" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="40" y="118" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="53" y="118" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="66" y="118" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="79" y="118" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="92" y="118" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="105" y="118" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="118" y="118" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="14" y="131" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="27" y="131" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="40" y="131" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="53" y="131" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="66" y="131" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="79" y="131" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="92" y="131" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="105" y="131" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="118" y="131" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><rect x="14" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="27" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="40" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="53" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="66" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="79" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="92" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="105" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="118" y="144" width="12" height="12" rx="2" fill="#34d399" stroke="none" stroke-width="0"/><path d="M52.5 40v117M14 78.5h117" stroke="#e6edf3" stroke-width="1"/><path d="M91.5 40v117M14 117.5h117" stroke="#e6edf3" stroke-width="1"/><text x="72" y="186" font-size="22" fill="#34d399" text-anchor="middle" font-weight="700">37%</text><text x="202" y="26" font-size="15" fill="#e6edf3" text-anchor="middle">1 seta a mais</text><rect x="144" y="40" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="157" y="40" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="170" y="40" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="183" y="40" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="196" y="40" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="209" y="40" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="222" y="40" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="235" y="40" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="248" y="40" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="144" y="53" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="157" y="53" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="170" y="53" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="183" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="196" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="209" y="53" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="222" y="53" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="235" y="53" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="248" y="53" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="144" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="157" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="170" y="66" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="183" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="196" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="209" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="222" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="235" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="248" y="66" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="144" y="79" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="157" y="79" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="170" y="79" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="183" y="79" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="196" y="79" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="209" y="79" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="222" y="79" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="235" y="79" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="248" y="79" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="144" y="92" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="157" y="92" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="170" y="92" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="183" y="92" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="196" y="92" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="209" y="92" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="222" y="92" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="235" y="92" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="248" y="92" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="144" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="157" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="170" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="183" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="196" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="209" y="105" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="222" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="235" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="248" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="144" y="118" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="157" y="118" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="170" y="118" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="183" y="118" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="196" y="118" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="209" y="118" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="222" y="118" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="235" y="118" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="248" y="118" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="144" y="131" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="157" y="131" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="170" y="131" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="183" y="131" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="196" y="131" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="209" y="131" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="222" y="131" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="235" y="131" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="248" y="131" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><rect x="144" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="157" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="170" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="183" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="196" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="209" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="222" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="235" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="248" y="144" width="12" height="12" rx="2" fill="#facc15" stroke="none" stroke-width="0"/><path d="M182.5 40v117M144 78.5h117" stroke="#e6edf3" stroke-width="1"/><path d="M221.5 40v117M144 117.5h117" stroke="#e6edf3" stroke-width="1"/><text x="202" y="186" font-size="22" fill="#facc15" text-anchor="middle" font-weight="700">54%</text><text x="332" y="26" font-size="15" fill="#e6edf3" text-anchor="middle">2 a mais</text><rect x="274" y="40" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="287" y="40" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="300" y="40" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="313" y="40" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="326" y="40" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="339" y="40" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="352" y="40" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="365" y="40" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="378" y="40" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="274" y="53" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="287" y="53" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="300" y="53" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="313" y="53" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="326" y="53" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="339" y="53" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="352" y="53" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="365" y="53" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="378" y="53" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="274" y="66" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="287" y="66" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="300" y="66" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="313" y="66" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="326" y="66" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="339" y="66" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="352" y="66" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="365" y="66" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="378" y="66" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="274" y="79" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="287" y="79" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="300" y="79" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="313" y="79" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="326" y="79" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="339" y="79" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="352" y="79" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="365" y="79" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="378" y="79" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="274" y="92" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="287" y="92" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="300" y="92" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="313" y="92" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="326" y="92" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="339" y="92" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="352" y="92" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="365" y="92" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="378" y="92" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="274" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="287" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="300" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="313" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="326" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="339" y="105" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="352" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="365" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="378" y="105" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="274" y="118" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="287" y="118" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="300" y="118" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="313" y="118" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="326" y="118" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="339" y="118" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="352" y="118" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="365" y="118" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="378" y="118" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="274" y="131" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="287" y="131" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="300" y="131" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="313" y="131" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="326" y="131" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="339" y="131" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="352" y="131" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="365" y="131" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="378" y="131" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><rect x="274" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="287" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="300" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="313" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="326" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="339" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="352" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="365" y="144" width="12" height="12" rx="2" fill="#232c38" stroke="none" stroke-width="0"/><rect x="378" y="144" width="12" height="12" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><path d="M312.5 40v117M274 78.5h117" stroke="#e6edf3" stroke-width="1"/><path d="M351.5 40v117M274 117.5h117" stroke="#e6edf3" stroke-width="1"/><text x="332" y="186" font-size="22" fill="#fb8b8b" text-anchor="middle" font-weight="700">80%</text></svg>
```

O projeto tinha oito setas. A nona custou 17 pontos, porque fechou um círculo entre dois módulos: tudo o que um alcança, o outro passa a alcançar. A décima levou a 80%. **O preço de uma seta não está nela, e sim em onde ela fecha.** Uma lista de violações sem essa informação trata como iguais a invasão inofensiva e a que solda três módulos.

A diferença tem limites que dá para calcular. Em uma fila de $n$ arquivos, cada um usando só o seguinte, os alcances são $n, n-1, \dots, 1$, e $P = \frac{n+1}{2n}$, pouco mais da metade. Ligue o último ao primeiro, e todos alcançam todos: $P = 1$. Uma única seta dobra, ou quase, o custo.

## O que a medida já mostrou, e com que cautela
MacCormack e outros compararam versões de tamanho parecido do Linux e do Mozilla. No Mozilla, a proporção era de 17,35%; no Linux, menos de 6% [@maccormack2006, p. 18, 30]. Depois de uma reforma feita para tornar o código mais modular, o Mozilla caiu para 2,78%, com perto de 1.500 arquivos [@maccormack2006, p. 20]. O mesmo produto, com a mesma função, aceitava uma estrutura muito diferente. Eles concluem que a arquitetura não é ditada só pela função e resulta também de escolhas [@maccormack2006, p. 22].

::: limite Dois produtos e uma medida de possibilidade
Os autores chamam o estudo de exploratório, porque são dois produtos. A medida conta chamadas entre arquivos, supõe que toda dependência custa igual e diz o que **pode** ser afetado, e não o que foi. Um módulo de base muito usado e que nunca muda aumenta $P$ sem causar trabalho. Use a medida para comparar o projeto com ele mesmo ao longo do tempo. Comparar projetos de tamanho e assunto diferentes diz pouco.
:::

# linhas
## A mesma seta, de perto e de longe
O teste da aula descobre o módulo pela pasta. Essa linha, `arquivo.split("/")[0]`, faz mais do que parece: ela troca o grafo dos arquivos pelo grafo dos módulos. Os dois podem dar respostas diferentes.

```python rodar
from graphlib import CycleError, TopologicalSorter

cita = {
    "turmas.api": {"turmas.tabelas"},
    "turmas.relatorio": {"cobranca.api"},
    "cobranca.api": {"cobranca.tabelas"},
    "cobranca.boleto": {"turmas.api"},
}


def tem_ciclo(depende):
    try:
        TopologicalSorter(depende).prepare()
    except CycleError:
        return True
    return False


def por_modulo(cita):
    juntos = {}
    for arquivo, alvos in cita.items():
        dono = arquivo.split(".")[0]
        de_fora = {a.split(".")[0] for a in alvos} - {dono}
        juntos.setdefault(dono, set()).update(de_fora)
    return juntos


print("ciclo entre arquivos:", tem_ciclo(cita))
print("ciclo entre módulos:", tem_ciclo(por_modulo(cita)))
```

```svg alt="À esquerda, relatorio de turmas aponta para api de cobrança e boleto de cobrança aponta para api de turmas, sem ciclo entre os quatro arquivos; à direita, turmas e cobrança apontam um para o outro" legenda="As mesmas duas setas, vistas de perto e de longe. Nenhum arquivo está em um ciclo, e os dois módulos estão."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="110" y="22" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">por arquivo</text><text x="320" y="22" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">por módulo</text><rect x="8" y="38" width="204" height="84" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="110" y="60" font-size="15" fill="#6aaeff" text-anchor="middle">turmas</text><rect x="18" y="74" width="88" height="34" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="62" y="96" font-size="15" fill="#e6edf3" text-anchor="middle">relatorio</text><rect x="116" y="74" width="88" height="34" rx="6" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="160" y="96" font-size="15" fill="#e6edf3" text-anchor="middle">api</text><rect x="8" y="148" width="204" height="84" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="110" y="170" font-size="15" fill="#facc15" text-anchor="middle">cobrança</text><rect x="18" y="184" width="88" height="34" rx="6" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="62" y="206" font-size="15" fill="#e6edf3" text-anchor="middle">api</text><rect x="116" y="184" width="88" height="34" rx="6" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="160" y="206" font-size="15" fill="#e6edf3" text-anchor="middle">boleto</text><path d="M62 108L62.0 174.0" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#fb8b8b" transform="translate(62.0 174.0) rotate(90)"/><path d="M160 183L160.0 118.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#34d399" transform="translate(160.0 118.0) rotate(-90)"/><rect x="262" y="58" width="116" height="44" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="320" y="85" font-size="15" fill="#6aaeff" text-anchor="middle">turmas</text><rect x="262" y="168" width="116" height="44" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="320" y="195" font-size="15" fill="#facc15" text-anchor="middle">cobrança</text><path d="M296 103L296.0 158.0" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#fb8b8b" transform="translate(296.0 158.0) rotate(90)"/><path d="M344 167L344.0 112.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#34d399" transform="translate(344.0 112.0) rotate(-90)"/><text x="110" y="258" font-size="15" fill="#34d399" text-anchor="middle">sem ciclo</text><text x="320" y="258" font-size="15" fill="#fb8b8b" text-anchor="middle">ciclo</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.8s" repeatCount="indefinite" path="M296 103V167H344V103H296"/></circle></svg>
```

::: teorema Ciclos de arquivos e ciclos de módulos
Se o grafo dos módulos não tem ciclo, todo ciclo de arquivos fica dentro de um único módulo. A recíproca é falsa: o grafo dos arquivos pode não ter ciclo nenhum e o dos módulos ter.
:::
::: demonstracao
*Primeira parte.* Suponha um ciclo de arquivos que passe por dois ou mais módulos. Percorra-o e anote o módulo de cada arquivo, juntando repetições seguidas. A sequência sai de um módulo, passa por outro e volta ao primeiro, e cada passo é uma seta entre módulos distintos. Isso é um caminho fechado no grafo dos módulos, que contém um ciclo, o que contradiz a hipótese.

*Segunda parte.* O programa acima é o contraexemplo: `turmas.relatorio` usa `cobranca.api`, `cobranca.boleto` usa `turmas.api`, e nenhum dos quatro arquivos volta a si mesmo.
:::

A consequência é prática. Uma ferramenta que procura ciclos entre arquivos não substitui a que procura ciclos entre módulos. E há duas saídas para o caso do desenho: inverter uma seta, ou perceber que `relatorio` está no módulo errado. Um relatório que cruza turmas e cobrança talvez seja um terceiro módulo, que usa os dois.

## Usar e avisar: dois jeitos de atravessar
Faustino e outros separam as interações entre módulos em dois tipos. No **uso**, quem chama precisa que o outro esteja presente e correto. No **aviso**, quem publica um acontecimento funciona mesmo que ninguém escute, e por isso a dependência não aponta para quem ouve [@faustino2022, p. 2]. É a relação de uso de Parnas, aplicada a módulos: ele já avisava que uma chamada feita só para informar pode não ser um uso [@parnas1978, p. 268].

A combinação dos dois é o que permite um sistema de mão dupla sem ciclo. Cobrança **usa** turmas para contar alunas. Turmas **avisa** que alguém saiu, e cobrança reage. A conversa vai e volta; a dependência só vai. Faustino e outros aplicaram isso quando apagar um registro de texto precisava apagar as referências a ele em outro módulo [@faustino2022, p. 4]. A documentação do Spring Modulith recomenda o aviso como meio principal de interação [@springeventos].

O aviso tem custo. O fluxo deixa de ser legível em um lugar só, e aparece a pergunta de quando ele é entregue, que o experimento da próxima seção responde. O evento como fato do negócio é assunto de [aula:eventodominio].

## A tabela tem dono, e o banco pode cobrar
A aula mostrou uma invasão escrita dentro de um texto SQL, que o teste de `import` não vê. O conserto foi uma função do módulo dono. Falta tornar isso obrigatório.

::: experimento Um porteiro dentro do banco
O SQLite permite registrar uma função que é consultada a cada tabela que um comando pretende tocar. Damos a cada módulo a própria conexão e um mapa de donos. O módulo dono lê. O outro é recusado, seja qual for o jeito como o SQL foi montado.

```python rodar
import sqlite3

DONO = {"alunas": "turmas", "boletos": "cobranca"}


def abrir(modulo):
    conexao = sqlite3.connect("escola.db", isolation_level=None)

    def porteiro(acao, tabela, coluna, base, origem):
        mexe = acao in (
            sqlite3.SQLITE_READ,
            sqlite3.SQLITE_INSERT,
            sqlite3.SQLITE_UPDATE,
            sqlite3.SQLITE_DELETE,
        )
        if mexe and DONO.get(tabela, modulo) != modulo:
            return sqlite3.SQLITE_DENY
        return sqlite3.SQLITE_OK

    conexao.set_authorizer(porteiro)
    return conexao


turmas, cobranca = abrir("turmas"), abrir("cobranca")
turmas.execute("CREATE TABLE alunas (nome TEXT, turma TEXT)")
turmas.execute("INSERT INTO alunas VALUES ('Iara', 'A'), ('Davi', 'A')")
print("dona:", turmas.execute("SELECT nome FROM alunas").fetchall())
try:
    cobranca.execute("SELECT nome FROM alunas WHERE turma = 'A'")
except sqlite3.DatabaseError as erro:
    print("cobrança:", erro)
```
:::

A recusa ocorre ao preparar o comando, antes de qualquer linha ser lida. Em um servidor PostgreSQL o mesmo efeito vem de permissões: por padrão, um usuário não alcança objetos de um esquema que não é dele, e o dono precisa conceder o acesso [@pgesquemas]. O trecho abaixo é só para leitura e não foi executado aqui.

```sql
CREATE SCHEMA turmas AUTHORIZATION turmas_app;
CREATE SCHEMA cobranca AUTHORIZATION cobranca_app;
GRANT USAGE ON SCHEMA turmas TO cobranca_app;
GRANT SELECT ON turmas.contagem_por_turma TO cobranca_app;
```

As duas últimas linhas mostram uma escolha intermediária. Turmas concede a leitura de **uma** visão, `contagem_por_turma`, e continua livre para mudar a tabela por trás. A visão vira parte do contrato público, com a mesma obrigação de não quebrar que uma função teria. A documentação lembra que os esquemas não são separados de forma rígida: quem tem permissão enxerga todos os do mesmo banco [@pgesquemas]. **A fronteira está na permissão, e não no nome do esquema.** Se os três módulos conectam com o mesmo usuário, os esquemas são só pastas.

Separar por esquema não é exclusividade de quem fica em um programa só. Laigner e outros descrevem três arranjos em uso entre microsserviços: tabelas privadas no mesmo esquema, um esquema por serviço no mesmo servidor e um servidor por serviço. O terceiro apareceu em 43% das respostas ao questionário deles [@laigner2021, p. 4]. O caminho do primeiro ao terceiro pode ser percorrido aos poucos.

## Quatro invasões, três defesas
Junte o que vimos. Uma fronteira interna pode ser atravessada por caminhos diferentes, e cada defesa vigia alguns.

```svg alt="Tabela de quatro invasões por três defesas. O teste de import vê só o import direto; a permissão do banco vê só o SQL; o teste isolado vê os três primeiros; o objeto compartilhado escapa de todas" legenda="Linha é a invasão; coluna é a defesa. Acesso é a permissão no banco. Isolado é carregar o módulo sem os outros, e vale para o caminho que o teste percorre."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="218" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">import</text><text x="286" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">acesso</text><text x="354" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">isolado</text><text x="174" y="63" font-size="15" fill="#e6edf3" text-anchor="end">import direto</text><rect x="188" y="38" width="60" height="40" rx="6" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M210 58l6 7l10 -14" fill="none" stroke="#34d399" stroke-width="3"/><rect x="256" y="38" width="60" height="40" rx="6" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M279 51l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="3"/><rect x="324" y="38" width="60" height="40" rx="6" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M346 58l6 7l10 -14" fill="none" stroke="#34d399" stroke-width="3"/><text x="174" y="109" font-size="15" fill="#e6edf3" text-anchor="end">SQL em texto</text><rect x="188" y="84" width="60" height="40" rx="6" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M211 97l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="3"/><rect x="256" y="84" width="60" height="40" rx="6" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M278 104l6 7l10 -14" fill="none" stroke="#34d399" stroke-width="3"/><rect x="324" y="84" width="60" height="40" rx="6" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M346 104l6 7l10 -14" fill="none" stroke="#34d399" stroke-width="3"/><text x="174" y="155" font-size="15" fill="#e6edf3" text-anchor="end">injetado</text><rect x="188" y="130" width="60" height="40" rx="6" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M211 143l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="3"/><rect x="256" y="130" width="60" height="40" rx="6" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M279 143l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="3"/><rect x="324" y="130" width="60" height="40" rx="6" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M346 150l6 7l10 -14" fill="none" stroke="#34d399" stroke-width="3"/><text x="174" y="201" font-size="15" fill="#e6edf3" text-anchor="end">objeto comum</text><rect x="188" y="176" width="60" height="40" rx="6" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M211 189l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="3"/><rect x="256" y="176" width="60" height="40" rx="6" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M279 189l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="3"/><rect x="324" y="176" width="60" height="40" rx="6" fill="#3d1f26" stroke="#fb8b8b" stroke-width="1.5"/><path d="M347 189l14 14m0 -14l-14 14" stroke="#fb8b8b" stroke-width="3"/></svg>
```

Carvalho e outros dão nome ao fundo do problema: **lacuna de cobrança**, a falta de um mecanismo que transforme a violação em falha imediata. Entre serviços, chamar um endereço que não existe quebra na hora. Dentro do processo, a violação compila e roda, e só aparece quando alguém tenta extrair o módulo [@carvalho2026, p. 44]. A lacuna é por caminho e por linguagem. Rust e .NET a fecham na chamada, com visibilidade conferida pelo compilador, e a deixam aberta nos dados.

Eles também dizem onde faltam ferramentas prontas. Para `import` e ciclo, há. Para consulta à tabela alheia, transação que cruza módulos, chave estrangeira que cruza módulos e tabela com dois donos, é preciso escrever a verificação [@carvalho2026, p. 45]. O porteiro acima é uma delas, e o quinto exercício traz outra.

## Três famílias de ferramentas, e o que cada uma pede de você
O teste da aula tem quinze linhas. As ferramentas prontas partem de três ideias, comparadas por Passos e outros sobre um mesmo programa de exemplo [@passos2010, p. 82-88].

| Família | Você escreve | Ponto forte | Ponto fraco |
|---|---|---|---|
| matriz de dependências | quais grupos podem usar quais | mostra o sistema inteiro de uma vez | regras pouco expressivas |
| consulta ao código | uma pergunta para cada regra | expressa quase qualquer regra | não dá uma visão do conjunto |
| modelo de reflexão | o desenho pretendido e o mapa do código para ele | compara intenção e realidade | manter o mapa à mão |

O modelo de reflexão traz uma distinção útil para qualquer time. Ele separa **divergência**, uma relação que existe no código e não no desenho, de **ausência**, uma relação que o desenho pede e o código não tem [@passos2010, p. 84]. O teste da aula só procura divergências. Uma regra como "todo módulo publica um aviso ao apagar um registro" pede a busca por ausências, que quase ninguém configura.

As ferramentas atuais misturam as ideias. O Import Linter, em Python, oferece contratos prontos: proibir, proteger, independência entre módulos, camadas e ausência de ciclos entre irmãos [@importlinter]. Seja qual for a escolha, as três famílias têm o mesmo limite: não veem a violação que ninguém declarou, nem a que só existe durante a execução [@passos2010, p. 88-89].

A linha de baixo do desenho de cercas escapa das três defesas, e o próximo passo é quebrá-la de propósito.

# quebre
## O objeto emprestado: a invasão que nenhuma cerca vê
A cobrança não importa nada interno, não lê tabela alheia e chama só a entrada de `turmas`. Mesmo assim, no caso "direto", ela apaga uma aluna da matrícula.

```python rodar
import json


class Turmas:
    def __init__(self):
        self._alunas = {"A": ["Iara", "Davi", "Noemi"]}

    def alunas(self, turma):
        return self._alunas[turma]


def cobrar_sem_bolsistas(turmas, turma, bolsistas):
    nomes = turmas.alunas(turma)
    for nome in bolsistas:
        nomes.remove(nome)
    return len(nomes) * 30


class PelaFronteira:
    def __init__(self, modulo):
        self._modulo = modulo

    def alunas(self, turma):
        return json.loads(json.dumps(self._modulo.alunas(turma)))


CASOS = {
    "direto": lambda modulo: modulo,
    "com cópia": PelaFronteira,
}
for nome, embrulho in CASOS.items():
    turmas = Turmas()
    total = cobrar_sem_bolsistas(embrulho(turmas), "A", ["Noemi"])
    print(
        f"{nome}: cobrança {total}, matrícula vê",
        turmas.alunas("A"),
    )
```

A cobrança está certa nas duas vezes: 60. No caso direto, Noemi sumiu da turma, e o defeito vai aparecer em outro módulo, em outro dia. A entrada devolveu a **própria lista interna**, e quem recebeu fez o que se faz com uma lista. Entre serviços isso não acontece, porque o dado vira texto para atravessar a rede. O embrulho `PelaFronteira` imita essa travessia de propósito.

Há três níveis de proteção. O mais barato é devolver algo que não se altera, como uma tupla ou um registro congelado. O segundo é copiar na entrada. O terceiro é o embrulho do exemplo ligado **só nos testes**: ele acusa também tipos que não sobrevivem à viagem, como uma data ou um objeto do ORM. Na migração estudada por Faustino e outros, uma estrutura que não podia ser convertida em texto foi um dos poucos pontos em que extrair um módulo deu trabalho de verdade [@faustino2022, p. 5-6].

## O aviso que falha: junto, depois ou anotado
Quando um pagamento é registrado, o módulo de avisos manda uma mensagem. O correio está fora do ar. O que acontece com o pagamento depende de uma linha.

```python rodar
import sqlite3


def preparar():
    banco = sqlite3.connect(":memory:", isolation_level=None)
    banco.execute("CREATE TABLE pagamentos (aluna TEXT)")
    banco.execute("CREATE TABLE pendentes (aluna TEXT)")
    return banco


def avisar(aluna):
    raise ConnectionError("correio fora do ar")


def pagar(banco, aluna, modo):
    try:
        banco.execute("BEGIN")
        banco.execute("INSERT INTO pagamentos VALUES (?)", (aluna,))
        if modo == "registro":
            banco.execute("INSERT INTO pendentes VALUES (?)", (aluna,))
        if modo == "junto":
            avisar(aluna)
        banco.execute("COMMIT")
        if modo != "junto":
            avisar(aluna)
    except ConnectionError:
        if banco.in_transaction:
            banco.execute("ROLLBACK")


def contar(banco, tabela):
    return banco.execute("SELECT count(*) FROM " + tabela).fetchone()[0]


for modo in ("junto", "depois", "registro"):
    banco = preparar()
    pagar(banco, "Iara", modo)
    print(
        f"{modo}: pagamentos {contar(banco, 'pagamentos')},",
        f"avisos a refazer {contar(banco, 'pendentes')}",
    )
```

**Junto.** O aviso roda dentro da mesma transação. O correio falhou, e o pagamento foi desfeito. A consistência é total, e a cobrança passou a depender do correio. **Depois.** O pagamento é confirmado e o aviso se perde sem deixar rastro. **Registro.** A intenção de avisar é gravada junto com o pagamento, na mesma transação, e alguém a refaz mais tarde.

A documentação do Spring Modulith descreve exatamente essa progressão. O ouvinte comum compartilha a transação e pode derrubá-la por um motivo secundário; o assíncrono perde o acontecimento se falhar; e um registro de publicações, gravado na transação original, permite reenviar [@springeventos]. É o padrão de [aula:outbox], sem rede no meio.

Aqui o monólito modular tem uma vantagem que não deve ser desperdiçada nem escondida. Com um banco só, "tudo ou nada" entre módulos é barato. Carvalho e outros listam essa transação comum como problema **se** há intenção de extrair, porque ela mascara as falhas parciais que virão, e aceitam registrá-la como escolha se não há [@carvalho2026, p. 43]. Escreva em algum lugar quais operações dependem dela.

## O caso da Shopify, contado por quem fez
A Shopify criou o Packwerk, uma ferramenta que confere dependências entre pacotes em Ruby, e publicou uma retrospectiva pouco comum pela franqueza [@shopify2024]. Quatro lições servem a qualquer linguagem.

- **Ter entrada pública não garante um bom desenho.** A verificação de "privado" era a parte mais atraente. Com ela, as pessoas criaram muita interface pública mal documentada e deixaram de olhar quem dependia de quem. Usar a entrada de um módulo do qual você não deveria depender continua sendo erro. A verificação saiu da ferramenta na versão 3.0.
- **Zero violações não é isolamento.** Um pacote zerado não rodava sozinho, por causa de arquivos de inicialização e de código carregado por caminhos que a ferramenta não via. A prova final foi executar o pacote e seus testes com nada além das dependências declaradas. Para um único pacote, o de base, foram muitos meses.
- **Achar é mais rápido que consertar.** A equipe encontrou um defeito que só aparecia quando a lista de pendências chegava a zero. Ninguém o tinha visto em anos, sinal de que provavelmente ninguém tinha chegado lá.
- **Assunto e função são cortes diferentes.** Os componentes seguiam os assuntos do comércio, e o código corria por fluxos que os atravessavam. A saída foi usar o assunto para dizer de quem é, e pacotes menores, definidos pelo que roda junto, como unidade de dependência.

A última lição contraria a definição corrente, que pede módulos por domínio de negócio [@su2024, p. 2; @alqoran2025]. As duas podem ter razão em escalas diferentes. Com três módulos e cinco pessoas, assunto e função coincidem quase sempre. Com milhões de linhas, deixam de coincidir. **Se as violações de um módulo não param de crescer apesar do esforço, desconfie do mapa antes de culpar as pessoas.**

É um relato de uma empresa sobre a própria ferramenta, sem grupo de comparação. O valor está em ir contra o interesse de quem conta.

## `comum`: o módulo que sobrou quando dividiram as chefias
A última lição da Shopify fala de um mapa errado. Há um caso vizinho, em que o mapa está certo e uma peça ficou fora dele. A cena é composta e fictícia, com números inventados.

Uma rede de 14 hotéis dividiu o programa em módulos no mesmo mês em que dividiu a área em três chefias. Benício ficou com `reservas`, Leocádia com `limpeza`, Ugo com `cobranca`. As três fronteiras passam no teste de `import`. O que não era de ninguém foi para uma pasta chamada `comum`: 11 tabelas, entre elas quartos, feriados e cidades.

Samara cuida da arquitetura do programa e não chefia ninguém. Ela mede seis meses de histórico.

| Quem mexe em `comum` | Mudanças | Defeitos por mês que nascem ali |
|---|---|---|
| `reservas` | 27 | 4 |
| `limpeza` | 18 | 3 |
| `cobranca` | 15 | 2 |

São 60 mudanças e 9 defeitos por mês, em um lugar sem responsável. Quando o feriado de Corpus Christi faltou na tabela, a diária saiu errada em 6 hotéis, e três pessoas explicaram, com razão, que não era com elas.

### A reunião em que todos falaram de técnica
"Comum é infraestrutura", disse Benício. "Deveria ser de quem mais usa", disse Ugo, que usa menos. "Se vier para mim, eu reescrevo", disse Leocádia, e ninguém entendeu se era oferta ou ameaça.

Samara pergunta a cada um, em separado: "o que piora para você no dia em que `comum` for seu?". As respostas mudam de assunto. A meta de cada chefia é ter no máximo 10 defeitos abertos no fim do mês. Benício tem 8. Se receber os 9, passa a 17 sem ter escrito uma linha ruim. Leocádia perdeu uma pessoa em maio, e a vaga não foi reposta. Ugo já recebeu um módulo assim uma vez, com a promessa de que seria "por enquanto". Faz dois anos.

Ninguém ali foge de trabalho. Cada um sabe o que acontece, naquela empresa, com quem estende a mão primeiro.

### Quem costuma adotar o que ficou sem dono
Guilherme Avelino e colegas olharam 1.932 projetos abertos populares. Em 315, ou 16%, todas as pessoas que os sustentavam tinham ido embora. Desses, 128 sobreviveram, quase sempre porque **uma** pessoa nova assumiu [@avelino2019, p. 4 e 5]. O motivo mais citado por quem assumiu foi usar o projeto: 17 pessoas, 53% das que responderam. O obstáculo mais comum foi falta de tempo, e em seguida veio a dificuldade de conseguir acesso ao repositório [@avelino2019, p. 7 e 8].

São voluntários, e poucos responderam. Em uma empresa, a chefia pode mandar alguém receber. Ainda assim o estudo dá três perguntas que servem a Samara: **quem já usa, com que tempo e com que poder de mudar?** "Quem mais usa" responde só à primeira.

### Partir a sobra, e não entregá-la
A saída rápida seria dar tudo a Benício. Tecnicamente se defende, porque ele faz 45% das mudanças, e ensinaria a rede inteira a esconder o que usa. Outra saída seria uma equipe nova, de duas pessoas, tiradas das três chefias. Leocádia não tem quem ceder.

Samara abre a pasta e descobre que `comum` nunca foi uma coisa só. Quatro tabelas são tocadas quase só por `reservas`, três por `limpeza`, duas por `cobranca`. A mais disputada, a de quartos, tem uma coluna `situacao` em que uma área escreve "ocupado" e a outra escreve "sujo", uma apagando a outra. Viram duas colunas, em dois módulos, cada uma com a sua dona. Sobram duas tabelas, feriados e cidades, que mudam poucas vezes por ano.

A proposta que ela leva tem uma linha que não é de código: **defeito recebido na partilha fica em uma conta à parte por dois trimestres**, e não entra na meta dos 10. Quem pode assinar isso é o diretor, e ela o procura antes da reunião. Sem a linha, os três votariam contra, com argumentos sobre infraestrutura.

Benício aceita as quatro. Leocádia aceita as três, com a vaga reposta até agosto. Ugo aceita as duas dele e também feriados e cidades, com data escrita para rever, porque conhece o "por enquanto".

O preço é concreto. São seis semanas de trabalho sem nenhuma novidade para os hotéis. A conta à parte pode virar esconderijo de defeito novo, e alguém precisa olhar a data de cada um. E o relatório que juntava "ocupado" e "sujo" em uma consulta agora pergunta a dois módulos.

::: exercicio Aceite com condições
Você chefia uma equipe de quatro pessoas. Pedem que ela receba um módulo antigo, com 6 defeitos abertos, porque "vocês são os que mais usam". É verdade que usam. Responda em até seis frases, aceitando ou não.
:::
::: solucao
Uma versão: "Faz sentido ficar conosco, porque somos nós que percebemos quando ele falha. Consigo receber no dia 3, com três combinados. Os 6 defeitos abertos ficam listados hoje e não contam na nossa meta até março. A pessoa que mais o conhece reserva duas horas por semana para nós durante um mês. E podemos mudar a entrada do módulo, avisando os outros dois usuários com quinze dias. O que atrasa do nosso lado é o relatório de ocupação, em duas semanas; preciso que você confirme essa troca."

**Correção, de 0 a 5.** Responde se aceita, sem se esconder atrás de "infraestrutura" (1). Separa o que herda do que vai criar (1). Pede tempo de quem conhece (1). Pede poder para mudar, e não só o dever de consertar (1). Diz o que deixa de ser feito e pede confirmação (1). Uma recusa vale a mesma nota se trouxer quem deveria receber e por quê.
:::

**Um degrau acima.** Uma principal procura, em todo mapa de módulos, a pasta que se chama comum, base ou utilidades, e pergunta o que o organograma não quis decidir ali. O diretor tem uma parte nisso. Ele desenhou três chefias em uma tarde e deixou a sobra "para as equipes combinarem". Depois mediu cada uma pelo número de defeitos abertos, e com isso pôs preço em estender a mão.

## Como a fronteira se perde, segundo quem mediu
Maffort examinou o histórico de sistemas grandes, dois deles de uso no setor público e em uma universidade brasileira. A ideia era aprender as regras a partir do próprio histórico: uma dependência rara, e que costuma ser removida depois, provavelmente é uma violação. Nos dois sistemas de informação, o método achou 539 violações, com 62,7% e 53,8% de acerto entre os avisos [@maffort2014, p. 79]. Em um deles, cerca de metade das correções de cada tipo se concentrou no primeiro ano; o autor supõe que o time ainda não conhecia bem a arquitetura planejada [@maffort2014, p. 61].

Monteiro, em quatro projetos abertos, mostrou que **poucas** entidades respondem pela maioria das violações [@monteiro2014]. Terra partiu do outro lado, o conserto: um sistema de recomendação sugeriu a correção certa para 31 de 41 violações em um sistema e para 632 de 787 em outro [@terra2013]. Juntos, os dois resultados recomendam começar pelos poucos arquivos que concentram o problema, com correções que muitas vezes seguem um padrão.

::: debate A revisão de código segura a fronteira?
**Carvalho e outros** dizem que raramente. Cada violação parece razoável sozinha, um `import` mais curto, uma função aproveitada, e quem revisa vê uma mudança por vez [@carvalho2026, p. 44]. Eles apresentam isso como afirmação a testar.

**Li e outros** têm números que parecem dizer o contrário. Em dois projetos do OpenStack, leram comentários de revisão e acharam 472 conversas sobre sinais de erosão. Quase 90% terminaram com o sinal tratado, e só 49 foram ignoradas [@li2022, p. 7].

**Por que os dois podem estar certos.** Li e outros contam o que alguém **percebeu**. Os sinais eram 2,4% dos comentários examinados, e os próprios autores observam que quem revisa olha o trecho enviado e pouco discute arquitetura [@li2022, p. 7-8]. A revisão conserta bem o que nota. O teste automático existe para o que ela não nota.
:::

## Um alarme de tamanho que nunca toca
Contar setas não mostra o módulo que engordou. Ford e coautores sugerem vigiar também o tamanho: a esteira avisa quando um componente passa de certa fração do código, ou quando se afasta demais da média, e o exemplo deles usa três desvios-padrão [@ford2022, p. 87-89]. O segundo aviso tem um furo em projeto pequeno.

::: teorema Até onde um módulo pode se afastar da média
Sejam $N \ge 2$ tamanhos, não todos iguais, com média $m$ e desvio-padrão amostral $s$ (divisor $N-1$). Para todo módulo de tamanho $x$,
$$ \frac{\lvert x - m \rvert}{s} \le \frac{N-1}{\sqrt{N}} $$
:::
::: demonstracao
Seja $d = x - m$. Os desvios somam zero, então os dos outros $N-1$ módulos somam $-d$. Pela desigualdade de Cauchy-Schwarz, os quadrados deles somam pelo menos $d^2/(N-1)$. Logo $(N-1)\,s^2 \ge d^2 + d^2/(N-1) = d^2 N/(N-1)$. Isole $\lvert d \rvert / s$.
:::

Com dez módulos, o teto é $9/\sqrt{10} \approx 2{,}85$. Um deles pode ter 99% do código, e o aviso de três desvios continua calado. Com onze, o teto passa de 3 por muito pouco. A aplicação da desigualdade é da aula. Em projeto pequeno, use a fração, que o livro ajusta ao número de componentes: perto de 30% com dez, perto de 10% com cinquenta [@ford2022, p. 88]. E trate o aviso como pergunta: sem assuntos distintos lá dentro, a recomendação deles é deixar o módulo como está [@ford2022, p. 87].

## Ciclos fazem mal? A evidência é menor que a fama
A recomendação de evitar ciclos entre módulos é antiga. Parnas descreveu o resultado: um sistema em que nada funciona até que tudo funcione [@parnas1978, p. 266]. Melton foi medir e encontrou ciclos enormes em programas Java respeitados. No maior deles, 2.145 classes formavam um só nó [@melton2017, p. 142].

O que ele escreve em seguida é raro. Não havia, até onde sabia, evidência empírica ligando ciclos a qualidade, e uma explicação possível para tantos ciclos é que o conselho esteja errado [@melton2017, p. 156]. Do outro lado, dois sistemas de uma das empresas, descartados porque o código ficou intratável, tinham proporção maior de classes em ciclos. O próprio autor chama essa evidência de fraca [@melton2017, p. 153].

A comparação mais útil é entre dois ambientes de programação com função parecida: o maior ciclo do Eclipse tinha 791 classes, e o do NetBeans, 135 [@melton2017, p. 155]. O tamanho do nó não vem do assunto. É escolha, ou falta dela.

**E como se desfaz um ciclo?** Feng e outros examinaram 587 casos bem-sucedidos entre pares de classes. O modo mais comum foi remover código sem uso, com 40%. Depois vieram levar um trecho para uma terceira classe, com 23%, e movê-lo entre as duas, com 15% [@feng2023, p. 3]. Antes de criar uma interface para inverter a seta, confira se ela ainda é necessária.

## Desempenho: três medidas que parecem brigar
"Monólito modular é rápido como um monólito" e "microsserviços escalam melhor" são frases comuns. Faustino e outros já avisavam que os resultados publicados se contradizem [@faustino2022, p. 1]. Três estudos mostram por quê.

**Faustino e outros** levaram um arquivo digital de literatura de monólito a modular e depois a serviços, e mediram quatro telas com 100 e com 720 textos [@faustino2022, p. 7].

| Tela, latência média em ms (100 / 720 textos) | Monólito | Modular | Serviços |
|---|---|---|---|
| listar fontes | 17 / 61 | 22 / 629 | 438 / 4.317 |
| listar fragmentos | 103 / 350 | 61 / 1.095 | 725 / 5.715 |
| ver uma interpretação | 29 / 25 | 24 / 37 | 155 / 140 |
| ordenar fragmentos | 137 / 3.801 | 165 / 12.295 | 886 / 11.444 |

```svg alt="Barras de latência com 720 fragmentos. Listar fontes: 61, 629 e 4.317 milissegundos. Ordenar fragmentos: 3.801, 12.295 e 11.444 milissegundos" legenda="Latência média com 720 fragmentos. Na primeira tela, cada fronteira custa caro. Na segunda, os serviços ganham por pouco do modular, por causa de dois caches a mais."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="12" y="20" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Listar fontes</text><text x="118" y="47" font-size="15" fill="#a9b7c6" text-anchor="end">monólito</text><rect x="126" y="30" width="3" height="22" rx="3" fill="#a9b7c6" stroke="none" stroke-width="0"/><text x="135" y="47" font-size="15" fill="#e6edf3" text-anchor="start">61 ms</text><text x="118" y="77" font-size="15" fill="#34d399" text-anchor="end">modular</text><rect x="126" y="60" width="8.5544" height="22" rx="3" fill="#34d399" stroke="none" stroke-width="0"/><text x="140.5544" y="77" font-size="15" fill="#e6edf3" text-anchor="start">629 ms</text><text x="118" y="107" font-size="15" fill="#6aaeff" text-anchor="end">serviços</text><rect x="126" y="90" width="58.7112" height="22" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="190.7112" y="107" font-size="15" fill="#e6edf3" text-anchor="start">4.317 ms</text><text x="12" y="142" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Ordenar fragmentos</text><text x="118" y="169" font-size="15" fill="#a9b7c6" text-anchor="end">monólito</text><rect x="126" y="152" width="51.693599999999996" height="22" rx="3" fill="#a9b7c6" stroke="none" stroke-width="0"/><text x="183.6936" y="169" font-size="15" fill="#e6edf3" text-anchor="start">3.801 ms</text><text x="118" y="199" font-size="15" fill="#34d399" text-anchor="end">modular</text><rect x="126" y="182" width="167.212" height="22" rx="3" fill="#34d399" stroke="none" stroke-width="0"/><text x="299.212" y="199" font-size="15" fill="#e6edf3" text-anchor="start">12.295 ms</text><text x="118" y="229" font-size="15" fill="#6aaeff" text-anchor="end">serviços</text><rect x="126" y="212" width="155.6384" height="22" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="287.6384" y="229" font-size="15" fill="#e6edf3" text-anchor="start">11.444 ms</text></svg>
```

Modularizar **não saiu de graça**. Com mais dados, listar fontes ficou dez vezes mais lento sem nenhuma rede no meio, porque cada travessia cria cópias dos objetos. Em duas telas com poucos dados, o modular ganhou do original, graças a índices criados para buscar por identificador. Os autores concluem que, dentro do processo, o que pesou foi a quantidade de dados atravessando, e não o número de chamadas; entre serviços, pesaram os dois [@faustino2022, p. 10].

**Ghemawat e outros** escreveram uma aplicação de demonstração, de onze serviços, como um programa só dividido em componentes. Com os componentes ainda separados, o consumo caiu de 78 para 28 núcleos, e a latência mediana, de 5,47 para 2,66 milissegundos, graças a um formato de dados e a um transporte mais enxutos. Com os onze no mesmo processo, foram 9 núcleos e 0,38 milissegundo. Juntar explica só o segundo ganho [@ghemawat2023, p. 5-6].

**Katole** comparou um monólito e três serviços de uma loja, e o resultado foi o oposto: com 100 usuários simultâneos, os serviços tiveram latência média 25% menor e nenhum erro na mediana, enquanto o monólito falhou em 0,69% das verificações [@katole2026, p. 3].

::: debate Quem está certo sobre a velocidade?
Olhe o que cada um mudou. Em Faustino, uma tela atravessa fronteiras centenas de vezes, e a rede cobra cada uma. Em Katole, o texto não descreve chamadas entre os serviços: o gerador de carga fala direto com cada um, e tudo roda em uma máquina, com o mesmo banco e, como ele registra, sem atraso de rede. O que os serviços ganharam foi **três conjuntos de conexões** no lugar de um. O próprio autor aponta a disputa por conexões como explicação plausível, e um monólito com o limite maior poderia encurtar a distância. Isso não foi testado. São três rodadas por configuração, sem limpar o banco entre elas [@katole2026, p. 2-4].

Ghemawat mede o próprio protótipo contra uma aplicação de demonstração, com a mesma linguagem dos dois lados. A direção é convincente; "até 15 vezes" é o melhor caso.

**A regra que sobra:** conte quantas vezes a tela atravessa a fronteira e quantos dados leva. Muitas travessias favorecem ficar junto. Nenhuma travessia e disputa por recurso favorecem separar, ou aumentar o recurso.
:::

# agora
## Exercícios, da leitura da fronteira à prova
Tente antes de abrir. Os números são inventados, salvo quando houver fonte.

::: exercicio Qual das quatro regras?
Diga qual regra da definição cada caso fere: entrada, declaração, sentido, dados, ou nenhuma. (a) `avisos` importa `turmas.api`, e `avisos` não declarou usar `turmas`. (b) `cobranca` faz `UPDATE alunas SET em_dia = 1`. (c) `turmas` chama `cobranca.api` para saber quem deve, e `cobranca` já usa `turmas.api`. (d) `cobranca` e `avisos` usam uma pasta `comum` com a função `formatar_data`. (e) A mesma pasta ganha `calcular_desconto`.
:::
::: solucao
(a) Declaração. A porta é a certa e a relação não foi combinada; é o engano que a Shopify viu crescer quando só conferia a entrada. (b) Dados, e do pior tipo, porque agora duas mãos escrevem a tabela. (c) Sentido. Uma saída é turmas mostrar a lista de alunas e a tela juntar as duas informações. (d) Nenhuma: é uma ferramenta neutra. (e) Nenhuma das quatro, e mesmo assim é problema. Uma regra de cobrança mudou de dono sem ninguém decidir, e os módulos passam a se ligar por baixo. Carvalho e outros o listam como abuso do que é compartilhado [@carvalho2026, p. 41]. Uma quinta regra útil é limitar o que pode entrar em `comum`.
:::

::: exercicio Muitas chamadas pequenas ou uma grande?
Uma tela mostra 720 itens. Cada travessia custa $c$ e cada item custa $s$ para ser copiado. Compare 720 chamadas de um item com uma chamada de 720 itens, em dois cenários: dentro do processo, com $c = 0{,}001$ ms e $s = 0{,}02$ ms; pela rede, com $c = 0{,}5$ ms e o mesmo $s$. O que muda se só 10 itens aparecem na tela?
:::
::: solucao
O tempo é $n\,c + 720\,s$, com $n$ chamadas. A cópia custa $720 \cdot 0{,}02 = 14{,}4$ ms em todos os casos.

| | 720 chamadas | 1 chamada |
|---|---|---|
| no processo | 15,1 ms | 14,4 ms |
| pela rede | 374,4 ms | 14,9 ms |

Dentro do processo, agrupar chamadas quase não ajuda, e reduzir dados ajuda. Pela rede, agrupar é decisivo. O modelo reproduz a conclusão de Faustino e outros. Com 10 itens, a cópia cai para 0,2 ms nos dois lados: dividir a lista em páginas vence as outras otimizações. A lição para o monólito modular é desenhar já a entrada que recebe uma lista de identificadores. Ela custa pouco hoje e evita refazer a tela se o módulo sair.
:::

::: exercicio O mapa ou as pessoas?
Um time acompanha por seis meses as violações de cada módulo: `turmas` 12, 11, 9, 8, 6, 5; `cobranca` 7, 7, 8, 7, 7, 7; `promocoes` 5, 9, 14, 18, 25, 31. O que você faz com cada um?
:::
::: solucao
`turmas` está melhorando: continue. `cobranca` está parada. A catraca segura as novas, e ninguém paga as antigas; veja se incomodam alguém e, se não, registre como aceitas com motivo. `promocoes` cresce sempre, mesmo com regra. Antes de cobrar mais disciplina, leia as violações: se quase todas vão para o mesmo lugar, a divisa está errada. Uma promoção que consulta matrícula, preço e pagamento a cada passo pode ser uma parte da cobrança, ou um módulo que fica acima dos outros e os usa.

O número sozinho não decide. Ele diz onde ler.
:::

::: exercicio Achar a solda no banco
Escreva uma verificação que lê o esquema do banco e aponta toda chave estrangeira que liga tabelas de módulos diferentes. Em seguida, defenda os dois lados: remover ou manter.
:::
::: solucao
```python rodar
import sqlite3

DONO = {
    "alunas": "turmas",
    "boletos": "cobranca",
    "envios": "avisos",
}
banco = sqlite3.connect(":memory:")
banco.executescript("""
CREATE TABLE alunas (id INTEGER PRIMARY KEY, nome TEXT);
CREATE TABLE boletos (id INTEGER PRIMARY KEY,
                      aluna INTEGER REFERENCES alunas(id));
CREATE TABLE envios (id INTEGER PRIMARY KEY, aluna INTEGER);
""")

for tabela, modulo in DONO.items():
    for linha in banco.execute(f"PRAGMA foreign_key_list({tabela})"):
        alvo, coluna = linha[2], linha[3]
        if DONO[alvo] != modulo:
            print(
                f"{modulo}.{tabela}.{coluna} ->",
                f"{DONO[alvo]}.{alvo}",
            )
```

`envios.aluna` guarda o identificador e não declara a chave. A verificação não a acusa, e está certa: a relação existe na cabeça das pessoas, e o banco não a impõe.

**Remover.** A chave impede que `turmas` saia com a própria tabela, e não aparece em nenhuma análise de código [@carvalho2026, p. 43]. **Manter.** Sem ela, apagar uma aluna deixa boletos sem dona. Laigner e outros encontraram exatamente isso em aplicações de microsserviços: associações que ninguém garante e registros órfãos [@laigner2021, p. 7]. A escolha honesta depende da intenção. Se não há plano de extrair, a chave é uma proteção barata e pode ficar, anotada como exceção. Se há, troque-a por um aviso de remoção que a cobrança escuta, e aceite conferir órfãos de tempos em tempos.
:::

::: exercicio Quem sai primeiro
Nível de prova de qualificação. Um conjunto $S$ de módulos vai virar serviço. Queremos que nenhum módulo de $S$ precise chamar de volta o monólito. (a) Mostre que isso vale se, e somente se, $S$ contém tudo o que seus módulos usam, direta ou indiretamente. (b) Mostre que, se os módulos não têm ciclo, é possível extraí-los um a um sem nunca haver chamada de volta. (c) O que muda com um ciclo? (d) Escreva um programa que dá a ordem. (e) Essa ordem é a que você seguiria?
:::
::: solucao
**(a)** Uma chamada de volta é uma seta $u \to v$ com $u$ em $S$ e $v$ fora. Se $S$ contém tudo o que seus módulos usam, essa seta não existe. No outro sentido, suponha que nenhuma seta sai de $S$ e tome um caminho $u = v_0 \to v_1 \to \dots \to v_m$ com $u$ em $S$. Como $v_0$ está em $S$ e nenhuma seta sai, $v_1$ está em $S$; repita até $v_m$. Tudo o que se alcança está em $S$.

**(b)** Sem ciclo, existe uma ordem em que cada módulo aparece depois de todos os que ele usa. Extraia nessa ordem. Depois de cada passo, o conjunto extraído contém as dependências de todos os seus membros, e a parte (a) se aplica.

**(c)** Em um ciclo, cada módulo alcança todos os outros. Por (a), se um está em $S$, todos estão. O ciclo sai inteiro ou não sai.

**(d)** O programa junta cada ciclo em um bloco e ordena os blocos.

```python rodar
import networkx as nx

usa = nx.DiGraph(
    [
        ("cobranca", "turmas"),
        ("avisos", "turmas"),
        ("cobranca", "tarifas"),
        ("turmas", "salas"),
        ("salas", "turmas"),
        ("relatorios", "cobranca"),
    ]
)


def ordem_de_saida(usa):
    blocos = nx.condensation(usa)
    ordem = nx.lexicographical_topological_sort(
        blocos.reverse(),
        key=lambda b: min(blocos.nodes[b]["members"]),
    )
    return [sorted(blocos.nodes[b]["members"]) for b in ordem]


fora = set()
for bloco in ordem_de_saida(usa):
    fora |= set(bloco)
    volta = [(a, b) for a, b in usa.edges if a in fora and b not in fora]
    print(" + ".join(bloco), "| chamadas de volta:", len(volta))
```

```svg alt="Grafo de módulos com a ordem de saída: turmas e salas em primeiro lugar, juntas; depois avisos, tarifas, cobrança e relatórios" legenda="O número é a ordem de extração. Quem já saiu nunca precisa chamar quem ficou. O ciclo obriga turmas e salas a sair como um bloco."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><rect x="134" y="150" width="252" height="48" rx="14" fill="none" stroke="#c084fc" stroke-width="2" stroke-dasharray="6 5"/><rect x="148" y="18" width="104" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="39" font-size="15" fill="#e6edf3" text-anchor="middle">relatórios</text><rect x="68" y="88" width="104" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="120" y="109" font-size="15" fill="#e6edf3" text-anchor="middle">cobrança</text><rect x="248" y="88" width="104" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="300" y="109" font-size="15" fill="#e6edf3" text-anchor="middle">avisos</text><rect x="8" y="158" width="104" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="60" y="179" font-size="15" fill="#e6edf3" text-anchor="middle">tarifas</text><rect x="148" y="158" width="104" height="32" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="200" y="179" font-size="15" fill="#e6edf3" text-anchor="middle">turmas</text><rect x="268" y="158" width="104" height="32" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="320" y="179" font-size="15" fill="#e6edf3" text-anchor="middle">salas</text><path d="M180 50L146.6 80.9" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(146.6 80.9) rotate(137)"/><path d="M100 120L77.4 149.8" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(77.4 149.8) rotate(127)"/><path d="M140 120L173.4 150.9" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(173.4 150.9) rotate(43)"/><path d="M285 120L232.7 152.3" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(232.7 152.3) rotate(148)"/><path d="M252 168L259.0 168.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#c084fc" transform="translate(259.0 168.0) rotate(0)"/><path d="M268 182L261.0 182.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#c084fc" transform="translate(261.0 182.0) rotate(180)"/><circle cx="378" cy="148" r="12" fill="#facc15"/><text x="378" y="153.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">1</text><circle cx="362" cy="100" r="12" fill="#facc15"/><text x="362" y="105.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">2</text><circle cx="22" cy="150" r="12" fill="#facc15"/><text x="22" y="155.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">3</text><circle cx="56" cy="100" r="12" fill="#facc15"/><text x="56" y="105.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">4</text><circle cx="264" cy="30" r="12" fill="#facc15"/><text x="264" y="35.5" font-size="15" fill="#14181d" text-anchor="middle" font-weight="700">5</text><text x="200" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">turmas e salas saem juntas</text></svg>
```

**(e)** Nem sempre. A ordem garante que o serviço novo não depende do monólito, e põe em primeiro lugar justamente `turmas`, que todos chamam: cada chamada que era local passa a ser remota. A ordem inversa, a partir de `relatorios`, tem o defeito oposto. O serviço chama o monólito, e em troca quase ninguém chama o serviço. Por isso é comum tirar primeiro algo da borda, com pouco tráfego de entrada, e aceitar a chamada de volta por um tempo, como em [aula:strangler]. O teorema diz o que é possível sem volta. Quanto custa cada travessia, só a medida diz.
:::

## Um roteiro de pesquisa: a cerca muda o caminho do código?
**Pergunta.** Ligar uma verificação automática de fronteira reduz a entrada de novas dependências entre módulos, ou só as empurra para caminhos que a ferramenta não vê?

**Dados.** Projetos abertos que adotaram uma ferramenta de fronteira em uma data identificável: o commit que cria a configuração. Procure os que usam Import Linter, em Python, Packwerk ou Spring Modulith. Registre quantos encontrou e quantos descartou.

**Método.** Para cada projeto, um ano antes e um ano depois, conte por mês três coisas: novas setas entre módulos vistas pela ferramenta; novas entradas na lista de exceções; e novos caminhos invisíveis, como SQL em texto que cita tabela de outro módulo. Compare com projetos parecidos que não adotaram. Uma queda na primeira contagem com alta na terceira é o resultado mais interessante.

**Piloto.** Três projetos. Meça o acordo entre duas pessoas ao classificar "tabela de outro módulo", porque a posse raramente está escrita.

**Ameaças.** Quem adota a ferramenta provavelmente já estava arrumando a casa, então parte da melhora viria de qualquer jeito. O tamanho muda ao longo do ano: use taxas por commit. E projetos abertos têm pouca pressão de prazo, o que limita a conclusão para empresas.

**O que mudaria a conclusão.** Se as três contagens caírem juntas, a cerca ensina. Se só a primeira cair, ela desloca, e a aula deveria insistir mais no teste isolado do que no de `import`.

# lembrar
## O debate: destino ou parada no caminho?
**Parada.** Boa parte dos estudos trata o monólito modular como etapa antes dos microsserviços [@alqoran2025]. Faustino e outros defendem a etapa com um argumento econômico: o trabalho difícil, dividir o modelo, é feito sem os problemas da rede. No caso deles, em quatro dos cinco módulos, metade ou mais das entidades precisou mudar na primeira passagem, enquanto a segunda foi feita de muitas alterações pequenas e repetitivas [@faustino2022, p. 4-5].

**Destino.** Ghemawat e outros propõem escrever sempre um programa só, dividido em componentes, e adiar a decisão de como distribuí-los [@ghemawat2023, p. 6]. Montesi e outros chegam perto por outro caminho, com uma única base de código da qual uma ferramenta gera cada serviço [@montesi2021, p. 1]. Em ambos, a fronteira lógica é permanente e a física é um detalhe de implantação.

**Um teto e um degrau.** Khononov põe um limite no destino: o contexto delimitado marca o maior monólito válido [@khononov2021, p. 226], e cada contexto deveria ser um serviço ou projeto próprio [@khononov2021, p. 41]. Turmas e cobrança em um programa só, cada uma com o seu modelo, já passariam dele. O mesmo livro dá o melhor argumento contra a pressa: refazer uma divisa lógica custa bem menos que refazer uma física, e por isso convém começar largo [@khononov2021, p. 161]. Ford e coautores oferecem um degrau no meio: poucos serviços grandes, por assunto, com o banco ainda inteiro [@ford2022, p. 72].

**Uma ressalva para os dois lados.** Fowler recomenda começar pelo monólito porque é difícil acertar as divisas no início. E admite que se sentiria mais seguro sobre a passagem suave de monólito cuidadoso a serviços se conhecesse um bom número de casos em que ela funcionou [@fowler2015]. Ele também registra o argumento contrário: construir um monólito tão disciplinado que se deixe dividir exige muito, e começar com serviços acostuma as pessoas a times separados desde cedo [@fowler2015]. A relação entre times e módulos é assunto de [aula:conway]. O estudo de Faustino é um caso. A proposta do Google tem um protótipo, e Carvalho e outros registram que a ferramenta que nasceu dele está em modo de manutenção [@carvalho2026, p. 38].

**O que decide.** A posição desta aula: trate como destino enquanto nenhuma medida pedir outra coisa, e mantenha as fronteiras como se fosse parada. As quatro regras valem a pena mesmo que nada seja extraído, porque reduzem o que cada pessoa precisa entender para mudar uma parte.

## Problemas em aberto
::: aberto O que conta como monólito modular?
Al-Qora’n e Al-Said Ahmad apontam falta de consenso na definição e pouca medida comparável [@alqoran2025]. Sem definição, dois estudos com o mesmo nome medem coisas diferentes. **Método:** aplicar as quatro regras desta aula a projetos que se declaram modulares e relatar quantos cumprem cada uma. **Ameaça:** o mapa de posse das tabelas raramente está escrito, e quem pesquisa acaba decidindo por conta própria. **O que mudaria a conclusão:** se quase nenhum cumprir a regra dos dados, o termo descreve hoje uma organização de pastas.
:::

::: aberto Com que frequência a fronteira cede em silêncio?
Carvalho e outros propõem 17 problemas típicos e pedem que alguém meça a presença de cada um em projetos reais, com a taxa de alarme falso das verificações [@carvalho2026, p. 46]. O catálogo também precisa de confirmação de fora: os dois avaliadores, ambos autores, concordaram em 11 de 17 classificações antes de discutir [@carvalho2026, p. 47]. **Método:** rodar as verificações em projetos abertos com Spring Modulith ou Packwerk. **Ameaça:** quem usa essas ferramentas é quem mais se importa com fronteiras. **O que mudaria a conclusão:** se as invasões pelos dados forem raras mesmo sem cobrança, o porteiro do banco é zelo demais para times pequenos.
:::

::: aberto Publicar tudo junto com estado que sobrevive
Ghemawat e outros evitam que versões diferentes conversem ao trocar o programa inteiro de uma vez. O banco escapa: a versão nova lê o que a antiga gravou, e testar essa convivência continua em aberto para eles [@ghemawat2023, p. 5]. Um monólito modular tem a mesma questão, com um agravante: a mudança de esquema de um módulo entra na publicação de todos. **Método:** repetir em ambiente de teste a passagem entre versões, com dados gravados pela anterior, e registrar as falhas por módulo. **Ameaça:** os dados de teste são mais arrumados que os reais. **O que mudaria a conclusão:** se a maioria das falhas vier de poucas tabelas, a mudança em etapas de [aula:paralela] pode ser exigida só nelas.
:::

## O que levar para a próxima conversa sobre módulos
1. Pergunte de quem é cada tabela. Se ninguém souber, comece por aí.
2. Confira ciclos entre módulos, e não só entre arquivos.
3. Ponha a cobrança nos três lugares: `import`, permissão no banco e módulo rodando isolado.
4. Devolva cópias ou valores que não mudam.
5. Escreva quais operações dependem de uma transação que cruza módulos.
6. Desenhe entradas que recebem e devolvem listas.
7. Quando as violações crescem sem parar, releia o mapa.
