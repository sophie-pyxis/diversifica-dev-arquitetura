# ideia
## A revisão escolhe o próximo período, e não dá nota ao passado
Na primeira passada, a revisão terminou com uma palavra por tabela. Muita gente confunde isso com uma avaliação, em que cada produto recebe a nota que merece. A diferença aparece nas perguntas. A avaliação pergunta se valeu a pena ter construído. A revisão pergunta o que fazer de **agora até a próxima data**. O dinheiro gasto para criar o preço da feira já foi embora, e nenhuma das três decisões o traz de volta.

::: definicao Revisão de produto de dados, nesta aula
Um encontro com data marcada em que, para cada produto, se escolhe entre **manter**, **mudar** e **aposentar** até a próxima revisão. A escolha compara o que acontece com quem usa em cada opção, somado ao custo de passar de uma situação para a outra. Toda decisão sai com uma pessoa responsável, uma data e a condição que a faria mudar.
:::

Três consequências saem da definição. Manter é uma **compra**: a cooperativa decide gastar mais três meses de R\$ 1.800 na previsão da safra. Aposentar tem **custo de saída**, que é o trabalho de quem precisa trocar de fonte. E a frase "ninguém decidiu nada sobre esta tabela" descreve uma decisão de manter, tomada por omissão e sem responsável.

A regra para interromper uma iniciativa antes que as pessoas se apeguem a ela é tema de [aula:matar]. Aqui o produto já existe, funciona e tem quem dependa dele.

## O valor de um dado mora na decisão que ele muda
Quanto vale o alerta de geada? A resposta que parece natural conta leitores. A teoria da decisão dá outra, e ela tem mais de meio século. O artigo que costuma ser citado como origem é o de Ronald Howard, de 1966, sobre o valor da informação [@howard1966].

A ideia cabe em uma conta de subtração. Pense no melhor que Jandira consegue fazer **com** o alerta. Pense no melhor que ela consegue fazer **sem** ele, usando o que restar: a experiência, o rádio, o costume de cobrir sempre. A diferença entre os dois resultados é o valor do alerta para ela. Se a decisão seria a mesma nos dois casos, o valor é zero, por mais que ela leia o aviso todo dia.

O exemplo da aula tem parentes antigos na pesquisa. Em 1976, Baquet, Halter e Conklin estimaram o valor econômico da previsão de geada para quem cultiva pomares, variando o conhecimento anterior de quem decide, a precisão da previsão e a sua disposição a correr risco [@baquet1976]. Um manual da FAO resume outro estudo clássico, feito em um vale do estado de Washington por Katz, Murphy e Winkler. Comparada a decidir só com a média histórica, a previsão dos anos 1970 valia o equivalente a 34% da produção de maçã, 27% da de pera e 22% da de pêssego. Uma previsão perfeita chegaria a 52%, 42% e 45% [@faogeada].

Dois ensinamentos saem daí para qualquer tabela.

- **O substituto está dentro da conta.** "Sem o produto" quer dizer "com a melhor alternativa". O preço da feira vale pouco porque o boletim existe. Se o boletim acabar, o mesmo produto, sem mudar uma linha, passa a valer muito.
- **O valor muda com quem usa.** Quem já cobriria os canteiros toda noite de julho não ganha nada com o aviso. Quem nunca cobriria também não, se ignorar o aviso.

## Nem todo valor é uma decisão, e essa é a objeção mais séria
Quem trabalha com dados públicos tem uma resposta pronta para o parágrafo anterior: um painel de gastos da prefeitura pode nunca mudar a decisão de um morador e ainda assim valer muito. Ele vale porque **poderia** ser conferido. Quem gasta sabe disso e se comporta de outro jeito. O efeito está na decisão de quem é observado, e não na de quem lê.

Existe um segundo caso, o da **memória**. Um registro de chuvas de 1950 não muda a colheita deste ano. Ele permitirá, daqui a vinte anos, uma pergunta que hoje ninguém sabe fazer. A teoria da decisão até consegue descrever esse valor, com probabilidades e descontos, mas os números seriam chute.

A saída da aula é tratar os dois como **motivos declarados**, com lugar próprio na folha: "prestação de contas" e "guarda para perguntas futuras". Declarado, o motivo pode ser examinado. A prestação de contas existe se alguém de fora consegue achar e entender o painel. A guarda pede o registro, e não um painel atualizado todo dia. O perigo está em deixar os dois implícitos, porque aí servem de desculpa para manter qualquer coisa.

## Três ofícios já decidem o que fica e o que sai
A pergunta "manter, mudar ou aposentar?" tem história fora da tecnologia. Três ofícios a fazem há gerações, e cada um tropeçou em um ponto diferente.

**A biblioteca** chama de desbaste a retirada de livros da estante. O critério dominante é o empréstimo: livro que ninguém pega sai. O princípio, repetido desde um estudo da Universidade de Pittsburgh nos anos 1970, é que o uso passado é o melhor indicador do uso futuro. Bruce White, bibliotecário de ciências na Nova Zelândia, lembra o que esse princípio esquece: a biblioteca compra certos livros **sabendo** que poucas pessoas vão precisar deles. Medi-los depois pelo número de empréstimos é submetê-los a uma prova para a qual nunca foram feitos [@white2017, p. 54 e 61].

**O arquivo** separa dois valores no mesmo documento. Theodore Schellenberg, em meados do século XX, chamou de **primário** o valor para o órgão que produziu o documento e de **secundário** o valor para outras pessoas, muito depois, com outras perguntas. A distinção orienta o que pode ser destruído. E a profissão nunca fez as pazes com ela: Hilary Jenkinson, nos anos 1920, não aceitava que avaliar fosse trabalho do arquivista, enquanto autores posteriores puseram a avaliação no centro do ofício [@guimaraes2018, p. 15-16].

**A medicina** tenta abandonar exames e tratamentos que já se sabe terem pouco valor. O nome é desimplementação. Uma revisão de 2022 catalogou 71 estratégias para isso e notou que quase todas são as mesmas usadas para **adotar** novidades. Só metade do repertório de adoção foi tentada no abandono [@ingvarsson2022]. Largar algo pede tanto trabalho quanto começar, e recebe menos.

| Ofício | O que costuma contar | Onde erra | O que ensina à revisão |
|---|---|---|---|
| Biblioteca | Empréstimos | Livro raro e importante | Separar uso frequente de uso previsto |
| Arquivo | Valor para quem produziu | Pergunta de outra época | Produto e registro têm destinos diferentes |
| Medicina | Resultado para o paciente | O hábito sobrevive à prova | Aposentar exige plano, e não um aviso |

## O que a pesquisa sobre sistemas encontrou, e onde ela discorda de si mesma
A área de sistemas de informação estudou muito a adoção e pouco o fim. Brent Furneaux e Michael Wade são a exceção mais citada, e os dois trabalhos deles servem de aula de cautela.

No primeiro, de 2011, limitações do sistema, pouco suporte disponível e baixa integração técnica aumentavam a intenção de substituí-lo. O dinheiro já investido, que se esperava pesar contra a troca, não apareceu com efeito significativo [@furneaux2011]. No segundo, de 2017, com 112 lideranças de tecnologia, o investimento anterior e a complexidade aumentavam a **percepção de risco** da substituição, e esse risco diminuía a intenção de trocar [@furneaux2017].

Os dois resultados podem conviver: o investimento não segura a decisão diretamente, e a segura pelo medo do que pode dar errado. A diferença interessa na sala. Se Aroldo resiste a aposentar algo "porque custou caro", falar de custo perdido convence pouco. Pergunte o que ele teme que aconteça na troca. É provável que a resposta seja um risco concreto, e risco concreto tem remédio.

Os dois estudos medem **intenção**, declarada em questionário. Nenhum acompanhou o que foi desligado de fato. E falam de sistemas inteiros, e não de tabelas.

## Três coisas se aposentam em momentos diferentes
A palavra "tabela" esconde três objetos, e boa parte das brigas nasce de falar de um pensando em outro.

1. **A promessa.** Alguém garante que a informação chega certa e no prazo. É ela que custa plantão, conserto e explicação.
2. **O acesso.** As pessoas conseguem ler. Pode continuar depois que a promessa acaba, com um aviso claro.
3. **O registro.** Os dados guardados. Podem precisar ficar por anos, ou precisar ser apagados, por motivos que não têm relação com o uso.

O preço da feira perde primeiro a promessa, depois o acesso. O registro dos preços antigos segue outra regra, que veremos adiante. "Aposentar", sem dizer qual dos três, é uma ordem que cada pessoa executa de um jeito.

## O que fica com as aulas vizinhas
- Como um produto de dados entra no planejamento está em [aula:podados].
- O acordo com quem usa e a sua meta são de [aula:podatab].
- Quem responde pelo produto e pelo dado se resolve em [aula:donosdados3].
- Cortes de orçamento que destroem valor estão em [aula:cortar].
- O gatilho que faz rever uma decisão técnica está em [aula:adrvivo].

Aqui fica a pergunta do meio: **com o produto no ar e gente usando, o que fazemos com ele até a próxima vez?**

# imagine
## O ônibus mostra a consequência e esconde quem nunca subiu
**Onde acerta.** Duas linhas com o mesmo número de passageiros têm destinos opostos por causa de algo que a contagem não vê: para onde a pessoa iria se a linha acabasse. É o papel do substituto na conta.

**Onde engana.** No ônibus, dá para subir e perguntar a cada passageira aonde ela vai. Em uma tabela, a leitura pode ser de um programa, que alimenta outro, que alimenta um painel visto por quarenta pessoas. A linha parece vazia, e o passageiro único carrega as compras do bairro inteiro.

**O que esconde.** A história pergunta quem fica a pé. Falta perguntar quem **já está** a pé: a moradora que desistiu da linha porque o ônibus atrasa, e que não aparece em contagem nenhuma. Pouco uso pode ser falta de necessidade ou falta de confiança. No primeiro caso, aposenta-se. No segundo, conserta-se.

# preveja
## O uso passado prevê o futuro, com uma folga grande
A intuição de quem propõe cortar por uso é que o passado se repete. White testou essa ideia com dois conjuntos de livros de uma biblioteca universitária, 864 de zoologia e 403 de política. Ele comparou o total de empréstimos de cada livro com o tempo desde a última devolução. Se o passado previsse bem o presente, os dois números andariam muito juntos, em sentidos opostos. A correlação foi de −0,52 em zoologia e −0,42 em política [@white2017, p. 58-59].

Uma correlação perfeita seria −1. A que ele achou quer dizer que o uso passado informa, e informa mal, sobre **um** livro. A frase dele serve para tabelas: no conjunto, os muito emprestados continuarão mais emprestados que a média. Para um título, isso vira uma probabilidade. Uma regra de corte aplicada dez anos antes teria retirado muitos livros que depois foram procurados [@white2017, p. 60].

