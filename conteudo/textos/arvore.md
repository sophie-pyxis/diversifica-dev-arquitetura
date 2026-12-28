# ideia
## Duas árvores usam o mesmo desenho, e só uma delas é conta
A árvore de Marta multiplica: visitas, conclusão, valor. Quem confere refaz a receita até o último real. Agora imagine que alguém desenhe um galho novo embaixo de conclusão e escreva "satisfação". A linha é igual, a caixa é igual. O que mudou é que **ninguém consegue refazer a conta**. A satisfação talvez aumente a conclusão. Quanto, em que prazo e para quem, a linha não diz.

::: definicao Árvore de métricas, nesta aula
Um desenho que liga um resultado a medidas cada vez mais próximas de uma ação, em que cada ligação é de um tipo declarado. Na ligação de **conta**, as partes refazem o todo por definição. Na ligação de **hipótese**, espera-se que mexer em uma ponta mexa na outra, e isso precisa de prova.
:::

A definição é da aula. A maior parte dos problemas que vêm a seguir nasce de uma frase que não foi dita: "daqui para baixo, é palpite".

| Pergunta | Ligação de conta | Ligação de hipótese |
|---|---|---|
| Exemplo | Receita = compras × valor médio | Página mais rápida leva a mais compras |
| Pode falhar? | Só por erro de definição ou de dado | Pode ser falsa, fraca, lenta ou valer só para alguns |
| Como se confere | Multiplicando ou somando | Com teste, comparação ou história bem documentada |
| Tem atraso? | Não | Quase sempre |
| O que diz quando o topo cai | Em que parte caiu | O que talvez tenha causado |

## A árvore de contas nasceu em uma fábrica de explosivos
Em 1914, Donaldson Brown trabalhava na tesouraria da DuPont, nos Estados Unidos. A empresa saía dos explosivos para tintas, plásticos e corantes, e a direção precisava comparar negócios que não se pareciam. Ele criou uma fórmula que juntava lucro, capital de giro e investimento em fábricas em uma medida só, o retorno sobre o investimento [@hagley2015roi]. Dale Flesher e Gary Previts, que estudaram a vida dele, datam a fórmula do mesmo ano e lembram que não foi a única contribuição: ele também criou um sistema em que as revendas de carros mandavam números a cada dez dias, logo copiado pelo setor [@flesher2013].

O retorno é lucro dividido por investimento. Multiplique e divida pelas vendas, e ele se abre em dois galhos: quanto sobra de cada venda e quantas vendas cada real investido gera. Uma loja de bairro e uma joalheria podem ter o mesmo retorno por caminhos opostos. É essa abertura que se costuma chamar de árvore DuPont.

A empresa levou a ideia a sério. Em 1919 montou uma sala só para os gráficos, perto da diretoria. Cada negócio tinha os seus, com vendas, despesas, lucro, ativos e retorno do ano e dos dez anos anteriores. Por volta de 1950 havia 350 quadros, que corriam em trilhos até a frente das pessoas. A sala funcionou até o começo dos anos 1970 [@hagley2015sala]. A história é contada pelo museu e biblioteca que guarda os arquivos da companhia, e por um antigo funcionário dela: confie nas datas e desconfie do tom.

O que ficou desse começo é uma qualidade e um defeito. A qualidade: todos discutiam os mesmos números, com a mesma conta. O defeito: a sala mostrava dinheiro. O que as pessoas de cada fábrica podiam fazer na segunda-feira não estava na parede.

## A árvore de hipóteses veio depois e ainda está em julgamento
Nas décadas seguintes, a crítica às medidas só financeiras levou a painéis que misturavam satisfação, processo, aprendizado e lucro. O mais conhecido é o Balanced Scorecard, de Robert Kaplan e David Norton, em que os objetivos aparecem ligados por setas de causa e efeito em um mapa.

Hanne Nørreklit e colegas, da Dinamarca, da Escócia e da Noruega, atacam exatamente as setas. Para o grupo, o modelo traz marcas de mito mais que de ciência. A insistência em causa e efeito leva quem participa a desenhar setas em todas as direções, de modo arbitrário [@norreklit2012]. A crítica é dura e deixa uma pergunta justa: que diferença faz, na prática, se a seta for falsa?

Christopher Ittner e David Larcker respondem com um caso. A Xerox gastou milhões de dólares em pesquisas de satisfação, supondo que satisfação virava resultado financeiro. Uma análise posterior não achou a associação. A empresa trocou a medida por uma de lealdade, que se mostrou um bom sinal antecipado do resultado financeiro [@ittner2000]. A seta errada custou dinheiro e anos de atenção. E a seta certa era vizinha dela.

## Toda conta fecha, e isso não prova que a divisão é boa
Quando as partes refazem o todo, dá uma sensação de verdade. Cuidado: **qualquer** medida pode entrar em uma multiplicação que fecha.

::: teorema A identidade não escolhe o galho
Seja $Y$ um resultado e $X$ qualquer medida positiva. Então $Y = X \times (Y/X)$, sempre.
:::

::: demonstracao
Como $X \neq 0$, a divisão existe, e $X \times (Y/X) = Y$ pela definição de divisão. Nada foi suposto sobre a relação entre $X$ e $Y$.
:::

Marta pode escrever: receita = dias de chuva × receita por dia de chuva. A conta fecha todo mês. Pode até sair no gráfico que "a queda veio dos dias de chuva". Nenhuma ferramenta reclama.

A divisão de Marta é boa por razões que a álgebra não vê:

1. **As partes são de gente diferente.** Uma pessoa diferente pode agir sobre cada uma.
2. **As partes podem mudar em separado.** Ivo consegue dobrar as visitas sem encostar no caminho da compra. Isso é quase verdade, e o "quase" dará trabalho.
3. **Cada parte tem sentido sozinha.** "Receita por dia de chuva" não descreve nada que alguém faça.

Conferir a soma é o mínimo. A pergunta que escolhe o galho é: se esta parte cair, quem levanta da cadeira?

## A árvore também desenha quem responde por quê
Cada folha ganha uma equipe, e o desenho começa a parecer um organograma. Isso acontece sem que ninguém decida. Vale perguntar qual veio primeiro.

Quando a árvore copia o organograma, cada área recebe um galho para si, e as causas que passam entre as áreas ficam sem lugar. A pergunta "por que a conclusão caiu?" só pode ter como resposta algo que a área de Lia faça. Quando a árvore vem primeiro, ela pode mostrar uma folha importante sem dono, como a entrega da cooperativa. Isso incomoda, e é a parte mais útil do exercício.

A sala de gráficos da DuPont tinha um conjunto de quadros por negócio [@hagley2015sala]. Era uma escolha: facilitava cobrar cada negócio, e deixava invisível o que um negócio fazia pelo outro. Esta observação é leitura da aula, e não do museu.

Um cuidado simples ajuda. Desenhe a árvore com nomes de **medidas**. Só no fim, com outra cor, escreva quem age. Se uma folha tiver dois nomes, não force um só: combine quem chama a conversa.

## Explicar o passado e escolher o futuro são dois trabalhos
A mesma árvore é usada para duas perguntas, e elas pedem coisas diferentes do desenho.

**"De onde veio a queda?"** olha para trás. A ligação de conta dá conta dela, com dados dos dois meses e um acordo sobre a ordem. A resposta é um lugar.

**"Onde devemos mexer?"** olha para a frente. A resposta é uma ação, e ela depende de quanto a folha ainda pode andar, do custo e das ligações de hipótese. O lugar da queda pode ser um péssimo lugar para agir. Se a conclusão caiu porque uma loja maior abriu perto da feira com preços menores, talvez a melhor resposta esteja nas pessoas que já voltam, uma folha que não caiu nada.

Reuniões ruins fazem a segunda pergunta e respondem a primeira. O sinal é a frase "caiu ali, então vamos investir ali". Marta quase caiu no erro contrário: quis investir onde tinha subido. Nas duas situações faltou separar as perguntas em voz alta.

## Quatro parentes que resolvem outros problemas
| Nome | De que parte | O que liga | Quando usar no lugar da árvore |
|---|---|---|---|
| GQM+Strategies | Metas e estratégias | Meta, estratégia e medida em vários níveis | Quando a dúvida é qual meta serve a qual |
| Mapa estratégico | Objetivos | Setas de causa entre objetivos | Quando se quer contar a história da estratégia |
| Diagrama de direcionadores | Uma melhoria na saúde | Objetivo, fatores e mudanças a testar | Quando há um projeto de melhoria com começo e fim |
| Árvore de falhas | Um acidente | Eventos com "e" e "ou" | Quando o topo é um evento raro, e não uma medida |

O primeiro vem do trabalho de Victor Basili e colegas, citado na primeira passada: ele liga metas, estratégias e medidas de vários níveis e orienta a ação a partir do resultado [@basili2010]. Os outros três são pontos de comparação da aula, sem estudo próprio aqui.

## Onde parar de descer
A primeira passada disse: pare quando a folha tiver uma equipe capaz de agir. Duas condições completam a regra.

A folha precisa ser um **bom indicador** para quem está ali. Ela pode ser relevante para o topo e inútil para a equipe, por demorar ou balançar demais. Os critérios e a ficha estão em [aula:bomkpi], e a aula de agora não os repete.

E a folha precisa continuar **ligada ao topo**. A cada nível, o trabalho fica mais fácil de mexer e a ligação fica mais frágil. "Receita" ninguém move sozinho. "Botões azuis publicados" qualquer pessoa move, e não se sabe para quê. A boa folha fica no último ponto em que as duas coisas ainda são verdade.

# imagine
## A macieira ensina a descer e engana sobre a separação
**Onde acerta.** A fruta é o último lugar em que a ajuda funciona. Desce-se do que se vê até o que se consegue regar.

