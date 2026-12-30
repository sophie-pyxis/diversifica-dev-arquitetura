# ideia
## O ponto nasceu como um dia disfarçado
A primeira passada disse que ponto não é hora. A história do nome mostra que já foi.

Ron Jeffries, um dos criadores da Programação Extrema, conta que as histórias eram estimadas em tempo. Depois passaram a "dias ideais": quanto levaria se ninguém interrompesse. Para chegar ao calendário, multiplicava-se por um fator, que ficava perto de três. O problema foi a conversa com quem esperava. As pessoas não entendiam por que um "dia" levava três dias. Então o time passou a dizer "pontos". Um item de três pontos levaria uns nove dias [@jeffries2019]. O nome mudou para evitar uma briga, e não porque alguém tinha descoberto uma medida nova.

Jeffries escreve que talvez tenha inventado o termo e que, se inventou, lamenta. Critica quatro usos: a má compreensão do tamanho relativo, a previsão de "quando fica pronto", a comparação entre estimado e realizado e, com a palavra mais dura, a comparação entre times [@jeffries2019].

A origem explica uma confusão que dura até hoje. Metade da sala usa o ponto como um dia com outro nome. A outra metade o usa como tamanho sem relação com tempo. As duas chamam a mesma coisa de "5".

::: definicao Ponto e velocidade, nesta aula
Um time atribui a cada item $i$ um número $p_i$, escolhido por comparação com itens que ele já conhece. Esse número é o **ponto**. A **velocidade** de uma rodada é a soma dos $p_i$ dos itens que terminaram nela. A **régua** do time é o hábito que liga itens a números. Ela não está escrita em lugar nenhum, e muda.
:::

A palavra régua vai fazer falta adiante. Quase todo erro com pontos é um erro sobre a régua: supor que duas pessoas têm a mesma, que ela não muda ou que ela tem marcas igualmente espaçadas.

## Três respostas para "o que o ponto mede?"
Pergunte a cinco times e aparecem pelo menos três respostas.

| O ponto seria | Consequência prática | Onde a ideia tropeça |
|---|---|---|
| Esforço relativo | Um 8 pede mais trabalho que um 5 | Quem faz muda o esforço |
| Complexidade | Um 8 é mais difícil de entender | Tarefa longa e repetitiva fica barata demais |
| Tamanho do que se entrega | Um 8 dá mais ao usuário | Trabalho invisível some da conta |

A dúvida está na literatura. A tese de Vali Tawosi descreve o ponto como uma mistura intuitiva de complexidade e esforço [@tawosi2023, p. 5]. Para prever prazo, só a primeira resposta serve diretamente. Se o time soma complexidade e divide por complexidade, o resultado só vira rodadas se a complexidade andar junto com o esforço. Pode andar. É uma hipótese a verificar, e a parte sobre o que dá errado traz os dados.

Compare com medidas mais antigas. Os **pontos de função**, propostos por Allan Albrecht, contam o que o sistema oferece a quem usa, seguindo um manual. O COSMIC, de segunda geração, faz algo parecido para mais tipos de sistema. A diferença essencial é que o ponto de história não segue nenhum procedimento de medição [@tawosi2022, p. 2]. Ele é um juízo do time expresso em número.

## Que contas um número assim aguenta
Existe um jeito preciso de perguntar isso. Nos anos 1940, o psicólogo S. S. Stevens propôs classificar medidas pelo que se pode fazer com elas sem mudar o significado [@velleman1993, p. 65-66].

| Escala | O que tem sentido | Exemplo | Mudança que não estraga |
|---|---|---|---|
| Nominal | Igual ou diferente | Cor da banca | Trocar os nomes |
| Ordinal | Maior ou menor | Pequeno, médio, grande | Qualquer uma que mantenha a ordem |
| Intervalar | Diferenças | Temperatura em graus Celsius | Multiplicar e somar um valor |
| De razão | "O dobro de" | Quilos, dias | Multiplicar |

Onde fica o ponto? Quando o time diz "o carrinho é maior que a busca", usou ordem. Quando diz "o carrinho é o dobro da busca", usou razão. A velocidade **soma** pontos, e a previsão **divide** somas. As duas operações pedem mais do que ordem. Vale demonstrar.

::: teorema Esticar a régua não muda a previsão
Seja $L$ a soma dos pontos que faltam e $V$ a velocidade. Se todos os pontos, passados e futuros, forem multiplicados pelo mesmo $c > 0$, o número de rodadas $L/V$ não muda.
:::

::: demonstracao
A nova soma dos que faltam é $cL$, porque multiplicar cada parcela por $c$ multiplica a soma. Pelo mesmo motivo, a nova velocidade é $cV$. A divisão dá $cL/cV = L/V$.
:::

É a justificativa exata da frase da primeira passada, "pontos divididos por pontos dão rodadas". O time pode dizer que a busca vale 3, 8 ou 300. A previsão é a mesma, desde que **tudo** use a mesma régua.

::: teorema Manter só a ordem pode mudar a previsão
Existem duas pontuações que ordenam os itens do mesmo jeito e dão previsões diferentes.
:::

::: demonstracao
Um exemplo é suficiente. O time terminou dois itens pequenos em uma rodada, e falta um grande. Na primeira pontuação, os pequenos valem 1 e o grande, 4: a velocidade é 2 e faltam $4/2 = 2$ rodadas. Na segunda, os pequenos valem 1 e o grande, 10: a ordem é a mesma, e faltam $10/2 = 5$ rodadas. As duas concordam sobre qual é maior e discordam sobre o prazo.
:::

A consequência é direta. Um time que trata os pontos como "pequeno, médio e grande com números" não pode somá-los com segurança. Camisetas P, M e G são honestas justamente porque ninguém tenta somar.

```svg alt="Duas réguas paralelas de mesmo comprimento; o carrinho cai em 13 na régua do time A e em 5 na do time B, no mesmo lugar" legenda="Compare as posições, e não os números. O carrinho ocupa o mesmo lugar nas duas réguas; cada time marcou a sua com outro espaçamento."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="20" y="30" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">régua do time A</text><path d="M20 56H380" stroke="#f472b6" stroke-width="4"/><path d="M20 50V62" stroke="#f472b6" stroke-width="2"/><path d="M45 50V62" stroke="#f472b6" stroke-width="2"/><path d="M71 50V62" stroke="#f472b6" stroke-width="2"/><path d="M96 50V62" stroke="#f472b6" stroke-width="2"/><path d="M122 50V62" stroke="#f472b6" stroke-width="2"/><path d="M147 50V62" stroke="#f472b6" stroke-width="2"/><path d="M172 50V62" stroke="#f472b6" stroke-width="2"/><path d="M198 50V62" stroke="#f472b6" stroke-width="2"/><path d="M223 50V62" stroke="#f472b6" stroke-width="2"/><path d="M248 50V62" stroke="#f472b6" stroke-width="2"/><path d="M274 50V62" stroke="#f472b6" stroke-width="2"/><path d="M299 50V62" stroke="#f472b6" stroke-width="2"/><path d="M325 50V62" stroke="#f472b6" stroke-width="2"/><path d="M350 50V62" stroke="#f472b6" stroke-width="2"/><path d="M375 50V62" stroke="#f472b6" stroke-width="2"/><text x="20" y="80" font-size="15" fill="#f472b6" text-anchor="middle">0</text><text x="147" y="80" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">5</text><text x="223" y="80" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">8</text><text x="368" y="80" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">13</text><text x="20" y="140" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">régua do time B</text><path d="M20 166H380" stroke="#6aaeff" stroke-width="4"/><path d="M20 160V172" stroke="#6aaeff" stroke-width="2"/><path d="M86 160V172" stroke="#6aaeff" stroke-width="2"/><path d="M152 160V172" stroke="#6aaeff" stroke-width="2"/><path d="M218 160V172" stroke="#6aaeff" stroke-width="2"/><path d="M284 160V172" stroke="#6aaeff" stroke-width="2"/><path d="M350 160V172" stroke="#6aaeff" stroke-width="2"/><text x="20" y="190" font-size="15" fill="#6aaeff" text-anchor="middle">0</text><text x="152" y="190" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">2</text><text x="218" y="190" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">3</text><text x="350" y="190" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">5</text><path d="M350 64V158" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M20 108H350"/></circle><text x="342" y="100" font-size="15" fill="#facc15" text-anchor="end">o mesmo carrinho</text><text x="200" y="218" font-size="15" fill="#e6edf3" text-anchor="middle">13 em cima e 5 embaixo: um item só</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">o comprimento é igual; muda a marcação</text></svg>
```

## Transformar qualidades em um número só é um ato social
Os sociólogos têm nome para o que acontece quando coisas diferentes ganham uma medida comum: **comensuração**. Wendy Espeland e Mitchell Stevens tratam o assunto como um processo social, e não como um passo técnico. Pôr coisas na mesma escala é uma forma de poder. Dizer que algo **não** tem medida comum também é uma posição, com consequências [@espeland1998].

A lente serve bem à Girassol. O carrinho tem risco de fraude. A busca precisa ser rápida para quem tem conexão ruim. O frete depende de uma empresa de fora. São problemas de naturezas distintas. Ao receberem 13, 8 e 8, passam a caber na mesma soma, e o conselho pode perguntar "quantas horas são?". A conta ficou possível, e três conversas ficaram mais fáceis de pular.

Isso tem ganho real. Sem a soma, Dalva não saberia quando começar a produzir. O cuidado é lembrar o que a soma apagou e quem decidiu apagar. Um hábito ajuda: nunca mostrar o total sem os três itens que mais preocupam, pelo nome.

## Uma objeção de peso: a escala não manda no dado
Seria cômodo concluir que somar pontos é proibido. Paul Velleman e Leland Wilkinson escreveram contra esse tipo de proibição. Para eles, escolher a análise pelo tipo da escala é perigoso, a classificação é rígida demais para dados reais e obedecê-la leva a jogar informação fora. O argumento central é prático: a experiência mostra que contas "proibidas" muitas vezes produzem resultados úteis, e o próprio Stevens admitiu isso [@velleman1993, p. 67-68].