O estudo tem limites que o autor declara. A biblioteca guarda só o total e a última data, então o teste é indireto. São duas estantes de uma universidade.

## O mês vazio diz mais sobre o calendário do que sobre a tabela
Quanto vale um mês sem leituras como prova de abandono? Depende de quanto uso se esperava. Se as leituras chegam ao acaso, em média $\lambda$ por mês, a chance de um período de $w$ meses passar em branco é

$$ P(\text{zero}) = e^{-\lambda w} $$

É o modelo de Poisson, o mais simples para eventos independentes.

| Uso médio | Chance de um mês vazio | Chance de três meses vazios | Chance de doze meses vazios |
|---|---|---|---|
| 3 por mês | 5% | menos de 1% | menos de 1% |
| 1 por mês | 37% | 5% | menos de 1% |
| 1 a cada três meses | 72% | 37% | 2% |
| 1 por ano | 92% | 78% | 37% |

A última linha é a que derruba o critério de trinta dias. Um relatório lido em média uma vez por ano passa um mês em branco 92% das vezes, e um ano inteiro em branco mais de um terço das vezes. Para esse produto, a janela de um ano ainda é curta.

O alerta de geada é pior do que a tabela sugere, por outro motivo. Com 34 leituras no ano, a média é de 2,8 por mês, e o modelo diria que um mês vazio é raro, com chance de 6%. Quem fizesse essa conta em dezembro concluiria que algo mudou. O engano está em supor que os meses são iguais. O uso é de **estação**: em dezembro, zero é o valor esperado. A fórmula protege contra o acaso e não protege contra o calendário. Para isso, só perguntando em que época do ano a informação serve.

## Custo por usuário responde a uma pergunta que ninguém fez
Marlene dividiu o custo pelo número de grupos, e a geada pareceu cara. Dividir é um reflexo, e o resultado engana de duas maneiras.

A primeira: o denominador trata todas as pessoas como iguais. R\$ 900 para proteger a lavoura de um grupo e R\$ 200 por grupo para uma previsão que confirma o que todos já sabiam não estão na mesma escala. O custo por usuário compara preços. Falta comparar o que se compra.

A segunda é mais escondida. O custo que aparece na folha costuma ser **rateado**, e o que se economiza ao desligar é o custo **evitável**. Suponha, com números inventados, que os R\$ 7.100 mensais da cooperativa se dividam assim.

| Tabela | Na folha | Parte que some se ela sair | Parte que fica e será dividida entre as outras |
|---|---|---|---|
| Previsão da safra | R\$ 1.800 | R\$ 900 | R\$ 900 |
| Preço da feira | R\$ 3.000 | R\$ 2.200 | R\$ 800 |
| Alerta de geada | R\$ 900 | R\$ 150 | R\$ 750 |
| Estoque de sementes | R\$ 1.400 | R\$ 600 | R\$ 800 |

```svg alt="Quatro barras divididas em custo que some e custo que fica: safra 900 e 900, feira 2.200 e 800, geada 150 e 750, sementes 600 e 800" legenda="A barra inteira é o custo na folha. Só a parte verde deixa de ser gasta. Compare a geada com a feira. Números inventados."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="14" y="32" font-size="15" fill="#e6edf3" text-anchor="start">Previsão da safra</text><rect x="14" y="40" width="64.8" height="22" rx="3" fill="#34d399"/><rect x="81.8" y="40" width="64.8" height="22" rx="3" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 3"/><text x="157.6" y="56" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">some R$ 900</text><text x="14" y="88" font-size="15" fill="#e6edf3" text-anchor="start">Preço da feira</text><rect x="14" y="96" width="158.39999999999998" height="22" rx="3" fill="#34d399"/><rect x="175.39999999999998" y="96" width="57.599999999999994" height="22" rx="3" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 3"/><text x="243.99999999999997" y="112" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">some R$ 2.200</text><text x="14" y="144" font-size="15" fill="#e6edf3" text-anchor="start">Alerta de geada</text><rect x="14" y="152" width="10.799999999999999" height="22" rx="3" fill="#34d399"/><rect x="27.799999999999997" y="152" width="53.99999999999999" height="22" rx="3" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 3"/><text x="92.8" y="168" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">some R$ 150</text><text x="14" y="200" font-size="15" fill="#e6edf3" text-anchor="start">Estoque de sementes</text><rect x="14" y="208" width="43.199999999999996" height="22" rx="3" fill="#34d399"/><rect x="60.199999999999996" y="208" width="57.599999999999994" height="22" rx="3" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 3"/><text x="128.8" y="224" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">some R$ 600</text><rect x="14" y="248" width="16" height="16" rx="3" fill="#34d399"/><text x="38" y="261" font-size="15" fill="#a9b7c6" text-anchor="start">some se ela sair</text><rect x="200" y="248" width="16" height="16" rx="3" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="4 3"/><text x="224" y="261" font-size="15" fill="#a9b7c6" text-anchor="start">fica e será dividido</text></svg>
```

Aposentar o alerta parecia economizar R\$ 900 e economizaria R\$ 150. O resto é aluguel de máquina e salário de quem opera, que continuam lá. Aroldo cortaria a geada e, no mês seguinte, veria as outras três ficarem "mais caras". Se repetisse o critério, cortaria a próxima. Uma pergunta evita a espiral: **que conta deixa de chegar no mês seguinte?**

A primeira passada diz que os R\$ 3.000 da feira "deixam de ser gastos". Com rateio, a frase precisa de conferência. É um detalhe que muda o tamanho do dinheiro disponível para consertar as sementes.

## Desligar para ver quem reclama parece eficiente
A última previsão tem fama de esperteza: tire do ar e espere o grito. Quem propõe imagina que a reclamação chegará rápido, à pessoa certa e com o motivo.

As três suposições falham juntas no caso da geada. Desligado em janeiro, o silêncio dura até maio. Em junho, quem sentir falta pode achar que não vai gear. O dano chega antes do grito. E quem mais perde pode ser quem menos sabe a quem reclamar. O teste do silêncio só é honesto com três condições juntas: a janela cobre o ciclo de uso, a volta leva minutos, e ninguém se machuca enquanto isso.

## O que já está no ar sai na frente
Há uma última previsão a corrigir, e ela é sobre a própria sala. A maioria espera que, com os mesmos fatos, um grupo escolha o mesmo. A psicologia encontrou um desvio: a opção apresentada como **a que já vale** recebe mais votos do que receberia se fosse apresentada como mais uma. Chama-se viés do status quo.

O experimento original é de Samuelson e Zeckhauser, de 1988. Em 2021, Xiao, Lam, Piara e Feldman o repetiram com 311 e 316 pessoas dos Estados Unidos, recrutadas na internet, com o plano registrado antes. O efeito apareceu em três das quatro situações. Uma delas é parente da nossa: dividir um orçamento entre programas. Na escolha da cor de um carro, ele não se confirmou [@xiao2021]. São decisões imaginadas, sem consequência para quem respondeu, e o efeito em uma reunião de verdade pode ser maior ou menor.

A revisão tem como se defender. Em vez de perguntar "devemos aposentar o preço da feira?", que põe o peso da prova na mudança, faça a pergunta neutra: "se ele **não** existisse, gastaríamos R\$ 3.000 por mês para criá-lo hoje?". Se a sala responde não às duas, encontrou o viés trabalhando. Faça as duas a sério, porque a segunda também engana: ela esquece o custo de saída de quem já depende do produto.

# rodar
## Quanto vale o aviso da geada, em dinheiro
A noite de Jandira convenceu a sala. Uma boa história convence também quando está errada, então vale refazer o argumento com números. Existe um modelo antigo e simples para isso, chamado de **custo e perda**, muito usado para avaliar previsões do tempo [@matte2017, p. 2969].

Uma produtora pode **proteger** a lavoura, gastando $C$, ou não proteger. Se gear sem proteção, ela perde $L$. A chance de uma noite de geada forte na temporada é $p$. Para dar uma ordem de grandeza real a $C$ e $L$, use valores do Paraná divulgados em 2021: implantar um hectare de café custava em torno de R\$ 18 mil, e enterrar e desenterrar as mudas novas para protegê-las, cerca de R\$ 1,6 mil [@geada2021]. O valor de $p$, 20%, é inventado.

**Sem alerta**, ela escolhe entre duas atitudes fixas:

- nunca proteger, com perda média de $pL = 0{,}2 \times 18 = 3{,}6$ mil por hectare;
- sempre proteger, ao custo de $C = 1{,}6$ mil.

A melhor é proteger sempre, por 1,6 mil.

**Com alerta**, ela protege quando ele toca. Suponha que ele acerte 90% das geadas ($H = 0{,}9$) e toque à toa em 15% das temporadas sem geada forte ($F = 0{,}15$). O custo médio passa a ser

$$ p\,[H C + (1-H) L] + (1-p)\,F\,C = 0{,}2\,(1{,}44 + 1{,}8) + 0{,}8 \times 0{,}24 = 0{,}84 $$

O alerta vale a diferença: $1{,}6 - 0{,}84 = 0{,}76$ mil reais por hectare, por temporada. Ele custa R\$ 900 por mês, ou R\$ 10,8 mil por ano. Se o grupo que o usa cultiva mais de $10{,}8/0{,}76 \approx 14$ hectares, o alerta se paga. A pergunta "quantos grupos usam?" virou "quantos **hectares** dependem da decisão?", e essa segunda pergunta tem resposta em uma ligação.

