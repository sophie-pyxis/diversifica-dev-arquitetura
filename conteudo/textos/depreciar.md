# ideia
## Três perguntas diferentes atendem pelo mesmo nome
Quando a contadora, a economista e a equipe do imposto falam em depreciação, cada uma responde a uma pergunta. As três contas podem dar números distantes para o mesmo servidor, e as três podem estar certas.

| Quem fala | A pergunta | A resposta típica para um servidor |
|---|---|---|
| contabilidade | como repartir o custo pelos períodos de uso? | partes iguais em cinco anos |
| economia | quanto valor o bem perdeu neste ano? | mais no começo, menos no fim |
| imposto | quanto se pode abater do lucro neste ano? | a tabela da lei, ou mais depressa |
| tarifa regulada | quanto quem usa a rede já devolveu a quem investiu? | a taxa fixada pelo regulador |

::: definicao Depreciação, na norma
Depreciação é a **alocação sistemática** do valor depreciável de um ativo ao longo da sua vida útil. O valor depreciável é o custo menos o valor residual [@cpc27, item 6].
:::

A palavra que decide é *alocação*. A norma não promete medir quanto o bem vale. Ela manda depreciar mesmo quando o valor de mercado está acima do valor no balanço, e avisa que consertar e manter não dispensam a conta [@cpc27, item 52].

::: definicao Depreciação, na economia
É a queda de valor que vem da idade: compare, no mesmo dia, um bem de $a$ anos com um igual de $a+1$. O que muda no preço por causa do passar do calendário, com a idade parada, chama-se **reavaliação** [@doms2003, p. 5-7].
:::

Em computadores as duas forças se separam bem. Uma máquina de três anos vale menos por ter três anos e vale menos porque hoje se compra algo melhor pelo mesmo preço. A primeira parte é depreciação. A segunda é o mundo andando.

## Antes da conta, havia a oficina
A depreciação parece óbvia para quem aprendeu com ela. Durante boa parte do século XIX não era. Ferrovias mantinham trilhos e vagões em ordem, lançavam a manutenção como despesa e argumentavam que nada se perdia. Contadores da época responderam que um bem bem conservado também caminha para o fim, e que consertos não provam o contrário [@brief1966, notas 12 e 25].

A lei demorou a acompanhar. Até 1878, o imposto britânico aceitava abater consertos e reposições, dentro do que se costumava gastar em três anos. Naquele ano passou a aceitar a perda de valor pelo desgaste [@brief1966, nota 46]. A mudança é grande: deixa-se de olhar o que foi pago na oficina e passa-se a estimar algo que ninguém pagou.

Essa é a origem do desconforto que a palavra ainda causa. Quase toda despesa tem um recibo. A depreciação tem uma premissa.

## A conta também serviu a projetos de país
A depreciação costuma ser ensinada como técnica de escritório. Ela já foi assunto de governo. Andrea Mennicken e Peter Miller contam que, no Reino Unido dos anos 1960, as técnicas de avaliar investimento pelo fluxo de caixa descontado se difundiram ligadas a debates sobre imposto, depreciação e crescimento econômico [@mennicken2012, p. 14, 17]. A ideia de fundo era que empresas investiam pouco porque calculavam mal.

O movimento continua. Quando um governo permite abater uma máquina em dois anos, ele não descreve o desgaste dela: tenta fazer com que mais máquinas sejam compradas. A palavra é a mesma, e a finalidade é outra. Ao ouvir "depreciação acelerada", pergunte sempre se alguém está medindo um bem ou empurrando uma decisão.

## A crítica mais dura: ninguém pode provar que está errada
Nos anos 1960 e 1970, Arthur Thomas levou esse desconforto ao limite. Se dois métodos repartem o mesmo custo de formas diferentes e nenhuma observação do mundo diz qual é o certo, a escolha é arbitrária. Pior: não pode ser corrigida, porque não há com o que comparar. John Lane e Roger Willett resumem que a posição de Thomas se tornou opinião comum e discordam dela. Tratando a depreciação como estimativa estatística, mostram que ela pode ter propriedades úteis para descrever o lucro ao longo do tempo [@lane1996].

Não abrimos os livros de Thomas; a posição dele aparece aqui pelo resumo de quem o critica.

As duas leituras cabem na mesma mesa, se cada uma ficar no seu lugar. *Depois que o bem morreu*, dá para saber se cinco anos foi boa previsão: ele durou quatro ou nove. A vida útil é uma aposta que o tempo confere. *A divisão entre os anos do meio* não se confere nunca. Se o servidor serviu do primeiro ao quinto ano, nada no mundo diz que o segundo ano consumiu 20% ou 25% dele. **Discuta com evidência a vida útil. Aceite o método como convenção, e seja constante.**

## Vizinhas que confundem
**Amortizar** é a mesma repartição para o intangível, como software [@cpc04, item 97]. Na conversa bancária, a palavra tem outro sentido: devolver o principal de uma dívida.

**Perda por redução ao valor recuperável** é um teste, e não uma repartição. Ele pergunta se o que está no balanço ainda pode ser recuperado pelo uso ou pela venda. A depreciação segue o plano. O teste existe para quando o plano quebra.

**Reserva para trocar o bem** é dinheiro guardado. A depreciação não guarda nada. Uma empresa pode depreciar um data center inteiro, com todo o rigor, e não ter um real para o próximo.

**Vida útil e vida econômica** diferem por escolha da empresa. A vida útil é o tempo em que *esta* entidade espera usar o bem, e pode ser menor que a vida econômica se a política é vender antes [@cpc27, item 57]. Um notebook trocado a cada três anos tem vida útil de três, ainda que alguém o use por mais quatro.

# imagine
A bicicleta acerta em dois pontos: o custo que importa é o do meio, entre comprar e vender, e o relógio começa quando dá para pedalar.

Ela engana sobre o desgaste. Rafael vê o pneu careca e sente a corrente. Em um servidor, quase nada se gasta à vista. Ele termina a vida porque o fabricante deixou de dar suporte, porque o programa novo não cabe, ou porque a conta de energia ficou maior do que a de uma máquina nova. **O fim vem de fora, e por isso precisa ser perguntado a quem acompanha o lado de fora.**

Ela também esconde o conjunto. Rafael tem uma bicicleta. Uma empresa tem quatrocentas máquinas, e algumas morrem no segundo ano enquanto outras chegam ao décimo. A vida de uma e a vida de um lote seguem regras diferentes, como mostra a parte que lê cada linha.

# preveja
## O balanço desce em escada, e o mercado despenca
A primeira intuição errada é ler o valor contábil como preço. Mark Doms e colegas reuniram quase 13 mil preços de computadores pessoais usados, de 1985 a 2002. Em média, uma máquina perdia cerca de **metade do valor a cada ano** de uso [@doms2003, p. 2-3].

```svg alt="Duas linhas que saem de 100. A do balanço desce reta até zero no quinto ano. A do mercado cai pela metade a cada ano: 50, 25, 12,5. No segundo ano, 60 contra 25" legenda="Azul contínuo é o plano de cinco anos em partes iguais. Vermelho tracejado perde metade por ano, a média medida para computadores pessoais entre 1985 e 2002. O traço amarelo é a diferença no segundo ano."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><path d="M50 40V214H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M50 54.0L114 86.0L178 118.0L242 150.0L306 182.0L370 214.0" fill="none" stroke="#6aaeff" stroke-width="3.5"/><path d="M50.0 54.0L62.8 74.7L75.6 92.7L88.4 108.4L101.2 122.1L114.0 134.0L126.8 144.4L139.6 153.4L152.4 161.2L165.2 168.1L178.0 174.0L190.8 179.2L203.6 183.7L216.4 187.6L229.2 191.0L242.0 194.0L254.8 196.6L267.6 198.8L280.4 200.8L293.2 202.5L306.0 204.0L318.8 205.3L331.6 206.4L344.4 207.4L357.2 208.3L370.0 209.0" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="9 5"/><path d="M178 118.0V174.0" stroke="#facc15" stroke-width="2.5"/><circle cx="178" cy="118.0" r="6" fill="#6aaeff"/><circle cx="178" cy="174.0" r="6" fill="#fb8b8b"/><text x="192" y="112.0" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">balanço: 60</text><text x="166" y="194.0" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">mercado: 25</text><text x="50" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="114" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="178" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="242" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="306" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="370" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="42" y="219.0" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="42" y="139.0" font-size="15" fill="#a9b7c6" text-anchor="end">50</text><text x="42" y="59.0" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><text x="217" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">anos de uso</text><text x="217" y="276" font-size="15" fill="#facc15" text-anchor="middle">a distância é o susto na hora de vender</text></svg>
```

No fim do segundo ano, uma máquina de 100 vale 25 no mercado e 60 no balanço de quem reparte em cinco anos. Ninguém errou. A norma reparte custo pelo uso, e a empresa usou a máquina dois anos de cinco. O engano está em quem planeja contando com 60 de venda.

A medida tem idade. Descreve computadores de mesa de uma época em que cada geração tornava a anterior lenta para tarefas comuns. Não se deve levar a taxa para um servidor de hoje. O que se leva é o formato: quando o progresso é rápido, a perda se concentra no começo, e boa parte dela não é desgaste. Naquele estudo, a chegada de modelos melhores pesava mais do que a idade, sobretudo nos primeiros anos [@doms2003, p. 3].

## A vida média engana quem divide por ela
Outra intuição que falha é usar a média quando a vida é incerta. Suponha um equipamento de 100 que dura três anos ou sete, com a mesma chance. A média é cinco, e a despesa planejada é 20 por ano. Mas, se durar três, terão sido 33,3 por ano. Se durar sete, 14,3. A média das duas é 23,8, e não 20.

::: teorema A incerteza sobre a vida encarece o ano
Se a vida útil $N$ é incerta e positiva, então $E[C/N] \ge C/E[N]$, com igualdade somente quando $N$ não varia.
:::

