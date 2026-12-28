# ideia
## Três dúvidas diferentes cabem na pergunta "a ordem se sustenta?"
A primeira passada mexeu nas notas e viu o primeiro lugar trocar. Esse gesto responde a uma dúvida entre três, e cada uma tem um teste próprio e um conserto próprio.

::: definicao Ordem estável, em três sentidos
**Estável ao ruído.** A ordem se mantém quando cada nota varia tanto quanto costuma variar entre pessoas bem informadas.
**Estável à escala.** A ordem se mantém quando os rótulos das notas mudam e as opiniões não.
**Estável ao modelo.** A ordem se mantém quando se troca a fórmula por outra que também se defende.
:::

| Dúvida | Pergunta | Teste | Conserto |
|---|---|---|---|
| ruído | outra equipe daria estas notas? | variar as notas, ou guardar o voto de cada pessoa | mais votos, ou aceitar o empate |
| escala | o vencedor depende dos rótulos? | trocar os rótulos, mantendo a ordem | medir em unidades reais |
| modelo | a divisão é a conta certa aqui? | comparar com o que a fórmula supõe | tirar da fórmula o que não cabe nela |

A terceira dúvida é da aula vizinha, [aula:wsjf]: prazos, dependências, duas equipes. Aqui ficam as duas primeiras e uma quarta pergunta, que quase ninguém faz: **se a ordem estiver errada, quanto custa?** A resposta costuma ser tranquilizadora, e pode encerrar a reunião.

## Uma nota diz quem vem antes, e a divisão pede mais do que isso
Vale do Sol usa a escala 1, 2, 3, 5, 8, 13, 20. O que o 8 significa? Se ele quer dizer "mais do que 5 e menos do que 13", a nota é **ordinal**: guarda a ordem e nada mais. Se quer dizer "oito vezes a unidade", é uma medida de **razão**, como quilos ou reais.

A diferença vem da teoria da medida, e a classificação em quatro tipos de escala é de S. S. Stevens, dos anos 1940. O critério é uma pergunta: que trocas de números deixam tudo o que você sabe intacto? Em quilos, só se pode multiplicar por uma constante, como ao passar para gramas. Em uma nota ordinal, vale qualquer troca que mantenha a ordem. Uma afirmação é **significativa** quando continua verdadeira depois de todas as trocas permitidas [@velleman1993, p. 65-66].

"A matrícula tem 2,67 e o estacionamento, 2,60" é significativa se as notas forem medidas de razão. Se forem ordinais, trocar os rótulos pode inverter a frase, como fez o exemplo do ônibus e da creche. O que sobra, então, de uma tabela de notas?

::: teorema O que uma tabela de notas ordinais garante
Dois pedidos têm notas de atraso $c_1, c_2$ e de tamanho $p_1, p_2$, em duas escalas ordinais. O pedido 1 vence na razão **em todas** as trocas de rótulo que mantêm a ordem se, e somente se, $c_1 \ge c_2$ e $p_1 \le p_2$, com pelo menos uma das duas desigualdades estrita.
:::

::: demonstracao
**Se.** Uma troca que mantém a ordem mantém $c_1 \ge c_2$ e $p_1 \le p_2$. Com notas positivas, $c_1/p_1 \ge c_2/p_2$, e a diferença é estrita se uma das duas for.

**Somente se.** Suponha que a condição falhe e que os pedidos não tenham as duas notas iguais. Então ou o pedido 2 é que tem vantagem nas duas notas, e vence sempre pela primeira parte, ou há conflito. No conflito, digamos $c_1 > c_2$ e $p_1 > p_2$. Escolha rótulos em que $c_1$ valha 100 vezes $c_2$ e $p_1$ valha 1,01 vez $p_2$: o pedido 1 vence. Escolha agora 1,01 no atraso e 100 no tamanho: vence o pedido 2. As duas escolhas respeitam a ordem das notas. O caso $c_1 < c_2$ e $p_1 < p_2$ é igual, com os papéis trocados.
:::

Aplique à prefeitura, na escala original:

| Par | Atraso | Tamanho | Quem vence em qualquer rótulo |
|---|---|---|---|
| matrícula e poda | 8 contra 5 | 3 contra 5 | matrícula |
| estacionamento e poda | 13 contra 5 | 5 contra 5 | estacionamento |
| matrícula e estacionamento | 8 contra 13 | 3 contra 5 | ninguém: os rótulos decidem |

A tabela **sabe** que a poda fica em último, desde que as opiniões estejam certas. E não sabe nada sobre os dois primeiros. O 2,67 contra 2,60, que parecia uma vitória apertada, é uma pergunta sem resposta naquela escala.

```svg alt="Plano com três pontos. Matrícula e estacionamento apontam para a poda com setas verdes. Entre os dois há uma linha tracejada com interrogação" legenda="Para cima, mais atraso; para a direita, mais tamanho. A seta verde liga quem vence em qualquer escala. A linha amarela marca o par que a tabela não decide."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="20" y="24" font-size="15" fill="#e6edf3" text-anchor="start">Vence sem discussão quem está acima e à esquerda</text><path d="M50 46V236H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><rect x="250" y="190" width="134" height="46" fill="#34d399" opacity=".14"/><path d="M128 138L238 184" stroke="#34d399" stroke-width="3"/><path d="M243 188l-12 1 5 -10z" fill="#34d399"/><path d="M250 92V174" stroke="#34d399" stroke-width="3"/><path d="M250 183l-6 -11h12z" fill="#34d399"/><path d="M126 122L238 82" stroke="#facc15" stroke-width="3" stroke-dasharray="6 6"/><circle cx="118" cy="132" r="9" fill="#6aaeff"/><circle cx="250" cy="78" r="9" fill="#f472b6"/><circle cx="250" cy="194" r="9" fill="#a9b7c6"/><text x="60" y="160" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">matrícula</text><text x="266" y="83" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">estacionamento</text><text x="266" y="212" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">poda</text><text x="70" y="78" font-size="15" fill="#facc15" text-anchor="start">? os rótulos decidem</text><text x="56" y="58" font-size="15" fill="#a9b7c6" text-anchor="start">mais atraso</text><text x="384" y="258" font-size="15" fill="#a9b7c6" text-anchor="end">mais tamanho</text><text x="20" y="282" font-size="15" fill="#a9b7c6" text-anchor="start">Setas verdes: ordem garantida em qualquer escala.</text></svg>
```

O teorema dá um uso honesto para notas. Desenhe os pedidos em um plano, com atraso para cima e tamanho para a direita. Quem está acima e à esquerda de outro vence sem discussão. Os demais pares precisam de conversa, de medida ou de sorte.

## O argumento de quem discorda: a proibição não funciona
Se as notas são ordinais, dividir é proibido? Stevens sugeriu que o tipo da escala diz quais contas são permitidas. A regra entrou em muitos manuais. Paul Velleman e Leland Wilkinson reuniram as objeções, algumas de gigantes da estatística como Frederic Lord e John Tukey, e concluíram que usar os tipos de Stevens para escolher ou proibir métodos é inadequado e muitas vezes errado [@velleman1993, p. 65].

Três argumentos deles servem para uma reunião de prioridades.

- **O tipo não está colado no número.** Em um sorteio, o bilhete 126 era um nome para quem conferia se tinha ganhado, e virou uma contagem para quem comentou que não parecia haver 126 pessoas na sala. O tipo depende da pergunta [@velleman1993, p. 69].
- **A teoria pura não decide sozinha.** A experiência mostra contas "proibidas" que dão resultados úteis para decidir [@velleman1993, p. 68].
- **Rebaixar joga informação fora.** Tukey observou que dados imperfeitos tratados como meras ordens perdem o que tinham de quantidade [@velleman1993, p. 67].

::: debate Pode dividir notas?
**Não pode.** A nota 4 não é o dobro de 2. O vencedor muda com os rótulos, e a ata esconde isso.

**Pode, se funcionar.** Quem usa a escala 1, 2, 3, 5, 8 está dizendo que os degraus crescem. Existe ali uma ideia grosseira de proporção. A pergunta certa é empírica: a ordem que sai da conta é melhor do que a da conversa?

**Onde cada lado tem razão.** Para afirmar que um pedido **venceu**, vale o rigor do primeiro: fora da dominância, a tabela não prova. Para **começar** uma conversa, vale o segundo: uma conta imperfeita, repetida do mesmo jeito para todos, mostra desacordos. O erro é usar a licença do segundo e falar com a certeza do primeiro.
:::

A posição desta aula é prática. Divida, veja o resultado e faça as duas perguntas: trocando os rótulos, muda? Com um degrau de desacordo, muda? O que sobrevive às duas pode ir para a ata.

## Um degrau vale uns 60%, e isso explica o susto
Por que a poda, com razão 1,00, venceu algumas rodadas? Olhe os degraus da escala como proporções: 2,0; 1,5; 1,67; 1,60; 1,62; 1,54. Em média geométrica, cada degrau multiplica por 1,65.

Agora some os efeitos. Se o atraso sobe um degrau e o tamanho desce um, a razão é multiplicada por algo perto de $1{,}65^2 = 2{,}7$. Se tudo der errado, ela é dividida pelo mesmo tanto. A razão de um pedido pode, portanto, caminhar por uma faixa em que a ponta de cima é umas sete vezes a de baixo. É o que o mapa de calor da primeira passada mostrou para a matrícula: de 1,00 a 6,50.

A escala com degraus largos foi feita para evitar discussões sobre 6 ou 7, e isso é uma virtude na hora de estimar. O preço aparece na hora de ordenar. **Diferença menor do que um degrau não existe na escala, e a divisão a fabrica.** Sete níveis em cada nota geram 49 pares e 39 razões diferentes. A calculadora entrega 39 posições a quem só soube dizer sete coisas.

## Vizinhos que se confundem com este assunto
| Nome | O que pergunta | Onde está |
|---|---|---|
| sensibilidade às notas | a ordem muda se uma nota variar? | aqui |
| sensibilidade aos pesos | a ordem muda se um critério valer mais? | [aula:ponderar] |
| calibração | os seus 90% acontecem 90% das vezes? | [aula:faixa] |
| confiabilidade | pessoas diferentes dão a mesma nota? | aqui, na parte dos votos |
| validade | a nota mede o que diz medir? | [aula:wsjf], na contestação das entradas |

