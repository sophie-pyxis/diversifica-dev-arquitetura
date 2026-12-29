# ideia
## O contador mede uma coisa, e a pergunta era outra
Na primeira passada, a folha de Edson dizia que Nina tinha caído 40%. A conta estava certa. O erro foi tomar a contagem de tarefas pela resposta a "quanto Nina contribui?". São perguntas em degraus diferentes.

| Degrau | O que se vê | Na seguradora | Quem percebe primeiro |
|---|---|---|---|
| **Atividade** | O que a pessoa fez com as mãos | Linhas escritas, gravações, mensagens | O sistema |
| **Produto** | O que ficou pronto | Tarefas fechadas | O quadro do time |
| **Efeito** | O que mudou para alguém | Um sinistro pago em 1 dia, e não em 3 | Quem usa |
| **Efeito nos outros** | O que os colegas passaram a conseguir | Leila faz em 4 horas o que fazia em 6 | A própria Leila |

Quanto mais alto o degrau, mais barato contar e mais longe do que importa. O último é o que a folha de Edson não tem.

::: definicao Produtividade, nesta aula
Resultado que alguém valoriza, dividido pelo que foi gasto para obtê-lo. O denominador, horas ou dinheiro, costuma ser conhecido. A dificuldade mora no **numerador**: em trabalho de conhecimento, o resultado raramente vem em unidades iguais, e raramente é de uma pessoa só.
:::

As duas dificuldades são distintas, e cada uma derruba a contagem por um lado. Se as unidades não são iguais, somar tarefas é somar ovos com elefantes. Emerson Murphy-Hill e colegas, em um artigo de pesquisadores do Google e de outras empresas, dão o exemplo dos dois lados: uma pessoa produtiva pode consertar em uma linha um defeito difícil de achar, e uma improdutiva pode inflar as linhas à vontade [@murphyhill2021, p. 2]. Se o resultado é de várias pessoas, a conta fica pior: falta dizer **quanto dele é de quem**. Esta aula trata sobretudo da segunda, porque ela é menos conhecida e não se resolve com um contador melhor.

## Três jeitos de responder "quanto é de Nina?"
Volte à semana das 12 horas de ajuda. O time entregou 25,5. Existem ao menos três maneiras defensáveis de dizer a parte de Nina.

**Pelo contador.** Nina fechou 3 tarefas. Cada colega fechou 7,5.

**Pela falta que faz.** Se Nina não estivesse, os três colegas voltariam a 5 cada um, e o time entregaria 15. Com ela, 25,5. A diferença é 10,5.

**Pela média das ordens de chegada.** Imagine o time se formando uma pessoa por vez, em todas as ordens possíveis, e anote quanto cada chegada acrescenta. A média dessas contas é o **valor de Shapley**, da teoria dos jogos. Para Nina, dá 7,25, e para cada colega, 6,08. O programa que confere isso está adiante.

```svg alt="Três pares de barras. Pelo contador, Nina 3 e cada colega 7,5. Pela média das ordens, Nina 7,25 e cada colega 6,08. Pela falta que faz, Nina 10,5 e cada colega 7,5" legenda="A barra amarela é Nina; a azul, cada colega. Só na primeira pergunta ela fica atrás, e é a única que o quadro responde."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">pelo contador</text><text x="388" y="24" font-size="15" fill="#a9b7c6" text-anchor="end">quantas tarefas ela fechou?</text><rect x="100" y="32" width="66" height="22" rx="4" fill="#facc15"/><rect x="100" y="58" width="165" height="22" rx="4" fill="#6aaeff"/><text x="92" y="49" font-size="15" fill="#facc15" text-anchor="end">Nina</text><text x="92" y="75" font-size="15" fill="#6aaeff" text-anchor="end">colega</text><text x="174" y="49" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">3</text><text x="273.0" y="75" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">7,5</text><text x="12" y="112" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">pela média das ordens</text><text x="388" y="112" font-size="15" fill="#a9b7c6" text-anchor="end">o que cada chegada soma?</text><rect x="100" y="120" width="160" height="22" rx="4" fill="#facc15"/><rect x="100" y="146" width="134" height="22" rx="4" fill="#6aaeff"/><text x="92" y="137" font-size="15" fill="#facc15" text-anchor="end">Nina</text><text x="92" y="163" font-size="15" fill="#6aaeff" text-anchor="end">colega</text><text x="267.5" y="137" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">7,25</text><text x="241.76" y="163" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">6,08</text><text x="12" y="200" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">pela falta que faz</text><text x="388" y="200" font-size="15" fill="#a9b7c6" text-anchor="end">quanto cai se ela sai?</text><rect x="100" y="208" width="231" height="22" rx="4" fill="#facc15"/><rect x="100" y="234" width="165" height="22" rx="4" fill="#6aaeff"/><text x="92" y="225" font-size="15" fill="#facc15" text-anchor="end">Nina</text><text x="92" y="251" font-size="15" fill="#6aaeff" text-anchor="end">colega</text><text x="339.0" y="225" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">10,5</text><text x="273.0" y="251" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">7,5</text><text x="200" y="290" font-size="15" fill="#a9b7c6" text-anchor="middle">a mesma semana, três perguntas</text></svg>
```

Os três números usam a mesma semana e põem Nina em lugares opostos: última pelo contador, primeira pelos outros dois. Nenhum está errado como conta. Eles respondem a perguntas diferentes, e a do contador, "quantas tarefas passaram pelo nome dela?", é a única que ninguém tinha feito.

Repare em um incômodo. Se somarmos a falta que cada um faz, o total passa do que o time entregou: 10,5 de Nina mais 7,5 de cada colega dá 33, e o time fez 25,5. Quando as pessoas se ajudam, as partes "se somam" em mais do que o todo. A frase "ela é responsável por 40% da entrega" não tem, nesse caso, um sentido único.

## Contar linhas já foi razoável, e a crítica é quase tão velha quanto
Contar linhas não nasceu de má gestão. Quando programar era preencher cartões, com pouca variação de linguagem, a linha era uma aproximação de tamanho, como a página é para quem traduz. O problema começou quando a medida do **programa** virou medida da **pessoa**.

Em 2 de dezembro de 1988, em Austin, Edsger Dijkstra escreveu que medir a produtividade de quem programa em linhas por mês é uma unidade cara, porque incentiva código insípido. E foi além: se for para contar linhas, que se contem como **linhas gastas**, e não produzidas. O costume lança a conta no lado errado do livro [@dijkstra1988]. A imagem é contábil e exata. Cada linha terá de ser lida, testada e mantida por alguém. Ela é custo.

Uma história de 1982 mostra a mesma ideia em ação. Andy Hertzfeld, que trabalhava na Apple, conta que a gerência do projeto Lisa passou a pedir, toda sexta-feira, um formulário com as linhas que cada pessoa escrevera na semana. Bill Atkinson tinha acabado de reescrever o cálculo de regiões da biblioteca gráfica: ficou quase seis vezes mais rápido e uns dois mil linhas menor. No campo das linhas, ele escreveu **−2000**. Algumas semanas depois, pararam de pedir que preenchesse [@hertzfeld1982]. É uma lembrança contada por um colega, e não um estudo. Fica como a versão de carne e osso do último lugar de Nina no ranking.

## O que fica com as aulas vizinhas
A regra geral sobre medida que vira alvo, com as provas, é de [aula:goodhart]. O que medir no lugar, no nível do time, é de [aula:metricaspessoas]. Como avaliar pessoas com evidência é assunto de [aula:expectativa], [aula:viesavaliar] e [aula:calibrar], e como cada uma pode mostrar o próprio efeito, de [aula:impacto]. Números que impressionam sem decidir nada estão em [aula:vaidade]. Esta aula fica com uma pergunta só: **o que acontece quando se conta por pessoa um trabalho que é feito em conjunto?**

# imagine
## O placar acerta no gol e engana sobre o campeonato
**Onde acerta.** O gol é um fato, e alguém chutou. O contador individual também não mente: Nina fechou três tarefas. A injustiça aparece quando o último toque passa a valer pelo caminho inteiro da bola. A analogia mostra ainda por que o prêmio por chute estraga o jogo. O chute de longe é bom para o contador de chutes e ruim para o time, e quem está em campo sabe disso enquanto chuta.

**Onde engana.** O futebol tem regras que o escritório não tem. Todos veem o jogo inteiro, os times têm o mesmo tamanho, o resultado sai em noventa minutos. Em um time de sistemas, o desarme pode ter acontecido há oito meses, em uma revisão de que ninguém lembra. E no futebol o adversário está do outro lado. Um ranking interno põe o adversário **dentro** do próprio time.

**O que esconde.** O esporte já tentou resolver isto com mais dados. Peter Arcidiacono, Josh Kinsler e Joseph Price usaram o basquete profissional, onde quase tudo é registrado e os grupos em quadra mudam o tempo todo, e estimaram que facilitar o jogo dos outros tem papel importante na produção do time. Mesmo ali, o salário acompanhava sobretudo a produção própria, com pouco peso para esse efeito nos colegas [@arcidiacono2017]. Se quem tem câmeras, estatística e milhões em jogo ainda paga pelo último toque, a folha de Edson está em companhia numerosa.

