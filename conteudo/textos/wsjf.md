# ideia
## A razão nasceu em uma fábrica, e a sua fila herdou as condições dela
A regra que Joana usou tem prova, data e endereço. Wayne Smith publicou em 1956 um dos primeiros trabalhos de teoria do sequenciamento. Ele mostrou que, com uma máquina só e um custo de espera por unidade de tempo para cada trabalho, a menor soma de custos vem de ordenar pela razão entre custo e duração. O livro aberto organizado por Lenstra e Shmoys conta essa história e registra que a origem do caso mais simples, "o mais curto primeiro", ninguém sabe ao certo [@lenstra2020, p. 92-93].

A mesma razão tem vários nomes. Quem estuda filas a chama de regra **cµ**: $c$ é o custo de esperar, e $µ$ é a velocidade de atendimento, que é o inverso da duração. Quem estuda máquinas a chama de **WSPT**, do inglês para "menor tempo de processamento ponderado" [@lee2022, p. 4]. O desenvolvimento de produtos a recebeu de Donald Reinertsen, que defende o custo de atraso desde um artigo de 1983 [@goljan2021, p. 49, 57]. O SAFe, um método para coordenar muitas equipes, adotou o nome WSJF e trocou o dinheiro por notas [@mattis2021].

Saber a origem serve para uma coisa prática. Um teorema vale dentro das suas hipóteses. Quem usa a razão em uma reunião de prioridades está afirmando, sem dizer, que a equipe se parece com aquela máquina.

::: definicao O problema que a razão resolve
Há $n$ trabalhos prontos para começar e uma equipe que faz um de cada vez, sem folga entre eles. O trabalho $j$ ocupa a equipe por $p_j$ semanas e custa $w_j$ por semana até ficar pronto, na semana $C_j$. Procura-se a ordem que minimiza
$$ \sum_{j=1}^{n} w_j C_j $$
A **razão** de $j$ é $r_j = w_j/p_j$. A regra manda colocar as maiores razões na frente.
:::

Leia a definição como uma lista de promessas. Todos os trabalhos já chegaram. A equipe é uma. A perda é igual toda semana. As durações são conhecidas. Ninguém depende de ninguém. Tudo o que está na lista será feito. Cada promessa quebrada pede um ajuste, e a parte "Leia linha por linha" trata deles um a um.

## A razão responde "em que ordem", e não "se vale a pena"
Este é o engano mais caro no uso do WSJF, e ele não aparece na fórmula. A soma $\sum w_j C_j$ supõe que **todos** os trabalhos serão feitos. A ordem muda quanto se perde esperando. Ela não muda o que se ganha no fim, nem o que se gasta para fazer.

Um exemplo inventado mostra a diferença. Há seis semanas de equipe antes de o contrato acabar, e o que não ficar pronto será abandonado.

| Trabalho | Valor se for entregue | Semanas | Valor por semana de equipe |
|---|---|---|---|
| Relatório | 60 | 2 | 30 |
| Integração | 100 | 5 | 20 |

A razão põe o relatório na frente. Depois dele sobram quatro semanas, a integração não cabe, e o total entregue é 60. Fazer só a integração entrega 100. Nenhuma das contas está errada. A pergunta é que mudou, de "quem vem antes" para "quem entra".

Escolher o que entra, com um limite de equipe ou de dinheiro, é o problema da mochila, e a razão é um bom palpite para ele, e não uma resposta garantida. O conjunto de projetos é assunto de [aula:portfolio]. Decidir se um projeto merece existir é assunto de [aula:vpl]. O WSJF entra depois das duas conversas: com a lista já aceita, quem espera por quem?

Um sinal de alerta serve para qualquer reunião. Se alguém usa a posição na lista para dizer "este não vamos fazer", a ferramenta saiu do lugar dela.

## Duração é o tempo que a fila fica parada, e só esse
A primeira passada mostrou o erro de dividir por esforço. Falta dizer o que é duração quando o trabalho tem pausas, e aqui muita planilha erra para o outro lado.

Imagine uma tela que pede uma semana de equipe e depois fica cinco semanas em análise no banco parceiro. Enquanto o banco analisa, a equipe faz outra coisa. A duração na agenda é de seis semanas. A equipe ficou ocupada por uma.

::: teorema O rabo não entra no divisor
Suponha que cada trabalho $j$ ocupe a equipe por $p_j$ e depois passe $q_j$ esperando fora dela, sem impedir os outros. A melhor ordem usa a razão $w_j/p_j$, e $q_j$ não muda nada.
:::

::: demonstracao
O trabalho fica pronto em $C_j + q_j$, em que $C_j$ é a semana em que a equipe o larga. O custo total é $\sum w_j C_j + \sum w_j q_j$. A segunda soma é a mesma em qualquer ordem. Minimizar o total é minimizar a primeira, e isso é o problema da definição.
:::

Confira com números inventados. A tela perde 20 por semana, ocupa uma e espera cinco. Um relatório perde 15 por semana e ocupa três, sem espera. Pela agenda, as razões são $20/6 = 3{,}3$ e $15/3 = 5$, e o relatório iria primeiro: $15 \times 3 + 20 \times 9 = 225$. Pelo tempo ocupado, a razão da tela é 20, e ela vai primeiro: $20 \times 6 + 15 \times 4 = 180$. A espera do banco é um motivo para começar **cedo**, e a conta pela agenda a transformou em motivo para começar tarde.

| O que alguém informa | O que mede | Serve de divisor? |
|---|---|---|
| esforço, em pessoas-semana | quanto trabalho existe | só se uma pessoa faz tudo sozinha |
| prazo de agenda | do começo ao fim, com as pausas | só se a equipe para junto nas pausas |
| tempo ocupado | quanto os outros esperam por causa dele | sim |
| pontos ou tamanho relativo | uma comparação dentro do grupo | com cuidado; veja [aula:wsjfconta] |

O artigo da própria empresa que mantém o SAFe divide por **tamanho do trabalho**, estimado pelas pessoas que vão executá-lo [@mattis2021]. O tamanho funciona como substituto da duração quando a equipe é uma só e trabalha em tudo do mesmo jeito. Se um trabalho pode ser repartido entre três pessoas e outro não, o substituto engana, como no caso do painel.

## O numerador do SAFe é uma soma, e a teoria não a autoriza
No custo de atraso medido em dinheiro, o numerador é uma velocidade: quanto se perde a cada semana. O SAFe pede três notas, de 1 a 20, e soma: valor para quem usa e para o negócio, criticidade de tempo e redução de risco ou abertura de oportunidade [@mattis2021].

Some as notas de dois pedidos do mesmo tamanho, com números inventados:

| Pedido | Valor | Tempo | Risco | Soma |
|---|---|---|---|---|
| Catálogo novo, que rende o mesmo se sair agora ou daqui a três meses | 13 | 1 | 1 | 15 |
| Conserto do pagamento, que perde vendas toda semana | 5 | 8 | 1 | 14 |

O catálogo vai na frente. No entanto, a descrição dele diz que esperar custa quase nada. A nota de valor carregou o pedido sozinha, porque a soma deixa um valor alto compensar a falta de urgência.

A leitura a seguir é desta aula. **Valor** é um total, em reais. **Custo de atraso** é uma perda por semana. O segundo depende do primeiro, mas passa por uma pergunta: que parte do valor some a cada semana de espera? Se a resposta é "nenhuma", o custo de atraso é zero, por mais valioso que o pedido seja. Uma soma de notas não consegue dizer zero. Um produto conseguiria, e traria outros problemas de escala, que ficam para [aula:wsjfconta].

A soma também pode contar a mesma coisa duas vezes. Quem deu 13 em valor porque "o cliente quer para março" vai dar uma nota alta em tempo pelo mesmo motivo.

O texto do SAFe reconhece um limite importante: a lista que sai da conta não é final, e dependências e pessoas disponíveis precisam ser olhadas depois [@mattis2021]. O artigo de referência do método fica atrás de um cadastro. Lemos a definição aberta e o texto de 2021, publicado pela mesma empresa.

::: debate Dinheiro ou notas?
**A favor do dinheiro.** James Goljan e colegas, da Força Aérea dos Estados Unidos, criticam métodos que dependem do julgamento de especialistas e propõem estimar a perda por semana em dólares [@goljan2021, p. 49]. A unidade obriga cada pessoa a mostrar de onde tirou o número.

**A favor das notas.** Muita perda não tem preço de mercado: tempo de quem espera, confiança, segurança. Os mesmos autores admitem que benefícios intangíveis não cabem na estimativa em dólares e recomendam a conta como complemento [@goljan2021, p. 52]. Notas cabem em uma tarde.

**Onde cada lado tem razão.** O dinheiro ganha quando a perda já corre e deixa registro. As notas ganham quando a alternativa real é não conversar. O erro comum é usar notas e depois falar delas como se fossem reais.
:::

## Primos que usam a mesma divisão
| Ideia | O que divide pelo quê | Para que serve |
|---|---|---|
| WSJF | perda por semana ÷ tempo ocupado | ordenar o que já foi aceito |
| Retorno simples | ganho total ÷ gasto | dizer se compensa; veja [aula:roiarmadilha] |
| Valor por esforço | nota de valor ÷ nota de esforço | conversar; veja [aula:impactoesforco] |
| RICE | alcance × impacto × confiança ÷ esforço | comparar apostas de produto; veja [aula:rice] |
| Custo por ano de vida ganho | gasto ÷ (melhora × anos) | escolher tratamentos; o caso do Oregon aparece adiante |

O formato igual engana. Só a primeira linha tem o teorema de Smith, porque só ela mede uma perda que corre enquanto alguém espera e o tempo durante o qual a fila fica parada.