```svg alt="Curva que sobe depressa até um pico em cerca de 9 por cento de chance de geada, desce e chega a zero perto de 45 por cento" legenda="Siga a curva verde da esquerda para a direita. O alerta vale mais onde proteger e não proteger custam quase o mesmo. À direita, ele não muda a decisão e não vale nada. Modelo da aula."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><path d="M50 40V214H388" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M50.0 214.0L52.1 214.0L54.1 214.0L56.2 214.0L58.2 206.5L60.3 197.1L62.4 187.8L64.4 178.4L66.5 169.0L68.6 159.6L70.6 150.2L72.7 140.9L74.8 131.5L76.8 122.1L78.9 112.7L80.9 103.4L83.0 94.0L85.1 84.6L86.7 77.3L87.1 77.8L89.2 79.6L91.2 81.5L93.3 83.4L95.4 85.2L97.4 87.1L99.5 89.0L101.6 90.9L103.6 92.8L105.7 94.6L107.8 96.5L109.8 98.4L111.9 100.2L113.9 102.1L116.0 104.0L118.1 105.9L120.1 107.7L122.2 109.6L124.2 111.5L126.3 113.4L128.4 115.2L130.4 117.1L132.5 119.0L134.6 120.9L136.6 122.7L138.7 124.6L140.8 126.5L142.8 128.4L144.9 130.2L146.9 132.1L149.0 134.0L151.1 135.9L153.1 137.8L155.2 139.6L157.2 141.5L159.3 143.4L161.4 145.2L163.4 147.1L165.5 149.0L167.6 150.9L169.6 152.7L171.7 154.6L173.8 156.5L175.8 158.4L177.9 160.2L179.9 162.1L182.0 164.0L184.1 165.9L186.1 167.8L188.2 169.6L190.2 171.5L192.3 173.4L194.4 175.2L196.4 177.1L198.5 179.0L200.6 180.9L202.6 182.7L204.7 184.6L206.8 186.5L208.8 188.4L210.9 190.2L212.9 192.1L215.0 194.0L217.1 195.9L219.1 197.7L221.2 199.6L223.2 201.5L225.3 203.4L227.4 205.2L229.4 207.1L231.5 209.0L233.6 210.9L235.6 212.7L237.7 214.0L239.8 214.0L241.8 214.0L243.9 214.0L245.9 214.0L248.0 214.0L250.1 214.0L252.1 214.0L254.2 214.0L256.2 214.0L258.3 214.0L260.4 214.0L262.4 214.0L264.5 214.0L266.6 214.0L268.6 214.0L270.7 214.0L272.8 214.0L274.8 214.0L276.9 214.0L278.9 214.0L281.0 214.0L283.1 214.0L285.1 214.0L287.2 214.0L289.2 214.0L291.3 214.0L293.4 214.0L295.4 214.0L297.5 214.0L299.6 214.0L301.6 214.0L303.7 214.0L305.8 214.0L307.8 214.0L309.9 214.0L311.9 214.0L314.0 214.0L316.1 214.0L318.1 214.0L320.2 214.0L322.2 214.0L324.3 214.0L326.4 214.0L328.4 214.0L330.5 214.0L332.6 214.0L334.6 214.0L336.7 214.0L338.7 214.0L340.8 214.0L342.9 214.0L344.9 214.0L347.0 214.0L349.1 214.0L351.1 214.0L353.2 214.0L355.2 214.0L357.3 214.0L359.4 214.0L361.4 214.0L363.5 214.0L365.6 214.0L367.6 214.0L369.7 214.0L371.8 214.0L373.8 214.0L375.9 214.0L377.9 214.0L380.0 214.0" fill="none" stroke="#34d399" stroke-width="4" stroke-linejoin="round"/><path d="M86.7 77.3V214" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><circle cx="86.7" cy="77.3" r="7" fill="#0f1419" stroke="#facc15" stroke-width="3"/><text x="100.66666666666666" y="73.33333333333331" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">maior valor: 9% de chance</text><circle cx="132.5" cy="119.0" r="7" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="146.5" y="121.0" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">caso da aula: 20%</text><text x="388" y="168" font-size="15" fill="#e6edf3" text-anchor="end">o melhor aqui é</text><text x="388" y="188" font-size="15" fill="#e6edf3" text-anchor="end">proteger sempre</text><text x="14" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">valor do alerta, por hectare</text><text x="219" y="262" font-size="15" fill="#e6edf3" text-anchor="middle">chance de geada forte na temporada</text><text x="50.0" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">0%</text><text x="132.5" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">20%</text><text x="215.0" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">40%</text><text x="297.5" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">60%</text><text x="380.0" y="236" font-size="15" fill="#a9b7c6" text-anchor="middle">80%</text></svg>
```

## O que essa conta ensina sobre qualquer produto de dados
O desenho mostra uma forma que se repete. O valor do aviso é pequeno quando a geada é muito rara, porque quase ninguém protegeria. Cresce até um pico. Depois cai a zero quando gear é quase certo, porque aí o melhor é proteger sempre, com aviso ou sem ele. **Uma informação vale mais onde a pessoa está em dúvida.** O pico fica em $p = C/L$, o ponto em que proteger e não proteger custam o mesmo.

::: teorema Uma informação que se pode ignorar nunca vale menos que zero
Seja $V_0$ o menor custo médio de quem decide sem a informação e $V_1$ o menor custo médio de quem decide com ela. Se a pessoa pode ignorá-la sem custo, então $V_0 - V_1 \ge 0$. A diferença é zero quando a melhor decisão é a mesma para todo valor que a informação possa ter.
:::

::: demonstracao
Com a informação, a pessoa escolhe uma regra que liga cada valor recebido a uma ação. Entre as regras possíveis estão as constantes, que fazem sempre a mesma coisa. Essas são exatamente as escolhas disponíveis sem a informação. Logo, o mínimo $V_1$ é tomado sobre um conjunto que contém o conjunto de $V_0$, e um mínimo sobre um conjunto maior não pode ser maior: $V_1 \le V_0$. Se uma mesma ação é a melhor para todo valor recebido, a regra constante que a repete já atinge o mínimo, e $V_1 = V_0$.
:::

A segunda frase do teorema é um roteiro de entrevista. Pergunte a quem usa a tabela: "conte a última vez em que ela fez você agir diferente". Quem não encontra nenhuma pode estar lendo por hábito. É motivo para continuar a conversa, e não para desligar: talvez a pessoa use a tabela para confirmar que **não** precisa agir, e essa confirmação também muda decisões.

A primeira frase tem uma condição que costuma falhar fora do papel: ignorar sem custo. Um painel errado, em que o chefe acredita, não pode ser ignorado por quem trabalha para ele. Por isso um produto de dados ruim pode ter valor **negativo**, e a linha das sementes, com 10% de falhas, merece a pergunta.

::: limite O que o modelo deixa de fora
Ele supõe uma decisão de sim ou não, uma geada por temporada e uma pessoa que aceita qualquer risco pela média. Matte e colegas criticam esse último ponto: quem pode perder tudo prefere pagar para não correr o risco, e o modelo comum ignora isso [@matte2017, p. 2967 e 2969]. Para uma família com um hectare, o alerta vale mais do que os R\$ 760. O modelo também não vê que proteger exige gente disponível às seis da tarde.
:::

## A qualidade entra pela mesma porta
A revisão olha para uso, confiança, custo e substituto, e parece somar quatro coisas diferentes. O modelo mostra que **confiança** e **valor** são ligados. Mude o acerto e o alarme falso do alerta e refaça a conta, com $p = 20\%$ e um grupo de 20 hectares.

| Acerto | Alarme falso | Valor por hectare | Valor para 20 hectares | Paga os R\$ 10,8 mil? |
|---|---|---|---|---|
| 100% | 0% | R\$ 1.280 | R\$ 25.600 | sim |
| 90% | 15% | R\$ 760 | R\$ 15.200 | sim |
| 90% | 50% | R\$ 312 | R\$ 6.240 | não |
| 60% | 15% | zero | zero | não |

A última linha surpreende. Um alerta que perde quatro de cada dez geadas vale **zero** para quem pode proteger sempre, mesmo acertando a maioria. Confiar nele sairia mais caro do que ignorá-lo. Então a decisão "mudar" tem dois significados possíveis: levantar o acerto, que devolve o valor, ou reduzir o custo, que só ajuda se o valor existir.

E a tabela explica por que a meta precisa ser combinada com quem usa. A distância entre 90% e 60% de acerto é a distância entre pagar com folga e não servir para nada. Em outro produto, com outra perda, 60% pode ser excelente. A régua vem da decisão, e quem a conhece é Jandira.

## A decisão sobre as sementes tem um relógio
"Consertar antes de criar coluna nova" é uma ordem de trabalho. Falta saber até quando insistir. Faça uma conta com números inventados.

O estoque de sementes falha em 10% dos dias. Considere 250 dias úteis por ano: são 25 dias ruins. Se cada dia ruim custa em média R\$ 400, somando telefonemas e viagem perdida, a falha custa R\$ 10 mil por ano. A meta de 95% permitiria 12,5 dias ruins, com custo de R\$ 5 mil. O conserto que leva de 90% a 95% vale, portanto, R\$ 5 mil por ano para quem usa.

Se ele custa R\$ 6 mil, recupera-se em pouco mais de um ano. Se custa R\$ 30 mil, em seis, e a cooperativa deveria perguntar se existe um jeito mais modesto: avisar no começo do dia que a tabela falhou. Um aviso honesto pode tirar boa parte do custo de cada falha sem tirar nenhuma falha. A sala discutia **consertar ou não**, e apareceu uma terceira saída, a de tornar o erro barato.

## Quanto vale esperar mais três meses
A primeira passada oferece a Marlene a opção de adiar a saída por um trimestre, ao preço de R\$ 9.000. Parece uma questão de temperamento: prudência contra pressa. A mesma conta do alerta serve aqui, porque esperar é **comprar informação**.

Chame de $q$ a chance de existir um uso importante que ninguém conhece, de $d$ a chance de esse uso aparecer durante a espera e de $D$ o dano de desligar sem saber dele. Esperar evita, em média, $q\,d\,D$. Compensa quando

$$ q\,d\,D > 9{.}000 \quad\Longleftrightarrow\quad D > \frac{9{.}000}{q\,d} $$

Suponha que Marlene dê 10% de chance a um uso escondido e que três meses o revelem em 80% das vezes. O dano precisa passar de $9{.}000/0{,}08 = 112{.}500$ reais para a espera valer. Para o preço da feira, nada perto disso está em jogo, e esperar seria caro. Para um dado usado em decisões de saúde, R\$ 112 mil é pouco, e a espera sai barata.

A fórmula mostra ainda uma terceira saída, melhor que as duas. O que torna $D$ grande é não poder voltar atrás. Se o acesso puder ser religado em dez minutos, o dano de um engano encolhe para uma manhã ruim, e a espera deixa de ser necessária. **Capacidade de voltar substitui certeza.** Gastar R\$ 2 mil para tornar o desligamento reversível costuma render mais do que gastar R\$ 9 mil para adiá-lo. Repare também em $d$: se a espera não cobre a próxima ocasião de uso, $d$ é quase zero, e os três meses não compram nada.

## Rodar os dois juntos tem preço, e a duração não é um palpite
A última conta é a da passagem. Durante a troca do preço da feira pelo boletim, os dois existem ao mesmo tempo. Cada mês de sobreposição custa R\$ 3.000. Quanto tempo é suficiente?

A resposta usual é um número redondo, como 90 dias. O raciocínio melhor procura **quantas ocasiões de uso** a sobreposição precisa conter. A feira do porto muda o preço toda sexta. Em 90 dias há 12 ou 13 sextas, e duas ou três já revelariam que o boletim de segunda chega cedo demais. Já uma tabela usada no fechamento anual tem **uma** ocasião por ano. Noventa dias de sobreposição em maio, para ela, têm o mesmo efeito de nenhum.

A regra da aula: a sobreposição dura até que cada tipo de uso tenha acontecido pelo menos duas vezes com o substituto, sem voltar ao antigo. A primeira vez revela o que falta. A segunda mostra se foi corrigido. Para usos anuais, isso é caro demais, e vale ensaiar: refaça com o substituto o fechamento do ano passado e compare os números.