# preveja
## Quem lidera acha que já sabe o que o contador vai dizer
Edson olhou a folha e previu cansaço ou proposta de emprego. Previu com calma e errou. A surpresa é comum também entre quem lidera de perto.

Na superintendência de informática da Universidade Federal do Rio Grande do Norte, quatro pessoas que lideravam projetos tinham de definir, todo mês, uma gratificação individual para quem programava. Jalerson Lima, Christoph Treude, Fernando Figueira Filho e Uirá Kulesza calcularam cinco medidas para 48 pessoas durante doze semanas e mostraram os números a sete lideranças. Duas delas não souberam explicar por que alguém do próprio time aparecia com tantas linhas [@lima2015, p. 2]. Outra perguntou por que a mesma pessoa faz mil linhas em uma semana e sessenta e quatro na outra. O número não respondeu a nenhuma das duas. Ele **abriu** a pergunta, e esse talvez seja o melhor uso dele.

## Escrever muito e sentir que rendeu quase não andam juntos
Uma previsão comum entre quem programa: "nos dias em que produzo mais código, sou mais produtiva". No Google, Murphy-Hill e colegas cruzaram 3.344 respostas sobre a frequência com que a pessoa se sente muito produtiva com duas contagens: linhas alteradas e mudanças aceitas. As duas acompanhavam a sensação, e as mudanças mais do que as linhas. Só que explicavam **menos de 3%** da variação [@murphyhill2021, p. 4].

Os outros 97% não são mistério nem erro puro. Quando o mesmo grupo perguntou, em três empresas, o que mais se associa a sentir-se produtiva, os primeiros lugares ficaram com o entusiasmo pelo trabalho, o apoio dos colegas a ideias novas e o retorno útil sobre o próprio desempenho [@murphyhill2021, p. 1]. Sensação também não é resultado, e a próxima seção mostra quanto as duas podem se separar.

## Até quem faz o trabalho erra a própria velocidade
No primeiro semestre de 2025, o instituto METR sorteou 246 tarefas reais de 16 pessoas muito experientes em projetos de código aberto: em algumas, podiam usar inteligência artificial; em outras, não. Antes, elas previram ganhar 24% de tempo. Depois de terminar, estimaram ter ganhado 20%. O relógio marcou 19% **a mais** [@becker2025, p. 1].

O número envelheceu depressa, e a honestidade do instituto ajuda. Em fevereiro de 2026, os autores contaram que a repetição do estudo apontava para ganho, com intervalos que incluíam zero, e que não confiavam nela, porque muita gente já se recusava a trabalhar sem a ferramenta [@metr2026]. Não use os 19% como retrato de hoje. O que permanece é outra coisa: a distância de quase 40 pontos entre o que pessoas competentes **sentiram** e o que o relógio marcou. Perguntar "você produziu mais?" também não substitui o contador quebrado.

## Quem ficou em primeiro este mês ficará no mês que vem?
Esta é a previsão que sustenta todo ranking. Magne Jørgensen, do instituto Simula, em Oslo, reuniu dados raros para testá-la: grupos de profissionais que resolveram **as mesmas** tarefas de programação, uma por uma, com o tempo anotado. Nos dois conjuntos em que cada pessoa fez várias tarefas, um com 20 pessoas e outro com 494, ele separou a variação entre pessoas da variação de cada uma consigo mesma. Entre 36% e 37% ficava **dentro** da pessoa [@jorgensen2023, p. 11-12].

Dito de outro modo: mais de um terço do que parece talento em uma tarefa isolada é o dia, o tipo de problema ou a sorte de ter visto algo parecido na semana anterior.

No trabalho comum o sinal é mais fraco. John Flournoy, Carol Lee, Maggie Wu e Catherine Hicks analisaram o tempo entre abrir e fechar um chamado para mais de 11 mil pessoas em 216 organizações. Encontraram associações pequenas com dias de código por semana e com colaboração, e uma variação sem explicação, grande tanto entre pessoas quanto na mesma pessoa de um mês para o outro. A conclusão é que uma observação isolada informa pouco sobre o desempenho típico [@flournoy2025, p. 1-2].

Se o ranking mensal da sua equipe quase não muda, desconfie também: ele pode estar medindo o **tipo** de tarefa que cada pessoa recebe, e não a pessoa.

# rodar
## Dois mundos com a mesma folha
A conversa de Edson terminou bem porque Leila entrou na sala por acaso. Sem ela, haveria algum jeito de descobrir a ajuda olhando melhor para o quadro? Não, e isso se prova.

::: teorema O quadro individual não identifica a contribuição
Existem duas situações com exatamente as mesmas contagens por pessoa nas quais a falta que a mesma pessoa faria é diferente. Logo, nenhuma fórmula que use só essas contagens consegue calcular a contribuição.
:::

::: demonstracao
**Mundo A.** É o caso da seguradora. Nina ajuda 12 horas. Contagens: 3 para ela e 7,5 para cada colega. Sem Nina, os colegas fazem 5 cada um. A falta que ela faz é $25{,}5 - 15 = 10{,}5$.

**Mundo B.** Os três colegas são mais experientes e fazem 7,5 cada um sem ajuda nenhuma. Nina pegou tarefas longas e fechou 3. Contagens: 3 para ela e 7,5 para cada colega. Sem Nina, eles continuam em 7,5. A falta que ela faz é $25{,}5 - 22{,}5 = 3$.

As contagens são idênticas. Uma fórmula que recebe as mesmas entradas devolve a mesma saída, e a resposta certa é 10,5 em um mundo e 3 no outro. Ela erra em pelo menos um.
:::

O resultado vale para qualquer sofisticação aplicada às mesmas contagens: médias, pesos, tendências, aprendizado de máquina. O que falta não é conta. É **informação sobre o que uma pessoa muda nas outras**, e ela só existe em dois lugares: em quem foi ajudado e em períodos em que alguém esteve fora. Leila era o dado que faltava.

## A média das ordens, conferida
O valor de Shapley costuma ser apresentado como a divisão justa. Vale ver de onde ele sai e o que ele supõe. A função `equipe` diz quanto cada grupo entregaria. O que muda se a ajuda de Nina render só meia tarefa a mais por colega?

```python rodar
from itertools import permutations

PESSOAS = ["Nina", "Leila", "Otto", "Rui"]


def equipe(grupo):
    colegas = len(grupo - {"Nina"})
    if "Nina" not in grupo:
        return 5 * colegas
    if colegas == 0:
        return 5
    return 3 + 7.5 * colegas


def shapley():
    soma = dict.fromkeys(PESSOAS, 0)
    ordens = list(permutations(PESSOAS))
    for ordem in ordens:
        presentes = set()
        for pessoa in ordem:
            antes = equipe(presentes)
            presentes = presentes | {pessoa}
            soma[pessoa] += equipe(presentes) - antes
    return {p: round(s / len(ordens), 2) for p, s in soma.items()}


todos = set(PESSOAS)
falta = {p: equipe(todos) - equipe(todos - {p}) for p in PESSOAS}
print("média das ordens:", shapley())
print("falta que faz:   ", falta)
```

As partes da primeira linha somam 25,5, com arredondamento. As da segunda somam 33. A primeira divide o total sem sobra; a segunda diz o que se perde quando cada pessoa sai, e perdas assim não precisam somar o total.

Agora o aviso. Para usar essa conta de verdade, alguém teria de saber quanto **cada grupo possível** entregaria. Com quatro pessoas são 15 grupos, e a seguradora só observou um. Com dez, seriam 1.023. A função do programa foi inventada, como todo o caso. O valor de Shapley é uma ótima ferramenta para **pensar** na contribuição e uma péssima promessa de software. Se um fornecedor disser que calcula a contribuição justa de cada pessoa a partir do repositório, pergunte de onde vieram os outros 1.022 grupos.

## Otto tinha razão: levada ao fim, a suposição fica absurda
O caso supõe que cada 6 horas de ajuda tiram 1 hora de cada tarefa dos colegas. Continue a conta que Edson parou em 12 horas.

| Horas de ajuda | Nina | Cada colega | Time | Se a tarefa nunca cair abaixo de 4 h |
|---|---|---|---|---|
| 0 | 5 | 5 | 20 | 20 |
| 6 | 4 | 6 | 22 | 22 |
| 12 | 3 | 7,5 | 25,5 | 25,5 |
| 18 | 2 | 10 | 32 | 24,5 |
| 24 | 1 | 15 | 46 | 23,5 |
| 30 | 0 | 30 | 90 | 22,5 |

Na quarta coluna, Nina ajuda a semana inteira, cada colega resolve em 1 hora o que levava 6, e o time entrega 90. Ninguém acredita nisso. A suposição servia para poucas horas e foi esticada até quebrar. Na quinta, há um piso: abaixo de 4 horas não se faz a tarefa, por melhor que seja a ajuda. A curva sobe, chega ao topo em 12 horas e desce.