A crítica desloca a pergunta. Em vez de "o ponto é ordinal ou de razão?", pergunte "somar pontos, **neste time**, prevê o que acontece?". Isso se testa. Pegue rodadas antigas, preveja com o que se sabia na época e compare. Se a previsão funciona, a soma se justifica pelo uso. Se não funciona, nenhuma teoria de escalas a salva.

As duas posições se completam. A teoria diz **o que pode dar errado** e em que condição. O teste diz **se está dando errado** aqui. Esta aula usa as duas nessa ordem.

# imagine
## O que a bacia mostra e o que ela esconde
**Onde acerta.** A bacia serve muito bem a quem a usa. Dona Lúcia sabe quantas vende por manhã e não precisa de balança. Também é verdade que comparar bacias de bancas diferentes não diz quem vende mais fruta.

**Onde engana.** A bacia de plástico tem tamanho fixo. A do time, não. Ninguém percebe quando ela encolhe, porque ninguém consegue pô-la ao lado da bacia do ano passado. Se Dona Lúcia fosse premiada por número de bacias, compraria bacias menores, e todo mundo veria. No time, a mesma troca acontece dentro da cabeça das pessoas, sem má-fé.

**O que esconde.** Na feira, dá para pesar as laranjas e resolver a dúvida. No software não há balança: o trabalho só tem tamanho conhecido depois de feito, e mesmo aí depende de quem fez. A analogia faz parecer que o problema é a falta de um padrão. O problema é também a falta de uma laranja.

# preveja
## A média diz 6, e a conta completa diz "6 ou 7"
A folha de Jussara tem uma linha para a média e duas para os extremos. A previsão habitual é tratar os três números como igualmente possíveis, ou então tomar a média como certeza. As duas leituras falham, e dá para mostrar quanto.

Suponha que cada rodada futura repita uma das cinco passadas, sorteada, com chances iguais. Não é preciso simular: contamos todas as sequências possíveis e o peso de cada uma.

| Rodadas até terminar os 120 pontos | Chance |
|---|---|
| 5 | 0,4% |
| 6 | 52,9% |
| 7 | 45,8% |
| 8 | 1,0% |

As pontas da faixa, 5 e 8, quase nunca acontecem. Para terminar em 5, seria preciso somar 120 em cinco rodadas, e só sequências com muitas de 25 conseguem. A surpresa está no meio. A divisão $120 \div 20$ dá exatamente 6, e mesmo assim a chance de precisar de uma sétima rodada é quase metade. Uma única rodada um pouco abaixo da média já deixa um resto, e o resto custa uma rodada inteira.

Daí uma melhoria pequena para o mural: "6 ou 7 rodadas, se nada novo entrar". A faixa de 5 a 8 continua útil como alerta dos extremos. O sorteio supõe que as rodadas não influenciam umas às outras e que cinco delas representam o futuro. Cinco são poucas: o desvio entre rodadas é de 3,8 pontos, e a própria média tem uma incerteza de cerca de 1,7. [aula:previsao] faz isso com históricos maiores.

## Comparar é natural, e a direção da comparação muda o resultado
O argumento a favor dos pontos costuma ser psicológico: pessoas são ruins em dizer quanto algo leva e boas em dizer qual é maior. A segunda metade é menos segura do que parece.

Magne Jørgensen fez quatro estudos com profissionais de software da Ucrânia, do Vietnã e da Tailândia. No que trata de pontos, treinou 62 pessoas e as dividiu por sorteio. Um grupo recebeu uma história **pequena** como referência, valendo 10, e estimou a grande. O outro recebeu a **grande**, valendo 10, e estimou a pequena [@jorgensen2013, p. 7].

| Referência | Resposta mediana | O que isso diz sobre a grande |
|---|---|---|
| A pequena vale 10 | A grande vale 23 | 2,3 vezes a pequena |
| A grande vale 10 | A pequena vale 3 | 3,3 vezes a pequena |

As duas histórias eram as mesmas. A razão mudou com o ponto de partida. A explicação vem de Amos Tversky: ao comparar, olhamos as características do objeto que está sendo julgado e desprezamos as que só existem na referência. Com isso, as coisas parecem mais parecidas do que são [@jorgensen2013, p. 4]. O autor chama o efeito de **assimilação**.

A recomendação que sai daí contraria um conselho popular. Muitos guias mandam escolher a menor história e chamá-la de 1. Jørgensen sugere evitar uma referência pequena e cita uma réplica, não publicada, em que a de tamanho médio distorceu menos [@jorgensen2013, p. 9-10].

::: limite O tamanho dessa evidência
A diferença no estudo sobre pontos teve $p = 0{,}06$, com teste de um lado só. As pessoas tinham de 20 a 30 minutos por tarefa e não iriam executar o trabalho. O próprio autor espera que o efeito diminua ou suma quando a equipe conhece bem os itens [@jorgensen2013, p. 3-9]. Trate como motivo para testar a sua referência, e não como lei.
:::

## As cartas empurram a resposta
As cartas do *planning poker* não têm todos os números. A escala mais comum vai de 0 e ½ até 100, passando por 1, 2, 3, 5, 8, 13, 20 e 40. A justificativa é boa: quanto maior o item, menor a precisão, então não faz sentido oferecer 21 e 22. A previsão seria de que a escala só arredonda.

Ritesh Tamrakar e Jørgensen testaram. Estudantes receberam a mesma tarefa e circularam um número de horas. Metade viu a escala completa, de 1 a 40. Metade viu a escala com saltos. As medianas foram 20 e 8 horas. Repare: 20 e 8 são os valores do **meio** de cada escala [@tamrakar2012, p. 2-3].

No segundo estudo, dezesseis profissionais do Nepal estimaram dez requisitos em equipe. Com a escala de saltos, a mediana caiu 26%. Entre as equipes que se consideravam mais competentes naquele requisito, a diferença desapareceu [@tamrakar2012, p. 4]. Quem não sabe procura o centro do que lhe oferecem.

Para o time da Girassol, isso importa pouco se a escala for sempre a mesma: um empurrão constante estica a régua por igual, e o primeiro teorema cuida do resto. Importa muito se o time mudar de baralho no meio, ou se alguém converter ponto em hora.

## Seis cabeças valem menos que seis, se conversaram antes
Por que virar as cartas ao mesmo tempo? A estatística dá uma resposta precisa. Suponha que cada pessoa erre com desvio $\sigma$ e que os erros de duas pessoas tenham correlação $r$. A média de $n$ votos erra com desvio

$$ \sigma \sqrt{\, r + \frac{1-r}{n} \,} $$

O primeiro termo não depende de $n$. Ele é o que o grupo inteiro erra junto, e nenhuma pessoa a mais o elimina.

| Pessoas | Erros independentes, $r = 0$ | Erros parecidos, $r = 0{,}5$ |
|---|---|---|
| 1 | 1,00 | 1,00 |
| 3 | 0,58 | 0,82 |
| 6 | 0,41 | 0,76 |
| 12 | 0,29 | 0,74 |

Com votos independentes, seis pessoas cortam o erro a menos da metade. Com erros que andam juntos, a sexta quase não acrescenta nada, e a décima segunda, menos ainda. Quem fala primeiro aumenta $r$. Também aumenta $r$ chamar seis pessoas com a mesma formação e a mesma experiência. Se a sala inteira só conhece a tela, todas vão esquecer o banco de dados na mesma hora. Uma pessoa do atendimento, que erra **por outros motivos**, melhora a média mais do que a sétima especialista. Os valores são uma conta desta aula, e a correlação do seu time é desconhecida.

## O jogo resolve um problema de conversa, e só às vezes o de precisão
James Grenning descreveu o jogo em 2002, em três páginas. O incômodo dele não era a precisão. Era a reunião em que duas pessoas discutiam por vinte minutos e o resto dormia. A solução: cada um escreve a sua estimativa sem falar, todos viram ao mesmo tempo, e quem ficou nos extremos explica [@grenning2002, p. 1-2]. As cartas dele nem eram a sequência de Fibonacci: iam de 1, 2, 3, 5 e 7 a 10, e depois infinito [@tamrakar2012, p. 2].

Virar as cartas ao mesmo tempo protege contra a âncora de quem fala primeiro. O efeito na precisão depende do que se estima. Nils Christian Haugen comparou, em quatro entregas do mesmo sistema, 51 itens estimados em conversa livre e 50 com as cartas. O erro mediano caiu de 33% para 25%. Separando os itens, o ganho veio das tarefas **familiares**. Nas desconhecidas, as cartas foram pior, em uma comparação de só vinte itens [@haugen2006, p. 14-17].

A leitura mais provável é que votar rápido funciona quando o grupo já sabe a resposta, e atrapalha quando falta investigar. As duas primeiras entregas usaram um método e as duas seguintes, o outro. A experiência acumulada pode explicar parte da melhora. Use o jogo para descobrir **onde** o grupo discorda. Diante de um item desconhecido, a carta certa é a que pede um estudo curto.

# rodar
## O que muda quando a lista cresce
No desafio da primeira passada, chegavam 4 pontos novos por rodada, e a loja passava a precisar de 6, 8 ou 11 rodadas. Existe uma fórmula para isso, e ela mostra onde está o perigo.

::: teorema Rodadas com chegada constante
Um time termina $V$ pontos por rodada. No fim de cada rodada em que ainda sobra trabalho, entram $a$ pontos, com $a < V$. Partindo de $L > V$ pontos, o número de rodadas é
$$ n = \left\lceil \frac{L - a}{V - a} \right\rceil $$
:::

::: demonstracao
Depois de $k$ rodadas incompletas, saíram $kV$ pontos e entraram $ka$. Restam $L - k(V-a)$. A lista termina na rodada $n$ quando o que resta antes dela cabe em uma rodada: $L - (n-1)(V-a) \le V$. Isolando, $n - 1 \ge (L-V)/(V-a)$. Somando 1 dos dois lados, $n \ge (L-V)/(V-a) + (V-a)/(V-a) = (L-a)/(V-a)$. O menor inteiro que satisfaz é o teto da fração.
:::

Confira com a Girassol. Com $V=25$: $116/21 \approx 5{,}5$, seis rodadas. Com $V=20$: $116/16 = 7{,}25$, oito. Com $V=15$: $116/11 \approx 10{,}5$, onze. São os números do desafio.