**Onde engana.** Os galhos de uma árvore de verdade quase não conversam. Os da receita conversam o tempo todo. Uma propaganda que atrai gente curiosa aumenta as visitas e diminui a conclusão. Um preço mais alto melhora o valor médio e espanta compras. Mexer em um galho balança os outros.

**O que esconde.** Pode ter faltado chuva na região inteira. Nesse caso todas as macieiras deram menos, e nenhuma rega do quintal explica. Antes de descer, olhe para o lado: o vizinho também caiu? A árvore só mostra o que está dentro da cerca. E esconde o tempo: a rega de hoje aparece na fruta meses depois. Quem espera a fruta amanhã conclui que regar não serve.

# preveja
## A primeira explicação culpa quem é grande
Marta chutou "menos gente". Outro chute comum é culpar a maior parte. Um grupo da Microsoft encontrou uma forma limpa de mostrar por que isso falha.

Ranjita Bhagwan e colegas criaram uma ferramenta para procurar a origem de quedas de receita em um sistema de anúncios. Eles contam um caso de brinquedo. Esperava-se receita de 100, e veio 50. Um centro de dados responde por 47 dos 50 perdidos: 94% da queda. Parece o culpado. Só que ele também respondia por 94% da receita esperada. Caiu pela metade, como tudo. Quando a mesma queda é dividida por tipo de aparelho, aparece outra coisa: os computadores quase não mudaram, e celular e tablet foram de 25 cada para 1 e 0 [@bhagwan2014, p. 4-5].

Os dois cortes explicam quase toda a perda. Só o segundo **surpreende**. O grupo usa essa ideia para escolher o corte: entre as divisões que explicam a queda, prefira aquela em que as proporções mudaram mais [@bhagwan2014, p. 5]. Em uma frase: a parte grande sempre perde muito; procure a parte que perdeu **mais do que a sua fatia**.

## Três previsões que costumam sair erradas
**"A folha que mais mudou é a causa."** A conclusão caiu 20% e as visitas subiram 15%. Os números dizem onde olhar. A parte **Veja acontecer** mostra um mês em que a conclusão cai exatamente assim sem que o site tenha piorado em nada.

**"Cada equipe responde pela sua folha."** Se Ivo traz gente que só queria olhar, a folha de Lia cai. O número está com ela; a decisão foi dele.

**"Se a folha subir, o topo sobe."** Vale para a ligação de conta, quando o resto fica parado. Na ligação de hipótese, a folha pode subir e o topo cair. A parte **Quebre de propósito** traz os nomes que a medicina e a tecnologia deram a isso.

## Um treino de um minuto
Antes de abrir qualquer árvore, escreva a sua explicação e a de alguém que discorda de você. Depois pergunte: **que número, na árvore, seria diferente se eu estiver certa?** Se não houver nenhum, a árvore não vai decidir entre vocês, e é melhor saber disso antes da reunião.

# rodar
## A culpa de cada folha depende da ordem em que você abre a conta
A receita caiu 9.600. Quanto veio de cada folha? Troque as visitas primeiro: $46.000 \times 5\% \times 60 = 138.000$, um ganho de 18.000. Depois troque a conclusão: perda de 27.600. Agora faça na ordem contrária. A conclusão leva embora 24.000, e as visitas devolvem 14.400. As duas histórias fecham em 9.600. Elas discordam sobre o tamanho do mérito de Ivo e da perda de Lia.

```svg alt="Retângulo de receita. Parte que ficou, 96.000; faixa de cima perdida, 24.000; faixa da direita ganha, 14.400; canto pontilhado, 3.600" legenda="Junho é 96.000 + 14.400. Na primeira ordem do texto, o canto entra no ganho das visitas e também na perda da conclusão: 18.000 e 27.600. Na segunda, em nenhuma das duas. A faixa da direita foi alargada para caber o texto."
<svg viewBox="0 0 400 356" font-family="system-ui"><rect width="400" height="356" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">A receita é uma área: largura × altura</text><rect x="64.0" y="94.0" width="216.0" height="152.0" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><rect x="64.0" y="56.0" width="216.0" height="36.0" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><rect x="282.0" y="94.0" width="84.0" height="152.0" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><rect x="282" y="56" width="84" height="36" rx="4" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="3 4"/><text x="172.0" y="80" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">perdeu 24.000</text><text x="172.0" y="184" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">ficou: 96.000</text><text x="324" y="176" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">+14.400</text><text x="324" y="80" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">−3.600</text><text x="56" y="62" font-size="15" fill="#a9b7c6" text-anchor="end">5%</text><text x="56" y="100" font-size="15" fill="#a9b7c6" text-anchor="end">4%</text><text x="280" y="266" font-size="15" fill="#a9b7c6" text-anchor="end">40.000</text><text x="366" y="266" font-size="15" fill="#a9b7c6" text-anchor="end">46.000</text><text x="200" y="294" font-size="15" fill="#e6edf3" text-anchor="middle">Visitas na largura, conclusão na altura.</text><text x="200" y="316" font-size="15" fill="#a9b7c6" text-anchor="middle">Maio: azul e vermelho. Junho: azul e verde.</text><text x="200" y="338" font-size="15" fill="#facc15" text-anchor="middle">O canto só existe porque as duas mudaram.</text></svg>
```

::: teorema A diferença entre as ordens é a interação
Seja $Y = x\,y\,c$, com $c$ fixo, e suponha que $x$ mude de $x_0$ para $x_1$ e $y$ de $y_0$ para $y_1$. O efeito atribuído a $x$ quando ele é trocado primeiro, menos o efeito atribuído a $x$ quando é trocado por último, é $-c\,(x_1-x_0)(y_1-y_0)$.
:::

::: demonstracao
Trocado primeiro, $x$ contribui com $c\,y_0 (x_1 - x_0)$. Trocado por último, com $c\,y_1 (x_1-x_0)$. A diferença é $c\,(x_1-x_0)(y_0 - y_1) = -c\,(x_1-x_0)(y_1-y_0)$.
:::

Na Quintal: $-60 \times 6.000 \times (-0{,}01) = 3.600$. É a diferença entre 18.000 e 14.400. Não é de ninguém. É a perda de conclusão nas visitas **a mais**, que só existe porque as duas coisas mudaram juntas.

Como repartir? Uma saída vem da teoria dos jogos: tire a média de todas as ordens. Richard Audoly e colegas explicam o método, ligado aos nomes de Shapley, Owen e Shorrocks. Quando o resultado não é uma soma, a contribuição de cada fator depende da ordem em que ele é retirado; a média das ordens tem duas virtudes, as partes somam o todo e a ordem deixa de importar [@audoly2025, p. 1-3]. O programa faz isso para as três folhas.

```python rodar
from itertools import permutations

maio = {"visitas": 40000, "conclusão": 0.05, "valor": 60}
junho = {"visitas": 46000, "conclusão": 0.04, "valor": 60}


def receita(m):
    return m["visitas"] * m["conclusão"] * m["valor"]


def repartir(antes, depois):
    ordens = list(permutations(antes))
    parte = {folha: 0 for folha in antes}
    for ordem in ordens:
        atual = dict(antes)
        for folha in ordem:
            base = receita(atual)
            atual[folha] = depois[folha]
            parte[folha] += receita(atual) - base
    return {f: round(v / len(ordens)) for f, v in parte.items()}


print("queda total:", round(receita(junho) - receita(maio)))
for folha, v in repartir(maio, junho).items():
    print(f"{folha}: {v:+}")
```

As visitas ficam com +16.200 e a conclusão com −25.800. Com duas folhas mudando, a média das ordens é a conta que se faria com o valor do meio do caminho: $6.000 \times 4{,}5\% \times 60 = 16.200$.

::: limite A média das ordens é um acordo, e não uma descoberta
O método reparte a interação ao meio porque trata as folhas por igual. Isso é uma escolha de justiça, e não um fato sobre a feira. Use-o para que duas pessoas cheguem ao mesmo número. Não o use para calcular o bônus de Lia.
:::

## O logaritmo reparte sem perguntar a ordem
Existe um segundo caminho, comum em estudos de energia. Multiplicações viram somas quando se toma o logaritmo. De maio para junho, as visitas foram multiplicadas por 1,15 e a conclusão por 0,80:

$$ \ln 0{,}92 = \ln 1{,}15 + \ln 0{,}80 \quad\Rightarrow\quad -0{,}083 = 0{,}140 - 0{,}223 $$

As parcelas somam exatamente, sem interação e sem ordem. Para voltar aos reais, multiplica-se cada parcela pela razão entre a queda em reais e a queda em logaritmo, $-9.600 / -0{,}0834 \approx 115.133$. As visitas ficam com +16.091 e a conclusão com −25.691. A média das ordens tinha dado +16.200 e −25.800.

Os dois métodos diferem em cerca de 100 reais e contam a mesma história. Quando as mudanças são grandes, a distância entre eles cresce. O estudo brasileiro que aparece adiante usa um parente deste método. A regra prática: escolha **um**, escreva qual, e não troque no meio do ano. Trocar de método muda a culpa de cada folha sem que nada tenha acontecido na feira.

## A mesma queda sem que nada tenha piorado
Lia abriu o histórico de mudanças e suspeitou do frete. Antes disso cabia uma pergunta: **quem são as 46.000 visitas?** Os números a seguir são inventados e combinam com todos os do caso.

| | Maio: visitas | Maio: conclusão | Junho: visitas | Junho: conclusão |
|---|---|---|---|---|
| Computador | 20.000 | 7% | 11.500 | 7% |
| Celular | 20.000 | 3% | 34.500 | 3% |
| Total | 40.000 | 5% | 46.000 | 4% |