# imagine
## O que a copiadora ensina e o que ela esconde
**Onde acerta.** Uma máquina, uma pessoa por vez, tempos conhecidos. É quase o problema de 1956. Quem sai rápido libera os outros, e a soma das esperas cai sem ninguém trabalhar mais.

**Onde engana.** A copiadora dá a entender que a pressa das três pessoas é igual, e que o tamanho decide sozinho. Se a pessoa da meia hora estiver com a ambulância esperando na porta, ela passa na frente de todo mundo. O tamanho é metade da conta. A outra metade é quanto cada pessoa perde por minuto.

**O que esconde.** A fila da papelaria acaba. A sua recebe gente nova o dia inteiro. Se a cada dois minutos entrar alguém com uma página, a pessoa da meia hora nunca será atendida, e a regra estará sendo cumprida com perfeição. A história também não diz quem autorizou furar a fila. Na papelaria, quem cede o lugar está ali, vê o motivo e pode dizer não. Em uma lista de pedidos, a pessoa que foi para o fim costuma descobrir meses depois.

# preveja
## O mais curto primeiro é uma tentação, e fazê-lo por conta própria sai caro
Muita gente prevê que atender os trabalhos rápidos primeiro sempre ajuda. A teoria diz algo mais estreito: isso minimiza a espera média **se** todas as esperas custam igual e **se** escolher não toma tempo.

Maria Ibanez, Jonathan Clark, Robert Huckman e Bradley Staats olharam para a segunda condição. Eles analisaram 2,4 milhões de laudos de radiologia. A fila de cada pessoa vinha pronta, e ela podia mudar a ordem. As médicas e os médicos adiantavam os exames parecidos e os que esperavam terminar mais depressa. Como os exames eram distribuídos por sorteio, o estudo pôde estimar causa, e o resultado contraria a intuição: sair da ordem dada reduziu a produtividade, e priorizar os mais curtos foi especialmente prejudicial [@ibanez2018].

Lemos o resumo, e não o artigo. Ele aponta o caminho da explicação: exercer a escolha toma tempo, e esse tempo pode superar o que se ganha com a ordem melhor [@ibanez2018].

O estudo mede produtividade, e a regra de Smith promete menos espera. São coisas diferentes, e uma fila pode melhorar em uma e piorar na outra. A lição para a sua equipe é modesta: **ordene uma vez, em um momento marcado, e deixe a lista quieta até o próximo.** Quem reabre a prioridade toda manhã paga o preço da escolha todos os dias.

## Começar tudo parece mais justo, e atrasa todo mundo
Outra previsão comum: se dois pedidos são igualmente importantes, dividir a semana entre eles agrada aos dois. Faça a conta com dois trabalhos iguais, de quatro semanas, que perdem 10 por semana cada um. Os números são inventados.

- Um depois do outro: o primeiro sai na semana 4 e o segundo na 8. Custo: $40 + 80 = 120$.
- Alternando uma semana para cada: o primeiro sai na semana 7 e o segundo na 8. Custo: $70 + 80 = 150$.

O segundo pedido não ganhou nada com a divisão. O primeiro perdeu três semanas. O livro de Lenstra e Shmoys traz o resultado geral: para uma equipe só, com todos os trabalhos disponíveis, interromper não melhora nenhuma soma de custos que cresça com a data de entrega [@lenstra2020, p. 94].

Decio Coviello, Andrea Ichino e Nicola Persico levaram a ideia para o trabalho de uma pessoa que recebe projetos continuamente. No modelo deles, tocar projetos demais ao mesmo tempo reduz a produção e alonga os prazos. A segunda parte do artigo interessa a quem prioriza: a divisão excessiva pode nascer do **lobby**, porque cada cliente ou colega pressiona para que se ponha a mão no seu projeto antes dos outros [@coviello2014]. Ter começado vira uma forma de acalmar quem pede. O custo de trocar de tarefa está em [aula:multitarefa].

## Quando ninguém sabe a duração, repartir deixa de ser bobagem
A previsão contrária também falha: "então é sempre melhor um de cada vez". A prova da regra usa durações conhecidas. Tire isso, e a história muda.

Existe uma área que estuda filas em que a duração só é descoberta no fim. Nela, a estratégia mais estudada é dar a todos os trabalhos uma fatia igual do tempo. No caso de uma máquina e pesos iguais, ela nunca custa mais do que o dobro do melhor resultado possível, e nenhuma estratégia sem informação garante menos do que isso [@lindermayr2022, p. 1].

A garantia supõe que trocar de trabalho não custa nada, o que é verdade para um computador e falso para gente. Fica uma versão humana, que é leitura da aula: se a duração de três pedidos é um mistério, gaste um ou dois dias em cada um **para descobrir a duração**, e só então ordene. O tempo gasto investigando é uma fatia igual, com data para acabar.

## A maior perda não faz a maior diferença sozinha
Edu previu que o 80 da entrega decidia tudo. Separe o custo da fila em duas parcelas e veja de onde vem o prejuízo que a ordem pode evitar.

::: teorema O inevitável e o evitável
Para qualquer ordem,
$$ \sum_j w_j C_j = \sum_j w_j p_j + \sum_{i \text{ antes de } j} p_i\, w_j $$
A primeira parcela é a mesma em todas as ordens.
:::

::: demonstracao
O trabalho $j$ termina depois da própria duração e das durações de quem veio antes: $C_j = p_j + \sum_{i \text{ antes de } j} p_i$. Multiplique por $w_j$ e some em $j$.
:::

Na Loja Girassol, a parcela inevitável é $80 \times 4 + 40 \times 8 + 30 \times 1 = 670$. Esse dinheiro se perde em qualquer fila, porque o trabalho leva o tempo que leva. O resto depende da ordem:

| Fila | Inevitável | Evitável | Total |
|---|---|---|---|
| cupom, entrega, cadastro | 670 | 280 | 950 |
| entrega, cupom, cadastro | 670 | 320 | 990 |
| entrega, cadastro, cupom | 670 | 520 | 1.190 |
| cadastro, entrega, cupom | 670 | 1.000 | 1.670 |

Visto assim, o ganho de Joana é maior do que parecia. Ela cortou a espera evitável de 520 para 280, quase pela metade. E a tabela avisa onde está o próximo ganho: **sete décimos do custo da melhor fila não dependem da ordem.** Eles dependem do tamanho dos trabalhos. Dividir o cadastro em partes que já servem para alguém mexe em uma parcela que nenhuma priorização alcança.

# rodar
## Por que a razão ganha: a prova cabe em uma troca
Edu e Joana testaram as seis filas. Com dez trabalhos seriam mais de três milhões, e com vinte ninguém testa nada. A prova dispensa o teste. Ela olha para dois trabalhos vizinhos e pergunta o que muda se trocarem de lugar.

::: teorema A regra de Smith
Com uma equipe, todos os trabalhos disponíveis e perda constante por semana, uma ordem é a mais barata se, e somente se, as razões $w_j/p_j$ não crescem do começo para o fim da fila.
:::

::: demonstracao
Pegue uma ordem qualquer em que o trabalho $i$ vem logo antes de $j$. Chame de $t$ a semana em que $i$ começa.

**Como está:** $i$ termina em $t+p_i$ e $j$ em $t+p_i+p_j$. **Trocados:** $j$ termina em $t+p_j$ e $i$ em $t+p_j+p_i$. Quem veio antes deles e quem vem depois termina na mesma semana nos dois casos.

A diferença entre o custo trocado e o custo atual é
$$ w_i\,p_j - w_j\,p_i = p_i\,p_j\,(r_i - r_j) $$
Se $r_i < r_j$, a diferença é negativa, e trocar economiza. Portanto, uma ordem com um par de vizinhos fora de ordem não é a melhor. Isso prova o "somente se".

Agora parta de uma ordem com as razões em queda e compare-a com uma ordem ótima. Pela primeira parte, a ótima também tem as razões em queda. As duas podem diferir nos empates, e trocar vizinhos de mesma razão não muda o custo. Logo, as duas custam o mesmo.
:::

O argumento é o do livro de Lenstra e Shmoys [@lenstra2020, p. 93], escrito aqui com outras letras. Duas coisas nele valem mais do que a regra.

**A troca não depende do resto da fila.** Para saber quem vem antes, entre o cupom e a entrega, ninguém precisa conhecer o cadastro. É por isso que cada trabalho pode ter um número próprio. Quando essa independência se perde, o número próprio também se perde, e a fila precisa ser comparada inteira.

**A fórmula diz quanto custa errar.** Pôr $i$ na frente de $j$ por engano, sendo vizinhos, custa $p_i\,p_j\,(r_j - r_i)$. Se as razões são quase iguais, o erro é quase de graça. [aula:wsjfconta] parte daí.

## A fila é um desenho, e o custo é a área
A prova por troca convence. O desenho faz ver. Ponha o tempo na horizontal. Na vertical, ponha a perda por semana de tudo o que **ainda não ficou pronto**. No começo, a loja perde 150 por semana, porque falta tudo. Cada entrega faz a linha descer um degrau. A área debaixo da linha é o total perdido.