Confiabilidade e validade se separam em um caso cruel: cinco pessoas podem concordar em um número errado. Balançar as notas mede a primeira. Nada nesta aula conserta a segunda. Harvey Goldstein e David Spiegelhalter disseram isso sobre escolas e hospitais: nenhum malabarismo estatístico supera dados inadequados ou sem integridade [@goldstein1996, p. 389].

# imagine
## O que a balança mostra, e o defeito que ela não tem
**Onde acerta.** O tremor não é culpa da laranja nem da maçã. Ele pertence ao instrumento. Pesar de novo mostra o tamanho dele, e qualquer diferença menor do que isso não separa as frutas.

**Onde engana.** A balança treme para os dois lados por igual, e por isso a média de muitas pesagens resolve. As notas de uma reunião têm outro tipo de erro. Se todos ouviram a diretora dizer "isso é urgente", dez pessoas vão errar juntas para cima. Pesar dez vezes não ajuda quando a mão de alguém está no prato.

**O que esconde.** Um erro que atinge as duas frutas do mesmo jeito não atrapalha a comparação. Se a balança marca tudo com 10% a mais, a maçã continua à frente da laranja. A parte "Leia linha por linha" mostra que a razão tem a mesma proteção, e onde ela falha. A cozinha também não conta o que está em jogo. Para fazer uma torta, tanto faz qual pesa mais. Antes de comprar uma balança melhor, pergunte o que muda na torta.

# preveja
## As mil rodadas eram um sorteio, e a conta completa dá outro placar
O teste de Íris usou mil sorteios. Há um jeito de fazer sem sorte. Cada nota tem três valores possíveis, e são seis notas. Isso dá $3^6 = 729$ combinações, todas com a mesma chance. Dá para listar todas.

```python rodar
from itertools import product

escala = [1, 2, 3, 5, 8, 13, 20]
notas = {"matrícula": (8, 3), "estacionar": (13, 5), "poda": (5, 5)}


def perto(nota):
    i = escala.index(nota)
    return escala[max(0, i - 1) : i + 2]


def contar():
    vence = dict.fromkeys([*notas, "empate"], 0)
    opcoes = [perto(n) for par in notas.values() for n in par]
    for a, b, c, d, e, f in product(*opcoes):
        razoes = [a / b, c / d, e / f]
        topo = max(razoes)
        if razoes.count(topo) > 1:
            vence["empate"] += 1
        else:
            vence[list(notas)[razoes.index(topo)]] += 1
    return vence


placar = contar()
total = sum(placar.values())
print("combinações:", total)
for nome, n in placar.items():
    print(f"{nome}: {n} ({n / total:.0%})")
```

Leia com calma, porque há uma surpresa. A matrícula vence sozinha em 312 combinações, e o estacionamento em **314**. Quem lidera a tabela por 2,67 a 2,60 perde a contagem por duas. E em 71 combinações, uma em cada dez, há empate exato no primeiro lugar.

De onde vieram, então, os 496 da planilha? A planilha precisava pôr alguém em primeiro também nos empates, e o usual é ficar com quem aparece antes na lista. Contando os empates assim, a matrícula fica com 377 das 729, ou 52%. Os 496 em mil estão dentro do que a sorte faz com esse valor. Uma decisão que ninguém tomou, a ordem das linhas na planilha, deu à matrícula a dianteira que ela não tinha.

**O critério de desempate fazia parte do resultado e não estava escrito.** Isso acontece em sistemas reais. Quando a lista vier de uma ferramenta, pergunte como ela ordena notas iguais: por data, por código, por ordem alfabética? Alguém está ganhando com isso, e provavelmente não sabe.

## Quase todos acham que uma diferença pequena ainda é uma diferença
O 2,67 parece maior do que o 2,60, e é, como número. A previsão errada está em supor que a ordem dos números é a ordem das coisas. Com quanto de diferença se pode contar?

Uma conta ajuda. Suponha que cada uma das quatro notas de dois pedidos erre por um fator: em dois terços das vezes, o valor verdadeiro está entre a nota dividida por $k$ e a nota multiplicada por $k$. Suponha também que os erros sejam independentes. A chance de o segundo colocado ser, na verdade, o melhor depende só de $k$ e de quantas vezes a primeira razão é maior do que a segunda.

| Primeira razão ÷ segunda | erro de 10% | erro de 25% | erro de 50% | erro de 2 vezes |
|---|---|---|---|---|
| 1,03 | 44% | 47% | 49% | 49% |
| 1,2 | 17% | 34% | 41% | 45% |
| 1,5 | 2% | 18% | 31% | 39% |
| 2 | menos de 1% | 6% | 20% | 31% |
| 3 | menos de 1% | 1% | 9% | 21% |
| 5 | menos de 1% | menos de 1% | 2% | 12% |

A primeira linha é a da matrícula e do estacionamento. Com qualquer erro realista, é cara ou coroa. A última coluna é a mais útil. Se a perda por semana pode estar errada pelo dobro, o que não é raro em produto novo, uma razão **três vezes** maior ainda perde em uma de cada cinco vezes.

Virando a tabela: para ter 90% de confiança na ordem de dois pedidos, a razão da frente precisa ser 1,3 vez a de trás com erro de 10%; 1,8 vez com 25%; 2,8 vezes com 50%; 5,9 vezes com erro de duas vezes. Guarde os números do meio. Eles substituem com vantagem os 20% da primeira passada, que eram uma escolha da aula.

::: limite O que a tabela supõe
Erros independentes, de mesmo tamanho nas quatro notas e simétricos na proporção. O desvio da diferença entre os logaritmos das razões é $2\ln k$, e a chance sai da curva normal. Se as mesmas pessoas erram todos os tamanhos para menos, a confiança verdadeira é maior do que a da tabela, pelo motivo que a próxima parte explica. Se alguém inflou uma nota de propósito, a tabela não serve.
:::

## Quanto maior a lista, menos vale o primeiro lugar
Outra previsão falha: que uma lista maior dá um vencedor mais convincente, porque ele bateu mais gente. Acontece o contrário. Cada concorrente a mais é uma chance a mais de alguém ter tido sorte.

Suponha itens que diferem de verdade, com cada razão 1,2 vez a seguinte. Some o mesmo erro da tabela anterior. Com que frequência o melhor de verdade aparece em primeiro? Fizemos 60 mil sorteios para cada caso.

| Itens na lista | erro de 25% | erro de 50% |
|---|---|---|
| 2 | 66% | 59% |
| 3 | 58% | 47% |
| 5 | 55% | 40% |
| 10 | 55% | 38% |

A queda para a partir de cinco itens, porque os que estão muito atrás já não têm chance de saltar para a frente. Se os itens estivessem colados, sem diferença nenhuma, a chance seria de uma em $n$: 10% com dez itens. A sua lista está em algum lugar entre as duas situações.

A leitura muda o que se diz no fim da reunião. "O item X é a nossa prioridade número um" é uma frase que, com erro de 50% e cinco itens parecidos com os da tabela, está errada em seis de cada dez vezes. "O item X está entre os nossos melhores" é quase sempre verdadeira, e serve igual para começar a trabalhar.

Há uma consequência para quem comemora ou lamenta. O primeiro lugar costuma ser ocupado por alguém bom **e** com o erro a favor. Quando a perda evitada for medida, a tendência é que ela decepcione um pouco. O fenômeno tem conta própria em [aula:vpl]. Aqui interessa a versão para a ordem: não refaça a fila inteira por causa da decepção do primeiro, porque o segundo também teria decepcionado.

## Comparar parece mais seguro do que medir, e tem os seus truques
A defesa habitual das notas relativas é que as pessoas comparam melhor do que medem. Magne Jørgensen testou comparações de esforço em software e encontrou problemas próprios delas: as tarefas tendem a ser julgadas mais parecidas do que são, a semelhança muda conforme a **direção** da comparação, e perguntar pela diferença dá resultado distinto de perguntar pela proporção [@jorgensen2013]. Lemos o resumo do artigo.

Junte isso à nossa tabela. Se as pessoas aproximam o que é diferente, os tamanhos ficam espremidos no meio da escala. O pedido enorme parece só grande, o minúsculo parece só pequeno, e as razões saem mais próximas do que deveriam. Aparecem empates falsos entre coisas que não estão empatadas.

A correção custa pouco: em vez de "quanto este é maior do que aquele?", pergunte nas duas direções, em momentos diferentes. "B é quantas vezes A?" e, dez minutos depois, "A é que fração de B?". Se as respostas não se encaixam, você acabou de medir o seu $k$.

# rodar
## Guarde os votos: o consenso apaga a informação que você procura
O teste de um degrau supõe um erro igual para todas as notas. A equipe da prefeitura tinha coisa melhor e jogou fora. Dalva contou: "metade dizia 3, metade dizia 5". A ata registrou 3. O desacordo, que era a melhor medida do ruído, sumiu na hora em que virou consenso.

A mudança cabe em uma linha: **cada pessoa anota a sua nota antes de ouvir as outras, e todas as notas vão para a planilha.** O número combinado continua existindo. Ao lado dele ficam os votos.

Com os votos, dá para fazer a pergunta de Íris sem inventar o tamanho do erro: *se outras cinco pessoas parecidas com estas estivessem na sala, quem ficaria em primeiro?* O programa abaixo responde. Ele monta todos os grupos de cinco que se podem formar repetindo pessoas do grupo original e calcula o vencedor em cada um. A técnica se chama **bootstrap**, e aqui não há sorteio, porque com cinco votos dá para contar todos os casos. Os votos são inventados.