```svg alt="Duas colunas de visitas. Em maio, 20 mil no computador e 20 mil no celular, média de 5%. Em junho, 11,5 mil e 34,5 mil, média de 4%. As taxas são 7% e 3% nos dois meses" legenda="A altura é o número de visitas. Dentro de cada cor, a conclusão é igual nos dois meses. A média desceu porque a parte tracejada cresceu."
<svg viewBox="0 0 400 336" font-family="system-ui"><rect width="400" height="336" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">As taxas ficam, e a média cai</text><rect x="96.0" y="182.0" width="74.0" height="80.0" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><rect x="96.0" y="100.0" width="74.0" height="80.0" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><text x="133" y="228.0" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">3%</text><text x="133" y="146.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">7%</text><text x="133" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">maio</text><text x="133" y="90" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">média 5%</text><rect x="246.0" y="124.0" width="74.0" height="138.0" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><rect x="246.0" y="76.0" width="74.0" height="46.0" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><text x="283" y="199.0" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">3%</text><text x="283" y="105.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">7%</text><text x="283" y="282" font-size="15" fill="#a9b7c6" text-anchor="middle">junho</text><text x="283" y="66.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">média 4%</text><rect x="70.0" y="304.0" width="20.0" height="15.0" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><text x="98" y="317" font-size="15" fill="#e6edf3" text-anchor="start">computador</text><rect x="220.0" y="304.0" width="20.0" height="15.0" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="248" y="317" font-size="15" fill="#e6edf3" text-anchor="start">celular</text></svg>
```

Em junho: $11.500 \times 7\% = 805$ e $34.500 \times 3\% = 1.035$. São 1.840 compras em 46.000 visitas, exatos 4%. A conclusão não caiu para ninguém. Mudou a **mistura**: chegou mais gente pelo celular, em que já se comprava menos.

A folha "conclusão" acusou o site, e o site não fez nada em junho. O frete pode ser inocente. O problema antigo, comprar pelo celular, é real e estava ali em maio.

Separar as duas coisas tem método e tem nome. Evelyn Kitagawa publicou em 1955 formas de repartir a diferença entre duas taxas em um pedaço que vem das taxas de cada grupo e outro que vem da composição. Dezoito anos depois, dois economistas chegaram à mesma decomposição por conta própria [@shwartz2023]. Com $p_i$ para a fatia de cada grupo e $t_i$ para a taxa dele, e a barra indicando a média entre os dois meses:

$$ \Delta T = \underbrace{\sum_i \bar{p}_i\,\Delta t_i}_{\text{as taxas mudaram}} + \underbrace{\sum_i \bar{t}_i\,\Delta p_i}_{\text{a mistura mudou}} $$

Na Quintal, $\Delta t_i = 0$ nos dois aparelhos. O primeiro pedaço é zero. No segundo, a fatia do celular foi de 50% para 75%: $0{,}03 \times 0{,}25 - 0{,}07 \times 0{,}25 = -0{,}01$. Todo o ponto perdido é mistura.

```python rodar
def separar(antes, depois):
    def fatia(m, g):
        return m[g][0] / sum(n for n, _ in m.values())

    taxas = mistura = 0
    for g in antes:
        p0, p1 = fatia(antes, g), fatia(depois, g)
        t0, t1 = antes[g][1], depois[g][1]
        taxas += (p0 + p1) / 2 * (t1 - t0)
        mistura += (t0 + t1) / 2 * (p1 - p0)
    return taxas * 100, mistura * 100


maio = {"computador": (20000, 0.07), "celular": (20000, 0.03)}
so_mistura = {"computador": (11500, 0.07), "celular": (34500, 0.03)}
so_taxa = {"computador": (23000, 0.056), "celular": (23000, 0.024)}
for nome, mes in [("junho A", so_mistura), ("junho B", so_taxa)]:
    t, m = separar(maio, mes)
    print(f"{nome}: taxas {t:+.1f} ponto, mistura {m:+.1f} ponto")
```

O junho A é o da tabela. O junho B também dá 46.000 visitas, 4% e 110.400 reais, e nele a compra piorou nos dois aparelhos. Os dois meses são idênticos na árvore de Marta. Um pede uma tela melhor no celular; o outro pede que se investigue o que mudou em 1º de junho. **A árvore de três folhas não distingue um do outro.** Isso não a torna inútil: mostra qual é a próxima pergunta. Quando a média se inverte por causa da mistura, o fenômeno tem nome e está em [aula:lermetrica].

## Outra árvore, com a mesma receita, aponta para outra pessoa
A divisão em visitas, conclusão e valor é uma entre muitas. Bete poderia propor: receita = pessoas que compraram × compras por pessoa × valor médio. Os números, inventados, também refazem o caso.

| | Maio | Junho | Mudança |
|---|---|---|---|
| Pessoas que compraram | 1.600 | 1.840 | +15% |
| Compras por pessoa no mês | 1,25 | 1,00 | −20% |
| Valor médio | 60 | 60 | 0% |
| Receita | 120.000 | 110.400 | −8% |

Aqui a conclusão nem aparece. A folha que caiu é a **volta**: em maio, uma parte das pessoas comprava duas vezes; em junho, ninguém repetiu. A suspeita sai da última tela e vai para a qualidade da cesta de maio, para o dia da entrega, para a falta de um lembrete.

As duas árvores estão certas. Nenhuma conta foi refeita errada. Cada uma ilumina o que tem nome nela e deixa o resto no escuro. Por isso a escolha do primeiro nível não é um detalhe técnico: ela decide quem será chamado à sala.

Diante de uma queda importante, abra o topo de **dois jeitos** antes de escolher o culpado. Se os dois apontam para lugares compatíveis, você ganhou confiança. Se apontam para lugares diferentes, ganhou a pergunta seguinte: as pessoas que deixaram de voltar são as mesmas que passaram a visitar sem comprar?

## Quanto mais cortes, mais culpados por acaso
Se três folhas não bastam, a tentação é cortar por aparelho, bairro, idade, dia da semana e cor do botão. Dois problemas crescem junto com os cortes.

O primeiro é o tamanho. Com 40.000 e 46.000 visitas, uma queda de um ponto na conclusão é cerca de sete vezes maior que o erro esperado do acaso: dá para confiar. Em um bairro com 2% das visitas, são 800 e 920. Ali, a conclusão pode variar cerca de dois pontos, para cima ou para baixo, sem que nada tenha mudado.

O segundo é a quantidade de perguntas. Suponha 20 cortes independentes em que **nada** aconteceu, cada um examinado com 5% de chance de alarme falso. A chance de pelo menos um acusar alguém é $1 - 0{,}95^{20} \approx 64\%$. Quem procura em vinte galhos acha um culpado na maior parte dos meses calmos.

Três hábitos reduzem o estrago. Decida os cortes **antes** de olhar. Exija mais evidência quando houver muitos: com 20 cortes, um limite de 0,25% em cada um mantém o alarme falso do conjunto perto de 5%. E confirme no mês seguinte o que apareceu neste, porque o acaso raramente aponta duas vezes para o mesmo bairro.

## Em uma multiplicação, todas as folhas valem o mesmo por ponto percentual
O desafio da primeira passada mostrou a conclusão rendendo três vezes o que as visitas renderiam. É tentador concluir que conclusão é a folha mais importante. Olhe de novo para as propostas: +5% nas visitas, +15% na conclusão, +2% no valor.

::: teorema Uma melhora de mesma proporção rende o mesmo em qualquer folha
Se $Y = x_1 x_2 \cdots x_k$ e só $x_i$ é multiplicado por $(1+g)$, então $Y$ é multiplicado por $(1+g)$, qualquer que seja $i$.
:::

::: demonstracao
O produto dos outros fatores não muda. Troque $x_i$ por $x_i(1+g)$ e ponha $(1+g)$ em evidência: $Y(1+g)$.
:::

As receitas extras do desafio são 5%, 15% e 2% de 110.400. A árvore não disse que conclusão importa mais. Disse que a equipe de Lia **prometeu** mais. Três perguntas decidem a prioridade, e nenhuma está no desenho: quanto cada folha ainda pode melhorar, quanto custa melhorar e que chance há de a promessa se cumprir. Comparar isso com método é assunto de [aula:rice] e [aula:ponderar].

Em árvores de **soma** a regra é outra. Dez por cento a mais na parte que é 80% do total rende oito vezes mais do que na que é 10%. Vale saber qual dos dois tipos você tem na frente.

# linhas
## A árvore da Quintal, com o tipo de cada linha escrito
Esta é a árvore de Marta depois da reunião, com um nível a mais. A coluna do meio é a novidade: ela diz o que se sabe sobre cada ligação. Tudo é fictício.

| Medida | Liga-se a | Tipo e prova | Quem age | Atraso |
|---|---|---|---|---|
| Receita do mês | (topo) | | Marta decide prioridades | |
| Visitas | Receita | Conta | Ivo | Nenhum |
| Conclusão, por aparelho | Receita | Conta | Lia | Nenhum |
| Valor médio | Receita | Conta | Bete | Nenhum |
| Frete visto antes do carrinho | Conclusão | Hipótese; nível C: coincidência de datas | Lia | Dias |
| Tempo até a página abrir no celular | Conclusão | Hipótese; nível D: palpite do time | Lia | Dias |
| Entregas no dia prometido | Visitas que voltam | Hipótese; nível D: palpite de Marta | A cooperativa de entregas | Meses |

Os níveis de prova são da aula, e servem para dizer em voz alta quanto se aposta:

- **A.** Um teste com sorteio, nesta feira, mostrou o efeito.
- **B.** Um teste em outro lugar parecido, ou uma comparação bem feita nesta feira.
- **C.** Mudou junto, e a ordem no tempo combina.
- **D.** Faz sentido para quem trabalha aqui.

Quase toda árvore real está cheia de letras C e D. Isso é normal e deixa de ser perigoso quando está escrito. A regra que a aula sugere: decisão barata e reversível pode partir de C ou D. Decisão cara, ou que mexe com o salário de alguém, pede B ou A.