# linhas
## A folha de revisão, campo por campo
A folha da cooperativa tem uma linha por tabela, com quatro informações. É um ótimo começo para quatro produtos. Quando eles são vinte, e a sala muda de um trimestre para outro, faltam campos. O modelo abaixo foi feito para a aula e está preenchido para as sementes.

| Campo | Estoque de sementes | O que ele evita |
|---|---|---|
| Decisão que o produto apoia | Quanto comprar antes do plantio | Produto sem propósito conhecido |
| Quem decide com ele | 7 grupos; o maior planta 60 hectares | Contar leituras sem conhecer quem lê |
| Período observado | Um ano, de agosto a julho | O mês que mede a estação |
| Confiança medida | 90% dos dias; a meta é 95% | Discutir impressões |
| Custo que sumiria | R\$ 600 por mês | Economia que não chega ao caixa |
| Se acabar amanhã | Ligar para o armazém; um dia de atraso | Substituto imaginado |
| Dados pessoais | Nome e telefone de quem retirou | Surpresa com a lei |
| Dúvida aberta | As falhas caem em dia de plantio? | Certeza falsa |
| Decisão, nome e data | Mudar; Chico; 30 de abril | Reunião sem saída |
| Mudaria se | O armazém publicar o próprio estoque | Decisão eterna |

Duas linhas merecem defesa. "Se acabar amanhã" pede a **ação** que a pessoa tomaria, e não um sim ou não. "Existe substituto?" recebe um sim distraído. "O que você faria na terça?" revela que o substituto exige um carro. E "dúvida aberta" é permissão para não saber. Uma folha em que nenhuma linha tem dúvida foi preenchida por alguém com medo da reunião.

## Que provas aceitar, da mais fraca à mais forte
A folha pede fatos, e fatos têm força diferente. Quando duas provas discordam, a sala precisa de uma ordem combinada antes. Esta é a da aula, com o motivo de cada degrau.

1. **"Acho que alguém usa."** É uma pista. Vale uma ligação, e não uma decisão.
2. **Contagem de leituras.** Prova que houve acesso, e não que houve uso.
3. **Uma pessoa diz que usa.** Prova interesse. Pode ser gentileza ou medo do corte.
4. **Uma pessoa conta a última decisão que tomou com o produto.** Tem data, ação e consequência, e pode ser conferida.
5. **O produto faltou, e se sabe o que aconteceu.** É a mais forte, e às vezes já existe: procure o dia em que a tabela falhou.

O quinto degrau é um presente que as falhas deixam. O estoque de sementes ficou fora do ar em 25 dias do ano. Em cada um deles, alguém fez alguma coisa: ligou, adiou, adivinhou. Chico tem a lista das datas, e os sete grupos têm a memória. Cruzar as duas responde "o que acontece se acabar?" sem desligar nada.

## Uma leitura não é uma pessoa
O número mais fácil de obter é o de leituras, e ele mistura coisas muito diferentes. Antes de somar, separe.

| Quem leu | O que significa | Como tratar na revisão |
|---|---|---|
| Uma pessoa, com uma pergunta | Uso direto | Converse com ela |
| Um painel aberto o dia todo | Pode não ter ninguém olhando | Conte quem abre, e não quantas vezes atualiza |
| Outra tabela | Uso escondido adiante | Siga o caminho até alguém que decide |
| Uma cópia automática | Segurança ou esquecimento | Pergunte quem usa a cópia |
| O próprio time, testando | Manutenção | Retire da conta |

A terceira linha é a perigosa. Uma tabela com **um** leitor pode sustentar quarenta relatórios, porque o leitor é outro programa. Em um texto de 2016 sobre o catálogo interno de dados do Google, Alon Halevy e colegas contam que pensaram em ignorar os conjuntos temporários, apagados em poucos dias. Desistiram, em parte porque alguns desses conjuntos ligavam uns aos outros os que duravam, e sem eles a história de onde veio cada dado se perdia [@halevy2016, p. 3 do PDF]. O mesmo texto dá uma ideia da escala: mais de 5% dos conjuntos do catálogo, cerca de um bilhão, eram apagados por dia [@halevy2016, p. 3 do PDF].

Descobrir esse caminho é trabalho do catálogo e da linhagem, em [aula:catalogo]. Para a revisão, fica a pergunta: **qual é a última pessoa desta corrente, e o que ela decide?**

## "Mudar" são pelo menos cinco decisões
A primeira passada oferece três destinos. Na prática, "mudar" esconde escolhas que custam e doem de formas distintas, e escrever só "mudar" na ata adia a discussão. Os órgãos de estatística, que revisam seus produtos em público, têm um vocabulário mais fino. Ao anunciar mudanças em 2026, o escritório nacional do Reino Unido falou em **parar**, **pausar** e **reduzir** publicações, e em deixar de liderar pesquisas que outras organizações podem fazer [@ons2026].

| Verbo | Quando serve | Quem precisa saber |
|---|---|---|
| Consertar | Uso alto, meta não cumprida, causa conhecida | Quem usa, com data |
| Reduzir | Parte das colunas ou da frequência não muda decisão nenhuma | Quem usa a parte que sai |
| Juntar | Dois produtos respondem à mesma pergunta | Quem confiava na diferença entre eles |
| Passar adiante | Outra equipe está mais perto da decisão | Quem recebe, antes de receber |
| Pausar | O uso é de estação ou falta gente agora | Todos, com data de volta |

"Pausar" é tentador e traiçoeiro. Sem data de volta, é uma aposentadoria que ninguém teve coragem de anunciar, e quem usa fica sem o produto e sem o substituto.

## A hora de revisão, minuto a minuto
Uma hora para quatro tabelas é um luxo. Para doze, só funciona se a reunião começar antes. A distribuição é sugestão da aula.

1. **Na semana anterior.** A folha circula preenchida. Quem usa cada produto confirma a linha "se acabar amanhã" com as próprias palavras.
2. **0 a 5 minutos.** Leia em voz alta as decisões da vez passada e o que aconteceu com cada uma. É o único momento que cria memória.
3. **5 a 10.** Separe o que é tranquilo: uso conhecido, meta cumprida, sem dúvida aberta. Aprove em bloco. Qualquer pessoa pode retirar um item do bloco sem se justificar.
4. **10 a 45.** Discuta só os itens com conflito, começando pelo de maior dano possível, e não pelo mais caro.
5. **45 a 55.** Escreva cada decisão com verbo, nome, data e condição de mudança. Leia para a sala.
6. **55 a 60.** Pergunte quem deveria ter estado aqui e não estava.

A ordem do quarto passo é a defesa contra o corte por custo. Aroldo começou pela soma, e a primeira conta que a sala vê vira a régua de todas as outras. Se Jandira tivesse falado antes, a mesma soma teria parecido pequena.

## A ata que alguém consegue usar em três meses
A reunião da primeira passada terminou com quatro decisões, cada uma com um nome e uma data. Escritas assim, elas se defendem sozinhas na próxima revisão.

::: exemplo Ata da revisão de janeiro de 2027 (fictícia)
**Previsão da safra: manter.** Marlene, até abril. Decisão que apoia: quanto plantar. Mudaria se o serviço estadual publicasse previsão por município.

**Preço da feira: aposentar.** Chico, em 15 de abril. Falta resolver a sexta-feira da feira do porto. Mudaria se o boletim atrasasse durante a troca.

**Alerta de geada: manter.** Jandira confirma em outubro, depois do frio. Dúvida aberta: quantos hectares o grupo cultiva? Mudaria se houvesse outro aviso com acerto parecido.

**Estoque de sementes: consertar.** Chico, em 30 de abril. Meta: 95% dos dias. Até lá, a tabela avisa às sete da manhã quando falhar. Mudaria se a causa das falhas estivesse no armazém.

**Não decidimos:** se os preços antigos da feira serão guardados. Aroldo consulta a área jurídica até 15 de fevereiro.

**Quem não estava e deveria estar:** a feira do porto.
:::

As duas últimas partes são as que mais faltam em atas de verdade. "Não decidimos" impede que o silêncio vire regra. E a ausência anotada vira convite para a próxima vez.

## Aposentar em seis estágios, cada um com volta
Um anúncio e um dia de desligamento são as duas pontas de um caminho. No meio, há estágios que podem ser desfeitos, e cada um produz informação para o seguinte.

```svg alt="Seis degraus: avisar, congelar, sobrepor, encerrar a promessa, fechar o acesso e dar destino ao registro. Uma seta mostra que os cinco primeiros têm volta" legenda="Desça os degraus. Os cinco tracejados podem ser desfeitos. O último, de borda cheia, não pode: por isso vem depois de todos."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><rect x="14" y="12" width="212" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="6 4"/><text x="28" y="34" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">1. avisar</text><path d="M20 46V54" stroke="#a9b7c6" stroke-width="2.5"/><rect x="28" y="54" width="212" height="34" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="6 4"/><text x="42" y="76" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">2. congelar</text><path d="M34 88V96" stroke="#a9b7c6" stroke-width="2.5"/><rect x="42" y="96" width="212" height="34" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="6 4"/><text x="56" y="118" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">3. sobrepor</text><path d="M48 130V138" stroke="#a9b7c6" stroke-width="2.5"/><rect x="56" y="138" width="212" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><text x="70" y="160" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">4. encerrar a promessa</text><path d="M62 172V180" stroke="#a9b7c6" stroke-width="2.5"/><rect x="70" y="180" width="212" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 4"/><text x="84" y="202" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">5. fechar o acesso</text><path d="M76 214V222" stroke="#a9b7c6" stroke-width="2.5"/><rect x="84" y="222" width="212" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="98" y="244" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">6. dar destino</text><path d="M330 212V30" stroke="#34d399" stroke-width="3" fill="none"/><path d="M330 22l-7 12h14z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M330 212V34"/></circle><text x="342" y="112" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">dá para</text><text x="342" y="132" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">voltar</text><text x="306" y="245" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">sem volta</text></svg>
```

1. **Avisar.** Diga o que sai, quando, por quê, o que usar no lugar e com quem falar. A data é firme o bastante para planejar e pode mudar por um motivo escrito.
2. **Congelar.** Ninguém novo começa a usar. Nenhuma coluna nova. É aqui que se descobre quem ainda pedia acesso.
3. **Sobrepor.** O antigo e o substituto rodam juntos, e a diferença entre eles é medida e explicada.
4. **Encerrar a promessa.** O produto continua no ar, com um aviso na primeira linha: "sem garantia desde 1º de março".
5. **Fechar o acesso.** Com volta em minutos, por um período que contenha a próxima ocasião de uso.
6. **Dar destino ao registro.** Guardar, entregar ou apagar, conforme a regra. Só este estágio não tem volta.