```python rodar
from itertools import combinations_with_replacement
from math import exp, factorial, log, prod

atraso = {"matrícula": [5, 8, 8, 8, 13], "estacionar": [8, 13, 13, 20, 8], "poda": [5, 5, 8, 5, 3]}
tamanho = {"matrícula": [3, 3, 5, 3, 5], "estacionar": [5, 5, 3, 8, 5], "poda": [5, 5, 5, 3, 8]}


def razao(pedido, grupo):
    # média geométrica dos votos de quem está no grupo
    soma = sum(log(atraso[pedido][i] / tamanho[pedido][i]) for i in grupo)
    return exp(soma / len(grupo))


def contar():
    vence = dict.fromkeys(atraso, 0)
    total = 0
    # grupos de 5, com repetição, sorteados das mesmas 5 pessoas
    for grupo in combinations_with_replacement(range(5), 5):
        vezes = factorial(5) // prod(factorial(grupo.count(i)) for i in range(5))
        melhor = max(atraso, key=lambda p: razao(p, grupo))
        vence[melhor] += vezes
        total += vezes
    return vence, total


for pedido in atraso:
    print(pedido, round(razao(pedido, range(5)), 2))
vence, total = contar()
for pedido, n in vence.items():
    print(f"{pedido}: primeiro em {n / total:.0%} dos grupos")
```

O resultado conta uma história diferente da primeira. A poda nunca vence, porque ninguém a pôs perto da frente. A disputa entre os dois primeiros continua aberta, 57 a 43. E repare: com estes votos, a média geométrica dá a frente ao **estacionamento**. A nota combinada na sala, 3 em vez de um valor entre 3 e 5, tinha posto a matrícula na liderança.

Dois avisos. Cinco votos são poucos, e os 57% são eles próprios imprecisos. E a conta só enxerga o desacordo entre **estas** pessoas. Se faltou alguém na sala, como quem atende o balcão da matrícula, nenhum programa sabe.

Este é o método de um estudo sobre dinheiro para pesquisa, que aparece na próxima parte. Lá, as consequências eram carreiras.

## Quanto custa errar a ordem: a conta que esvazia a discussão
Dalva e Nuno discutem sete centésimos. Suponha, por um instante, que as notas fossem quantidades de verdade: perdas por semana e semanas de trabalho. Qual seria o prejuízo de escolher a ordem errada?

A aula vizinha mostrou que trocar dois vizinhos muda o custo em $\lvert c_1 p_2 - c_2 p_1 \rvert$. Aqui:
$$ \lvert 8 \times 5 - 13 \times 3 \rvert = 1 $$
A fila inteira, na ordem matrícula, estacionamento, poda, custa $8 \times 3 + 13 \times 8 + 5 \times 13 = 193$. A outra ordem custa 194. **A discussão valia meio por cento.**

::: teorema Empate é barato
Se dois trabalhos vizinhos têm razões $r_1$ e $r_2$, trocar a ordem deles muda o custo em $p_1 p_2 \lvert r_1 - r_2 \rvert$. Quando as razões se aproximam, com durações fixas, o custo do erro vai a zero.
:::

::: demonstracao
Escreva $c_i = r_i p_i$ na diferença: $\lvert r_1 p_1 p_2 - r_2 p_2 p_1 \rvert = p_1 p_2 \lvert r_1 - r_2 \rvert$. Com $p_1$ e $p_2$ fixos, o valor é proporcional à distância entre as razões.
:::

Esta é a melhor notícia da aula. **A decisão mais difícil de acertar é a que menos custa errar.** Quando a tabela não separa dois pedidos, isso é também um sinal de que escolher qualquer um deles tende a custar pouco.

O teorema tem uma fresta, e é honesto mostrá-la. Ele fala das razões **verdadeiras**. A tabela mostra as estimadas. As razões estimadas podem empatar enquanto as verdadeiras estão longe. Se o atraso do estacionamento fosse 20, a ordem com a matrícula na frente custaria 249, e a outra, 229: um erro de 9%. A pergunta certa, então, é quanto se perde **em média**, considerando os erros possíveis.

As 729 combinações respondem. Imagine que cada uma fosse a verdade com a mesma chance:

| Plano | Custo médio |
|---|---|
| matrícula, estacionamento, poda, sempre | 222,0 |
| estacionamento, matrícula, poda, sempre | 222,7 |
| poda na frente, sempre | 294,9 ou mais |
| saber a verdade antes de escolher | 206,3 |

```svg alt="Barras de custo médio: saber a verdade 206,3; matrícula na frente 222,0; estacionamento na frente 222,7; poda na frente 294,9" legenda="Barra menor, fila mais barata. As duas verdes são quase iguais: aquela escolha vale pouco. A vermelha mostra um erro que vale evitar. Notas tratadas como quantidades, para ilustrar."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="20" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">Custo médio da fila, nas 729 combinações</text><text x="20" y="56" font-size="15" fill="#e6edf3" text-anchor="start">saber a verdade</text><rect x="20" y="62" width="210" height="18" rx="4" fill="#c084fc"/><text x="238.42600000000002" y="77" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">206,3</text><text x="20" y="108" font-size="15" fill="#e6edf3" text-anchor="start">matrícula na frente</text><rect x="20" y="114" width="226" height="18" rx="4" fill="#34d399"/><text x="254.44" y="129" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">222,0</text><text x="20" y="160" font-size="15" fill="#e6edf3" text-anchor="start">estacionamento na frente</text><rect x="20" y="166" width="227" height="18" rx="4" fill="#34d399"/><text x="255.154" y="181" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">222,7</text><text x="20" y="212" font-size="15" fill="#e6edf3" text-anchor="start">poda na frente</text><rect x="20" y="218" width="301" height="18" rx="4" fill="#fb8b8b"/><text x="328.798" y="233" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">294,9</text><text x="200" y="274" font-size="15" fill="#a9b7c6" text-anchor="middle">Entre as duas do meio, 0,3% de diferença.</text></svg>
```

Três leituras saem daí. Entre Dalva e Nuno, a diferença é de 0,7, ou 0,3%: ninguém deveria gastar a tarde com isso. Pôr a poda na frente custaria 33% a mais: **essa** parte da ordem merece defesa. E saber a verdade economizaria 15,7, ou 7%: é o teto do que vale a pena pagar por estimativas melhores.

O último número tem nome na teoria da decisão, valor da informação perfeita. Informação de verdade é imperfeita e vale menos. Se a fila custa 222 mil, a prefeitura não deveria gastar mais de 16 mil refinando as notas. E duas semanas de estudo com a equipe parada custariam $2 \times (8 + 13 + 5) = 52$. A terceira opção do "Decida", medir a perda por duas semanas, só compensa se alguém medir **enquanto** a equipe trabalha.

::: limite O que esta conta finge
Ela trata notas como quantidades, o que a primeira parte desta aula criticou. Serve para mostrar a ordem de grandeza e o raciocínio. Com perdas em reais, refaça e use o resultado.
:::

## Uma régua para dizer se a ordem é boa: compare com o acaso
"A nossa fila custa 990 mil" não diz se ela é boa. Falta com o que comparar. Puck te Rietmole e Marc Uetz propõem uma régua entre dois extremos: a melhor ordem possível e a pior [@terietmole2023, p. 5]. O ponto do meio tem um significado bonito.

::: teorema O acaso fica exatamente no meio
Se a ordem for sorteada, com todas as filas igualmente prováveis, o custo médio é a média entre o da melhor e o da pior ordem.
:::

::: demonstracao
O custo de uma fila é a parte fixa $\sum c_j p_j$ mais, para cada par, $p_i c_j$ se $i$ vem antes de $j$, ou $p_j c_i$ no caso contrário. Na melhor ordem, cada par contribui com o menor dos dois valores. A pior é a melhor de trás para a frente, e nela cada par contribui com o maior. No sorteio, cada par sai em cada sentido com chance de metade, e contribui em média com a média dos dois. Some todos os pares.
:::

Confira com a Loja Girassol, de [aula:wsjf]. A melhor fila custa 950, a pior, 1.670, e a média das seis é 1.310, o meio exato. Na régua, zero é o ótimo e 100% é o pior:

| Fila | Custo | Posição na régua |
|---|---|---|
| Joana, pela razão | 950 | 0% |
| a exceção assinada por Edu | 990 | 6% |
| Edu, pela maior perda | 1.190 | 33% |
| sorteio, em média | 1.310 | 50% |
| a pior | 1.670 | 100% |

A régua põe ordem em uma conversa confusa. A regra de Edu era imperfeita, e **bem** melhor do que o acaso. A exceção que ele pediu quase não sai do lugar. E um método caro de priorização precisa mostrar que fica bem abaixo de 50%, porque um dado de seis faces chega lá de graça.

Os mesmos autores avisam que chegar lá não é automático. Se cada duração for conhecida por um único exemplo passado, existem casos em que ordenar por ela é arbitrariamente pior do que sortear. O problema aparece quando há um trabalho que quase sempre é curto e, raras vezes, é gigantesco [@terietmole2023, p. 3-4]. É a migração que "da outra vez levou dois dias".

## Pedidos-espelho: a equipe concorda consigo mesma?
Os votos medem o desacordo entre pessoas. Falta o desacordo de uma pessoa com ela mesma, em dias diferentes. Um truque de laboratório resolve: **repita, sem avisar o motivo, três pedidos que já foram pontuados no ciclo passado**, com a mesma descrição e outro lugar na lista.

Compare as duas notas. Se a maioria ficou igual ou mudou um degrau, o balanço de um degrau é uma boa imitação do ruído da equipe. Se houve saltos de dois ou três degraus, a ordem de qualquer reunião é, em parte, a ordem daquele dia.

Há três cuidados. Conte à equipe, depois, que os espelhos existiram e por quê; medir às escondidas estraga a confiança que o teste quer construir. Escolha pedidos cuja situação não mudou, porque uma nota diferente pode ser notícia, e não ruído. E mostre o resultado do grupo, e nunca o de uma pessoa.

Com três espelhos por ciclo, em quatro ciclos você tem doze pares de notas. É pouco para uma tese e suficiente para responder à pergunta de Íris com um número da casa, em vez de um número de aula.