```svg alt="Árvore com receita no topo, três folhas ligadas por linhas cheias e duas caixas embaixo de conclusão ligadas por linhas tracejadas com as letras C e D" legenda="Linha cheia: refaz o número de cima. Linha tracejada: alguém acredita que ajuda. Uma queda pode ser localizada nas cheias; só um teste sobe pelas tracejadas."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Duas espécies de linha na mesma árvore</text><path d="M200 82V98H68V114" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M200 82V98H200V114" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M200 82V98H332V114" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M200 150V190H110V222" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><circle cx="110" cy="190" r="13" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="110" y="195" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">C</text><path d="M200 150V190H290V222" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><circle cx="290" cy="190" r="13" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="290" y="195" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">D</text><rect x="140.0" y="46.0" width="120.0" height="36.0" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><text x="200.0" y="70" font-size="15" fill="#e6edf3" text-anchor="middle">receita</text><rect x="12.0" y="114.0" width="112.0" height="36.0" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><text x="68.0" y="138" font-size="15" fill="#e6edf3" text-anchor="middle">visitas</text><rect x="144.0" y="114.0" width="112.0" height="36.0" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><text x="200.0" y="138" font-size="15" fill="#e6edf3" text-anchor="middle">conclusão</text><rect x="276.0" y="114.0" width="112.0" height="36.0" rx="4" fill="#1c3352" stroke="#6aaeff" stroke-width="2"/><text x="332.0" y="138" font-size="15" fill="#e6edf3" text-anchor="middle">valor</text><rect x="36.0" y="222.0" width="148.0" height="36.0" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="110.0" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">frete no início</text><rect x="216.0" y="222.0" width="148.0" height="36.0" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="290.0" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">página rápida</text><path d="M20 292H56" stroke="#6aaeff" stroke-width="3"/><text x="64" y="297" font-size="15" fill="#e6edf3" text-anchor="start">é conta</text><path d="M190 292H226" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><text x="234" y="297" font-size="15" fill="#e6edf3" text-anchor="start">é hipótese</text><text x="200" y="320" font-size="15" fill="#a9b7c6" text-anchor="middle">A letra diz quanta prova existe: A, B, C ou D.</text></svg>
```

Repare na última linha da tabela. A entrega depende de uma cooperativa que não estava na reunião. A árvore a encontrou. O próximo convite é para ela.

## Duas horas para desenhar a primeira versão
Este roteiro serve para uma equipe de quatro a oito pessoas. Os tempos são da aula.

1. **Escreva o topo e o motivo (15 min).** Uma frase: "receita do mês, porque a feira precisa pagar as contas de agosto". Se alguém discordar do topo, essa é a reunião.
2. **Abra o primeiro nível só com conta (15 min).** Some ou multiplique até refazer o topo com os números do mês passado. Se não fechar, conserte antes de continuar.
3. **Peça a cada pessoa uma folha que ela move (20 min).** Em silêncio, em papel. Quem não achar nenhuma está dizendo algo importante sobre o desenho.
4. **Ligue as folhas ao primeiro nível com linhas tracejadas (20 min).** Cada linha ganha a letra da prova e o atraso esperado.
5. **Procure o que ficou de fora (15 min).** Quem depende disto e não está aqui? Que custo sobe quando esta folha sobe?
6. **Corte (15 min).** Fique com no máximo sete medidas. As outras vão para uma lista datada.
7. **Teste com uma queda antiga (15 min).** Pegue um mês ruim que vocês já entenderam. A árvore teria levado à causa certa?
8. **Marque a revisão (5 min).** Uma data, e a pessoa que vai perguntar se as folhas que subiram trouxeram o topo.

O passo 7 é o que mais ensina. Uma árvore que não explica um mês conhecido dificilmente explicará o próximo.

## O teste das partes, para além de cinco pessoas
A primeira passada mostrou galhos que se cruzam com cinco compradores. Aqui está a regra geral, que vale para pessoas, compras, chamados ou horas.

::: teorema A soma das partes é o todo quando cada item é contado uma vez
Seja $S$ um conjunto finito de itens e $A_1,\dots,A_k$ os grupos de um nível, todos dentro de $S$. Seja $c(s)$ o número de grupos em que o item $s$ aparece. Então $\sum_j |A_j| = \sum_{s \in S} c(s)$. Essa soma é igual a $|S|$ sempre que $c(s)=1$ para todo $s$.
:::

::: demonstracao
Conte os pares (item, grupo) em que o item pertence ao grupo. Por grupo, há $|A_j|$ pares, e o total é $\sum_j |A_j|$. Por item, há $c(s)$ pares, e o total é $\sum_s c(s)$. São os mesmos pares. Se todo $c(s)$ vale 1, o total é o número de itens.
:::

A volta não é verdadeira, e aí mora uma armadilha. A soma pode bater com o total **por acaso**: uma pessoa contada duas vezes e outra esquecida se cancelam. Em Ivo, a soma deu 8 para 5 pessoas, e o erro gritou. Se ele tivesse esquecido três compradores, o painel teria fechado com 5 e ninguém procuraria. Por isso a conferência pede duas perguntas, e não uma: a soma bate? E cada item aparece em um grupo só?

Para árvores com milhares de itens, a segunda pergunta é uma consulta simples: agrupe por item e veja se algum aparece zero ou duas vezes.

## Sete perguntas para ler uma queda, nesta ordem
A ordem importa: as primeiras são baratas e eliminam explicações que fariam as últimas perderem tempo.

1. **É real?** A medida foi calculada do mesmo jeito nos dois períodos? Entrou algum dado atrasado?
2. **É grande?** Compare com o balanço dos meses comuns. Se cabe nele, anote e siga a vida. Os detalhes estão em [aula:lermetrica].
3. **É só nosso?** O vizinho, o setor ou o mesmo mês do ano passado caíram também?
4. **Em que conta está?** Desça o primeiro nível, com uma ordem combinada ou com a média das ordens.
5. **É taxa ou mistura?** Separe por aparelho, origem ou tipo de cliente, em cortes escolhidos antes.
6. **O que mudou naquela data?** Uma lista de mudanças de sistema, preço, campanha e calendário vale ouro. Se ela não existe, comece hoje.
7. **Que teste separaria as hipóteses que sobraram?** Escolha o mais barato que ainda possa desmentir a sua preferida.

A Quintal chegou ao passo 6 em uma reunião, e pulou o 3 e o 5. Funcionou porque a feira é pequena e as pessoas se conhecem. Em uma empresa grande, pular o passo 5 costuma levar ao time errado.

## Medidas que não se deixam somar
Nem todo topo aceita ser aberto em partes. Três tipos aparecem muito em tecnologia e enganam quem monta a árvore.

**Percentis.** "Nove em cada dez páginas abrem em até tantos segundos" é uma ótima medida de experiência e uma péssima soma. Tome cem aberturas no computador, todas em 1 segundo, e cem no celular, metade em 1 e metade em 9 segundos. O tempo que cobre 90% é 1 no computador e 9 no celular. A média dos dois é 5. O valor do conjunto é **9**, porque um quarto de todas as aberturas leva 9 segundos. Para descer um nível, troque o percentil pela **fração de aberturas acima de um limite**. Frações se combinam com pesos, como a conclusão.

**Pessoas diferentes.** Quem visitou em maio não é a soma de quem visitou em cada semana: Rosa voltou quatro vezes. Some visitas, ou conte pessoas uma vez só no período inteiro. Misturar os dois cria visitantes que não existem.

**Razões de razões.** "Crescimento da conclusão" já é uma razão entre duas razões. Abrir esse topo por bairro não dá partes que somem. Abra a conclusão de cada mês e só depois compare.

O teste é o mesmo de sempre, aplicado antes de desenhar: com os números do mês passado, as partes refazem o topo? Se não refazem, troque o topo por um parente que se deixe somar e guarde o original para acompanhar de longe.

## Os galhos se puxam, e a multiplicação não avisa
O desafio da primeira passada supôs que mexer em uma folha deixava as outras quietas. Veja o que acontece com a proposta de Bete, subir o preço médio em 2%, quando quem compra reage.

Os economistas chamam de **elasticidade** a resposta percentual de uma coisa a 1% de mudança em outra. Suponha que, na Quintal, cada 1% a mais no preço derrube a conclusão em 1,5%. O número é inventado. Com preço 2% maior, a conclusão vai de 4% para $4\% \times 1{,}02^{-1{,}5} \approx 3{,}88\%$. A receita fica em $46.000 \times 3{,}883\% \times 61{,}20 \approx 109.313$. A proposta que prometia +2.208 entrega uma perda de cerca de 1.087.

A regra cabe em uma linha. Chame de $\varepsilon$ a resposta da conclusão ao preço, um número negativo. A receita varia, em primeira aproximação, $(1+\varepsilon)$ por cento para cada 1% de preço. Se $\varepsilon$ for mais negativo que −1, subir o preço diminui a receita. A árvore não contém $\varepsilon$. Ela é a informação que falta e que só o teste, ou o histórico de mudanças de preço, traz.

Consequência para o desenho: quando você sabe que duas folhas se puxam, trace uma linha pontilhada entre elas. O desenho deixa de ser uma árvore bonita e passa a ser uma rede honesta. Popularmente continua se chamando árvore.

## Um acordo entre folhas vizinhas
Se as folhas se puxam, cobrar cada uma sozinha cria um jogo conhecido: Ivo ganha trazendo curiosos, Lia ganha espantando quem não vai comprar, e a feira perde nas duas pontas. Um acordo curto evita parte disso. Este é o da Quintal, fictício:

- **O que Ivo promete a Lia:** avisar de cada campanha com três dias de antecedência, com o público e o aparelho mais provável.
- **O que Lia promete a Ivo:** mostrar a conclusão separada por origem da visita, toda segunda.
- **O que os dois olham juntos:** compras por real gasto em divulgação, uma medida que depende do trabalho dos dois.
- **O que fazem quando discordam:** comparam a mesma origem antes e depois, e só então chamam Marta.
- **O que não vale:** usar a folha do outro como explicação sem mostrar a separação por origem.