O perigo mora no denominador. Ele é a diferença entre duas quantidades parecidas, e diferenças pequenas são instáveis. Com $V = 20$ e $a = 4$, faltam 8 rodadas. Se as chegadas dobrarem para 8, são 10. Se forem 16, são 26. A velocidade não mudou em nenhum dos casos. Um time que só acompanha a velocidade vê tudo normal enquanto o prazo foge.

Por isso, o par que vale a pena anotar é **quanto saiu e quanto entrou**. Muitos quadros só mostram o primeiro.

```svg alt="Barras com a chance de terminar em cada rodada: sem chegadas, 6 com 53% e 7 com 46%; com 4 pontos novos, 7 com 34%, 8 com 55% e 9 com 9%" legenda="Barra cheia: ninguém acrescenta trabalho. Barra tracejada: entram 4 pontos por rodada. As pontas da faixa quase nunca acontecem."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><rect x="30" y="174" width="22" height="2" fill="#6aaeff"/><text x="53" y="196" font-size="15" fill="#e6edf3" text-anchor="middle">5</text><rect x="90" y="60" width="22" height="116" fill="#6aaeff"/><rect x="115" y="174" width="22" height="2" fill="#facc15" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3" fill-opacity=".35"/><text x="113" y="196" font-size="15" fill="#e6edf3" text-anchor="middle">6</text><rect x="150" y="75" width="22" height="101" fill="#6aaeff"/><rect x="175" y="101" width="22" height="75" fill="#facc15" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3" fill-opacity=".35"/><text x="173" y="196" font-size="15" fill="#e6edf3" text-anchor="middle">7</text><rect x="210" y="174" width="22" height="2" fill="#6aaeff"/><rect x="235" y="54" width="22" height="122" fill="#facc15" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3" fill-opacity=".35"/><text x="233" y="196" font-size="15" fill="#e6edf3" text-anchor="middle">8</text><rect x="295" y="155" width="22" height="21" fill="#facc15" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3" fill-opacity=".35"/><text x="293" y="196" font-size="15" fill="#e6edf3" text-anchor="middle">9</text><rect x="355" y="174" width="22" height="2" fill="#facc15" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3" fill-opacity=".35"/><text x="353" y="196" font-size="15" fill="#e6edf3" text-anchor="middle">10</text><path d="M20 176H388" stroke="#94a3b8" stroke-width="2"/><text x="98" y="50" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">53%</text><text x="158" y="66" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">46%</text><text x="236" y="46" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">55%</text><text x="284" y="146" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">9%</text><rect x="22" y="230" width="14" height="14" fill="#6aaeff"/><text x="42" y="243" font-size="15" fill="#6aaeff" text-anchor="start">lista parada</text><rect x="202" y="230" width="14" height="14" fill="#facc15" fill-opacity=".35" stroke="#facc15" stroke-width="2" stroke-dasharray="4 3"/><text x="222" y="243" font-size="15" fill="#facc15" text-anchor="start">4 pontos novos</text><text x="200" y="216" font-size="15" fill="#a9b7c6" text-anchor="middle">rodadas até terminar</text></svg>
```

O desenho junta a chegada com o sorteio da parte anterior. Com 4 pontos novos por rodada, a chance se concentra em 7 (34%) e 8 (55%), com 9% para 9 rodadas. A faixa de 6 a 11 do mural é honesta e larga. A frase mais útil para Dalva seria "7 ou 8 rodadas; 9 se tivermos azar", com a promessa de refazer a conta.

## Somar pontos ou contar itens?
Se a régua dá tanto trabalho, por que não contar itens? Martin Fowler relata que vários times olharam o próprio histórico e concluíram que os pontos não previam melhor do que a simples contagem. Itens grandes e pequenos se compensam com o tempo. Ele acrescenta que conheceu times satisfeitos com cada um dos dois jeitos [@fowler2013]. Huimin Li, da Thoughtworks, mostrou os dois gráficos de uma entrega de três meses: a diferença mal se vê. O time passou a contar e manteve a conversa sobre tamanho [@li2013].

São relatos de quem usa, sem grupo de comparação. Não encontramos, nesta busca, um estudo controlado sobre o assunto. Dá para entender quando a contagem perde, com uma simulação desta aula. Um time faz 60 itens. Depois de cinco rodadas, prevê o total de rodadas de duas maneiras. A tabela mostra o erro mediano de cada uma, em 4 mil projetos sorteados por linha.

| Tamanho dos itens | Pontuação do time | Erro com pontos | Erro com contagem |
|---|---|---|---|
| Parecidos | Cuidadosa | 6% | 6% |
| Parecidos | Imprecisa | 8% | 7% |
| Variados | Cuidadosa | 6% | 9% |
| Muito variados | Cuidadosa | 8% | 12% |
| Muito variados | Imprecisa | 10% | 13% |

Com itens parecidos, contar empata, ou ganha quando a pontuação é ruim. Com itens de tamanhos muito diferentes, os pontos levam vantagem. A regra prática sai daí: **quebre os itens até ficarem parecidos e conte**; se não der para quebrar, pontue. O trabalho de quebrar traz um ganho extra, que a simulação não mede. Itens menores escondem menos surpresas.

::: limite O que a simulação supõe
A ordem dos itens foi sorteada. Se o time fizer primeiro todos os pequenos, a contagem engana por muito mais, risco que Fowler também aponta [@fowler2013]. Os números dependem dos valores que escolhemos para a variação. Eles mostram a direção do efeito, e não o tamanho dele no seu time.
:::

## Do ponto ao dinheiro sem passar pela hora
Renato queria horas porque precisava de um orçamento. A pergunta dele é legítima, e existe um caminho que não força o ponto a virar hora.

Uma rodada tem um custo quase fixo: são as mesmas pessoas durante duas semanas. Suponha que a rodada da Girassol custe 18 mil reais, número inventado. Com a previsão de 7 ou 8 rodadas, a loja custa de 126 a 144 mil reais. Se der azar, 9 rodadas, 162 mil. O ponto entrou só para contar rodadas e desapareceu na divisão.

A tentação é calcular "o custo do ponto": 18 mil divididos por 20 dá 900 reais. O número parece útil e abre três portas ruins. Alguém multiplica 900 por 13 e pergunta se o carrinho vale 11.700 reais. Alguém compara 900 com o custo do ponto de outro time, o que o teorema das réguas mostrará que não tem sentido. E, quando a régua encolher, o "custo por ponto" cairá sozinho, e será comemorado como eficiência.

Para decidir se o carrinho vale a pena, a pergunta melhor é "quantas rodadas a loja abriria antes, se ele ficasse para depois?". Ela dá uma resposta em semanas e em dinheiro, para o conjunto, onde a soma funciona.

## Uma sessão de pontuação que serve para alguma coisa
Este roteiro cabe em 40 minutos, para oito a dez itens. A ordem vem da evidência discutida; os tempos são sugestão da aula.

1. **Releia três itens prontos (5 min).** Um pequeno, um médio e um grande, com os pontos que receberam. É a única defesa contra uma régua que encolhe sem ninguém notar.
2. **Comece por um item médio (5 min).** Compare-o com o item médio da memória, e não com o menor.
3. **Votem ao mesmo tempo (2 min por item).** Só os extremos falam. A pergunta para cada um é "o que você viu que nós não vimos?".
4. **Anote a discordância.** Um item que recebeu 3 e 13 não vale 8. Vale uma investigação, com dono e prazo.
5. **Quebre o que passar do limite.** Se um item é maior que metade da velocidade, ele sozinho decide se a rodada dá certo.
6. **Pare.** Se todos votam igual em cinco itens seguidos, a sessão já entregou o que podia.
7. **Atualize saída e entrada.** Dois números, no mural, no mesmo dia.

O produto principal da reunião está no passo 4. O número é um subproduto da conversa. Times que apagam a conversa e guardam o número ficam com a parte mais fraca.

# linhas
## A primeira linha da folha esconde uma decisão: o que conta como pronto
"Pontos concluídos: 18, 22, 15, 20 e 25." A primeira passada disse que item pela metade vale zero. Parece rigor excessivo. É o que impede a velocidade de virar ficção.

James Shore escreveu um caso didático, montado com pedaços de projetos que viu, sobre um time que soma pontos de itens meio feitos. A velocidade anunciada passa de 15 e chega a 17. Quando o time resolve contar só o que ficou pronto do início ao fim, descobre que as três últimas foram 2, 3 e 0 [@shore2008]. O mesmo item tinha sido contado em mais de uma rodada.

A regra do zero tem uma razão matemática. Se itens incompletos contam a cada rodada em que aparecem, a soma das velocidades passa do total de pontos que existiam. A divisão que dá o prazo perde o sentido, porque o numerador e o denominador deixam de falar do mesmo trabalho. O que "pronto" significa é assunto de [aula:dod].

## A régua que encolhe sem que ninguém minta
Imagine que o time pontue cada vez um pouco mais alto. Pode ser por cautela, por pressão ou porque o item de referência foi esquecido. Suponha 5% por rodada. A velocidade começa em 20. Dez rodadas depois, está perto de 33, e o time entrega exatamente os mesmos itens.

O gráfico mostra um time 63% mais rápido. Nada mudou no mundo.

O estrago na previsão é mais sutil. Se todos os itens que faltam fossem repontuados com a régua nova, o primeiro teorema garantiria a previsão. Na prática, os que faltam foram pontuados há meses, com a régua antiga. A conta divide pontos antigos por velocidade nova.

::: exemplo A Girassol com a régua inflada
Faltam 120 pontos, na régua antiga. O time entrega por rodada o que antes seriam 20 pontos, e agora os chama de 26. A conta diz $120 \div 26 \approx 4{,}6$, ou seja, 5 rodadas. O trabalho ainda pede $120 \div 20 = 6$. O mural promete uma rodada a menos, e a inflação, que parecia inofensiva, virou atraso.
:::

O antídoto é barato: a cada dois ou três meses, repontue sem olhar três itens já prontos. Se eles voltarem com números maiores, a régua encolheu. Nesse caso, corrija a velocidade ou repontue a lista. Não repreenda o time. A deriva é o esperado quando a referência só existe na memória.

## A ficha da régua
Quase nenhum time escreve a própria régua. Uma folha resolve, e ela muda a conversa quando alguém novo chega. O exemplo abaixo é da Girassol, fictícia.