```svg alt="Duas escadas que descem. Na de Edu, a linha fica alta por muito tempo e a área é 1.190. Na de Joana, a descida começa mais íngreme e a área é 950" legenda="A altura é a perda por semana de tudo o que falta. A área é o custo total. A linha amarela é a inclinação de cada trabalho: as mais fortes na frente deixam a área menor."
<svg viewBox="0 0 400 396" font-family="system-ui"><rect width="400" height="396" fill="#0f1419"/><rect x="20" y="36.0" width="104" height="126.0" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="124" y="103.2" width="208" height="58.8" fill="#3d2738" stroke="#f472b6" stroke-width="1.5"/><rect x="332" y="136.8" width="26" height="25.2" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><path d="M20 36.0L124 103.2" stroke="#facc15" stroke-width="3" stroke-linecap="round"/><text x="72.0" y="152.0" font-size="15" fill="#e6edf3" text-anchor="middle">entrega</text><path d="M124 103.2L332 136.8" stroke="#facc15" stroke-width="3" stroke-linecap="round"/><text x="228.0" y="152.0" font-size="15" fill="#e6edf3" text-anchor="middle">cadastro</text><path d="M332 136.8L358 162.0" stroke="#facc15" stroke-width="3" stroke-linecap="round"/><path d="M20 162.0H376" stroke="#a9b7c6" stroke-width="2"/><text x="20" y="24" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Pela perda</text><text x="380" y="24" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">área 1.190</text><rect x="20" y="208.0" width="26" height="126.0" fill="#173a30" stroke="#34d399" stroke-width="1.5"/><rect x="46" y="233.2" width="104" height="100.8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="150" y="300.4" width="208" height="33.6" fill="#3d2738" stroke="#f472b6" stroke-width="1.5"/><path d="M20 208.0L46 233.2" stroke="#facc15" stroke-width="3" stroke-linecap="round"/><path d="M46 233.2L150 300.4" stroke="#facc15" stroke-width="3" stroke-linecap="round"/><text x="98.0" y="324.0" font-size="15" fill="#e6edf3" text-anchor="middle">entrega</text><path d="M150 300.4L358 334.0" stroke="#facc15" stroke-width="3" stroke-linecap="round"/><text x="254.0" y="292.4" font-size="15" fill="#e6edf3" text-anchor="middle">cadastro</text><path d="M20 334.0H376" stroke="#a9b7c6" stroke-width="2"/><text x="20" y="196" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Pela razão</text><text x="380" y="196" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">área 950</text><rect x="20" y="350" width="13" height="13" rx="3" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="40" y="362" font-size="15" fill="#e6edf3" text-anchor="start">verde: cupom, 1 semana</text><text x="20" y="386" font-size="15" fill="#a9b7c6" text-anchor="start">na vertical, perda por semana ainda aberta</text></svg>
```

Cada trabalho desce a escada com a sua inclinação, que é a razão: altura do degrau dividida pela largura. O cupom desce 30 em uma semana, e é o mais íngreme. Para a área ficar pequena, a descida precisa ser rápida no começo. Pôr as inclinações mais fortes primeiro dobra a curva para dentro, e nada fica mais fundo do que isso. O livro aberto de sequenciamento apresenta a mesma figura e atribui a ela uma justificativa geométrica para a regra [@lenstra2020, p. 95].

O desenho responde a perguntas que surgem em reunião:

- **"Por que não terminar logo o grande?"** Porque a linha fica alta durante todo o tempo dele.
- **"E se cortarmos o grande em dois?"** A descida ganha um degrau no meio, e a área diminui, desde que a primeira parte já sirva para alguém.
- **"E se chegar mais uma equipe?"** A figura encolhe na horizontal. O ganho atinge tudo o que ainda está na fila, e não só o próximo trabalho.

## A mesma conta, refeita por quem quiser mudar os números
O programa abaixo testa todas as ordens e compara a melhor com a da razão. Troque as perdas e as semanas pelas suas. Se a razão deixar de ganhar, alguma hipótese foi quebrada na entrada.

```python rodar
from itertools import permutations

trabalhos = {  # perda por semana, semanas
    "entrega": (80, 4),
    "cadastro": (40, 8),
    "cupom": (30, 1),
}


def custo(fila):
    semana = total = 0
    for nome in fila:
        perda, dura = trabalhos[nome]
        semana += dura
        total += perda * semana
    return total


def razao(nome):
    perda, dura = trabalhos[nome]
    return perda / dura


filas = sorted(permutations(trabalhos), key=custo)
for fila in filas:
    print(custo(fila), " > ".join(fila))

pela_razao = sorted(trabalhos, key=razao, reverse=True)
print("pela razão:", custo(pela_razao))
```

## O preço de um favor de uma semana
"É rapidinho, uma semana só." O pedido chega na segunda-feira, e quem pede acredita que ele não custa nada além da semana. A área do desenho responde.

::: teorema Quanto custa pôr alguém na frente
Encaixar um trabalho de duração $p_k$ no começo da fila faz os outros perderem
$$ p_k \sum_{j \text{ na fila}} w_j $$
a mais, qualquer que seja a ordem deles.
:::

::: demonstracao
Todos os trabalhos que já estavam na fila terminam $p_k$ semanas depois. Cada um paga $w_j$ por semana de adiamento. A soma não depende da ordem, porque o adiamento é o mesmo para todos.
:::

Na loja, uma semana de favor custa $80 + 40 + 30 = 150$ mil. Se o favor for encaixado depois do cupom, custa 120. Depois da entrega, 40. No fim da fila, zero para os outros.

A conta muda a conversa de "você pode fazer isso?" para "isso vale 150 mil?". Quem pede não sabia o preço, e não havia como saber, porque o preço cai sobre outras áreas. A economia chama isso de **externalidade**: um custo que uma pessoa impõe a outras sem que apareça na decisão dela. A pessoa que organiza a fila é a única que enxerga todos os lados, e dizer o número em voz alta é parte do trabalho dela.

O mesmo cálculo serve para a semana de férias, a semana de reuniões de planejamento e a semana de troca de ferramenta. Todas podem valer a pena, e todas custam a altura da escada naquele dia. Uma parada no começo da fila custa mais do que a mesma parada no fim. Não é motivo para negar férias a ninguém. É motivo para marcar com antecedência e para não deixar a lista crescer sem limite, porque a altura da escada é a soma de tudo o que foi prometido.

## Um caso publicado, com os números na mesa
Goljan e colegas aplicaram a conta em uma fábrica de software da Força Aérea dos Estados Unidos, a Kessel Run. Usaram quatro melhorias de dois aplicativos. A perda por semana veio das horas de trabalho que cada melhoria pouparia, multiplicadas por uma tabela oficial de custo por hora [@goljan2021, p. 52-53].

| Melhoria | Perda por semana, em dólares | Semanas | Razão |
|---|---|---|---|
| Jigsaw 2 | 1.140 | 1 | 1.140 |
| Chainsaw 1 | 483 | 3 | 161 |
| Jigsaw 1 | 456 | 3 | 152 |
| Chainsaw 2 | 24 | 1 | 24 |

A ordem da razão custa 6.456 dólares, segundo o artigo. A de chegada custaria 9.479 [@goljan2021, p. 53]. Refizemos as 24 ordens possíveis. O primeiro número confere, e é o menor de todos. **O segundo não sai de nenhuma das 24.** A ordem em que a tabela lista as melhorias, começando por Jigsaw 1, dá 9.501. A diferença é de 22 dólares e não muda a conclusão. Muda o que se aprende: até um artigo sobre contas defensáveis tem uma conta que o leitor precisa refazer.

O caso é valioso por outro motivo. As autorias dizem com clareza o tamanho dele: quatro itens curtos, valores pequenos, uma prova de conceito [@goljan2021, p. 54]. Duas semanas de reunião para economizar três mil dólares seriam um mau negócio. O método se paga quando a lista é longa ou as perdas são grandes.

Repare também no que ficou de fora. A economia contada é de horas de trabalho de militares. O que essas pessoas fariam com as horas, e o que o software faz no mundo, não entram na coluna. Toda perda por semana é um recorte, e alguém escolheu a tesoura.

## A reunião de uma hora que produz uma fila defensável
Este roteiro é proposta da aula. Ele serve para até doze pedidos já aceitos.

1. **Separe o que tem data (10 min).** Lei, contrato, evento. Esses vão para o calendário, e não para a conta.
2. **Junte o que depende (5 min).** Quem só serve depois de outro entra como um bloco. A conta do bloco está na próxima parte.
3. **Escreva a perda em uma frase antes do número (15 min).** "Toda semana, a central atende 300 ligações que a tela evitaria." Quem não consegue escrever a frase ainda não tem número.
4. **Ponha o número com unidade, dono e data (10 min).** Reais por semana, nome, dia.
5. **Pergunte por quanto tempo a equipe para (10 min).** Quem faz o trabalho responde, sem ver a coluna da perda.
6. **Ordene e leia as pontas (5 min).** O primeiro e o último fazem sentido? Se surpreendem, procure o erro ou a novidade.
7. **Registre as exceções com preço (5 min).** "A entrega passa na frente. Custa 40 mil, e Edu assinou."

O passo 5 tem um motivo. No texto do SAFe, o tamanho é estimado à parte, pelas pessoas que vão entregar [@mattis2021]. A separação dificulta que alguém ajuste a duração até o pedido querido subir. Ela não impede, e por isso o nome de quem estimou fica escrito.

# linhas
## Seis promessas, e o que fazer quando cada uma quebra
A definição trouxe uma lista de hipóteses. Esta é a mesma lista, na ordem em que as equipes costumam tropeçar nela.

| Hipótese | Quebra quando | O que fazer |
|---|---|---|
| todos já chegaram | aparece pedido novo no meio | recalcular com o que **falta**, e não com o tamanho original |
| duração conhecida | só se sabe uma faixa | dividir pela média, e não pelo valor otimista |
| nenhum depende de outro | B só serve depois de A | tratar A e B como um bloco |
| uma equipe | há duas ou mais filas | usar a razão como ponto de partida e testar |
| perda igual toda semana | há data, janela ou perda que acelera | tirar da razão; veja as formas em [aula:atrasocusto] |
| tudo será feito | o tempo acaba antes da lista | escolher o conjunto primeiro |

