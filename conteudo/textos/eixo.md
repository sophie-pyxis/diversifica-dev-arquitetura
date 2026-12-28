# ideia
## "Sempre comece do zero" são quatro regras com o mesmo nome
A frase circula como lei. Quando se pergunta por quê, aparecem quatro razões diferentes, e cada uma vale em um lugar.

1. **Proporção.** O tamanho desenhado precisa crescer na mesma razão que o número. Se 98 é 2% maior que 96, a barra também precisa ser.
2. **Impressão.** O leitor não deve sair achando a diferença maior do que ela é.
3. **Contexto.** O zero lembra quanto existe ao todo, e não só o pedaço que mudou.
4. **Honestidade.** Quem corta o eixo quer enganar.

A primeira é geometria, e se prova. A segunda é psicologia, e se mede. A terceira é escolha editorial: depende do que a pessoa vai decidir. A quarta é um julgamento sobre alguém, e o caso de Débora mostra como ele erra. O programa cortou sozinho.

Separar as quatro resolve boa parte da briga. Existe gráfico proporcional que esconde o que importa, como a barra que não mostra a multa. Existe gráfico cortado que informa bem. E existe gráfico que começa do zero e engana, assunto de "Quebre de propósito".

::: definicao Eixo cortado e exagero
Um eixo é **cortado** quando começa em um valor $t$ diferente do ponto de referência natural da medida, que costuma ser zero. O **fator de exagero** é quantas vezes a variação relativa **desenhada** é maior que a variação relativa **do dado**. Fator 1 quer dizer desenho fiel nesse aspecto. Ele fala do desenho, e não do que a pessoa entende.
:::

## O fator de exagero cabe em uma conta
Duas barras valem $a$ e $b$. O eixo começa em $t$. Na tela, elas têm altura proporcional a $a-t$ e $b-t$.

::: teorema Quanto o corte exagera
Com $0 \le t < a$ e $b \ne a$, a variação relativa desenhada é a variação relativa verdadeira multiplicada por $\dfrac{a}{a-t}$.
:::

::: demonstracao
A variação desenhada é $\frac{(b-t)-(a-t)}{a-t} = \frac{b-a}{a-t}$. A verdadeira é $\frac{b-a}{a}$. A divisão da primeira pela segunda dá $\frac{a}{a-t}$.
:::

Três coisas saem daí. O fator não depende de $b$: ele já está decidido quando se escolhe o começo do eixo. Só vale 1 quando $t = 0$. E dispara quando $t$ se aproxima de $a$.

| Começo do eixo | Fator, para 96% | O que a barra de 98% parece |
|---|---|---|
| 0 | 1 | 2% maior |
| 50 | 2,1 | 4% maior |
| 80 | 6 | 12,5% maior |
| 90 | 16 | 33% maior |
| 95 | 96 | o triplo |

O fator tem parentes ilustres. Edward Tufte chamou de "fator de mentira" a razão entre o efeito no desenho e o efeito no dado. Vivien Beattie e Michael Jones transformaram a ideia em um índice para auditar relatórios de empresas: o fator menos um, em porcentagem [@beattie1992, p. 294-295]. No índice deles, um desenho fiel vale zero, e o gráfico de Débora, 9.500%.

## O que o corte destrói e o que ele poupa
O corte não estraga tudo. Vale saber exatamente o quê.

::: teorema O que sobrevive a um eixo cortado
Desenhe todo valor $y$ na altura $k(y-t)$, com $k > 0$. A ordem dos valores se mantém. A igualdade se mantém. A comparação entre **diferenças** se mantém: se $a$ para $b$ mudou o dobro de $c$ para $d$, o desenho mostra o dobro. A **razão** entre dois valores diferentes e positivos só se mantém se $t = 0$.
:::

::: demonstracao
A diferença entre duas alturas é $k(b-t) - k(a-t) = k(b-a)$. O $t$ sumiu. Como $k > 0$, o sinal da diferença é o mesmo, o que prova a ordem e a igualdade, e razões entre diferenças não mudam, porque $k$ se cancela.

Para a razão entre valores: $\frac{k(b-t)}{k(a-t)} = \frac{b}{a}$ exige $a(b-t) = b(a-t)$, isto é, $t(b-a) = 0$. Como $a \ne b$, resta $t = 0$.
:::

Aqui está o centro da aula. **O zero é obrigatório quando a pergunta é "quantas vezes?" ou "quantos por cento a mais?".** Ele é dispensável quando a pergunta é "qual é maior?", "quantos pontos a mais?" ou "mudou mais no Norte ou no Sul?", em pontos. A regra depende da pergunta antes de depender do tipo de gráfico.

```svg alt="Seis perguntas: maior, igual, quantos pontos e onde mudou mais em pontos sobrevivem ao corte; quantas vezes e quantos por cento exigem zero" legenda="Verde: a resposta pelo desenho continua certa com o eixo cortado, se a escala for lida. Vermelho: só o eixo em zero mantém a resposta."
<svg viewBox="0 0 400 292" font-family="system-ui"><rect width="400" height="292" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">O que o eixo cortado deixa responder</text><rect x="16" y="42" width="368" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="28" y="64" font-size="15" fill="#e6edf3" text-anchor="start">Qual é maior?</text><text x="372" y="64" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">sim</text><rect x="16" y="82" width="368" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="28" y="104" font-size="15" fill="#e6edf3" text-anchor="start">São iguais?</text><text x="372" y="104" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">sim</text><rect x="16" y="122" width="368" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="28" y="144" font-size="15" fill="#e6edf3" text-anchor="start">Quantos pontos a mais?</text><text x="372" y="144" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">sim</text><rect x="16" y="162" width="368" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="28" y="184" font-size="15" fill="#e6edf3" text-anchor="start">Onde mudou mais, em pontos?</text><text x="372" y="184" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">sim</text><rect x="16" y="202" width="368" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="1.5"/><text x="28" y="224" font-size="15" fill="#e6edf3" text-anchor="start">Quantas vezes maior?</text><text x="372" y="224" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">só com zero</text><rect x="16" y="242" width="368" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="1.5"/><text x="28" y="264" font-size="15" fill="#e6edf3" text-anchor="start">Quantos por cento a mais?</text><text x="372" y="264" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">só com zero</text></svg>
```

## A regra nasceu com exceções, e as exceções se perderam
A versão que chegou às reuniões é mais dura que a dos livros antigos. Correll e colegas, ao revisar o debate, citam o manual de Willard Brinton, de 1939. Ele pede que a escala inclua o zero **ou outro ponto principal de referência**, e admite omiti-lo quando o interesse está na mudança absoluta, e não na relativa, desde que a omissão seja bem visível [@correll2020, p. 1-2]. É quase a tabela desta aula, oito décadas antes dos experimentos.

Darrell Huff, em 1954, popularizou a denúncia. No exemplo dele, cortar a parte de baixo de um gráfico de renda transforma uma alta modesta em uma escalada. A observação mais fina é a de que nada foi falsificado, a não ser a impressão [@correll2020, p. 1]. O alvo dele era uma **linha**, e não uma barra. A isenção das linhas veio depois.

Hoje convivem quatro posições. Long e Kay as organizam pela pergunta que cada uma privilegia [@long2024, p. 9-10]:

- **o desenho precisa espelhar o dado**: barra tem comprimento, logo zero; linha tem posição, logo tanto faz;
- **o que importa é como a pessoa decodifica**: se ela lê a linha pela altura até a base, o risco é o mesmo;
- **depende do dado**: com zero arbitrário, ou com mudança pequena e importante, corte;
- **depende da tarefa**: mudança relativa ou absoluta.

Repare que os quatro grupos podem concordar sobre um gráfico específico e brigar pela regra. Quando a discussão travar na sua equipe, troque "pode ou não pode?" por "para qual pergunta?".

## Por que justamente a barra
Se a regra depende da pergunta, por que todo mundo a prende à barra? Porque a barra **faz** a pergunta "quantas vezes?" sem pedir licença. Ela é um objeto cheio, que sai de uma base e tem um tamanho. Diante de dois objetos, comparamos tamanhos.

O manual de visualização do instituto de estatística britânico, o ONS, escreve a regra desse modo: gráficos que usam área cheia ou linha saindo do eixo, como barras e áreas, sempre começam do zero. Naqueles em que os pontos não se ligam ao eixo, como linhas e dispersões, corte se ajudar [@ons]. A razão é geométrica, e não de gosto: na barra, o começo do eixo faz parte do desenho do número. No ponto, só a posição importa.

É uma boa regra de projeto. O que a pesquisa acrescenta, e a próxima parte mostra, é que **o olho não obedece à distinção tão bem quanto o manual supõe**.

## Média sozinha é outro tipo de corte
O título desta aula junta duas coisas. O eixo cortado esconde a parte de baixo de cada número. A média sozinha esconde os números. Nos dois casos sobra um desenho limpo, com um valor verdadeiro e uma impressão falsa.

O caso dos oito atendimentos é o exemplo mínimo. A média, 8, é exata. A frase "um atendimento típico dura 8 minutos" é falsa. O que saiu do quadro foi a forma: seis curtos e dois longos.

Os dois cortes se somam no gráfico mais comum das reuniões: a **barra de médias**. Ela desenha um objeto cheio, do zero até a média, onde nenhum dado mora. A pesquisa sobre como as pessoas leem essa barra está em "Linha a linha", e o resultado não é bom.

O que é de outras aulas: a ordem de precisão das formas está em [aula:precisaovisual]; a escolha do gráfico pela pergunta, em [aula:grafico]; o texto do título, em [aula:titulografico]; os casos lentos escondidos pela média, em [aula:percentil]; e o que um número faz quando a mistura muda, em [aula:lermetrica]. Aqui ficam duas perguntas: onde o eixo começa e o que a média escondeu.

# imagine
## O que o muro ensina e o que ele esconde
**Onde acerta.** O muro tira a mesma altura das duas pessoas. É um corte justo, e muda a comparação. Quem olha da rua não erra por descuido: julga o que está à vista.

**Onde engana.** A regra do muro parece dizer que ver a pessoa inteira é sempre melhor. Imagine que a pergunta seja "quem alcança a prateleira de cima?". Os pés não ajudam. O que importa são os últimos centímetros, e olhar de longe, com os pés à mostra, faz a diferença sumir. Um médico que acompanha febre não quer um termômetro que comece no zero.