O piso de 4 horas é tão inventado quanto o resto. O que se aproveita é a forma. **A contribuição de quem ajuda tem um máximo**, e ele fica no meio, não na ponta. Quem conclui do caso que Nina deveria só ajudar comete o erro de Edson ao contrário: troca um número simples por outro. Na prática, o topo aparece quando os colegas deixam de melhorar com mais ajuda, e quem percebe primeiro são eles.

## "Dez vezes melhor" depende de quanta gente se compara
A frase mais famosa sobre produtividade individual compara a melhor pessoa com a pior. Essa razão tem um defeito que não depende de dado nenhum: ela só pode crescer quando mais gente entra.

::: lema A razão entre o maior e o menor nunca diminui
Seja $r(S) = \max S / \min S$ para um grupo $S$ de tempos positivos. Se $S \subseteq T$, então $r(S) \le r(T)$.
:::

::: demonstracao
Todo tempo de $S$ está em $T$. Logo $\max S \le \max T$ e $\min S \ge \min T > 0$. Dividindo o menor numerador pelo maior denominador, $\max S/\min S \le \max T/\min T$.
:::

Para ver o tamanho do efeito, o programa sorteia tempos de uma população fixa em que a metade lenta leva, no meio dela, o **dobro** do tempo da metade rápida. Essa diferença de dois para um é a que Lutz Prechelt encontrou como típica em dezenas de experimentos, como a parte seguinte conta. As pessoas nunca mudam. Muda só quantas são comparadas.

```python rodar
import math
import random
from statistics import median

sorteio = random.Random(7)
DISPERSAO = math.log(2) / (2 * 0.6745)


def razao(pessoas):
    tempos = [sorteio.gauss(0, DISPERSAO) for _ in range(pessoas)]
    return math.exp(max(tempos) - min(tempos))


def tipica(pessoas, vezes=400):
    return median(razao(pessoas) for _ in range(vezes))


for pessoas in (2, 6, 12, 50, 200):
    print(pessoas, "pessoas:", round(tipica(pessoas)), "para 1")
```

Com duas pessoas, a mais lenta leva cerca de 2 vezes o tempo da mais rápida. Com cinquenta, perto de 10. Quem quiser anunciar uma diferença de dez vezes só precisa de uma sala cheia. A mesma população, medida pela metade lenta contra a metade rápida, dá 2 em qualquer sala.

```svg alt="Gráfico de linhas. A razão entre a pior e a melhor pessoa sobe de menos de 2, com 2 pessoas, a perto de 10 com 50 e 16 com 200. A razão entre as metades fica em 2" legenda="A população é a mesma em todos os pontos. A linha cheia muda porque mais gente foi comparada. A tracejada compara a pessoa típica de cada metade e não se mexe. Simulação da aula."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><path d="M50 30V216H380" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M50 161H380" stroke="#334155" stroke-width="1"/><text x="42" y="166" font-size="15" fill="#a9b7c6" text-anchor="end">5</text><path d="M50 106H380" stroke="#334155" stroke-width="1"/><text x="42" y="111" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><path d="M50 51H380" stroke="#334155" stroke-width="1"/><text x="42" y="56" font-size="15" fill="#a9b7c6" text-anchor="end">15</text><path d="M50 198L124 178L171 159L267 108L313 77L360 34" fill="none" stroke="#fb8b8b" stroke-width="4"/><path d="M50 194H360" stroke="#34d399" stroke-width="4" stroke-dasharray="8 5"/><circle cx="50" cy="198" r="5" fill="#fb8b8b"/><circle cx="124" cy="178" r="5" fill="#fb8b8b"/><circle cx="171" cy="159" r="5" fill="#fb8b8b"/><circle cx="267" cy="108" r="5" fill="#fb8b8b"/><circle cx="313" cy="77" r="5" fill="#fb8b8b"/><circle cx="360" cy="34" r="5" fill="#fb8b8b"/><text x="50.0" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="123.95379448154767" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="170.6134438094648" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><text x="266.68070134416587" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">50</text><text x="360.0" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">200</text><text x="66" y="50" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">pior contra melhor</text><text x="360.0" y="185" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">metade contra metade</text><text x="215" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">pessoas comparadas</text></svg>
```

## Quantas tarefas são necessárias para o primeiro lugar significar algo?
Ponha a proporção de Jørgensen em um ranking. Chame de $\rho$ a parte da variação que vem de diferenças entre pessoas. Nos dados dele, $\rho$ é cerca de 0,64.

::: teorema Quanto o ranking de um mês prevê o do mês seguinte
Suponha que o resultado da pessoa $i$ na tarefa $j$ seja $h_i + e_{ij}$, em que a habilidade $h_i$ tem variância $\rho$ e o acaso $e_{ij}$ tem variância $1-\rho$, tudo independente. A correlação entre a média de $m$ tarefas em um mês e a média de outras $m$ no mês seguinte é
$$ \frac{m\rho}{1 + (m-1)\rho} $$
:::

::: demonstracao
A média de um mês é $h_i$ mais a média de $m$ acasos, que tem variância $(1-\rho)/m$. A variância total é $\rho + (1-\rho)/m$, igual nos dois meses. A covariância entre os meses vem somente de $h_i$, porque os acasos são independentes: vale $\rho$. A correlação é $\rho \big/ \big(\rho + (1-\rho)/m\big)$. Multiplicando em cima e embaixo por $m$, sai $m\rho/(m\rho + 1 - \rho)$, que é a expressão do enunciado.
:::

Na psicologia, esta expressão se chama fórmula de Spearman-Brown, e serve para dizer quantas questões uma prova precisa ter. Com ela e uma simulação da aula, com 6.000 meses sorteados para cada linha, dá para ver o que acontece em um time de oito pessoas.

| Tarefas no mês | Correlação com o mês seguinte | O primeiro lugar é mesmo a melhor pessoa |
|---|---|---|
| 1 | 0,64 | 55% |
| 2 | 0,78 | 63% |
| 4 | 0,88 | 74% |
| 10 | 0,95 | 82% |
| 40 | 0,99 | 90% |

Olhe as duas últimas colunas juntas. Com dez tarefas, a correlação é de 0,95, um número que qualquer relatório chamaria de excelente, e o prêmio ainda vai para a pessoa errada em quase um mês a cada cinco. O motivo é que o primeiro lugar depende da diferença entre a primeira e a segunda, que costuma ser pequena.

E a tabela é **generosa**. Ela supõe tarefas de igual dificuldade, distribuídas ao acaso, sem ajuda entre as pessoas. Nada disso vale na seguradora. Com o contador real não sabemos qual seria o acerto, e o teorema dos dois mundos diz que não dá para saber olhando para ele.

Mais tarefas diminuem o acaso e **não** diminuem o erro de medir a coisa errada. É a diferença entre balança imprecisa e balança descalibrada, explicada em [aula:viesavaliar]. Quarenta meses de ranking de linhas dão um retrato muito preciso de quem escreve mais linhas.

# linhas
## Linhas 1 a 3: as três semanas contam uma história que nenhuma delas conta sozinha
A primeira linha da folha, com 5 tarefas para cada pessoa, parece a semana saudável. As outras duas parecem o declínio de Nina. A leitura muda quando as linhas são lidas em par: entre a primeira e a terceira, Nina perdeu 2 e os colegas, juntos, ganharam 7,5. **O dado que importa é a variação conjunta**, e um painel que mostra uma pessoa por vez a esconde por construção.

Isso dá um teste barato para qualquer folha individual. Antes de perguntar "o que houve com ela?", pergunte "**o que mudou nos outros no mesmo período?**". Se a resposta for "nada", a hipótese de um problema ganha força. Se for "melhoraram", ligue os dois fatos antes de marcar a conversa.

O teste tem limite, e ele é o do teorema anterior. Variação conjunta sugere ajuda e não a prova. Os colegas podem ter melhorado porque um sistema ficou mais rápido. Quem desempata é o relato de quem foi ajudado.

A suposição do caso, uma hora a menos por tarefa a cada seis horas de ajuda, também merece a desconfiança de Otto. Ajuda tem três destinos possíveis. Às vezes **ensina**, e o ganho continua depois que ela acaba. Às vezes **resolve**, e o ganho some no dia em que Nina entra em férias. E às vezes **atrapalha**, porque quem é ajudado para de tentar. Os três têm a mesma aparência no quadro. A pergunta que os separa é: "da próxima vez, você faz sem ela?". Quando a resposta é não por meses, o assunto muda de nome e está em [aula:heroi] e [aula:pessoachave].

## Linha 4: a meta não proíbe ajudar, ela cobra por isso
"Meta da empresa: 5 tarefas por pessoa." Ninguém escreveu "não ajude". A regra faz isso por meio do preço, e o preço dá para calcular.