As quatro primeiras têm resposta com conta. Vamos a elas.

## Trabalho começado: divida pelo que falta
Na semana 10, a equipe de Joana está no meio do cadastro. Ele começou na semana 5 e tem cinco semanas feitas. Chega um pedido novo, que perde 12 por semana e ocupa duas. A razão do pedido é $12/2 = 6$. A do cadastro era 5. Alguém propõe parar.

A conta certa usa o que falta. O cadastro continua perdendo 40 por semana, e agora faltam três semanas: $40/3 = 13{,}3$. Ele ganha. Terminar primeiro custa $40 \times 3 + 12 \times 5 = 180$. Parar custa $12 \times 2 + 40 \times 5 = 224$.

O texto do SAFe diz que o método ignora os custos já gastos. Isso é verdade **quando** o divisor é refeito com o tempo restante. Quem guarda o tamanho original na planilha trata um trabalho quase pronto como se estivesse no zero, e a cada chegada a equipe larga algo pela metade.

A regra tem um efeito agradável: um trabalho em andamento fica mais forte a cada semana, porque o divisor encolhe e a perda não. Terminar o que começou deixa de ser disciplina moral e vira resultado da conta. Ela também diz quando parar: se a estimativa do que falta **cresce**, a razão cai, e o trabalho pode perder o lugar com justiça.

## Duração incerta: a média entra no divisor, e o palpite otimista não
Rui, da infraestrutura, diz que a migração leva "duas semanas, se nada der errado". Metade das vezes dá errado, e ela leva dez. Que número vai no divisor?

Para uma equipe que não interrompe o que começou, a ordem que minimiza o custo médio usa a perda dividida pela duração **média**. O resultado é de Michael Rothkopf, de 1966, e a prova é a mesma troca de vizinhos, feita com médias [@terietmole2023, p. 1]. Aqui, a média é $(2+10)/2 = 6$.

Suponha que a migração e um relatório percam 30 por semana, e que o relatório leve cinco semanas certas. As razões são $30/6 = 5$ e $30/5 = 6$. O relatório vai primeiro, com custo médio de $30 \times 5 + 30 \times 11 = 480$. A migração na frente custaria $30 \times 6 + 30 \times 11 = 510$. Com o palpite de duas semanas, a razão da migração seria 15, e ela iria na frente com folga.

Há um segundo jeito de errar. Calcular a razão de cada cenário, $30/2 = 15$ e $30/10 = 3$, e tirar a média das duas dá 9. Isso também põe a migração na frente. **Tire a média das durações primeiro, e divida depois.** A média de uma divisão pesa demais os cenários curtos.

A consequência é incômoda para quem estima com otimismo: o "se nada der errado" compra posição na fila. Peça a faixa e use o meio dela. Como fazer isso está em [aula:faixa].

## Quando vale espiar um trabalho antes de assumi-lo
A média resolve quando a equipe só descobre a duração no fim. Muitas vezes dá para descobrir antes. Um defeito pode ser bobo e sair em uma semana, ou ser profundo e pedir dez. Depois da primeira semana, já se sabe.

Números inventados: o defeito e uma tela perdem 10 por semana. A tela leva quatro semanas. O defeito leva uma com chance de 50% e dez nos outros casos, com média de 5,5.

| Plano | Custo médio |
|---|---|
| defeito até o fim, depois a tela | 150 |
| tela, depois o defeito | 135 |
| uma semana no defeito; se não saiu, tela; depois o resto | 125 |

O terceiro plano ganha porque a primeira semana do defeito tem 50% de chance de encerrar uma perda de 10. A razão daquela semana é $10 \times 0{,}5/1 = 5$, contra $10/4 = 2{,}5$ da tela. Se o defeito não saiu, a razão do que resta cai para $10/9 = 1{,}1$, e ele volta para o fim.

Essa conta de "melhor trecho inicial" tem nome, **índice de Gittins**, e é ótima quando se conhece a distribuição das durações e se pode interromper sem custo. Ela é a base do experimento judicial que aparece na próxima parte [@bray2016, p. 547-548]. Na prática de uma equipe, vira uma regra de bolso: **investigação curta e com prazo entra na frente quando pode matar o problema.** O prazo é essencial. Uma investigação sem data é o plano da primeira linha com outro nome.

## Dependência: o bloco tem uma razão só
Um pedido pequeno e sem graça pode ser a porta para um pedido valioso. Suponha: A perde 2 por semana e leva três semanas, B perde 40 e leva duas, C perde 12 e leva duas. B só pode começar depois de A. As razões são 0,67, 20 e 6.

Pela razão, B viria primeiro, o que é proibido. Muita equipe então segue a lista e pula o que está travado: faz C, depois A, depois B, e paga 314. O melhor é A, B, C, por 290.

::: teorema O bloco
Se uma sequência $s$ precisa ser feita inteira e sem nada no meio, ela se comporta, na comparação com os vizinhos, como um trabalho de perda $w(s)$ e duração $p(s)$, somadas dentro dela.
:::

::: demonstracao
Troque o bloco $s$ de lugar com um vizinho $k$. Cada trabalho de $s$ passa a terminar $p_k$ mais tarde, o que custa $w(s)\,p_k$. O vizinho $k$ passa a terminar $p(s)$ mais cedo, o que economiza $w_k\,p(s)$. É a mesma diferença da regra de Smith, com as somas no lugar dos valores de um trabalho só.
:::

```svg alt="Duas filas. Na primeira, A e B juntos e depois C, custo 290. Na segunda, C, depois A e B, custo 314" legenda="A largura é a duração. A, sozinho, parece sem importância. Junto com B, ele passa na frente de C."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><text x="20" y="30" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">O bloco vai junto</text><text x="380" y="30" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">custo 290</text><rect x="20" y="42" width="150" height="40" rx="6" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="95.5" y="68" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><rect x="173" y="42" width="99" height="40" rx="6" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="223.0" y="68" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">B</text><rect x="275" y="42" width="99" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="325.0" y="68" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">C</text><rect x="14" y="36" width="261" height="52" rx="9" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="6 5"/><text x="20" y="122" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Pular o que está travado</text><text x="380" y="122" font-size="16" fill="#fb8b8b" text-anchor="end" font-weight="700">custo 314</text><rect x="20" y="134" width="99" height="40" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="70.0" y="160" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">C</text><rect x="122" y="134" width="150" height="40" rx="6" fill="#2a3139" stroke="#a9b7c6" stroke-width="2"/><text x="197.5" y="160" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><rect x="275" y="134" width="99" height="40" rx="6" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="325.0" y="160" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">B</text><text x="200" y="204" font-size="15" fill="#a9b7c6" text-anchor="middle">A abre a porta para B, que perde 40 por semana.</text></svg>
```

O bloco A e B perde 42 e leva cinco semanas: razão 8,4, maior do que os 6 de C. A ideia de tratar uma cadeia como trabalho composto está no livro de sequenciamento, com o método completo para cadeias e árvores [@lenstra2020, p. 101]. Para dependências quaisquer, o problema é difícil no sentido técnico, e a saída prática é testar algumas ordens.

A lição de gestão: **ninguém pede A.** A não tem defensora, porque a perda dela é 2. Quando a lista é ordenada pedido por pedido, o trabalho que destrava os outros fica no fim e parece irrelevante. Pergunte de cada item valioso: "o que precisa existir antes?". A busca pelas dependências está em [aula:dependencia].

O bloco também explica um uso honesto da nota de "abertura de oportunidade" do SAFe. Ela tenta dar a A um pouco do valor de B. Quando B está na mesma lista, montar o bloco é melhor, porque evita contar o valor de B duas vezes.

## Duas equipes: a razão vira um bom palpite
Com mais de uma fila, a regra perde a garantia. Tsuyoshi Kawaguchi e Seiki Kyan estudaram o caso de equipes iguais: a equipe que fica livre pega o próximo da lista ordenada pela razão. Provaram que o custo nunca passa de $(1+\sqrt{2})/2$ do ótimo, ou cerca de 1,21 vez, e que esse limite não pode ser melhorado [@kawaguchi1986].

Um exemplo pequeno mostra a perda. Há duas equipes e três trabalhos com a mesma razão, 1: dois que perdem 1 e levam uma semana, e um que perde 2 e leva duas. Começando pelos pequenos, o custo é $1 + 1 + 2 \times 3 = 8$. Começando pelo grande, é $2 \times 2 + 1 + 2 = 7$. A razão empata os três e não avisa que a ordem importa.

Um limite de 21% no pior caso é uma boa notícia. Significa que, com equipes parecidas, dá para usar a lista e gastar a energia em outra coisa. A garantia supõe que qualquer equipe pega qualquer trabalho. Quando só uma pessoa sabe mexer no pagamento, há uma fila dela e uma fila do resto, e o que está na fila dela precisa ser ordenado à parte. Se essa pessoa é o gargalo de tudo, a duração que conta é o tempo **dela**, e não o do time; veja [aula:restricao].

## Datas: primeiro o calendário, depois a razão
A primeira passada tirou a adequação à lei da conta e testou três lugares para ela. Dá para fazer isso sem testar tudo.

1. Marque os itens com data e a última semana em que cada um pode **começar** sem atrasar.
2. Ordene os demais pela razão.
3. Encaixe cada item com data no lugar mais tarde possível que ainda cumpre o prazo, com uma folga para a duração incerta.

Na loja, a lei leva três semanas e vence na semana 5, então começa no máximo no fim da semana 2. O cupom cabe antes dela, e a entrega não. A ordem sai: cupom, lei, entrega, cadastro, com custo de 1.310, a melhor das três do desafio.