**O que esconde.** Alguém escolheu a altura do muro. Na imagem, ele já estava lá. No relatório, ele é um padrão de fábrica do programa ou uma decisão de quem fez o slide, e quase nunca há uma placa dizendo a altura.

**E a média?** Seria a frase "atrás do muro há pessoas de 1,70 m, em média", dita sobre um adulto muito alto e uma criança. Verdadeira, e inútil para escolher o tamanho das camisas.

# preveja
## Todos preveem que o corte exagera, e acertam
Brenda Yang e colegas testaram a previsão em cinco estudos. A cada pessoa mostraram quarenta gráficos de barras, vinte cortados e vinte a partir do zero, sobre assuntos variados. A pergunta: de 1 a 7, quão diferentes são estes dois valores?

No primeiro estudo, com 24 pessoas, as notas médias foram 3,70 com o eixo inteiro e 4,78 com o eixo cortado. Todas as 24 deram notas maiores aos cortados. Somando os cinco, 83,5% das pessoas mostraram o efeito [@yang2021]. Os cortes eram fortes: índice de discrepância de 500. Pela conta da parte anterior, isso é um fator 6, ou um eixo que começa a 83% do valor da primeira barra.

## Prevemos que avisar resolve, e resolve só em parte
Aqui a intuição falha. Nos estudos 2 a 5, os pesquisadores **ensinaram** o truque antes: explicaram o corte, mostraram o mesmo gráfico nas duas versões e pediram que a pessoa apontasse o enganoso. Depois vieram os quarenta gráficos.

O exagero diminuiu e continuou. No estudo 3, com 119 pessoas, a diferença entre cortados e inteiros caiu de 0,79 para 0,63 ponto. No estudo 4, com 157, de 1,08 para 0,55, e a proteção ainda existia no dia seguinte. No quinto, com 330 doutorandos, de 0,62 para 0,25 [@yang2021]. Entre um quinto e três quintos do efeito somem com uma aula dada um minuto antes. Em uma reunião não há essa aula.

E quem estuda números? Metade dos doutorandos era de estatística, psicologia e economia. Sem aviso, eles exageraram um pouco menos que os de história e letras. Com aviso, a diferença entre os grupos sumiu, e **os dois** continuaram exagerando [@yang2021]. A nota que cada pessoa dava à própria habilidade com gráficos não previu quem cairia.

```svg alt="Três pares de barras: sem aviso 0,79, 1,08 e 0,62; com aviso 0,63, 0,55 e 0,25" legenda="Diferença, em pontos de uma escala de 1 a 7, entre as notas dadas a gráficos cortados e inteiros. Zero seria nenhum exagero. Estudos 3, 4 e 5 de Yang e colegas."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Exagero que sobra depois de ensinar o truque</text><text x="16" y="56" font-size="15" fill="#a9b7c6" text-anchor="start">119 pessoas</text><rect x="16" y="64" width="167.48" height="23" rx="3" fill="#fb8b8b"/><text x="191.48" y="81" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">0,79 sem aviso</text><rect x="16" y="92" width="133.56" height="23" rx="3" fill="#facc15"/><text x="157.56" y="109" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">0,63 com aviso</text><text x="16" y="140" font-size="15" fill="#a9b7c6" text-anchor="start">157 pessoas</text><rect x="16" y="148" width="228.96" height="23" rx="3" fill="#fb8b8b"/><text x="252.96" y="165" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">1,08 sem aviso</text><rect x="16" y="176" width="116.6" height="23" rx="3" fill="#facc15"/><text x="140.6" y="193" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">0,55 com aviso</text><text x="16" y="224" font-size="15" fill="#a9b7c6" text-anchor="start">330 doutorandos</text><rect x="16" y="232" width="131.44" height="23" rx="3" fill="#fb8b8b"/><text x="155.44" y="249" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">0,62 sem aviso</text><rect x="16" y="260" width="53" height="23" rx="3" fill="#facc15"/><text x="77" y="277" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">0,25 com aviso</text></svg>
```

Daí a recusa da primeira passada à nota "eixo cortado" no rodapé. Se uma aula inteira corta o efeito pela metade, uma linha em letra miúda faz menos.

::: limite O que uma nota de 1 a 7 mede
Ela mede impressão. Não mede se a pessoa leria o valor errado, nem se decidiria outra coisa. Os participantes dos quatro primeiros estudos eram trabalhadores de uma plataforma on-line nos Estados Unidos, e os gráficos não tinham consequência. O estudo sustenta "a diferença parece maior", e não "a empresa cortará o bônus".
:::

## Prevemos que a linha escapa, e um experimento diz que não
O manual do ONS libera a linha. O próprio estudo de Yang limita a recomendação às barras. Michael Correll, Enrico Bertini e Steven Franconeri puseram a isenção à prova. Mostraram os mesmos dados em barras e em linhas, com o eixo começando em 0, 25 ou 50%. Quarenta pessoas julgaram quão forte era a mudança.

O corte aumentou a impressão nos dois. **Não houve diferença detectável entre barra e linha** [@correll2020, p. 6]. Em um segundo experimento, barras com o eixo visivelmente quebrado, ou com a base esfumaçada, exageraram tanto quanto as comuns. No terceiro, as pessoas primeiro digitaram o valor de cada barra. Leram os valores sem inflar a inclinação, e o exagero na impressão continuou [@correll2020, p. 8-9].

Esse último resultado é o mais incômodo. Quem exagera **não leu errado**. Sabe que são 96 e 98, e ainda sente uma diferença grande. A impressão é visual, e o número ao lado não a desfaz.

As amostras são pequenas, de 40, 32 e 25 pessoas, e "não detectamos diferença" não prova igualdade. Mesmo assim, quem quiser dizer "em linha pode" precisa de um argumento melhor do que "linha não exagera". Ele existe, e está na próxima parte.

## Prevemos que o zero é neutro, e ele também empurra
Jessica Witt fez a pergunta ao contrário: e se o zero **esconder**? Ela simulou resultados de dois grupos com diferença nula, pequena, média ou grande, medida em desvios padrão, o tamanho do vaivém comum dos dados. Desenhou cada um com três eixos: de 0 a 100, só o mínimo para caber, e uma faixa em torno da média com um a dois desvios padrão. Os estudantes classificavam o efeito.

Com o eixo completo, 86% dos efeitos foram chamados de nulos ou pequenos, inclusive os grandes. Com o eixo mínimo, 49% foram chamados de grandes. A faixa ligada ao desvio padrão deu os julgamentos mais certeiros e menos enviesados [@witt2019, p. 4]. O zero não é o ponto sem viés: é um viés para "não aconteceu nada".

::: limite Até onde levar essa faixa
Foram cinco experimentos com 9 a 20 estudantes cada. A autora avisa que a recomendação supõe um campo em que efeito se mede em desvios padrão, e que não sabe se a barra cortada dava a impressão de "o dobro" [@witt2019, p. 6]. Para notas de um teste, faz sentido. Para prazo de atendimento com multa em 97%, a régua que importa é o contrato.
:::

## E a média? Prevemos que ela mora no meio dos dados
Peça a alguém que desenhe os dados que deram origem a uma barra de média. Sarah Kerns e Jeremy Wilmer fizeram isso com 149 pessoas de idades e escolaridades variadas. Cerca de uma em cada cinco desenhou todos os pontos **dentro** da barra, como se a ponta fosse o teto [@kerns2021]. É a leitura correta de uma barra de contagem e impossível em uma barra de média: se todos os valores ficam abaixo, a média não pode estar na ponta.

George Newman e Brian Scholl tinham visto uma versão mais suave: diante de uma barra de média, as pessoas acham mais provável um valor dentro dela do que outro, à mesma distância, fora dela [@newman2012]. A tinta parece conter os dados.

Guarde as três previsões que falham juntas: o aviso corrige, a linha é imune, a barra de média mostra onde estão os casos.

## Um minuto diante do gráfico dos outros
Prever os próprios erros serve para criar um hábito. Este cabe em um minuto e segue a ordem em que o olho falha.

1. **Tape o desenho com a mão e leia os números.** São 96 e 98? Forme a impressão pelos números primeiro. Correll mostrou que ler os valores depois não desfaz o que o desenho disse; a ordem inversa é uma aposta desta aula, e não um resultado.
2. **Leia a base.** Onde começa? Há um número escrito ali?
3. **Diga a diferença em pontos e em gente.** Dois pontos; vinte chamados em mil.
4. **Procure o tamanho do grupo.** Dois pontos de quantos?
5. **Pergunte o que é cada barra.** Contagem, porcentagem ou média? Se for média, peça a forma.
6. **Só então olhe a cor, o título e a seta.**

Se o passo 2 não tiver resposta, pare. Um gráfico sem escala é uma ilustração. Pode ser bonita e útil, e não serve para decidir.

::: experimento Teste em você
Peça a uma colega que separe dez gráficos de relatórios antigos, sem dizer quais têm o eixo cortado. Dê, a cada um, uma nota de 1 a 7 para o tamanho da diferença, em cinco segundos. No dia seguinte, faça de novo com o roteiro acima. Compare as notas dos cortados nas duas rodadas. É um teste com uma pessoa e sem sorteio: serve para conhecer o próprio olho, e não para provar o roteiro.
:::

# rodar
## Quatro perguntas antes de escolher o começo do eixo
Débora tinha doze gráficos para rever e uma regra de uma linha. A regra acerta quase sempre em barras. Para os outros casos, este roteiro é da aula e junta os estudos citados.

1. **O que a pessoa vai comparar?** "Quantas vezes" ou "quantos por cento": zero obrigatório. "Quantos pontos": o corte é possível.
2. **A forma tem corpo?** Barra, área e coluna empilhada têm. Zero, ou troque a forma por pontos.
3. **Que diferença importa, e quem disse?** Um contrato, uma meta, o vaivém normal da série. O eixo deve fazer essa diferença ficar visível, e uma diferença menor que ela, discreta.
4. **O zero existe nesta medida?** Dinheiro e chamados têm zero. Graus Celsius, datas e notas de 1 a 5 não têm um zero que signifique "nada".

Só a terceira pergunta exige conversa com alguém. É a mais esquecida e a que decide os casos difíceis.