::: demonstracao
A função $1/n$ é convexa para $n>0$. Pela desigualdade de Jensen, a média da função é maior ou igual à função da média, e a igualdade exige que $N$ seja constante. Multiplique por $C$.
:::

O orçamento feito com a vida média nasce baixo, e o erro tem direção conhecida. Duas providências ajudam: planejar com uma faixa, em vez de um número, e perguntar pela chance de o fim vir cedo. A equipe técnica quase sempre sabe dizer o que faria o bem durar três anos.

## "Já foi todo depreciado" não quer dizer "acabou"
A segunda intuição errada é tratar o zero do balanço como fim. O zero é o fim do *plano*.

Uma dissertação da Universidade de Brasília mediu o tamanho disso em 42 distribuidoras brasileiras de energia. Em 18 delas, o conjunto de bens totalmente depreciados e ainda em operação passava da metade da base de ativos que rende remuneração. Em quatro, era maior do que essa base inteira [@silva2013, p. 36]. São postes, cabos e transformadores que o plano deu por encerrados e que seguem levando energia.

Em tecnologia o mesmo acontece com sistemas antigos. Um programa amortizado em cinco anos que roda há quinze aparece nos relatórios como quase gratuito. As consequências desse "quase" estão na próxima parte.

## O saldo no balanço puxa a decisão, mesmo quando não deveria
A terceira previsão que falha é sobre nós. Scott Jackson pediu a gestores que decidissem se trocavam um equipamento. A troca trazia mais caixa, e isso era dito a eles. Mudava só o método de depreciação do equipamento velho, e com ele o saldo que apareceria como perda. Quem via saldo maior trocava menos [@jackson2008].

Um estudo seguinte encontrou o efeito do outro lado, na venda. Bens iguais eram vendidos por menos quando tinham sido depreciados mais depressa. O efeito resistiu até quando os gestores recebiam uma informação de valor de mercado [@jackson2010].

Esse puxão tem nome na psicologia: **efeito do custo afundado**, a tendência de insistir em algo porque já se gastou nele. Jijie Wang e Mark Keil juntaram 20 experimentos em uma metanálise e encontraram efeito grande, mais forte nos que usavam projetos de tecnologia da informação [@wang2007]. São decisões de laboratório, e o estudo é de 2007. O achado combina com o que muita gente viu em um comitê: sistemas cancelados tarde, porque o investimento "já estava feito".

Há uma leitura rival que merece espaço. Insistir pode ser razoável quando desistir ensina algo ruim: se toda perda é punida, ninguém propõe nada; se toda troca precoce é aceita, ninguém planeja direito. Nesse caso, o saldo alto carrega uma informação verdadeira, a de que alguém errou a previsão. O remédio é separar as duas conversas. *O que fazemos agora* olha para a frente. *O que aprendemos com a previsão* olha para trás, em outro dia e sem a troca como refém.

O saldo contábil é resultado de uma convenção sobre o passado. Ele não diz quanto caixa entra nem quanto sai a partir de hoje. Mesmo assim funciona como âncora, e a frase que o denuncia é conhecida: "não podemos trocar, ainda não terminou de depreciar".

# rodar
## Três calendários, o mesmo dinheiro
Vamos repartir 90, que é um custo de 100 com venda de 10 no fim, por três métodos. Depois, ver quanto vale hoje a soma dos lucros de cada um, descontando de cada lucro o custo do dinheiro preso no saldo.

O caixa do projeto é 40, 34, 28, 22 e 16, mais os 10 da venda no fim. O dinheiro custa 10% ao ano. Os três calendários de despesa são estes.

| Ano | Partes iguais | Soma dos dígitos | Saldo decrescente |
|---|---|---|---|
| 1 | 18 | 30 | 36,9 |
| 2 | 18 | 24 | 23,3 |
| 3 | 18 | 18 | 14,7 |
| 4 | 18 | 12 | 9,3 |
| 5 | 18 | 6 | 5,8 |
| soma | 90 | 90 | 90 |

Na soma dos dígitos, 1 + 2 + 3 + 4 + 5 = 15, e o primeiro ano leva 5/15 de 90. No saldo decrescente, cada ano leva 36,9% do que ainda resta: 100 vira 63,1, depois 39,8, 25,1, 15,8 e 10.

Agora a conta inteira, com partes iguais. O lucro que sobra é o caixa menos a despesa, menos 10% do saldo no começo do ano. Para trazer a hoje, divida por 1,1 uma vez por ano de espera.

| Ano | Caixa | Despesa | Saldo no começo | Custo do dinheiro | Sobra | Sobra, hoje |
|---|---|---|---|---|---|---|
| 1 | 40 | 18 | 100 | 10,0 | 12,0 | 10,91 |
| 2 | 34 | 18 | 82 | 8,2 | 7,8 | 6,45 |
| 3 | 28 | 18 | 64 | 6,4 | 3,6 | 2,70 |
| 4 | 22 | 18 | 46 | 4,6 | −0,6 | −0,41 |
| 5 | 16 | 18 | 28 | 2,8 | −4,8 | −2,98 |
| soma | | | | | | 16,67 |

Com a soma dos dígitos, a mesma conta dá sobras de 0; 3,0; 5,4; 7,2 e 8,4. A ordem se inverte: começa sem nada e termina bem. Trazidas a hoje, 0 + 2,48 + 4,06 + 4,92 + 5,22 somam 16,67 outra vez, a menos do arredondamento. Com o saldo decrescente, também.

Falta a prova direta, sem depreciação nenhuma. O caixa trazido a hoje é 36,36 + 28,10 + 21,04 + 15,03 + 16,14 = 116,67, com a venda no último valor. Tire os 100 do custo e sobram 16,67.

Os calendários são bem diferentes: no primeiro ano, 18, 30 ou 36,9. O valor é o mesmo, 16,67, e coincide com o valor presente líquido tirado direto do caixa. Não é coincidência dos números.

::: teorema A depreciação não muda o valor
Um projeto custa $B_0$ e gera caixa $F_1, \dots, F_n$. Escolha qualquer sequência de saldos $B_1, \dots, B_n$ com $B_n = 0$. Defina o lucro residual do ano como $x_t = F_t - (B_{t-1} - B_t) - r B_{t-1}$. Então
$$ \sum_{t=1}^{n} \frac{x_t}{(1+r)^t} = \sum_{t=1}^{n} \frac{F_t}{(1+r)^t} - B_0 $$
:::

::: demonstracao
Reescreva $x_t = F_t + B_t - (1+r) B_{t-1}$. Dividindo por $(1+r)^t$ e somando,
$$ \sum \frac{x_t}{(1+r)^t} = \sum \frac{F_t}{(1+r)^t} + \sum_{t=1}^{n} \frac{B_t}{(1+r)^t} - \sum_{t=1}^{n} \frac{B_{t-1}}{(1+r)^{t-1}} $$
As duas últimas somas têm os mesmos termos, exceto as pontas: sobra $B_n/(1+r)^n - B_0$, e $B_n = 0$.
:::

O resultado é antigo. Carlo Alberto Magni o apresenta como válido para qualquer depreciação e liga a origem da ideia a trabalhos de Gabriel Preinreich nos anos 1930 [@magni2009, p. 2, 7]. No exemplo, a venda de 10 entra no caixa do último ano, e a baixa do saldo residual também.

Leia o teorema como um aviso duplo. Se alguém defende um projeto porque o método de depreciação é melhor, o argumento é vazio, a menos que haja imposto. E se alguém recusa um projeto pelo lucro do primeiro ano, está olhando uma parcela de uma soma que não mudou.

## A plataforma velha que parece brilhante
Se o valor não muda, o que muda? A fotografia de cada ano. As tabelas seguintes comparam duas formas de depreciar: pela perda real de valor e em partes iguais. Em cada ano, o lucro é dividido pelo saldo do começo do ano.

**Caso 1: o bem rende 30 todo ano.** A taxa que iguala cinco entradas de 30 ao custo de 100 é 15,2% ao ano. No começo do ano 1, o caixa que falta receber vale 100. No fim, vale 85,2. A perda real de valor é 14,8, o lucro é 30 − 14,8 = 15,2, e o retorno é 15,2 ÷ 100. Em partes iguais, a despesa é 20, o lucro é 10, e o saldo cai de 20 em 20.

| Ano | Perda real de valor | Retorno por ela | Lucro com partes iguais | Saldo no começo | Retorno no relatório |
|---|---|---|---|---|---|
| 1 | 14,8 | 15,2% | 10 | 100 | 10,0% |
| 2 | 17,0 | 15,2% | 10 | 80 | 12,5% |
| 3 | 19,6 | 15,2% | 10 | 60 | 16,7% |
| 4 | 22,6 | 15,2% | 10 | 40 | 25,0% |
| 5 | 26,0 | 15,2% | 10 | 20 | 50,0% |

**Caso 2: o bem rende cada vez menos**, 40, 34, 28, 22 e 16. A taxa da vida toda é 14,7%.

| Ano | Perda real de valor | Retorno por ela | Lucro com partes iguais | Saldo no começo | Retorno no relatório |
|---|---|---|---|---|---|
| 1 | 25,3 | 14,7% | 20 | 100 | 20,0% |
| 2 | 23,0 | 14,7% | 14 | 80 | 17,5% |
| 3 | 20,4 | 14,7% | 8 | 60 | 13,3% |
| 4 | 17,4 | 14,7% | 2 | 40 | 5,0% |
| 5 | 13,9 | 14,7% | −4 | 20 | −20,0% |

As duas últimas colunas dão para refazer de cabeça: lucro dividido por saldo.

::: teorema Retorno constante
Seja $i$ a taxa interna do projeto e $V_t$ o valor, a essa taxa, do caixa que falta receber depois do ano $t$. Se a depreciação do ano é $V_{t-1} - V_t$, o retorno contábil é $i$ em todos os anos.
:::