O método é um bom palpite, e não um teorema. Com vários prazos apertados, encaixar um pode estourar outro, e aí se compara mais de uma fila. A folga do passo 3 tem uma conta própria, em [aula:atrasocusto].

Por que não inventar uma razão alta para a lei e deixá-la na mesma lista? Porque a posição sairia certa por acaso. Uma nota grande põe a lei em primeiro, e o cupom espera três semanas sem necessidade: 1.400 em vez de 1.310. Uma restrição diz "até quando". Uma nota só sabe dizer "quanto".

## Dividir bem vale mais do que ordenar bem
A parcela inevitável da loja, 670, só diminui se os trabalhos mudarem. O cadastro ocupa oito semanas e perde 40 até o último dia. Compare três maneiras de dividi-lo, sempre depois do cupom e da entrega. Os números continuam inventados.

| Divisão do cadastro | O que cada parte resolve | Custo da fila |
|---|---|---|
| inteiro | 40 no fim das oito semanas | 950 |
| metade e metade | 20 depois de quatro, 20 depois de mais quatro | 870 |
| primeiro o que mais dói | 25 depois de duas, 15 depois de mais seis | 800 |
| análise e depois construção | 0 depois de duas, 40 depois de mais seis | 950 |

A terceira linha economiza 150, sem mudar a ordem de nada e sem trabalhar uma hora a mais. É mais da metade do que Joana ganhou reordenando a fila de Edu. A quarta linha divide do mesmo tamanho e não economiza nada, porque a primeira parte não faz nenhuma perda parar.

Daí sai a pergunta certa para o item grande que nunca chega a vez: **que pedaço dele, feito em duas semanas, faria mais da metade da perda parar?** Às vezes não existe. Uma migração de banco de dados pode valer zero até o último dia. Nesse caso, a razão baixa é verdadeira, e o trabalho precisa de um lugar reservado, e não de uma nota inflada.

A divisão tem um limite. Se partir o trabalho acrescenta preparação, teste ou implantação, cada parte carrega esse custo. No exercício 5, uma preparação de uma semana por item é suficiente para inverter a ordem.

## Nenhuma outra curva de perda aceita um número por trabalho
Sobra a hipótese da perda constante. Seria bom ter uma fórmula para cada formato: uma para perda que acelera, outra para janela que fecha. Michael Rothkopf e Stephen Smith fecharam essa porta em 1984. Eles provaram que só duas famílias de custo admitem um índice simples por trabalho que dê sempre a ordem ótima: a linear, que é a deste texto, e uma classe de funções exponenciais, ligada ao desconto do dinheiro no tempo [@rothkopf1984].

O resultado é uma vacina. Qualquer fórmula que prometa uma nota por item **e** aceite prazos, janelas, perdas que aceleram e saturam não pode ser ótima em geral. Ela pode ser útil como palpite, e quem a vende deveria dizer isso.

O motivo está na prova da troca. Ela funcionou porque a semana $t$ sumiu da diferença. Se a perda cresce com o quadrado da espera, a $t$ não some, e a resposta a "quem vem primeiro, A ou B?" passa a depender de **quando** a pergunta é feita. Nikhil Bansal, Christoph Dürr, Nguyen Kim Thang e Óscar Vásquez estudam exatamente esse caso, com custo $w_j C_j^{\beta}$. Escrevem que a ordem entre dois trabalhos deixa de ser bem definida, pois varia conforme o lugar deles na fila, e que para $\beta \ne 1$ não se conhece a dificuldade computacional do problema [@bansal2015, p. 1-2].

Para a sua lista, a consequência cabe em uma linha: **quando a perda muda com o tempo, refaça a ordem com o tempo.**

## Uma ficha para contestar cada entrada
A primeira passada termina com Joana escrevendo nomes ao lado dos números. Esta ficha faz o mesmo para os dois lados da divisão. O caso é o da loja.

| Campo | Entrega mais rápida | A pergunta que derruba |
|---|---|---|
| O que se perde, em uma frase | clientes que desistem ao ver "chega em 9 dias" | isso acontece toda semana? |
| Quantidade por semana | 160 desistências, contadas no carrinho | quantas voltam e compram depois? |
| Valor por unidade | R\$ 500 de margem | é margem ou é venda? |
| Perda por semana | R\$ 80 mil | quem refaz a conta em três meses? |
| Parte que a entrega evita | supusemos 100% | quem desiste por preço também está aí? |
| O que faz a perda parar | nada marcado | a promoção de junho acaba com ela? |
| Quanto a equipe fica ocupada | 4 semanas | o que ela faz enquanto espera a transportadora? |
| Faixa da duração | 3 a 7 | qual é a média, e não o mais comum? |
| O que precisa existir antes | nada | o contrato novo está assinado? |
| Quem estimou, e quando | Edu, 5 de janeiro | quem ganha se este número subir? |

Os valores são fictícios. A quinta linha é a que mais corta: se metade das desistências é por preço, os 80 viram 40, e a razão cai de 20 para 10. A ordem da loja não muda, porque o cadastro tem 5. **Contestar uma entrada não é derrubar a ordem.** É descobrir quais entradas a seguram.

A última pergunta não é desconfiança. É a regra que se usa para qualquer testemunha com interesse no caso. Ela vale também para quem conduz a reunião.

# quebre
## Um tribunal mudou só a ordem e ganhou 111 dias por processo
Quase tudo o que se escreve sobre prioridade é relato de quem vende o método. O melhor teste que encontramos veio de um lugar inesperado, a corte trabalhista de segunda instância de Roma, e mudou só a sequência do trabalho.

Cada processo pedia, em média, 2,3 audiências. O costume era marcar uma por vez: terminada a primeira, a segunda ia para o fim da agenda, meses à frente. Robert Bray, Decio Coviello, Andrea Ichino e Nicola Persico modelaram a agenda como a escolha entre muitos trabalhos de duração desconhecida e olharam para os dados. A chance de uma audiência encerrar o caso **crescia** com o número dela: 29% na primeira, 37% na segunda, 45% na terceira, 50% na quarta [@bray2016, p. 548-551]. Um processo já começado estava mais perto do fim do que um novo. Pela lógica do índice, ele deveria passar na frente.

```svg alt="Quatro barras crescentes: 29%, 37%, 45% e 50% de chance de encerrar o caso na primeira, segunda, terceira e quarta audiência" legenda="A chance de terminar cresce a cada audiência. Por isso, continuar um caso aberto vale mais do que abrir outro. Dados do tribunal de Roma, antes da mudança."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="20" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">Chance de a audiência encerrar o caso</text><path d="M26 200H380" stroke="#a9b7c6" stroke-width="2"/><rect x="42" y="113" width="58" height="87" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="71" y="105" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">29%</text><text x="71" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">1ª</text><rect x="130" y="89" width="58" height="111" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="159" y="81" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">37%</text><text x="159" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">2ª</text><rect x="218" y="65" width="58" height="135" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="247" y="57" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">45%</text><text x="247" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">3ª</text><rect x="306" y="50" width="58" height="150" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="335" y="42" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">50%</text><text x="335" y="222" font-size="15" fill="#e6edf3" text-anchor="middle">4ª</text><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">número da audiência</text><text x="200" y="272" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">Quem já começou está mais perto do fim.</text></svg>
```

A partir de janeiro de 2011, seis juízas e juízes passaram a marcar de uma vez todas as audiências previstas para o processo. Outras 44 pessoas continuaram como antes. O estudo acompanhou os dois grupos por anos e comparou a diferença antes e depois.

| Medida | Efeito estimado |
|---|---|
| tempo entre audiências | 48 dias a menos |
| duração do processo | 111 dias a menos, 12% |
| decisões levadas ao tribunal superior | 3,8 pontos percentuais a menos |

Os números estão em [@bray2016, p. 554-555]. A queda nos recursos surpreendeu as próprias autorias. A explicação sugerida pelas pessoas do tribunal foi a memória: com seis semanas entre audiências, em vez de nove meses, quem julgava ainda lembrava do caso [@bray2016, p. 547, 554].

Leia os limites com o mesmo cuidado.

- **Os processos eram sorteados, e as juízas e os juízes não.** A presidente de um dos grupos soube da pesquisa em um seminário, procurou as autorias e convenceu os cinco colegas. O artigo argumenta que o grupo é representativo, porque a composição dele é quase arbitrária [@bray2016, p. 550-551, 556]. Ainda assim, foi um grupo com alguém animado à frente.
- **São seis pessoas.** As autorias embaralharam os grupos 10 mil vezes para ver com que frequência o acaso daria efeitos mais fortes nas duas primeiras medidas. Foram 14 vezes em um modelo e 368 em outro, mais exigente [@bray2016, p. 555-556]. É raro, e não impossível.
- **O ganho é de estoque.** Mudar a ordem não faz ninguém trabalhar mais rápido para sempre. Ela esvazia a fila uma vez, e a duração cai porque a fila ficou menor [@bray2016, p. 552].
- **Ninguém usou perda em dinheiro.** Todos os processos pesavam igual. O experimento testa a metade da razão que fala de duração.

O terceiro ponto merece uma pausa. A diretoria que compra WSJF esperando mais entregas por trimestre vai se decepcionar. A ordem decide **quem espera**. O número de entregas depende da capacidade e do tamanho dos trabalhos.

## Na saúde, ordenar ajuda quem mais precisa e nem sempre encurta a fila
A cirurgia com hora marcada é o lugar em que mais se estudou a ordem de uma lista. Dimuthu Rathnayake, Mike Clarke e Viraj Jayasinghe reuniram os trabalhos de 2014 a 2019 sobre métodos de priorizar pacientes para reduzir a espera. De mais de 5 mil registros sem repetição, sobraram 17 estudos [@rathnayake2021].