## O gráfico do bônus, refeito quatro vezes
Aplique o roteiro ao caso: 96% e 98%, com bônus na mesa.

| Desenho | O que se vê | A favor | Contra |
|---|---|---|---|
| Barras do zero | Duas barras iguais | Proporção correta | Os 2 pontos somem |
| Pontos, de 90 a 100 | Dois pontos separados | Mostra os 2 pontos sem fingir tamanho | A distância ainda impressiona |
| Barras do que **falhou**: 4% e 2% | Uma é o dobro da outra | Começa do zero e a razão é verdadeira | Pode assustar quem não vê o total |
| Frase: "A atrasa 40 em cada 1.000; B, 20" | Pessoas | Não há eixo | Não mostra o tempo |

A terceira linha merece atenção. Os mesmos dados, com barras **honestas a partir do zero**, mostram o dobro. Nada foi cortado. Trocou-se o que se conta: de acertos para atrasos. Uma diferença de 2 pontos é 2% dos acertos e 100% dos atrasos.

Então a regra do zero não elege um desenho único. Ela garante a proporção **daquilo que você escolheu desenhar**. Se a decisão é sobre clientes que esperam demais, os atrasos são o assunto, e a barra dos atrasos é a mais direta. Se a decisão é sobre punir uma equipe, mostre as duas medidas juntas e diga o total. Quem mostra só a que favorece o próprio argumento engana com eixo inteiro.

## Quanto da altura a diferença que importa deve ocupar?
Se o corte é permitido em pontos e linhas, falta dizer de quanto. "O bastante para ver" não ajuda Débora. Uma conta ajuda: uma diferença $\delta$, em um eixo que cobre a faixa $R$, ocupa a fração $\delta/R$ da altura do quadro.

| Faixa do eixo | 1 ponto ocupa | Impressão provável |
|---|---|---|
| 0 a 100 | 1% da altura | Nada aconteceu |
| 90 a 100 | 10% | Dá para ver |
| 95 a 99 | 25% | Um degrau |
| 96,5 a 98,5 | 50% | Uma crise |

Witt oferece uma âncora. Na recomendação dela, com faixa de 1,5 desvio padrão, um efeito que a psicologia chama de grande, 0,8 desvio, ocupa um pouco mais da metade da altura. Um pequeno, 0,3, ocupa um quinto [@witt2019, p. 2 e 5]. Grande parece grande; pequeno parece pequeno.

Transporte a ideia para a operadora, com cuidado: a transposição é da aula. Primeiro, a sala decide o que é uma diferença **grande para ela**. Suponha: cair 4 pontos abaixo do contrato, o que dispara uma cláusula de saída. Faça essa diferença ocupar metade do quadro, e a faixa sai sozinha: 8 pontos, digamos de 92 a 100. O ponto da multa ocupará um oitavo da altura, visível e sem drama. A decisão foi tomada **antes** de olhar os dados do mês, e é isso que a torna honesta. Quem escolhe a faixa depois de ver a linha sempre acha uma que conta a história desejada.

## Dois pontos são diferença ou acaso?
Antes de discutir o desenho, falta uma conta. As porcentagens vieram de quantos chamados?

| Chamados por equipe | Diferença | Faixa de 95% |
|---|---|---|
| 100 | 2 pontos | de −2,7 a 6,7 |
| 1.000 | 2 pontos | de 0,5 a 3,5 |
| 5.000 | 2 pontos | de 1,3 a 2,7 |

A conta usa a aproximação normal e supõe chamados independentes. Com cem chamados, os 2 pontos cabem no acaso, e o melhor gráfico do mundo só decoraria um sorteio. Com cinco mil, a diferença é real. **Real ainda não quer dizer importante.** O tamanho da amostra responde à primeira pergunta; o contrato e as pessoas, à segunda. Quando a série tem meses, o vaivém normal se lê com [aula:controle].

## Quando o corte inverte a história
Até aqui, o corte exagerou sem trocar o vencedor. Em gráficos com dois grupos de barras, ele consegue trocar. Duas lojas crescem. A do Centro vai de 60 para 72. A do Porto, de 40 para 47.

```python rodar
def cresce(antes, depois, base=0):
    return 100 * (depois - antes) / (antes - base)


lojas = {"Centro": (60, 72), "Porto": (40, 47)}
print("quanto cada barra parece crescer, em %")
print("base  Centro  Porto  quem parece crescer mais")
for base in (0, 10, 12, 20, 35):
    a = cresce(*lojas["Centro"], base)
    b = cresce(*lojas["Porto"], base)
    quem = "empate" if abs(a - b) < 1e-9 else ("Centro" if a > b else "Porto")
    print(f"{base:4}{a:8.1f}{b:7.1f}  {quem}")
```

O Centro cresceu mais, em unidades e em porcentagem. Com o eixo em 20 ou 35, as barras do Porto parecem crescer mais. A troca acontece em um ponto exato, 12.

::: teorema O ponto em que o corte inverte
Dois valores sobem, de $a$ para $a + \Delta_a$ e de $b$ para $b + \Delta_b$, com $a > b > 0$, $\Delta_a > \Delta_b > 0$ e crescimento relativo verdadeiro maior no primeiro. Com eixo começando em $t < b$, o segundo parece crescer mais, em proporção, exatamente quando
$$ t > \frac{a\,\Delta_b - b\,\Delta_a}{\Delta_b - \Delta_a}. $$
:::

::: demonstracao
O segundo parece crescer mais quando $\frac{\Delta_a}{a-t} < \frac{\Delta_b}{b-t}$. Os denominadores são positivos, então isso equivale a $\Delta_a(b-t) < \Delta_b(a-t)$, ou $b\Delta_a - a\Delta_b < t(\Delta_a - \Delta_b)$. Como $\Delta_a - \Delta_b > 0$, divida por ele: $t > \frac{b\Delta_a - a\Delta_b}{\Delta_a - \Delta_b}$. Trocar o sinal em cima e embaixo dá o enunciado.
:::

No exemplo: $(60 \times 7 - 40 \times 12)/(7 - 12) = 12$. A condição vem do trabalho de Sheng Long e Matthew Kay, que chamaram de **não monotônico** o corte que passa desse ponto. Eles testaram a ideia com 122 pessoas, e os resultados fecham a discussão melhor do que qualquer regra [@long2024, p. 4-9]:

- dizer qual diferença é maior, em unidades: cortar não atrapalhou de nenhum jeito mensurável;
- comparar crescimento em porcentagem, com corte **antes** do ponto: desempenho parecido com o do eixo inteiro;
- comparar crescimento em porcentagem, com corte **depois** do ponto: 12,5 pontos percentuais a menos de acerto, com intervalo de 95% de 5,5 a 19,5;
- estimar a porcentagem no olho: todo corte tendeu a aumentar o erro, com incerteza grande.

O corte que inverte a relação entre os grupos faz estrago mensurável. O corte que só amplia deixa as pessoas acharem a resposta, embora aumente a impressão, como mostram Yang e Correll. **São duas perguntas diferentes sobre o mesmo gráfico**: "a pessoa acerta?" e "o que a pessoa sente?". Boa parte da briga entre especialistas é gente respondendo a uma e sendo criticada pela outra.

## Doze gráficos em uma tarde
Débora levou a lista para casa e voltou com um método. Funciona assim.

**Primeiro, os que decidem.** Dos 12, quatro vão para reuniões em que alguém pode perder dinheiro ou cargo. Começam por eles.

**Depois, a triagem pela forma.** Barra ou área com eixo cortado: volta sem discussão. Linha com eixo cortado: vai para a pergunta 3.

**Depois, a frase.** Para cada gráfico, uma frase com número e unidade, escrita **sem olhar** o desenho: "A está 1 ponto abaixo do contrato, o que atinge 40 pessoas em 1.000". Em seguida, ela mostra o gráfico por três segundos a um colega e pede a frase dele. Se as duas não batem em tamanho, o desenho está errado, ainda que siga todas as regras.

**Por fim, o padrão de fábrica.** Ela muda o modelo do programa para que barras nasçam em zero. É a medida mais barata da lista. Yang e colegas registraram, na época do estudo, que o Excel cortava por conta própria o eixo de barras com diferenças pequenas [@yang2021]. Confira o seu programa, na sua versão: o comportamento muda.

## A regra da casa, em meia página
A regra de uma linha virou um acordo curto. Ele está preenchido com o caso; adapte os valores.

| Item | Acordo |
|---|---|
| Barras, colunas e áreas | Começam em zero, sem exceção. Se a diferença some, troque por pontos |
| Linhas e pontos | A faixa cobre o vaivém dos últimos dois anos e a meta, com a escala escrita |
| Gráfico que se repete | Mesma faixa e mesmo formato todo mês; quem mudar avisa no título |
| Título | Diz a diferença, a unidade e de quantos casos |
| Média | Vem com a mediana e com a contagem dos casos longos |
| Dois eixos na mesma figura | Não; use dois gráficos, um sobre o outro |
| Quem não vê ou não distingue cor | Lendo só o título, entende o principal |
| Quem confere | Uma pessoa que não fez o gráfico, por três segundos |
| Exceção | Pode, com o motivo escrito ao lado |

A última linha evita que a regra vire álibi. A penúltima evita que vire carimbo. E a linha das barras é a única sem negociação, porque ali a exceção custa caro e a alternativa existe.

# linhas
## O que o estudo mais citado mostrou, e o que nunca testou
Toda discussão de gráfico chega a William Cleveland e Robert McGill, 1984. Eles propuseram uma lista de tarefas elementares do olho e a testaram. No experimento principal, 55 pessoas viram barras agrupadas e barras empilhadas, cada uma em uma folha, e disseram que porcentagem a menor era da maior. Quatro foram retiradas por não seguirem as instruções. Comparar **posições em uma escala comum** foi mais preciso do que comparar **comprimentos** soltos: nos comprimentos, o erro médio foi de 40% a 250% maior [@cleveland1984, p. 539-541].

Leia com calma o que isso diz. A barra comum, com base alinhada, foi classificada como julgamento de **posição**, e não de comprimento. Os comprimentos eram os pedaços do meio da barra empilhada, sem base comum. E o experimento não variou o começo do eixo. Quem cita o artigo para provar "barra começa em zero" cita uma obra que não fez essa pergunta.