| Campo | Preenchido |
|---|---|
| O que o ponto quer medir | Esforço do time inteiro até ficar pronto, com testes |
| Âncora pequena, 2 pontos | "Mudar o texto da página de contato", março |
| Âncora média, 5 pontos | "Busca por nome da peça", abril |
| Âncora grande, 13 pontos | "Carrinho com cálculo de frete", maio |
| O que entra no ponto | Teste, revisão, publicação |
| O que fica fora | Conserto de defeito recente, plantão, reunião |
| Limite para quebrar | Acima de 8 |
| Quem pontua | Quem vai fazer, com alguém de atendimento |
| Última conferência às cegas | 10/12: as âncoras voltaram com 2, 5 e 13 |
| Para que o número **não** serve | Comparar times, avaliar pessoas, cobrar aumento |

A última linha é a mais importante para mostrar fora do time. Ela transforma um pedido difícil ("por favor, não use isso contra nós") em regra escrita antes da briga. As âncoras são itens reais, com nome e mês, porque "um item médio" cada um imagina de um jeito.

## Arredondar item por item quase não estraga a soma
Outra dúvida comum: se cada item é forçado a caber em 1, 2, 3, 5, 8, 13 ou 21, o erro não se acumula? Menos do que se imagina.

::: teorema O erro da soma não passa do maior erro relativo
Sejam $x_1, \dots, x_m > 0$ os tamanhos e $r_1, \dots, r_m$ os valores arredondados. Se cada arredondamento erra no máximo uma fração $\varepsilon$ do tamanho, então a soma também erra no máximo a fração $\varepsilon$.
:::

::: demonstracao
O erro da soma é $\left\lvert \sum (r_i - x_i) \right\rvert$. Pela desigualdade triangular, ele é no máximo $\sum \lvert r_i - x_i \rvert$. Cada parcela é no máximo $\varepsilon x_i$, e a soma delas é $\varepsilon \sum x_i$. Dividindo pela soma verdadeira, sobra $\varepsilon$.
:::

Entre 2 e 21, arredondar para o valor mais próximo da escala erra no máximo 25%, e o pior caso está no meio entre 3 e 5. Esse é o limite se todos os erros forem para o mesmo lado. Com itens variados, eles se cancelam. Em uma simulação desta aula, com 60 itens, nove em cada dez somas ficaram entre 5,5% abaixo e 1,6% acima do total verdadeiro.

A conclusão tem um lado incômodo. O arredondamento não é o problema. Discutir por quinze minutos se um item é 5 ou 8 tem retorno quase nulo na previsão. O que estraga a soma são os erros que vão **todos para o mesmo lado**: esquecer testes em cada item, por exemplo. Contra esses, o cancelamento não ajuda.

## Dois times: por que a comparação não tem resposta, e quando passa a ter
O quadro dos dois times da primeira passada mostra que 34 e 13 podem ser o mesmo trabalho. Falta dizer algo mais forte. Com os pontos e nada além deles, a pergunta "quem produziu mais?" não tem resposta possível.

::: teorema Velocidades de réguas desconhecidas são compatíveis com qualquer razão
Suponha que o time A anote $V_A = \alpha\, w_A$ e o time B, $V_B = \beta\, w_B$, em que $w$ é o trabalho feito e $\alpha$ e $\beta$ são as réguas, positivas e desconhecidas. Para qualquer razão $\rho > 0$, existem réguas em que $w_A / w_B = \rho$.
:::

::: demonstracao
Escolha $\beta = 1$ e $\alpha = V_A / (\rho V_B)$. Então $w_B = V_B$ e $w_A = V_A/\alpha = \rho V_B$. A razão entre os trabalhos é $\rho$, e os valores anotados são exatamente $V_A$ e $V_B$.
:::

Nenhum gráfico, média móvel ou painel mais bonito escapa disso. A informação não está nos dados.

Ela aparece se os dois times pontuarem **itens em comum**. No quadro da aula, os quatro itens eram os mesmos. As razões entre as notas são $5/2 = 2{,}5$, $8/3 \approx 2{,}7$, $13/5 = 2{,}6$ e $8/3 \approx 2{,}7$. São quase constantes. As réguas diferem por um fator perto de 2,6, e os 34 pontos de A equivalem a 13 de B. Com itens-âncora, a conversão existe.

Então dá para comparar times? Dá para converter **réguas**, enquanto a razão for estável, no tipo de trabalho das âncoras. Comparar produtividade é outra coisa. Exige que os contextos sejam parecidos: código antigo, dependência de outras áreas, plantão, gente nova. A conversão resolve a parte fácil e dá aparência de que resolveu a difícil.

## A reunião em que 52 pareceu o dobro de 26
Uma seguradora agrícola, fictícia, tem dois times. O de apólices anota 52 pontos por rodada. O de sinistros, que cuida do pedido de quem perdeu a safra, anota 26. Samira, diretora de tecnologia, põe os dois números no mesmo slide e pergunta: "por que um rende o dobro?".

Ninguém ali quer humilhar ninguém. Samira tem duas vagas para distribuir e vai defendê-las no financeiro na sexta. Otávio, das apólices, não pediu a comparação, mas gosta do que ela mostra: o time dele melhorou de verdade no último ano. Valquíria, dos sinistros, sente o rosto esquentar. E ela tem a resposta no caderno.

Os dois times pontuaram três itens em comum no mês passado. Sinistros deu 3, 5 e 8, soma 16. Apólices deu 5, 8 e 13, soma 26. A razão é 1,6. Na régua de apólices, os 26 de Valquíria viram uns 42. E o time dela passa um dia em cada cinco atendendo telefonema de safra. Descontado esse dia, $42 \div 0{,}8$ dá quase 53. A diferença sumiu.

### Ganhar a discussão ou mudar a pergunta
Valquíria pode mostrar a conta agora. Venceria em dois minutos. O preço aparece depois: ao converter, ela aceita que a disputa seja em pontos. No trimestre seguinte, alguém pedirá a conversão atualizada, e os dois times terão um motivo para discutir a nota de cada âncora. Otávio, corrigido na frente da diretora, também não esquecerá.

Pode calar e procurar Samira mais tarde. Protege Otávio, e o slide segue para o financeiro como está.

Ela escolhe um terceiro caminho, com uma frase: "Esses números usam réguas diferentes, e eu posso mostrar a conta a quem quiser. Que decisão você precisa tomar com eles?". Samira responde: "onde pôr duas pessoas". Então os pontos saem da mesa. O que interessa é quem está esperando. Um pedido de sinistro leva 19 dias para ter resposta; uma apólice, 6. Otávio é o primeiro a dizer que uma das vagas não deveria ir para ele.

**O que custou.** O slide simples cabia em dez segundos, e a fila de sinistros precisou de explicação. O financeiro aprovou uma vaga, e pediu mais dados para a segunda. Valquíria telefonou a Otávio no mesmo dia, para dizer que a melhora do time dele era real e merecia ser contada com outra medida.

### Comparar funciona, e esse é o perigo
Seria cômodo dizer que ranking não move ninguém. Move. Gary Charness, David Masclet e Marie Claire Villeval pagaram um valor fixo a participantes de um laboratório para fazer uma tarefa sem prestígio. Informar a posição de cada um subiu a produção média de 23,15 para 28,84 unidades [@charness2014, p. 12]. Fora do laboratório, Jordi Blanes i Vidal e Mareike Nossol analisaram os registros de uma empresa que pagava por peça e passou a informar às pessoas a posição delas em pagamento e produtividade. A produtividade subiu, e durou [@blanesividal2011].

A outra metade do experimento explica o cuidado. Quando se podia pagar para estragar o resultado alheio, 35% das pessoas o fizeram ao menos uma vez, e outras 35%, quando podiam pagar para inflar o próprio número. Não havia prêmio nenhum [@charness2014, p. 16]. Com sabotagem possível, a produção final caiu para 25,09 [@charness2014, p. 12]. São estudantes de graduação, em grupos de três. A ponte até times é desta aula: onde o número é difícil de inflar, comparar pode animar. Ponto se infla com uma opinião.

::: exercicio A resposta em trinta segundos
Na reunião, a sua chefia mostra um gráfico em que o seu time aparece na frente de outro, medido em pontos. Você sabe que as réguas são diferentes. Escreva o que diz na hora, em até três frases, e a mensagem que manda depois a quem coordena o outro time.
:::
::: solucao
Na hora: "Obrigada, e preciso corrigir uma coisa a nosso favor: os dois times usam réguas diferentes, e este gráfico não diz quem faz mais. Se a decisão é sobre prioridade, trago até quinta o tempo de espera de cada fila". Depois: "Falei hoje que o gráfico não compara os times. Se quiser, olhamos juntos que número ajudaria você também".

**Correção, de 0 a 5.** Corrige um erro que favorecia você (1). Explica a régua em uma frase, sem aula (1). Pergunta ou nomeia a decisão (1). Oferece uma medida que responde a ela, com data (1). A mensagem não busca gratidão nem fala mal de quem fez o gráfico (1).
:::

**Um degrau acima.** Quem é principal combina com os pares, antes da reunião, que dado cada pergunta da direção merece, para que ninguém precise se defender ao vivo. Uma diretora olha o que causou: Samira pediu "um número por time" porque o financeiro lhe pede um número por área. Enquanto ela repassar a pergunta sem traduzir, alguém embaixo vai fabricar a resposta.

## O governo brasileiro padronizou o ponto
A regra "ponto só vale dentro do time" acaba de ganhar um desafio oficial. Em 2026, o Ministério da Gestão publicou a versão 3.0 do Roteiro de Métricas do SISP, o sistema que reúne os órgãos de tecnologia do Executivo federal. Uma das métricas é o **Story Points Padronizado**, ou SPP [@sisp2026, p. 206-208].

O documento concorda com o diagnóstico desta aula. Diz que o ponto tradicional nasce da percepção do time, depende do contexto e varia entre equipes [@sisp2026, p. 208-209]. A solução proposta é tirar a percepção. A contagem tem quatro passos [@sisp2026, p. 236-241]:

1. Escolher o tipo da história: consulta simples vale 1; entrada ou alteração de dados, 2; processamento com regras, 3; integração externa, 4.
2. Somar 1 para cada fator técnico escrito nos critérios de aceitação, como dez ou mais campos, alteração de sistema legado ou exigência de lei.
3. Somar tipo e fatores.
4. Converter o total por uma tabela: 1 e 2 viram 1; 3 e 4 viram 3; 5 e 6 viram 5; de 7 a 9, 8; de 10 a 12, 13; acima de 12, 21.

```svg alt="Escada: somas 1 e 2 viram 1 ponto; 3 e 4 viram 3; 5 e 6 viram 5; 7 a 9 viram 8; 10 a 12 viram 13; acima de 12 viram 21" legenda="Cada degrau é uma faixa da tabela oficial. A linha tracejada mostra o que seria se um fator valesse sempre um ponto."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><path d="M44 20V190H388" fill="none" stroke="#64748b" stroke-width="2"/><path d="M44 190L373 84" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 5"/><path d="M57 182H102" stroke="#34d399" stroke-width="6"/><text x="79" y="173" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">1</text><path d="M104 167H149" stroke="#34d399" stroke-width="6"/><text x="126" y="158" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">3</text><path d="M151 152H196" stroke="#34d399" stroke-width="6"/><text x="173" y="143" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">5</text><path d="M198 129H266" stroke="#34d399" stroke-width="6"/><text x="232" y="120" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">8</text><path d="M268 91H337" stroke="#fb8b8b" stroke-width="6"/><text x="302" y="82" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">13</text><path d="M339 30H384" stroke="#fb8b8b" stroke-width="6"/><text x="361" y="21" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">21</text><text x="91" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="138" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="185" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="256" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">9</text><text x="326" y="210" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><text x="212" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">soma do tipo e dos fatores</text><text x="52" y="34" font-size="15" fill="#a9b7c6" text-anchor="start">pontos</text><text x="200" y="256" font-size="15" fill="#e6edf3" text-anchor="middle">De 9 para 10, um fator vale 5 pontos.</text></svg>
```

O que isso resolve e o que não resolve? A análise a seguir é desta aula.

**Resolve a régua escondida.** Duas pessoas com o mesmo texto e a mesma tabela tendem a chegar perto. A tabela é uma régua escrita, que qualquer uma pode contestar.

**Troca o que é medido.** O SPP conta características do pedido. Ele não olha para o sistema onde o pedido vai entrar. Uma consulta simples em um sistema de trinta anos, sem testes, vale 1, ou 2 na soma se o legado for mencionado, e continua valendo 1 depois da conversão. O esforço pode ser dez vezes maior. O documento o chama de estimativa de esforço baseada em complexidade funcional observável [@sisp2026, p. 234]. São duas coisas, e a ligação entre elas precisa ser medida em cada órgão.

**Quebra a soma.** A tabela tem degraus. Uma história de total 5 vale 5 pontos. Dividida em duas de total 3, vale $3 + 3 = 6$. Uma de total 12 vale 13. Dividida em duas de total 6, vale $5 + 5 = 10$. O mesmo trabalho muda de tamanho conforme o corte. De 9 para 10, um único fator a mais acrescenta 5 pontos. Quem redige a história ganha influência sobre a medida.

**Depende do texto.** Só conta o fator escrito, e é proibido inferir [@sisp2026, p. 238]. Isso premia critérios bem escritos, o que é bom. Também premia critérios **longos**, o que não é.

O próprio roteiro coloca um limite importante: o SPP não deve ser usado exclusivamente para pagamento. A recomendação é apoiar o planejamento e acompanhar a produtividade mínima esperada [@sisp2026, p. 208]. O segundo uso já é uma cobrança, e a parte sobre o que dá errado mostra o que costuma acontecer com medidas cobradas. Não encontramos, nesta busca, estudo que tenha medido se duas pessoas chegam ao mesmo SPP. O documento afirma que a mesma entrada tende a dar o mesmo resultado [@sisp2026, p. 209]. É uma hipótese boa e barata de testar.

## O que se aprendeu com quarenta anos de pontos de função
A ideia de uma régua escrita não é nova, e tem história de pesquisa. Os pontos de função enfrentaram a mesma acusação de subjetividade. Chris Kemerer fez o que faltava: pôs duas pessoas para contar o mesmo sistema, sem conversar, em organizações reais. As contagens diferiram em média cerca de 11%. Em 27 sistemas, a correlação entre as duas foi de 0,80 [@kemerer1990, p. 24]. Com manual e treino, a régua fica bastante confiável.

Confiável quer dizer que as pessoas concordam. Não quer dizer que o número prevê o esforço. Uma balança que sempre acusa dois quilos a mais também é confiável.

O que liga as duas medidas? Os estudos se contradizem. Um estudo de caso em uma empresa privada, com 2.191 histórias em 18 rodadas, achou correlação forte entre pontos de função e pontos de história: 0,71. Huijgens e van Solingen repetiram a pergunta em um banco holandês, com dois times e 14 rodadas, e acharam correlação **negativa**: −0,36 e −0,60 [@tawosi2022, p. 9; @huijgens2014]. Com tão poucas equipes, nenhum dos dois encerra a questão. Juntos, avisam que não existe uma taxa de câmbio geral entre os dois tipos de ponto. Quem oferecer uma tabela pronta de conversão está vendendo uma média que pode ter o sinal trocado no seu caso.

## A medicina paga por pontos há décadas, e mediu o resultado
Existe um experimento gigante com pontos relativos padronizados e usados para pagar. O sistema público de saúde dos Estados Unidos para idosos, o Medicare, calcula boa parte do que paga a médicos com **unidades de valor relativo**. Cada um dos cerca de 7 mil serviços recebe um valor que reflete o tempo e a intensidade do trabalho, em comparação com os outros. Em 2013, isso orientou cerca de 70 bilhões de dólares [@gao2015].

Quem sugere os valores é um comitê da associação médica. A pontuação vem, em parte, de questionários respondidos por quem faz o serviço. É o *planning poker* de um país inteiro, com duas diferenças: os votantes recebem conforme o voto, e o jogo tem auditoria.

O órgão de controle do Congresso encontrou problemas nos dados. A taxa mediana de resposta aos questionários de 2015 foi de 2,2%. Em 23 dos 231, o número de respostas ficou abaixo do mínimo exigido. Um membro do próprio comitê disse que as recomendações das especialidades provavelmente vinham infladas. O comitê sabe disso e desconta: muitas vezes, recomenda um valor no quarto mais baixo das respostas [@gao2015, p. 25-26]. Um lado infla, o outro corta, e o número final é um acordo.

A previsão natural é que os tempos estejam todos exagerados. David Chan, Johnny Huynh e David Studdert foram conferir. Compararam os tempos do comitê com os registrados em cirurgias reais, em 108 revisões. O erro típico foi grande, cerca de 20%. E **não** tinha lado: em média, os tempos não eram nem mais longos nem mais curtos que os reais. Mesmo assim, o erro teve vencedores e perdedores. Ortopedistas receberam cerca de 160 milhões de dólares a mais em cinco anos. Cirurgiões do tórax e do coração, 130 milhões a menos. E as revisões melhoraram a precisão em só 47% dos casos [@chan2019, p. 1546].

Três lições para quem pensa em padronizar pontos:

- **O erro médio zero não garante justiça.** Dois times podem ser medidos com erro de 20% para lados opostos, e a planilha geral fecha.
- **O conflito de interesse não se resolve com boa intenção.** A saída mais promissora é trazer dados de tempo de fora do grupo que vota.
- **Uma tabela envelhece.** Rever custa caro, e nem sempre melhora.

::: limite Até onde vai a comparação
Uma cirurgia comum se repete milhares de vezes, com início e fim marcados no relógio. Uma história de usuário acontece uma vez. Se um sistema com tanto dado e tanta fiscalização ainda erra 20% por item, esperar mais de pontos em software seria otimismo. A analogia com o *planning poker* é desta aula.
:::

## No contrato público, o ponto é uma das quatro portas
A Portaria SGD/MGI nº 750, de 2023, define como os órgãos do SISP contratam desenvolvimento de software. Ela admite quatro modalidades de remuneração [@portaria750, art. 5º]:

- por pontos de função, com horas de serviço técnico como complemento;
- valor fixo por *sprint* executada;
- alocação de profissionais, vinculada a resultados;
- valor fixo mensal por conjunto de sistemas, para sustentação.

Todas vêm amarradas a níveis mínimos de serviço. Leia a lista com os olhos desta aula. A primeira paga pelo **tamanho**, com régua escrita. A segunda, pelo **tempo**. A terceira, por **gente**. A quarta, por **manter funcionando**. Cada uma cria um incentivo: aumentar o tamanho contado, alongar o número de rodadas, manter pessoas ocupadas, não mexer no que funciona. Não existe modalidade neutra. O que existe é vigiar o efeito colateral previsível de cada uma. A leitura dos incentivos é da aula, e não da norma. A portaria já foi complementada por outras; confira a versão em vigor antes de usar.

# quebre
## Pontos acompanham o tempo, e de longe
A diretoria do quadro errou ao comparar times. Dentro de um time só, o ponto indica quanto o item vai levar? O maior estudo que encontramos responde com números.

Vali Tawosi, Rebecca Moussa e Federica Sarro analisaram projetos de código aberto que registram pontos e o histórico de cada item. Para 32 projetos, mediram a correlação entre os pontos e o tempo em que o item ficou em andamento [@tawosi2022, p. 5-7].