O resultado cabe em três frases, e todas servem para uma equipe de tecnologia. Ordenar por necessidade parece dar acesso mais rápido a quem precisa mais. A espera **total** nem sempre cai, como as próprias autorias lembram na introdução. E a prova é modesta: nenhum dos estudos que testaram um método sorteou os grupos, os desenhos eram diferentes demais para uma metanálise, e os resultados são mistos [@rathnayake2021].

A segunda frase parece contradizer a regra de Smith, e não contradiz. A regra promete a menor perda **ponderada**. A lista de cirurgias que põe na frente o caso grave e demorado aumenta a espera média em dias e pode reduzir o sofrimento somado. Quem mede o sucesso da priorização pelo tempo médio de entrega vai concluir que ela piorou as coisas no dia em que ela funcionar.

Escolha a medida antes de mudar a ordem. Se o objetivo é a perda, acompanhe a perda em aberto, que é a altura da escada. Se o objetivo é a espera de cada pessoa, acompanhe a maior espera, e não a média.

## O Oregon fez a divisão, acertou a conta e jogou a lista fora
Em 1990, o estado do Oregon precisava decidir que tratamentos pagaria para pessoas pobres. Uma comissão montou uma lista de pares de doença e tratamento e os ordenou por uma fórmula: o custo dividido pela melhora na qualidade de vida multiplicada pelos anos de benefício. É a razão do WSJF de cabeça para baixo, com a menor na frente.

O escritório de avaliação de tecnologia do Congresso dos Estados Unidos refez o exemplo da otite crônica. O tratamento custava 1.500 dólares, melhorava 0,241 na escala de qualidade de vida e durava 69 anos. A divisão dá uns 90 dólares por ano de vida ajustado [@ota1992, p. 43]. A conta está certa. O que ela carrega é outra história.

| Entrada | De onde veio |
|---|---|
| custo | o ponto médio de 1 de 14 faixas |
| melhora | estimativas de painéis clínicos e uma pesquisa por telefone |
| duração | idade mediana suposta e expectativa de vida fixada em 75 anos |

As origens estão no mesmo relatório [@ota1992, p. 43]. A comissão abandonou a fórmula e ficou com uma lista ordenada por categorias de serviço, por julgamento e por ajustes à mão. Quase um quarto dos pares, 24%, subiu ou desceu pelo menos cem linhas nesse ajuste [@ota1992, p. 76].

Tammy Tengs e colegas compararam as listas com duas réguas. Com os dados de custo e efeito do próprio estado, a lista de 1990 tinha correlação de 0,99: a divisão foi feita direito. Com estimativas da literatura econômica, a correlação era de **−0,08** [@tengs1996]. Lemos o resumo desse estudo. Ele resume em dois números o que esta aula repete: a ordem era fiel às entradas, e as entradas não se pareciam com as de mais ninguém.

```svg alt="Duas barras. A lista de 1990 tem correlação 0,99 com os dados do estado e menos 0,08 com os da literatura econômica" legenda="A mesma lista, medida com duas réguas. A barra cheia diz que a conta foi feita direito. A quase vazia diz que os números que entraram eram outros."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="20" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">Lista de 1990 comparada com</text><text x="20" y="54" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">dados do próprio estado</text><rect x="60" y="66" width="290" height="26" fill="#17202c"/><rect x="60.0" y="66" width="287.1" height="26" rx="4" fill="#34d399"/><text x="394" y="54" font-size="17" fill="#34d399" text-anchor="end" font-weight="700">0,99</text><text x="20" y="112" font-size="15" fill="#a9b7c6" text-anchor="start">a divisão foi bem feita</text><text x="20" y="144" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">estimativas da literatura</text><rect x="60" y="156" width="290" height="26" fill="#17202c"/><rect x="36.8" y="156" width="23.2" height="26" rx="4" fill="#fb8b8b"/><text x="394" y="144" font-size="17" fill="#fb8b8b" text-anchor="end" font-weight="700">−0,08</text><text x="20" y="202" font-size="15" fill="#a9b7c6" text-anchor="start">as entradas não se confirmam</text><path d="M60 60V98M350 60V98M60 150V188M350 150V188" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="4 4"/><text x="20" y="240" font-size="15" fill="#a9b7c6" text-anchor="start">0 = nenhuma relação</text><text x="380" y="240" font-size="15" fill="#a9b7c6" text-anchor="end">1 = mesma ordem</text></svg>
```

O relatório do Congresso aponta uma causa que toda equipe reconhece. Os pares eram largos demais. "Tratamento clínico ou cirúrgico" juntava uma consulta e uma operação, com custos e efeitos muito diferentes sob a mesma linha [@ota1992, p. 78]. É o épico de seis meses com uma nota só. **A razão de um pacote misturado não descreve nenhuma das partes.** Separar vem antes de dividir.

O segundo ensinamento é sobre poder. O ajuste à mão não foi um defeito do processo. Foi o lugar em que as pessoas disseram o que a fórmula não via. O problema, segundo o relatório, é que outra comissão dificilmente chegaria à mesma lista [@ota1992, p. 76]. Quando a sua equipe mudar a ordem, escreva o motivo. A exceção registrada é informação. A silenciosa é favor.

## Um tribunal brasileiro que tinha o tamanho na ficha e não o usou na fila
Ramila Rossa conta, na dissertação que defendeu na Universidade Federal de Santa Catarina, como o Judiciário do estado passou a escolher mudanças no seu sistema de processos. Antes de 2016, a prioridade vinha muitas vezes da conjuntura política ou da posição de quem pedia [@rossa2019, p. 80]. Um subcomitê de magistradas e magistrados levantou os pedidos, classificou todos em duas reuniões de dez horas e indeferiu 74 dos 263 [@rossa2019, p. 70].

O contrato com a empresa permitia, por ciclo, cerca de 150 pontos de função, uma medida de tamanho, com variação de 25%. Para montar a fila, o grupo usou a matriz **GUT**: notas de 1 a 5 para gravidade, urgência e tendência de piora [@rossa2019, p. 70-71]. A ficha de cada pedido trazia a estimativa de tamanho, em um campo próprio [@rossa2019, p. 69-70].

Repare no que aconteceu, e a leitura é da aula. O tamanho estava na ficha e era o recurso escasso do contrato. A fórmula da fila não o usa. Dois pedidos com a mesma nota GUT, um de 10 e outro de 100 pontos, ficam empatados, embora o segundo gaste dois terços do ciclo e faça os outros esperarem o próximo.

As três letras da GUT descrevem bem o numerador. Gravidade é o tamanho da perda. Urgência é o tempo que resta. Tendência é a forma da curva. Falta o divisor. Quem já usa a GUT pode dar um passo sem trocar de método: pôr o tamanho ao lado da nota e perguntar, dos dois primeiros, quanto cada um faz os demais esperarem.

A dissertação também mostra o ganho que não depende de fórmula. A passagem do "quem pediu" para uma ficha igual para todos mudou o que se podia contestar. Ela descreve o processo e não mede se as escolhas melhoraram.

## Quem fica para trás quando a fila é eficiente
A soma das perdas é uma só, e ela não diz em cima de quem caiu. Considere uma lista que recebe, toda semana, um pedido de uma semana que perde 10. Há um pedido antigo, de razão 1. A cada semana, o novo ganha. O antigo **nunca** será feito, e a regra está certa pela própria régua: atendê-lo faria os outros perderem mais.

O direito tratou desse caso. O Código de Processo Civil de 2015 criou uma fila para as decisões judiciais: a ordem em que os processos ficaram prontos, com lista pública na internet. Antes de o código entrar em vigor, outra lei incluiu a palavra "preferencialmente". O artigo traz ainda exceções, entre elas preferências legais e causas urgentes com motivo escrito [@cpc2015, art. 12]. Paulo Victor de Carvalho Mendonça estudou a regra na Universidade de Brasília e a liga à igualdade e à impessoalidade: impedir que alguém escolha processos sem justificar [@mendonca2022, p. 36-37].

Compare as duas filas. A da lei custa mais espera total. Ela compra outra coisa: qualquer pessoa sabe o próprio lugar, e ninguém passa na frente sem deixar rastro. A dissertação sugere que comprar custa trabalho. De 13 gabinetes do Superior Tribunal de Justiça que responderam a um questionário, 7 disseram não ter método sistematizado para cuidar da duração dos processos recém-chegados [@mendonca2022, p. 57-58].

Gente comum também cobra a ordem de chegada. Rongrong Zhou e Dilip Soman propuseram, com três estudos, que a ofensa mais forte em uma fila é ver alguém passar na frente. A desigualdade do tempo de espera só pesa quando a ordem de chegada foi respeitada [@zhou2008, p. 262]. No primeiro estudo, 60 estudantes de Hong Kong imaginaram um pedido de licença que demorou mais do que o de um amigo, sem ninguém furar a fila, e a satisfação caiu [@zhou2008, p. 267-268]. São situações imaginadas por estudantes, e a direção do efeito é o que se aproveita.

Uma tese de doutorado de Amsterdã, de A. El Haji, testou uma saída: e se quem tem pressa **compensasse** quem cede o lugar? No laboratório, as pessoas da fila faziam lances, e o valor pago ficava com as outras. A eficiência da fila subiu com as duas regras testadas. Uma delas tratava a posição como propriedade de quem chegou primeiro. A outra leiloava cada vaga entre todos, e foi ela a considerada mais justa e a preferida por 63% [@elhaji2017, p. 153, 157-158]. O resultado sugere que a ordem de chegada não é sagrada quando quem espera recebe algo por isso.