O que ele sustenta é outra coisa, também útil: ponha a comparação importante sobre a mesma linha de base. A regra do zero vem da geometria da parte "A ideia", e os testes dela vieram décadas depois.

## As repetições confirmaram a ordem e tiraram a coroa dela
Um resultado que vira regra mundial merece ser repetido. Este foi.

**Em 2010**, Jeffrey Heer e Michael Bostock refizeram o experimento pela internet, com 50 julgamentos por gráfico. A ordem se manteve: posição melhor que comprimento. A distância entre os dois encolheu um pouco. E o ângulo não se saiu pior que o comprimento, ao contrário do que a teoria previa [@heer2010, p. 205-206].

**Em 2014**, Justin Talbot, Vidya Setlur e Anushka Anand investigaram por que as barras empilhadas e as distantes são piores. Confirmaram, em geral, a ordem [@talbot2014].

**Em 2022**, Caitlyn McColeman e colegas trocaram a tarefa. Em vez de dizer a razão entre dois valores, as pessoas viam um gráfico por menos de um segundo e o redesenhavam de memória, com 2, 4 ou 8 valores. A ordem clássica **não se manteve**, nem com dois valores. A quantidade de marcas pesou muito mais que a forma [@mccoleman2022, p. 1].

**Em 2024**, Russell Davis e colegas repetiram a tarefa original com 109 pessoas e 130.800 julgamentos, e olharam cada pessoa em separado. A ordem vale para a média. Algumas pessoas têm, com boa segurança estatística, outra ordem [@davis2024]. É a segunda metade desta aula aplicada à primeira: a regra famosa era uma média sozinha.

| Estudo | O que mudou | O que ficou de pé |
|---|---|---|
| Heer e Bostock, 2010 | O lugar: internet | A ordem posição e comprimento |
| Talbot e colegas, 2014 | A pergunta: por quê? | A ordem, em geral |
| McColeman e colegas, 2022 | A tarefa: lembrar | Pouco |
| Davis e colegas, 2024 | A análise: pessoa por pessoa | A média, e não todo mundo |

O que se leva para o trabalho: a lista de precisão é um bom começo quando a tarefa é comparar dois valores. Ela não é uma lei do olho humano. A aula [aula:precisaovisual] mostra a lista em uso.

## A tarefa muda o vencedor
Antes de todas essas repetições, David Simkin e Reid Hastie tinham dado a pista, em 1987. Eles variaram a pergunta, e não só o gráfico. Para comparar dois valores, a ordem clássica apareceu: barra simples, depois barra dividida, depois pizza. Para estimar **que parte do todo** um pedaço representa, a pizza empatou com a barra simples e venceu a dividida [@simkin1987].

Ian Spence e Stephan Lewandowsky chegaram perto do mesmo ponto em 1991. Com poucos números, houve pouca diferença entre pizza e barra, com leve vantagem da pizza em perguntas complicadas, e as duas formas foram melhores que a tabela [@spence1991]. É o contrário do que se repete em treinamentos.

Os dois estudos foram lidos por nós no resumo, e nenhum trata de eixo cortado. Entram aqui por um motivo: eles mostram desde os anos 1980 que **não existe gráfico bom sem pergunta**. A regra do zero é um caso particular dessa frase.

## O mapa da regra: onde há apoio e onde não há
Agora dá para responder à pergunta da aula com os estudos na mesa.

```svg alt="Grade: para barras, apoio forte em tamanho e porcentagem e fraco em pontos; para linhas, dividido, pouco e fraco; para medidas sem zero, nenhum" legenda="Cada quadro diz quanto a pesquisa lida aqui apoia começar em zero. Colunas: o que a pessoa vai julgar. A classificação é da aula."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">O apoio muda com a forma e a pergunta</text><text x="166" y="56" font-size="15" fill="#a9b7c6" text-anchor="middle">tamanho</text><text x="256" y="56" font-size="15" fill="#a9b7c6" text-anchor="middle">% a mais</text><text x="346" y="56" font-size="15" fill="#a9b7c6" text-anchor="middle">pontos</text><text x="16" y="96" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">barra</text><rect x="124" y="68" width="84" height="46" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="166" y="96" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">forte</text><rect x="214" y="68" width="84" height="46" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="256" y="96" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">forte</text><rect x="304" y="68" width="84" height="46" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="346" y="96" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">fraco</text><text x="16" y="150" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">linha</text><rect x="124" y="122" width="84" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="166" y="150" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">dividido</text><rect x="214" y="122" width="84" height="46" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="256" y="150" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">pouco</text><rect x="304" y="122" width="84" height="46" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="346" y="150" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">fraco</text><text x="16" y="204" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">sem zero</text><rect x="124" y="176" width="84" height="46" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="166" y="204" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">nenhum</text><rect x="214" y="176" width="84" height="46" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="256" y="204" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">nenhum</text><rect x="304" y="176" width="84" height="46" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="346" y="204" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">nenhum</text></svg>
```

| Situação | O que a pesquisa mostra | Conselho |
|---|---|---|
| Barra, impressão de tamanho | Exagero em 83,5% das pessoas, mesmo avisadas [@yang2021] | Zero |
| Barra, comparar crescimento em % | Corte além do ponto de inversão atrapalha [@long2024] | Zero |
| Barra, comparar pontos | Corte não atrapalhou a resposta [@long2024] | Zero por prudência; ponto é melhor |
| Barra com quebra desenhada | Exagera como a comum [@correll2020] | Não conte com a quebra |
| Linha, impressão de mudança | Exagera como a barra [@correll2020] | Escolha a escala pela diferença que importa |
| Linha, em uma notícia | Sem efeito claro na opinião [@driessen2022] | O texto pesa mais |
| Efeito em desvios padrão | O zero esconde; faixa de 1 a 2 desvios foi melhor [@witt2019] | Não use o zero por hábito |
| Medida sem zero natural | A regra não se aplica | Marque a referência que tem sentido |

Leia a tabela de cima para baixo. O apoio é forte onde há corpo e proporção. Some onde a pergunta é de pontos. E vira do avesso onde o efeito é pequeno perto do zero e grande perto do que importa.

O exemplo clássico é a temperatura do planeta. Uma revista publicou a média anual em um eixo que incluía o zero Fahrenheit e passava de cem graus. A linha ficou reta, e o aquecimento sumiu. Correll e colegas a usam ao lado de uma barra cortada sobre impostos: dois enganos opostos, um com o eixo cortado, outro com o eixo "completo" [@correll2020, p. 1-2]. O zero Fahrenheit, além disso, não é ausência de temperatura. É uma marca escolhida.

## Na linha, nem o zero resolve
Por que é difícil dar uma regra para linhas? Porque a linha mostra **inclinação**, e a inclinação depende também da largura do desenho.

::: teorema Qualquer subida pode ter quase qualquer inclinação
Uma série sobe $\Delta y$ em um período. O gráfico tem altura $H$, largura $W$, e o eixo cobre a faixa $R$. Para todo ângulo $\theta$ entre 0° e 90°, sem incluir os extremos, existe uma largura $W$ com que a subida é desenhada com esse ângulo, **sem mexer no começo do eixo**.
:::

::: demonstracao
A subida ocupa $\frac{\Delta y}{R} H$ na vertical e, se cobre o período inteiro, $W$ na horizontal. Então $\tan\theta = \frac{\Delta y\,H}{R\,W}$. Dado $\theta$, a tangente é um número positivo, e $W = \frac{\Delta y\,H}{R\tan\theta}$ é a largura procurada.
:::

Um eixo do zero em um quadro estreito parece uma parede. O mesmo eixo em um painel comprido parece um deserto. Quem quer dramatizar uma linha honesta não precisa cortar nada: puxa o canto da janela.

```svg alt="Duas linhas com os mesmos valores, de 60 a 72, em eixos de 0 a 100: no quadro estreito a subida é íngreme; no comprido, quase plana" legenda="Nenhum eixo foi cortado. Mudou o formato do quadro, e a subida de 12 pontos parece outra."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Os mesmos dados, os dois eixos em zero</text><path d="M50 44V194H106" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M50.0 104.0L59.3 101.0L68.7 102.5L78.0 96.5L87.3 95.0L96.7 89.0L106.0 86.0" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><text x="44" y="199" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="44" y="54" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><path d="M170 124V194H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M170.0 152.0L205.7 150.6L241.3 151.3L277.0 148.5L312.7 147.8L348.3 145.0L384.0 143.6" fill="none" stroke="#6aaeff" stroke-width="3.5"/><text x="164" y="199" font-size="15" fill="#a9b7c6" text-anchor="end">0</text><text x="164" y="134" font-size="15" fill="#a9b7c6" text-anchor="end">100</text><text x="78" y="220" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">estreito</text><text x="277" y="220" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">comprido</text></svg>
```

Cleveland enfrentou o problema com um critério: ajustar a proporção do quadro para que os segmentos fiquem, em média, perto de 45 graus, em que as inclinações se distinguem melhor. Heer e Maneesh Agrawala estenderam a técnica para séries com várias escalas de tempo [@heer2006]. Isso ajuda a **ver** variações. Não diz se elas importam.

Para reuniões, a saída desta aula é mais modesta. Use sempre o mesmo formato para a mesma série. Trave a escala entre um mês e outro. Desenhe a linha da meta. Com o quadro fixo, o olho aprende o que é um mês normal, e a inclinação de hoje passa a ter comparação.

## Quando não existe zero para começar
Há três casos em que a regra não tem onde se apoiar.

**Escalas de intervalo.** Vinte graus não são "o dobro" de dez. O zero Celsius é o congelamento da água. Desenhe pontos ou linha, com uma referência que diga algo: a média histórica, a temperatura do corpo sadio.

**Escalas de nota.** Em uma pesquisa de satisfação de 1 a 5, a barra que sai do zero já exagera a base: ninguém pode dar zero. A barra que sai do 1 desenha 4,2 como "3,2 de altura". Melhor que as duas: mostrar quantas pessoas deram cada nota. A média de notas esconde o grupo que deu 1.

**Escala logarítmica.** Nela, cada passo multiplica. O zero não cabe, porque nenhum número de divisões chega a ele. É o eixo certo quando a pergunta é de crescimento proporcional. E é o eixo que mais confunde: em um experimento com cerca de 2 mil pessoas nos Estados Unidos, em abril de 2020, quem viu as mortes por Covid-19 em escala logarítmica entendeu pior a evolução, previu pior a semana seguinte e teve preferências de política diferentes de quem viu a escala comum [@romano2020]. Os autores citam outro estudo, com canadenses, que não achou efeito. O manual do ONS recomenda evitá-la, a não ser que falte outro modo de mostrar o dado [@ons].