Uma proposta acadêmica cobre o que falta nos planos internos. Alexandra Luccioni e colegas estudaram a aposentadoria de conjuntos de dados de aprendizado de máquina e propuseram um relatório com seis partes: motivos, plano de execução e de redução de danos, **mecanismo de contestação**, prazo, regras para depois da aposentadoria e verificação nas publicações [@luccioni2022]. A terceira é a que quase ninguém escreve. Quem discorda da decisão precisa de um endereço, de um prazo e de uma resposta. Sem isso, a única forma de contestar é continuar usando em segredo.

## O aviso que respeita quem vai perder algo
O aviso é a peça mais lida de todo o processo. Este é um modelo, com o caso da aula.

::: exemplo Aviso de aposentadoria do preço da feira (fictício)
**O que muda.** O preço da feira sai em 15 de abril de 2027.

**Por quê.** Custa R\$ 3.000 por mês, e o boletim semanal traz a mesma informação para quem decide na segunda-feira. Sabemos que quem decide na sexta fica pior.

**O que usar.** O boletim. Até 1º de março, ele passa a sair também na quinta.

**O que não será igual.** O boletim não tem o preço por barraca. Se você usa esse detalhe, responda a este aviso.

**Até quando dá para contestar.** 28 de fevereiro. Marlene responde em cinco dias úteis, com o motivo.

**O que acontece com os preços antigos.** Ficam guardados e podem ser pedidos. Nomes e telefones são apagados conforme a regra combinada com a área jurídica.
:::

A quarta linha decide a reputação da cooperativa. Todo substituto perde alguma coisa. Quem lê "traz a mesma informação" e descobre sozinho a diferença deixa de acreditar no próximo aviso.

## O registro segue outra lei
Desligar um produto não autoriza apagar os dados, e guardar tudo também pode ser irregular. Duas leis brasileiras puxam em direções diferentes.

A **Lei Geral de Proteção de Dados** diz, no artigo 15, que o tratamento termina, entre outros casos, quando a finalidade foi alcançada ou os dados deixaram de ser necessários. O artigo 16 manda eliminá-los depois disso, no âmbito e nos limites técnicos das atividades, e autoriza a conservação em quatro situações: obrigação legal ou regulatória, estudo por órgão de pesquisa, transferência a terceiro dentro das regras da lei e uso exclusivo do controlador com os dados anonimizados [@lgpd]. Aposentar um produto é um bom gatilho para perguntar se a finalidade acabou. A resposta pode ser não: os mesmos dados podem servir a outro produto que continua.

A **Lei de Arquivos**, de 1991, vale para os órgãos públicos. Ela separa documentos correntes, intermediários e permanentes, e os permanentes devem ser preservados em definitivo. A eliminação de documentos de instituição pública depende de autorização da instituição arquivística pública da sua esfera, pelo artigo 9º [@lei8159]. Uma prefeitura que "limpa" tabelas antigas por conta própria pode estar destruindo documento público.

As tabelas que dizem quanto tempo guardar cada tipo de documento são um ofício em si. Em tese na Universidade Federal de Minas Gerais, a autora comparou as do Rio de Janeiro e de Minas Gerais. Concluiu que organizar pelo **tipo do documento** torna a avaliação mais próxima da objetividade do que organizar pelo **assunto**, que tende a virar miscelânea [@nascimento2022, resumo]. A lição atravessa para dados: "tabela de vendas" é assunto; "registro de venda com nome de cliente" é tipo, e só o tipo permite dizer quanto tempo fica.

Este texto não é parecer jurídico. A decisão de apagar ou guardar passa pela área jurídica e pela pessoa encarregada de dados.

# quebre
## O Brasil trocou a sua medida de desemprego, e o substituto dava outro número
Um dos melhores casos públicos de aposentadoria de um produto de dados é brasileiro. A Pesquisa Mensal de Emprego media o mercado de trabalho em seis regiões metropolitanas. Em outubro de 2015, o IBGE comunicou que a última coleta seria em fevereiro de 2016, com divulgação em março. O lugar dela ficaria com a PNAD Contínua, que cobre o país inteiro [@gazeta2015].

Três escolhas merecem estudo. O substituto já rodava desde o início de 2012, e os dois existiram juntos por cerca de quatro anos. A data mudou mais de uma vez: o fim previsto para 2014 foi adiado depois que uma greve atrasou a coleta da pesquisa nova. E o motivo declarado para o último adiamento foi evitar um **buraco** na informação sobre emprego e renda [@gazeta2015]. O prazo cedeu à continuidade.

A sobreposição serviu para o que deveria servir: mostrou que o substituto não era igual. Quando saíram os primeiros resultados, em janeiro de 2014, a taxa de desocupação da pesquisa nova ficava sempre mais de 1,5 ponto percentual acima da antiga [@corseuil2014, p. 2-3 do PDF]. A explicação natural era a cobertura. As capitais teriam economia mais forte, e o resto do país puxaria a taxa para cima.

Carlos Henrique Corseuil e Lauro Ramos, do Ipea, testaram essa explicação e a **descartaram**. Usaram outra pesquisa do próprio IBGE, a PNAD de 2012, para comparar as mesmas regiões, com a mesma idade e a mesma definição de trabalho. A diferença continuou, e variava muito de um lugar para outro.

```svg alt="Taxa de desocupação em seis regiões por duas pesquisas. São Paulo 6,5 e 6,6; Porto Alegre 3,6 e 5,2; Rio de Janeiro 4,4 e 6,2; Belo Horizonte 4,0 e 6,6; Recife 5,7 e 12,5; Salvador 6,2 e 12,6" legenda="Taxa de desocupação, em %, em setembro de 2012, nas mesmas regiões e com a mesma definição. Em São Paulo as barras empatam. Em Recife e Salvador, uma é o dobro da outra. Dados de Corseuil e Ramos."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="14" y="10" width="15" height="15" rx="3" fill="#6aaeff"/><text x="36" y="23" font-size="15" fill="#a9b7c6" text-anchor="start">pesquisa mensal</text><rect x="190" y="10" width="15" height="15" rx="3" fill="#facc15"/><text x="212" y="23" font-size="15" fill="#a9b7c6" text-anchor="start">PNAD de 2012</text><text x="14" y="59" font-size="15" fill="#e6edf3" text-anchor="start">São Paulo</text><rect x="130" y="38" width="104.16" height="13" rx="2" fill="#6aaeff"/><rect x="130" y="53" width="105.28" height="13" rx="2" fill="#facc15"/><text x="241.28" y="60" font-size="15" fill="#e6edf3" text-anchor="start">6,5 | 6,6</text><text x="14" y="97" font-size="15" fill="#e6edf3" text-anchor="start">Porto Alegre</text><rect x="130" y="76" width="57.28" height="13" rx="2" fill="#6aaeff"/><rect x="130" y="91" width="83.2" height="13" rx="2" fill="#facc15"/><text x="219.2" y="98" font-size="15" fill="#e6edf3" text-anchor="start">3,6 | 5,2</text><text x="14" y="135" font-size="15" fill="#e6edf3" text-anchor="start">Rio de Janeiro</text><rect x="130" y="114" width="70.72" height="13" rx="2" fill="#6aaeff"/><rect x="130" y="129" width="99.52" height="13" rx="2" fill="#facc15"/><text x="235.51999999999998" y="136" font-size="15" fill="#e6edf3" text-anchor="start">4,4 | 6,2</text><text x="14" y="173" font-size="15" fill="#e6edf3" text-anchor="start">Belo Horizonte</text><rect x="130" y="152" width="63.52" height="13" rx="2" fill="#6aaeff"/><rect x="130" y="167" width="106.08" height="13" rx="2" fill="#facc15"/><text x="242.07999999999998" y="174" font-size="15" fill="#e6edf3" text-anchor="start">4,0 | 6,6</text><text x="14" y="211" font-size="15" fill="#e6edf3" text-anchor="start">Recife</text><rect x="130" y="190" width="91.2" height="13" rx="2" fill="#6aaeff"/><rect x="130" y="205" width="200.16" height="13" rx="2" fill="#facc15"/><text x="336.15999999999997" y="212" font-size="15" fill="#e6edf3" text-anchor="start">5,7 | 12,5</text><text x="14" y="249" font-size="15" fill="#e6edf3" text-anchor="start">Salvador</text><rect x="130" y="228" width="99.52" height="13" rx="2" fill="#6aaeff"/><rect x="130" y="243" width="201.92" height="13" rx="2" fill="#facc15"/><text x="337.91999999999996" y="250" font-size="15" fill="#e6edf3" text-anchor="start">6,2 | 12,6</text></svg>
```

Em São Paulo, 6,5% e 6,6%: praticamente o mesmo número. Em Salvador, 6,2% e 12,6%: o dobro [@corseuil2014, p. 5 do PDF]. Testaram depois a composição da amostra, que explicou pouco. Sobrou, por eliminação, a forma de perguntar: ordem das questões, palavras, orientação a quem entrevista. Os autores a apresentam como tema para investigar, sem tê-la testado [@corseuil2014, p. 6 do PDF].

O que uma cooperativa leva disso?

- **"Traz a mesma informação" é uma afirmação para testar.** Dois produtos com o mesmo nome e a mesma definição escrita podiam divergir pela metade.
- **A média esconde onde o substituto falha.** Quem comparasse só São Paulo aprovaria a troca sem ressalva. A comparação precisa ser feita por grupo de quem usa.
- **Diferença não diz qual está certo.** A pesquisa nova podia ser melhor. O problema de quem usa é outro: a série histórica quebra, e uma alta de 6% para 12% pode ser só a troca da régua.

::: limite O que não sabemos
A nota do Ipea comparou a pesquisa antiga com a PNAD anual naquelas seis regiões, porque os microdados da pesquisa nova ainda não estavam disponíveis. Ela é de 2014, anterior ao encerramento. Não encontramos nesta busca uma avaliação de como as pessoas que usavam a pesquisa antiga passaram pela troca.
:::

## Um banco de dados aposentado sem substituto voltou por outra porta
Em maio de 2025, a agência americana do clima e dos oceanos aposentou o produto que somava, desde 1980, os desastres com prejuízo de pelo menos um bilhão de dólares. A justificativa citou prioridades em evolução, exigências legais e mudanças de pessoal [@fox2025]. Compare com o aviso da parte anterior: faltam o substituto, o que se perde e a quem recorrer.

Quem usava apareceu depois. Uma rede de mais de cem cidades do rio Mississippi contou que havia pedido a continuidade do banco. Ela o usava para decidir onde gastar em prevenção. Seguradoras e resseguradoras também dependiam dele [@wwno2025]. Em outubro, uma organização sem fins lucrativos relançou o produto, com o mesmo método e com o cientista que o liderava na agência [@climatecentral2026; @fox2025].

O caso pode ser lido de duas maneiras, e um bom exercício é sustentar as duas. **Primeira leitura:** o encerramento foi um erro, e a volta rápida prova que havia demanda. **Segunda leitura:** o encerramento funcionou como teste, porque alguém que valorizava o produto passou a pagar por ele, e o dinheiro público pôde ir para outra coisa.