::: demonstracao
Por definição, $V_{t-1}(1+i) = F_t + V_t$. O lucro é $F_t - (V_{t-1} - V_t) = i\,V_{t-1}$. Dividindo pelo saldo $V_{t-1}$, sai $i$.
:::

Com partes iguais, a fotografia mente de um jeito previsível. No primeiro caso, o bem rende 30 todo ano. O retorno verdadeiro é 15,2%. O relatório mostra 10% no primeiro ano e **50% no último**. Nada melhorou no equipamento. O saldo encolheu, e a divisão ficou generosa.

```svg alt="Cinco barras de retorno contábil que sobem de 10% a 50%, e uma linha horizontal em 15,2%, o retorno verdadeiro" legenda="O equipamento rende o mesmo todo ano. A barra cresce porque o saldo no denominador encolhe. Compare sempre com a linha."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M20 206H384" stroke="#a9b7c6" stroke-width="2"/><rect x="34" y="175.0" width="46" height="31.0" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="57" y="147.0" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">10%</text><text x="57" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><rect x="104" y="167.2" width="46" height="38.8" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="127" y="147.25" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">12,5%</text><text x="127" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><rect x="174" y="154.2" width="46" height="51.8" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="197" y="146.23000000000002" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">16,7%</text><text x="197" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><rect x="244" y="128.5" width="46" height="77.5" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="267" y="120.5" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">25%</text><text x="267" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><rect x="314" y="51.0" width="46" height="155.0" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="337" y="43.0" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">50%</text><text x="337" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><path d="M20 158.9H384" stroke="#34d399" stroke-width="3" stroke-dasharray="8 5"/><text x="24" y="30" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">barra: retorno no relatório</text><text x="24" y="52" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">linha: retorno verdadeiro, 15,2%</text><text x="200" y="248" font-size="15" fill="#a9b7c6" text-anchor="middle">ano</text><text x="200" y="272" font-size="15" fill="#a9b7c6" text-anchor="middle">o equipamento rende 30 em todos os anos</text></svg>
```

Essa é uma das razões por que sistemas antigos parecem imbatíveis em comparações. O velho divide o benefício por quase zero, e o novo entra pelo custo cheio. Uma diretoria que olha retorno sobre ativos vai adiar a troca até a máquina quebrar, com a melhor das intenções. A defesa é comparar caixa futuro com caixa futuro.

O segundo caso mostra que o erro não tem direção fixa. Quando o benefício cai depressa, partes iguais exageram o retorno no início e mostram prejuízo no fim. Quem compra equipamento de vida curta com esse perfil comemora cedo e se assusta tarde.

## Quanto custa usar um servidor por um ano?
A depreciação em partes iguais responde "20 por ano" para um servidor de 100 e cinco anos. É a resposta errada para quem compara com o preço de um serviço. A economia tem outra, o **custo de uso do capital**: o que se deixa de ganhar com o dinheiro parado, mais o que o bem perde de valor no ano [@doms2003, p. 7-8].

$$ u = p\,(i + \delta - \pi) $$

Aqui $p$ é o preço do bem, $i$ é o custo do dinheiro, $\delta$ é a depreciação pela idade e $\pi$ é a variação do preço de um bem igual. Quando a tecnologia barateia, $\pi$ é negativo e *soma* ao custo.

Faça a conta com números inventados: dinheiro a 15%, perda pela idade de 20%, e preço de equipamento equivalente caindo 15% ao ano. O custo do primeiro ano é $100 \times (0{,}15 + 0{,}20 + 0{,}15) = 50$. São duas vezes e meia a depreciação contábil, antes de energia e gente.

Se um fornecedor oferece a mesma capacidade por 45 ao ano, a comparação com 20 diz que ele é caro. A comparação com 50 diz que ele é barato. Os impostos entram na versão completa da fórmula, e aqui ficaram de fora. Somar energia, equipe e saída é o trabalho de [aula:tco].

## O preço interno que despenca e depois salta
Plataformas compartilhadas costumam repassar seu custo às equipes, assunto de [aula:showback]. Se o repasse segue a depreciação, ele herda a mesma ilusão. Tome um equipamento de 100, cinco anos, dinheiro a 10%, sem outros custos.

| Ano | Partes iguais mais juros do saldo | Parcela constante equivalente |
|---|---|---|
| 1 | 30 | 26,4 |
| 2 | 28 | 26,4 |
| 3 | 26 | 26,4 |
| 4 | 24 | 26,4 |
| 5 | 22 | 26,4 |
| 6, ainda em uso | 0 | 26,4 |

As duas colunas têm o mesmo valor presente até o ano 5. Na primeira, a plataforma nova é cara, a velha é barata, e a totalmente depreciada é de graça. Equipes que obedecem ao preço ficam na plataforma velha e lotam justamente o equipamento perto de falhar. Na renovação, o preço salta de 0 para 30, e a equipe da plataforma ouve que ficou cara.

A segunda coluna dá um sinal estável. Ela não serve para o balanço, e não precisa servir. **Preço interno é um sinal para decidir, e quem o desenha pode escolher a conta que ajuda a decidir bem.** Continuar cobrando depois do ano 5 forma o dinheiro da próxima compra, se alguém combinar que ele fica guardado. A escolha da unidade cobrada está em [aula:unitario].

## Mexer na vida útil move bilhões sem mover um parafuso
A despesa anual em partes iguais é $(C - R)/n$. Passar de $n$ para $n+1$ corta a fração $1/(n+1)$ da despesa: de cinco para seis anos, 16,7%. Para o que já estava em uso, a revisão reparte o saldo restante pelo tempo que ainda falta, sem refazer o passado [@cpc27, item 51]. Um bem de 100 no meio de uma vida de quatro anos tem saldo de 50. Se a vida passa a seis, os 50 cobrem quatro anos: a despesa cai de 25 para 12,5.

Em empresas que têm milhões de servidores, essa conta aparece nas primeiras páginas do resultado.

| Empresa | Mudança | Efeito informado |
|---|---|---|
| Microsoft, julho de 2022 | servidores e rede: de quatro para seis anos | lucro operacional 3,7 bilhões de dólares maior no ano fiscal de 2023 [@microsoft2023] |
| Amazon, janeiro de 2024 | servidores: de cinco para seis anos | registrado na política contábil [@amazon2025, p. 48] |
| Amazon, janeiro de 2025 | parte dos servidores e da rede: de seis para cinco anos | depreciação 1,4 bilhão maior e lucro líquido 1 bilhão menor em 2025 [@amazon2025, p. 42] |

As páginas citadas são as do arquivo lido. Na Microsoft, a despesa total de depreciação *caiu* de 12,6 para 11 bilhões no ano da mudança, enquanto o imobilizado líquido subiu de 74 para 96 bilhões [@microsoft2023]. Quem lesse só a despesa concluiria que a empresa estava investindo menos.

As duas empresas deram motivos técnicos, e eles apontam para lados opostos. A Microsoft citou programas que operam melhor o equipamento. A Amazon citou o ritmo da inteligência artificial. Podem ser verdade ao mesmo tempo, para partes diferentes da frota. Nenhuma das explicações vem com dados que permitam a alguém de fora conferir.

Quando a próxima manchete anunciar uma mudança dessas, três contas de guardanapo servem de começo. Divida a despesa de depreciação da família de bens pelo prazo novo: é a ordem de grandeza do que muda por ano. Compare o resultado com o lucro do período, para saber se é detalhe ou assunto. E olhe a direção junto com o investimento: alongar o prazo enquanto se compra muito esconde, por alguns anos, uma parcela que vai crescer. A conta não diz se a mudança é justa. Diz se vale gastar uma tarde perguntando.

## O imposto é onde o calendário vale dinheiro
O teorema tem uma saída. A depreciação reduz o lucro tributável, e pagar imposto mais tarde vale dinheiro. A conta supõe um imposto de 34% e um bem de 100, com a primeira parcela já no momento da compra.

Em qualquer calendário, o imposto poupado soma 100 × 34% = 34. O que muda é quando ele chega. Com 20 por ano, são cinco parcelas de 20 × 34% = 6,8. A primeira já está em dinheiro de hoje. As outras esperam um, dois, três e quatro anos. A 15%, valem 6,80 + 5,91 + 5,14 + 4,47 + 3,89 = 26,2.

| Como o bem é abatido | Imposto poupado, hoje, com dinheiro a 5% | Com dinheiro a 15% |
|---|---|---|
| tudo no ano 1 | 34,0 | 34,0 |
| 50 e 50 | 33,2 | 31,8 |
| 20 por ano | 30,9 | 26,2 |

Com dinheiro a 15% ao ano, abater em dois anos em lugar de cinco vale 31,8 − 26,2 = 5,6 por cento do preço do bem. Com dinheiro a 5%, vale 2,3. O incentivo é mais forte justamente onde o crédito é caro. As condições da lei brasileira estão na parte seguinte.

# linhas
## Ler a norma como quem opera o equipamento
Os itens 43 a 62 do CPC 27 parecem escritos para a contabilidade. Vários deles só podem ser cumpridos com informação de quem opera.

**Quando começa.** No dia em que o bem está disponível para uso: no lugar e em condição de funcionar como pretendido [@cpc27, item 55]. Isso não é a compra, nem a entrega, nem a festa. Um servidor instalado, testado e pronto começa a depreciar, mesmo que o primeiro usuário só apareça em dois meses.

**Quando para.** Quando é baixado ou classificado como mantido para venda, o que vier primeiro [@cpc27, item 55]. Ficar ocioso não para o relógio, a menos que o bem já esteja totalmente depreciado ou que o método seja por uso. A máquina desligada no canto continua custando, e isso é uma boa notícia: aparece.

**Em quantas partes.** Cada componente com custo significativo é depreciado em separado, com sua própria vida [@cpc27, itens 43 a 47]. Componentes com a mesma vida e o mesmo método podem andar juntos [@cpc27, item 45].