## Quando as pessoas correlacionam no olho
O corte tem um primo nas nuvens de pontos. Cleveland, Persi Diaconis e McGill mostraram a mesma nuvem em quadros com escalas diferentes. Quando as escalas eram aumentadas e a nuvem ficava pequena no centro do quadro, as pessoas julgavam as duas medidas **mais** ligadas [@cleveland1982]. Os dados e a correlação eram os mesmos.

O espaço vazio, que nas barras acalma, aqui convence. "Mostrar mais contexto" não é neutro em lugar nenhum.

## O que uma média garante
A segunda metade da aula também tem o seu teorema. A média de oito minutos não descreve ninguém. Ela garante alguma coisa?

::: teorema A mediana nunca se afasta da média mais que um desvio padrão
Para qualquer conjunto de números, com média $\mu$, mediana $m$ e desvio padrão $\sigma$, vale $|\mu - m| \le \sigma$.
:::

::: demonstracao
Escreva $E$ para "média de". Temos $|\mu - m| = |E(X - m)| \le E|X - m|$. A mediana é o ponto que torna mínima a média das distâncias, logo $E|X - m| \le E|X - \mu|$. Por fim, o quadrado de uma média nunca passa da média dos quadrados: $(E|X-\mu|)^2 \le E(X-\mu)^2 = \sigma^2$. Juntando as três, $|\mu - m| \le \sigma$.
:::

No painel, a média é 8, a mediana, 4 e o desvio, 6,9. A distância, 4, cabe. O teorema tem um uso prático: **média e desvio próximos em tamanho são um alarme**. Se o desvio é quase tão grande quanto a média, em uma medida que não pode ser negativa, a mediana pode estar longe, e "típico" virou uma palavra perigosa.

O desvio, porém, também não conta a forma.

```python rodar
from statistics import mean, median, pstdev

filas = {
    "a da aula": [4, 4, 4, 4, 4, 4, 20, 20],
    "metade e metade": [1, 1, 1, 1, 15, 15, 15, 15],
    "espalhada": [0, 2, 2, 5, 7, 11, 17, 20],
    "um caso só": [5, 5, 5, 5, 6, 6, 6, 26],
}
print("fila              média  desvio  mediana  passam de 10")
for nome, f in filas.items():
    longos = sum(x > 10 for x in f)
    print(f"{nome:16}{mean(f):7.1f}{pstdev(f):8.1f}{median(f):9.1f}{longos:8} de 8")
```

Quatro filas, a mesma média e desvios quase iguais. Na primeira, dois casos longos. Na segunda, metade termina em 1 minuto e metade leva 15. Na quarta, um único caso puxa tudo. Cada uma pede uma decisão: tratar os longos à parte, separar dois serviços, entender uma exceção. O painel com "8 ± 7" mandaria fazer a mesma coisa em todas. Justin Matejka e George Fitzmaurice, citados na primeira passada, levaram isso ao extremo: criaram um método que fabrica conjuntos assim com o desenho que se quiser [@matejka2017].

## A barra de média junta os dois problemas
A barra é boa para contagem. A pilha de caixas tem oito caixas, e a barra vai até oito. A barra de média usa o mesmo objeto para dizer outra coisa: a ponta é um ponto de equilíbrio, e os dados estão dos dois lados. Foi isso que uma em cada cinco pessoas desenhou errado no estudo de Kerns e Wilmer [@kerns2021].

```svg alt="À esquerda, barra feita de oito caixas empilhadas; à direita, barra de média com altura 8, seis pontos em 4 e dois em 20" legenda="As duas barras valem 8. Na da esquerda, a ponta é o fim da pilha. Na da direita, os casos, em amarelo, ficam abaixo e muito acima dela."
<svg viewBox="0 0 400 246" font-family="system-ui"><rect width="400" height="246" fill="#0f1419"/><text x="100" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">contagem</text><text x="300" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">média</text><path d="M30 206H170" stroke="#a9b7c6" stroke-width="2"/><path d="M230 206H370" stroke="#a9b7c6" stroke-width="2"/><rect x="72" y="189" width="56" height="15" rx="3" fill="#6aaeff"/><rect x="72" y="172" width="56" height="15" rx="3" fill="#6aaeff"/><rect x="72" y="155" width="56" height="15" rx="3" fill="#6aaeff"/><rect x="72" y="138" width="56" height="15" rx="3" fill="#6aaeff"/><rect x="72" y="121" width="56" height="15" rx="3" fill="#6aaeff"/><rect x="72" y="104" width="56" height="15" rx="3" fill="#6aaeff"/><rect x="72" y="87" width="56" height="15" rx="3" fill="#6aaeff"/><rect x="72" y="70" width="56" height="15" rx="3" fill="#6aaeff"/><text x="140" y="82" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">8</text><rect x="272" y="153.2" width="56" height="52.8" rx="3" fill="#6aaeff" opacity="0.4"/><circle cx="280" cy="179.6" r="5" fill="#facc15"/><circle cx="288" cy="179.6" r="5" fill="#facc15"/><circle cx="296" cy="179.6" r="5" fill="#facc15"/><circle cx="304" cy="179.6" r="5" fill="#facc15"/><circle cx="312" cy="179.6" r="5" fill="#facc15"/><circle cx="320" cy="179.6" r="5" fill="#facc15"/><circle cx="290" cy="74.0" r="5" fill="#facc15"/><circle cx="310" cy="74.0" r="5" fill="#facc15"/><text x="340" y="158.2" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">8</text><text x="340" y="184.6" font-size="15" fill="#facc15" text-anchor="start">4 min</text><text x="340" y="79" font-size="15" fill="#facc15" text-anchor="start">20 min</text><text x="100" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">tudo cabe dentro</text><text x="300" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">ninguém está na ponta</text></svg>
```

O hábito é forte até onde deveria ser fraco. Tracey Weissgerber e colegas leram os 703 artigos publicados em três meses nas principais revistas de fisiologia. Em 85,6% havia ao menos um gráfico de barras para dados contínuos. Só 13,4% mostravam os pontos, 8% um histograma e 5,3% um gráfico de caixa [@weissgerber2015]. As amostras eram pequenas, e mostrar todos os pontos caberia na mesma figura.

E a regra do zero? Para uma barra de média, ela resolve a proporção e deixa o engano principal. A saída é trocar a barra por pontos: cada caso um ponto, e um traço na mediana. Com oito atendimentos, cabe. Com oito mil, use faixas, como "metade termina em até 4 minutos; um em cada quatro passa de 15".

## O risquinho em cima da barra diz duas coisas opostas
Muitas barras de média trazem um traço vertical na ponta, a barra de erro. Ela parece resolver o problema da forma. Antes, pergunte **o que** ela mede.

O **desvio padrão** diz quanto os casos variam. O **erro padrão** diz quanto a média mudaria se a coleta fosse repetida. O segundo é o primeiro dividido pela raiz do número de casos. Com os oito atendimentos, o desvio estimado é 7,4 minutos e o erro padrão, 2,6. Com oitocentos atendimentos da mesma forma, o desvio continua perto de 7, e o erro padrão cai para 0,25.

O risquinho encolheu quase trinta vezes. Os atendimentos continuam tão desiguais quanto antes: um quarto deles leva 20 minutos. Quem lê o traço curto como "todos perto de 8" entendeu o contrário.

No levantamento de Weissgerber, dos artigos com barras, 77,6% usavam o erro padrão e 15,3%, o desvio [@weissgerber2015]. A escolha dá o traço menor e a figura mais limpa. Para uma reunião, evite os dois sozinhos. Se a pergunta é "a média é confiável?", escreva a faixa em palavras. Se é "o que espera a próxima pessoa que ligar?", mostre os casos.

## Quando a média não mexe e todo mundo mexeu
Há um corte ainda mais fundo que o da média: a **mudança da média**. Dez pessoas usavam em média 10 minutos em uma tarefa. Depois de uma tela nova, a média continua em 10. O relatório diz "sem efeito".

| | Antes | Depois | Mudança |
|---|---|---|---|
| Cinco pessoas que usam teclado | 12 | 8 | −4 |
| Cinco pessoas que usam leitor de tela | 8 | 12 | +4 |
| Média das dez | 10 | 10 | 0 |

A tela ajudou metade e atrapalhou metade. Duas barras de média, do zero, da mesma altura, contam que nada aconteceu. Os números são inventados. Weissgerber e colegas mostram o mesmo problema com dados pareados: a barra faz as medidas parecerem independentes e não diz se a mudança foi a mesma em cada caso, enquanto um traço por pessoa, ligando antes e depois, revela na hora quem melhorou e quem piorou [@weissgerber2015].

O traço por pessoa é o desenho mais barato e mais esquecido das avaliações internas. Ele exige que o dado guarde **quem é quem** antes e depois, e por isso precisa ser pedido no começo do projeto, com o cuidado devido aos dados de pessoas. Separar por grupo sem conhecer as pessoas é o assunto de [aula:lermetrica].

# quebre
## O Tesouro que começou a inflação em 8%
Em fevereiro de 2023, o Tesouro britânico publicou em rede social um gráfico de barras com a inflação anual de outubro de 2022 a janeiro de 2023. O eixo começava em 8%. Doze dias depois, o diretor-geral do órgão que fiscaliza as estatísticas oficiais escreveu ao Tesouro: a figura dava uma impressão enganosa do tamanho da desaceleração [@osr2023].

Pela conta desta aula, para uma inflação na casa dos 10%, um eixo em 8% multiplica a queda desenhada por cinco. O número 10 é nosso, para a ilustração.

A carta tem um segundo argumento, menos citado e mais interessante. O governo tinha prometido **cortar a inflação pela metade** no ano. Com o eixo em 8%, a meta ficava **fora do quadro**. O gráfico era de pouca serventia para mostrar o avanço em direção a ela. A regra do zero não foi defendida como etiqueta: a parte cortada continha a informação que o próprio texto usava.