O terceiro item é o coração do acordo. Uma medida conjunta entre duas folhas dá um lugar para a interação, aqueles 3.600 que não eram de ninguém.

## O tempo de cada ligação precisa estar escrito
Na ligação de conta não há espera. Na de hipótese, o atraso decide se você vai acreditar nela ou desistir cedo demais.

Um caso medido: Rajiv Banker, Gordon Potter e Dhinu Srinivasan acompanharam uma rede de hotéis dos Estados Unidos que passou a usar, na avaliação da gerência, a intenção dos hóspedes de voltar e o nível de reclamações. Melhoras nessas medidas foram seguidas por aumento de receita e de lucro, com **seis meses** de atraso [@banker2005]. É uma rede só, e o próprio resumo diz que o teste se aplica diretamente a ela.

Pense em quem olhasse o painel no terceiro mês: satisfação subindo, lucro parado. A conclusão natural seria cortar o programa. Escreva o atraso esperado ao lado de cada seta e marque a data em que faria sentido julgá-la. Uma seta sem prazo nunca pode ser desmentida, e por isso não ensina nada.

## A folha pode substituir o topo? A condição que quase nunca vale
Como o topo demora, dá vontade de decidir pela folha. A medicina enfrenta isso há décadas. Um remédio baixa a pressão em semanas; saber se evita mortes leva anos. A pressão é um **desfecho substituto**: uma medida usada no lugar do que importa, que é como a pessoa se sente, funciona ou sobrevive [@ciani2023].

A condição clássica foi formulada por Prentice em 1989. Em palavras: uma vez conhecido o substituto, saber se houve ou não o tratamento não acrescenta nada sobre o desfecho final. Todo o efeito passa por ali. Um grupo do LinkedIn, que usa o conceito em testes com usuários, reconhece que na prática ela é muito restritiva e que o substituto perfeito é quase impossível de achar [@duan2021, p. 5].

Traduza para a Quintal. "Conclusão" substitui "o que sobra no fim do mês" se toda mudança que Lia fizer só afetar o resultado passando pela conclusão. O frete grátis da primeira passada viola a condição: ele leva a conclusão de volta a 5% **e** cria um custo de 10 reais por compra, por um caminho que não passa pela folha. A conclusão sobe, a receita sobe 27.600, e 23.000 vão embora por fora.

O teste de bolso é uma pergunta: **esta ação alcança o topo por algum caminho que a folha não vê?** Custo, cansaço da equipe, confiança de quem compra e devoluções são os caminhos mais esquecidos.

Quando a condição vale de perto, o ganho é grande. Susan Athey e colegas combinaram vários resultados de curto prazo de um programa de emprego na Califórnia. Com seis trimestres de dados, estimaram o efeito médio sobre o emprego em nove anos, e com erro-padrão 35% menor [@athey2024, p. 1]. O trabalho deles gasta boa parte do texto dizendo quando isso falha. É um bom modelo de comportamento para quem desenha árvores.

## Um galho de custo impede a vitória que dá prejuízo
O frete grátis pareceu bom porque a árvore media receita. Conserta-se trocando o topo por **o que sobra de cada compra**. Suponha que, dos 60 reais, 36 paguem quem produz e a embalagem. Sobram 24, de onde ainda sai o frete, quando a feira o paga.

| Escolha | Compras | Receita | Sobra |
|---|---|---|---|
| Como está, 4% | 1.840 | 110.400 | $1.840 \times 24 = 44.160$ |
| Frete no começo, 5% | 2.300 | 138.000 | $2.300 \times 24 = 55.200$ |
| Frete grátis, 5% | 2.300 | 138.000 | $2.300 \times 14 = 32.200$ |

Pela receita, as duas últimas linhas empatam. Pela sobra, o frete grátis deixa a feira **pior** do que não fazer nada. Para empatar com hoje, ele precisaria de $44.160/14 \approx 3.154$ compras, uma conclusão de quase 6,9%. A conta ignora compras repetidas no futuro, que poderiam justificar a promoção; se esse for o argumento, ele merece uma linha própria, com letra e prazo.

A primeira passada contou 4.600 a favor do frete grátis porque comparou receita com frete e deixou de fora o pagamento de quem produz as cestas a mais. Cada custo esquecido muda o vencedor. Acrescentar a subtração vale mais do que abrir a visita em doze tipos.

## O mesmo desenho em um serviço sem receita
Uma biblioteca de bairro, também fictícia, quer que mais crianças leiam. Dinheiro não é o topo. A equipe escolheu "crianças que levaram ao menos dois livros no mês".

O primeiro nível é conta: crianças que levaram dois ou mais = crianças que vieram × parte que levou algum × parte, entre essas, que voltou para outro. Em março foram 600, 50% e 40%: 120 crianças. O segundo nível é hipótese. Vir depende do horário, porque o ônibus da escola passa às 17h e a porta fecha às 17h30. Levar algum depende de achar um livro com personagens parecidos com elas. Voltar depende da multa.

O exercício mostrou duas coisas. A folha com mais espaço era a volta: de cada dez crianças que levavam um livro, seis não voltavam no mês. E a hipótese da multa podia ser testada de graça, suspendendo a cobrança por dois meses em uma das duas unidades. A escolha de **onde** suspender por sorteio transforma um palpite D em algo próximo de B.

Um cuidado próprio desse topo: ele não diz se as crianças leram. A equipe registrou isso na árvore, em uma caixa vazia com um ponto de interrogação. Caixa vazia e honesta vale mais que número inventado.

## A árvore em uma página, pronta para entregar
Quem recebe a árvore não esteve na reunião. Esta é a legenda que acompanha a da Quintal:

"**Para que serve:** decidir, no primeiro dia útil do mês, em que a feira vai mexer. **Topo:** sobra por mês, depois de pagar quem produz e o frete. **Linhas cheias** refazem o número de cima. **Linhas tracejadas** são apostas; a letra diz quanta prova temos. **O que ela não mostra:** quem tentou comprar e não conseguiu, e o cansaço da equipe de entregas. **Não trocamos por receita:** preço completo desde a primeira tela. **Última conferência com um mês conhecido:** maio. **Próxima revisão:** outubro, com Marta, Ivo, Lia, Bete e a cooperativa."

São oito frases, e a mais valiosa é a quinta. Uma árvore que declara o que não mostra envelhece melhor, porque a próxima pessoa sabe onde procurar.

## Do trabalho de arquitetura até o dinheiro, com a incerteza à mostra
A pergunta de entrevista da primeira passada pedia para ligar arquitetura à receita. Aqui está a conta inteira, com números inventados.

O time quer reescrever a parte que monta a página no celular. O tempo até abrir cairia de 5 para 2 segundos. A hipótese é que mais gente chegue ao fim da compra. Ninguém mediu isso na Quintal: nível D. Em vez de um número, escreva três.

| Cenário | Conclusão | Sobra a mais por mês |
|---|---|---|
| Não muda nada | 4,0% | 0 |
| Muda pouco | 4,2% | $46.000 \times 0{,}002 \times 24 = 2.208$ |
| Muda bastante | 4,6% | $46.000 \times 0{,}006 \times 24 = 6.624$ |

Se o trabalho custa 30 mil reais, ele se paga em menos de cinco meses no melhor cenário, em quase catorze no do meio e nunca no primeiro. A decisão agora tem uma pergunta certa: **quanto custa descobrir em que linha estamos?** Atrasar a página de propósito para uma parte pequena das visitas, por duas semanas, mostra quanto a lentidão afasta gente, e custa muito menos que reescrever. Trocar imagens pesadas por leves talvez já leve a 3 segundos.

A mesma folha tem um segundo galho que o dinheiro não mostra. Quem usa um celular antigo ou uma rede fraca é quem mais espera. Uma página leve também é uma porta aberta. Escreva isso na proposta como razão própria, sem fingir que cabe na conta.

Falar assim muda a conversa com quem decide. "Vai aumentar a receita em 15%" é uma promessa que a pessoa vai cobrar. "Pode valer de zero a 6.600 reais por mês, e por dois mil reais sabemos onde estamos" é um convite.

# quebre
## Caso 1: a empresa que testou a própria árvore e continuou acreditando
O que acontece quando alguém testa as setas? David Huelsbeck, Kenneth Merchant e Tatiana Sandino escolheram um caso favorável: uma empresa bem-sucedida, com um só produto, estratégia estável por muito tempo, direção estável e ações na bolsa. Se a árvore de causas funcionasse em algum lugar, seria ali. O teste deu apenas **apoio fraco** ao modelo da empresa. E a confiança da direção no modelo continuou alta [@huelsbeck2011].

Parece teimosia. As autorias oferecem outra leitura: uma pessoa que já tinha muitas razões para acreditar, e que recebe uma prova fraca, faz bem em mudar pouco de ideia [@huelsbeck2011]. As duas leituras são possíveis, e o resumo que lemos não permite escolher. O uso prático vem antes do teste: combinem **que resultado faria a direção tirar a seta**. Sem isso, qualquer resultado será compatível com continuar.

No Brasil, Ayane da Silva e Antônio Callado fizeram o exercício em uma distribuidora de combustíveis do Norte e Nordeste, com o mapa de 16 objetivos que a própria empresa usava. Compararam os pares ligados pelo mapa em 18 meses de dados. As correlações foram, na maioria, baixas ou moderadas, e alguns objetivos nem se mexeram no período [@silva2018, p. 7-10]. O texto conclui que a relação de causa e efeito era fraca ou moderada.

Aqui a aula discorda do vocabulário. Correlação baixa em 18 meses não prova que falta causa: o efeito pode demorar mais que o período, e nove a dezoito pontos quase não distinguem nada. E correlação alta também não provaria causa. O que o estudo mostra com firmeza é outra coisa, igualmente útil: **a empresa trabalhava com um mapa que os próprios dados não confirmavam.**