::: teorema Quando ajudar deixa de compensar
Uma pessoa recebe $b > 0$ por tarefa própria e $g \ge 0$ por tarefa entregue pelo time. Um bloco de ajuda custa a ela 1 tarefa e dá a cada um dos $n$ colegas $a$ tarefas a mais, com $na > 1$. Então o time ganha com a ajuda, e a pessoa ganha com ela somente se
$$ \frac{g}{b} > \frac{1}{na - 1} $$
Com $g = 0$, a ajuda sempre a prejudica, por maior que seja o ganho do time.
:::

::: demonstracao
A ajuda muda o total do time em $na - 1$, que é positivo por hipótese. O pagamento da pessoa muda em $-b + g(na - 1)$. Isso é positivo quando $g(na-1) > b$. Como $b > 0$ e $na - 1 > 0$, podemos dividir, e sai a condição. Se $g = 0$, a mudança é $-b < 0$.
:::

Com os números da seguradora, $n = 3$ e $a = 1$, a condição é $g/b > 1/2$: cada entrega do time precisa valer mais que metade de uma entrega própria. "Pagamento" aqui é qualquer coisa que a pessoa deseje, inclusive não ter uma conversa como a de Edson.

Um **ranking** é pior que uma meta. Na meta, ajudar custa uma tarefa. No ranking, custa a tarefa **e** ainda empurra para cima quem disputa o lugar com você: um passo para trás e três rivais um passo à frente. Edward Lazear tratou disso em 1989: quando a recompensa depende da comparação, aproximar os prêmios reduz o comportamento pouco cooperativo que prejudica a empresa, e por isso alguma compressão pode ser eficiente [@lazear1989].

```svg alt="Na meta, Nina perde 1 tarefa e cada um dos três colegas ganha 1. No ranking, cada colega abre 2 de distância em relação a Nina. O time ganha 2" legenda="Em cima, o que muda em cada contagem. Embaixo, quanto cada colega se afasta de Nina. Na meta ela perde um passo; no ranking, perde dois para cada rival."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="12" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">um bloco de ajuda de Nina</text><text x="12" y="48" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">na meta: tarefas</text><rect x="12" y="60" width="90" height="62" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="57" y="84" font-size="15" fill="#e6edf3" text-anchor="middle">Nina</text><text x="57" y="108" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">−1</text><rect x="107" y="60" width="90" height="62" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="152" y="84" font-size="15" fill="#e6edf3" text-anchor="middle">Leila</text><text x="152" y="108" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">+1</text><rect x="202" y="60" width="90" height="62" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="247" y="84" font-size="15" fill="#e6edf3" text-anchor="middle">Otto</text><text x="247" y="108" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">+1</text><rect x="297" y="60" width="90" height="62" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="342" y="84" font-size="15" fill="#e6edf3" text-anchor="middle">Rui</text><text x="342" y="108" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">+1</text><text x="12" y="154" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">no ranking: distância até Nina</text><rect x="12" y="166" width="90" height="62" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="57" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">Leila</text><text x="57" y="214" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">+2</text><rect x="107" y="166" width="90" height="62" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="152" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">Otto</text><text x="152" y="214" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">+2</text><rect x="202" y="166" width="90" height="62" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="247" y="190" font-size="15" fill="#e6edf3" text-anchor="middle">Rui</text><text x="247" y="214" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">+2</text><text x="345" y="198" font-size="15" fill="#a9b7c6" text-anchor="middle">o time:</text><text x="345" y="222" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">+2</text><text x="200" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">a mesma ajuda, dois castigos diferentes</text></svg>
```

Há evidência fora do papel. Robert Drago e Gerald Garvey usaram respostas de trabalhadores australianos sobre o quanto os **colegas** ajudavam. Perguntar sobre os outros foi esperto, porque quase todo mundo se declara prestativo. Onde o prêmio por promoção era forte, havia menos ajuda e mais esforço próprio. Pagamento por peça e participação nos lucros quase não mudavam a ajuda. Variedade de tarefas vinha junto com mais dela [@drago1998]. O resultado do pagamento por peça contraria a versão mais simples do teorema. Na versão preliminar, os autores sugerem um motivo: entre pessoas que convivem há anos, a reputação conta, e quem nega ajuda hoje não a recebe amanhã [@drago1998].

Hideshi Itoh mostrou a face teórica do mesmo problema, com uma conclusão que incomoda quem gosta de meio-termo. Quando a cooperação é possível, quem desenha as regras acaba querendo um dos dois extremos: especialização estrita, cada um no seu, **ou** trabalho em equipe para valer [@itoh1991]. É um modelo, com as hipóteses dele. Serve de alerta contra a solução "mantemos o ranking e damos dois pontinhos por colaboração".

## Linha 5: a anotação de Edson, reescrita
"Nina caiu 40%. Marcar conversa." O fato está certo, e a anotação já traz a sentença. Compare três versões.

| Anotação | O que ela supõe | Como a conversa começa |
|---|---|---|
| "Nina caiu 40%" | A causa está em Nina | "O que está acontecendo com você?" |
| "Fechou 3; antes, 5. Não sei por quê" | Nada | "Me conta como foi a sua semana" |
| "Fechou 3; os colegas subiram 2,5 cada. Há relação?" | Que o time é a unidade | "O que você destravou?" |

A segunda é a mais segura quando só se tem o número de uma pessoa. A terceira pede o dado dos outros. A diferença parece de estilo. Ela decide se Nina chega à sala para se defender ou para explicar, e quem se defende não conta que está ajudando: parece desculpa.

Um roteiro de quinze minutos, para quando um número individual já chegou à sua mesa:

1. **Diga de onde veio o número** e o que ele não mostra. "Este quadro conta tarefas fechadas. Ele não vê revisão, ajuda nem investigação."
2. **Pergunte pelo que não aparece.** "O que você fez nestas semanas que ninguém contou?"
3. **Procure o efeito em outra pessoa.** "Quem ficou mais rápido por causa disso? Posso perguntar a ela?"
4. **Pergunte se a pessoa quer que continue assim.** Ajudar pode ser escolha ou pode ter caído no colo dela.
5. **Combine o registro.** O que foi dito vira expectativa escrita do papel, ou vira limite: "até seis horas por semana".

O quarto passo protege contra um desvio comum. Ao descobrir que Nina ajuda, a empresa pode concluir que ela **deve** ajudar, sempre, sem mudar o resto da carga. O reconhecimento vira tarefa. A pesquisa sobre quem acaba com esse tipo de trabalho está em [aula:capreal].

## O exemplo que substitui a contagem precisa de quatro partes
A opção escolhida na primeira passada pede exemplos por pessoa. Exemplo também se faz mal. Este formato cabe em meia página e pode ser conferido.

::: exemplo A meia página de Nina, preenchida
**O que fiz.** Entre março e maio, sentei com Leila, Otto e Rui duas vezes por semana, para rever o jeito de testar o cálculo de sinistro.

**O que mudou, e quem diz.** Leila relata que as tarefas dela caíram de 6 para 4 horas e que testou sozinha as três últimas. Otto diz que ganhou tempo e ainda me chama em caso de fraude. Rui não notou diferença.

**O que não sei.** O servidor de testes foi trocado em abril. Parte do ganho pode ser dele.

**O que deixei de fazer.** Duas tarefas minhas por semana. A migração do cadastro ficou para junho, combinada com Edson.
:::

A terceira parte, "o que não sei", costuma ser cortada por medo. Ela é a que dá crédito às outras. E a voz de quem foi ajudado, inclusive a de Rui, que não notou nada, vale mais que o adjetivo. O formato completo, com o cuidado de não inflar, é assunto de [aula:impacto].

O preço também precisa ser dito. Ler oito meias páginas toma uma tarde, e julgar textos traz os vieses de quem lê. Trocar número por texto **muda** o erro, e não o elimina. As defesas estão em [aula:viesavaliar] e [aula:calibrar].

## Quando a diretoria exige um número por pessoa
Às vezes a decisão não é sua. O pedido chega pronto: "quero a produtividade de cada um até sexta". Recusar em bloco costuma terminar com outra pessoa fazendo a planilha. Três movimentos ajudam mais.

**Descubra a pergunta de trás.** "Que decisão você vai tomar com isso?" As respostas mais comuns são quatro, e só a última fala de indivíduos: o prazo está atrasando; o custo subiu; a área ao lado reclamou; preciso distribuir um prêmio. Para as três primeiras, o dado certo é do time.

**Entregue algo na sexta.** Quem pediu um número e recebe um sermão pede a outro. Leve o resultado do time, com a tendência, e duas ou três explicações.

**Escreva o risco em uma frase, com o exemplo da casa.** Este é um texto para adaptar.

::: exemplo A resposta de Edson à diretoria
"Segue o que o time entregou nos últimos seis meses: de 20 para 25,5 tarefas por semana, com os mesmos erros chegando ao cliente. Não incluí a contagem por pessoa, e explico. Nela, a colega que mais fez o time crescer aparece em último lugar, com 40% de queda. Se usarmos esse número, ensinamos o time a parar de ajudar. Para o prêmio do semestre, proponho três exemplos por pessoa, conferidos com quem foi afetado. Entrego em duas semanas. Se a decisão for outra, me diga qual é, e eu procuro o dado que responde a ela."
:::