Poucos meses antes, o presidente da autoridade de estatística respondera a um deputado sobre um gráfico de linhas do Ministério da Saúde com o salário de enfermeiras e enfermeiros, com eixo a partir de cerca de 20 mil libras. Chamou a figura de representação ruim e enganosa. Além do eixo, as linhas pareciam desenhadas à mão, e o aumento de quem começa a carreira saía maior do que os dados permitiam [@uksa2022]. E ele recusou parte da queixa: usar valores sem descontar a inflação é uma escolha discutível, e não um erro do desenho.

::: exemplo O que as duas cartas ensinam a quem revisa
**Diga o que o desenho faz, e não o que a pessoa quis.** Nenhuma das duas cartas acusa alguém de mentir.
**Separe o eixo do resto.** Escolha de período, valor nominal ou real e desenho são três conversas.
**Aponte o que ficou fora do quadro.** É mais convincente do que citar a regra.
**Chame quem entende antes, e não depois.** As duas cartas lembram que a comunicação deve consultar a chefia de estatística antes de publicar.
:::

O caso também mostra um limite. As cartas saíram porque existe um órgão com esse papel. Em uma empresa, quem escreve ao diretor para dizer que o gráfico dele engana? O roteiro de "Dizer sem acusar", mais abaixo, foi feito para isso.

## Relatórios anuais erram a favor da casa
Beattie e Jones examinaram os relatórios de 1989 de 240 grandes empresas britânicas. Dos 465 gráficos com os principais números financeiros, 142, ou 30%, tinham distorção acima de 5%. Dos distorcidos, 103 aumentavam a tendência e 39 a diminuíam. Na média de todos, o exagero era de 10,7% [@beattie1992, p. 291 e 298]. Empresas com bom desempenho usavam mais gráficos.

A causa mais comum surpreende: **não era o eixo cortado**. Era a altura das colunas fora de proporção, sem motivo visível, quase sempre em gráficos sem escala nem linhas de grade [@beattie1992, p. 298]. Quem procura só o começo do eixo perde o caso mais frequente. Antes de perguntar onde o eixo começa, pergunte se há eixo.

No Brasil, Beatriz López Nuñez coletou à mão os gráficos dos relatórios de 57 empresas do índice da bolsa em 2014. Encontrou distorções favoráveis às empresas e mais chance de distorção onde o desempenho e a governança eram piores [@lopeznunez2016]. É uma associação em um ano. Não mostra que alguém ordenou o exagero. Mostra que o erro não é sorteado: ele pende para o lado de quem publica.

Uma tese da PUC-Rio de 2026 olhou o outro lado, o de quem lê. Com rastreamento do olhar, Emanuelle Avila mostrou notícias com o título e o gráfico em escala proporcional ou manipulada. Os efeitos no olhar foram sutis. Mesmo assim, os leitores julgaram os gráficos proporcionais mais coerentes com o título, sobretudo quando o título era neutro [@avila2026]. Sinal de que algo é percebido, e de que um título enfático pode encobrir o que se percebeu.

## O estudo que diz "menos enganoso do que se esperava"
Jannetje Driessen e colegas fizeram um experimento com 247 pessoas, sorteadas entre uma linha normal e uma cortada, sobre uma ave fictícia. Metade leu que a ave estava ameaçada; metade, que era uma praga. Conclusão do resumo: só a história importou para a opinião; o corte não teve efeito, nem na estimativa do aumento [@driessen2022].

O título é um alívio para quem corta eixos. Vale abrir as tabelas.

| Aumento estimado (o certo, segundo a análise, era cerca de 16%) | Eixo inteiro | Eixo cortado |
|---|---|---|
| História da praga | 21,5% | 29,2% |
| História da ave ameaçada | 17,3% | 28,4% |

Com o eixo cortado, as pessoas estimaram de 8 a 11 pontos a mais. No modelo estatístico simples, a diferença é de 9,1 pontos, com intervalo de 5,9 a 12,4. Ela só "desaparece" quando os autores acrescentam o nível de leitura de gráficos e a combinação dele com o tipo de eixo.

Por que desapareceria? Esta leitura é da aula, e não do estudo. Quando um modelo inclui a combinação de duas variáveis, o número da linha "tipo de gráfico" passa a significar o efeito **para quem tirou zero no teste de leitura**. O intervalo dele cresce muito, de −6,9 a 18,2, porque quase ninguém está nesse ponto. Não achar significância aí é diferente de não haver efeito. Na opinião, a diferença foi pequena mesmo na conta simples: 0,25 em uma escala de 1 a 5.

O que o estudo sustenta bem: o **enredo** pesou muito mais que o eixo na opinião, 1,86 ponto contra 0,25. O que ele não sustenta: "pode cortar". Os próprios autores terminam dizendo isso.

::: debate Quem exagera o problema dos eixos?
**Para Yang e colegas**, o efeito é persistente, aparece em quase todos e pede uma norma: barras não se cortam [@yang2021]. **Para Correll e colegas**, o exagero existe em toda forma, e por isso não há desenho neutro: quem faz o gráfico é responsável pelo tamanho que escolheu mostrar [@correll2020, p. 10]. **Para Driessen e colegas**, em contexto real a história domina [@driessen2022]. **Para Witt**, o zero é que costuma enganar em ciência [@witt2019].

Os quatro cabem juntos quando se diz o que cada um mediu: impressão de tamanho, impressão em barras e linhas, opinião sobre uma notícia, classificação de efeitos padronizados. A discordância real é de conselho. Yang quer uma regra, porque regra protege leitor distraído. Correll quer julgamento, porque a regra dá álibi a quem engana sem cortar.
:::

## O engano mais comum pode estar fora do desenho
Leo Yu-Ho Lo e colegas juntaram 1.143 imagens apontadas na internet como enganosas e classificaram 74 tipos de problema. O eixo cortado foi o **primeiro** da lista [@lo2022, p. 4]. Parece encerrar o assunto.

Maxim Lisnic e colegas partiram de outro lugar. Em vez de gráficos já acusados, tomaram 9.958 postagens com gráficos sobre a Covid-19. Só 1,2% tinha eixo cortado. E os desenhos fora das regras eram tão comuns nas postagens com desinformação quanto nas neutras. O que enganava eram raciocínios: escolher o período a dedo, fixar um limite arbitrário, concluir causa [@lisnic2023, p. 1-5].

Os dois estudos medem coisas diferentes. O primeiro diz do que as pessoas **reclamam**. O segundo, o que **circula**. Aprendemos a procurar eixo cortado, e achamos eixo cortado. Onde se olha decide o que se conta, e [aula:taxabase] mostra quanto isso pesa.

Isso muda a rotina de Débora. Depois de conferir o eixo, faltam três perguntas que nenhum programa de gráficos faz: por que a série começa neste mês? Quem ficou fora da conta? O título afirma mais do que o desenho mostra?

## Como enganar com o eixo começando em zero
A lista serve para revisar gráficos, e não para fazê-los. Todos os casos abaixo passam na regra.

- **Esmagar.** Uma falha que subiu de 0,1% para 0,4% em um eixo de 0 a 100%. A quadruplicação some.
- **Alargar.** Uma linha honesta em um quadro comprido, para que a queda pareça uma planície.
- **Trocar a medida.** Mostrar os 98% de acerto quando a conversa é sobre os 2% que esperaram.
- **Acumular.** Um total que só sobe, mesmo no mês em que ninguém comprou.
- **Resumir.** Uma barra de média, do zero, com dois públicos opostos dentro dela.
- **Pôr dois eixos.** Duas linhas, cada uma com a sua escala. As duas começam em zero, e quem desenha escolhe onde elas se cruzam.

Se a regra do zero vira o único teste, ela aprova os seis. Por essa razão o método de Débora termina com a frase do colega, e não com a conferência do eixo.

## Ensinar a desconfiar funciona quanto?
Se avisar não elimina o exagero, vale a pena treinar? A pergunta certa é: treinar **o quê**?

Lily Ge, Yuan Cui e Matthew Kay construíram um teste para medir se a pessoa percebe armadilhas em gráficos, com 45 questões e 497 participantes. As armadilhas vão do eixo cortado ao período escolhido a dedo e à conta que esqueceu a população. Nas respostas abertas do estudo preliminar, a grande maioria de quem caiu explicou o próprio raciocínio **sem notar** a armadilha [@ge2023, p. 10]. Perguntar "você entendeu?" não teria revelado nada. O teste foi feito para a pessoa poder responder "não dá para saber", opção que quase nenhum painel de empresa oferece.

Em Pernambuco, a tese de Carlos Lopes seguiu outro caminho: em vez de uma lista de truques, dez horas de discussão, em sete encontros, sobre notícias e gráficos controversos, com duas turmas do segundo ano do ensino médio. Os estudantes precisavam defender e contestar leituras. A tese relata indícios de avanço na identificação de distorções de escala e de omissões, e registra que nem todos os argumentos chegaram a níveis complexos [@lopes2026]. É uma pesquisa qualitativa, sem grupo de comparação.

As duas obras apontam para o mesmo lugar. Reconhecer o eixo cortado é um reflexo que se aprende em um minuto e falha sob pressa. Perguntar "o que ficou de fora?" é um hábito, e hábito se treina discutindo gráficos reais, com alguém que discorda. O desenho de um programa assim é assunto de [aula:letramento]; aqui fica o conselho para uma reunião: antes de comentar um gráfico importante, dê trinta segundos para cada pessoa escrever o que ele **não** mostra.

## Ninguém cabe na cabine média
Em 1950, a Força Aérea dos Estados Unidos mediu mais de 4 mil aviadores. O tenente Gilbert Daniels escolheu dez medidas úteis para roupas e perguntou quantos homens eram "aproximadamente médios" em todas. Foi generoso: contou como médio quem estivesse perto dos 30% centrais de cada medida.

Dos 4.063, 1.055 tinham altura média. Desses, 302 tinham também o peito médio. Depois 143, 73, 28, 12, 6, 3, 2. Na décima medida, **zero** [@daniels1952, p. 3]. O relatório de 1952 conclui que o homem médio é um conceito enganoso para projetar qualquer coisa, sobretudo quando há mais de uma dimensão.