**Por quanto tempo.** A norma lista o que considerar: uso esperado, desgaste físico, obsolescência técnica ou comercial, limites legais e de contrato [@cpc27, item 56]. Para software, o CPC 04 acrescenta o histórico de mudanças rápidas e conclui que a vida útil muitas vezes será curta [@cpc04, item 92].

**De que jeito.** O método reflete o padrão em que os benefícios são consumidos [@cpc27, item 60]. A norma cita partes iguais, saldos decrescentes e unidades produzidas [@cpc27, item 62]. E proíbe um atalho tentador: basear a depreciação na receita. Receita sobe e desce por preço, inflação e venda, que nada dizem sobre o consumo do bem [@cpc27, item 62A]. No intangível, a proibição é uma presunção que pode ser afastada em casos estreitos [@cpc04, item 98A].

**De quanto em quanto tempo rever.** Vida útil, valor residual e método, ao menos uma vez por ano [@cpc27, itens 51 e 61]. A mudança vale para a frente.

| O que a contabilidade pergunta | Quem sabe | Onde está a prova |
|---|---|---|
| dia em que ficou pronto | quem implantou | registro do teste final |
| data do fim do suporte | quem administra a plataforma | página do fabricante, com a data da consulta |
| partes que se trocam antes | quem opera | histórico de trocas |
| plano de substituição | arquitetura | registro de decisão com prazo |
| quanto se consegue na venda | compras | propostas ou vendas recentes |

## Estimativa que muda, ou erro que aparece?
A diferença decide se o passado será reescrito. Uma **mudança de estimativa** nasce de informação nova e vale do período atual em diante [@cpc23, itens 36 e 38]. Um **erro** é não ter usado, ou ter usado mal, uma informação confiável que já existia e que se podia obter [@cpc23, item 5]. Erro relevante se corrige para trás, refazendo os números publicados [@cpc23, item 42].

O fabricante anuncia hoje que encerra o suporte em 2028: estimativa nova. O fabricante anunciou há dois anos, a equipe sabia, e ninguém avisou a contabilidade: a conversa começa a parecer com erro. O fato técnico é o mesmo. A data em que a organização poderia ter sabido muda tudo.

É por isso que uma mensagem curta, com data, protege muita gente. "O fim do suporte mudou para 2028, segundo esta página, consultada hoje." Guarde a mensagem.

## Um servidor não é um bem só
Pegue um equipamento de 400, em números inventados. O gabinete e as fontes custam 160 e servem oito anos. Os discos custam 120 e servem quatro. As placas de aceleração custam 120 e servem três. Tratado como um bloco de cinco anos, a despesa é 80 por ano. Por partes, é $160/8 + 120/4 + 120/3 = 90$ nos três primeiros anos.

A diferença no ano é pequena. A diferença aparece na troca. No fim do ano 3, a visão em bloco tem saldo de 160 e nenhuma ideia de quanto dele é placa. Ao trocar as placas, alguém precisa inventar um número para baixar. Na visão por partes, o saldo das placas é zero, e a troca entra limpa.

O critério para separar é o ritmo de troca, e não o catálogo de peças. Se duas partes sempre saem juntas, são uma parte.

## Quando o uso manda: horas de placa em lugar de anos
O método de unidades produzidas troca o calendário por um contador [@cpc27, item 62]. Uma placa de aceleração comprada por 300, com expectativa de 30.000 horas de trabalho, custa 0,01 por hora. Se trabalhar 9.000 horas no primeiro ano e 3.000 no segundo, a despesa é 90 e depois 30.

O método tem apelo para plataformas: a despesa anda com a demanda. Mas olhe o que ele supõe. Se a placa parar, a despesa pode ser zero [@cpc27, item 55], e um equipamento ocioso deixa de doer no resultado. E a placa pode morrer de velha, superada por outra, sem ter gasto metade das horas. Quando o fim vem da obsolescência, o calendário descreve melhor do que o contador.

O teste é uma pergunta: *o que acaba primeiro, as horas ou a serventia?* Em um motor, as horas. Em eletrônica que melhora todo ano, quase sempre a serventia.

## Um lote não é um item
Cem discos comprados no mesmo dia. Cada um funciona perfeitamente até o momento em que falha. Qual é a depreciação de cada um? E a do lote?

::: teorema De peças que não envelhecem a um lote que encolhe
Se cada peça ainda viva tem, em todo ano, a mesma chance $h$ de sair de serviço, e se enquanto viva presta o serviço completo, então o serviço esperado do lote cai pela fração constante $h$ a cada ano.
:::

::: demonstracao
A chance de uma peça chegar viva ao ano $a$ é $(1-h)^a$. O serviço esperado do lote de $N$ peças é $N(1-h)^a$. A razão entre um ano e o anterior é $1-h$, constante.
:::

Com $h$ de 10%, de cem discos restam em média 90, 81 e 73. Nenhum disco perdeu velocidade. O lote perdeu dez por cento por ano. Brian Sliker, do órgão de contas nacionais dos Estados Unidos, estudou o caso geral: uma queda em proporção constante para o grupo pode sair de padrões individuais bem diferentes, combinados pela distribuição das idades de saída [@sliker2018].

O teorema depende de uma hipótese, a chance constante, e ela foi testada. Bianca Schroeder e Garth Gibson reuniram registros de troca de cerca de 100 mil discos em sistemas grandes. A taxa *crescia* com a idade desde cedo, quando a crença comum era que o desgaste só aparecesse depois de cinco anos. As trocas ficavam entre 2% e 4% ao ano em muitos lugares, com até 13% em alguns. A folha técnica dos fabricantes sugeria no máximo 0,88% [@schroeder2007, p. 1].

São discos de uma geração antiga, e trocar um disco não prova que ele falhou. O estudo ensina duas coisas mesmo assim. A primeira: a vida prometida na folha técnica pode estar longe da vida no campo. A segunda: se a chance de sair cresce com a idade, o lote aguenta bem no começo e cai depressa no fim. Um plano que copia a experiência dos dois primeiros anos vai errar para mais.

A consequência é prática. Um registro de quando cada máquina entrou e saiu, mantido por cinco anos, vale mais para estimar a vida útil do que uma opinião de especialista. Esse registro costuma existir no inventário. Quase nunca chega à contabilidade.

## Do histórico ao número, com dez máquinas e um lápis
A média da idade das máquinas que saíram parece uma boa estimativa, e engana. Ela esquece as que continuam trabalhando, que são justamente as mais duráveis. A conta certa aproveita as duas informações.

Suponha dez servidores, com números inventados. Cinco saíram, com 3, 4, 4, 5 e 5 anos. Cinco seguem em uso, com 2, 4, 5, 6 e 6. A média dos que saíram é 4,2. Faça agora por idade: de quem *chegou* àquela idade, quantos saíram ali?

| Idade | Chegaram a ela | Saíram nela | Fração que passa | Sobrevivência acumulada |
|---|---|---|---|---|
| 3 | 9 | 1 | 8/9 | 89% |
| 4 | 8 | 2 | 6/8 | 67% |
| 5 | 5 | 2 | 3/5 | 40% |

O servidor de dois anos não conta na linha de 3, porque ainda não chegou lá. O que está em uso com quatro anos conta na linha de 4 e sai da conta depois. A sobrevivência cai abaixo da metade aos cinco anos. Essa é a vida mediana, e fica quase um ano acima da média ingênua.

Dez máquinas não autorizam certeza. Autorizam uma conversa melhor: "cerca de dois terços passam dos quatro anos, e ainda não sabemos o que acontece depois de seis". A última parte da frase importa. Onde não há dado, a estimativa deve dizer que não há.

## Dividir por quê: a capacidade que existe ou a que se usou?
Depois de saber a despesa do ano, uma plataforma precisa dividi-la por alguma coisa para chegar ao custo de cada unidade. A escolha do divisor muda tudo, e a norma não a resolve.

Tome 100 de despesa anual e capacidade para 1.000 unidades. As equipes usam 400. Dividindo pelo uso, a unidade custa 0,25. Dividindo pela capacidade, custa 0,10, e sobram 60 de ociosidade com nome próprio. Se o preço cobrado for 0,25, uma equipe com alternativa a 0,15 sai. Com 100 unidades a menos, o preço vai a 0,33, e a próxima equipe faz a mesma conta. A plataforma esvazia por aritmética, sem que ninguém tenha decidido fechá-la.

Uma dissertação da Universidade Federal do Ceará, de 2024, montou um sistema de preços para a nuvem privada da Prefeitura de Fortaleza. Ela trata a depreciação como um dos principais custos indiretos e só chega ao preço depois de levantar a capacidade do data center e distribuí-la pelos serviços [@alcoforado2024, p. 38, 84-89]. A ordem importa: quem começa pela capacidade enxerga o que está parado.

A ociosidade tem dono, e quase nunca é quem usa a plataforma. Quem comprou para cinco anos de crescimento pagou por espaço de propósito. Mostre-a em uma linha separada, com a data em que se espera ocupá-la. O jeito de repartir custos comuns sem criar briga está em [aula:showback].

## A idade da frota, em uma divisão
Há um indicador que qualquer equipe pode tirar do cadastro. Divida a depreciação acumulada pelo custo dos bens. Em partes iguais, o resultado é a fração média da vida que já passou, ponderada pelo custo. Uma frota de cinco anos de vida, comprada em lotes iguais todo ano e contada no fim do ano, fica em 0,6. Se está em 0,85, a renovação foi adiada, e uma despesa grande está a caminho.

O indicador herda os erros da vida útil. Se o prazo é curto demais, a frota parece mais velha do que é. Se bens já desligados continuam no cadastro, também. Por isso ele abre uma conversa e não a encerra: antes de pedir verba com base nele, confira uma amostra de vinte itens no chão do data center.