Os fatos não decidem sozinhos. Eles mostram o que a segunda leitura esconde. O produto voltou porque o cientista estava disponível e uma organização tinha recursos. Se fosse o alerta de geada, com um grupo de usuárias sem dinheiro para contratar ninguém, teria sumido. **A volta mede o poder de quem usa, além do valor do que se usa.** E a sala que decide deveria saber qual dos dois está medindo.

## Uma meta de cortar 10% antes de olhar cada produto
O escritório nacional de estatísticas do Reino Unido anunciou, em fevereiro de 2026, que pararia, pausaria ou reduziria várias publicações. Um relatório independente havia concluído que a organização se espalhara demais. O compromisso era diminuir em 10% o número de produtos em 2026, para concentrar gente nas estatísticas centrais, como produto interno bruto, preços e trabalho [@ons2026].

Uma meta de quantidade inverte a ordem da revisão. Primeiro se sabe quantos vão sair, depois se escolhe quais. Existe um argumento sério a favor: sem um número, cada produto encontra um defensor, e nada sai. Existe um argumento sério contra: a meta se cumpre mais depressa cortando dez publicações pequenas do que uma grande, e as pequenas costumam ser as que atendem quem não tem outra fonte.

O próprio anúncio traz a prova de que ouvir muda decisões. Depois do retorno de quem usa, a pesquisa anual de população foi **mantida**, com menos recursos [@ons2026]. É uma quarta opção, a de manter com um padrão menor, e só é honesta se o padrão menor estiver escrito.

Ouvir também tem defeito conhecido. Uma consulta anterior, sobre estatísticas de saúde, recebeu 373 respostas. Dessas, 165 falavam em nome de organizações, e 74 vinham de pessoas contando a própria experiência. O relatório avisa que respondeu quem quis, e que não se sabe quão representativas são as respostas [@saude2025]. Quem tem um departamento de análise responde a consultas. Quem usa uma tabela uma vez por ano, no celular, nem fica sabendo que houve uma.

## O que foi desligado continuou andando
Aposentar supõe que o produto para de ser usado. Luccioni e colegas acompanharam seis conjuntos de imagens muito usados em aprendizado de máquina que foram retirados do ar ou corrigidos, por problemas como violar a privacidade ou conter material ofensivo. Um deles, com rostos de pessoas famosas, foi removido pela empresa que o criou em 2019. Uma cópia apareceu em outro endereço **menos de dois meses** depois, e o conjunto continuou a circular e a ser citado [@luccioni2022].

Em três dos seis casos, a página original não trouxe explicação: os dados sumiram do site [@luccioni2022]. O silêncio ajudou o uso a continuar, porque quem baixou uma cópia não tinha como saber que havia um motivo para parar.

Dentro de uma empresa, a cópia tem nome conhecido: a planilha que alguém exportou "por garantia". Desligada a tabela, a planilha vira a fonte, parada na data da exportação, sem dono e sem conserto. Uma aposentadoria mal conduzida **piora** a qualidade da informação em circulação. Por isso o estágio de congelar vem antes do de fechar: ele é a chance de achar as cópias enquanto as pessoas ainda respondem às mensagens.

## Para largar um sistema, às vezes é preciso cuidar mais dele
A intuição diz que aposentar é ir soltando: menos suporte, menos conserto, menos gente. Mohammad Rezazade Mehrizi, Rodon Modol e Milad Zafar Nezhad acompanharam a retirada de sistemas em quatro empresas de software e viram o contrário em momentos importantes. Alguns dos mecanismos que mantêm um sistema vivo precisaram ser **reforçados por um tempo**, para evitar que ele morresse antes da hora e para permitir desligar o resto [@mehrizi2019].

Traduzido para a feira: nas últimas semanas, o preço da feira precisa ser **mais** confiável do que nunca. Se falhar, as pessoas correm para o boletim antes de ele estar pronto, ou fazem as suas planilhas. Chico tende a fazer o oposto e adiar os consertos, "porque vai sair mesmo". Reserve horas para isso no plano. É um dos poucos momentos em que gastar com o que vai acabar é boa gestão.

## Um alerta que mudou de dono sem mudar de nome
O Paraná tem um alerta de geada de verdade. Em 2025, ele entrou na 31ª edição e funcionou de maio a setembro. Nasceu para proteger cafezais recém-plantados. Hoje, segundo o instituto que o mantém, atende também aves, porcos, hortas e florestas plantadas, e até turismo, comércio e construção civil [@geada2025].

É o contrário da tabela que perde uso. O produto continuou igual no nome e trocou de público. Uma revisão que perguntasse somente "os cafeicultores ainda usam?" veria uma parte pequena: em 2021, 1.950 dos 35,2 mil hectares de café do estado tinham a idade que o alerta protege [@geada2021]. O uso que justifica o serviço pode ter migrado para quem ninguém pensou em consultar.

A ressalva é importante. As duas fontes são notícias do governo que mantém o serviço. Não encontramos nesta busca uma avaliação independente de quanto prejuízo o alerta evitou. Trinta e uma edições mostram persistência, e persistência não é prova de valor. A conta da parte anterior mostra o que seria preciso medir.

## O governo federal mandou revisar todas as suas normas miúdas
O Brasil fez, há pouco, uma revisão de catálogo em escala nacional, e ela tem mais a ver com tabelas do que parece. Em novembro de 2019, o Decreto nº 10.139 determinou a revisão de **todos** os atos normativos abaixo de decreto da administração federal: portarias, resoluções, instruções. Cada órgão deveria publicar a lista do que tinha, examinar por etapas e chegar a um resultado para cada ato. O texto prevê os destinos: revogar, reunir em um ato novo, apontar a necessidade de uma revisão mais funda ou concluir que o ato já estava em ordem [@decreto10139]. São os três verbos da aula, com um quarto para "ainda não sabemos".

O Tribunal de Contas da União acompanhou a execução. Encontrou pouca coordenação do centro do governo, prazos descumpridos e processos muito diferentes de um órgão para outro. Um número resume a desigualdade: cada pessoa designada tinha de examinar, por mês, de **0,4 a quase 40** atos, conforme o órgão [@tcu2022]. Quem examina quarenta normas por mês, junto com o resto do trabalho, está carimbando. O decreto foi revogado por outro, em 2024 [@decreto10139].

A lição para um catálogo de dados é aritmética. Antes de anunciar "vamos revisar as 600 tabelas até dezembro", divida. Com três pessoas e seis meses, são 33 por pessoa por mês. Se uma revisão honesta leva duas horas, contando a ligação para quem usa, são 67 horas mensais de cada uma. Ou o prazo muda, ou a lista encolhe, ou a revisão vira carimbo. O remédio que o decreto traz ajuda: uma **triagem** antes do exame, que separe em um dia o que claramente fica, o que claramente sai e o que merece as duas horas.

E data de validade automática, resolve? Muitos estados americanos criaram, desde os anos 1970, leis que extinguem um órgão ou uma regra em data certa, a menos que alguém os renove. Tanner Jones e Ryan Quandt contam que os estudos anteriores não encontraram ganho de eficiência, e que os órgãos parecem renovados pela mesma inércia que a data deveria vencer. O estudo deles, com outro método, encontra efeito positivo sobre a economia dos estados, de um tamanho que surpreende, quase 60% da renda por pessoa, e que com uma segunda técnica só se confirma em um estado, bem menor [@jones2025]. Um efeito desse tamanho pede desconfiança antes de aplauso. Para o seu catálogo, fica uma conclusão modesta: a data de validade obriga a conversa a acontecer. Ela não garante que a conversa seja boa.

## A revisão também vira teatro
::: debate Rever tudo a cada trimestre vale a pena?
**A favor.** Sem data marcada, ninguém revê nada, e o custo cresce em silêncio. A regularidade tira o drama: sair da lista deixa de ser um ataque a alguém.

**Contra.** A maioria dos produtos não muda em três meses. A sala aprende a aprovar em bloco, e a reunião passa a existir para provar que existe. O tempo de dez pessoas também é custo.

**Onde cada lado tem razão.** A frequência deveria seguir o que pode mudar. A posição da aula: uma data fixa por ano, no fim do ciclo do negócio, para olhar tudo; e revisões fora de hora quando um **gatilho** dispara, como meta perdida por dois meses, substituto novo, saída da pessoa responsável ou mudança de lei. O trimestre da cooperativa serve enquanto forem quatro tabelas.
:::

Há um sinal simples de teatro: conte quantas decisões das últimas quatro revisões foram diferentes de "manter". Se nenhuma foi, ou os produtos são excelentes, ou a sala não consegue dizer outra coisa.

O outro sinal aparece fora da sala. No dia em que todos descobrem que tabela sem leitura é aposentada, surgem leituras. Um programa passa a abrir a tabela toda madrugada, por garantia. Ninguém mentiu: cada área protegeu o que julga importante com a única alavanca que o critério ofereceu. O efeito é que a contagem deixa de informar justamente sobre os casos duvidosos. Critérios baseados na decisão apoiada são mais difíceis de enfeitar, porque pedem uma história com data, e a história pode ser conferida com outra pessoa.

## Quem fica de fora da sala
A decisão mais cuidadosa ainda é tomada por quem foi convidado. Três ausências se repetem.

- **Quem usa uma vez por ano.** No dia da revisão, está fazendo outra coisa e não se reconhece como "usuária".
- **Quem é descrito pelo dado.** As famílias que retiram sementes aparecem na tabela e não opinam sobre ela. Se o registro existe para lhes negar um pedido, aposentá-lo pode ser boa notícia.
- **Quem mantém.** Chico sabe que uma tabela consome duas madrugadas por mês. Isso raramente cabe na coluna de custo, e, quando ele fala, soa como queixa.

Há também um cuidado com quem criou o produto. Aposentar uma tabela é, para alguém, ver o trabalho de um ano sair da lista. Agradecer por escrito, dizendo o que ela permitiu decidir, custa uma frase. E ensina ao resto do time que propor uma aposentadoria não é acusar ninguém. Sem isso, as pessoas passam a esconder o que já não serve.

## "Melhor não mexer, vai que alguém reclama"
Quem já tentou suspender um remédio antigo de uma paciente conhece esta reunião. Kristen Anderson e colegas reuniram 21 estudos sobre o que impede profissionais de retirar medicamentos possivelmente inadequados. Uma das barreiras é a inércia: a pessoa reconhece o problema e continua receitando, porque parar parece render menos do que seguir. Outra é o respeito pelo colega que começou o tratamento, sobretudo quando é especialista. Alguns preferiam que outra equipe suspendesse, para não levar a culpa [@anderson2014]. São entrevistas e grupos de conversa, quase todos com atenção primária a pessoas idosas. Tabela não é remédio, e parar um remédio pode fazer mal de um jeito que uma tabela não faz. O raciocínio, porém, é quase o mesmo, e você vai reconhecê-lo.