## Um teste de vinte minutos para a sua lista
1. **Dominância (3 min).** Quais pedidos perdem de outro nas duas notas? Eles ficam atrás, sem discussão.
2. **Votos (5 min).** Onde a sala discordou em mais de um degrau? Marque.
3. **Balanço (5 min).** Mova um degrau só as notas marcadas. Que posições mudam?
4. **Preço (5 min).** Para os pares que mudaram, calcule $\lvert c_1 p_2 - c_2 p_1 \rvert$ e compare com o custo da fila.
5. **Decisão (2 min).** Preço baixo: escolha por outro motivo e siga. Preço alto: busque **a** nota que decide, e só ela.

O passo 3 mexe só no que esteve em dúvida. Balançar tudo, como fez Íris, é um teste mais duro e serve quando ninguém guardou os votos.

# linhas
## Erro que é de todos se cancela; erro que é de um decide
A cozinha deu uma pista: a balança que marca 10% a mais não troca a ordem das frutas. A razão tem a mesma proteção.

::: teorema O que não muda a ordem
Se todos os atrasos forem multiplicados pela mesma constante positiva, e todos os tamanhos por outra, a ordem das razões não muda.
:::

::: demonstracao
Com $c_j' = a\,c_j$ e $p_j' = b\,p_j$, a nova razão é $(a/b)\,r_j$. Todas são multiplicadas pelo mesmo número positivo, e a comparação entre duas quaisquer se mantém.
:::

Isso absolve muita estimativa ruim. A equipe que sempre estima metade do tempo real pode ordenar bem. A área de negócio que infla **todas** as perdas em 50% não atrapalha a fila. O que atrapalha é a diferença de tratamento: a área A infla, a B não; o time estima bem o que conhece e mal o que é novo.

| Erro | Exemplo | Efeito na ordem |
|---|---|---|
| fator comum | todos os tamanhos pela metade | nenhum |
| soma comum | todos os tamanhos com 2 semanas a menos | muda, contra os pequenos ou a favor deles |
| fator por área | só o comercial infla | favorece o comercial |
| ruído individual | cada nota erra para um lado | embaralha os próximos |

A segunda linha merece cuidado. Se cada trabalho carrega duas semanas de implantação que ninguém contou, a razão dos pequenos está mais inflada do que a dos grandes. Um trabalho "de 1" é na verdade de 3, o triplo. Um "de 10" é de 12.

O teorema também corrige a tabela da parte anterior. Erros que as pessoas cometem **juntas** se cancelam na comparação. O que importa é a parte do erro que varia de um pedido para outro. Para medi-la, olhe o histórico: divida o real pelo estimado em dez trabalhos. Se os dez deram perto de 2, o seu erro comum é grande e o seu $k$ é pequeno, e a ordem merece confiança.

## Uma garantia para o pior dia
Quanto a fila pode piorar por causa de estimativas erradas? Existe um teto, e a prova é curta.

::: teorema Teto do prejuízo
Suponha que, para todo trabalho, a perda estimada esteja entre $a$ e $b$ vezes a verdadeira. A fila ordenada pelas estimativas custa, em perda verdadeira, no máximo $b/a$ vezes a melhor fila. O mesmo vale para as durações, e os dois fatores se multiplicam.
:::

::: demonstracao
Escreva o custo de uma ordem como a soma, sobre os pares em que $i$ vem antes de $j$ ou é o próprio $j$, de $p_i\,c_j$. Chame de $K(\pi)$ o custo verdadeiro da ordem $\pi$ e de $\hat K(\pi)$ o custo com as estimativas. Se cada perda estimada está entre $a c_j$ e $b c_j$, então $a K(\pi) \le \hat K(\pi) \le b K(\pi)$ para toda ordem.

Seja $\hat\pi$ a melhor ordem pelas estimativas e $\pi^*$ a melhor de verdade. Então
$$ K(\hat\pi) \le \tfrac{1}{a}\hat K(\hat\pi) \le \tfrac{1}{a}\hat K(\pi^*) \le \tfrac{b}{a} K(\pi^*) $$
A passagem do meio usa que $\hat\pi$ é a melhor pelas estimativas. Com durações estimadas entre $a'$ e $b'$ vezes as verdadeiras, cada termo $p_i c_j$ ganha os dois fatores, e o teto é $(b/a)(b'/a')$.
:::

Com perdas que podem errar 25% para cada lado, entre $0{,}8$ e $1{,}25$ vezes a verdadeira, o teto é $1{,}56$. O caso típico fica muito abaixo, porque os erros raramente conspiram. O teto serve para outra coisa: ele depende da **razão** $b/a$, e não do tamanho do erro. Exagerar todas as perdas por 10 dá $b/a = 1$. É o teorema anterior, visto de outro lado.

A garantia vale para a fórmula aplicada a quantidades. Para notas ordinais, não há "vezes a verdadeira", e o teto não existe.

## Qual nota segura a ordem?
Balançar tudo junto dá um retrato e esconde a causa. Para saber onde gastar energia, balance uma nota por vez e pergunte: **quanto ela precisaria mudar, sozinha, para trocar o vencedor?**

A conta é direta. O primeiro perde o lugar quando a sua razão cai até a do outro. Se a vantagem é de $R$ vezes, qualquer uma das quatro notas, sozinha, inverte a ordem quando erra por um fator $R$ na direção certa.

| Par | Vantagem | O que inverteria | Dá para acreditar? |
|---|---|---|---|
| matrícula e estacionamento | 1,03 vez | qualquer nota errar 3% | sim, em qualquer uma das quatro |
| matrícula e poda | 2,67 vezes | o tamanho da matrícula ser 8 e não 3 | alguém disse 8? |
| estacionamento e poda | 2,6 vezes | o atraso do estacionamento ser 5 e não 13 | alguém disse 5? |

A última coluna transforma uma conta em conversa. Entre os votos inventados da parte anterior, ninguém deu 8 ao tamanho da matrícula nem 5 ao atraso do estacionamento. A poda pode ficar em último sem mais debate.

O método tem um ponto cego: ele muda uma nota por vez, e os erros gostam de companhia. Dois erros pequenos, de 1,6 vez cada, juntos passam de 2,5. Por isso os dois testes se completam. Um por vez diz **onde olhar**. Todos juntos diz **se preocupa**.

## Uma nota incerta deveria pesar menos do que uma nota firme
A tabela trata as razões como se todas tivessem a mesma qualidade. Quase nunca têm. A matrícula já aconteceu dez vezes, e a escola conta as filas. O aplicativo novo é uma aposta de quem voltou animada de um evento.

| Pedido | Razão estimada | Erro de cada nota | De onde veio |
|---|---|---|---|
| Matrícula | 2,67 | 1,25 vez | dez anos de registro |
| Aplicativo de bairro | 4,00 | 2 vezes | uma conversa |

Pela razão, o aplicativo ganha com folga. Antes de aceitar, faça uma pergunta sobre o passado: **quanto costumam valer os pedidos desta casa?** Suponha que a razão típica seja 1,5 e que os pedidos verdadeiros se espalhem por um fator de 2 em torno dela.

Uma estimativa firme deve ser levada quase ao pé da letra. Uma estimativa frouxa diz pouco, e o melhor palpite fica perto do típico. A estatística chama isso de **encolher para a média**, e a conta, com logaritmos, dá um peso entre 0 e 1 a cada estimativa:
$$ \text{peso} = \frac{T^2}{T^2 + S^2} $$
$T$ é o espalhamento verdadeiro dos pedidos, e $S$, o erro da estimativa, ambos em logaritmo. Para a matrícula, $T = \ln 2 = 0{,}69$ e $S = \sqrt{2}\,\ln 1{,}25 = 0{,}32$, e o peso é 0,83. A razão encolhida é $1{,}5 \times (2{,}67/1{,}5)^{0{,}83} = 2{,}4$. Para o aplicativo, $S = \sqrt{2}\,\ln 2 = 0{,}98$, o peso é 0,33, e a razão é $1{,}5 \times (4{,}00/1{,}5)^{0{,}33} = 2{,}1$.

A ordem se inverteu. O aplicativo não ficou pior. O que se sabe dele é que é pouco.

::: teorema Quando encolher muda a ordem
Se todas as estimativas têm o mesmo erro, encolher para a média não muda a ordem. A ordem só pode mudar entre itens com erros diferentes.
:::

::: demonstracao
Com o mesmo peso $h > 0$ para todos, o logaritmo encolhido é $m + h(x_j - m)$, em que $m$ é o logaritmo típico e $x_j$ o de cada item. É uma função crescente de $x_j$, e funções crescentes preservam a ordem. Com pesos diferentes, a função muda de item para item, e o exemplo acima mostra uma inversão.
:::

O método suíço para bolsas de pesquisa e o de Goldstein e Spiegelhalter para escolas usam esse tipo de modelo [@heyard2022, p. 3-5; @goldstein1996, p. 392]. Eles pedem estatística. Uma equipe pode ficar com a ideia: **escreva ao lado de cada razão se ela veio de registro ou de palpite, e exija mais vantagem do palpite.**

Há um risco ético nessa conta. Ela favorece quem já tem histórico. O bairro que nunca teve um aplicativo não tem registro para mostrar, e será sempre encolhido. A saída é a mesma que se usa com qualquer aposta: reservar uma parte da capacidade para descobrir, com testes pequenos que transformem palpite em registro.

## Somar três notas esconde pesos que ninguém escolheu
No SAFe, o atraso é a soma de três colunas: valor, tempo e risco [@mattis2021]. É comum pontuar uma coluna por vez e dar 1 ao menor item dela. O efeito dessa âncora aparece quando a lista muda.

Três pedidos do mesmo tamanho, com quantidades inventadas em duas colunas. A primeira tabela divide cada coluna pelo menor valor dela:

| Pedido | Valor | Tempo | Soma com X, Y e Z na lista |
|---|---|---|---|
| X | 8 | 2 | 8 + 1 = 9 |
| Y | 5 | 6 | 5 + 3 = 8 |
| Z | 1 | 2 | 1 + 1 = 2 |

X vence. Agora Z é cancelado. O menor valor da primeira coluna passa a ser 5, e ela é reescrita:

| Pedido | Valor ÷ 5 | Tempo ÷ 2 | Soma sem Z |
|---|---|---|---|
| X | 1,6 | 1 | 2,6 |
| Y | 1 | 3 | 4 |

Y vence. **Ninguém mudou de opinião sobre X nem sobre Y.** Saiu da lista um pedido que estava em último e que não disputava nada.

O motivo está no primeiro teorema desta parte. Multiplicar **uma** coluna de atraso inteira não muda a ordem. Multiplicar uma das parcelas de uma soma muda o peso dela. A âncora define quantos pontos vale "um valor", e a troca da âncora troca os pesos em silêncio. Pesos escolhidos de propósito são assunto de [aula:ponderar]. Estes foram escolhidos pelo menor item da lista.

A correção é fixar as âncoras fora da lista. O texto do SAFe sugere exemplos de referência para as notas 2, 8 e 20, tirados de trabalhos já feitos [@mattis2021]. Com referências fixas, a saída de Z não mexe em X e Y. A coluna única de perda em reais resolve de vez.

## Poucas notas, muitos empates disfarçados
A calculadora esconde quantos níveis existem de verdade. Compare três métodos comuns:

| Método | Combinações de notas | Resultados diferentes |
|---|---|---|
| razão com 7 níveis em cada nota | 49 | 39 |
| GUT, três notas de 1 a 5 multiplicadas | 125 | 30 |
| análise de falhas, três notas de 1 a 10 multiplicadas | 1.000 | 120 |

As duas primeiras linhas são contas nossas. A terceira está no estudo de Nada Shebl, Bryony Dean Franklin e Nick Barber sobre hospitais, que volta adiante. Eles lembram que resultados como 60, 72 e 120 podem vir, cada um, de 24 combinações diferentes, com significados diferentes para o risco [@shebl2012].

A segunda linha tem um caso brasileiro. Um subcomitê do Judiciário de Santa Catarina classificou 263 pedidos e indeferiu 74 [@rossa2019, p. 70]. Para o primeiro grau, sobraram 119 pedidos, a ordenar com a matriz GUT. Se todos receberam nota, 119 pedidos dividem 30 valores possíveis. Pelo princípio das gavetas, algum valor tem pelo menos quatro. A fila precisava de um critério de desempate antes de começar. A dissertação descreve a matriz e não diz qual foi.

A dissertação de Luís Augusto Vieira Ribeiro, na Universidade de Brasília, traz um empate com nome e preço. Doze demandas de tecnologia do Ministério Público Federal foram ordenadas por um método multicritério. "Serviços de TI" e "SAC" ficaram com exatamente a mesma pontuação, −0,0818. A primeira custava 50.843 reais e a segunda, 458.879 [@ribeiro2023, p. 52-53, 62]. A pontuação não separou o que o preço separa nove vezes. Na etapa seguinte, com limites de orçamento e equipe, a primeira entrou na carteira e a segunda não. O empate foi resolvido por uma informação que estava fora da nota, e foi bem resolvido.

## Faixas ajudam, e também têm bordas arbitrárias
A primeira passada trocou posições por faixas de 20%. É um avanço, e convém conhecer o defeito. Veja quatro razões inventadas: 2,67; 2,20; 1,80; 1,48. Cada uma está a uns 18% da anterior. Pela regra, a faixa 1 vai até 2,14 e fica com as duas primeiras. A faixa 2 fica com as outras.

A distância entre 2,20 e 1,80 é a mesma que entre as demais, e a borda caiu ali. Se o primeiro valor fosse 2,20, as faixas seriam outras. "Não consigo distinguir A de B, nem B de C" não permite concluir que A e C são iguais. **A indistinção não passa adiante.** Toda faixa corta uma corrente em algum elo.

```svg alt="Quatro pontos ligados em corrente, 1,48, 1,80, 2,20 e 2,67. A borda da faixa corta o elo entre 1,80 e 2,20" legenda="Cada razão fica a uns 18% da vizinha. A borda separa 2,20 de 1,80, que estão tão próximas quanto as demais. Números inventados."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="20" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">Cada elo tem o mesmo tamanho</text><rect x="237" y="66" width="151" height="90" rx="8" fill="#173a30"/><rect x="60" y="66" width="173" height="90" rx="8" fill="#1b2f4a"/><text x="287.15200000000004" y="58" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">faixa 1</text><text x="110" y="58" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">faixa 2</text><path d="M264 110H349" stroke="#a9b7c6" stroke-width="4"/><path d="M171 110H240" stroke="#a9b7c6" stroke-width="4"/><path d="M97 110H147" stroke="#a9b7c6" stroke-width="4"/><circle cx="361" cy="110" r="10" fill="#facc15"/><text x="361.04" y="142" font-size="15" fill="#e6edf3" text-anchor="middle">2,67</text><circle cx="252" cy="110" r="10" fill="#facc15"/><text x="260.00000000000006" y="142" font-size="15" fill="#e6edf3" text-anchor="middle">2,20</text><circle cx="159" cy="110" r="10" fill="#facc15"/><text x="159.20000000000002" y="142" font-size="15" fill="#e6edf3" text-anchor="middle">1,80</text><circle cx="85" cy="110" r="10" fill="#facc15"/><text x="84.96000000000001" y="142" font-size="15" fill="#e6edf3" text-anchor="middle">1,48</text><path d="M235 62V168" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><text x="237.15200000000004" y="188" font-size="15" fill="#fb8b8b" text-anchor="middle">a borda caiu aqui: 2,14</text><text x="200" y="218" font-size="15" fill="#e6edf3" text-anchor="middle">As pontas da corrente são bem diferentes.</text></svg>
```

Há três jeitos de conviver com isso.

- **Bordas com folga.** Quem está a menos de um degrau da borda é discutido dos dois lados.
- **Cortar onde há um vão.** Procure a maior queda entre vizinhos e corte ali. Se não há vão, não há faixas naturais, e isso é uma descoberta.
- **Perguntar só o que a decisão pede.** Se cabem dois itens no trimestre, a única borda que importa é entre o segundo e o terceiro. Quem está longe dela já foi decidido, para um lado ou para o outro.

A terceira opção é a melhor, e é a que as agências de pesquisa adotaram.

## Um intervalo para o posto, e não só para a nota
Uma nota com margem de erro é comum. Um **posto** com margem é raro, e é o que a reunião precisa ouvir: "a matrícula está entre o primeiro e o segundo lugar; a poda está em terceiro".

Goldstein e Spiegelhalter propuseram mostrar isso com simulação: gere muitas versões plausíveis dos valores, ordene cada uma e veja a faixa de lugares que cada item ocupa. Alertam que os postos são particularmente sensíveis ao acaso [@goldstein1996, p. 391]. Foi o que o programa dos votos fez.

Magne Mogstad e colegas deram ao problema um tratamento mais exigente. Eles separam três perguntas que uma tabela mistura [@mogstad2023, p. 3]:

| Pergunta | Tipo de resposta | Em uma lista de pedidos |
|---|---|---|
| Em que lugar está **este** item? | intervalo para um posto | a dona do pedido quer saber |
| Em que lugar estão **todos**? | intervalos que valem juntos, mais largos | alguém vai publicar a lista |
| Quem pode estar entre os **k primeiros**? | um conjunto de candidatos | cabem dois no trimestre |

Responder à segunda com o intervalo da primeira é um erro frequente. Com vinte itens e intervalos de 90% para cada um, é provável que um ou dois estejam fora do próprio intervalo. Na maioria das reuniões, a terceira pergunta é a que importa, e ela é a que se responde com mais honestidade: "estes três disputam as duas vagas; os outros não".

## Uma lista que diz o que sabe e o que não sabe
Este é um modelo para substituir a coluna "posição". Os dados são os do caso, com os votos inventados da parte anterior.

| Pedido | Razão | Lugares possíveis | De onde vêm as notas | O que decide |
|---|---|---|---|---|
| Matrícula | 2,2 | 1º ou 2º | registro de filas; cinco votos | a data de janeiro |
| Estacionamento | 2,4 | 1º ou 2º | estimativa da área; cinco votos | pode começar em fevereiro |
| Poda | 1,0 | 3º | estimativa da área; cinco votos | a própria nota |

Três detalhes fazem o trabalho. A razão tem uma casa decimal, porque a segunda não significa nada com estas notas. A coluna de lugares impede que alguém leia a ordem das linhas como veredito. E a última coluna separa os casos em que a nota decidiu dos casos em que uma pessoa decidiu. Quem quiser contestar sabe onde bater: na nota da poda ou na data da matrícula.

A lista fica mais longa do que um ranking e responde de antemão às perguntas que o ranking provoca. Se a sua ferramenta só aceita um número por pedido, use o número da faixa e ponha o motivo na descrição.

# quebre
## Seis em cada dez vencedores poderiam ter perdido
O teste de Íris foi feito em escala nacional, com dinheiro de verdade. Nicholas Graves, Adrian Barnett e Philip Clarke pegaram as notas de todos os projetos de pesquisa em saúde julgados na Austrália em 2009: 2.705 propostas, 45 comissões, de sete a treze pessoas em cada uma. A regra era a de sempre: tirar a média, ordenar, financiar de cima para baixo até o dinheiro acabar.

Eles refizeram o julgamento muitas vezes, sorteando de novo as notas dentro de cada comissão, com repetição. É o mesmo procedimento do programa dos votos. Depois contaram o destino de cada proposta [@graves2011].

| Destino ao variar a comissão | Propostas | Fração |
|---|---|---|
| financiada sempre | 255 | 9% |
| financiada às vezes | 788 | 29% |
| financiada nunca | 1.662 | 61% |

Das 620 que receberam dinheiro, **59% perderiam em alguma das comissões simuladas**. Na comissão mais instável, uma mesma proposta podia ir do quinto lugar ao último.