```svg alt="Trinta e dois projetos: 6 com relação fraca entre pontos e tempo, 21 com relação média e 5 com relação forte" legenda="Quantos projetos ficaram em cada faixa de correlação entre pontos e tempo de desenvolvimento. O ponto informa algo, e raramente informa muito."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="20" y="36" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">fraca</text><text x="380" y="36" font-size="15" fill="#fb8b8b" text-anchor="end">6 projetos</text><path d="M24 48l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M41 48l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M58 48l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M75 48l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M92 48l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><path d="M109 48l12 12m0 -12l-12 12" stroke="#fb8b8b" stroke-width="3"/><text x="20" y="98" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">média</text><text x="380" y="98" font-size="15" fill="#facc15" text-anchor="end">21 projetos</text><circle cx="30" cy="116" r="6.5" fill="#facc15"/><circle cx="47" cy="116" r="6.5" fill="#facc15"/><circle cx="64" cy="116" r="6.5" fill="#facc15"/><circle cx="81" cy="116" r="6.5" fill="#facc15"/><circle cx="98" cy="116" r="6.5" fill="#facc15"/><circle cx="115" cy="116" r="6.5" fill="#facc15"/><circle cx="132" cy="116" r="6.5" fill="#facc15"/><circle cx="149" cy="116" r="6.5" fill="#facc15"/><circle cx="166" cy="116" r="6.5" fill="#facc15"/><circle cx="183" cy="116" r="6.5" fill="#facc15"/><circle cx="200" cy="116" r="6.5" fill="#facc15"/><circle cx="217" cy="116" r="6.5" fill="#facc15"/><circle cx="234" cy="116" r="6.5" fill="#facc15"/><circle cx="251" cy="116" r="6.5" fill="#facc15"/><circle cx="268" cy="116" r="6.5" fill="#facc15"/><circle cx="285" cy="116" r="6.5" fill="#facc15"/><circle cx="302" cy="116" r="6.5" fill="#facc15"/><circle cx="319" cy="116" r="6.5" fill="#facc15"/><circle cx="336" cy="116" r="6.5" fill="#facc15"/><circle cx="353" cy="116" r="6.5" fill="#facc15"/><circle cx="370" cy="116" r="6.5" fill="#facc15"/><text x="20" y="160" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">forte</text><text x="380" y="160" font-size="15" fill="#34d399" text-anchor="end">5 projetos</text><rect x="24" y="172" width="12" height="12" fill="#34d399"/><rect x="41" y="172" width="12" height="12" fill="#34d399"/><rect x="58" y="172" width="12" height="12" fill="#34d399"/><rect x="75" y="172" width="12" height="12" fill="#34d399"/><rect x="92" y="172" width="12" height="12" fill="#34d399"/><text x="200" y="212" font-size="15" fill="#a9b7c6" text-anchor="middle">cada marca é um projeto aberto</text></svg>
```

A correlação média foi de 0,40, indo de 0,18 a 0,62 conforme o projeto [@tawosi2022, p. 7]. Zero seria nenhuma relação; 1, ordem perfeita. A palavra "média" engana um pouco. Outra medida do mesmo estudo, a de Kendall, permite traduzir. A média dela foi 0,31 [@tawosi2022, p. 7]. Desconsiderando empates, isso quer dizer que, em cerca de um terço dos pares de itens, o que recebeu **menos** pontos levou **mais** tempo.

O segundo achado interessa mais a quem soma. Se a régua fosse uniforme, um item de 5 levaria cinco vezes o tempo de um de 1. Em mais da metade dos projetos, a inclinação dos itens grandes difere claramente da dos pequenos. As autoras e o autor recomendam quebrar os itens grandes antes de pontuar [@tawosi2022, p. 8]. É a mesma recomendação a que chegamos com a simulação, vinda de outro caminho.

::: limite O que esse estudo mede de verdade
Tempo em andamento não é esforço: inclui almoço, espera e fim de semana. Onde havia tempo anotado pelas pessoas, em quatro projetos, o quadro foi parecido. São projetos abertos, com gente que contribui em horários variados, e a generalização para empresas é incerta. E uma correlação fraca por item não impede uma boa previsão da **soma**, porque os erros se cancelam. O estudo mostra que pontos são ruins para dizer quanto leva **este** item. Ele não testou a previsão de entrega.
:::

A última frase salva a Girassol. Jussara divide somas. Quem está em apuros é quem olha um item de 5, vê que levou nove dias e pede explicação.

## Por que a soma acerta onde o item erra
Parece contradição: o ponto diz pouco sobre um item e pode servir para a lista inteira. Dá para demonstrar por quê, e a demonstração mostra a condição.

::: teorema O erro relativo da soma encolhe com o número de itens
Sejam $m$ itens com tempo médio $\mu$, cada um com um erro independente de média zero e desvio $s$. O erro relativo da soma tem desvio $\dfrac{s}{\mu\sqrt{m}}$.
:::

::: demonstracao
Erros independentes têm variâncias que se somam: a variância do erro total é $m s^2$, e o desvio, $s\sqrt{m}$. O tempo total esperado é $m\mu$. A razão é $s\sqrt{m}/(m\mu) = s/(\mu\sqrt{m})$.
:::

Se cada item erra tanto quanto o próprio tamanho, $s = \mu$, um item sozinho tem erro de 100%. Nove itens somados, 33%. Trinta, 18%. Cem, 10%. É por isso que a previsão da loja faz sentido e a cobrança do carrinho, não.

A palavra que sustenta tudo é **independente**. Se todos os itens atrasam pelo mesmo motivo, como um fornecedor que não responde, os erros andam juntos e a soma não melhora com a quantidade. Uma lista de cem itens que dependem da mesma pessoa é, para esse fim, uma lista de um item só. [aula:dependencia] procura esses motivos comuns.

## Um em cada dez muda depois do combinado
A soma "120 pontos que faltam" parece um dado. Ela se mexe por dentro. Jirat Pasuksmit, Patanamon Thongtanunam e Shanika Karunasekera acompanharam 19.349 itens de projetos abertos. Em média, 10% tiveram os pontos alterados **depois** de entrar em um sprint. Quando a alteração era para cima, o que ocorreu em 57% dos casos, o aumento típico foi de 58% a 100% [@pasuksmit2022, p. 3].

Outro resultado é mais útil no dia a dia. Os pontos que **não** mudaram refletem melhor o tempo do que os que mudaram, mesmo comparando com o valor final [@pasuksmit2022, p. 3]. Um item que precisou ser repontuado é um item que ninguém entendia bem. A mudança costuma vir acompanhada de alteração no texto, muitas vezes de escopo [@pasuksmit2022, p. 4]. O número instável é um alarme sobre o pedido, e não uma falha de quem votou.

## Quando a medida vira meta: quatro maneiras de quebrar
A primeira passada avisou que o time B aprenderia rápido a dar notas maiores. Esse fenômeno tem nome, lei de Goodhart, e costuma ser citado em uma frase só. David Manheim e Scott Garrabrant separaram quatro mecanismos [@manheim2019, p. 1-5]. Todos aparecem com pontos. Os exemplos são desta aula.

| Mecanismo | O que acontece | Com pontos |
|---|---|---|
| Regressão | Escolher pelo maior valor escolhe também o maior erro | O "time do trimestre" foi quem mais superestimou |
| Extremo | A relação valia na faixa comum e falha fora dela | Velocidade dobrada não é o mesmo trabalho em dobro |
| Causal | Mexe-se no sinal, e não na causa | Dividir itens para aumentar a conta |
| Adversário | Alguém com outro objetivo explora a medida | Fornecedor pago por ponto redige histórias mais longas |

A diferença importa porque os remédios são diferentes. Contra a regressão, usa-se média de vários períodos. Contra o adversário, isso não adianta nada.

O caso dos pontos é ainda mais frágil que o de outras medidas. Para inflar o número de vendas, alguém precisa vender ou fraudar. Para inflar pontos, é suficiente achar, com sinceridade, que o item é difícil. Escreva a velocidade como $V = \alpha w$, régua vezes trabalho. Quem cobra $V$ oferece duas saídas: aumentar $w$, que custa esforço, e aumentar $\alpha$, que não custa nada. Quem só enxerga $V$ não distingue uma da outra. Sob cobrança, uma alta da velocidade deixa de ser notícia, mesmo quando é verdadeira. O time que melhorou de fato perde o meio de mostrar.

## O time do trimestre que piora depois do prêmio
O mecanismo da regressão merece uma conta, porque produz injustiças que ninguém percebe. Imagine oito times idênticos. Todos têm velocidade média de 20, na mesma régua, com desvio de 4 por trimestre. A diretoria premia o maior.

O maior de oito sorteios fica, em média, perto de 25,7. O time vencedor recebe o prêmio e, no trimestre seguinte, volta aos seus 20. O painel mostra uma queda de 22% logo depois da premiação. Alguém vai concluir que o time se acomodou. O pior time, que levou uma bronca, vai "melhorar" pelo mesmo motivo. A diretoria aprende que bronca funciona e elogio estraga. As duas lições nasceram do acaso.

Antes de premiar ou cobrar, pergunte se a diferença sobreviveria a um segundo trimestre. [aula:controle] ensina a separar variação comum de sinal.

## O que não tem ponto deixa de ser feito
A economia tem um modelo para o que acontece quando um trabalho tem várias partes e só uma se mede sem esforço. Ele foi proposto por Bengt Holmström e Paul Milgrom em 1991, e o comitê do Nobel de 2016 o resume assim: premiar só o que se mede concentra o esforço ali, e as outras partes definham. Se a parte difícil de medir for importante, a melhor saída pode ser incentivo fraco para **tudo**, ou salário fixo sem bônus [@nobel2016, p. 11-12]. O exemplo do comitê é uma professora paga pela nota dos alunos na prova.

O mesmo texto reúne evidência. Em fábricas chinesas, um bônus por peça aumentou a produção e derrubou a qualidade. Em um experimento com docentes, o prêmio aumentou o treino para a prova, com pouco sinal de ensino melhor [@nobel2016, p. 13].

Um raciocínio curto mostra a força disso. Um time tem 40 horas para dividir entre itens novos e cuidado: teste, revisão, limpeza. Cada hora em item novo rende ponto. Cada hora de cuidado evita, digamos, duas horas de conserto no mês seguinte. Para a empresa, o cuidado vale o dobro. Para quem é cobrado pelos pontos **desta** rodada, vale zero. Ninguém precisa ser preguiçoso ou desonesto para que o cuidado suma. Os números são inventados, e a direção não depende deles.

A saída não é inventar pontos para o cuidado. Aí ele também passa a ser inflado. A saída é reservar uma parte da capacidade antes de pontuar, por exemplo um dia em cinco, e não cobrar número dela.

## A pressão tem um custo que o gráfico não registra
Jeffries descreve a sequência a partir da experiência dele. A gestão pede mais. O time corre e economiza em testes e em cuidado com a construção. Os defeitos aumentam, o retrabalho aumenta, o ritmo cai, e a cobrança sobe [@jeffries2019]. É testemunho de quem viu, e não medida. A revisão sobre pressão de tempo discutida em [aula:estimativa] vai na mesma direção: mais rapidez no curto prazo e menos qualidade.