Uma fábrica fictícia de tintas tem uma tabela chamada `fechamento_comercial_v2`. Tem onze anos. Custa R\$ 1.300 por mês e, no mesmo mês, umas três madrugadas de Lívia, que a conserta. O registro mostra nove leitores, todos programas. Na revisão de maio, Quitéria, principal de dados, propõe aposentá-la. Cinco pessoas concordam que ninguém mais precisa dela. E as cinco votam por manter.

"Vai que alguém reclama."

Ela pede que cada uma diga quem é o alguém.

- Bruno, das finanças, pensa na auditoria, que pediu um número parecido há quatro anos.
- A coordenadora de vendas pensa em Osmar. Ele criou a tabela quando era analista e hoje é diretor regional.
- O representante de TI pensa em si mesmo: em 2021, desligou um relatório inútil, a presidência o abriu no dia seguinte, e ele é lembrado disso até hoje.
- Lívia não diz nada. É a mais nova na sala, e a única que perde o sono pela tabela.

Repare na conta que cada um faz. Se a tabela sai e alguém reclama, há um culpado com nome. Se ela fica, o prejuízo se divide em doze parcelas e três madrugadas por mês, e a pessoa que as paga está calada. **Manter parece não ser uma decisão. É a única decisão da sala que ninguém assinou.**

Quitéria mudou a pergunta. Em vez de "quem aprova desligar?", perguntou "quem assina que ela fica, até maio do ano que vem, com o custo e as madrugadas na mesma linha?". Ofereceu a caneta a Bruno. Ele riu, leu a linha outra vez e disse que a auditoria aceitaria uma cópia guardada.

Faltava Osmar, e aqui os caminhos se dividiam. Avisá-lo depois é o mais rápido, e faz de um diretor o "alguém". Pedir autorização a ele trata a tabela como propriedade, quando ele deixou de usá-la há seis anos. Quitéria telefonou para perguntar o que só ele sabia: "que decisão esta tabela tomava, quando você a fez?". Ele contou quinze minutos de história. Naquele tempo, as lojas mandavam o fechamento por fax, e ela acabou com uma briga mensal entre duas diretorias. "Pode desligar. Só guarde a regra do desconto, que ninguém mais tem." Era verdade, e não estava em documento nenhum.

O aviso saiu com o nome dele, o que a tabela resolveu e a data. Deu seis semanas e a promessa de religar em uma hora.

**Alguém reclamou.** Na quinta semana depois do desligamento, a assistente da presidência escreveu que um gráfico tinha ficado em branco. Era o pior lugar possível para um gráfico em branco, e a sala inteira olhou para Quitéria. Ela religou a tabela em vinte minutos, perguntou para que servia o gráfico e ouviu: "acho que para nada, mas está sempre lá". Mesmo assim, custou uma explicação ao presidente e a impressão, para quem só soube da metade, de que a área de dados desliga coisas sem olhar. A tabela saiu de vez em setembro.

Um experimento sugere por que o telefonema a Osmar e o aviso valeram a pena. No Quebec, farmácias sorteadas mandavam à paciente um folheto sobre o remédio e, ao mesmo tempo, uma opinião fundamentada a quem o receitou. Em seis meses, 43% das pacientes desse grupo tinham deixado de usar o remédio, contra 12% no grupo de comparação [@martin2018]. O ensaio não separa o efeito de cada peça e avisa que o resultado pode mudar depois de seis meses. A passagem para a tabela é da aula: retirar anda melhor quando quem usa e quem criou recebem o motivo juntos, e a decisão não fica nas costas de uma pessoa só.

::: exercicio Quem é o alguém?
Escolha uma tabela, um relatório ou uma reunião que ninguém defende e ninguém desliga. Escreva: (a) o nome do "alguém" que cada pessoa imagina; (b) a linha que quem quiser manter terá de assinar, com custo, quem paga e validade; (c) a primeira frase do telefonema a quem criou; (d) o que você dirá no dia em que alguém reclamar.
:::
::: solucao
(b) "Eu, Bruno, peço que a tabela fique até maio de 2028. Custa R\$ 15.600 no ano e cerca de 36 madrugadas de Lívia. O motivo é a auditoria." (c) "Quero entender o que ela resolvia, antes de propor o fim. O que nós perderíamos sem saber?" (d) "Religamos agora. Enquanto isso, me conte o que você ia decidir com ela. Se houver uma decisão, ela volta para a lista com o seu nome."

**Correção, de 0 a 5.** Troca o "alguém" por nomes ou funções (1). A linha de manter tem custo, quem o paga e validade (1). Inclui o custo que recai sobre quem costuma ficar calada (1). A frase ao criador pede conhecimento, e não licença (1). A resposta à reclamação conserta primeiro e pergunta pela decisão depois, sem ironia (1).
:::

**Um degrau acima.** Quem é principal calcula o preço de não decidir com o mesmo cuidado com que calcula o risco de desligar, e põe os dois na mesma linha. Uma diretora pergunta o que a sala aprendeu com o relatório de 2021. Alguém desligou uma coisa inútil, a presidência se irritou por uma manhã, e ninguém acima dele disse "você fez o que pedimos". Desde então, cinco pessoas sensatas votam por manter o que sabem ser inútil. Aquela manhã de irritação custa R\$ 15.600 por ano só nesta tabela, e há dezenas iguais.

# agora
## Exercícios, do dado na folha à decisão defendida
::: exercicio 1. Qual dos três se aposenta?
Para cada situação, diga se o que acaba é a promessa, o acesso ou o registro: (a) "a partir de maio, o painel segue no ar, sem garantia de atualização"; (b) "as fichas de 2009 foram destruídas com autorização do arquivo público"; (c) "o endereço agora mostra um aviso com o novo local, e os dados continuam guardados"; (d) "a pessoa que consertava saiu, e ninguém assumiu".
:::

::: solucao
(a) A promessa. (b) O registro. (c) O acesso. (d) A promessa, sem que ninguém tenha dito. O caso (d) é o mais comum e o mais perigoso, porque quem usa continua acreditando. A revisão existe em boa parte para encontrá-lo: um produto sem pessoa responsável já foi aposentado por dentro.
:::

::: exercicio 2. O mês em branco
Um relatório de uma rede de creches fictícia é lido, em média, duas vezes por ano, em datas que variam. Qual é a chance de seis meses sem nenhuma leitura, se nada mudou? E de um ano? Que janela você usaria para desconfiar de abandono com menos de 5% de chance de engano?
:::

::: solucao
A taxa é $\lambda = 2/12 \approx 0{,}167$ por mês. Em seis meses, $e^{-1} \approx 37\%$. Em doze, $e^{-2} \approx 14\%$. Para ficar abaixo de 5%, é preciso $\lambda w > \ln 20 \approx 3$, ou seja, $w \approx 18$ meses.

Ninguém precisa esperar um ano e meio. O número mostra que, para produtos raros, a contagem é uma prova fraca, e uma ligação de cinco minutos é uma prova forte. O modelo também supõe datas ao acaso. Se as leituras se concentram na matrícula, o melhor é olhar a próxima matrícula.
:::

::: exercicio 3. O aviso que não muda nada
Uma cooperativa de pesca recebe um boletim de vento. As saídas de barco são decididas às quatro da manhã, e o boletim chega às seis. Os pescadores dizem que "é ótimo" e o leem todos os dias. Pelo teorema da aula, qual é o valor dele para a decisão de sair? O que você proporia?
:::

::: solucao
Para a decisão de sair, zero: quando ele chega, a escolha já foi feita, e nenhuma ação depende dele. Pode haver valor em outra decisão, como a hora de **voltar** ou o preparo do dia seguinte. A primeira providência é perguntar. Se não houver outra decisão, a proposta é mudar o horário, e não aposentar. O defeito está no momento, e o conteúdo é bom. "É ótimo" era uma resposta sincera à pergunta errada.
:::

::: exercicio 4. A economia que não chega
Uma empresa aposenta 10 de 40 painéis e anuncia economia de 25%. Seis meses depois, a conta caiu 4%. Dê três explicações e diga que dado confirmaria cada uma.
:::

::: solucao
**Custo rateado.** A maior parte era fixa e foi redistribuída. Confirma-se comparando a conta total antes e depois, item por item. **Os menores saíram.** Os dez aposentados eram os mais baratos de operar. Confirma-se com o custo evitável de cada um. **O uso migrou.** As pessoas passaram a fazer as mesmas consultas em outros lugares, ou em planilhas. Confirma-se pelo consumo dos trinta restantes e conversando com quem usava os dez.

As três podem valer juntas. O erro de origem foi anunciar uma economia calculada pela **quantidade** de painéis.
:::

::: exercicio 5. O acerto mínimo do alerta
No modelo da aula, com $C = 1{,}6$, $L = 18$, $p = 0{,}2$ e alarme falso $F = 0{,}15$, qual é o menor acerto $H$ para que o alerta tenha algum valor? Interprete.
:::

::: solucao
Sem alerta, a melhor escolha custa 1,6. Com alerta, custa $0{,}2\,[1{,}6H + 18(1-H)] + 0{,}8 \times 0{,}15 \times 1{,}6 = 0{,}2\,(18 - 16{,}4H) + 0{,}192 = 3{,}792 - 3{,}28H$. Ele tem valor quando $3{,}792 - 3{,}28H < 1{,}6$, isto é, $H > 0{,}668$.

Um alerta que acerta dois terços das geadas está no limite do inútil para quem pode proteger sempre a baixo custo. Para uma cultura em que proteger custa mais, o limite muda. Por isso a meta de um produto de dados não pode ser copiada de outro.
:::

## Um caso de qualificação: quatorze painéis e um conselho impaciente
::: exercicio 6. O observatório da bacia
Um comitê fictício de bacia hidrográfica mantém 14 painéis públicos. O orçamento de 2027 caiu 30%, e o conselho quer cortar cinco painéis em 45 dias. A equipe tem três pessoas. Você recebe este resumo:

- Cinco painéis tiveram menos de 10 visitas em 90 dias, de julho a setembro. Entre eles estão o de **nível dos rios** e o de **qualidade da água para banho**.
- O de nível dos rios mostra enchentes. As chuvas fortes vão de novembro a março. A defesa civil de dois municípios recebe os dados direto do sistema, sem passar pela página.
- O de qualidade da água para banho falhou em 12% das semanas. A secretaria de saúde publica um boletim parecido, por município, e não por praia de rio.
- O de **outorgas**, com autorizações de uso da água, tem 4.000 visitas por mês. Segundo o time, 90% vêm de um robô de uma consultoria.
- O custo na folha é igual para todos: a despesa total dividida por 14. A maior despesa é um contrato fixo de servidor, até dezembro de 2027.
- O painel de outorgas mostra nome e CPF parcial de pequenos produtores.
- Uma associação de ribeirinhos escreveu: "não usamos a página, usamos o grupo de mensagens em que a Dalva copia o painel".
- Uma pessoa do conselho disse à imprensa que "cinco painéis inúteis serão desligados".