```svg alt="Barras decrescentes: 4.063 homens, 1.055 com altura média, 302, 143, 73, 28 e, com dez medidas, zero" legenda="Cada linha mantém só quem também é médio na medida seguinte. Foram omitidas quatro medidas entre 28 e zero. Dados de Daniels, 1952."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Quantos ainda são médios em tudo</text><text x="140" y="58" font-size="15" fill="#a9b7c6" text-anchor="end">todos</text><rect x="150" y="40" width="190" height="24" rx="3" fill="#6aaeff"/><text x="348" y="58" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">4.063</text><text x="140" y="90" font-size="15" fill="#a9b7c6" text-anchor="end">altura</text><rect x="150" y="72" width="49.3355" height="24" rx="3" fill="#6aaeff"/><text x="207.335" y="90" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">1.055</text><text x="140" y="122" font-size="15" fill="#a9b7c6" text-anchor="end">e peito</text><rect x="150" y="104" width="14.1226" height="24" rx="3" fill="#6aaeff"/><text x="172.123" y="122" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">302</text><text x="140" y="154" font-size="15" fill="#a9b7c6" text-anchor="end">e manga</text><rect x="150" y="136" width="6.68718" height="24" rx="3" fill="#6aaeff"/><text x="164.687" y="154" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">143</text><text x="140" y="186" font-size="15" fill="#a9b7c6" text-anchor="end">e entrepernas</text><rect x="150" y="168" width="3.41373" height="24" rx="3" fill="#6aaeff"/><text x="161.414" y="186" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">73</text><text x="140" y="218" font-size="15" fill="#a9b7c6" text-anchor="end">e tronco</text><rect x="150" y="200" width="2" height="24" rx="3" fill="#6aaeff"/><text x="159.309" y="218" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">28</text><text x="140" y="250" font-size="15" fill="#a9b7c6" text-anchor="end">dez medidas</text><text x="158" y="250" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">0 pessoas</text></svg>
```

O resultado não depende de aviadores. Se cada medida separa um quarto das pessoas, e as medidas não andam perfeitamente juntas, cada nova exigência corta o grupo. O "cliente típico", com idade média, renda média, uso médio e tempo médio, provavelmente não está na sua base. Um serviço desenhado para ele fica um pouco errado para todos.

O remédio de Daniels também serve: projete para uma **faixa**. Ele dá o exemplo de uma porta. Feita para a altura média, obriga metade das pessoas a se abaixar. Feita para 95%, quase todos passam. Tempo de espera, tamanho de letra e limite de cartão são portas.

::: limite O que esse relatório é
Uma nota técnica curta, com homens de uma só força, em 1950. O próprio autor diz que a definição de "aproximadamente médio" é arbitrária. O número zero mudaria com outra faixa. A direção, não.
:::

## A meta sobre a média castiga quem demora
O painel quer baixar a média de 8 para 7 minutos. Há dois caminhos aritméticos. O primeiro reduz os seis curtos de 4 para menos de 3 minutos. O segundo corta os dois longos de 20 para 16. Os dois tiram 8 minutos do total de 64.

O segundo é mais tentador: mexe com duas pessoas, e não com seis. São justamente as que têm o caso difícil. Quem atende aprende a encerrar, a transferir, a pedir que liguem de novo. O caso volta como **mais um atendimento curto**, e a média cai outra vez. O painel comemora. Como um número muda de sentido quando vira meta está em [aula:goodhart].

Mostre a forma, e a meta muda de assunto. "Dois em cada oito casos passam de 15 minutos: o que eles têm em comum?" é uma pergunta sobre o trabalho. "A média está em 8" é uma pergunta sobre pressa.

E planejar a equipe pela média erra para menos. Filas dependem também do quanto os tempos variam: com os mesmos 8 minutos de média, atendimentos muito desiguais formam filas maiores que atendimentos iguais. A conta está em [aula:littleproc].

## Quem paga pelo exagero
No caso da operadora, o desenho quase custou o bônus de uma equipe. Vale seguir a conta de quem ganha e de quem perde, porque ela explica por que o erro sobrevive. Esta seção é leitura da aula.

**Quem apresenta** ganha atenção. Uma diferença que parece o triplo prende a sala; duas barras iguais a fazem olhar o telefone. O exagero é premiado na hora, e a correção, se vier, vem por e-mail.

**Quem decide** recebe uma clareza falsa e gosta dela. Ivo riu quando viu o eixo inteiro. Em outra sala, alguém teria defendido a decisão já tomada.

**Quem é medido** paga. E, ao se defender, parece dar desculpa, como Sônia. O número estava do lado dela, e o desenho, contra. A desvantagem é maior para quem tem menos lugar à mesa: a equipe terceirizada, o turno da noite, quem não foi convidado e saberá do gráfico pelo resultado.

**Quem poderia conferir** nem sempre se sente autorizado. Beattie e Jones terminaram o estudo pedindo que a responsabilidade de auditores e diretores sobre os gráficos fosse escrita com clareza [@beattie1992, p. 291]. Em 1992, os números do balanço eram auditados, e o desenho deles, terra de ninguém.

Daí uma regra de justiça, mais importante que a do zero: **quem será julgado por um gráfico deve vê-lo antes da sala**. Custa um e-mail. Teria poupado a reunião inteira.

## Dizer sem acusar
O recado da primeira passada tem quatro peças, e a ordem importa. Uma versão para chefes:

1. **O efeito no leitor.** "Mostrei a figura a duas pessoas por três segundos. As duas disseram que A é muito pior."
2. **O número.** "São 2 pontos, 20 chamados em cada 1.000."
3. **A saída pronta.** "Fiz esta versão. O título já diz a diferença."
4. **O risco para quem apresenta.** "Se alguém perguntar pelo eixo na reunião, a conversa vira o eixo."

Repare no que ficou de fora: "enganoso", "manipulado", "regra". Quase sempre é o padrão do programa ou a pressa. Quando não for, a frase continua servindo, porque obriga a pessoa a escolher entre a versão boa e uma explicação.

# agora
## Exercícios, do fator à demonstração
::: exercicio 1. O fator de um gráfico
Duas barras valem 40 e 44, e o eixo começa em 36. Quantas vezes a segunda parece a primeira? Qual é o fator de exagero? Onde o eixo deveria começar para a segunda parecer 25% maior?
:::

::: solucao
As alturas são 4 e 8: a segunda parece o dobro. O fator é $40/(40-36) = 10$: um aumento real de 10% vira 100%. Para parecer 25% maior, $\frac{4}{40-t} = 0{,}25$, logo $40 - t = 16$ e $t = 24$. Repare que "25%" também seria um exagero, de 2,5 vezes.
:::

::: exercicio 2. O zero é obrigatório?
Decida e justifique em uma frase: (a) barras com vendas de quatro lojas; (b) linha da temperatura de uma vacina na geladeira, que deve ficar entre 2 °C e 8 °C; (c) pontos com o tempo de prova de vinte corredoras; (d) barras com a nota média de um curso, de 1 a 5; (e) área com o número de alunos por ano.
:::

::: solucao
(a) Sim: a barra pergunta "quantas vezes?". (b) Não: o que importa é a faixa de 2 a 8, e ela deve estar desenhada. (c) Não: interessa quem chegou antes e por quanto; escreva a escala. (d) O zero não existe na escala, e a média esconde quem deu 1; mostre quantas pessoas deram cada nota, em barras que começam em zero **pessoas**. (e) Sim: a área é corpo, e cortar a base muda o tamanho.
:::

::: exercicio 3. Quem cresceu mais?
O curso A foi de 80 para 92 alunos. O B, de 50 para 56. Quem cresceu mais em alunos e em porcentagem? A partir de que começo de eixo as barras de B parecem crescer mais?
:::

::: solucao
A cresceu 12 alunos e 15%. B, 6 alunos e 12%. O ponto é $t = \frac{80 \times 6 - 50 \times 12}{6 - 12} = \frac{-120}{-6} = 20$. Confira: em 20, as barras crescem $12/60$ e $6/30$, ambas 20%. Acima disso, B parece ganhar. Um eixo em 40, que muitos programas escolheriam para "aproveitar o espaço", mostra 30% contra 60%.
:::

::: exercicio 4. O mesmo fato, dois começos honestos
Um filtro reduziu as peças defeituosas de 3% para 1,5%. Escreva dois títulos verdadeiros, um que faça o resultado parecer enorme e outro que o faça parecer nulo. Depois escreva o que você publicaria.
:::

::: solucao
"Defeitos caem pela metade." "Peças boas vão de 97% para 98,5%." Os dois cabem em barras a partir do zero. Para publicar: "De cada 1.000 peças, os defeitos caíram de 30 para 15". Traz os dois tamanhos, o relativo e o absoluto, e deixa a pessoa multiplicar pela própria produção. Falta dizer quantas peças foram contadas.
:::

::: exercicio 5. Desconfie de "típico"
Dez entregas levaram 2, 2, 2, 2, 2, 2, 2, 30, 30 e 30 minutos. Calcule média, mediana e desvio padrão. Verifique o teorema da mediana. Escreva a frase do painel.
:::

::: solucao
Média: $104/10 = 10{,}4$. Mediana: 2. Desvio: cerca de 12,8. A distância, 8,4, é menor que 12,8, como o teorema exige. O desvio maior que a média já era o alarme. Frase: "sete em cada dez entregas levam 2 minutos; três levam 30". Nenhuma levou perto de 10.
:::

::: exercicio 6. Demonstre: qualquer exagero tem o seu eixo
Duas barras valem $0 < a < b$. Mostre que, para todo $r > b/a$, existe um único começo de eixo $t$ entre 0 e $a$ com que a segunda barra parece $r$ vezes a primeira. Use o resultado para achar o eixo do slide de Débora.
:::

::: solucao
Queremos $\frac{b-t}{a-t} = r$, isto é, $b - t = ra - rt$, ou $t(r-1) = ra - b$. Como $r > b/a > 1$, dá para dividir: $t = \frac{ra - b}{r-1}$, e a solução é única. Ela é positiva, porque $ra > b$. E é menor que $a$, porque $ra - b < ra - a = a(r-1)$, já que $b > a$.

Para $a = 96$, $b = 98$ e $r = 3$: $t = (288 - 98)/2 = 95$. A moral: escolher o eixo **é** escolher a razão que a pessoa verá. Não existe corte "só para aproveitar o espaço".
:::