## Em banco, o método não é escolha
O CPC 27 oferece vários métodos. Para bancos, a regra do Conselho Monetário Nacional é mais fechada: a depreciação do imobilizado de uso é o valor depreciável dividido pela vida útil, **de forma linear**, a partir do momento em que o bem está disponível [@cmn4535, art. 6º, § 3º]. Componentes significativos são separados, e as estimativas são revistas ao fim de cada exercício ou quando mudarem de modo relevante [@cmn4535, art. 6º, §§ 2º e 4º].

Quem sai de uma indústria para um banco costuma levar o argumento do método. Ali, a conversa que resta é a da vida útil e das partes. Corretoras, distribuidoras, administradoras de consórcio e instituições de pagamento têm regra própria e ficam fora dessa resolução.

## A inflação come a parcela
A depreciação soma os reais que saíram na compra. Com inflação, cinco parcelas de 20 não recompram o que 100 compravam. A 5% ao ano, as cinco, pagas no fim de cada ano, valem 86,6 em dinheiro do dia da compra. E um equipamento que acompanhe a inflação custará 127,6 na hora da troca.

O Brasil já tratou disso dentro do balanço. A correção monetária das demonstrações foi revogada em 1995, e a lei passou a vedar qualquer sistema desse tipo, inclusive para fins societários [@lei9249, art. 4º]. O custo fica em moeda do dia da compra.

Equipamento de computação costuma compensar parte do efeito, porque o preço por capacidade cai. Obras, geradores e refrigeração não têm esse alívio. Em um plano de dez anos para um data center, orce a reposição pelo preço esperado, item por item, e não pela depreciação acumulada. O mesmo limite vale no imposto: Doms e colegas mostram que deduções fixas em moeda ficam pequenas demais quando a inflação sobe [@doms2003, p. 3].

## Quando começa a vida de um software que nunca fica pronto?
Um servidor chega em um dia. Um sistema recebe uma versão nova na terça. Boštjan Kežmah e Tina Beranič, da Universidade de Maribor, chegaram a esse problema tentando ajudar peritos que avaliam software. Encontraram estudos sobre a *duração* e quase nada sobre o *começo* [@kezmah2026, p. 1-2].

O exemplo deles mostra o tamanho do buraco. Um sistema de gestão com vida de dez anos é avaliado em 2026. Contada da estreia em 2015, a vida restante é negativa. Contada da grande reforma de 2021, são cinco anos [@kezmah2026, p. 6]. O programa é o mesmo, e a data da avaliação também.

Para as contas publicadas, a norma decide o primeiro ponto: disponível para uso [@cpc04, item 97]. O segundo, saber quando uma melhoria é um bem novo, exige julgamento. Uma regra de trabalho, que é da aula: se dá para descrever o que o sistema passou a fazer que não fazia, e se isso tem custo separado, trate como candidato a novo componente, com data e vida próprias. Se a descrição é "continua funcionando", é manutenção. Os critérios de reconhecimento estão em [aula:ativo].

## Quanto dura um programa
O mesmo artigo reúne o que a pesquisa mediu, e os números são maiores do que as políticas contábeis [@kezmah2026, p. 5].

| O que foi medido | Resultado |
|---|---|
| programas em computadores de grande porte, Japão, 1992 | vida média perto de 10 anos, com desvio de 6,2 |
| sistemas integrados de gestão, 2016 | cerca de 14 anos na organização |
| aplicações acompanhadas em estudos de caso, 2009 | de 38% a 57% sobreviveram entre 4 e 10 anos |

Do outro lado, a Microsoft declara três anos para programas desenvolvidos ou adquiridos para uso próprio [@microsoft2023]. O fisco brasileiro admite um mínimo de cinco [@rfb2021, p. 26 do arquivo].

Como uma coisa pode durar dez anos e ser amortizada em três? Há uma explicação honesta: o que dura dez anos não é o programa que foi pago. Depois de dez anos de versões, pouca coisa da primeira sobrou, e cada versão teve seu próprio custo. E há uma explicação menos honesta: prazo curto é prudente e ninguém pergunta. O desvio de 6,2 anos em torno de uma média de 10 também avisa que usar a média para um sistema específico é um chute com aparência de cálculo.

## A tabela do imposto e a vida real
No Brasil, a Receita admite para computadores e periféricos um prazo de cinco anos, a 20% ao ano, e para software um mínimo de cinco [@rfb2021, p. 26 do arquivo]. A empresa pode usar outra taxa, desde que prove que ela é adequada às condições do bem [@rfb2021, p. 36 do arquivo]. Se a depreciação contábil for menor do que a admitida, a diferença pode ser excluída no cálculo do imposto, sem mexer no balanço [@rfb2021, p. 27 do arquivo]. O documento lido é a edição de 2021 das perguntas e respostas; confira a edição do ano antes de usar.

Existem, portanto, duas contas, e elas foram feitas para não se misturar. A pesquisa mostra que se misturam. Volto a isso na próxima parte.

A depreciação acelerada é uma terceira conta. A Lei 14.871, de 2024, autorizou o governo a permitir, para máquinas e equipamentos novos em atividades definidas por decreto, abater até 50% no ano da instalação e até 50% no seguinte. O texto alcançou bens adquiridos até 31 de dezembro de 2025, com regras à parte e prazos mais longos para navios e embarcações de apoio [@lei14871, arts. 2º e 2º-A]. Em dezembro de 2026, quem planeja comprar servidores não deve contar com essa regra sem que a área fiscal confirme se há outra em vigor.

## Trocar cedo ou tarde: a mesma raiz quadrada, agora com carbono
A vida útil contábil é uma previsão da troca. Mas quando *convém* trocar? A resposta clássica equilibra dois custos: o de comprar, que pesa menos quanto mais anos ele serve, e o de operar algo que ficou para trás, que cresce com a idade.

::: teorema Intervalo de troca
Se cada troca custa $E$ e operar um equipamento que tem $a$ anos custa $k\,a$ por ano a mais do que operar o mais novo, o custo médio por ano trocando a cada $T$ anos é $E/T + kT/2$, e o mínimo está em $T^* = \sqrt{2E/k}$.
:::

::: demonstracao
O extra acumulado em um ciclo é $\int_0^T k\,a\,da = kT^2/2$. Somando $E$ e dividindo por $T$, sai a expressão. A derivada $-E/T^2 + k/2$ é zero em $\sqrt{2E/k}$, e a segunda derivada é positiva.
:::

Ankur Sharma e colegas chegaram à mesma raiz contando carbono em vez de dinheiro. $E$ passa a ser o emitido ao fabricar o servidor, e $k$, o ganho anual de eficiência dos modelos novos. O modelo deles ignora falhas e a diferença entre cargas de trabalho, e eles avisam [@sharma2025, p. 1-2]. Para um servidor de linha, citam estimativas de 996, 888 e 794 quilos de carbono na fabricação, em três gerações [@sharma2025, p. 1].

```svg alt="Três curvas. O carbono de fabricar cai com o intervalo; o de operar equipamento velho sobe; o total faz um vale com o fundo em cinco anos" legenda="A curva rosa é a soma. O fundo é largo: quatro ou seis anos quase empatam com cinco. À esquerda, a curva sobe depressa."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M50 30V232H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M90.8 46.0L98.4 62.6L106.0 75.4L113.6 85.5L121.2 93.6L128.8 100.1L136.4 105.3L144.0 109.6L151.6 113.1L159.2 115.9L166.8 118.1L174.4 119.9L182.0 121.3L189.6 122.4L197.2 123.1L204.8 123.6L212.4 123.9L220.0 124.0L227.6 123.9L235.2 123.7L242.8 123.3L250.4 122.8L258.0 122.2L265.6 121.5L273.2 120.7L280.8 119.8L288.4 118.9L296.0 117.8L303.6 116.7L311.2 115.6L318.8 114.4L326.4 113.1L334.0 111.8L341.6 110.5L349.2 109.1L356.8 107.7L364.4 106.3L372.0 104.8" fill="none" stroke="#f472b6" stroke-width="4"/><path d="M90.8 63.2L98.4 82.0L106.0 97.0L113.6 109.3L121.2 119.5L128.8 128.2L136.4 135.6L144.0 142.0L151.6 147.6L159.2 152.6L166.8 157.0L174.4 160.9L182.0 164.5L189.6 167.7L197.2 170.6L204.8 173.3L212.4 175.8L220.0 178.0L227.6 180.1L235.2 182.0L242.8 183.8L250.4 185.4L258.0 187.0L265.6 188.5L273.2 189.8L280.8 191.1L288.4 192.3L296.0 193.4L303.6 194.5L311.2 195.5L318.8 196.5L326.4 197.4L334.0 198.2L341.6 199.1L349.2 199.9L356.8 200.6L364.4 201.3L372.0 202.0" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M90.8 214.7L372.0 134.8" stroke="#facc15" stroke-width="2.5" stroke-dasharray="3 5"/><circle cx="220" cy="124.0" r="7" fill="#34d399"/><text x="220" y="108.0" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">cinco anos</text><text x="106" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="144" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="182" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="220" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="258" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><text x="296" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">7</text><text x="334" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">8</text><text x="372" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">9</text><text x="119.3" y="44" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">total</text><text x="269.4" y="215.26" font-size="15" fill="#6aaeff" text-anchor="start">fabricar</text><text x="379.59999999999997" y="184.48" font-size="15" fill="#facc15" text-anchor="end">operar o velho</text><text x="217" y="276" font-size="15" fill="#a9b7c6" text-anchor="middle">anos entre uma troca e outra</text></svg>
```

O desenho usa $E$ de 1.000 quilos e $k$ de 80 quilos por ano, número inventado. O melhor é trocar a cada cinco anos. Repare no fundo da curva: trocar em quatro ou em seis custa cerca de 2% a mais. Trocar em três custa 13%. **Perto do ótimo, errar por um ano quase não importa; errar muito para menos custa mais do que errar igual para mais.** Uma dissertação sobre ônibus urbanos, com dados reais de manutenção, viu a mesma assimetria: antecipar a troca saiu mais caro do que atrasar pelo mesmo tempo [@boudart2011].