Dentro de uma empresa, ninguém paga por lugar em dinheiro. Existem moedas parecidas: uma data garantida para quem cedeu, a primeira vaga do ciclo seguinte, uma solução provisória enquanto espera.

::: exemplo O preço de prometer uma data
Na Loja Girassol, o cadastro fica em último. Suponha que ele tenha sido adiado por três ciclos seguidos e que Joana queira garantir que saia agora, em primeiro. A fila cadastro, cupom, entrega custa 1.630, contra 950. A garantia custa 680.

Uma garantia mais fraca, "sai em segundo", com cupom, cadastro, entrega, custa 1.430. Ainda são 480. E dividir o cadastro em dois, com uma primeira parte de duas semanas que já sirva para metade das pessoas, pode custar perto de zero. O número não decide se o cadastro merece a vez. Ele mostra que a terceira ideia precisa ser examinada antes das outras.
:::

## A regra pune o que é grande, e as pessoas aprendem isso
Quem descobre que o divisor manda começa a dividir. Isso é bom quando cada parte serve para alguém. É ruim quando a primeira parte é "análise" e não entrega nada: a perda não para, e a razão dela deveria ser zero.

Três ajustes de quem quer ganhar a fila, todos fictícios e todos conhecidos:

- **Fatiar sem valor.** "Fase 1" ganha uma nota alta e entrega um documento. Pergunta: que perda para no dia seguinte à fase 1?
- **Encolher a duração.** O trabalho entra com duas semanas e fica dez. Pergunta: qual foi a média das últimas cinco estimativas desta área?
- **Somar a perda de todo mundo.** O mesmo cliente insatisfeito aparece em três pedidos. Pergunta: se fizermos o primeiro, o que sobra da perda do segundo?

O texto da empresa que mantém o SAFe dá um conselho que merece leitura dupla: se você quer o seu trabalho priorizado, faça com que seja pequeno e valioso aos olhos de quem usa [@mattis2021]. O conselho é ótimo para o produto. Ele também ensina que o tamanho declarado é uma alavanca.

Há um custo que cai sobre um tipo de trabalho. Manutenção profunda, acessibilidade, segurança e pesquisa costumam ser longas e ter perda difícil de contar. A razão as empurra para o fim, ciclo após ciclo, sem que ninguém tenha decidido abandoná-las. O remédio é não as pôr nessa fila. Reserve uma parte da capacidade antes, como em [aula:alocar], e ordene o que está dentro dela.

## Quando não usar a razão
- **Menos de cinco itens.** Escreva as ordens possíveis e some, ou converse.
- **Tudo cabe no mesmo mês.** A espera evitável é pequena, e a reunião custa mais do que ela.
- **A lista mistura coisas que não competem.** Se equipes diferentes fazem os itens, há várias filas.
- **Risco para pessoas.** Triagem de saúde, segurança do trabalho e obrigação legal têm critérios próprios. Um prazo clínico é uma restrição, e não uma nota alta.
- **A decisão já foi tomada.** A fórmula vai emprestar aparência de método, e o próximo uso honesto perderá força.
- **Ninguém vai conferir.** Se em três meses nenhuma das perdas for medida, a razão premia quem exagera melhor.

# agora
## Exercícios, do aquecimento à demonstração

::: exercicio 1. A oficina de bicicletas
Uma oficina tem uma mecânica e quatro bicicletas. A de entregas perde R\$ 60 por dia parada e leva 2 dias. A de corrida perde R\$ 10 e leva 1. A da creche perde R\$ 45 e leva 3. A de passeio perde R\$ 5 e leva 1. Qual é a ordem, e quanto custa? Quanto disso nenhuma ordem evita?
:::

::: solucao
Razões: entregas $60/2 = 30$; creche $45/3 = 15$; corrida $10/1 = 10$; passeio $5/1 = 5$. As entregas terminam no dia 2, a creche no 5, a corrida no 6 e o passeio no 7. O custo é $120 + 225 + 60 + 35 = 440$ reais.

A parte inevitável é $60 \times 2 + 45 \times 3 + 10 \times 1 + 5 \times 1 = 270$. A ordem responde por 170. Se a creche levar as crianças a pé enquanto isso, a perda dela em reais pode ser zero, e a perda das crianças não. Esse dado precisa aparecer antes da divisão.
:::

::: exercicio 2. Três divisores para o mesmo trabalho
Uma integração pede 6 semanas de trabalho, que duas pessoas da equipe de quatro fazem em 3. Depois, espera 4 semanas por uma homologação externa. Enquanto as duas trabalham nela, as outras duas não conseguem avançar em nada, porque dependem do mesmo ambiente. Que número vai no divisor? E se as outras duas pudessem trabalhar em outra coisa?
:::

::: solucao
O divisor é 3: durante três semanas, nada mais anda. Não é 6, que é esforço, nem 7, que é agenda.

Se as outras duas pessoas podem avançar em outro item, há duas filas, cada uma com duas pessoas. O divisor continua 3 dentro da fila dessa dupla. Na fila da outra, a integração não aparece. O exercício mostra que o divisor não é uma propriedade do trabalho. É uma propriedade do trabalho **naquela organização**. Separar os ambientes muda a prioridade de tudo sem tocar em nenhuma estimativa.
:::

::: exercicio 3. Parar ou terminar?
Um relatório perde 24 por semana e foi estimado em 6 semanas. A equipe já trabalhou 4 e agora diz que faltam 5. Chega um pedido que perde 18 e leva 3. Terminar ou trocar? O que você diria se faltassem as 2 semanas do plano?
:::

::: solucao
Com 5 semanas restantes, a razão do relatório é $24/5 = 4{,}8$, e a do pedido é $18/3 = 6$. Trocar custa $18 \times 3 + 24 \times 8 = 246$. Terminar custa $24 \times 5 + 18 \times 8 = 264$. Trocar ganha por 18, se retomar o relatório não custar nada. Uma única semana perdida na retomada apaga o ganho, porque cada semana a mais no relatório custa 24.

Se faltassem 2, a razão seria 12, e terminar ganharia. As 4 semanas gastas não entram em nenhuma das contas. O que entrou foi a **notícia** de que falta mais do que se pensava.
:::

::: exercicio 4. O bloco e a porta
Cinco pedidos: L perde 1 e leva 2 semanas, e libera M, que perde 30 e leva 3. N perde 16 e leva 2. O perde 9 e leva 1. P perde 4 e leva 4. Ache a melhor ordem.
:::

::: solucao
O bloco L, M perde 31 e leva 5: razão 6,2. As outras são O 9, N 8 e P 1. A ordem é O, N, L, M, P.

Terminam nas semanas 1, 3, 5, 8 e 12. Custo: $9 + 48 + 5 + 240 + 48 = 350$. Compare com o bloco na frente: L 2, M 5, O 6, N 8, P 12, que custa $2 + 150 + 54 + 128 + 48 = 382$.

Se alguém tivesse montado a lista sem o bloco, L teria razão 0,5 e ficaria em último, e M, o pedido mais valioso, sairia junto com ele no fim: O, N, P, L, M custa $9 + 48 + 28 + 9 + 360 = 454$. A diferença de 104 é o preço de não perguntar o que M precisa.
:::

::: exercicio 5. Prove a versão com tempo de troca
Suponha que toda vez que a equipe começa um trabalho ela perca $s$ semanas para se preparar, o mesmo $s$ para todos. A regra muda? E se a preparação só existir quando se muda de cliente, e houver dois trabalhos do cliente X e dois do Y?
:::

::: solucao
Com $s$ igual para todos, cada trabalho passa a ocupar $p_j + s$. O problema é o mesmo, com outra duração, e a prova da troca vale sem mudança. A regra usa $w_j/(p_j+s)$. A ordem **pode** mudar: com $s = 0$, um trabalho de perda 6 e uma semana (6) vence um de perda 20 e quatro semanas (5). Com $s = 1$, viram $6/2 = 3$ e $20/5 = 4$, e a ordem se inverte. Preparação cara favorece os trabalhos grandes.

Com preparação por cliente, a troca de vizinhos deixa de ser local. Trocar dois trabalhos pode criar ou eliminar uma preparação, e isso empurra todos os que vêm depois. A independência que permitia um número por trabalho acabou. Com quatro trabalhos, há 24 ordens, e testar é a resposta certa.
:::

::: exercicio 6. Quanto vale a informação da ordem?
Mostre que, com dois trabalhos, o que se perde por errar a ordem é $\lvert w_1 p_2 - w_2 p_1 \rvert$. Depois, use a tabela da Kessel Run para dizer quanto valeria uma semana de discussão entre Chainsaw 1 e Jigsaw 1.
:::

::: solucao
Na ordem 1, 2, o custo é $w_1p_1 + w_2(p_1+p_2)$. Na ordem 2, 1, é $w_2p_2 + w_1(p_1+p_2)$. A diferença é $w_2p_1 - w_1p_2$. O módulo dela é o preço do erro.

Para o par: $\lvert 483 \times 3 - 456 \times 3 \rvert = 81$ dólares. A lista inteira perde $1.140 + 483 + 456 + 24 = 2.103$ dólares por semana enquanto ninguém trabalha. Uma semana de discussão custaria 26 vezes o que ela poderia economizar. Escolha qualquer uma e comece.
:::

## Um caso de qualificação: a central de regulação da Serra Azul
::: exercicio 7. Cinco pedidos, uma equipe e uma auditoria
O consórcio de saúde da Serra Azul é fictício, e todos os números foram inventados. Uma equipe de tecnologia atende nove municípios. As perdas estão em milhares de reais por semana.