Escreva a sua recomendação em duas páginas. Trate de: (1) o critério de 90 dias; (2) cada um dos três painéis citados; (3) o dinheiro; (4) os dados pessoais; (5) quem falta ouvir; (6) a decisão, com o que fazer nos 45 dias e o que a mudaria.
:::

::: solucao Uma resposta defensável, comentada
**(1) O critério.** Julho a setembro é a seca. O período mede a estação em dois dos cinco painéis e nada diz sobre os outros três. Visitas à página também não veem a defesa civil nem o grupo da Dalva. O critério serve para montar uma lista de **perguntas**, e não de cortes.

**(2) Os três painéis.** *Nível dos rios:* manter. A leitura automática da defesa civil é o uso de maior consequência da lista, e desligar às vésperas das chuvas poria pessoas em risco. A página pode ser simplificada; a entrega à defesa civil, não. *Banho:* mudar. O substituto da saúde é por município, e a decisão de entrar na água é por praia. Doze por cento de falha pede causa e prazo. Se em dois meses a causa não aparecer, tirar a promessa e avisar na primeira linha. *Outorgas:* a visita do robô prova que a consultoria usa, e não que o público usa. Oferecer um arquivo para baixar pode atender a consultoria e aliviar o servidor.

**(3) O dinheiro.** Dividir a despesa por 14 faz parecer que cinco painéis valem 36% da conta. O contrato fixo vai até dezembro de 2027, e desligar cinco páginas talvez não economize quase nada em 2027. É preciso perguntar que despesa some. Se a economia vem de horas da equipe, a pergunta certa é que **trabalho** deixar de fazer. O conselho precisa ouvir isso antes de anunciar um resultado que não virá.

**(4) Dados pessoais.** Nome e CPF parcial de pequenos produtores em página pública são o assunto mais urgente da lista, com corte ou sem corte. Pode haver obrigação legal de publicar autorizações de uso da água. Pode não haver para esse nível de detalhe. A área jurídica e a pessoa encarregada de dados respondem primeiro. Enquanto isso, a retirada temporária do CPF parcial é a medida mais prudente, e a equipe pede a elas que confirmem.

**(5) Quem falta.** Dalva, antes de todo mundo. Ela é um canal de distribuição que ninguém desenhou, e provavelmente sabe quais painéis importam. As duas defesas civis. Quem pesca e quem se banha. A consultoria do robô. A secretaria de saúde, para saber se aceita publicar por praia.

**(6) Decisão.** Em 45 dias: resolver os dados pessoais; confirmar o uso dos outros três painéis pouco visitados com ligações; retirar a promessa dos que não tiverem decisão ligada a eles, com aviso e prazo de contestação; congelar pedidos novos nos 14. Não desligar nada antes de abril, fim das chuvas. Apresentar ao conselho a despesa por item e uma proposta de renegociar o contrato do servidor, que é onde está o dinheiro. **Preço:** o conselho não terá "cinco painéis desligados" para mostrar, e uma pessoa já o prometeu à imprensa. Leve uma frase pronta para ele: "revisamos os 14, protegemos os dados de produtores e tiramos do ar o que ninguém usa para decidir". **Mudaria a decisão:** se o contrato puder ser reduzido já com menos páginas, o cálculo do item 3 muda, e dois ou três desligamentos podem se pagar.

**Outra resposta também se sustenta:** desligar já, com volta em minutos, os painéis sem usuário conhecido depois de uma semana de ligações, para dar ao conselho um sinal de que a equipe o ouviu. É preferível se a relação com o conselho estiver em risco. O que não se sustenta é incluir o de nível dos rios em qualquer lista de corte antes de abril.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Período | Aceita 90 dias | Aponta a seca | Liga cada produto à sua próxima ocasião de uso |
| Uso | Soma visitas | Separa robô e pessoas | Encontra a defesa civil e Dalva como usos que a página não mostra |
| Dinheiro | Multiplica por cinco | Percebe o rateio | Identifica o contrato como a despesa a negociar |
| Dados pessoais | Não menciona | Manda perguntar | Trata antes do corte, com medida provisória e quem decide |
| Política | Ignora a declaração | Reconhece a pressão | Dá ao conselho algo verdadeiro para dizer |

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** Em uma organização, quantas das decisões de "manter" conseguem citar uma ação que mudou por causa do produto?

**Método.** Escolha por sorteio de 20 a 30 produtos de dados. Para cada um, entreviste duas pessoas que o usam, em separado, com a mesma frase: "conte a última vez em que ele fez você agir diferente". Duas pessoas classificam as respostas em ação concreta, confirmação ou nenhuma.

**Dado.** As respostas, as leituras registradas no ano e o custo evitável.

**Análise.** A fração de produtos com ao menos uma ação concreta, com intervalo. Depois, a relação entre leituras e ação: se for fraca, a contagem de leituras é um mau critério naquela organização.

**Ameaças à validade.** A memória favorece o que é recente e dramático. Quem é entrevistado pode defender o produto por medo do corte: explique que a pesquisa não decide nada. Produtos sem usuário localizável precisam entrar na conta como tais, e não sumir da amostra.

**Ética.** Combine que nenhum produto será aposentado com base na entrevista de uma pessoa identificável.

# lembrar
## O que está firme e o que ainda é aposta
| Afirmação | Situação |
|---|---|
| Informação que se pode ignorar nunca vale menos que zero | Provado nesta aula, com a condição escrita |
| Uso passado prevê o futuro de um item só em parte | Medido em livros de uma universidade [@white2017] |
| Um substituto com a mesma definição pode dar outro número | Documentado na troca das pesquisas de emprego [@corseuil2014] |
| O que foi aposentado pode continuar em uso | Documentado em conjuntos de imagens [@luccioni2022] |
| Aposentar pode exigir mais cuidado antes do fim | Quatro empresas de software [@mehrizi2019] |
| Investimento passado segura a troca | Resultados diferentes nos mesmos autores [@furneaux2011; @furneaux2017] |
| Uma revisão trimestral melhora as decisões | Aposta; não encontramos estudo que teste isso em produtos de dados |

## Três discussões que continuam
**Quem deve provar o quê?** Uma escola diz que o produto precisa justificar a própria existência a cada revisão, e que, sem prova, sai. A outra diz que quem propõe retirar deve mostrar que ninguém será prejudicado. A primeira combate o acúmulo; a segunda protege quem tem pouca voz. A posição da aula é dividir pelo dano: se o pior caso é um incômodo, o produto prova; se o pior caso é uma lavoura perdida ou uma enchente sem aviso, prova quem quer desligar.

**Preço interno ajuda?** Cobrar de cada área pelo que usa faria os produtos sem valor sumirem sozinhos. Faria sumir também os que servem a quem não tem orçamento. O banco de desastres voltou porque alguém pôde pagar. A cobrança mede disposição de pagar, que é valor **e** dinheiro, misturados.

**A inteligência artificial como leitora.** Assistentes consultam tabelas em nome das pessoas, e as contagens de leitura crescem sem que se saiba que decisão houve do outro lado. A tabela da parte de leitura do método ganha uma linha: "um assistente, a pedido de alguém". Tratar essas leituras como uso de pessoas infla tudo; ignorá-las esconde gente real. Registrar a pergunta que motivou a consulta resolveria, e cria um novo dado pessoal para cuidar.

## Perguntas em aberto e como investigar cada uma
::: aberto O que faz uma organização conseguir terminar um sistema?
**Por que está aberta:** Mehrizi e colegas afirmam que se sabe pouco sobre como as organizações descontinuam sistemas, em contraste com o muito que se sabe sobre adoção [@mehrizi2019].
**Método:** acompanhar no tempo várias retiradas de produtos de dados, desde o anúncio, incluindo as que foram abandonadas no caminho.
**Dado:** datas previstas e reais, horas de cuidado por mês, cópias encontradas, uso do substituto.
**Ameaça:** as organizações abrem as portas para contar sucessos.
**O que mudaria a conclusão:** se as retiradas que reduziram o cuidado desde o começo terminarem tão bem quanto as outras, o reforço temporário vale só para sistemas complexos.
:::

::: aberto As estratégias de abandono são as mesmas de adoção?
**Por que está aberta:** na saúde, metade das estratégias de adoção apareceu em estudos de abandono, e os autores não sabem se as outras são pouco tentadas ou inadequadas [@ingvarsson2022].
**Método:** comparar duas formas de avisar a mesma aposentadoria, sorteando qual área recebe cada uma: aviso com substituto, ou aviso com substituto mais uma hora de ajuda.
**Dado:** tempo até a última leitura do produto antigo e planilhas paralelas encontradas três meses depois.
**Ameaça:** as áreas conversam entre si.
**O que mudaria a conclusão:** se a hora de ajuda não fizer diferença, o obstáculo é a falta de motivo, e não de habilidade.
:::

::: aberto Como manter visível um dado que foi retirado?
**Por que está aberta:** Luccioni e colegas propõem um repositório central que registre aposentadorias, porque hoje não há prática padronizada para essa fase [@luccioni2022].
**Método:** em uma organização, manter por um ano uma página única de produtos aposentados, com motivo e substituto, e medir as consultas.
**Dado:** quantas vezes alguém chega à página procurando o produto antigo, e o que faz depois.
**Ameaça:** quem usa uma cópia local nunca passa pela página.
**O que mudaria a conclusão:** se quase todo uso remanescente vier de cópias, o esforço deveria ir para o momento da exportação.
:::

## Uma folha para a segunda-feira
1. Escolha **um** produto e escreva a decisão que ele ajuda a tomar. Se não souber, pergunte a quem lê.
2. Ponha ao lado a próxima data em que essa decisão será tomada. Ela define a janela de observação.
3. Pergunte a uma pessoa: "o que você faria se ele não existisse amanhã?". Anote a ação, e não a opinião.
4. Descubra que conta deixaria de chegar se ele saísse.
5. Siga as leituras automáticas até alguém que decide.
6. Escolha um verbo: manter, consertar, reduzir, juntar, passar adiante, pausar ou aposentar. Escreva nome, data e o que mudaria a escolha.
7. Se for aposentar, comece pelo aviso, e escreva nele o que o substituto **não** faz.

**Quando não usar.** Um experimento de duas semanas já nasce com data para acabar e dispensa revisão. Se a lei manda manter o registro, a conversa é sobre custo e forma, e não sobre destino. E quando o corte já foi decidido em outra sala, não empreste a folha para lhe dar aparência de método. Escreva o que se perde, entregue a quem decidiu e guarde uma cópia.