Pontos acrescentam uma camada. O retrabalho também recebe pontos em muitos times. Um defeito criado em março e corrigido em abril conta duas vezes: quando o item foi entregue e quando foi consertado. O time que erra mais mostra velocidade maior. Se você só puder mudar uma regra, mude esta: correção de defeito recente ocupa a capacidade da rodada, aparece no quadro e **não soma pontos**.

## Quem paga pela régua dos outros
A discussão sobre pontos parece técnica. Ela distribui poder dentro do time e fora dele.

- **Quem está chegando.** Uma pessoa nova vota 13 onde os veteranos votam 3. As duas respostas podem estar certas: o item leva mais tempo com ela. Quando o grupo a pressiona a baixar a carta, aprende-se que é melhor não mostrar dificuldade.
- **Quem faz o trabalho invisível.** Ajudar um colega, revisar, atender o plantão, documentar. Nada disso tem ponto. Se a avaliação usa pontos por pessoa, quem ajuda fica atrás de quem se isola.
- **Quem fala menos.** O voto simultâneo protege a primeira rodada. A discussão que vem depois não é protegida. Vale combinar que a carta mais alta fala antes da mais baixa, e que pessoas mais antigas falam por último.
- **Quem espera.** Dalva recebeu "120 pontos" e precisou insistir para ouvir semanas. Linguagem interna exposta a quem está de fora funciona como porta fechada.

**Pontos por pessoa não têm uso legítimo que conheçamos.** O item é escolhido pelo time, ajudado por várias mãos e pontuado por votação. Dividir o número por quem moveu o cartão produz um retrato falso e ensina todos a evitar as tarefas difíceis. Esta é uma posição da aula, e não resultado de um experimento.

## Quando deixar os pontos de lado
- **Os itens já são parecidos.** Conte.
- **O trabalho chega sem planejamento**, como em suporte. Meça tempo de atendimento e fila, com [aula:littleproc].
- **A equipe tem menos de um mês.** Não existe histórico que dê sentido à soma.
- **Há contrato com pagamento.** Use uma medida com regra escrita, auditável, e vigie o efeito colateral.
- **Ninguém usa o número para decidir.** Jeffries sugere largar como desperdício o que não traz valor. Também deseja boa sorte a quem gosta e se dá bem com eles [@jeffries2019].

Guarde a conversa em todos os casos. O momento em que alguém vira um 3 e outra pessoa vira um 13 vale mais que os dois números.

::: debate Largar os pontos ou consertar o uso?
**Largar.** O próprio possível autor se arrepende. A relação com o tempo é modesta. A tentação de comparar é, nas palavras dele, irresistível para muita gestão. Contar itens dá quase o mesmo resultado sem o risco.

**Consertar.** Contar supõe itens parecidos, o que exige habilidade que times novos não têm. A votação revela mal-entendidos cedo. O abuso vem da gestão e migraria para a contagem: um time cobrado por número de itens também aprende a fatiar.

**Onde cada um tem razão.** O último argumento de cada lado se cancela: qualquer medida cobrada estraga. Sobra a pergunta sobre a conversa. Se a sua equipe conversa bem sem cartas, largue. Se só conversa por causa delas, mantenha as cartas e jogue o número fora depois da reunião.
:::

# agora
## Exercícios, da régua ao contrato
::: exercicio 1. Pode ou não pode?
Diga se cada operação faz sentido e o que ela supõe: (a) ordenar os itens por pontos; (b) somar os pontos das últimas quatro rodadas; (c) dizer que um item de 8 leva quatro vezes o de 2; (d) fazer a média das velocidades de três times; (e) comparar a velocidade do time hoje com a de dois anos atrás; (f) dividir os pontos que faltam pela velocidade.
:::

::: solucao
(a) Faz sentido e só exige ordem. (b) Faz sentido se a régua for a mesma nas quatro rodadas e se só itens prontos contarem. (c) Supõe escala de razão. Verifique no histórico: em mais da metade dos projetos do estudo de Tawosi e colegas, itens grandes e pequenos não seguem a mesma proporção. (d) Não faz sentido: soma réguas diferentes. O resultado não tem unidade. (e) Só com itens-âncora repontuados. Dois anos são tempo para trocar de gente e de régua. (f) Faz sentido se os que faltam e os concluídos usarem a mesma régua. É a única das seis que gera rodadas.
:::

::: exercicio 2. O coral e o site
O time que faz o site de um coral tem 90 pontos por fazer. As quatro últimas rodadas tiveram 12, 15, 18 e 15 pontos. Entram em média 3 pontos por rodada. (a) Calcule as rodadas para a pior, a média e a melhor velocidade. (b) As chegadas sobem para 9. Refaça para a média. (c) Que conversa os dois resultados pedem?
:::

::: solucao
(a) Pior: $\lceil (90-3)/(12-3) \rceil = \lceil 9{,}67 \rceil = 10$. Média, 15: $\lceil 87/12 \rceil = \lceil 7{,}25 \rceil = 8$. Melhor: $\lceil 87/15 \rceil = \lceil 5{,}8 \rceil = 6$. (b) $\lceil (90-9)/(15-9) \rceil = \lceil 13{,}5 \rceil = 14$. (c) A velocidade não mudou, e o prazo quase dobrou. A conversa é sobre o que entra: quem pede, com que critério, e o que sai quando algo entra. Pedir ao time que "acelere" de 15 para 17 levaria de 14 a 11 rodadas. Cortar as chegadas de 9 para 3 leva a 8.
:::

::: exercicio 3. Âncoras
Os times Cedro e Dália pontuaram os mesmos quatro itens. Cedro: 3, 5, 8 e 2. Dália: 8, 13, 20 e 5. Na última rodada, Cedro fez 24 pontos e Dália, 50. (a) Qual é o fator entre as réguas? (b) Quanto Dália fez na régua de Cedro? (c) A diretora conclui que "Cedro é 22% mais produtivo". O que você responde?
:::

::: solucao
(a) As razões são 2,67; 2,6; 2,5 e 2,5. Pela soma, $46/18 \approx 2{,}56$. (b) $50/2{,}56 \approx 19{,}6$. (c) A conta está certa e a conclusão, não. $24/19{,}6 \approx 1{,}22$ compara réguas em **uma** rodada. Faltam a variação de cada time, a dificuldade do sistema em que cada um mexe, o que voltou com defeito e o que foi feito sem ponto. Além disso, a próxima vez em que os times souberem que serão comparados, as âncoras deixam de ser confiáveis. Pergunte à diretora que decisão ela quer tomar. Se for onde investir, há perguntas melhores: o que cada time espera dos outros, e quanto tempo.
:::

::: exercicio 4. Contando pelo roteiro oficial
Use os passos do SPP descritos na aula. Uma história tem processamento com regras (base 3), altera sistema legado (+1), tem mais de dez campos (+1), exige registro de auditoria (+1) e consulta um sistema externo (+1). (a) Qual é a pontuação final? (b) A equipe a divide em duas: uma com regras, legado e campos; outra com regras, auditoria e consulta externa. Quanto dá? (c) O que isso ensina a quem paga por ponto?
:::

::: solucao
(a) O texto fala em consulta a sistema externo, e o roteiro diz que integração externa prevalece sobre os outros tipos. A base correta é 4, e não 3. A soma é $4 + 4 = 8$, que vira 8 pontos. Quem usou a base 3 chegou a 7, que também vira 8: a faixa escondeu o erro. (b) A primeira: $3 + 2 = 5$, que vira 5. A segunda: base 4, mais auditoria e consulta, $4 + 2 = 6$, que vira 5. Total: 10. (c) A mesma entrega passou de 8 para 10, um aumento de 25%, só pelo corte. Dividir histórias é boa prática, e o contrato não deve puni-la. Deve combinar antes como as divisões serão feitas e conferir uma amostra.
:::

::: exercicio 5. O erro que não se cancela
Um time pontua 40 itens. Em cada um, o arredondamento erra até 25% para mais ou para menos, sem preferência. Além disso, o time esquece os testes em todos, o que tira 20% de cada item. (a) Qual é o maior erro possível da soma causado só pelo arredondamento? (b) Qual dos dois erros preocupa mais? (c) O segundo erro estraga a previsão em rodadas?
:::

::: solucao
(a) 25%, pelo teorema, e só se todos errarem para o mesmo lado. Na prática, fica em poucos pontos percentuais. (b) O esquecimento: é menor em cada item e tem sempre o mesmo sinal, então a soma fica 20% abaixo. (c) Depende, e é aqui que muita gente erra. Se os itens **concluídos** também foram pontuados sem testes, a régua inteira encolheu por igual, e o primeiro teorema salva a previsão: $0{,}8L / 0{,}8V = L/V$. Se o time só começou a esquecer agora, os que faltam estão 20% baixos e a velocidade não: a previsão sai otimista. Constância vale mais que exatidão.
:::

## Um caso de qualificação: o bônus por ponto
::: exercicio 6. Cinco meses de Aurora
A prefeitura de Aurora, cidade fictícia, contratou uma fornecedora para manter o portal do cidadão. O pagamento é por ponto padronizado, com bônus se a velocidade crescer 5% ao mês. Os números são inventados.

| Mês | Pontos | Itens entregues | Reabertos por defeito | Reclamações na ouvidoria |
|---|---|---|---|---|
| 1 | 100 | 31 | 3 | 40 |
| 2 | 104 | 30 | 4 | 41 |
| 3 | 118 | 31 | 6 | 44 |
| 4 | 131 | 29 | 9 | 52 |
| 5 | 149 | 30 | 11 | 61 |

Outros fatos. A fornecedora explica que "as histórias ficaram mais complexas por causa da nova lei". A fiscal do contrato contou de novo 10 histórias do mês 5 e chegou a 39 pontos, contra 50 cobrados. As reclamações falam de telas que mudaram de lugar. A secretária quer renovar por dois anos, porque "a produtividade subiu 49%". A equipe da fornecedora tem duas pessoas doentes e trabalha aos sábados.