A última frase deixa a porta aberta e devolve a pergunta. Se ainda assim o número por pessoa for exigido, registre por escrito o que ele não mede, peça que não vire ranking e avise o time **antes** de entregar. Contar às escondidas é o que mais destrói a confiança, e o assunto dos dados de pessoas tem regra própria em [aula:dadospessoastime].

## Quando contar por pessoa funciona
Seria desonesto dizer que contar nunca presta. Oriana Bandiera, Iwan Barankay e Imran Rasul acompanharam uma fazenda britânica de frutas que mudou o modo de pagar quem colhia. Antes, o pagamento dependia da produção de cada pessoa **comparada à média** das colegas no mesmo campo. Depois, passou a depender só da própria colheita. A produtividade da pessoa média subiu ao menos 50%, sem piora na qualidade [@bandiera2005].

O estudo ensina duas coisas de uma vez, e é comum citar só a primeira. Contar por pessoa e pagar por isso funcionou, e muito. E a versão **relativa**, parente do ranking, ia mal por um motivo humano: correr mais baixava o ganho das outras, e as pessoas seguravam o ritmo, ainda mais quando trabalhavam ao lado de amigas. A comparação entre pessoas que se gostam pode produzir menos por **lealdade**, e não por preguiça.

O que a colheita tem e a seguradora não tem cabe em uma lista. Use-a como teste antes de contar por pessoa.

| Condição | Fazenda | Time de sistemas |
|---|---|---|
| As unidades são iguais? | Sim: a mesma fruta | Não |
| Dá para ver a qualidade na hora? | Sim, na caixa | Meses depois |
| O resultado de cada uma depende pouco das colegas? | Sim | Não |
| O que é contado é o que alguém compra? | Sim | Não |
| A diferença entre pessoas pesa mais que o acaso do dia? | É plausível | Não se sabe |

Cinco "sim": contar informa, e ainda assim olhe a carga e a saúde de quem corre. Dois "não" ou mais: conte no time. A tabela é da aula, montada a partir do estudo, e não um instrumento validado. Repare que a pergunta não é "o trabalho é intelectual ou manual?". Uma equipe de cozinha tem quase todos os "não".

# quebre
## Como 12 pessoas viraram "dez vezes melhor"
O número mais citado sobre produtividade individual em programação tem origem conhecida, e ela decepciona. Em 1966, uma empresa de sistemas dos Estados Unidos quis saber se programar em um terminal interativo era melhor do que mandar o trabalho e esperar duas horas pela resposta. Doze pessoas experientes escreveram e depuraram dois programas, um de cada jeito. O estudo não era sobre diferenças entre pessoas [@dickey1981, p. 844].

Ao publicar, Harold Sackman e colegas comentaram que as diferenças individuais chamavam mais atenção do que o terminal, e mostraram os extremos: 170 horas para depurar o mesmo problema, contra 6. A razão, 28 para 1, foi citada na conferência da OTAN sobre engenharia de software de 1968, passou à imprensa técnica e dali aos livros [@dickey1981, p. 844].

Em 1981, Thomas Dickey foi aos dados originais. A pessoa das 170 horas trabalhava sem terminal e em linguagem de máquina. A das 6 horas usava o terminal e uma linguagem de alto nível. A razão misturava três coisas: o modo de trabalho, a linguagem e a experiência prévia com o sistema. Descontadas essas diferenças, ele atribui às pessoas algo como **5 para 1** [@dickey1981, p. 844].

Em 1999, Lutz Prechelt refez a conta de outro modo. Separando os grupos, a razão máxima é de 14 para 1. Sem as pessoas que usaram linguagem de máquina, 9,5 para 1. Ele mesmo observa que isso ainda permitiria falar em "uma ordem de grandeza", e que o problema maior está na medida: comparar a melhor com a pior pessoa dá a razão que se quiser, desde que haja gente suficiente [@prechelt1999, p. 3].

A contribuição dele que merece fama é a seguinte. Juntou 61 tarefas de vários experimentos, com 614 pessoas, e trocou os extremos por algo estável: a pessoa típica da metade lenta contra a pessoa típica da metade rápida. O resultado usual ficou em torno de **2 para 1**, um pouco maior quando a tarefa era programar. Entre o quarto mais lento e o mais rápido, de 2 a 3 para 1 [@prechelt1999, p. 6-10].

| O que se compara | Razão | De onde |
|---|---|---|
| Pior com melhor, tudo misturado | 28 para 1 | A frase famosa |
| Pior com melhor, mesmo modo de trabalho | 14 para 1 | [@prechelt1999, p. 3] |
| O mesmo, sem linguagem de máquina | 9,5 para 1 | [@prechelt1999, p. 3] |
| Atribuível às pessoas, na conta de Dickey | 5 para 1 | [@dickey1981, p. 844] |
| Metade lenta com metade rápida, 61 tarefas | cerca de 2 para 1 | [@prechelt1999, p. 10] |
| Metade contra metade, 21 tarefas, em produtividade | 2,44 para 1 | [@jorgensen2023, p. 10] |

Duas para uma não é pouco. É maior que o efeito típico das técnicas que esses mesmos experimentos testavam, e o relatório diz isso com clareza. Também há um aviso de validade: a maior parte dos grupos era de estudantes, e na prática, com formações mais variadas, a diferença pode ser maior [@prechelt1999, p. 22]. O que os dados não sustentam é o passo seguinte, o de que existe um tipo de pessoa dez vezes melhor, sempre, e de que a folha de Edson a encontraria.

::: limite O que nenhum desses números mede
Todos são **tempo de uma pessoa sozinha** em um exercício definido por outra. Nenhum vê ajuda, escolha do problema certo, código que não precisou existir. A melhor pessoa do exercício pode ser a pior do time, e o contrário também.
:::

## O estudo recente confirma a diferença e desconfia do ranking
Os estudos antigos quase não separavam "ela é rápida" de "ela foi rápida **nesse dia**". O trabalho de Jørgensen faz isso, e é justo contá-lo inteiro, porque ele dá argumentos aos dois lados.

São quatro conjuntos de dados e 21 tarefas, quase sempre com exigência de qualidade antes de aceitar a solução. A metade mais produtiva rendeu, em média, **2,44 vezes** a metade menos produtiva. É da mesma ordem que Prechelt achou vinte e quatro anos antes. A pessoa que supera 90% das outras rendeu cerca de quatro vezes a que supera 10% [@jorgensen2023, p. 9-10]. A diferença existe, é grande, e o autor conclui que vale a pena avaliar bem a habilidade **ao contratar**, com amostras de trabalho.

Do outro lado, mais de um terço dessa variação não é da pessoa, e sim do momento. Pessoas que mostram sempre uma produtividade altíssima parecem ser muito poucas e são difíceis de achar, porque quem aparece no topo em uma tarefa provavelmente teve também um bom dia. E tempo de experiência não vinha com mais produtividade [@jorgensen2023, p. 18-19].

Os limites são os que o autor declara. As tarefas eram pequenas e só de programar. Ficaram de fora o desenho da solução, a conversa com clientes e a coordenação com colegas [@jorgensen2023, p. 19]. É exatamente a parte em que Nina gasta as doze horas.

## Existem estrelas? Duas leituras dos mesmos gráficos
A discussão não é só da computação. Ernest O'Boyle e Herman Aguinis juntaram 198 amostras, com 633.263 pessoas, entre cientistas, artistas, políticos e atletas, e concluíram que o desempenho não segue a curva em forma de sino, e sim uma lei de potência, em que poucas pessoas produzem uma parte enorme [@oboyle2012]. O artigo serve de argumento a quem quer pagar muito a poucos.

James Beck, Adam Beatty e Paul Sackett responderam que os grandes desvios podiam vir **da medida**. Eles listam sete exigências para que uma medida permita falar da distribuição do desempenho, entre elas somar vários comportamentos, incluir todo mundo, e não só quem se destacou, comparar funções comparáveis e ter prazo definido. Quando as medidas chegam mais perto disso, a curva em sino descreve melhor os dados. Grandes desvios, concluem, são em muitos casos artefato [@beck2013].

Os dados de programação de Jørgensen ficam no meio: a cauda para cima é mais grossa que a do sino e mais fina que a da lei de potência [@jorgensen2023, p. 18].

Os dois lados podem ter razão sobre coisas diferentes. Efeitos no mundo são assimétricos: um artigo é lido por milhões e outro, por ninguém. Isso não autoriza a dizer que as **pessoas** são assimétricas na mesma medida, porque sorte, posição e colegas entram no efeito. Quando alguém mostrar um gráfico em que 10% do time faz 60% das tarefas, aplique as exigências antes de falar em talento. A primeira que costuma falhar é a de funções comparáveis. Esta leitura é da aula.

E há a pergunta que nenhum dos dois faz: o que acontece com os outros quando a estrela sai? Um estudo sobre cientistas que morreram achou que a falta sentida é a de quem **ajudava**, e está contado em [aula:arquetipos].