::: exercicio 7. Demonstre: o que uma média proíbe
Uma medida não pode ser negativa e tem média $\mu$. Mostre que no máximo uma fração $\mu/c$ dos casos chega a $c$ ou mais. Aplique ao painel com $c = 20$ e diga por que o resultado não substitui a contagem.
:::

::: solucao
Seja $q$ a fração dos casos que valem $c$ ou mais. A média soma todos os casos. Os que chegam a $c$ contribuem com pelo menos $qc$, e os outros, com zero ou mais. Logo $\mu \ge qc$, e $q \le \mu/c$.

Com média 8 e $c = 20$, no máximo 40% dos atendimentos chegam a 20 minutos. No painel foram 25%. O limite vale para qualquer forma, e por isso é folgado: ele diz o que é impossível, e não o que aconteceu. É desigualdade conhecida com o nome de Markov.
:::

## Um caso de qualificação: o cartaz dos ônibus
O caso é inventado. A prefeitura de Serra Alta contrata duas empresas de ônibus. "Pontual" quer dizer até 5 minutos de atraso, e o contrato multa quem fica abaixo de 85% no mês. Na sexta-feira, um cartaz vai para todos os pontos. Você recebe o rascunho.

**Figura 1.** Barras com eixo a partir de 80: Azul, 88%; Verde, 84%. Título: "Azul é duas vezes mais pontual".

**Figura 2.** Uma barra por empresa, com o atraso médio: 6 minutos nas duas. Título: "Atraso é igual nas duas".

**Figura 3.** Linha da pontualidade da cidade em 12 meses, com eixo de 80 a 90, subindo de 84 para 86. Título: "Melhora histórica".

**Da planilha.** Em cada 100 viagens da Azul, 88 atrasaram 3 minutos e 12 atrasaram 28. Em cada 100 da Verde, 84 atrasaram 5 minutos, 12 atrasaram 11 e 4 atrasaram 12. A Azul fez 4.000 viagens no mês; a Verde, 1.000. Todas foram registradas. Nos últimos dois anos, a pontualidade da cidade variou entre 82% e 87%.

**De quem pediu.** O secretário quer mostrar serviço. A Verde ameaça ir à Justiça se o cartaz a prejudicar. Uma associação de moradores diz que o problema é a linha noturna da Azul.

Escreva o parecer: o que está errado em cada figura, o cartaz que você publicaria e o que não pode ser afirmado.

::: solucao Uma resposta defensável, comentada
**Figura 1.** As alturas são 8 e 4, e daí saiu o "duas vezes". O fator é 21. A razão verdadeira é 1,05. O título repete o desenho, e não o dado. Com zero, a diferença some; e há uma diferença que importa, a do contrato: a Verde está 1 ponto abaixo de 85%. Use pontos em relação a 85, com o limite escrito: Azul +3, Verde −1.

**Figura 2.** O número está certo e o título, errado. As médias são iguais e as experiências, opostas. Na Verde quase todos atrasam um pouco, e o pior caso é de 12 minutos. Na Azul, a maioria espera 3 minutos, e **12 em cada 100 viagens** atrasam quase meia hora. O zero no eixo não ajudou em nada. Mostre as viagens: cem pontos por empresa, com a cor e a forma marcando mais de 10 minutos.

**Figura 3.** Linha com eixo de 80 a 90 e escala escrita pode ser publicada. O título não: 86% está dentro do vaivém de 82% a 87%. "Histórica" não se sustenta. Um título honesto: "Pontualidade em 86%; nos últimos dois anos, ficou entre 82% e 87%".

**O cartaz.** Uma frase por empresa, em pessoas. "Verde: 84 em cada 100 ônibus no horário; o contrato pede 85. Quando atrasa, chega em até 12 minutos." "Azul: 88 em cada 100 no horário. Quando atrasa, a espera passa de 25 minutos." Quem está no ponto precisa disso para decidir se espera ou se vai a pé.

**O que não se pode afirmar.** Que a linha noturna é a causa: a planilha recebida não traz o horário. Vale pedir, porque a hipótese dos moradores é específica e fácil de conferir. Que a Azul é melhor: depende de se pesar mais a frequência ou o tamanho do atraso. Que a Verde "vai melhorar" ou piorar.

**A multa.** As viagens foram todas contadas. Os 84% não são amostra de nada: são o mês. Para o contrato, está abaixo. Se a pergunta for "a Verde é, em geral, uma empresa de menos de 85%?", mil viagens deixam uma margem de uns 2,3 pontos, e a resposta é "não dá para dizer". São duas perguntas, e o jurídico responde à primeira.

**Onde uma boa resposta pode discordar.** Alguém pode recusar o cartaz com nomes de empresas, por achar que ele pune em praça pública o que o contrato pune em processo. É defensável, desde que a informação útil ao passageiro não desapareça. Alguém pode manter as barras a partir do zero para as duas, por ser o desenho mais conhecido, com a linha do contrato por cima. Também serve, se o título disser "1 ponto abaixo".
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Eixo | "Tem que começar do zero" | Calcula o fator e refaz | Mostra que o zero esconde o contrato e muda a referência |
| Média | Aceita "igual" | Mostra a distribuição | Diz quem espera e quanto, em pessoas |
| Título | Não comenta | Corrige o exagero | Separa o que o desenho diz do que o título afirma |
| Acaso | Ignora | Usa a faixa histórica | Distingue contagem completa de amostra |
| Pessoas | Escreve para o secretário | Escreve para o passageiro | Trata a queixa dos moradores como hipótese a testar |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em gráficos de uma empresa de verdade, travar a escala entre os meses reduz as reuniões convocadas por variação normal?

**Por que falta.** Os estudos desta aula medem impressão ou leitura logo depois de ver a figura. Correll e colegas deixam a decisão para trabalhos futuros [@correll2020, p. 10].

**Método.** Seis painéis mensais, sorteados em dois grupos. Em um, o programa ajusta a escala a cada mês, como hoje. No outro, a escala fica travada em uma faixa que cobre dois anos, com a meta desenhada. Depois de três meses, os grupos trocam.

**Dado.** Pedidos de explicação por painel e por mês, e quantos correspondiam a variação fora do vaivém histórico, julgados por alguém que não sabe o grupo.

**Ameaças à validade.** Seis painéis são poucos. As pessoas comentam entre si. A novidade chama atenção nos primeiros meses. Registre antes a diferença que importaria.

**O que mudaria a conclusão.** Se os pedidos à toa não caírem, o problema não estava no eixo: estava na cultura de pedir explicação a cada descida.

# lembrar
## Onde a regra tem apoio, em seis linhas
**Provado.** Só o eixo em zero mantém a razão entre valores. O corte mantém ordem, igualdade e comparação entre diferenças. O exagero relativo é $a/(a-t)$.

**Bem medido.** Barras cortadas aumentam a impressão de diferença em quase todo mundo, e o aviso reduz sem eliminar [@yang2021].

**Medido em poucas pessoas.** Linhas cortadas exageram tanto quanto barras, e a quebra desenhada não ajuda [@correll2020]. O zero esconde efeitos medidos em desvios padrão [@witt2019].

**Medido e discutido.** Em contexto de notícia, a história pesa mais que o eixo [@driessen2022]. Em tarefas com resposta certa, só o corte que inverte a relação derruba o acerto [@long2024].

**Sem apoio.** "Todo gráfico começa do zero", para linhas, temperaturas, notas e logaritmos. E "em linha pode à vontade", também.

**Opinião desta aula.** Para barra, mantenha a regra sem exceção: ela é barata, protege o leitor apressado e tem saída, que é trocar por pontos.

## Três perguntas em aberto e como investigar cada uma
::: aberto O exagero muda decisões?
Yang e Correll mediram impressão; Driessen, opinião sobre um caso fictício. Não encontramos nesta busca um estudo com decisão de trabalho, dinheiro real e gráficos da própria empresa. **Método:** sorteio de versões em um painel em uso. **Ameaça:** quem decide também conhece os números de memória. **O que mudaria:** se a decisão for a mesma, o corte é problema de clareza e de confiança, e não de resultado.
:::

::: aberto Por que a linha engana como a barra?
A teoria do "corpo" previa que a linha escaparia, e o experimento de Correll não viu diferença [@correll2020]. Long e Kay citam quem defende que as duas são lidas pela distância até a base [@long2024, p. 9]. **Método:** rastrear o olhar em barras e linhas com os mesmos dados, com e sem linha de base. **Ameaça:** olhar para um lugar não prova pensar nele. **O que mudaria:** se a base guiar as duas leituras, a isenção da linha perde o fundamento.
:::

::: aberto O que serve para a pessoa que foge da média?
Davis e colegas mostram que a ordem de precisão varia entre pessoas [@davis2024]. **Método:** deixar cada pessoa escolher entre dois desenhos e comparar o acerto com o escolhido e com o imposto. **Ameaça:** escolhe-se o conhecido, e não o melhor. **O que mudaria:** se a escolha acertar, o painel deveria oferecer duas formas, e isso ajudaria também quem usa leitor de tela ou não distingue cores.
:::

## O que faria esta aula mudar de conselho
Um estudo grande que mostrasse barras cortadas, com a diferença escrita no título, lidas com a mesma impressão das inteiras, tornaria a regra das barras negociável. Um estudo que mostrasse linhas a partir do zero levando a decisões melhores em séries de negócio devolveria o zero às linhas. Hoje não temos nenhum dos dois.

## Para a segunda-feira
1. Abra o último relatório. Em cada barra, leia o número da base. Se não houver número, esse é o primeiro conserto.
2. Escreva ao lado de cada gráfico a pergunta: "quantas vezes?", "quantos pontos?" ou "passou do limite?".
3. Faça o teste dos três segundos com alguém de fora e compare a frase da pessoa com a sua.
4. Troque uma barra de média por pontos ou por duas frases com contagem.
5. Compare desvio e média. Se forem parecidos, procure os grupos.
6. Trave a escala dos gráficos que se repetem todo mês e desenhe a meta.
7. Procure "típico", "médio" e "em geral" no texto. Troque por "tantos em cada dez".

**Quando não usar isto.** Para explorar dados sozinha, corte, amplie e gire à vontade: o eixo é uma lupa, e a única pessoa que pode se enganar é você. Para dois ou três números, uma frase ou uma tabela dispensa o gráfico. E, se o prazo é de cinco minutos, faça só uma coisa: escreva a diferença, com unidade, no título.