```svg alt="Barra dividida em três: 9% sempre financiadas, 29% às vezes, 61% nunca" legenda="A avaliação decide bem nas pontas. No bloco amarelo, o destino dependeu de quem estava na comissão. Dados de 2009, da Austrália."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="20" y="26" font-size="15" fill="#a9b7c6" text-anchor="start">2.705 propostas, com a comissão variando</text><rect x="20" y="44" width="31" height="58" rx="5" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="35.92" y="79" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">9%</text><rect x="54" y="44" width="102" height="58" rx="5" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="105.22" y="79" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">29%</text><rect x="159" y="44" width="218" height="58" rx="5" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="268.12" y="79" font-size="16" fill="#a9b7c6" text-anchor="middle" font-weight="700">61%</text><rect x="20" y="122" width="14" height="14" rx="3" fill="#34d399"/><text x="42" y="135" font-size="15" fill="#e6edf3" text-anchor="start">sempre financiada (255)</text><rect x="20" y="148" width="14" height="14" rx="3" fill="#facc15"/><text x="42" y="161" font-size="15" fill="#e6edf3" text-anchor="start">às vezes (788)</text><rect x="20" y="174" width="14" height="14" rx="3" fill="#a9b7c6"/><text x="42" y="187" font-size="15" fill="#e6edf3" text-anchor="start">nunca (1.662)</text><text x="20" y="212" font-size="15" fill="#facc15" text-anchor="start">a linha de corte passa pelo meio</text></svg>
```

Leia também o que sobrou de pé, porque é a metade esquecida do resultado. Sete em cada dez propostas tiveram destino certo, no topo ou no fundo. **O método separa bem as pontas e mal o meio.** Com a poda, na prefeitura, aconteceu igual. Uma tabela de prioridades é confiável onde você menos precisava dela, e frágil na linha de corte, que é onde a reunião acontece.

O estudo tem limites declarados pelas autorias. As notas de uma comissão não são independentes, porque duas pessoas costumam conduzir a discussão. Se todas foram influenciadas na mesma direção, a instabilidade verdadeira é maior do que a medida. E "poderia ter perdido" não quer dizer "não merecia". O estudo mede se a decisão se repete, e não se é boa.

Aumentar a comissão melhorava as coisas, e pouco. Passar de nove para onze pessoas custava cerca de 800 mil dólares australianos e decidia bem 43 propostas a mais. Compare com 48 milhões de custo total, 85% deles pagos por quem se candidata, em tempo de trabalho [@graves2011]. A proporção vale para qualquer empresa: o processo de escolher consome mais de quem pede do que de quem escolhe, e esse custo não aparece na planilha de ninguém.

## A Suíça aceitou o empate e pôs o nome dele: sorteio
O que fazer com o meio da lista? A agência suíça de ciência tomou a sério a frase "estão empatados". Rachel Heyard e colegas, da própria agência e de universidades, propuseram um método em três passos. Estime a posição de cada proposta com a sua incerteza. Trace a linha até onde o dinheiro alcança. As propostas cujo intervalo **cruza** a linha vão para um sorteio [@heyard2022, p. 6-7].

Em uma rodada de bolsas de 2020, as comissões chegaram a resultados diferentes. Em humanas, ciências sociais e biologia, os dados separavam bem, e não houve sorteio. Em medicina, cinco propostas passaram direto, cinco caíram, e duas saíram sorteadas entre quatro. Em exatas e engenharia, quatro passaram, dez caíram, e outras duas foram sorteadas entre quatro [@heyard2022, p. 9-10].

O desenho tem três lições para uma lista de pedidos.

**O sorteio é pequeno.** Só entra quem está em cima da linha. A maior parte da lista foi decidida pela avaliação.

**O tamanho dele foi uma escolha política.** As autorias usaram intervalos de 50% e dizem que a opção manteve pequeno o grupo sorteado [@heyard2022, p. 7]. Com 90%, muito mais gente iria para o sorteio. Não existe um número neutro, e elas escreveram qual foi o seu.

**Ele economiza conversa ruim.** O argumento é que longas discussões sobre propostas indistinguíveis aumentam o risco de viés [@heyard2022, p. 16]. Quando os méritos não separam, o que separa é a simpatia, o sotaque ou o cargo de quem defende.

Você sortearia a prioridade de uma empresa? Provavelmente não, e há razão para isso: na empresa costuma existir **outro** motivo, como a data de janeiro. O sorteio é o que resta quando não há mais nenhum. Vale imaginá-lo mesmo assim, como teste. Se a ideia de jogar uma moeda entre os dois primeiros provoca indignação, a pessoa indignada sabe algo que não está na nota. Peça a ela que diga.

## A lei brasileira já tem uma faixa de empate, com largura e saída
Quem acha que "empate até 10%" é invenção de professora pode abrir a Lei Complementar 123, de 2006. Nas licitações, ela define que há **empate** quando a proposta de uma microempresa ou empresa de pequeno porte é igual ou até 10% superior à mais bem classificada. No pregão, a faixa é de 5% [@lc123, art. 44].

O empate da lei não é estatístico. Preço é um número exato, e ninguém duvida de que 105 é maior do que 100. O legislador decidiu que, **para o objetivo de abrir espaço às pequenas**, uma diferença dessas não deve decidir. É uma faixa de política pública, e a lei diz isso ao criá-la como preferência.

Repare em como a regra continua, porque ela resolve o que muita reunião deixa no ar [@lc123, art. 45].

1. A pequena empresa mais bem colocada na faixa pode cobrir a melhor oferta. O empate dá uma **segunda chance**, e não a vitória.
2. Se ela não quiser, a chance passa à seguinte.
3. Se duas pequenas tiverem valores iguais na faixa, há **sorteio** para definir quem oferece primeiro.
4. Se ninguém cobrir, vale a proposta que tinha vencido.

A lei de licitações de 2021 traz outra lista para o empate comum, em ordem: disputa final, desempenho em contratos anteriores, ações de equidade entre homens e mulheres no trabalho e programa de integridade [@lei14133, art. 60]. E o Estatuto da Pessoa Idosa manda que o primeiro critério de desempate em concurso público seja a idade mais alta [@lei10741, art. 27].

Compare com a sua planilha. A lei escreve antes do jogo quatro coisas que as equipes improvisam depois: a **largura** da faixa, **quem** pode usá-la, a **ordem** dos critérios e o que acontece **se nada resolver**. A largura de 10% pode ser discutida. O que não se discute, no dia da abertura dos envelopes, é qual é a largura.

O paralelo tem limite. A licitação escolhe um contrato, com direitos em jogo, e uma fila interna escolhe uma ordem. Copie a estrutura, e não a formalidade. E, em um edital de verdade, fale com a área jurídica: as regras têm condições que este resumo não traz.

## Dois hospitais usaram três notas multiplicadas, e o problema mais comum nem estava na lista
Balançar notas testa o que foi escrito. Um caso inglês mostra o que o teste não alcança. A análise de modos de falha é a prima mais velha do WSJF: a equipe lista o que pode dar errado, dá três notas de 1 a 10, para gravidade, probabilidade e dificuldade de detectar, multiplica e ataca os maiores números.

Shebl, Franklin e Barber acompanharam duas equipes de grandes hospitais de ensino que aplicaram o método ao uso de dois antibióticos. Depois compararam o resultado com três anos de incidentes registrados. A comparação é modesta: só 22 incidentes serviam. Ainda assim, o que apareceu incomoda [@shebl2012].

- As notas de probabilidade tinham pouca relação com a frequência dos registros.
- As equipes davam gravidades bem mais altas do que as registradas depois dos incidentes.
- Nove dos 22 incidentes eram de tipos que as equipes não tinham listado. Sete deles eram **doses que não foram dadas**, o tipo mais comum no registro.

O terceiro achado é o que importa aqui. Nenhum teste de sensibilidade sobre as linhas da tabela revelaria a linha que falta. A estabilidade da ordem é uma propriedade da lista. Antes de balançar as notas, pergunte a quem está na ponta: "o que mais acontece aqui que ninguém pôs na planilha?".

Também é preciso ser justo com o método. Incidente registrado não é incidente ocorrido, e as duas medidas podem estar erradas. As autorias consideram a ferramenta útil para mapear o processo, e desaconselham depender só dela para priorizar.

## Quando o topo é sólido: o contraexemplo
Seria um erro sair desta aula achando que toda lista ordenada é ruído. Mogstad e colegas testaram duas listas famosas. Na avaliação internacional de estudantes de 2018, a conclusão sobre quais países desenvolvidos estão no topo e no fundo **resistiu** à incerteza. Poucos países poderiam estar entre os três primeiros ou os três últimos. Na lista dos lugares dos Estados Unidos em que crianças pobres mais sobem de renda, as conclusões resistiram para os 50 maiores e desmoronaram na lista nacional completa [@mogstad2023, p. 3].

No outro extremo, Diaa Al Mohamad, Jelle Goeman e Erik van Zwet compararam 61 hospitais holandeses pela mortalidade depois de uma cirurgia de aneurisma. Os intervalos de posto cobriram praticamente a lista inteira: por aquele indicador, os hospitais não se distinguem [@almohamad2018, p. 12-13].

O que separa os casos? Dois números: quanto os itens diferem **de verdade** e quanto a medida erra. Países diferem muito e têm milhares de provas cada um. Hospitais com resultados parecidos e poucas mortes não. Uma lista de pedidos em que as razões vão de 0,3 a 40 é do primeiro tipo, e a conta vale muito. Uma lista com tudo entre 1 e 3 é do segundo.

| Se a lista tem | Então |
|---|---|
| razões espalhadas por dez vezes ou mais | confie nas pontas e siga |
| um vão claro no meio | corte ali |
| tudo dentro de duas ou três vezes | a nota não escolhe; decida por outro critério |

## O último da lista também é uma pessoa
Goldstein e Spiegelhalter analisaram uma tabela que o estado de Nova York publicou com nomes de cirurgiões e cirurgiãs do coração, ordenados por mortalidade. Refizeram os intervalos de posto para dezessete deles. Nas contas mais favoráveis, dava para dizer de cinco se estavam na metade de cima ou na de baixo. Em um único ano, segundo outro estudo que citam, 46% tinham trocado de metade. Um médico que ficou em último, entre 87, disse a um jornal que gostaria de avisar o próximo azarado para não entrar em pânico [@goldstein1996, p. 402-403].