## Caso 2: três por cento que escondiam quarenta e seis
Mário Jorge de Mendonça e uma colega do Ipea decompuseram a quantidade de gás carbônico que a indústria brasileira emitia para cada unidade de produção, de 1970 a 1995. No total, quase nada: alta de 3% em 25 anos. Um painel com esse número diria "estável". Veja as partes, em multiplicadores [@mendonca2000, p. 17]:

| Parte | 1970 a 1995 | O que quer dizer |
|---|---|---|
| Energia usada por unidade de produção | × 1,46 | Muito menos eficiência |
| Fontes de energia | × 0,71 | Fontes que emitem menos |
| Tipos de indústria | × 0,96 | Leve mudança para setores menos emissores |
| Resto que o método não explica | × 1,04 | Sobra da conta |
| **Total** | **× 1,03** | |

```svg alt="Barras em torno de 1: energia usada 1,46; fontes 0,71; tipos de indústria 0,96; sobra 1,04; total 1,03" legenda="À direita da linha, a parte aumentou o gás emitido por unidade produzida; à esquerda, diminuiu. O total amarelo, multiplicação das outras, quase não aparece. Indústria brasileira, 1970 a 1995."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Vinte e cinco anos quase parados por fora</text><path d="M236 44V250" stroke="#94a3b8" stroke-width="2"/><text x="236" y="270" font-size="15" fill="#a9b7c6" text-anchor="middle">× 1 (nada mudou)</text><rect x="236.0" y="50.0" width="87.4" height="28.0" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="12" y="70" font-size="15" fill="#e6edf3" text-anchor="start">energia usada</text><text x="333.4" y="70" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">× 1,46</text><rect x="180.9" y="90.0" width="55.1" height="28.0" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="12" y="110" font-size="15" fill="#e6edf3" text-anchor="start">fontes de energia</text><text x="246" y="110" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">× 0,71</text><rect x="228.4" y="130.0" width="7.6" height="28.0" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="12" y="150" font-size="15" fill="#e6edf3" text-anchor="start">tipos de indústria</text><text x="246" y="150" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">× 0,96</text><rect x="236.0" y="170.0" width="7.6" height="28.0" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="12" y="190" font-size="15" fill="#e6edf3" text-anchor="start">sobra do método</text><text x="253.6" y="190" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">× 1,04</text><rect x="236.0" y="210.0" width="5.7" height="28.0" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="12" y="230" font-size="15" fill="#e6edf3" text-anchor="start">total</text><text x="251.70000000000002" y="230" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">× 1,03</text></svg>
```

Multiplique as quatro linhas: $1{,}46 \times 0{,}71 \times 0{,}96 \times 1{,}04 \approx 1{,}03$. Duas forças grandes e contrárias se cancelaram. O estudo liga a perda de eficiência a preços de energia fora da realidade e ao descuido com os processos; a melhora das fontes veio, em boa parte, da energia das águas [@mendonca2000, p. 14-15, 18].

::: limite Um número da tabela não confere
O estudo diz que a linha de 25 anos é o produto dos cinco períodos. Refizemos as contas. Quatro das cinco colunas batem. A dos tipos de indústria daria 0,92, e o publicado é 0,96. Usamos o valor publicado, com o qual a multiplicação das partes fecha. A diferença não muda a história das duas forças grandes.
:::

A lição é a contrária da que se costuma tirar de árvores. Elas não servem só quando o topo cai. **Um topo parado é o melhor momento para abrir a conta**, porque ninguém está procurando. E uma compensação acaba: no período de 1990 a 1995 as fontes pararam de melhorar, e o total subiu 15% [@mendonca2000, p. 17].

O mesmo quadro mostra um limite do método. Quando os autores aplicaram a conta a um período mais longo de uma vez, de 1980 a 1987, o resto sem explicação saltou para 1,27, maior que qualquer efeito encontrado, e eles próprios avisam que o resultado não merece confiança [@mendonca2000, p. 17-18]. Toda decomposição deveria mostrar a sobra. Se a ferramenta não mostra, pergunte onde ela foi parar.

## Caso 3: escolher onde agir pelo tamanho da diferença ou pelo tamanho da contribuição
Michael Shwartz e colegas usaram a decomposição de Kitagawa na rede de saúde de veteranos dos Estados Unidos, com cerca de 140 centros médicos. Queriam saber de onde vinham as esperas mais longas para consultas entre veteranos negros e hispânicos. Vinham de dentro dos centros, e não de essas pessoas frequentarem centros mais lentos [@shwartz2023].

Dois resultados interessam a quem desenha árvores.

**Um total pequeno pode esconder duas diferenças.** Em ortopedia, veteranos hispânicos esperavam só 0,23 dia a mais. Dentro dos centros, a diferença era de 0,57 dia. Ela era disfarçada por −0,34 dia, porque essas pessoas usavam mais os centros rápidos [@shwartz2023].

**Escolher pela maior diferença não é escolher pelo maior efeito.** Se a rede só pudesse agir em dez centros, a lista dos dez com maior **diferença** explicava 11% da desigualdade em ortopedia para veteranos negros. A lista dos dez com maior **contribuição**, que junta diferença e número de pessoas, explicava 21% e alcançava 31% dessas pessoas, contra 9% [@shwartz2023]. A pior unidade costuma ser pequena. Ela merece cuidado, e o cuidado com ela não move o total.

## Caso 4: a ferramenta acertou, e a eleição do papa não estava no organograma
A ferramenta de Bhagwan e colegas foi testada com 128 alertas de duas semanas e acertou em mais de 95% dos casos, segundo o próprio grupo [@bhagwan2014, p. 2]. O texto conta também o que não funcionou. No primeiro piloto, de dez dias, o sucesso foi parcial: anunciantes que mudam de orçamento toda hora viravam suspeitos por coincidência [@bhagwan2014, p. 10].

E há os casos sem dono. Durante a eleição de um papa, muita gente pesquisou palavras para as quais ninguém anuncia. Os anúncios por busca caíram, e a receita junto [@bhagwan2014, p. 1-2]. Nenhuma equipe podia consertar isso. Identificar a causa ainda valeu, porque liberou as pessoas para não procurar um defeito que não existia. Deixe na sua árvore uma folha chamada "fora do nosso alcance". Sem ela, toda queda precisa de um culpado.

O grupo também diz com clareza que a ferramenta reduz a área de busca, e que a causa final sai de investigação de gente [@bhagwan2014, p. 3]. É a frase de Lia, com centenas de milhões de cliques por dia: a árvore diz em qual porta bater.

## Caso 5: quando a folha sobe e o topo desce
Na tecnologia, é comum decidir por medidas de poucos dias enquanto a que interessa leva meses. Nilesh Tripuraneni e colegas, do Google, estudaram 307 testes de um sistema de recomendação para escolher a melhor medida substituta. Um achado muda o modo de pensar a árvore: **não existe a melhor folha em geral**. A escolha ótima depende do tamanho do teste. Com pouca gente, convém uma medida que balança pouco, mesmo menos alinhada ao topo; com muita, convém a mais alinhada [@tripuraneni2024, p. 1-2].

O grupo do LinkedIn mostra o risco complementar. Tratar o substituto como se fosse o topo ignora o erro da substituição e produz descobertas falsas demais [@duan2021, p. 1, 6].

E dá para perceber quando a folha está enganando? Zihao Chen comparou sete métodos em mais de 500 combinações simuladas e em dois conjuntos de dados reais. Encontrou uma faixa desconfortável, em que a violação já estraga a conclusão e ainda é pequena demais para ser detectada na maioria dos dados. A recomendação é ler o diagnóstico como aviso, e nunca como certificado [@chen2026, p. 1]. É uma prévia de 2026, publicada em repositório aberto.

Para a Quintal, a tradução é barata: a cada três meses, confira se as folhas que subiram vieram acompanhadas do topo. Não precisa de método sofisticado. Precisa de alguém com coragem de fazer a pergunta.

## Caso 6: a suspeita de Lia, diante do melhor teste que achamos
Lia desconfiou do frete que passou a aparecer só na última tela. Parece óbvio que esconder um custo afasta gente. Tom Blake e colegas testaram isso em agosto de 2015, com milhões de pessoas, em um grande site de revenda de ingressos. O site mostrava o preço completo desde a primeira tela. Metade das pessoas dos Estados Unidos, por sorteio, passou a ver as taxas só no fim [@blake2021, p. 620].

O resultado foi o contrário da intuição. Quem viu a taxa só no fim comprou **mais** e escolheu ingressos mais caros. Gastou quase 21% a mais [@blake2021, p. 625]. As pessoas desistiam na última tela, como Lia imaginou; mas quem via o preço cheio logo de início ia embora antes de olhar qualquer ingresso [@blake2021, p. 620]. Um teste do mesmo site, de 2012, tinha dado resultado parecido.

O que fazer com isso?

- **A hipótese de Lia perdeu força.** Ingressos não são cestas de verduras, e compra-se comida toda semana, com memória do último frete. Ainda assim, a letra C dela agora enfrenta uma prova feita com sorteio em outro lugar. O caso da mistura por aparelho fica mais plausível.
- **A folha pode subir fazendo mal a quem compra.** Os dados indicam que a taxa escondida dificulta comparar preços e leva as pessoas a gastar mais do que gastariam [@blake2021, p. 619]. Uma árvore de receita aplaudiria.
- **A lei já decidiu parte da questão.** No Brasil, o Decreto 7.962, de 2013, manda sites de venda ao consumidor informarem, em destaque e com fácil visualização, a discriminação no preço de despesas como a entrega [@decreto7962, art. 2º, IV]. Conferimos o texto original no site da Câmara em 28 de dezembro de 2026. Se e como ele se aplica a uma tela concreta é pergunta para uma advogada.

Marta deveria mostrar o frete no começo **mesmo que isso custe vendas**. O motivo não está em nenhuma folha: está na borda da árvore, onde se escreve o que não se troca por receita. Toda árvore precisa dessa borda.