- **Agenda única.** Evita consultas perdidas: 36, medidos em três municípios e estendidos aos nove. Ocupa 6 semanas; a equipe diz "entre 4 e 12".
- **Cadastro limpo.** Perda própria de 3. Ocupa 2. A agenda única não funciona sem ele, e a responsável pelo pedido da agenda não sabia disso.
- **Painel da secretaria.** 25, segundo a secretaria, sem fonte. Ocupa 2. A secretária preside o consórcio.
- **Aviso de exame alterado.** Hoje o resultado grave chega ao posto dois dias depois. Ocupa 1. Ninguém quis dar um valor em reais. São cerca de 15 pessoas por semana.
- **Relatório da auditoria.** Sem perda até a semana 9; depois, suspensão de um repasse de 400. Ocupa 2.

A consultoria entregou esta fila, pela nota do SAFe: painel, agenda, aviso, relatório, cadastro. Escreva a sua recomendação em uma página. Trate da ordem, do que está errado na lista recebida, do que você mudaria se cada número suspeito caísse e de quem precisa ser ouvido antes.
:::

::: solucao Uma resposta defensável, comentada
**O que está errado na lista.** Ela é impossível: a agenda vem antes do cadastro que a sustenta. Ela põe o relatório nas semanas 10 e 11, depois do prazo: painel 2, agenda 8, aviso 9, relatório 11. E ela trata o aviso de exame como um pedido qualquer.

**O aviso.** Não recebe preço. Ele vai primeiro porque ocupa uma semana e trata de um risco para pessoas. O custo de pô-lo na frente é uma semana de espera de todos os outros: $36 + 3 + 25 = 64$ mil, se o número do painel for verdadeiro. Esse valor aparece no texto, e a direção clínica assina a urgência. Se alguém considerar 64 mil muito, a conversa é sobre isso, e não sobre uma nota.

**O bloco.** Cadastro e agenda, juntos, perdem 39. A duração da agenda não é 6. Com "entre 4 e 12", uma média de 7 é razoável. O bloco ocupa 9, e a razão é $39/9 = 4{,}3$.

**O painel.** Razão $25/2 = 12{,}5$ com o número da secretaria. Ele perde para o bloco se a perda verdadeira for menor do que $4{,}3 \times 2 = 8{,}7$, um terço do que foi dito. A pergunta a fazer: que decisão a secretaria tomou no último mês que o painel teria mudado?

**O relatório.** Precisa começar até a semana 7. Depois do aviso e do painel, a equipe está na semana 3. O bloco inteiro termina na 12 e estoura o prazo. O relatório tem de entrar antes da agenda ou no meio do bloco.

**A ordem.** Aviso (1), painel (3), cadastro (5), relatório (7), agenda (14). Pôr o relatório entre o cadastro e a agenda atrasa a agenda em duas semanas, a 36 cada: 72 mil para proteger 400 mil. O relatório termina na 7, com duas semanas de folga. Deixá-lo para começar na 7 exigiria interromper a agenda no meio.

**Se os números caírem.** Se o painel valer 5, ele vai para o fim, e o resto adianta duas semanas. Se a agenda valer 20 e não 36, o bloco cai para 2,6 e continua antes do painel de 5, que tem 2,5, por muito pouco: é empate. Se o cadastro puder servir a três municípios antes, a agenda também pode, e o bloco se divide.

**Outra resposta que se sustenta.** Cadastro logo depois do aviso, painel depois do relatório. Custa mais pela conta com o 25, e faz sentido para quem não aceita gastar duas semanas em um número sem fonte. A pessoa precisa dizer que está apostando que o painel vale menos de 9, e não que ele "não é estratégico".

**Quem ouvir.** Os postos que recebem o exame atrasado; os seis municípios em que a perda da agenda foi suposta; a pessoa que limpará o cadastro; a secretária, com a pergunta da decisão, e em particular.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Viabilidade | repete a lista | vê o cadastro antes da agenda | monta o bloco e recalcula a razão dele |
| Prazo | dá nota alta ao relatório | põe antes da semana 9 | calcula o preço da proteção e a folga |
| Entradas | aceita 36 e 25 | aponta os números sem fonte | diz com que valor cada um muda a ordem |
| Pessoas | esconde o aviso na lista | tira o aviso da conta | mostra o custo de priorizá-lo e quem assina |
| Poder | ignora quem preside | menciona o conflito | propõe uma pergunta que a secretária pode responder |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em uma organização que ordena pedidos por WSJF, a perda por semana estimada se confirma depois da entrega?

**Método.** Estudo retrospectivo com todos os pedidos entregues em um ano, e também com os que foram recusados ou caíram da lista. Antes de olhar os resultados, registre para cada pedido a frase da perda, o valor estimado, quem estimou e a fonte que confirmaria o valor.

**Dado.** Quando a frase aponta para um registro, como ligações, devoluções ou horas, meça oito semanas antes e oito depois. Quando não aponta, conte isso como resultado: a fração de perdas que ninguém pode conferir.

**Análise.** Compare as **ordens**, e não só os valores. Quantos pares trocariam de lugar com a perda medida? Quanto custou a diferença, pela fórmula da troca? Mostre cada pedido como um ponto.

**Ameaças à validade.** O que melhora depois da entrega pode ter melhorado por outro motivo; use uma série mais longa quando existir. Pedidos com perda fácil de medir são diferentes dos outros. E quem estimou pode influenciar a medição, então duas pessoas conferem em separado.

**Cuidado.** O relatório fala de tipos de perda, e nunca de quem acertou ou errou. Sem esse acordo por escrito, a próxima rodada de estimativas será feita para não perder o emprego.

# lembrar
## O que está firme e o que é aposta
**Firme.** Com uma equipe, trabalhos prontos e perda constante, a razão dá a melhor ordem. É um teorema, com prova de meia página. O divisor é o tempo em que a fila fica parada. Fora da família linear e da exponencial, nenhuma nota por item é sempre ótima.

**Bem apoiado.** Terminar o que está perto do fim encurta a fila. Há teoria e um experimento de campo, em um tribunal, com seis pessoas no grupo tratado.

**Aposta.** Que usar WSJF em uma empresa de software melhore resultados. Não encontramos, nesta busca, um estudo com grupo de comparação que o mostre. Achamos relatos de quem aplica e uma prova de conceito com quatro itens.

## Problemas em aberto, e como investigar cada um
::: aberto Quanto tempo gastar aprendendo a perda antes de ordenar?
Dabeen Lee e Milan Vojnovic tratam do caso em que o custo de espera é desconhecido e aparece aos poucos, enquanto os trabalhos aguardam. A política que analisam começa com uma fase curta, em que troca de trabalho para observar, e depois se compromete com a ordem estimada. Eles medem o arrependimento, que é a diferença para quem soubesse tudo desde o começo, e mostram limites que quase se encontram [@lee2022, p. 1, 4]. **O que falta:** trocar custa caro para gente, e a equipe influencia o que observa. **Como investigar:** registrar, em uma equipe, a perda semanal de cada pedido em espera por três meses e simular em que semana a ordem deixou de mudar. **Ameaça:** medir a perda faz as pessoas agirem sobre ela. **O que mudaria a prática:** se a ordem se estabiliza em uma semana, meses de estimativa são desperdício.
:::

::: aberto A ordem resiste a durações estimadas mal?
Benjamin Moseley e colegas buscam políticas que continuem boas quando as distribuições de duração são previsões imperfeitas, e não a verdade [@moseley2025]. Lemos o resumo. **O que falta:** levar o resultado para filas em que não se pode interromper e em que os erros têm direção, porque quase sempre se estima para menos. **Como investigar:** refazer a fila de um ano passado com as durações reais e calcular o custo da diferença. **Ameaça:** só ficaram registrados os trabalhos feitos.
:::

::: aberto Que regra de justiça as pessoas aceitam em uma fila de trabalho?
Os estudos que lemos usam filas de atendimento e estudantes [@zhou2008; @elhaji2017]. Em uma empresa, o "lugar" é de um pedido, e quem espera é uma área com poder desigual. **Como investigar:** apresentar a mesma lista a pessoas de áreas diferentes, ordenada pela razão, por chegada e pela razão com data máxima, e pedir que escolham antes de saber onde o pedido delas ficou. **Ameaça:** escolher em um questionário não é perder a vez. **O que mudaria a conclusão:** se a data máxima for aceita quase por todos, ela vale o preço que custa.
:::

## O que faria esta aula mudar de ideia
**"Divida pelo tempo ocupado."** A regra supõe que a equipe para em um trabalho por vez. Em equipes que andam bem com dois itens em paralelo, por falta de tarefas divisíveis, o tempo ocupado é difícil de definir, e a ordem de início importa menos do que o limite de itens abertos.

**"Tire a obrigação da conta."** Supõe que a data é real. Se a multa for pequena e negociável, ela é um custo como os outros, e a lei vira um degrau que entra na soma. Quem decide isso é a área jurídica.

**"Estime em dinheiro quando puder."** Se um estudo mostrasse que notas e reais levam à mesma ordem na sua área, as notas seriam a escolha certa, por custarem menos.

## Leve isto para a segunda-feira
Pegue a lista atual da sua equipe e faça cinco perguntas sobre os três primeiros itens:

1. Que perda para no dia seguinte à entrega? Complete a frase com uma quantidade.
2. Por quantas semanas ninguém mais avança por causa deste item?
3. O que precisa existir antes, e onde isso está na lista?
4. Quem perde com a posição do último item, e essa pessoa sabe?
5. Se trocássemos o primeiro e o segundo, quanto custaria?

A quinta pergunta costuma surpreender. Se a resposta for "quase nada", a discussão pode acabar, e o trabalho pode começar. Como saber se a diferença é real está na aula seguinte, [aula:wsjfconta].