A vida contábil não entra nessa conta em nenhum lugar. Se o ótimo é seis e o plano dizia quatro, corrija o plano.

# quebre
## O relógio adiantado tem um irmão: o relógio parado
O erro da parte curta é começar antes. O erro mais comum em grandes projetos é o oposto: o sistema já está em uso, e o custo continua na conta de obra em andamento. Enquanto fica ali, nada é depreciado.

Os incentivos favorecem o atraso. A equipe ainda tem pendências e hesita em declarar pronto. O lucro do ano agradece. O teste da norma é outro: está no local e em condição de funcionar como pretendido? Um sistema que atende clientes há seis meses, com vinte melhorias na fila, está pronto. As melhorias são assunto delas.

Uma lista simples resolve boa parte: todo mês, os itens em andamento há mais de noventa dias, cada um com um nome e a resposta a "alguém já usa?". Nos bancos existe um limite externo: valores registrados em imobilizações em curso cujas aplicações não se efetivem em até três anos têm de ser reclassificados [@cmn4535, art. 3º].

## A vida útil copiada
Thaís Alves da Silva e Paloma Quadros acompanharam 50 empresas brasileiras com grande investimento em imobilizado, de 2007 a 2017. A norma nova, de 2010, mandava estimar a vida útil pela realidade econômica e revê-la todo ano. Em 2017, em média 26,1% ainda pareciam usar as taxas do fisco. E em nenhum intervalo de um ano mais da metade mudou alguma taxa [@silvaquadros2020, p. 74, 86].

As autoras tiram uma conclusão contida: isso *pode* indicar que a revisão não foi feita. Taxa igual também aparece quando alguém revê e confirma. O estudo observa a taxa publicada, e não a reunião que a decidiu. Ainda assim, em dez anos de tecnologia mudando, confirmar o mesmo número todas as vezes pede uma boa história.

O caso em tecnologia é parecido e fácil de achar. Abra o cadastro de bens e procure "computadores: 5 anos". Pergunte de onde veio. Se a resposta for "da tabela", a empresa está usando uma regra de imposto como previsão de engenharia.

## O que as empresas contam, e o que deixam de contar
Quem lê de fora depende das notas explicativas. Joice de Oliveira e Rafael de Souza conferiram, com uma lista de 17 itens, o que 49 empresas do Ibovespa informavam sobre o imobilizado em 2016. Nenhuma atendia a todos. As seis melhores chegaram a 14, e 18 empresas ficaram em 10 ou menos [@oliveirasouza2019, p. 70]. Pertencer a um nível mais alto de governança da bolsa não significou informar mais [@oliveirasouza2019, p. 71].

A contagem trata todos os itens como iguais, e isso é um limite: faltar um detalhe sobre bens à venda não pesa como faltar a vida útil. Ainda assim, o retrato explica por que os debates públicos sobre vida de equipamentos andam em círculo. Discute-se um número cuja origem não foi publicada.

Dentro de uma empresa, o problema tem solução barata. Publique para as áreas a vida útil adotada, a idade real de saída e a data da última revisão, uma linha por família de equipamento. Quem usa a plataforma passa a poder perguntar.

## Quem mexe na vida útil, e quando
Scott Keating e Jerold Zimmerman classificaram mudanças de política de depreciação em três eixos: se é troca de método ou revisão de estimativa, se aumenta ou reduz o lucro, e se vale só para bens novos ou para todos. As empresas que adotaram mudanças de método que aumentavam o lucro para *todos* os bens tiveram desempenho pior do que as que mudaram só para os novos [@keating1999].

É um bom teste para levar no bolso. Uma mudança técnica de verdade costuma começar pelos bens que mudaram. Uma mudança que alcança tudo, aumenta o lucro e chega em um ano difícil merece mais perguntas. Merecer pergunta não é ser culpada: o estudo mostra associação, e lemos só o resumo.

As mudanças da tabela dos servidores passam ou não nesse teste? A Amazon encurtou a vida de *uma parte* da frota e deu um motivo específico, contra o próprio lucro. A Microsoft alongou tudo de uma vez, a favor do lucro, com um motivo plausível. O teste não decide. Ele diz onde pedir dados: idade média de retirada, por geração de equipamento.

## Um caso documentado: os caminhões que rejuvenesciam
A Waste Management era, segundo a própria acusação, a maior empresa de serviços de lixo do mundo. Em 2002, a comissão de valores dos Estados Unidos processou seus principais dirigentes. Segundo a denúncia, o lucro foi inflado em 1,7 bilhão de dólares, e uma das técnicas era mexer na depreciação [@sec2002, parágrafos 1 e 2].

O desenho é didático. As unidades que operavam os caminhões usavam vida de **oito anos e nenhum valor no fim**. A sede fazia um ajuste por cima, com outras hipóteses: em 1993, **doze anos e 30 mil dólares no fim**. As unidades não eram informadas [@sec2002, parágrafo 40]. Em cada um dos nove anos entre 1988 e 1996, houve mudança em vida útil ou valor residual de alguma categoria, *sempre* reduzindo a despesa, quase sempre no último trimestre [@sec2002, parágrafo 48].

A auditoria externa pediu um estudo único e completo sobre a vida e o valor dos equipamentos. A direção recusou. Quando foi preciso justificar os 30 mil, encomendou-se um memorando de uma página e meia, com a conclusão definida antes. Em 1995, a controladoria da unidade começou um estudo de verdade. Os resultados contrariaram os números da sede. De acordo com a denúncia, mandou-se parar a pesquisa e destruir as cópias [@sec2002, parágrafos 49 a 51].

Há um parágrafo que interessa a quem faz sistemas. A empresa amortizava seus dois maiores programas em **dez e vinte anos**. A auditoria recomendou várias vezes encurtar, por causa da obsolescência. A cada ano, a direção recusava o ajuste [@sec2002, p. 13 do arquivo].

O que se lê acima é a versão da acusação. Parte dos processos terminou em acordo, e acordo não é o mesmo que condenação. O que a denúncia descreve, porém, dá uma lista de sinais que serve em qualquer lugar:

- a sede e a operação usam vidas diferentes para o mesmo bem;
- as mudanças vão todas na mesma direção;
- elas chegam no fim do período;
- a justificativa é escrita depois do número;
- um estudo incômodo é interrompido.

Compare com a ficha da próxima parte. Cada campo dela existe para que um desses sinais fique visível.

## O método muda o investimento? Três estudos, três forças
| Estudo | Como foi feito | Resultado | O que não resolve |
|---|---|---|---|
| Jackson, 2008 [@jackson2008] | experimento com gestores | saldo maior reduz a troca | decisão de laboratório, sem dinheiro próprio |
| Jackson, Liu e Cecchini, 2009 [@jackson2009] | dados de empresas dos Estados Unidos | quem deprecia mais depressa investe mais; quem passa para partes iguais investe menos depois | a escolha do método não é sorteada |
| Marques e outros, 2023 [@marques2023] | 36 empresas do Novo Mercado, 141 observações, 2010 a 2014 | taxas de depreciação maiores vêm com mais investimento | todas usam partes iguais; a taxa depende do tipo de bem |

A ordem da tabela é a da força causal. No experimento, só o método variava. No segundo, há a comparação de antes e depois. No terceiro, o próprio desenho permite a leitura inversa: uma empresa que investe muito em tecnologia tem mais bens de vida curta e, por isso, taxa média maior. O investimento causaria a taxa. As autoras e os autores falam em associação, e é assim que se deve citar [@marques2023, p. 1, 9-10].

Juntos, os três sustentam uma frase modesta: a forma de apresentar um custo passado influencia decisões sobre o futuro, em laboratório com clareza, e em empresas de modo compatível com isso.

## Por que quase todo mundo usa partes iguais
A norma oferece três métodos e pede o que melhor descreve o consumo. Na amostra brasileira da tabela, **todas** as empresas usavam partes iguais [@marques2023, p. 10]. Nos Estados Unidos, Jackson e colegas viram empresas trocarem a depreciação mais rápida por partes iguais ao longo de duas décadas [@jackson2009]. É improvável que o consumo de fábricas, redes e computadores tenha a mesma forma em todo lugar.

Três explicações concorrem. A primeira é prática: um método só, fácil de conferir, vale o que se perde em precisão. A segunda é de interesse: partes iguais mostram lucro maior nos primeiros anos de um bem do que a alternativa rápida, e quem decide costuma ser avaliado nesses anos. A terceira vem da sociologia das organizações. Diante da dúvida, empresas copiam as vizinhas e o que a auditoria já conhece. Silva e Quadros usam essa teoria para ler a permanência das taxas do fisco e não acham diferença estatística entre setores [@silvaquadros2020, p. 87, 89].

As três podem ser verdade ao mesmo tempo, e pedem respostas diferentes. Se é praticidade, está bem, e o esforço vai para a vida útil. Se é interesse, a mudança de método precisa de alguém sem bônus na sala. Se é cópia, uma única pergunta na reunião já ajuda: "que evidência nossa sustenta isto?".

## "Ainda não terminou de depreciar"
A frase confunde duas contas. Suponha uma máquina com saldo de 40, que se vende hoje por 5. Mantê-la custa 30 por ano. Uma nova custa 60, dura três anos e custa 5 por ano para operar. Números inventados, sem imposto nem juros.

| Em três anos | Manter | Trocar |
|---|---|---|
| comprar | 0 | 60 |
| operar | 90 | 15 |
| vender a velha | 0 | −5 |
| **caixa** | **90** | **70** |
| baixa que aparece no resultado | não | 35, no ano da troca |

Trocar economiza 20. O saldo de 40 não aparece em nenhuma linha de caixa: foi gasto anos atrás. O que ele faz é produzir uma perda contábil de 35 no ano em que alguém teve a coragem de decidir. É essa linha que segura a mão.