Pedidos têm donos, e uma lista publicada vira uma lista de pessoas. "A área da Dalva ficou em quinto" é o que se comenta no corredor. A mesma dupla mostra a outra consequência: depois da publicação, cresceu o registro de fatores de risco que melhoravam a posição, como insuficiência cardíaca, de 1,7% para 7,6% em dois anos [@goldstein1996, p. 403-405]. Parte pode ser registro melhor. Parte tem cara de quem aprendeu a regra.

Três cuidados saem daí, e são proposta da aula:

- **Publique faixas, e não posições**, quando a lista sair da sala.
- **Mostre o motivo do desempate** ao lado do nome.
- **Não some posições ao longo do ano.** "Três vezes em último" pode ser três vezes o mesmo ruído.

## O empate também pode ser arma
Até aqui o teste apareceu do lado da honestidade. Ele tem usos piores.

**Paralisar.** Quem não gosta do resultado pede mais uma rodada de sensibilidade, e depois outra. O teorema do empate barato é a resposta: se a ordem quase não importa, a demora importa mais.

**Escolher o balanço.** Com um degrau de erro, há empate. Com meio degrau, há vencedor. Quem define o tamanho do tremor **depois** de ver a ordem escolhe o resultado. Defina antes, pelo histórico ou pelos votos.

**Apagar quem ganhou.** "Está tudo empatado, então vamos pelo estratégico" devolve a decisão a quem manda, com um verniz de rigor. Em um empate verdadeiro, o critério que entra precisa ser dito em voz alta e valer para a próxima vez também.

**Esconder o erro comum.** Todos concordam, o balanço é pequeno, a ordem é firme e a sala inteira está errada. A concordância mede o grupo, e não o mundo.

A dissertação de Marcos Coitinho, na USP, descreve uma saída de linguagem. Em uma indústria de bens de capital, ele comparou um método multicritério tradicional com outro que registra a **ignorância** de quem julga. Com o segundo, a alternativa escolhida pôde ser entendida como a mais provável, e não como certamente a melhor [@coitinho2006]. Lemos o resumo. A frase cabe em qualquer ata: "a matrícula é a escolha mais provável, com o que sabemos hoje".

## Quando não fazer o teste
- **Tudo será feito em poucas semanas, em qualquer ordem.** O prejuízo máximo já é pequeno.
- **Um item domina os outros nas duas notas.** Não há o que balançar.
- **A decisão é por data, lei ou segurança.** A nota não participa.
- **As entradas são inventadas.** Testar a estabilidade de números sem origem dá aparência de ciência a um chute. Primeiro a origem, com [aula:wsjf].

# agora
## Exercícios, da tabela à demonstração

::: exercicio 1. Quem já está decidido?
Quatro pedidos, com notas de atraso e de tamanho: A (13, 3), B (8, 5), C (8, 8), D (20, 13). Sem calcular nenhuma razão, diga que pares estão decididos em qualquer rótulo. Que perguntas sobram para a reunião?
:::

::: solucao
A contra B: mais atraso e menos tamanho, A vence sempre. A contra C: idem. B contra C: mesmo atraso, menos tamanho, B vence sempre. D contra A: mais atraso e mais tamanho, em aberto. D contra B e D contra C: em aberto.

A ordem A, B, C está pronta. **A única pergunta da reunião é onde entra D.** Pelas razões da escala usada, 4,33, 1,60, 1,00 e 1,54, ele ficaria entre B e C, a seis centésimos de B. Em vez de discutir quatro pedidos, a sala discute um, e pode começar por A enquanto isso.
:::

::: exercicio 2. Conte um duelo na mão
Dois pedidos: A com atraso 8 e tamanho 2; B com atraso 5 e tamanho 3. Cada nota pode ficar igual, subir ou descer um degrau. Em quantas das 81 combinações A vence sozinho? O que isso diz da vantagem de 4,00 contra 1,67?
:::

::: solucao
A razão de A usa atraso em {5, 8, 13} e tamanho em {1, 2, 3}. A de B, atraso em {3, 5, 8} e tamanho em {2, 3, 5}. B só vence ou empata quando A está fraco e B forte.

O pior caso de A é $5/3 = 1{,}67$. As razões de B que alcançam isso são $3/2$ (não), $5/2$, $8/2$, $5/3$ e $8/3$, com $8/5 = 1{,}6$ fora. Assim, contra $5/3$, há 3 derrotas e 1 empate. Contra $5/2 = 2{,}5$: derrotas para 4 e para $8/3$; empate com $5/2$. Contra $8/3$: derrota para 4; empate com $8/3$. Contra $8/2 = 4$: empate com 4. As outras razões de A, 5, 8, 13, $13/2$ e $13/3$, vencem sempre.

São 6 derrotas e 4 empates, e A vence em **71 de 81**, ou 88%. Uma razão 2,4 vezes maior resistiu bem a um degrau. Compare com o quase cara ou coroa da matrícula e do estacionamento, em que cada lado vence 37 das 81.
:::

::: exercicio 3. A âncora que se mexe
Três pedidos do mesmo tamanho têm, em valor e em tempo, as quantidades P (12, 3), Q (6, 9) e R (2, 3). Cada coluna é dividida pelo seu menor valor, e as duas são somadas. Quem vence com os três na lista? E se R for retirado? Que regra você proporia?
:::

::: solucao
Com R, as âncoras são 2 e 3: P faz $6 + 1 = 7$; Q faz $3 + 3 = 6$; R faz 2. Vence P.

Sem R, a âncora do valor passa a 6: P faz $2 + 1 = 3$; Q faz $1 + 3 = 4$. Vence Q.

Uma regra que resiste: fixar a âncora em um exemplo que não muda com a lista, escolhido antes. Outra: abandonar as colunas e estimar uma única perda por semana. Uma que **não** resolve é "sempre manter R na lista". Ela congela a escolha de pesos sem que ninguém saiba que foi feita.
:::

::: exercicio 4. Quanto de vantagem é suficiente?
O histórico de uma equipe mostra que as durações erram por um fator de 1,25 em dois terços das vezes, e as perdas, por um fator de 1,5. Os erros são independentes. Que proporção entre duas razões dá 90% de confiança na ordem? Use 1,28 como o ponto da curva normal que deixa 10% de um lado.
:::

::: solucao
O logaritmo de cada razão tem variância $(\ln 1{,}25)^2 + (\ln 1{,}5)^2 = 0{,}0498 + 0{,}1644 = 0{,}2142$. A diferença entre duas tem o dobro, 0,4284, e desvio 0,6545. O limite é $e^{1{,}28 \times 0{,}6545} = e^{0{,}838} = 2{,}3$.

A primeira razão precisa ser 2,3 vezes a segunda. Repare de onde vem o problema: 77% da variância é das perdas. Melhorar as estimativas de duração até a perfeição baixaria o limite só para $e^{1{,}28 \times 0{,}5734} = 2{,}1$. Horas gastas em refinar tamanhos, com perdas chutadas, compram quase nada.
:::

::: exercicio 5. O preço de uma teimosia
As perdas e durações são de verdade: F perde 30 por semana e leva 5; G perde 42 e leva 6; H perde 8 e leva 4. A diretora quer F em primeiro. Quanto custa? Quanto custaria se quisesse H? O que você diria em cada caso?
:::

::: solucao
As razões são 6, 7 e 2. A melhor ordem é G, F, H: $42 \times 6 + 30 \times 11 + 8 \times 15 = 252 + 330 + 120 = 702$.

F, G, H custa $150 + 42 \times 11 + 120 = 732$: 30 a mais, ou 4%. H, G, F custa $32 + 42 \times 10 + 30 \times 15 = 32 + 420 + 450 = 902$: 200 a mais, ou 28%.

No primeiro caso: "cabe, custa 30, e registro o motivo". No segundo: "posso fazer, custa 200, e quero entender o que você está vendo". A pior ordem, H, F, G, custa $32 + 270 + 630 = 932$. Na régua entre 702 e 932, F na frente está em 13%, e H na frente, em 87%, bem pior do que um sorteio.
:::

::: exercicio 6. Prove a régua para as durações
Mostre que, se as perdas forem exatas e toda duração estimada estiver entre $a$ e $b$ vezes a verdadeira, a fila pelas estimativas custa no máximo $b/a$ vezes a ótima. Depois explique por que "todo mundo estima metade" não piora a fila.
:::

::: solucao
O custo de uma ordem é $\sum p_i c_j$ sobre os pares com $i$ antes de $j$ ou $i = j$. Trocar $p_i$ pela estimativa multiplica cada parcela por um número entre $a$ e $b$. Logo, o custo estimado de qualquer ordem está entre $a$ e $b$ vezes o verdadeiro, e a cadeia de desigualdades do texto se repete, palavra por palavra.

Se todos estimam metade, $a = b = 0{,}5$, e $b/a = 1$: a fila é ótima. O cronograma, esse sim, estará errado pelo dobro. **Uma equipe pode ordenar bem e prometer mal, com os mesmos números.** São duas perguntas, e a segunda está em [aula:estimativa].
:::

::: exercicio 7. Registro ou palpite?
A razão típica dos pedidos de uma cooperativa é 2, com espalhamento de um fator de 2. Três pedidos novos: U, razão 3, com notas que erram por 1,25; V, razão 5, com notas que erram por 2; W, razão 2,2, com notas que erram por 1,25. Encolha as razões e ordene. O que você faria com V?
:::

::: solucao
Os pesos são os do texto: 0,83 para U e W, 0,33 para V. As razões encolhidas são $2 \times 1{,}5^{0{,}83} = 2{,}8$ para U, $2 \times 2{,}5^{0{,}33} = 2{,}7$ para V e $2 \times 1{,}1^{0{,}83} = 2{,}2$ para W.