## Natal: a gratificação que queria um número
O caso da superintendência de informática da federal potiguar merece atenção, porque mostra gente séria tentando fazer direito. As lideranças queriam critérios objetivos por um bom motivo: o jeito atual era demorado, subjetivo e difícil de justificar. Então olharam as cinco medidas com os próprios times na tela, e foram achando os furos [@lima2015, p. 2-3].

- **Linhas de código.** O contador só lia uma linguagem. Quem fazia as telas podia ser punido. E uma liderança notou que técnicas modernas, que resolvem o problema com menos código, também seriam.
- **Complexidade.** A implementação ignorava quando alguém **reduzia** a complexidade. Um dos melhores trabalhos possíveis valia zero.
- **Defeitos introduzidos.** Seis das sete pessoas viram o mesmo problema. O programa culpava a última pessoa que tinha mexido no trecho, e quem está há mais tempo no projeto mexeu em mais trechos. A medida punia as veteranas.
- **Defeitos corrigidos.** Os times tinham uma ou duas pessoas dedicadas a corrigir. Elas ganhavam sempre, por função.

Quase nenhum desses furos é erro de cálculo. Cada um é uma informação que as lideranças tinham e o repositório não. Mesmo assim, várias saíram da entrevista querendo usar os números, desde que nunca sozinhos, e uma imaginou que ajudariam a **justificar** a gratificação. Aí mora o risco mais fino: o número que não serve para decidir pode servir muito bem para encerrar a conversa. O estudo não ouviu quem era medido, e isso é declarado como limite [@lima2015, p. 4].

## Quando a ciência pagou por artigo
A universidade é um trabalho de conhecimento, individual no nome e coletivo na prática, e por isso serve de espelho. Wei Quan, Bikun Chen e Fei Shu reuniram 168 regulamentos de 100 universidades chinesas que pagavam em dinheiro por artigo publicado em revistas internacionais. Os valores iam de 30 a 165 mil dólares por artigo. Nas regras que o texto detalha, somente a primeira pessoa da lista de autoria recebia, salvo em duas revistas de enorme prestígio [@quan2017, p. 1 e 13].

O caso mostra três coisas que a seguradora vai reconhecer. A primeira: a regra escolhe **uma** pessoa em um trabalho de várias. A segunda: a unidade contada muda o que se faz. O texto cita um pesquisador que, em cinco anos, publicou 279 artigos na mesma revista e ficou com mais da metade de todo o dinheiro de prêmios da universidade dele. Um projeto longo teria rendido menos. A terceira: quem criou a regra percebeu e reagiu. Depois de 2008, muitas universidades trocaram o preço único por preços conforme o prestígio da revista, para premiar impacto, e não quantidade [@quan2017, p. 15-16].

Repare no que a troca fez. O número novo é mais difícil de inflar e continua sendo um número por pessoa, ligado a dinheiro. O estudo descreve regulamentos e registra críticas. Ele não mede quanto da mudança na ciência chinesa veio dos prêmios, e seria errado usá-lo como prova disso.

## "Então juntamos vários contadores"
A saída que parece madura é o índice composto: um pouco de linhas, um pouco de tarefas, um pouco de revisões. O teorema dos dois mundos já responde. Se nenhum componente enxerga o efeito nos outros, nenhuma combinação deles enxerga. A soma fica mais estável e continua cega no mesmo lugar.

Uma dissertação alemã oferece um exemplo honesto. Thomas Wolter construiu uma nota que combina linhas, gravações, correção de defeitos e atividade na comunidade, e a testou em oito repositórios abertos. Das pessoas encontradas, 101 receberam nota zero, e entre as contribuições pequenas havia gente que abrira um único chamado para pedir ajuda. O autor aponta que alguém pode enganar o sistema produzindo gravações em excesso, e sugere combinar medida e julgamento [@wolter2022, p. 31-37].

O mercado de medidas é grande. Daniel de Vargas, na Universidade Federal de Santa Maria, revisou 32 trabalhos e achou **117** medidas diferentes para produtividade de quem desenvolve. Delas, 65% apareciam em um único trabalho. Linhas de código continuavam entre as três mais usadas [@vargas2025, p. 54]. Uma área que tivesse encontrado a medida certa não teria 117.

Um estudo com participação da Universidade Federal do Amazonas pode ser lido em defesa dos contadores. Edson Oliveira e colegas pediram a oito lideranças, em duas organizações, que ordenassem as pessoas do time, e compararam a ordem com a das medidas. As baseadas em código se pareciam mais com a opinião das lideranças do que as baseadas em gravações [@oliveira2020]. Leia o que foi comparado: medida com **percepção**, e não medida com contribuição. Se a liderança também repara em quem escreve mais, os dois concordam no mesmo ponto cego.

## Quando a máquina escreve, a linha perde o último sentido
Se linha já era custo, e não produto, agora é um custo que se gera apertando um botão. A pesquisa sobre assistentes de código esbarra nisso o tempo todo. Uma metanálise de 2026 juntou 23 estudos, sobre produtividade e aprendizado, e achou ganho médio moderado de produtividade ($g = 0{,}33$, intervalo de 0,09 a 0,58), maior em laboratório que em empresas e projetos abertos. As medidas aceitas eram tempo de tarefa, número de gravações e linhas de código [@maier2026, p. 2].

O time do METR explica por que as duas últimas são frágeis: a ferramenta pode deixar o código mais longo e igual em função, e pode levar a pessoa a partir o trabalho em pedaços menores, sem que nada a mais fique pronto [@becker2025, p. 1]. É o mês em que a seguradora triplicou as tarefas e os clientes receberam o mesmo.

Para o ranking de pessoas, a consequência é dura, e esta parte é inferência da aula. Quem aceita tudo o que a máquina sugere sobe. Quem lê, corta e recusa desce. E o trabalho de revisar o que os outros aceitaram continua sem contador.

## Contar a ajuda também estraga a ajuda
A opção "cada 6 horas de ajuda valem uma tarefa" foi recusada na primeira passada, e vale dizer por quê com mais força. No dia em que a ajuda ganha pontos, três coisas podem mudar. Ajuda-se quem rende registro, e não quem precisa. A conversa de dois minutos no corredor some, porque não compensa anotar. E quem recebia ajuda de graça passa a **dever**.

O mesmo vale para o número de revisões. Cem aprovações em um minuto contam cem. Uma revisão que impediu um desastre conta uma, e talvez conte contra, porque atrasou a entrega. Por isso a aula põe a ajuda nas **expectativas do papel**, lida em exemplos, e fora de qualquer placar.

## Medir só o time tem o seu próprio defeito
O outro lado tem argumento. Se só o total aparece, por que alguém se esforçaria? É o problema da carona, demonstrado por Bengt Holmström e trabalhado em [aula:raciprojeto]. Ele é real, e a força dele depende do lugar.

Alexandre Mas e Enrico Moretti mediram, item por item, caixas de seis supermercados que recebiam salário fixo por hora. Quem fosse devagar empurrava fila para as colegas, sem perder nada. Se a carona dominasse, uma colega rápida por perto faria as outras relaxarem. Aconteceu o contrário: quando a produtividade média das colegas de turno subia 10%, a de cada caixa subia 1,5% [@mas2009]. E o efeito vinha de quem estava **sendo visto** pela colega rápida, e não de quem não era.

A leitura tem dois gumes. O bom: em grupo pequeno, onde as pessoas se veem, o olhar das colegas segura parte do que o contador pretende segurar. O outro: isso se chama pressão social, e pressão tem vítimas. Um time sem placar pode ser cruel com quem está em um mês ruim. A liderança continua necessária, para enxergar carga e pedir ajuda em nome de quem não pede.

## Quem perde quando a pessoa vira um número
**Quem ajuda, revisa, documenta e ensina.** A contagem apaga esse trabalho duas vezes: no dia e na avaliação.

**Quem recebe a tarefa difícil.** Em Natal, uma liderança defendeu um veterano com muitos defeitos no nome dele: ele cuidava de código complexo [@lima2015, p. 3]. Se não houvesse quem o defendesse, a lição para todos seria evitar o que é difícil.

**Quem volta de licença ou trabalha meio período.** O denominador muda e a meta não.

**Quem acabou de chegar.** Os primeiros meses são de aprender, e é quando mais se decide sobre a pessoa.

Quem trabalha com isso desconfia. Andrew Begel e Thomas Zimmermann pediram a 607 pessoas de engenharia da Microsoft que avaliassem perguntas que uma equipe de dados poderia responder, de uma lista de 145. No topo das que receberam o rótulo "imprudente" ficou a que procurava medidas individuais ligadas à produtividade de alguém (25,5%). A que pedia métricas para comparar pessoas veio em terceiro (21,3%) [@begel2014, p. 8]. São minorias, em uma empresa, e são as maiores rejeições da lista.