Escreva um parecer de até duas páginas: (1) o que os números sustentam; (2) as explicações rivais e como separá-las; (3) o que fazer com o pagamento já feito e o próximo; (4) o desenho do novo contrato; (5) o que falta saber.
:::

::: solucao Uma resposta defensável, comentada
**(1) O que se sustenta.** Os pontos subiram 49%. Os itens ficaram estáveis, em torno de 30. Os pontos por item foram de 3,2 a 5,0. As reaberturas foram de 10% para 37% dos itens. As reclamações cresceram cerca de metade. Nenhuma linha mostra mais entrega. "Produtividade" é uma palavra que esses dados não autorizam.

**(2) Explicações rivais.** Primeira: a régua encolheu. A recontagem aponta para isso: 39 contra 50 é uma diferença de 28% sobre o valor recontado, bem acima dos cerca de 11% que Kemerer encontrou entre pares de contadores de pontos de função. A comparação é frouxa, porque a medida é outra. Segunda: a lei trouxe complexidade real. Para separar, recontem às cegas 10 histórias do mês 1 e 10 do mês 5, misturadas, por duas pessoas sem vínculo com a fornecedora. Se as do mês 1 também saírem mais baixas, a diferença é da pessoa que conta, e não do tempo. Terceira: a divisão das histórias mudou. Vejam se há mais histórias curtas com todos os fatores marcados.

**(3) Pagamento.** Não acusar ninguém com base em 10 histórias. Suspender o bônus, e não o pagamento pelo serviço prestado, até a recontagem. Prever acerto nos dois sentidos: se a recontagem der razão à fornecedora, paga-se com correção. Quem decide sobre glosa e sanção é a fiscalização, com a procuradoria.

**(4) Novo contrato.** Tirar o bônus por crescimento: ele compra crescimento do número. Manter o ponto para planejar e para conferir proporção entre pedido e preço. Pagar por entregas aceitas, com desconto por reabertura em 60 dias e uma parcela ligada a resultado que o cidadão sente, como tempo para concluir um serviço. Reservar capacidade para manutenção sem ponto. Recontar por sorteio 10% das histórias a cada mês, com regra conhecida. **Preço:** mais trabalho de fiscalização, o que exige gente preparada na prefeitura. O roteiro oficial recomenda não usar o SPP exclusivamente para pagamento.

**(5) O que falta.** O texto da lei e quando entrou em vigor. As horas trabalhadas. O estado do portal antes do contrato. E a situação da equipe: sábados de trabalho e adoecimento são sinal de que o bônus é pago com saúde. Isso precisa entrar no parecer, mesmo que ninguém tenha perguntado.

**Outra resposta também se sustenta:** renovar por seis meses com o contrato atual sem o bônus, para não interromper o serviço durante a investigação. É preferível se a troca de fornecedora deixar o portal sem manutenção. **Não se sustenta** renovar por dois anos com base nos 49%, nem romper por fraude com a evidência atual.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Ler a tabela | "Subiu 49%" | Compara pontos com itens | Liga pontos por item, reabertura e reclamação |
| Explicações | Escolhe uma | Lista duas ou três | Diz que dado separa cada uma, e desenha a recontagem às cegas |
| Incentivo | Pede mais fiscalização | Tira o bônus | Prevê o efeito colateral do que propõe |
| Pessoas | Não aparecem | Cita a equipe | Trata o adoecimento como parte do resultado |
| Prudência | Acusa ou absolve | Suspende e investiga | Prevê acerto nos dois sentidos e diz quem decide |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Duas pessoas que aplicam o SPP à mesma história chegam ao mesmo valor? E esse valor acompanha melhor o tempo do que a pontuação do próprio time?

**Método.** Medida de concordância com desenho cruzado, inspirado no de Kemerer. Sorteie 60 histórias de dois ou três órgãos ou projetos abertos em português. Quatro pessoas treinadas contam em separado, cada história por duas delas. Um time pontua as mesmas histórias com cartas, sem ver os outros valores.

**Dado.** Soma bruta, valor final, tempo em andamento e texto da história. Guarde a soma antes da tabela de faixas: a conversão pode esconder ou criar discordância.

**Análise.** Diferença média entre pares e coeficiente de concordância, com intervalo, para a soma e para o valor final. Depois, a correlação de cada medida com o tempo, dentro de cada projeto.

**Ameaças à validade.** As pessoas treinadas pelo mesmo pesquisador concordam mais do que na vida real. Tempo em andamento não é esforço. Histórias de projetos abertos têm critérios de aceitação mais curtos que os do governo.

**O que mudaria a conclusão.** Se a concordância for alta e a correlação com o tempo for igual à das cartas, a régua escrita ganha: mede o mesmo e pode ser auditada. Se for alta e a correlação, menor, o SPP é um bom medidor de texto e um mau previsor de trabalho.

# lembrar
## A máquina que aprende a votar
O assunto mais ativo na pesquisa é prever pontos com aprendizado de máquina. A história tem três atos, e uma lição que vale para outras áreas.

**Primeiro ato.** Morakot Choetkiertikul e colegas treinaram uma rede neural para ler o texto do item e sugerir os pontos [@choetkiertikul2016]. O resultado animou a área.

**Segundo ato.** Tawosi, Moussa e Sarro refizeram o estudo com mais 31.960 itens. A rede superou o palpite mais bobo possível, o de responder sempre a **mediana** do projeto, em só 8 de 42 comparações com significância estatística [@tawosi2022b, p. 1]. O motivo provável é instrutivo: dois itens podem falar do mesmo assunto e pedir trabalhos muito diferentes, um criando a função e o outro mudando um detalhe dela [@tawosi2022b, p. 17]. Na tese, Tawosi trocou o alvo e tentou prever o tempo. A mediana ficou em segundo lugar entre todos os métodos, quase empatada com o melhor [@tawosi2023, p. 139-141].

**Terceiro ato.** Em 2026, um grupo do Instituto de Tecnologia de Rochester informou que modelos de linguagem, sem nenhum exemplo do projeto, preveem pontos melhor que redes treinadas com 80% dos dados. Com poucos exemplos, melhoram mais [@shetty2026]. O próprio artigo avisa que não fez testes estatísticos, por limite de orçamento, e que usou quatro modelos e 16 projetos [@shetty2026, p. 10]. No Brasil, a tese de Giseldo Néo, defendida em 2025 na Universidade Federal de Campina Grande, montou um conjunto de dados do GitLab e relata ganhos com atributos de legibilidade e com modelos de linguagem [@neo2025, p. vi].

Repare no que todos esses trabalhos tentam acertar: o número que **pessoas** escreveram. Se esse número acompanha o tempo de longe, imitá-lo com perfeição reproduz os mesmos erros. Tawosi e colegas dizem isso com clareza [@tawosi2022, p. 2]. Há ainda uma perda que a precisão não mede. Se a máquina vota, ninguém vira um 3 diante de um 13, e a conversa que justificava a reunião desaparece.

Uma saída interessante muda a pergunta. Em vez de pedir um número, pedir a comparação: qual destes dois itens dá mais trabalho? Um estudo com 23.313 itens treinou o modelo só com esses pares e chegou a um desempenho parecido com o dos números. No teste com pessoas, comparar pares foi um pouco mais rápido e trouxe mais confiança. Foram poucas equipes, de estudantes [@khan2025, p. 25-26]. É a volta à ideia original do ponto.

## Problemas em aberto, e como atacar cada um
::: aberto Somar pontos prevê a entrega melhor do que contar itens?
Os relatos dizem que tanto faz, e nossa simulação diz que depende da variação dos itens. **Pergunta:** em que condição cada um ganha? **Método:** no conjunto de dados aberto de Tawosi, voltar no tempo, prever cada entrega com as duas regras e comparar os erros. **Dado:** projetos com pontos e datas de entrega. **Ameaça:** os times que registram pontos por anos são os que se dão bem com eles. **Mudaria a conclusão:** se os pontos vencerem mesmo quando os itens são parecidos, a votação carrega informação que a contagem perde.
:::

::: aberto A régua encolhe sozinha ou só sob cobrança?
A inflação de pontos é conhecida na prática. Não encontramos, nesta busca, estudo que a tenha medido com itens-âncora. **Pergunta:** quanto a régua muda em um ano, com e sem meta de velocidade? **Método:** a cada trimestre, times repontuam às cegas itens antigos sem saber que são antigos. **Dado:** razão entre a nota nova e a original. **Ameaça:** alguém reconhece o item; o sistema mudou e o item ficou mesmo mais difícil. **Mudaria a conclusão:** deriva igual nos dois grupos apontaria para a memória, e não para o incentivo.
:::

::: aberto O ponto padronizado resiste ao uso em contrato?
O roteiro do SISP é de 2026 e ainda não tem avaliação que tenhamos encontrado. **Pergunta:** a pontuação média por história sobe depois que o SPP entra no contrato? **Método:** série temporal antes e depois, com órgãos que ainda não adotaram como comparação. **Dado:** histórias e critérios de aceitação arquivados, contados de novo por terceiros. **Ameaça:** os órgãos que adotam primeiro são diferentes. **Mudaria a conclusão:** estabilidade por dois anos seria uma boa surpresa, e um motivo para rever o pessimismo desta aula.
:::

## O que faria esta aula mudar de opinião
- Se a comparação entre pontos e contagem, em dados de entrega, favorecer os pontos com folga, a recomendação de quebrar e contar perde força.
- Se um padrão escrito mostrar concordância alta **e** relação forte com o esforço em vários órgãos, "nunca compare times" passa a ser "compare com cuidado, neste tipo de trabalho".
- Se times que abandonam as cartas passarem a descobrir mal-entendidos mais tarde, o valor da votação terá sido subestimado aqui.

## Leve isto para a segunda-feira
1. Escolha três itens prontos, um pequeno, um médio e um grande. Escreva por que receberam os pontos que receberam. É a sua régua, pela primeira vez no papel.
2. No próximo mural, ponha dois números: o que saiu e o que entrou.
3. Olhe os últimos dez itens. Se quase todos têm entre 2 e 5 pontos, faça a previsão também pela contagem e compare daqui a um mês.
4. Se alguém pedir a velocidade de outro time, pergunte que decisão está por trás. Ofereça o dado que responde a ela.
5. Procure um lugar em que os pontos aparecem por pessoa e apague.