Há uma exceção verdadeira. A baixa pode ter efeito no imposto, e o imposto é caixa. Peça esse número à área fiscal e ponha na tabela. Todo o resto é passado.

A organização pode ajudar. Se a pessoa que propõe a troca carrega a perda na avaliação dela, e a que comprou errado já saiu, o incentivo é calar. Mostrar a baixa em separado, com a data da compra original, custa uma linha e muda a conversa.

## As placas de inteligência artificial duram quanto?
Em dezembro de 2025, Mihir Kshirsagar, da Universidade de Princeton, defendeu que planos de cinco a seis anos para placas de aceleração são longos demais. Ele cita queda de cerca de 70% no aluguel por hora de um modelo, de mais de 8 dólares para perto de 2,50. Argumenta que cada geração rende muito mais por watt, e que, onde a energia é o limite, a placa velha perde o lugar na tomada. Também registra a resposta da indústria: placas que saem do treino de modelos grandes vão para tarefas menores, e o mercado de usados sustentaria o prazo [@kshirsagar2025].

Pese as duas posições com o que esta aula já tem.

*A favor da crítica*: o que se viu com computadores pessoais, e o fato de a Amazon ter encurtado o prazo de parte da frota citando esse motivo.

*Contra*: a queda do aluguel mede preço, e depreciação contábil reparte custo pelo uso. Um bem pode perder 70% do preço e continuar servindo à empresa que o comprou. Além disso, um preço de pico, em época de falta, é um ponto de partida que exagera a queda.

*O que decidiria*: a distribuição da idade em que as placas saem de serviço, e quanto caixa geram no quarto e no quinto ano. As empresas têm esse dado. Não o publicam.

O texto de Princeton é um artigo de opinião informada, sem revisão por pares, e o autor avisa que os preços desse mercado são pouco transparentes. A lição para quem compra placas é não esperar o debate acabar: escreva a hipótese, a data em que será conferida e o sinal que a derruba.

## Quem paga duas vezes, e quem fica sem
A depreciação também reparte poder. Em serviços com tarifa regulada, quem usa a rede devolve o investimento ao longo da vida do bem. A agência reguladora de energia do Brasil sustentou, em 2011, que não cabe cobrar remuneração sobre o que consumidores e consumidoras já pagaram por inteiro. A mesma dissertação que mediu esses bens defende o outro lado: a empresa continua respondendo por operá-los, com risco e sem retorno [@silva2013, p. 31-32].

As duas posições têm razão em um pedaço. E a regra produz um incentivo que ninguém pediu: trocar o que ainda funciona, para que volte a render. A conta chega à tarifa.

Dentro das empresas há um parente mais discreto. Vida útil curta em equipamento de uso pessoal faz bons notebooks saírem cedo. O destino deles é uma decisão, e não um detalhe: doar, revender com os dados apagados, reaproveitar em outra equipe. A vida contábil terminou. A do objeto, não. Quem define a política de troca define também quanto lixo eletrônico se gera e quem poderia ter usado a máquina.

## O incentivo que encolheu na revisão
A depreciação acelerada para impostos funciona? Eric Zwick e James Mahon estudaram duas rodadas nos Estados Unidos com dados de mais de 120 mil empresas. Uma versão de 2014 do trabalho estimava aumento médio de 17,3% e 29,5% no investimento [@zwick2014]. A versão de 2016 estima 10,4% e 16,9%, comparando bens que tinham direito com bens que não tinham [@zwick2016].

O efeito continua grande e ficou perto de 40% menor. Isso é a ciência funcionando, e é um motivo para nunca citar um texto para discussão como se fosse a palavra final. A comparação mudou entre as versões, então os números não medem exatamente a mesma coisa.

Há uma peça que liga imposto e contabilidade. As empresas respondem quando o benefício vem já em caixa [@zwick2014]. Jesse Edgerton propõe que respondem *menos* do que poderiam porque o benefício não aparece no lucro publicado: um crédito de imposto, que aparece, teve efeito maior do que a depreciação acelerada, que não aparece [@edgerton2011]. A ideia se encaixa no resto desta aula. O dinheiro é real nos dois casos. Um deles tem uma linha no relatório que todos olham.

## Quando o plano quebra, a perda chega acompanhada
Se o bem vale menos do que o saldo, o teste de recuperação manda reconhecer a perda. Flávio Riberi examinou 253 companhias brasileiras, de 2008 a 2018. As perdas desse tipo apareciam associadas, no mesmo período, a outras estimativas de perda, como estoque e calote [@riberi2020].

Duas leituras convivem. A economia piorou, e tudo piorou junto. Ou a empresa escolheu um ano ruim para limpar a casa inteira. O estudo não separa as duas de modo definitivo.

Para a equipe técnica, a consequência é direta. Se a plataforma será abandonada, avise quando *souber*, e não quando for conveniente. Uma vida útil revista a tempo dilui o efeito. Uma vida útil defendida até o último dia vira perda de uma vez, e a pergunta passa a ser desde quando vocês sabiam.

# agora
## Uma ficha de vida útil que resiste a perguntas
O exemplo é da cooperativa Serra Clara, que é fictícia.

| Campo | Exemplo preenchido |
|---|---|
| bem, e partes com vida própria | servidor de coleta; bateria em separado |
| pronto para uso em | 1º de outubro de 2026, teste assinado |
| vida proposta | 48 meses; bateria, 24 |
| evidência 1: suporte | fabricante encerra em outubro de 2030, página consultada em 26 de setembro |
| evidência 2: histórico | dos 12 servidores anteriores, 10 saíram entre 44 e 53 meses |
| evidência 3: plano | registro de decisão prevê nova geração em 2030 |
| valor no fim | 10, com base em três vendas recentes |
| o que encurtaria | mudança do protocolo dos sensores |
| o que alongaria | contrato de suporte estendido |
| próxima revisão, e quem chama | dezembro, coordenação de tecnologia |

O campo que quase todo mundo pula é o segundo da evidência. Um histórico de doze máquinas é pequeno e já vale mais do que uma tabela herdada.

Não use a ficha para bens de baixo valor, comprados em quantidade. Agrupe por família e reveja a família.

## Como conversar quando a vida útil incomoda
A mudança de prazo tem vencedores e perdedores dentro da empresa. Três frases ajudam.

"A data do fabricante mudou em março. Trouxe agora, para dividir o efeito por mais meses." Mostra que avisar cedo protege quem ouve.

"Não estou propondo um número para o resultado. Estou contando quanto tempo isto vai servir." Separa a evidência da consequência.

"Se decidirmos manter o prazo, em que data olhamos de novo, e que fato nos faria mudar?" Transforma uma discordância em um compromisso que se confere.

Se alguém pedir que a evidência seja refeita para caber no resultado, registre o pedido e o que você entregou. Procure o canal de integridade se houver insistência. O caso da WorldCom, em [aula:capex], mostra por que isso importa.

## Seis perguntas para examinar uma vida útil que já existe
Use em uma reunião de uma hora, com a contabilidade, a operação e a arquitetura na sala.

1. **Quando este número foi decidido, e por quem?** Se ninguém sabe, a resposta é "nunca foi revisto".
2. **A operação usa o mesmo número?** Pergunte a quem troca as peças quanto tempo elas duram.
3. **As últimas três mudanças foram em que direção?** Uma mistura é boa notícia.
4. **O que aconteceu com os bens que saíram antes do prazo?** Conte quantos foram e quanto saldo restava.
5. **Que fato nos faria mudar o número amanhã?** Se não existe fato possível, o número não é uma estimativa.
6. **Quem ganha se o número mudar?** Pergunte sem acusar, e escreva a resposta.

A reunião termina com uma de três saídas: manter, com a evidência anexada; mudar, com a data; ou investigar, com alguém responsável e um prazo. "Vamos ver" não é uma saída.

## Exercícios
::: exercicio 1. A conta com começo quebrado
Um sistema de 180 fica disponível em 1º de maio, com vida de 36 meses e sem valor no fim. Os usuários entram em 1º de julho. Dê a amortização de cada ano do calendário.
:::

::: solucao
São 5 por mês, e o relógio começa em maio, quando fica disponível. Ano 1: 8 meses, 40. Anos 2 e 3: 60 cada. Ano 4: 4 meses, 20. Soma: 180. Quem começou em julho lançou 30 no primeiro ano e deixou 10 a mais no balanço.
:::

::: exercicio 2. Revisão no meio do caminho
Um servidor de 240, vida de quatro anos e sem residual, completou dois anos. A equipe mostra que servirá por mais quatro. Calcule a despesa anual daqui para a frente. Depois, calcule para o caso em que servirá só mais um ano. Explique por que as duas mudanças não são simétricas.
:::

::: solucao
O saldo é $240 - 2 \times 60 = 120$. Com mais quatro anos, 30 por ano. Com mais um, 120 de uma vez.

O saldo é o mesmo, e o divisor muda. Alongar espalha um valor fixo por mais anos, e a despesa cai pela metade. Encurtar concentra o mesmo valor, e ela dobra. A despesa é proporcional a $1/n$, uma curva que sobe depressa quando $n$ se aproxima de zero. Por isso más notícias tardias doem mais do que boas notícias tardias agradam.
:::

::: exercicio 3. Prove que atrasar não economiza
Mostre que, sem imposto, adiar em $m$ meses o começo da depreciação de um bem de vida $n$ não altera a soma das despesas, e diga o que altera. Use o teorema do valor para completar o argumento.
:::

::: solucao
A soma das parcelas é sempre custo menos residual, porque o saldo começa no custo e termina no residual. O atraso desloca as parcelas. Nos $m$ meses, o lucro fica maior em $m(C-R)/n$, e o saldo também. Nos meses do fim, o lucro fica menor no mesmo total.

Pelo teorema, a soma dos lucros residuais descontados é igual ao valor presente do caixa menos o custo, para qualquer sequência de saldos que termine em zero. A sequência atrasada é uma delas. O valor é o mesmo. O que mudou foi a informação: durante $m$ meses, quem leu o relatório viu um bem intacto que já estava sendo gasto.
:::