## Quando este conselho não serve
- **O trabalho passa nas cinco perguntas da colheita.** Conte, com cuidado de carga e qualidade.
- **A pessoa pede o próprio número**, para se conhecer. O dado é dela, fica com ela e não entra na avaliação.
- **Há indício de que alguém não trabalha.** Um ranking não prova isso. A conversa direta, com fatos e datas, resolve melhor, e o caminho está em [aula:desempenho].
- **A lei ou o contrato exige registro individual**, como horas faturadas a um cliente. Registre o que é devido e não reaproveite para comparar.
- **Você está sem tempo de ler exemplos.** Então não avalie por enquanto. Um número rápido e errado não é um remendo: ele ensina o time enquanto você não olha.

# agora
## Exercícios, da folha à demonstração

::: exercicio 1. Em que degrau está?
Classifique em atividade, produto, efeito ou efeito nos outros: (a) 42 gravações na semana; (b) o fechamento do mês caiu de três dias para um; (c) o relatório foi publicado; (d) duas colegas passaram a atender sozinhas um tipo de chamado; (e) nove horas em reunião; (f) o número de mensagens respondidas em menos de cinco minutos.
:::

::: solucao
(a) Atividade. (b) Efeito. (c) Produto. (d) Efeito nos outros. (e) Atividade. (f) Atividade, e das que mais enganam: parece serviço, e quem responde em cinco minutos o dia inteiro talvez não esteja fazendo mais nada. Se quem perguntou resolveu o problema por causa da resposta, isso é efeito, e o contador não sabe.
:::

::: exercicio 2. A parte de quem revisa
Um time de três pessoas entrega 12 mudanças por mês, todas úteis. Sem Davi, que só revisa, as outras duas entregariam 14, e 5 delas voltariam com defeito, sem utilidade para o cliente. (a) Quanto o contador de entregas dá a Davi? (b) Em mudanças úteis, que falta ele faz? (c) O que um painel de "mudanças entregues" mostraria no mês em que Davi saísse?
:::

::: solucao
(a) Zero. (b) Sem ele, $14 - 5 = 9$ úteis. Com ele, 12. A falta é de 3 mudanças úteis por mês. (c) Uma **melhora**, de 12 para 14. O painel comemora a saída de Davi, e a queixa dos clientes chega semanas depois, em outro sistema. Se alguém ligar as duas coisas, será por conversa.
:::

::: exercicio 3. O contador de defeitos pune quem?
Vera fez 40 mudanças no mês, e 5% delas trouxeram defeito. Ícaro fez 5, com 20%. (a) Quem "introduziu" mais defeitos? (b) Quem erra mais por mudança? (c) Vera cuida do módulo de cálculo e Ícaro, de textos de ajuda. O que muda?
:::

::: solucao
(a) Vera: 2 contra 1. (b) Ícaro, quatro vezes mais. (c) A proporção também deixa de comparar. Um erro no cálculo e um erro no texto têm chances e consequências diferentes. Além disso, 1 defeito em 5 mudanças é um número tão pequeno que o mês seguinte pode dar zero. A pergunta útil não é "quem?", e sim "que tipo de mudança deixa passar defeito, e o que o pegaria antes?".
:::

::: exercicio 4. O preço da ajuda
Um time tem 5 pessoas. Um bloco de ajuda custa 1 tarefa a quem ajuda e rende 0,5 tarefa a cada uma das outras quatro. (a) O time ganha? (b) Cada tarefa própria vale 100 pontos. Quanto precisa valer cada entrega do time para que ajudar compense a quem ajuda? (c) E se o bloco rendesse 0,2 a cada uma?
:::

::: solucao
(a) $na = 4 \times 0{,}5 = 2$. O time ganha $2 - 1 = 1$ entrega. (b) $g/b > 1/(2-1) = 1$, ou seja, mais de 100 pontos. A entrega do time precisa valer mais que a própria. (c) $na = 0{,}8 < 1$. O time **perde** 0,2. A hipótese do teorema falha, e o certo é não ajudar desse jeito. Nem toda ajuda é boa para o conjunto, e a regra não deve empurrar para ela.
:::

::: exercicio 5. Uma sala maior
Uma consultoria comparou 6 pessoas do seu time e achou 3 para 1 entre a mais lenta e a mais rápida. Em outra empresa, com 80 pessoas, achou 11 para 1, e concluiu que "lá a desigualdade de talento é maior". Critique em três frases e proponha uma comparação válida.
:::

::: solucao
A razão entre extremos só pode crescer quando mais gente entra, e passar de 6 para 80 pessoas já pode explicar a diferença inteira. O programa da aula, com a **mesma** população, passa de 3 ou 4 com 6 pessoas para perto de 10 com 50. Além disso, não se sabe se as tarefas eram iguais nas duas empresas.

Comparação válida: a mesma tarefa, nas duas, e a razão entre a pessoa típica da metade lenta e a da metade rápida. Ou sorteie 6 das 80, muitas vezes, e veja onde o 3 para 1 cai.
:::

::: exercicio 6. Medir a falta com as férias
Alguém propõe estimar a contribuição de cada pessoa comparando semanas em que ela esteve de férias com semanas em que esteve presente. (a) Que quantidade isso estima: a falta que faz ou o valor de Shapley? (b) Dê três motivos para o número sair errado. (c) Há algum uso honesto?
:::

::: solucao
(a) A falta que faz: compara o time completo com o time sem ela. O valor de Shapley pediria também o que outros subgrupos fariam. (b) Férias não são sorteadas: tendem a cair em semanas calmas. Os efeitos demoram, e a falta de quem ensina aparece meses depois. O time adia o que depende da pessoa e compensa quando ela volta, o que esconde a perda em uma semana e infla a outra. E, com poucas semanas por ano, o acaso domina.

(c) Sim, como **pergunta de risco**: "o que parou quando ela saiu?". A resposta é uma lista de coisas a ensinar a mais alguém. Não serve como nota, e usá-la assim puniria quem prepara bem a própria ausência.
:::

::: exercicio 7. Demonstre: nenhuma premiação pelo contador é neutra
Uma pessoa divide $T$ horas entre trabalho contado, $x$, e ajuda, $T - x$. O time vale $V(x) = x + h(T - x)$, com $h$ derivável, côncava, crescente e $h'(0) > 1$. (a) Mostre que o melhor para o time tem ajuda positiva. (b) A pessoa recebe $s + b\,x$. Mostre que qualquer $b > 0$ leva a ajuda zero. (c) Que $b$ permite o melhor para o time, e o que essa resposta supõe sobre a pessoa?
:::

::: solucao
(a) $V'(x) = 1 - h'(T - x)$. Em $x = T$, vale $1 - h'(0) < 0$. Logo, reduzir um pouco $x$ a partir de $T$ aumenta $V$, e o ótimo tem $T - x > 0$.

(b) O pagamento $s + bx$ cresce em $x$ quando $b > 0$. O máximo está em $x = T$, com ajuda zero, seja $b$ grande ou minúsculo.

(c) Com $b = 0$, a pessoa recebe $s$ em qualquer divisão e aceita a que o time combinar. Isso supõe que ela não prefira uma tarefa à outra e que aja de boa-fé quando nada a empurra. É a mesma estrutura do trabalho de Holmström e Milgrom contado em [aula:goodhart]. A diferença aqui é que a tarefa invisível beneficia **outra pessoa**, e por isso nem a satisfação com o próprio resultado compensa a perda.
:::

## Um caso de qualificação: a cooperativa e o prêmio de fim de ano
::: exercicio 8. Quem recebe?
A cooperativa de crédito Rio Manso, fictícia, tem um time de dados de 6 pessoas e um prêmio de R\$ 60 mil a distribuir. A assembleia pediu "critério objetivo". A gerente, Zuleica, recebeu este quadro do ano:

| Pessoa | Tarefas | Linhas (saldo) | Revisões | Fatos que o quadro não traz |
|---|---|---|---|---|
| Amara | 96 | +21.000 | 12 | Usa assistente de código em quase tudo |
| Bento | 71 | +8.400 | 40 | Fez o painel que a diretoria usa toda semana |
| Célia | 38 | −3.100 | 210 | Três colegas citam o nome dela sem serem perguntados |
| Dirceu | 22 | +1.900 | 9 | Quatro meses de licença médica |
| Elza | 64 | +6.200 | 35 | Entrou em maio |
| Fábio | 15 | +700 | 18 | Sozinho na migração regulatória, entregue no prazo |

O diretor sugere dividir em proporção a uma nota: um terço tarefas, um terço linhas, um terço revisões. Uma conselheira prefere dividir por igual. O sindicato avisa que quer ver o critério por escrito. O prazo é de dez dias.

Escreva a recomendação de Zuleica em até duas páginas. Trate de: (a) o que a nota do diretor premiaria; (b) o que dá e o que não dá para saber; (c) como distribuir este ano; (d) o que muda para o ano que vem.
:::

::: solucao Uma resposta defensável, comentada
**(a) A nota.** Divida cada coluna pelo seu total. No terço das linhas, Célia fica **negativa** por ter deixado o sistema menor, e Amara leva 60%. No terço das revisões, Célia tem 210 de 324, quase dois terços, e no ano que vem todo mundo aprovaria revisões em um minuto. Fábio, que entregou sozinho o trabalho com prazo legal, receberia 4% do prêmio, a menor parte de todas. Dirceu ficaria com 5%, em boa medida por ter adoecido, o que além de injusto pode ser ilegal: **chame o jurídico antes** de qualquer critério que desconte licença médica. A nota é objetiva no sentido de que qualquer pessoa chega ao mesmo número. Ela não é objetiva no sentido de medir o que diz.