V caiu do primeiro lugar para um empate com U. A razão de 5 não foi desmentida. Ela foi descontada, por ter pouco apoio. O próximo passo é barato: se um teste curto confirmar a razão de 5 com notas que erram por 1,25, a encolhida sobe para $2 \times 2{,}5^{0{,}83} = 4{,}3$, e V passa na frente com folga. Se o teste trouxer 2, V vai para o fim. **É no item promissor e incerto que uma semana de investigação rende mais**, e não no item que já se conhece bem.
:::

## Um caso de qualificação: o edital de cultura de Pedra Clara
::: exercicio 8. Doze projetos, dinheiro para cinco
A cidade de Pedra Clara é fictícia, e os números foram inventados. Uma comissão de cinco pessoas avaliou doze projetos culturais. Cada pessoa deu uma nota de impacto e uma de custo, de 1 a 5, e a planilha dividiu a média de uma pela média da outra. O resultado, do primeiro ao décimo segundo:

2,90; 2,75; 2,10; 1,95; **1,90**; 1,88; 1,85; 1,80; 1,30; 1,20; 0,90; 0,70.

Há dinheiro para cinco. Os fatos que apareceram depois:

- Os votos individuais foram guardados. Refazendo a comissão com repetição, os dois primeiros ficam entre os cinco em 97% dos grupos; o terceiro ao oitavo, entre 35% e 65%; os quatro últimos, em menos de 5%.
- O sexto colocado é um coletivo da periferia que nunca recebeu verba. O quinto é um festival que recebe há nove anos.
- Uma avaliadora é prima do organizador do quarto. Ela deu a ele nota máxima.
- O edital publicado diz: "serão contemplados os cinco projetos de maior pontuação".
- O jornal da cidade já pediu a lista completa, com posições.

A secretária pede a sua recomendação em uma página, para amanhã. Diga quem recebe, o que muda no próximo edital e o que se publica.
:::

::: solucao Uma resposta defensável, comentada
**O que os dados dizem.** Dois projetos venceram. Quatro perderam. Seis disputam três vagas, e a comissão não os separou: de 2,10 a 1,80 há 14% de distância, e os votos mostram trocas frequentes. A diferença de 0,02 entre o quinto e o sexto não é informação.

**A avaliadora.** Antes de qualquer estatística, a nota dela para o quarto sai, e a de todas as pessoas para os outros fica. É conflito de interesse, e não ruído. Se a regra da cidade exigir, a avaliação dela sai inteira. A posição do quarto é recalculada com quatro votos, e o caso é registrado. Quem decide sobre a validade é a área jurídica.

**A regra publicada.** Este é o ponto mais duro. O edital prometeu os cinco de maior pontuação. Mudar o critério depois de ver os nomes é pior do que uma regra ruim: ninguém mais confiaria no próximo. A recomendação é cumprir o edital com as notas corrigidas. **Um empate estatístico não autoriza a trocar a regra que as pessoas aceitaram ao se inscrever.**

**E o coletivo?** O argumento a favor dele é forte e estava fora do edital. As saídas legítimas são buscar verba suplementar para os que ficaram na zona de disputa ou criar, no próximo edital, uma cota ou um critério de primeira participação, publicado antes. Pô-lo no lugar do quinto agora, com a justificativa do empate, usaria a estatística como disfarce de uma escolha política, ainda que boa.

**O próximo edital.** Três mudanças: guardar os votos como norma; prever uma zona de disputa, com o tamanho definido antes; e dizer como se desempata, por primeira participação, por região ou por sorteio público. A comissão declara conflitos antes de ver as propostas.

**O que publicar.** Três grupos em ordem alfabética, com a explicação da zona de disputa, os cinco contemplados e o critério usado. Se a lei local der acesso às notas, elas são entregues, com a mesma explicação. Esconder a fragilidade do meio da lista seria o pior dos caminhos.

**Outra resposta que se sustenta.** Anular e refazer, se o conflito de interesse tiver alcançado a discussão de todos os projetos. Custa meses a doze grupos e pode ser a única saída limpa. Quem a defende precisa mostrar que o dano não ficou restrito a uma nota.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Leitura dos votos | "1,90 é maior que 1,88" | reconhece a zona de disputa | diz quem está fora dela, dos dois lados |
| Conflito | trata como ruído | retira a nota | separa viés de ruído e encaminha a quem decide |
| Regra | troca o critério em silêncio | cumpre o edital | explica por que cumprir custa e por que vale |
| Justiça | ignora o coletivo | defende o coletivo | propõe um caminho legítimo e prévio |
| Publicação | posições de 1 a 12 | faixas | faixas, critério e acesso às notas |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quanto da ordem de um backlog se repete quando outra equipe, com a mesma informação, dá as notas?

**Método.** Escolha 20 pedidos reais já descritos. Forme quatro grupos de quatro pessoas que conheçam o produto, por sorteio. Cada pessoa vota sozinha; depois, o grupo combina uma nota. Metade dos grupos usa a escala de degraus, e metade estima perda por semana e tempo ocupado.

**Dado.** Notas individuais, notas combinadas, minutos gastos e os cinco primeiros de cada grupo.

**Análise.** Quantos dos cinco primeiros são os mesmos entre grupos? Que parte da variação está entre pedidos, entre pessoas e entre grupos? O custo do desacordo, com as perdas estimadas em reais, em proporção ao custo da melhor fila.

**Ameaças à validade.** Grupos da mesma empresa dividem os mesmos enganos, e a concordância pode ser do ambiente. Vinte pedidos parecidos vão parecer ruído, e vinte muito diferentes vão parecer precisão: relate o espalhamento. E repetição não é acerto. Se possível, acompanhe três pedidos até a entrega.

**Cuidado.** Combine que nenhuma nota individual será mostrada a chefias. Quem sabe que será comparado passa a votar como o grupo, e o dado perde o que tinha de valioso.

# lembrar
## O que está firme e o que é aposta
**Firme.** Fora da dominância, notas ordinais não decidem quem vence. Um fator comum a todos os itens não muda a ordem. Com durações fixas, quanto mais próximas as razões, menos custa errar a ordem delas. O sorteio fica no meio exato entre a melhor e a pior fila.

**Bem apoiado.** Avaliações por comissão separam as pontas e se confundem no meio. Isso apareceu em milhares de propostas de pesquisa e em bolsas de outro país. Transportar para listas de pedidos de software é inferência desta aula.

**Aposta.** Que guardar votos e publicar faixas melhore as decisões de uma empresa. Faz sentido, e não encontramos, nesta busca, um estudo que o tenha medido.

## Problemas em aberto, e como investigar cada um
::: aberto Uma ordem que se arrependa pouco em qualquer cenário
Em vez da melhor ordem para o caso médio, procure a que **menos perde** no pior caso, quando cada duração está em um intervalo. O problema parece pequeno e é difícil: Maciej Drwal e Roman Rischke lembram que ele é computacionalmente difícil já com uma máquina e perdas iguais, e provam que piora com máquinas paralelas [@drwal2016, p. 1-2]. **O que falta saber na prática:** para listas de dez a vinte itens, a ordem pela razão das médias já é quase a mais segura? **Como investigar:** calcular as duas em listas reais e comparar os arrependimentos. **Ameaça:** os intervalos informados costumam ser estreitos demais.
:::

::: aberto Que erro de previsão importa?
Alexander Lindermayr e Nicole Megow criticam medir a qualidade de uma previsão pelo erro das durações. Uma previsão pode errar muito nas durações e acertar a ordem. Eles propõem prever a **ordem** e medir o erro pelo que ele custa na fila [@lindermayr2022, p. 2-3]. **O que falta:** testar com gente. **Como investigar:** pedir a metade de um grupo que estime durações e à outra metade que ordene direto, e comparar o custo das duas filas com as durações reais. **O que mudaria a prática:** se ordenar direto for tão bom, a planilha de estimativas perde uma das suas razões de existir.
:::

::: aberto O empate assumido protege contra viés?
A proposta suíça afirma que evitar discussões longas sobre propostas indistinguíveis pode reduzir viés e custo [@heyard2022, p. 16]. É um argumento, e o artigo não o mede. **Como investigar:** comparar, em rodadas com e sem zona de sorteio, o perfil de quem recebe entre as propostas de nota parecida. **Ameaça:** saber que haverá sorteio pode mudar as notas que as pessoas dão. **O que mudaria a conclusão:** perfis iguais nos dois casos.
:::

## O que faria esta aula mudar de ideia
**"Empate é barato."** A frase vale quando os dois serão feitos em seguida. Se só um cabe e o outro será abandonado, o que está em jogo é o valor inteiro de um deles, e o empate pode ser caríssimo. O caso do edital é assim. Pergunte primeiro se a decisão é de ordem ou de entrada.

**"Guarde os votos."** Se guardar votos fizer as pessoas votarem com medo, a medida estraga o que mede. Comece com votos sem nome e veja se o desacordo aumenta.

**"Notas não provam nada fora da dominância."** Se um estudo mostrasse que as notas de uma equipe acompanham perdas medidas em proporção, e não só em ordem, a divisão ganharia o direito que hoje toma emprestado.

## Leve isto para a segunda-feira
Quatro frases que cabem em uma reunião, com o que cada uma compra:

1. **"Antes de falar, cada um escreve a sua nota."** Compra a medida do ruído, de graça.
2. **"Se um degrau inverte, é empate."** Tira da mesa a discussão de centésimos.
3. **"Quanto custa se estivermos errados?"** Compara a demora com o risco.
4. **"Que critério fica escrito para a próxima vez?"** Transforma o desempate em regra, e não em favor.

E uma ata que Íris assinaria, com os números do caso:

| Campo | Texto |
|---|---|
| O que a nota separa | a poda fica depois das outras duas |
| O que a nota não separa | matrícula e estacionamento |
| Quanto custa errar entre as duas | menos de 1% do custo da fila, pelas notas de hoje |
| Decisão | matrícula primeiro |
| Motivo | as inscrições abrem em janeiro, e a data não muda |
| Quem decidiu | nome e cargo |
| O que faria reabrir | a obra do estacionamento ganhar data, ou a de janeiro mudar |

A quinta linha é a mais curta e a que mais trabalho deu. Ela não cita nenhum número, e é por isso que qualquer pessoa da cidade consegue discordar dela.