## Caso 7: a folha que explica tudo porque faz parte da conta
José Assis, em dissertação na PUC de São Paulo, abriu o retorno ajustado ao risco de 11 bancos privados brasileiros, de 2010 a 2015, em três fatores multiplicados: alavancagem, rendimento dos ativos e margem de lucro. Nos bancos grandes, a margem teve correlação de 0,982 com o retorno [@assis2017].

O número é real e pede cuidado, por uma razão que é leitura da aula. A margem é um dos fatores da multiplicação que produz o retorno. Se os outros dois variam pouco no período, a correlação alta sai da própria aritmética. Ela diz **qual fator variou mais**, e isso é informação. Ela não diz que aumentar a margem é o que o banco deveria fazer, nem que margem causa retorno em um sentido novo.

O teste para a sua árvore: se alguém mostrar uma correlação forte entre a folha e o topo, pergunte primeiro se a ligação é de conta. Se for, a correlação era esperada, e a apresentação pode ser mais curta.

## Caso 8: deixar que os dados desenhem a árvore
Se as pessoas erram as setas, por que não pedir a um programa que as descubra? Anderson Ramos tentou, em tese de doutorado na PUC do Rio, com uma empresa ferroviária de carga. O topo era a disponibilidade das locomotivas. Um método escolheu os indicadores, e outro procurou a rede de relações entre eles. O resultado mostrou um vínculo significativo entre a disponibilidade e indicadores de operação, e o autor aponta como próximo passo levar em conta os atrasos entre uma medida e outra [@ramos2020].

O caminho é promissor e tem um limite conhecido: a partir de dados só observados, várias redes com setas em sentidos opostos podem explicar os números igualmente bem. Se locomotivas paradas e atrasos andam juntos, o dado sozinho talvez não diga quem puxa quem. Quem trabalha na oficina sabe. O melhor uso que vemos é o de **advogado do diabo**: o programa propõe ligações que ninguém tinha desenhado e aponta as desenhadas que não aparecem nos dados. A equipe decide o que investigar. Isso é leitura da aula, feita a partir do resumo da tese.

## Quem é apagado por uma árvore bem desenhada
- **O trabalho que evita.** A pessoa que impede a queda não tem folha. Segurança, manutenção e acessibilidade aparecem na árvore no dia em que falham.
- **O trabalho entre as folhas.** A conversa entre Ivo e Lia, sobre qual propaganda leva a qual página, não pertence a nenhum dos dois. Se cada um é cobrado só pela própria folha, ela deixa de acontecer.
- **Quem não gera o topo.** Uma árvore de receita não tem galho para a pessoa que precisava comprar e não conseguiu usar o site com leitor de tela. Ela aparece como visita sem compra, igual a quem estava passeando.
- **O próprio topo.** A árvore organiza a discussão sobre **como** aumentar a receita e tira da mesa a discussão sobre **se** receita deveria ser o topo. O frete grátis já mostrou que não era. Pergunte a cada ano quem escolheu a fruta.

## Onde esta aula pode estar errada
A regra "decisão cara pede prova A ou B" é sugestão nossa, sem estudo por trás. Em mercados que mudam depressa, esperar um teste pode sair mais caro que errar.

A preferência por árvores pequenas também é juízo. Uma empresa com muita gente analisando dados pode sustentar dezenas de ligações. O que não vimos, em nenhuma fonte desta busca, foi uma comparação entre organizações que usam árvores de métricas e organizações parecidas que não usam. As evidências desta aula são sobre pedaços: decomposições que revelam, setas que falham, substitutos que enganam. O efeito do conjunto está em aberto.

# agora
## Exercícios, do primeiro contato à qualificação

::: exercicio 1. Conta ou hipótese?
Classifique cada ligação: (a) faturamento = clientes × gasto médio; (b) treinar atendentes reduz reclamações; (c) horas paradas = número de paradas × duração média; (d) avaliações melhores na loja trazem mais instalações; (e) custo total = custo fixo + custo por pedido × pedidos.
:::

::: solucao
(a), (c) e (e) são contas: refazem o topo por definição, desde que as medidas usem o mesmo período e as mesmas pessoas. (b) e (d) são hipóteses. Em (e) há um detalhe: a **fórmula** é conta, e a afirmação de que o custo por pedido fica igual quando os pedidos dobram é hipótese. Muita árvore esconde uma hipótese dentro de uma conta desse jeito.
:::

::: exercicio 2. As duas ordens
De um mês para outro, os pedidos foram de 1.000 para 1.200 e o valor médio de 50 para 45. Calcule a mudança do faturamento, a contribuição de cada folha nas duas ordens, a interação e a média das ordens.
:::

::: solucao
O faturamento foi de 50.000 para 54.000: +4.000. Pedidos primeiro: $200 \times 50 = +10.000$, e valor $1.200 \times (-5) = -6.000$. Valor primeiro: $1.000 \times (-5) = -5.000$, e pedidos $200 \times 45 = +9.000$. A interação é $200 \times (-5) = -1.000$, a diferença entre as ordens. A média: pedidos +9.500 e valor −5.500, que somam +4.000.
:::

::: exercicio 3. Taxa ou mistura
Um serviço de suporte resolve 80% dos pedidos simples no primeiro contato e 30% dos difíceis. Em abril chegaram 700 simples e 300 difíceis. Em maio, 500 e 500, com as mesmas taxas. Calcule a taxa total em cada mês e separe a mudança em taxa e mistura. O que dizer à diretora, que quer trocar a equipe?
:::

::: solucao
Abril: $0{,}7 \times 80\% + 0{,}3 \times 30\% = 65\%$. Maio: $0{,}5 \times 80\% + 0{,}5 \times 30\% = 55\%$. As taxas não mudaram, logo o pedaço da taxa é zero. A mistura: $80\% \times (-0{,}2) + 30\% \times (+0{,}2) = -10$ pontos. A equipe trabalha igual e recebeu pedidos mais difíceis. A pergunta para a diretora é por que eles aumentaram. Pode até ser uma boa notícia: se os casos simples passaram a ser resolvidos por uma página de ajuda, eles deixaram de chegar.
:::

::: exercicio 4. A soma que bateu por acaso
Ivo dividiu 200 compras em "primeira compra", "com cupom" e "restante", e a soma deu 200. Dê um exemplo em que a divisão está errada. Que consulta mostraria o erro?
:::

::: solucao
Suponha que 15 primeiras compras também usaram cupom, e foram contadas duas vezes, e que 15 compras feitas por telefone não entraram em grupo nenhum. A soma fecha em 200. A consulta conta, para cada compra, em quantos grupos ela aparece. O resultado certo tem só o valor 1. Aqui apareceriam quinze compras com 2 e quinze com 0. O teorema das partes garante a ida: uma vez cada, soma certa. A volta não vale.
:::

::: exercicio 5. O preço que se puxa
Com a resposta da conclusão ao preço igual a $\varepsilon$, mostre que a receita muda, em primeira aproximação, $(1+\varepsilon)$ por cento para cada 1% de preço. Que preço maximiza a **sobra** se cada compra custa $c$ e $\varepsilon$ é constante e menor que −1?
:::

::: solucao
Escreva a conclusão como $k\,p^{\varepsilon}$. A receita é $V k\,p^{1+\varepsilon}$, com $V$ visitas. Tomando o logaritmo e derivando em $\ln p$, obtém-se $1+\varepsilon$: é a resposta percentual da receita.

A sobra é $V k\,p^{\varepsilon}(p-c)$. Derive e iguale a zero: $\varepsilon\,(p-c) + p = 0$, então $p = \dfrac{\varepsilon}{1+\varepsilon}\,c$. Com $\varepsilon = -1{,}5$ e $c = 36$, dá $p = 108$. Desconfie do resultado: ele supõe que a resposta de 1,5% vale até um preço 80% maior que o atual, longe de tudo o que a feira já observou. A conta serve para mostrar a direção. O passo seguinte é um teste pequeno perto de 60.
:::

::: exercicio 6. Quantos cortes são cortes demais
Você examina 12 segmentos por semana, cada um com 5% de chance de alarme falso. Em um ano de semanas calmas, em quantas aparecerá ao menos um alarme? Que limite por segmento deixa essa proporção perto de 5%?
:::

::: solucao
Por semana, $1 - 0{,}95^{12} \approx 46\%$. Em 52 semanas, cerca de 24 terão um culpado falso. O limite de $5\%/12 \approx 0{,}42\%$ por segmento leva a proporção a perto de 5%, ou duas a três semanas no ano. A conta supõe segmentos independentes; se eles andam juntos, o número de semanas com alarme cai, e cada alarme traz vários suspeitos de uma vez.
:::

::: exercicio 7. Confira o trabalho dos outros
O estudo do Ipea traz os multiplicadores de cinco períodos. Energia usada: 0,93; 1,04; 1,28; 1,09; 1,08. Tipos de indústria: 0,93; 1,00; 0,98; 0,95; 1,06. Total: 0,82; 0,95; 1,16; 0,99; 1,15 [@mendonca2000, p. 17]. Multiplique cada linha e compare com os valores publicados para 25 anos: 1,46; 0,96; 1,03. O que você faria com a diferença?
:::

::: solucao
Energia usada: 1,457, que arredonda para 1,46. Total: 1,029, que arredonda para 1,03. Tipos de indústria: **0,918**, e não 0,96. O arredondamento das parcelas não explica uma distância de quatro centésimos. Pode ser erro de digitação em uma das células ou uma conta feita com mais casas em outra versão da tabela.

Três atitudes são defensáveis: escrever às autorias; usar o valor publicado e avisar da diferença, como esta aula fez; ou não usar essa linha. A atitude ruim é corrigir em silêncio. Repare que a conferência não exigiu dado novo nem programa: só a regra de que as partes refazem o todo. Ela vale para o trabalho dos outros e para o seu.
:::