**(b) O que se sabe.** Que Bento, Fábio e Célia têm efeito que outras pessoas podem confirmar. Que Amara fecha muita coisa, e o quadro não diz se é útil: falta perguntar a quem usa. Que Elza, em oito meses, não pode ser comparada em totais. O que não dá para saber, com este quadro e em dez dias, é a ordem das seis.

**(c) Este ano.** Dividir por igual, R\$ 10 mil para cada pessoa, com a licença de Dirceu e a entrada de Elza tratadas conforme a regra que o jurídico confirmar. A justificativa por escrito tem três frases: o resultado foi do conjunto; o critério não foi combinado antes, e mudar a regra depois do jogo é injusto; os dados disponíveis não distinguem contribuição. O reconhecimento individual existe e é outro: uma carta para cada pessoa, com o que fez e o efeito, inclusive para Amara, depois de ouvir quem usa o trabalho dela.

**(d) Ano que vem.** Combinar em janeiro. Prêmio ligado a dois resultados do time, com um limite de carga. Meia página de exemplos por pessoa, a cada quatro meses, com expectativas escritas do papel. Ajuda entra nas expectativas de todas, e não só nas de Célia, que hoje carrega 65% das revisões. O **preço** é declarado: a assembleia não terá um ranking, e a gerente gastará algumas tardes por quadrimestre.

**Outra resposta também se sustenta:** reservar uma parte, por exemplo R\$ 12 mil, para Fábio e Célia, com exemplos publicados e a concordância do time. Reconhece esforço extraordinário e real. Custa explicar por que Bento ficou fora e abre a porta para que, no ano que vem, contar bem a própria história valha dinheiro.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| A nota | "É injusta" | Calcula o efeito em Célia e Dirceu | Diz o que cada pessoa passaria a fazer no ano seguinte |
| Limites do dado | Ordena as seis mesmo assim | Diz que faltam efeitos | Separa o que se pode apurar em dez dias do que não se pode |
| Direito e pessoas | Ignora a licença | Percebe o problema | Manda ao jurídico antes e evita expor o motivo da ausência |
| Decisão | "Depende" | Critério para este ano | Critério, justificativa escrita, preço e regra combinada antes |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quanto da ajuda que as pessoas dizem receber aparece em alguma ferramenta do time?

**Método.** Estudo de métodos mistos em 6 a 10 times voluntários. Por quatro semanas, cada pessoa responde a uma pergunta toda sexta-feira: "quem destravou o seu trabalho nesta semana, e em quê?". Em paralelo, extraia do repositório e do quadro o que ficou registrado entre as mesmas duplas.

**Dado.** Pares "quem ajudou, quem foi ajudado", com assunto. Quem participa sabe, desde o termo, que pode ser citado, e ninguém é comparado.

**Análise.** Proporção das ajudas relatadas que deixam algum rastro, por tipo (dúvida, revisão, ensino, desbloqueio com outro setor), com intervalo que respeite o agrupamento por time.

**Ameaças à validade.** Quem responde lembra do dramático e esquece o miúdo. Amizade aumenta citação. Times que aceitam participar podem ser os que mais se ajudam. A pergunta semanal pode, ela mesma, aumentar a ajuda: compare a primeira semana com a última.

**Ética.** O dado sobre quem ajuda é tão perigoso quanto o ranking que esta aula critica. Publique só totais, destrua os pares ao final e escreva no termo que a chefia não terá acesso. O projeto passa por comitê de ética.

# lembrar
## O que está firme, o que é medido e o que é aposta
**Demonstrado.** Contagens por pessoa não determinam a contribuição, qualquer que seja a fórmula. A razão entre a melhor e a pior pessoa nunca diminui quando o grupo cresce. Premiar somente o que é contado faz a ajuda custar a quem ajuda.

**Medido.** Em tarefas iguais feitas a sós, a metade lenta leva cerca do dobro da rápida [@prechelt1999, p. 10], e mais de um terço da variação está dentro de cada pessoa [@jorgensen2023, p. 12]. Prêmio forte por promoção vem com menos ajuda [@drago1998]. Contagens de código explicam muito pouco do quanto a pessoa se sente produtiva [@murphyhill2021, p. 4].

**Aposta desta aula.** Que resultados no time mais exemplos por pessoa ensinam melhor que um ranking. A lógica é forte. Nesta busca não encontramos um experimento em times de software que compare os dois arranjos por um ano.

## O debate de agora: medir melhor ou parar de medir pessoas?
De um lado estão as pessoas que consideram a recusa um luxo. A gratificação existe, a promoção existe, e sem medida pode vencer a simpatia. As lideranças de Natal queriam número justamente para **serem** justas. O argumento é sério: julgamento sem critério também tem vítimas.

Do outro, as que dizem que o erro está na unidade. O grupo que propôs o conjunto SPACE sustenta que produtividade é mais do que atividade individual e não cabe em uma métrica só [@forsgren2021]. Se é assim, um número por pessoa não é uma medida ruim que se melhora. É a resposta certa para uma pergunta malfeita.

A posição desta aula fica entre os dois, e em lugares diferentes conforme o uso. Para **decidir sobre alguém**, julgamento com critério escrito, exemplos conferíveis e mais de um par de olhos. Para **melhorar o trabalho**, medida no time. Para **a própria pessoa se conhecer**, o número que ela quiser, guardado por ela. O que não se sustenta é um único número servindo aos três.

## Três perguntas abertas e como investigar cada uma
::: aberto O que a retirada de um ranking individual muda em um ano?
**Por que está aberta:** os estudos que encontramos comparam formas de pagar em fazendas, caixas de supermercado e pesquisas de opinião. Nesta busca não achamos o caso do trabalho de conhecimento, com antes e depois.
**Método:** empresa com muitas equipes que vá retirar o ranking de qualquer modo; a ordem da retirada é sorteada.
**Dado:** tempo de entrega e erros por time, ajuda relatada por colegas, pedidos de demissão, satisfação com a justiça da avaliação.
**Ameaça:** quem gostava do ranking pode sair, e a melhora viria da troca de pessoas.
**O que mudaria a conclusão:** queda de resultado sem ganho de ajuda daria razão a quem defende o placar.
:::

::: aberto Quanto varia uma pessoa, e quanto variam as pessoas, no trabalho real?
**Por que está aberta:** as melhores estimativas que encontramos vêm de tarefas pequenas e só de programar, e o próprio autor diz que falta saber como as pessoas se sairiam em equipe e em trabalho mais amplo [@jorgensen2023, p. 19]. O estudo com chamados reais achou muita variação sem explicação [@flournoy2025, p. 1].
**Método:** tarefas reais curtas, sorteadas entre pessoas que aceitem, com várias tarefas por pessoa.
**Dado:** tempo e aceitação por revisão cega.
**Ameaça:** só tarefas pequenas podem ser sorteadas, e o valor pode estar nas grandes.
**O que mudaria a conclusão:** se quase toda a variação fosse entre pessoas, um ranking com poucos meses teria mais sentido do que esta aula lhe dá.
:::

::: aberto Que medida resta quando a máquina escreve a maior parte?
**Por que está aberta:** a metanálise de 2026 encontrou resultados que mudam com o contexto e estudos que ainda usam gravações e linhas [@maier2026, p. 2]. O METR está mudando o próprio desenho porque ele deixou de dar um sinal confiável [@metr2026].
**Método:** acompanhar mudanças por doze meses e registrar quanto do que foi escrito continua em uso, foi reescrito ou causou defeito.
**Dado:** histórico do repositório, sem nome de pessoa, com origem declarada do código.
**Ameaça:** código em que ninguém mexe pode ser bom ou estar esquecido.
**O que mudaria a conclusão:** se o volume passasse a prever bem o uso, a frase de Dijkstra mereceria revisão.
:::

## O que faria esta aula mudar de conselho
- Um experimento longo em que times com placar individual entreguem mais **e** se ajudem tanto quanto antes.
- Um jeito de observar o efeito nos outros sem perguntar a ninguém e sem vigiar.
- Evidência de que avaliar por exemplos produz injustiças maiores que as do contador, contra as mesmas pessoas.

## Para a segunda-feira
1. Ache um número por pessoa que circula na sua empresa. Escreva embaixo o que ele **não vê**.
2. Pergunte a três colegas quem destravou o trabalho deles no último mês. Compare com o topo do quadro.
3. Na próxima conversa sobre alguém, comece por "o que mudou nos outros no mesmo período?".
4. Escreva a ajuda no papel de todo mundo, com um limite de horas.
5. Quando alguém disser "dez vezes melhor", pergunte: **que duas pessoas foram comparadas, em que tarefa e em uma sala de que tamanho?**