::: exercicio 4. Comparar o velho e o novo sem ilusão
Uma plataforma tem saldo de 10 e gera 30 por ano de benefício líquido de operação. Sua depreciação é 10 neste último ano. Uma nova custa 200, serve oito anos e gera 65 por ano. O retorno contábil da velha é $(30-10)/10 = 200\%$. O da nova no primeiro ano é $(65-25)/200 = 20\%$. A velha pode rodar mais dois anos, com o benefício caindo para 20 e depois 10. Qual é a comparação certa? Suponha 10% ao ano.
:::

::: solucao
Os dois percentuais dividem por saldos que não se comparam. A pergunta é: trocar agora ou daqui a dois anos?

Pense em quanto a nova rende por ano, já pago o seu custo. O fator que transforma 200 hoje em oito parcelas iguais no fim de cada ano, a 10%, é 0,1874, o que dá 37,5 por ano. O ganho anual da nova é $65 - 37{,}5 = 27{,}5$. A velha rende 20 no próximo ano e 10 no seguinte, os dois abaixo de 27,5. A troca vale agora. Se a velha rendesse 30 no próximo ano e 20 no outro, valeria esperar um ano.

A regra que sai daí: mantenha a velha enquanto o benefício do *próximo* ano superar o ganho anual da nova. O saldo contábil não entrou.
:::

::: exercicio 5. Dois números para o mesmo caminhão
Um veículo custa 150 mil. A operação deprecia em oito anos, sem valor no fim. A sede ajusta para doze anos, com 30 mil no fim. (a) Calcule a despesa anual em cada caso e a redução. (b) Suponha que ele saia de serviço no oitavo ano e se venda por 5 mil. Qual é a perda no ano da saída, pela conta da sede? (c) O que você pediria para decidir entre os dois números?
:::

::: solucao
(a) Operação: $150/8 = 18{,}75$ por ano. Sede: $(150-30)/12 = 10$. A despesa cai 46,7%.

(b) Depois de oito anos, a conta da sede tem saldo de $150 - 80 = 70$. A venda traz 5. A perda é 65 em um ano só. Os 8,75 por ano que não apareceram, durante oito anos, somam 70. A diferença para os 65 são os 5 da venda, que a operação não esperava. O custo voltou todo, no pior dia.

(c) A idade real de saída dos últimos veículos, com a distribuição e não só a média. O preço das vendas recentes por idade. O custo de manutenção por ano de uso, que diz se vale a pena manter. E a data em que cada hipótese foi escrita, comparada com a data em que o número foi usado.
:::

::: exercicio 6. Questão de qualificação: a frota do Banco Alameda
O Banco Alameda é fictício, e os valores são inventados. Tem 1.000 servidores, comprados há dois anos por 60 milhões de reais, com vida útil de quatro anos e sem residual. Finanças propõe passar para seis anos, "como as grandes empresas de nuvem". Os dados:

- O histórico da frota anterior: 8% saíram até o terceiro ano, 35% até o quarto, 70% até o quinto e 100% até o sexto.
- O fabricante encerra o suporte no fim do quinto ano. Há extensão paga por 9% do preço original ao ano.
- Os servidores novos gastam 40% menos energia para o mesmo trabalho. A energia da frota custa 5 milhões por ano.
- A mudança para seis anos aumentaria o lucro do ano em 7,5 milhões. O bônus da diretoria é calculado sobre o lucro.
- A equipe de operações, com seis pessoas, diz que quem trata das falhas são duas delas, à noite.

Recomende um tratamento e defenda. O que você levaria à controladoria e ao comitê de auditoria?
:::

::: solucao
**Confira o número.** Saldo atual: $60 - 2 \times 15 = 30$. Com quatro anos restantes, a despesa cai de 15 para 7,5, e o lucro sobe 7,5. Está certo.

**O que o histórico diz.** A idade média de saída fica entre quatro e cinco anos. Supondo saídas no meio de cada intervalo, com o primeiro grupo em 1,5 ano: $0{,}08 \times 1{,}5 + 0{,}27 \times 3{,}5 + 0{,}35 \times 4{,}5 + 0{,}30 \times 5{,}5 = 4{,}29$. Seis anos é a idade da *última* máquina, e não da média. O argumento das empresas de nuvem não vale: elas têm outro programa, outra escala e outra política de troca.

**Primeira resposta defensável: cinco anos para todos.** Coincide com o suporte e fica dentro da faixa do histórico. A despesa passa a $30/3 = 10$ por ano. O aumento do lucro é 5, e a justificativa é técnica.

**Segunda resposta defensável: manter quatro e separar.** Se a política é trocar no quarto ano, a vida útil é a da política. Se parte da frota vai para tarefas leves, essa parte pode ter vida maior, com lista nominal dos servidores.

**Se alguém insistir em seis.** É preciso somar a extensão do suporte, 5,4 milhões por ano a partir do sexto ano, a energia que se deixa de poupar, até 2 milhões por ano, e o trabalho noturno de duas pessoas. Uma parte desses custos não aparece na linha da depreciação, e o pedido precisa mostrá-los juntos.

**Ao comitê de auditoria.** Leve que quem se beneficia da mudança a propõe. Não é acusação. É o motivo para pedir que o histórico e a decisão sejam revistos por quem não recebe o bônus.

**Critérios de correção.** Conta da revisão, 15 pontos. Uso do histórico como distribuição, e não como máximo, 25. Separação entre política de troca e capacidade física, 15. Custos fora da linha de depreciação, 20. Conflito de interesse tratado com respeito e com encaminhamento, 15. Condições de revisão, 10.
:::

## Roteiro de pesquisa pequeno e viável
**Pergunta.** Em uma organização, quanto a vida útil contábil de servidores se afasta da idade real de saída?

**Dado.** O inventário de equipamentos, com data de entrada e de saída, e o cadastro contábil. Peça autorização e retire nomes de pessoas.

**Método.** Estime a curva de sobrevivência com o método de Kaplan e Meier, que aproveita as máquinas ainda em uso em vez de descartá-las. Compare a mediana com a vida contábil, por família de equipamento.

**Ameaças.** Máquinas saem por fim de contrato, e não por desgaste. O inventário pode registrar a saída meses depois. Uma organização só não representa as outras. E a política contábil pode *causar* a troca: se todos trocam quando o saldo zera, a coincidência entre as duas curvas não valida a vida útil. Compare com bens que mudaram de prazo no meio do caminho.

# lembrar
## O que está em disputa agora
**Quanto dura o equipamento da inteligência artificial.** Uma das maiores compradoras encurtou o prazo de parte da frota em 2025. Outros prazos seguem longos. Quem lê de fora não tem como conferir nenhum dos dois, e esse é o centro do problema: falta dado publicado, e não teoria.

**Se a depreciação informa ou só organiza.** De um lado, a tradição de Thomas: alocação que não se pode verificar. Do outro, Lane e Willett: estimativa que pode ser boa ou ruim. A posição desta aula fica no meio. A vida útil é verificável depois do fato, e quase ninguém volta para verificar.

**Se incentivo fiscal deve aparecer no lucro.** Se Edgerton tem razão, um benefício escondido do resultado rende menos investimento por real de renúncia. Seria um caso raro em que a contabilidade muda a eficácia de uma lei.

**De quem é a estimativa.** A norma pede que a administração estime. A operação sabe. A contabilidade registra. O caso dos caminhões mostra o que acontece quando as três usam números diferentes e uma delas não avisa. Resta uma pergunta de desenho organizacional que não encontramos estudada: a vida útil fica melhor quando quem a propõe é quem opera, mesmo que tenha interesse em trocar cedo?

## Problemas em aberto, e como investigar
::: aberto Onde começa a vida de um software que evolui?
Kežmah e Beranič tratam a questão como aberta e avisam que a base empírica provavelmente não existe [@kezmah2026, p. 1-2].
**Método:** pegar sistemas com histórico completo de versões e medir quanto do código e das funções originais sobrevive a cada ano.
**Dado:** repositórios com mais de dez anos, de preferência com registro de custo por versão.
**Ameaça:** código que sobrevive não é o mesmo que benefício que sobrevive; uma regra antiga e pequena pode valer mais do que tudo o que mudou.
**O que mudaria a conclusão:** se a sobrevivência do código previr a data de aposentadoria do sistema, ela serve de base para a vida útil.
:::

::: aberto A revisão anual acontece de verdade?
O estudo brasileiro vê taxas paradas e não sabe se houve revisão.
**Método:** entrevistar quem decide, em empresas com taxa parada e com taxa que muda, e pedir o documento da última revisão.
**Ameaça:** quem não reviu tem motivo para não responder.
**O que mudaria a conclusão:** documentos com evidência técnica nova em empresas de taxa parada mostrariam que estabilidade pode ser decisão.
:::

::: aberto O saldo contábil atrasa trocas em tecnologia?
Os experimentos são com equipamentos genéricos, e o dado brasileiro é de associação.
**Método:** comparar a data de troca de servidores iguais em unidades com vidas contábeis diferentes, depois de fusões ou mudanças de política que ninguém ali escolheu.
**Ameaça:** a fusão muda orçamento e gente ao mesmo tempo.
**O que mudaria a conclusão:** datas de troca iguais, com saldos muito diferentes.
:::

## O que levar
A depreciação reparte um custo passado. Ela não guarda dinheiro, não mede preço e, sem imposto, não altera o valor de um projeto.

A vida útil é uma previsão, e previsões se conferem. Uma organização que registra quando cada bem entrou e saiu sabe mais do que qualquer tabela.

Para decidir uma troca, olhe para a frente: caixa, risco, gente e carbono. O saldo do balanço conta de onde você veio.

O tratamento contábil e fiscal de um caso real é de quem tem habilitação, com os documentos na mão.