## Caso de qualificação: a árvore que apontou para o time errado
**O caso é fictício.** O Banco Alameda oferece um empréstimo pelo aplicativo. O topo é "contratos assinados por semana". A árvore tem três folhas: pedidos iniciados, parte aprovada e parte que assina depois de aprovada. O contrato rende, em média, 200 reais.

| | Março, por semana | Abril, por semana |
|---|---|---|
| Pedidos iniciados | 10.000 | 14.000 |
| Parte aprovada | 40% | 30% |
| Parte que assina, entre aprovados | 50% | 50% |
| Contratos | 2.000 | 2.100 |

A diretoria comemora: contratos subiram 5%. A líder de risco recebeu a cobrança pela queda na aprovação. Outros fatos estão espalhados pelos relatórios:

1. Em 1º de abril começou uma campanha em um site de comparação de preços.
2. Entre quem veio de outros caminhos, a aprovação continuou em 40%.
3. A campanha paga 15 reais por pedido iniciado.
4. As reclamações sobre recusa sem explicação triplicaram.
5. O regulamento interno manda explicar a recusa a quem perguntar.

Escreva até duas páginas: o que mudou, quem deveria agir, se a comemoração procede, o que falta na árvore e o que fazer na próxima semana.

::: solucao
**O que mudou.** O fato 2 permite calcular a aprovação da campanha, se supusermos que os outros caminhos seguiram com 10.000 pedidos. Aprovados em abril: $14.000 \times 30\% = 4.200$. Dos outros caminhos: 4.000. Sobram 200 aprovados em 4.000 pedidos da campanha, 5%. A queda de 40% para 30% é toda mistura. A folha de risco acusou quem não mudou nada.

**A comemoração procede?** Por semana, a campanha trouxe 100 contratos, que rendem 20.000 reais, e custou $4.000 \times 15 = 60.000$. O topo subiu e o banco perdeu 40.000 por semana. O topo está errado, ou incompleto: falta o custo de trazer.

**O que falta na árvore.** Um galho de custo. O corte por origem. E uma folha para as 3.800 pessoas recusadas por semana, que hoje aparecem só como "pedido sem aprovação". Elas saíram com uma consulta feita, uma expectativa frustrada e, pelo fato 4, sem explicação.

**Quem age.** Quem contratou a campanha, junto com risco. Risco sabe que perfil é aprovado; a campanha escolhe quem vê o anúncio. A conversa não pertence a nenhuma folha.

**Próxima semana.** Suspender ou limitar a campanha enquanto se renegocia o pagamento por contrato, ou por pedido aprovado. Responder às reclamações pendentes. Retirar a cobrança feita à líder de risco, por escrito, porque a cobrança também foi.

**Ressalvas que contam a favor de quem as fizer.** O número de 10.000 dos outros caminhos é suposição e deve ser conferido. Contratos podem render mais ao longo do tempo, o que mudaria a conta. Parte das pessoas da campanha talvez viesse de qualquer jeito.

**Critérios de correção (10 pontos).**
- Identifica a mistura e calcula os 5%, dizendo a suposição (3).
- Refaz a conta com o custo e conclui que houve perda (2).
- Trata as pessoas recusadas como parte do resultado, e não como resto (2).
- Propõe uma ação que envolve duas áreas e é reversível (1).
- Corrige a injustiça com a líder de risco (1).
- Declara o que não sabe (1).

**Respostas fracas.** Pedir que risco aprove mais gente. Ou criar vinte cortes novos antes de responder a pergunta principal.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Escrever o tipo de cada ligação, conta ou hipótese, muda as decisões que as pessoas tomam diante de uma queda?

**Método.** Um experimento com vinhetas. Cerca de 120 profissionais recebem o mesmo caso de queda e são sorteados em dois grupos. Um vê a árvore comum. O outro vê a mesma árvore, com linhas cheias e tracejadas e a letra da prova. Todos escolhem o próximo passo em uma lista e dizem quanta certeza têm.

**Dado.** A proporção que escolhe investigar antes de agir, a que cobra a pessoa dona da folha e a certeza declarada. Registre o plano de análise antes de colher.

**Ameaças à validade.** Uma vinheta não tem chefe esperando resposta. Com 60 pessoas por grupo, só diferenças grandes aparecem: algo perto de 25 pontos percentuais. A letra da prova pode funcionar só por ser novidade. Quem responde a pesquisas pode já ter o hábito de duvidar.

# lembrar
## Onde a pesquisa está agora
A árvore de contas tem mais de cem anos. A pergunta "o que causou a mudança?" ganhou ferramentas novas há pouco, e elas partem de uma crítica à árvore comum.

Kailash Budhathoki e colegas, da Amazon, propõem descrever o sistema como uma rede de mecanismos, cada um com suas causas diretas, e perguntar **que mecanismo mudou**. Repartem a mudança entre eles com a média das ordens, a mesma ideia do programa desta aula [@budhathoki2021, p. 1-2]. A diferença para a árvore de Marta é grande. A conclusão pode cair porque o mecanismo da compra mudou ou porque a entrada dele mudou. Só o primeiro caso conta contra o site.

Amit Sharma e colegas, da Microsoft, aplicaram ideia parecida a um sistema de anúncios, usando a estrutura do próprio cálculo para prever o que teria acontecido em cada parte. Em simulações, acertaram mais que os métodos anteriores [@sharma2022, p. 1, 9]. Os dois trabalhos dependem do mesmo ingrediente: **alguém precisa fornecer o desenho das causas**. Se o desenho estiver errado, a conta sofisticada reparte culpa com precisão entre os suspeitos errados.

## Onde gente séria ainda discorda
**As setas valem a pena?** Nørreklit e colegas veem nelas um mito que atrapalha [@norreklit2012]. Banker e colegas mostram uma seta que se confirmou, com seis meses de atraso, em uma rede de hotéis [@banker2005]. Os dois lados podem ter razão ao mesmo tempo. A crítica mira o hábito de desenhar setas em massa, sem dizer o que as desmentiria. O estudo dos hotéis testa **uma**, com medida e prazo. A lição é sobre a quantidade: poucas setas, cada uma com um teste possível.

**Confiar no curto prazo?** Athey e colegas mostram que um conjunto bem escolhido de resultados de seis trimestres pode falar por nove anos [@athey2024, p. 1]. Chen mostra que a mesma família de métodos pode errar sem dar sinal [@chen2026, p. 1]. A diferença está na chance de conferir. No programa de emprego, os nove anos já tinham passado e serviram de gabarito. Na sua empresa, o gabarito ainda não existe. Guarde as previsões de hoje: elas são o seu gabarito futuro.

**Automático ou à mão?** O grupo da Microsoft reduziu muito o tempo de busca com um programa [@bhagwan2014, p. 1], e a tese da ferrovia procurou a rede inteira nos dados [@ramos2020]. A distribuidora de combustíveis tinha um mapa que os dados dela não confirmavam [@silva2018, p. 10]. O programa não se cansa de conferir, e não sabe o que é uma eleição de papa. A combinação que faz sentido para esta aula é gente desenhando e máquina desconfiando.

## Perguntas em aberto e como atacá-las
::: aberto Como saber que uma folha deixou de servir ao topo?
Chen mostra que há violações que estragam a conclusão e passam despercebidas pelos testes [@chen2026, p. 1]. **Método:** em organizações com muitos testes guardados, comparar o que a folha previa com o que o topo mostrou meses depois. **Dado:** histórico de testes com resultado longo. **Ameaça:** só se guarda o longo prazo do que foi lançado, e o que foi lançado é o que a folha aprovou.
:::

::: aberto Vale a pena testar a árvore inteira?
Huelsbeck e colegas propõem pensar no valor esperado do teste antes de fazê-lo, porque em alguns casos ele não mudaria nada [@huelsbeck2011]. **Método:** perguntar à direção, antes, que resultado a faria retirar cada seta, e conferir depois se retirou. **Ameaça:** respostas dadas para agradar.
:::

::: aberto Organizações com árvore decidem melhor?
Não encontramos nesta busca uma comparação direta. **Método:** acompanhar unidades de uma mesma rede que adotam a árvore em datas sorteadas. **Dado:** tempo entre a queda e a primeira ação útil, e quantas ações foram desfeitas. **Ameaça:** as unidades conversam entre si, e a novidade anima qualquer equipe por um tempo.
:::

## O que me faria mudar de ideia
Um estudo com unidades sorteadas em que a árvore não reduzisse o tempo até achar a parte certa derrubaria a principal promessa desta aula. Uma prova de que setas sem letra levam às mesmas decisões que setas com letra tornaria a coluna de prova um enfeite. É por isso que o projeto acima vale o semestre.

## Quando a árvore envelhece
Três sinais dizem que está na hora de redesenhar. Uma queda aconteceu e a explicação veio de algo que não estava no desenho. Uma folha sobe há dois trimestres e o topo não se moveu. Ou ninguém consegue lembrar por que uma medida está ali.

Redesenhar não é acrescentar. Tire uma medida para cada uma que entrar. Guarde a versão antiga com a data e o motivo da troca: a próxima pessoa vai perguntar.

## Para a segunda-feira
1. Escolha o número que mais aparece nas suas reuniões e escreva-o no alto de uma folha.
2. Abra um nível só de conta e confira com o mês passado. Se não fechar, esse é o trabalho da semana.
3. Risque de tracejado tudo o que for palpite e ponha uma letra em cada linha.
4. Para a última queda, faça a pergunta da mistura: mudou o que as pessoas fazem, ou mudaram as pessoas?
5. Escreva um custo que sobe quando a sua melhor folha sobe e, na borda, uma coisa que você não troca pelo topo.
6. Mostre a folha a alguém de outra área e pergunte o que falta.

Não use uma árvore para explicar um evento único, como uma pane de duas horas: conte a história em ordem. Não a use para avaliar pessoas, porque a repartição da interação é um acordo. E não a use quando o resultado que importa não se mede e alguém insistir em pôr um número no lugar. Levar a árvore para a direção em uma página é o tema de [aula:execpainel].
