# ideia
## A pergunta desta aula tem três partes: quanto, com que antecedência e quem olha
A primeira passada mostrou o passo curto. Agora falta dizer o que muda quando ele não serve. "Arquitetura no ágil" junta três perguntas que as reuniões costumam misturar.

1. **O que precisa ser decidido cedo?** Depende de quanto custa mudar depois. É o assunto de [aula:emergente] e de [aula:decisao].
2. **Quanto trabalho de base fazer antes da próxima entrega, e com quanta antecedência?** É o centro desta aula.
3. **Quem olha o conjunto, e como esse trabalho aparece ao lado do resto?** Tocamos aqui no que afeta o ritmo. Os papéis estão em [aula:arqpapeis], e a coordenação de muitos times em [aula:escalaagil].

::: definicao Horizonte de preparo
O **horizonte de preparo** é o tempo entre o começo do trabalho em uma peça de base e a data em que a entrega precisa dela. Uma peça é **de base** quando quem usa o serviço não a pediu e mais de uma entrega depende dela, ou quando ela sustenta uma exigência do conjunto, como segurança ou tempo de resposta. Uma entrega está **pronta para começar** quando nenhuma peça que ela exige está faltando.
:::

A definição é da aula. Ela separa duas coisas que a palavra "antecipar" esconde. **Olhar** longe é barato: uma conversa sobre os próximos seis meses custa uma tarde. **Construir** longe é caro, porque a entrega pode mudar ou sumir. Um time pode olhar um ano e construir duas semanas. Boa parte das brigas entre arquitetura e agilidade termina quando as duas pessoas percebem que uma falava de olhar e a outra, de construir.

## O Manifesto deixou a pergunta em aberto, e cada tradição respondeu de um jeito
Os princípios de 2001 dizem que as melhores arquiteturas emergem de times que se organizam. Não dizem quanto preparar nem quando; a leitura do texto está em [aula:agil]. As respostas vieram da prática e ganharam nomes que hoje circulam sem autor.

| Nome | O que é | O que deixa sem resposta |
|---|---|---|
| Metáfora do sistema | Uma história comum que explica como as partes funcionam | O que fazer quando a metáfora falha |
| Espiga | Investigação curta, com tempo marcado, sobre um ponto desconhecido; o que se constrói nela costuma ir para o lixo | O que decidir quando o tempo acaba |
| Iteração zero | Um período de preparo antes da primeira entrega | Quando ele termina |
| Esqueleto que anda | A primeira versão que liga todas as partes, com pouquíssima função | Quanto detalhe pôr em cada parte |
| Desenho guiado por risco | Listar riscos, tratar em ordem, parar quando estão aceitáveis | O que é aceitável, e para quem |

A lista resume a revisão que Michael Waterman fez em sua tese. Ele nota que essas propostas dão pouca orientação sobre quais decisões tomar antes [@waterman2014, p. 2 e 43-44]. A própria metáfora do sistema, que estava na primeira edição do livro de Kent Beck sobre programação extrema, saiu da segunda sem substituta [@waterman2014, p. 43].

O nome mais usado em empresas grandes é a **pista de arquitetura**. Dean Leffingwell a descreveu em 2007 como a infraestrutura, existente ou planejada, suficiente para receber as exigências atuais e as previstas sem refazer demais [@diana2010, p. 9]. A imagem é boa: o avião precisa de pista antes de pousar, e a pista é construída enquanto outros voam. A frase guarda uma ambiguidade. "Previstas" até quando? Com seis semanas, é o passo curto. Com três anos, é o projeto inteiro feito antes, com nome novo.

## Três teorias que não falam de software explicam a tensão
**Aprender ou aproveitar.** Em 1991, James March descreveu organizações que dividem recursos entre explorar possibilidades novas e aproveitar certezas antigas. O argumento central é que aproveitar dá retorno mais rápido e mais certo, e por isso tende a crescer até sufocar a exploração. Bom no curto prazo, autodestrutivo no longo [@march1991]. Traduzindo para a horta: quem só amplia o canteiro que já deu certo nunca descobre que a terra do lado é melhor. A transposição para bases de software é desta aula.

**Pela raiz ou pelos ramos.** Em 1959, Charles Lindblom comparou dois modos de decidir políticas públicas. No primeiro, a pessoa lista todos os valores, todas as opções e todas as consequências, e escolhe a melhor. No segundo, compara poucas opções próximas do que já existe, escolhe valores e meios ao mesmo tempo e espera repetir o processo para sempre. Ele afirma que, em problemas complexos, o primeiro é impossível [@lindblom1959]. A frase tira a culpa de quem não consegue planejar tudo. Também tira o álibi: decidir por pequenos passos é um método, com comparação e revisão, e não ausência de decisão.

**Começar ou conseguir mudar.** Ole Hanseth e Kalle Lyytinen estudaram grandes infraestruturas de informação, com a internet como caso. Eles separam dois problemas que se empurram. O de **arranque**: a base precisa ser útil já para as primeiras pessoas, ou ninguém entra. O de **adaptação**: ela precisa aguentar usos que ninguém previu. A solução para um atrapalha o outro. A recomendação é começar simples e útil, e guardar a adaptação em partes que se trocam [@hanseth2010].

A terceira teoria é a que mais ajuda aqui. "Toda a base antes" resolve a adaptação e perde o arranque. "Nenhuma base" resolve o arranque e perde a adaptação. O passo curto da prefeitura é uma aposta de que dá para cuidar dos dois em momentos diferentes.

## Seis forças empurram o horizonte, e nenhuma delas é o tamanho
O estudo mais completo que encontramos sobre a pergunta é o de Waterman. Ele conversou com 44 pessoas de 36 organizações e construiu uma teoria a partir das falas, com o método da teoria fundamentada: a teoria sai dos dados, em vez de ser testada neles [@waterman2014, p. iii]. O resultado tem seis forças [@waterman2014, p. 105-106].

| Força | Empurra o preparo para | Pergunta para o seu time |
|---|---|---|
| Exigências instáveis | menos, e mais tarde | O que sabemos hoje ainda valerá em três meses? |
| Risco técnico | mais, e mais cedo | O que nunca fizemos antes? |
| Valor cedo | menos | Quem perde se a primeira entrega demorar? |
| Cultura do time | menos, se há confiança | A conversa resolve, ou precisamos de papel? |
| Cliente ágil | menos, se participa | Quem decide responde em um dia ou em um mês? |
| Experiência | menos, se já fizeram algo igual | Quem aqui já viu isto dar errado? |

Repare no que falta: o **tamanho**. Quase todo autor o põe na lista. Waterman discorda. Nas entrevistas, sistemas pequenos pediram muito preparo por serem complicados, e sistemas grandes e regulares pediram pouco. O que pesa é a complexidade, e o tamanho costuma ser usado como substituto dela [@waterman2014, p. 130 e 249-251]. O motivo provável é que linhas se contam, e complicação não.

::: limite O que a teoria não promete
A amostra veio de quem estava ao alcance do pesquisador, só com entrevistas, e ninguém estava na fase inicial de um projeto. Ele mesmo avisa que a teoria descreve o contexto estudado, e que em sistemas embarcados ou corporativos pode haver outras forças [@waterman2014, p. 279-280]. Ela organiza a conversa. Não calcula o número.
:::

## Vizinhos que se confundem com esta aula
**Base e plataforma.** A base existe porque uma entrega precisa. A plataforma existe como produto, com gente que a usa e pode recusá-la. Quando a base ganha usuários de outros times, ela mudou de natureza; veja [aula:plataformatime].

**Base adiada e dívida.** Deixar o pagamento para depois, porque a taxa ainda não foi votada, não é dívida: não há nada errado no que foi entregue. Fazer três cadastros é dívida, porque cada mudança fica mais cara. A diferença está em [aula:divida].

**Olhar à frente e aprovar antes.** Um comitê que examina cada desenho também acontece antes da construção. Ele responde "pode?", e o preparo responde "falta o quê?". Um time com aprovação demorada e sem preparo tem o pior dos dois.

# imagine
## O que o cano ensina e o que ele não conta
**Onde acerta.** O cano entra antes porque depois seria preciso cavar por baixo das plantas. É a razão certa para antecipar: o custo de mexer mais tarde. E a horta pode crescer sem que ele cresça junto.

**Onde engana.** Um cano enterrado fica igual por trinta anos. Uma base de software muda toda semana, e quem planta e quem cava são as mesmas pessoas. Além disso, a água serve a qualquer hortaliça. Poucas bases são tão neutras: um cadastro pensado para moradores atrapalha o dia em que empresas também puderem pedir poda.

**O que esconde.** Alguém escolheu por onde o cano passa. O canteiro que ficou longe dele vai carregar balde, e a história não diz de quem é esse canteiro. Toda base favorece algumas entregas e encarece outras. A parte sobre o que dá errado volta a perguntar quem ficou longe da água, e conta o caso de bairros em que a pergunta do cano foi medida quarenta anos depois.

# preveja
## Pedimos um número, e o número que existe responde a outra pergunta
Quem ouve "o suficiente" pergunta: quanto por cento? Há uma resposta famosa. Barry Boehm, Ricardo Valerdi e Eric Honour analisaram 161 projetos de um banco de dados de custos. Compararam quem fez o mínimo de arquitetura e de tratamento de risco com quem fez um trabalho completo. Descontados os outros fatores, a diferença de custo foi de 18% nos projetos pequenos e de 92% nos muito grandes [@boehm2008].

Do mesmo modelo saiu uma curva com um ponto de menor custo. Para um sistema de cem mil linhas, ele fica perto de 20% do esforço; para um de dez milhões, perto de 40% [@waterman2014, p. 252]. Muita apresentação para nesses dois números. Waterman mostra por que eles não respondem à pergunta de um time ágil [@waterman2014, p. 253-256].

- Os projetos do banco não eram ágeis, e o modelo supõe que toda a arquitetura é feita antes.
- O eixo é o tamanho, e o que pesou nas entrevistas foi a complexidade.
- A curva procura o **menor custo**. Muitos times procuram o **valor mais cedo** e aceitam pagar mais depois, de propósito.
- Quem usa peças prontas achata a curva: sobra pouco para desenhar.

O terceiro ponto derruba a leitura automática. Uma empresa nova que gasta 5% em preparo pode estar longe do menor custo e certa. Ela compra tempo com dinheiro futuro. O erro seria fazer isso sem saber.

**Um terceiro estudo encolhe o número ainda mais.** Eric Honour, um dos autores do primeiro, entrevistou 51 programas de engenharia, a maioria do setor aeroespacial, e mediu quanto cada um gastou em cada atividade. Os melhores resultados de custo e prazo apareciam com 15% a 20% do gasto em **toda** a engenharia de sistemas, das exigências aos testes. A parte de arquitetura, sozinha, ficava perto de 2,5% [@honour2010, p. 8 e 15-17]. Os 20% e os 40% do parágrafo anterior juntavam arquitetura e tratamento de risco. Quem os cita como "tempo de desenhar" está somando a casa com o terreno.

O mesmo trabalho traz uma surpresa que quase ninguém repete: mais engenharia não veio com melhor **qualidade técnica** do produto [@honour2010, p. 10]. E três avisos: as organizações se ofereceram para participar, nenhum projeto usava métodos ágeis e correlação não mostra causa [@honour2010, p. 16-17].

Há um segundo número que circula, e ele é mais útil. Em 2002, Boehm sugeriu que, quando as exigências mudam mais de 1% por mês, o desenho completo antecipado deixa de compensar. Waterman o lê como o ponto que dispara a estratégia de responder à mudança [@waterman2014, p. 249]. Um por cento parece pouco. Em um ano, dá cerca de 11% das exigências trocadas, se a taxa for constante. Com 200 exigências, são 23 que mudaram desde que alguém assinou o desenho. Conte as do seu último projeto antes de aceitar que "aqui os requisitos são estáveis".

## Quem faz tudo antes nem sempre tem medo do risco
Se um time desenha tudo antes de começar, a previsão natural é que o sistema seja arriscado. As entrevistas mostraram outra coisa. O desenho completo antecipado aparecia sobretudo por causa do **cliente**: alguém que exige o custo total antes de aprovar, um processo de concorrência, uma pessoa sem tempo de responder durante o caminho [@waterman2014, p. 190-191]. O risco técnico vinha depois.

A consequência é prática e um pouco incômoda. Discutir com o time "vocês desenham demais" não muda nada se a causa está no contrato. Uma das equipes ouvidas contou que mostrava um processo em etapas para o cliente e trabalhava de outro jeito por dentro [@waterman2014, p. 193]. Funciona até o dia em que alguém precisa explicar uma mudança.

## A arquitetura acha que ajuda mais do que o time acha
A última previsão é sobre nós. Ömer Uludağ e colegas entrevistaram pessoas de cinco empresas alemãs e perguntaram, de 0 a 10, quanto cada uma recomendaria o trabalho das arquitetas e arquitetos corporativos a um time ágil. A conta subtrai a parte que deu 0 a 6 da parte que deu 9 ou 10 [@uludag2019, p. 7].

| Quem respondeu | Pessoas | Resultado |
|---|---|---|
| Gerência | 4 | 100 |
| Arquitetura | 13 | 77 |
| Times ágeis | 8 | −38 |

```svg alt="Barras: gerência 100, arquitetura 77, times ágeis menos 38" legenda="A barra para a direita indica mais gente que recomendaria; para a esquerda, mais gente que não. Dados do estudo citado acima."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M150 30V180" stroke="#a9b7c6" stroke-width="2"/><rect x="150" y="36" width="220.00000000000003" height="32" rx="5" fill="#6aaeff"/><text x="140" y="58" font-size="15" fill="#e6edf3" text-anchor="end">Gerência</text><text x="362.0" y="58" font-size="15" fill="#0f1419" text-anchor="end" font-weight="700">100</text><rect x="150" y="84" width="169.4" height="32" rx="5" fill="#c084fc"/><text x="140" y="106" font-size="15" fill="#e6edf3" text-anchor="end">Arquitetura</text><text x="311.4" y="106" font-size="15" fill="#0f1419" text-anchor="end" font-weight="700">77</text><rect x="66.39999999999999" y="132" width="83.60000000000001" height="32" rx="5" fill="#fb8b8b"/><text x="160" y="154" font-size="15" fill="#e6edf3" text-anchor="start">Times ágeis</text><text x="74.39999999999999" y="154" font-size="15" fill="#0f1419" text-anchor="start" font-weight="700">−38</text><text x="200" y="212" font-size="15" fill="#e6edf3" text-anchor="middle">Quem faz a base gosta mais dela do que quem usa.</text><text x="200" y="234" font-size="15" fill="#a9b7c6" text-anchor="middle">25 pessoas em cinco empresas alemãs.</text></svg>
```

Os times reclamavam de modelos abstratos demais, de demora e de não serem chamados para desenhar o que teriam de construir. Um deles resumiu que os times não são perguntados [@uludag2019, p. 5-7]. São 25 respostas, e a de cada grupo pesa muito: uma pessoa mais satisfeita mudaria o número dos times em mais de dez pontos. O que não depende da precisão é o sentido. A pessoa que faz a base é a pior juíza de ela ter ajudado. Pergunte a quem usou.

## O quadro de dependências mostra uma pequena parte delas
"Já mapeamos as dependências." A frase encerra muitas reuniões de planejamento. Siddharth Bajpai, em dissertação do MIT, testou o que ela vale em uma área de dados de uma empresa de telecomunicações, com 12 times que planejavam juntos cinco ciclos à frente. O quadro na parede mostrava **32** dependências. Ele entrevistou as pessoas responsáveis por produto e olhou os planos de cada time, um por um. Encontrou **304** relações: informação que alguém precisava receber, trabalho feito a quatro mãos, retorno esperado [@bajpai2020, p. 22-26].

As duas contagens usam regras diferentes, e parte da distância vem daí. O que sobra ainda é enorme. E um detalhe interessa a esta aula: das relações que atravessavam ciclos, a maioria vinha do ciclo **imediatamente anterior**. Só 19 pulavam mais de um [@bajpai2020, p. 27]. Naquele lugar, preparar um ciclo antes cobria quase tudo. É a primeira evidência que encontramos a favor do número exato do conselho, em uma empresa só e em um plano, não em um resultado.

O mesmo trabalho testou o que prevê melhor quem vai precisar de quem. Olhar o desenho do sistema acertava uma parte: 17% do que ele previa acontecia. Olhar o ciclo que acabou de passar acertava 51% [@bajpai2020, p. 29]. Para montar a próxima janela, comece perguntando quem esperou por quem na sprint que terminou.

# rodar
## Quanto antes começar é uma conta de dois arrependimentos
No caso da prefeitura, cada peça ficava pronta em uma sprint. Na vida real, a duração varia. O cadastro pode sair em uma sprint ou esbarrar em uma autorização e levar quatro. Se o time começa tarde, a entrega espera. Se começa cedo demais, a peça fica parada e envelhece.

Chame de $h$ o horizonte de preparo, em sprints, e de $T$ a duração incerta da peça. Cada sprint de atraso na entrega custa $a$. Cada sprint em que a peça pronta fica parada custa $b$. O custo esperado é:

$$ C(h) = a \cdot E[\max(0, T - h)] + b \cdot E[\max(0, h - T)] $$

::: teorema O melhor horizonte
Para $a > 0$, $b > 0$ e durações em sprints inteiras, o menor $C(h)$ ocorre no menor $h$ em que
$$ \Pr[T \le h] \ge \frac{a}{a + b} $$
:::

::: demonstracao
Compare $h$ com $h + 1$. Se a peça demora mais que $h$, começar uma sprint antes evita uma sprint de atraso: economiza $a$. Se ela demora $h$ ou menos, a sprint a mais só aumenta o tempo parado: custa $b$. Então
$$ C(h+1) - C(h) = -a \cdot \Pr[T > h] + b \cdot \Pr[T \le h] = (a + b)\Pr[T \le h] - a $$
A diferença é negativa enquanto $\Pr[T \le h] < a/(a+b)$ e deixa de ser a partir do primeiro $h$ que alcança essa razão. Como $\Pr[T \le h]$ nunca diminui quando $h$ cresce, a diferença não volta a ser negativa. O mínimo está ali.
:::

É o problema clássico de quem compra jornal para revender sem saber quantos vai vender, aplicado ao tempo. A regra tem uma leitura simples. Se o atraso custa cinco vezes a peça parada, $a/(a+b) = 5/6$: comece cedo o bastante para dar certo em cinco de cada seis vezes. Planejar pela duração **mais comum** é outra coisa: no exemplo abaixo, ela é de uma sprint, e planejar por ela atrasa metade das entregas.

## Quando a entrega pode sumir, o melhor horizonte encolhe
Falta a taxa que pode ser cancelada. Suponha que, a cada sprint, exista uma chance de a entrega desaparecer e levar junto a peça construída para ela. Quanto maior o horizonte, mais sprints a peça fica exposta. Os números são inventados: atraso custa 10, peça parada custa 2, peça jogada fora custa 12.

A duração da peça também é incerta. De cada cem peças parecidas, 50 levam uma sprint, 30 levam duas, 15 levam três e 5 levam quatro.

Faça uma das contas no papel, para ver de onde vem cada número: horizonte de duas sprints, com 5% de chance de a entrega sumir a cada sprint.

1. **Atraso.** A peça que leva três sprints atrasa uma, e a que leva quatro atrasa duas: 0,15 × 1 + 0,05 × 2 = 0,25 sprint. A 10 cada, 2,5.
2. **Peça parada.** A que fica pronta em uma sprint espera outra, sem uso: 0,50 × 1 = 0,50 sprint. A 2 cada, 1,0.
3. **Peça perdida.** A chance de a entrega sobreviver às duas sprints é 0,95 × 0,95 = 0,9025. Some em 9,75% dos casos: 0,0975 × 12 = 1,2.

A soma é 2,5 + 1,0 + 1,2 = 4,7. A tabela traz a mesma conta para horizontes de 0 a 5 sprints. Em negrito, o menor custo de cada coluna.

| Horizonte, em sprints | Entrega certa | Some 5% por sprint | Some 20% por sprint |
|---|---|---|---|
| 0 | 17,5 | 17,5 | 17,5 |
| 1 | 7,5 | 8,1 | 9,9 |
| 2 | 3,5 | **4,7** | **7,8** |
| 3 | **3,1** | 4,8 | 9,0 |
| 4 | 4,5 | 6,7 | 11,6 |
| 5 | 6,5 | 9,2 | 14,6 |

Leia cada coluna de cima para baixo: o custo cai, para e volta a subir. Três coisas aparecem.

**Zero é sempre ruim.** Não olhar à frente custa 17,5, mais que o dobro do melhor em qualquer coluna. É o time que descobre a peça que falta no meio da sprint.

**A incerteza encurta.** Sem risco de sumir, o melhor é três sprints. Com 5% por sprint, passa a duas. Exigência instável empurra para mais tarde, como na tabela das seis forças, e agora dá para ver por quê.

**Perto do melhor, errar custa pouco.** Com 5% por sprint, escolher três em vez de dois custa 0,1. Discutir uma tarde inteira se o horizonte é de duas ou três sprints gasta mais do que a diferença. Vale discutir se é zero, dois ou seis.

```svg alt="Duas curvas de custo pelo horizonte de 0 a 5 sprints. Com entrega certa o menor custo está em 3; com 20 por cento de chance de sumir, em 2" legenda="A linha verde supõe que a entrega é certa; a tracejada, que pode sumir com 20% de chance por sprint. O círculo marca o menor custo de cada uma. Números inventados."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><path d="M50 30V220H380" fill="none" stroke="#64748b" stroke-width="2"/><path d="M50 170H376" stroke="#263241" stroke-width="1"/><text x="42" y="175" font-size="15" fill="#a9b7c6" text-anchor="end">5</text><path d="M50 120H376" stroke="#263241" stroke-width="1"/><text x="42" y="125" font-size="15" fill="#a9b7c6" text-anchor="end">10</text><path d="M50 70H376" stroke="#263241" stroke-width="1"/><text x="42" y="75" font-size="15" fill="#a9b7c6" text-anchor="end">15</text><path d="M60 45 L120 145 L180 185 L240 189 L300 175 L360 155" fill="none" stroke="#34d399" stroke-width="3.5"/><circle cx="240" cy="189" r="8" fill="#0f1419" stroke="#34d399" stroke-width="3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M60 45 L120 145 L180 185 L240 189 L300 175 L360 155"/></circle><path d="M60 45 L120 121 L180 142 L240 130 L300 104 L360 74" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="8 5"/><circle cx="180" cy="142" r="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="3"/><text x="60" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="120" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="180" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><text x="240" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><text x="300" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><text x="360" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="215" y="262" font-size="15" fill="#a9b7c6" text-anchor="middle">horizonte, em sprints</text><text x="372" y="56.0" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">20% por sprint</text><text x="372" y="200.0" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">entrega certa</text><text x="96" y="40.0" font-size="15" fill="#e6edf3" text-anchor="start">sem olhar à frente</text><text x="200" y="296" font-size="15" fill="#e6edf3" text-anchor="middle">Zero é ruim nos dois casos.</text><text x="200" y="318" font-size="15" fill="#a9b7c6" text-anchor="middle">A incerteza puxa o melhor ponto para perto.</text></svg>
```

::: limite O que a conta esconde
Ela supõe que a peça é igual, comece quando começar. Na verdade, quem começa antes sabe menos e constrói pior. Supõe também que os custos são conhecidos, e que uma peça não depende de outra. Use para comparar horizontes e para obrigar o time a dizer o que cada atraso custa. Não use para prometer data.
:::

## Entregar cedo é um instrumento de arquitetura
Um dos entrevistados de Waterman contou o caso que melhor ilustra essa conta. O time construiu durante nove meses com um certo desenho. Na hora de pôr em produção, a área de segurança recusou: a política da casa exigia outro. Mudar era caro demais. Compraram um equipamento para contornar o problema, o que levou mais de oito semanas [@waterman2014, p. 187].

O que faltou? Ele mesmo respondeu: mais análise antes não teria ajudado, e mais **conversa** antes, sim. E acrescentou o raciocínio que interessa aqui. Se tivessem posto algo no ar em oito semanas, a recusa teria aparecido ali, e jogar fora oito semanas seria melhor do que o contorno [@waterman2014, p. 187-188].

Ele chama de ponto sem volta o momento em que refazer passa a custar mais que contornar. Dá para desenhar isso com os números dele:

| Quando a recusa aparece | Refazer | Contornar | A saída mais barata |
|---|---|---|---|
| Semana 4 | 4 semanas | 8 semanas | Refazer |
| Semana 8 | 8 semanas | 8 semanas | Empate: o ponto sem volta |
| Semana 39 | 39 semanas | 8 semanas | Contornar, e conviver com o contorno |

A tabela supõe que refazer custa o tempo já gasto, o que é uma simplificação. Ela mostra por que a primeira entrega pequena é parte do desenho. Pôr o esqueleto em produção, mesmo sem função nenhuma, faz a pergunta "alguém proíbe isto?" enquanto a resposta ainda é barata. Nenhum diagrama teria perguntado à área de segurança.

## Separar tempo para a base sem separar pessoas
A decisão da prefeitura reserva parte de cada sprint para a base. Quanto? Outra conta curta ajuda. Suponha que as próximas seis entregas exijam, somando todas as peças, 24 dias de base, e que o time tenha 80 dias de trabalho por sprint de duas semanas. Se as seis entregas ocupam quatro sprints, a base pede 24 dos 320 dias: 7,5%.

O número sai das entregas, e não de um percentual copiado. Percentuais fixos têm um defeito nos dois sentidos. Sobra tempo quando não há peça a fazer, e alguém inventa uma. Falta quando a peça é grande, e ela atrasa em silêncio. Se o time quer um número estável por disciplina, revise-o a cada mês com a soma das peças que o horizonte mostra.

# linhas
## A construção civil já tinha dado nome ao passo curto
O combinado da prefeitura cabe em uma linha: preparar, uma sprint antes, só a peça que falta. A engenharia civil transformou essa linha em método, e o estudou por décadas.

Glenn Ballard defendeu na Universidade de Birmingham, em 2000, a tese do **Last Planner**. O nome se refere à última pessoa que planeja antes de alguém pôr a mão na obra, em geral a mestra ou o encarregado. A ideia central inverte o costume. O plano mestre diz o que **deveria** ser feito. Entre ele e o trabalho da semana existe uma janela de **3 a 12 semanas**, em que cada tarefa é examinada com uma pergunta: o que falta para que ela **possa** ser feita? [@ballard2000, p. 3-6].

A janela tem regras [@ballard2000, p. 3-7 a 3-10]:

- Ao entrar nela, a tarefa grande é quebrada em tarefas do tamanho de uma semana.
- Cada uma passa por uma **análise de restrições**: contrato, desenho, material, trabalho anterior, espaço, equipamento, gente, autorização.
- Ela só avança uma semana se a restrição puder ser removida a tempo. Se não puder, volta.
- No fim da janela fica um estoque pequeno de trabalho liberado, cerca de duas semanas, de onde o plano semanal é tirado.

O tamanho da janela depende do projeto, da confiança no planejamento e do tempo para conseguir informação, material e gente [@ballard2000, p. 3-6]. É o $T$ da parte anterior, descrito por quem construía prédios.

| Restrição na obra | Restrição em uma entrega de software |
|---|---|
| Desenho aprovado | O formato combinado com quem vai chamar o serviço |
| Material no canteiro | Os dados, com permissão de uso |
| Trabalho anterior | A peça de base |
| Autorização da prefeitura | Segurança, privacidade, jurídico |
| Espaço e equipamento | Ambiente de teste, acesso, licença |
| Equipe | Quem já fez algo parecido, ou tempo para aprender |

A tradução é da aula. Ela revela que **peça de base é uma restrição entre seis**. Times que só olham a arquitetura liberam o cadastro a tempo e param na autorização de privacidade.

```svg alt="Quatro caixas em sequência: entrou, falta, remover e liberada; embaixo, seis restrições possíveis, da peça de base à autorização" legenda="Cada entrega anda da esquerda para a direita, uma casa por semana. Só chega à última quem não tem nada faltando. Adaptado da ideia de Ballard pela aula."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="16" y="28" font-size="15" fill="#a9b7c6" text-anchor="start">daqui a algumas semanas</text><text x="384" y="28" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">esta semana</text><rect x="16" y="44" width="80" height="64" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="56" y="70" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Entrou</text><text x="56" y="92" font-size="15" fill="#b9c5d2" text-anchor="middle">quebrar</text><rect x="112" y="44" width="80" height="64" rx="8" fill="#2f2545" stroke="#c084fc" stroke-width="2"/><text x="152" y="70" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Falta?</text><text x="152" y="92" font-size="15" fill="#b9c5d2" text-anchor="middle">listar</text><rect x="208" y="44" width="80" height="64" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="248" y="70" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Remover</text><text x="248" y="92" font-size="15" fill="#b9c5d2" text-anchor="middle">quem?</text><rect x="304" y="44" width="80" height="64" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="344" y="70" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Liberada</text><text x="344" y="92" font-size="15" fill="#b9c5d2" text-anchor="middle">construir</text><path d="M96 76H108" stroke="#a9b7c6" stroke-width="2.5"/><path d="M111 76l-7 -5v10z" fill="#a9b7c6"/><path d="M192 76H204" stroke="#a9b7c6" stroke-width="2.5"/><path d="M207 76l-7 -5v10z" fill="#a9b7c6"/><path d="M288 76H300" stroke="#a9b7c6" stroke-width="2.5"/><path d="M303 76l-7 -5v10z" fill="#a9b7c6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M16 122H384"/></circle><path d="M16 122H384" stroke="#475569" stroke-width="2"/><text x="16" y="152" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">O que pode faltar</text><rect x="16" y="164" width="180" height="28" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="106" y="184" font-size="15" fill="#e6edf3" text-anchor="middle">formato combinado</text><rect x="204" y="164" width="180" height="28" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="294" y="184" font-size="15" fill="#e6edf3" text-anchor="middle">dados e permissão</text><rect x="16" y="200" width="180" height="28" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="106" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">peça de base</text><rect x="204" y="200" width="180" height="28" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="294" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">autorização</text><rect x="16" y="236" width="180" height="28" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="106" y="256" font-size="15" fill="#e6edf3" text-anchor="middle">ambiente e acesso</text><rect x="204" y="236" width="180" height="28" rx="6" fill="#17202c" stroke="#475569" stroke-width="2"/><text x="294" y="256" font-size="15" fill="#e6edf3" text-anchor="middle">gente que sabe</text><text x="200" y="298" font-size="15" fill="#e6edf3" text-anchor="middle">Sem quem remova, a entrega volta uma casa.</text><text x="200" y="320" font-size="15" fill="#a9b7c6" text-anchor="middle">A peça de base é uma restrição entre seis.</text></svg>
```

## O que a obra mediu e o que ela não conseguiu provar
O método tem um indicador próprio: a parte das tarefas prometidas para a semana que foi concluída. Ballard relata que passar de 70% era raro. Nos três últimos casos da tese, as médias foram de 76%, 85% e perto de 100%, o último com poucas empresas envolvidas, o que pode ter ajudado [@ballard2000, p. 10-2 e 10-3]. Para a fase de **projeto**, a mais parecida com software, a resposta ficou em aberto: a obra estudada foi interrompida. O autor argumenta que projetar é criar, e que por isso as tarefas só podem ser detalhadas perto da hora de executar [@ballard2000, p. 10-1 e 10-3].

Prometer e cumprir é bom. Melhora custo e prazo? Camile Moura e Carlos Formoso, da Universidade Federal do Rio Grande do Sul, foram atrás dos números de empresas brasileiras. Em 51 medições de 10 obras de uma empresa, o indicador explicava só 8% da variação do desvio de custo. A conclusão deles é cuidadosa: há sinais de efeito positivo, os resultados são pouco conclusivos e outros fatores ficaram de fora [@moura2009, p. 65 e 72].

Daniela Viana, na mesma universidade, olhou para dentro das reuniões. Acompanhou duas empresas experientes no método e mapeou como os compromissos nascem, quem de fato participa da decisão e como são cuidados até o fim [@viana2011]. A lente dela serve ao software: a janela funciona quando alguém **se compromete** a remover a restrição, com nome e data. A lista de impedimentos sem dona é uma lista de desejos.

::: exemplo A janela da prefeitura, na segunda-feira
| Entrega | Em quantas sprints | Falta o quê | Quem remove, até quando | Avança? |
|---|---|---|---|---|
| Ver no mapa | 1 | Mapa pronto; endereço de teste | Ivo, sexta | Sim |
| Pagar a taxa | 2 | Votação na câmara; conta no banco | Samuel pergunta na quarta | Não: volta uma sprint |
| Avisar por mensagem | 3 | Autorização para guardar telefone | Lia, em duas semanas | Sim, com atenção |

Vinte minutos por semana. Nada foi construído nessa conversa. Ela decide o que **pode** ser construído. Pessoas e datas são fictícias.
:::

## "Parado na Procuradoria há três semanas"
O cartão "avisar por mensagem" está vermelho no quadro do time. Embaixo, em letra grande: *parado na Procuradoria há três semanas*. O quadro foi projetado na reunião da secretária de obras. Elvira, a procuradora, estava na sala por outro assunto e leu.

Ela não disse nada ali. No corredor, perguntou a Lia: "três semanas? Eu recebi isso na semana retrasada".

As duas foram reconstruir a história, dia a dia:

| dias | o que aconteceu | com quem estava |
|---|---|---|
| 1 a 8 | Lia comentou no café que ia precisar da autorização; o pedido escrito saiu no dia 8 | o time: 8 dias |
| 9 e 10 | Elvira leu e devolveu duas perguntas: quem verá o telefone, e por quanto tempo? | a Procuradoria: 2 dias |
| 11 a 17 | as perguntas ficaram no correio de Samuel, que achou que Lia tinha visto | o time: 7 dias |
| 18 a 21 | Elvira tem a resposta e outros 40 processos na mesa | a Procuradoria: 4 dias |

São 15 dias com o time e 6 com ela. O cartão contava outra história. Ninguém tinha mentido: o time media desde que **pensou** no assunto, e a frase "parado em" só tem lugar para um nome.

### O que cada lado estava protegendo
O time explica por que não entrega, e aponta para o que não controla. Samuel tem vergonha do correio e vai contar tarde. Elvira assina com o próprio nome um parecer sobre telefone de morador. Se vazar, a sindicância é dela. Quando um pedido chega incompleto e com pressa, demorar é a única defesa que ela tem.

A janela desta aula pede uma pessoa e uma data para cada restrição. Falta um cuidado que Ballard não precisava escrever: **a restrição que é gente lê o quadro**.

Jody Gittell e colegas estudaram cirurgias de quadril e joelho em nove hospitais, com 338 profissionais e 878 pacientes. Mediram a coordenação entre as áreas por duas coisas juntas: a conversa, frequente, a tempo e voltada para resolver; e a relação, com objetivo comum, conhecimento do trabalho do outro e respeito. Onde as duas eram mais fortes, a qualidade percebida pelos pacientes era melhor, e a internação, mais curta [@gittell2000]. Lemos o resumo. É um retrato de um momento, e hospitais melhores podem ter as duas coisas por outros motivos. Uma prefeitura não é um centro cirúrgico. Fica a pista de que o respeito entra na conta do prazo, e não só na do clima.

### Trocar a coluna, e não só o tom
Lia podia pedir desculpas e apagar o cartão. A relação melhora por uma semana, e a próxima sprint repete a frase. Podia, com a tabela na mão, levar os 6 dias à secretária e pedir prioridade. Funciona uma vez.

Ela muda a coluna. No lugar de "parado em", o quadro passa a ter três campos: *falta o quê*, *com quem está a bola* e *desde quando*. O relógio recomeça a cada troca de mãos. O cartão agora diz: "falta decidir por quanto tempo guardar o telefone; com a Procuradoria; há 4 dias". E Elvira recebe um convite que cabe na vida dela: vinte minutos a cada quinze dias, para ver o que vem daqui a três sprints.

Ela aceita, com uma condição. "Me tragam a pergunta, e não o formulário. Metade do que vocês pedem eu responderia na hora."

**O preço da escolha.** O aviso por mensagem escorregou mais uma sprint. O quadro novo mostra em público os dias do time, e na primeira semana quase tudo estava com ele. Samuel não gostou de ver o seu nome ali. Há também um limite. Com o relógio honesto, um dia pode aparecer "com a Procuradoria há 30 dias". Aí o assunto sobe mesmo, com a tabela, e Elvira sabe disso antes de todos.

::: exercicio Reescreva o cartão
"Mapa: bloqueado pela TI há 2 meses, já cobramos várias vezes." Você descobre que o pedido foi feito por telefone, há dois meses, e por escrito, há nove dias. Escreva o cartão novo, com os três campos, e a mensagem à TI, em até quatro frases.
:::
::: solucao
Cartão: "falta o acesso ao servidor de teste; com a TI; há 9 dias". Mensagem: "O nosso quadro dizia que vocês nos bloqueavam há dois meses. O pedido escrito tem nove dias, e já corrigi. Precisamos de leitura no servidor de teste, para três pessoas, até o fim do mês. Falta alguma informação para vocês decidirem?"

**Correção, de 0 a 5.** O relógio conta desde que a outra área podia agir (1). O campo diz o que falta, e não quem atrapalha (1). A mensagem corrige o erro antes de pedir (1). O pedido traz alcance e data (1). Termina com algo que a outra área possa responder em um minuto (1).
:::

**Um degrau acima.** Quem é principal lê "bloqueado por" como um dado sobre o quadro, e pergunta há quantos dias a bola mudou de mão. A diretora, aqui a secretária, tem uma parte maior. Toda segunda ela abria a reunião com "quem está atrasando a gente?". Um time que ouve essa pergunta dez vezes constrói um quadro que responde a ela. Quando ela passou a perguntar "o que está com a bola parada, e o que falta para andar?", o vermelho perdeu o dono e ganhou um próximo passo.

## Cinco estratégias, e duas que não convivem
Diante das seis forças, os times de Waterman respondiam com uma combinação de cinco estratégias [@waterman2014, p. 106-108].

1. **Responder à mudança.** Desenho simples, prova em código, boas práticas, decisões adiadas e opções abertas. É a base das outras.
2. **Tratar o risco.** Mais trabalho antes, para reduzir o que pode dar errado. Puxa contra a primeira, porque antecipa decisões.
3. **Arquitetura emergente.** Só o mínimo antes. Exige que a primeira funcione muito bem e que o risco seja baixo.
4. **Desenho completo antes.** Quase sempre por causa do cliente. Não convive com a terceira.
5. **Usar peças e modelos prontos.** Combina com todas. Reduz desenho e risco, enquanto a peça servir sem ser forçada.

A quinta merece mais atenção do que recebe. Um time ouvido trabalhava só com componentes conhecidos e dizia que não tinha o que discutir: o problema já fora resolvido mil vezes. Conseguia planejar duas semanas à frente [@waterman2014, p. 181-182]. O outro lado também aparece. Um time escolheu uma ferramenta que não combinava com o seu caso e gastava boa parte do tempo brigando com ela. Trocar já exigiria refazer tudo [@waterman2014, p. 178-179 e 188]. A peça pronta encurta o horizonte **se** alguém verificou antes que ela serve. A verificação é a espiga da tabela inicial.

## O horizonte curto se compra com práticas que barateiam a mudança
Em 2000, Martin Fowler respondeu a quem dizia que a programação extrema tinha matado o desenho. O argumento dele tem uma parte que costuma ser esquecida. Desenhar aos poucos **não funciona** quando mudar fica cada vez mais caro. Ele só passa a funcionar com práticas que achatam essa curva: testes automáticos, integração contínua e refatoração. O conselho de não construir o que ainda não é preciso vale com elas, e só com elas [@fowler2000]. Fowler acrescenta uma confissão honesta: onde fica o ponto de equilíbrio entre planejar e evoluir, ele não sabia dizer.

A conta dos dois arrependimentos mostra o mecanismo. As práticas não mudam o custo da espera. Elas baixam o custo de errar a peça, e por isso permitem começar com uma versão menor e corrigir. Sem elas, um time que encurta o horizonte porque leu que é ágil está pegando dinheiro emprestado sem saber.

| Antes de encurtar o horizonte, verifique | Se a resposta for não |
|---|---|
| Uma mudança na base roda uma bateria de testes em minutos? | Comece pela bateria, e só depois encurte |
| Dá para pôr a base no ar sem combinar com ninguém? | A autorização é a sua restrição de sempre |
| Duas pessoas ou mais sabem mexer nela? | O horizonte depende da agenda de uma pessoa |
| Já trocamos uma peça de base este ano? | Vocês não sabem quanto custa trocar |

A última pergunta é um exercício barato. Troque uma peça pequena de propósito. O tempo que levar é o melhor dado que o time terá sobre si mesmo.

## O mínimo que quase todo time decide antes
Mesmo os times mais emergentes decidiam duas coisas antes da primeira linha: o conjunto de tecnologias e o desenho mais geral das partes. Mudar isso depois joga fora quase todo o trabalho [@waterman2014, p. 184]. Muitas vezes a decisão nem é percebida, porque vem da experiência ou de uma regra da casa. Escreva mesmo assim: uma decisão invisível não pode ser questionada por quem chega. O formato está em [aula:adr].

Além das duas, os times precisavam saber três coisas para começar [@waterman2014, p. 183-187]:

- **O problema**, em uma página ou menos.
- **As exigências do conjunto.** Um dos casos cabia em uma frase: a operação levava até dois minutos e precisava levar menos de um segundo.
- **As restrições dos outros.** É a que faltou no caso dos nove meses.

A lista dá um teste para a iteração zero. Ela acaba quando o time sabe responder às cinco linhas e tem um esqueleto que roda. Se passou disso, virou projeto.

## Uma lista curta de regras, escrita quando alguém precisa
A prefeitura guarda "uma lista curta das regras que valem para todas". Como essa lista cresce sem virar um livro que ninguém lê? Dois casos públicos dão respostas diferentes.

O primeiro é brasileiro. Mauricio De Diana, Fabio Kon e Marco Gerosa, da USP, relataram o grupo de arquitetura da Locaweb, empresa de hospedagem com cerca de cem pessoas desenvolvendo em 13 times. Cada time era dono dos seus sistemas e escolhia o caminho mais simples para si. O resultado era complicado para os outros: cada par de sistemas conversava de um jeito [@diana2010, p. 2-3]. O grupo reuniu gente experiente de todos os times, com cerca de 10% do tempo de cada uma, e uma liderança que facilita e não decide [@diana2010, p. 3 e 8].

O que eles fizeram com as regras:

- O padrão diz **o que** precisa acontecer entre dois sistemas, e nunca como fazer por dentro.
- A adoção é a nota do padrão. Se os times não o seguem, o grupo conclui que falhou em criar algo de valor.
- A cada trimestre, poucas metas com um tema. No fim, as que tratam de qualidade entram em um manifesto. O documento cresce junto com o que já é realidade [@diana2010, p. 6].

O segundo caso é norueguês. O programa chamado de Omega nos estudos teve 12 times e 175 pessoas, de 2008 a 2012, com orçamento final de cerca de 140 milhões de euros [@dingsoyr2018, p. 11-12]. Muitas orientações de arquitetura nasciam a pedido: um time precisava, as arquitetas e os arquitetos se juntavam, e o time seguinte já encontrava a regra pronta. Uma dessas pessoas defendeu o método com a frase que esta aula repetiria. A avaliação do fim do programa registrou o preço: algumas regras chegaram **tarde demais**, como a do tratamento de erros, e a quantidade delas confundia quem chegava [@dingsoyr2018, p. 20].

Juntos, os casos dão um critério. Regra sobre o que é local pode esperar o pedido. Regra que, se faltar, será inventada de 12 jeitos precisa vir antes do segundo time. Tratamento de erro, identificação de pessoas, datas e dinheiro costumam estar nesse grupo.

## O preço do passo curto é viver em três tempos
No programa norueguês, preparar não era uma fase no começo. Cada entrega passava por análise, descrição da solução, construção e aprovação, e várias corriam ao mesmo tempo. Um time estava sempre **aprovando** a entrega anterior, **construindo** a atual e **analisando** a próxima. Havia pressão constante para que as descrições de solução ficassem prontas antes de o time precisar delas [@dingsoyr2018, p. 14]. O horizonte curto funcionou, e nunca acabava.

```svg alt="Três entregas em linhas escalonadas, cada uma com olhar, fazer e provar. Uma linha vertical marca hoje e cruza os três verbos" legenda="Cada linha é uma entrega. Siga a linha amarela de cima para baixo: o time prova a primeira, faz a segunda e olha a terceira, tudo no mesmo dia."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M243 36V232" stroke="#facc15" stroke-width="3"/><text x="243" y="28" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">hoje</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.5s" repeatCount="indefinite" path="M243 36V232"/></circle><text x="12" y="78" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Entrega 1</text><rect x="100" y="48" width="54" height="46" rx="8" fill="#2f2545" stroke="#c084fc" stroke-width="2"/><text x="127" y="77" font-size="15" fill="#e6edf3" text-anchor="middle">olhar</text><rect x="158" y="48" width="54" height="46" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="185" y="77" font-size="15" fill="#e6edf3" text-anchor="middle">fazer</text><rect x="216" y="48" width="54" height="46" rx="8" fill="#173a30" stroke="#facc15" stroke-width="2"/><text x="243" y="77" font-size="15" fill="#e6edf3" text-anchor="middle">provar</text><text x="12" y="140" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Entrega 2</text><rect x="158" y="110" width="54" height="46" rx="8" fill="#2f2545" stroke="#c084fc" stroke-width="2"/><text x="185" y="139" font-size="15" fill="#e6edf3" text-anchor="middle">olhar</text><rect x="216" y="110" width="54" height="46" rx="8" fill="#1b2f4a" stroke="#facc15" stroke-width="2"/><text x="243" y="139" font-size="15" fill="#e6edf3" text-anchor="middle">fazer</text><rect x="274" y="110" width="54" height="46" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="301" y="139" font-size="15" fill="#e6edf3" text-anchor="middle">provar</text><text x="12" y="202" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">Entrega 3</text><rect x="216" y="172" width="54" height="46" rx="8" fill="#2f2545" stroke="#facc15" stroke-width="2"/><text x="243" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">olhar</text><rect x="274" y="172" width="54" height="46" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="301" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">fazer</text><rect x="332" y="172" width="54" height="46" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="359" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">provar</text><text x="200" y="262" font-size="15" fill="#e6edf3" text-anchor="middle">Hoje, o mesmo time está nos três tempos.</text><text x="200" y="284" font-size="15" fill="#a9b7c6" text-anchor="middle">Preparar não é uma fase: não acaba.</text></svg>
```

Esse custo não entrou na conta da parte anterior, e é humano. Três tempos na cabeça são três conjuntos de detalhes. O programa respondeu com papéis: em cada time, uma pessoa dedicava metade do tempo ao desenho técnico e metade à construção, e outra dividia o tempo entre a análise e a construção [@dingsoyr2018, p. 13]. O desenho por metades evita dois males. Quem só desenha perde o contato com o que dói. Quem só constrói nunca levanta os olhos.

Para um time de oito pessoas, a tradução é modesta. Uma pessoa por sprint cuida da janela, em rodízio, com algumas horas protegidas. O rodízio ensina todo mundo a olhar à frente e impede que a tarefa vire castigo de alguém.

### A sprint de Lia, do primeiro ao último dia
Falta ver como esse trabalho cabe na agenda de quem faz arquitetura de soluções. Lia, da prefeitura, acompanha o time da poda. A sprint do mapa tem dez dias úteis, e ela não criou nenhuma reunião. O desenho dos dias é modelo desta aula, a partir da prática da autora.

| Dia | O time | Lia | O que fica |
|---|---|---|---|
| 1 | Planeja a entrega do mapa | Ouve e faz uma pergunta: "qual destas partes encosta em outra área?" | Uma restrição com nome e data |
| 2 e 3 | Começa a construir | Senta uma hora com Ivo e desenha junto o ponto sem endereço | Uma foto do quadro |
| 4 | Constrói | Passa a manhã na rua com a equipe de Nilza | Um caso que ninguém tinha: a árvore entre duas praças |
| 5 | Decide como guardar o ponto | Ajuda a escrever o registro, em dez linhas. Quem assina é o time | O motivo, para daqui a seis meses |
| 6 e 7 | Constrói e testa | Olha duas sprints à frente com Samuel e manda o pedido de autorização | A fila dos outros começa a andar |
| 8 | Junta as partes | Pergunta a Ivo o que ficou diferente do combinado | Uma correção no desenho |
| 9 | Mostra o mapa | Assiste e anota só o que surpreendeu | Uma suposição derrubada |
| 10 | Conversa sobre a sprint | Pergunta que peça atrasou alguém e que peça ninguém usou | O horizonte da próxima |

No dia 5, Ivo aparece com uma dúvida. "Você aprova este campo novo?"

"Alguém de fora do time vai ler esse campo?", pergunta Lia.

"Não."

"Então é seu. No dia 8 você me conta se ficou bom."

A decisão pequena não esperou por ela, e o registro curto guarda o motivo. Que decisão fica com o time e qual sobe está nos níveis de [aula:adr].

O dia 8 é o primeiro que se corta na pressa, e o que mais ensina. Rahul Premraj e colegas olharam, em um caso com métodos ágeis, as tarefas que voltavam para quem fazia arquitetura, e quiseram saber por que elas existiam. Muitas eram evitáveis, com conversa melhor entre a arquitetura e as outras pessoas e pequenos ajustes no processo [@premraj2011]. Lemos o resumo, que não traz os números. A pergunta de Lia no dia 8 é um jeito barato de encontrar essas voltas antes que virem tarefa.

Com cinco times, a tabela não cabe em ninguém. Lia teria de escolher: os dias 1 e 8 com todos, e os dias 2 a 4 só com o time que mexe em algo comum. Escrever essa escolha evita que os outros quatro descubram sozinhos que ficaram sem ela.

## Em que ordem fazer as peças
Quando há mais de uma peça a preparar, a ordem importa. Três regras resolvem a maioria dos casos, nesta sequência.

1. **Dependência.** O que é pré-requisito vem primeiro. O registro de acesso precisa da identificação.
2. **Prazo alheio.** Entre duas independentes, começa antes a que espera por gente de fora: autorização, contrato, compra. Você não acelera a fila dos outros.
3. **Informação.** Entre duas que só dependem do time, vem antes a que pode provar que o plano está errado. Uma espiga de três dias que derruba uma escolha vale mais que uma peça pronta em cima dela.

A segunda regra é a mais esquecida, porque pedir autorização não parece trabalho. Mandar uma mensagem hoje custa dez minutos, e a fila começa a andar hoje.

## Onde o trabalho de base aparece
A primeira passada disse: no mesmo backlog, ligado à entrega que precisa dele. A experiência da Locaweb explica por que isso ainda não resolve. As pessoas responsáveis pelo produto enxergavam valor na arquitetura e, quando a escolha era só delas, tiravam esse trabalho para dar lugar a novidades. O grupo respondeu tornando-se uma parte interessada como qualquer outra, com metas trimestrais [@diana2010, p. 6].

A ficha abaixo faz a mesma coisa em escala menor. Ela leva para a conversa a linguagem de quem prioriza.

| Campo | Exemplo preenchido |
|---|---|
| Peça | Cadastro único de moradores |
| Entrega que precisa dela | Pedir poda, sprint 1 |
| Quem mais vai usar | Mapa e taxa, se a taxa for aprovada |
| O que acontece sem ela | Três cadastros, e a pessoa avisa três vezes quando muda de telefone |
| Menor versão que serve | Nome e telefone, com espaço para mais |
| O que ficou de fora de propósito | Empresas, documento, foto |
| Quando perde o sentido | Se a cidade adotar o cadastro do estado |
| Tamanho | 3 dias |
| Quem confere se serviu | O time do mapa, na primeira semana de uso |

Duas linhas evitam os erros mais comuns. **O que ficou de fora** impede que a peça engorde com o argumento "já que estamos aqui". **Quem confere** devolve a avaliação a quem usa, pelo motivo que a tabela de Uludağ mostrou.

## Quem decide pode mudar conforme a peça
Waterman encontrou quatro arranjos: o time inteiro por consenso; o time com uma pessoa que desempata; o time que desenha e alguém de fora que aprova; e a decisão tomada fora [@waterman2014, p. 110-111]. Nenhum é o certo. O consenso funciona em times pequenos e experientes. A aprovação de fora faz sentido quando o sistema é parte de um maior. O quarto costuma vir junto com um cliente pouco ágil.

O estudo da Alemanha acrescenta o que os times pedem: participar do desenho pretendido, e não só recebê-lo [@uludag2019, p. 5]. A regra que esta aula tira dos dois: **quem vai construir em cima da peça participa da conversa sobre a peça**. O resto é de [aula:quemdecide] e [aula:arqpapeis].

# quebre
## "Emergir" virou desculpa em times que tinham medo de desenhar
Os três cadastros da primeira passada são um caso inventado. O medo que os produz é documentado. Um líder técnico ouvido por Waterman trabalhava em uma empresa com muitos times fazendo sistemas para a internet. Para ele, o receio de desenhar antes tinha virado **dogma**. O preço foi a ferramenta errada, que já conhecemos: tempo gasto com ela, e não com o negócio [@waterman2014, p. 178-179].

Outro time fez experimentos curtos e escolheu a tecnologia **antes** de medir o desempenho. Um ou dois anos depois, trocou. A pessoa disse que hoje mediria primeiro [@waterman2014, p. 179]. Repare: esse time não pulou a investigação. Investigou, e deixou de fora a pergunta que decidiria.

As duas histórias corrigem uma leitura ingênua do passo curto. Olhar uma sprint à frente funciona quando os riscos caem dentro dessa sprint. Risco que só aparece com carga, com dados reais ou com a assinatura de outra área não se anuncia. Por isso a janela pede dois olhares: um curto, para liberar trabalho, e um longo e barato, para procurar surpresas.

## O contrato em fatias não protege quem não sabe conferir a fatia
O Reino Unido decidiu criar painéis em que cada pessoa veria todas as suas aposentadorias. O programa precisava de uma arquitetura digital central, à qual os fundos de pensão do país teriam de se conectar. O National Audit Office, que fiscaliza o gasto público, investigou os atrasos e publicou o relatório em 2024.

Em parte, o plano parecia exemplar. A entidade responsável adotou uma abordagem ágil e contratou a arquitetura por **ordens de trabalho separadas**, para construí-la em ciclos [@nao2024, p. 18 e 29]. O que falhou foi a outra ponta. Os critérios de aceite dessas ordens não eram fortes o bastante para proteger o programa de entrega ruim ou incompleta. Partes da arquitetura chegaram abaixo do padrão. Faltavam componentes para cumprir as normas de segurança e proteção de dados do próprio governo, e o fornecedor pôde introduzir um componente bem diferente do que havia sido especificado [@nao2024, p. 29 e 31].

Em novembro de 2022, uma avaliação formal concluiu que o serviço não atendia a 7 dos 14 padrões exigidos. No mês seguinte, a entidade avisou que o cronograma deixara de ser viável [@nao2024, p. 10 e 29], e em março de 2023 o governo anunciou o recomeço. A revisão interna apontou que a complexidade técnica e a gente necessária tinham sido subestimadas desde o início [@nao2024, p. 30].

Seria injusto escrever "o ágil falhou" ou "faltou arquitetura". Havia as duas coisas. Faltava alguém, do lado de quem contrata, capaz de dizer se cada fatia da base **servia**. O relatório cita também a dificuldade de contratar e de manter pessoas especializadas, e uma governança complexa. Nenhuma dessas causas, sozinha, explica o resultado, e o documento avisa que não avaliou o valor obtido pelo dinheiro.

::: exemplo O critério de aceite de uma peça de base
Fraco: "módulo de identidade entregue e documentado".

Forte: "duas entregas diferentes usam o módulo em ambiente real; a área de segurança conferiu a lista de controles e assinou; quem não é do fornecedor conseguiu trocar uma regra em um dia; o tempo de resposta com mil acessos por minuto fica abaixo de um segundo". Os números são inventados.

O segundo texto só pode ser escrito por quem sabe o que a base precisa sustentar. Se ninguém no seu lado consegue escrevê-lo, essa é a primeira restrição a remover, antes de contratar.
:::

## O mesmo órgão diz onde o ágil resolve e onde ele agrava
Dois anos antes, o National Audit Office havia reunido suas lições em um guia para conselhos de auditoria. Uma delas toca o centro desta aula. Métodos ágeis podem **agravar** problemas quando a complexidade não foi entendida, e iterar não resolve quando as fundações de arquitetura são complexas, estão incompletas ou não existem [@nao2022, p. 8].

O guia não condena o método. Diz que ele funcionou melhor em sistemas menores, quando todas as partes aceitam que a complexidade dos sistemas antigos **não precisa** ser resolvida ali. O exemplo é o apoio a empregos na pandemia, feito às pressas pela receita britânica. A comissão do parlamento elogiou a rapidez, e lembrou que o nível de fraude e erro só seria conhecido depois [@nao2022, p. 8].

A dupla de casos ensina mais que cada um. No apoio emergencial, o valor de chegar cedo era enorme, e o risco foi aceito com os olhos abertos. Nos painéis de aposentadoria, muitas instituições dependeriam da mesma base, com dados sensíveis, e chegar um ano antes valia menos do que chegar certo. As forças eram outras, e o horizonte deveria ser outro.

## A base que ninguém usou
O erro simétrico ao dos três cadastros é a pista sem avião. Ele é difícil de documentar, porque ninguém publica o relatório "construímos por um ano algo que não serviu". Dá para reconhecê-lo pelos sinais. A peça tem dona e não tem cliente. A justificativa usa "vamos precisar", sem data. O time que construiu é o único que sabe usar. A primeira entrega real pede mudanças no que estava "pronto".

Há uma razão econômica para ele acontecer. Quem constrói a base recebe elogio por ela existir. Quem deveria usá-la paga o custo de adaptar-se. A conta da parte anterior mostra a mesma coisa em números: a peça parada custa pouco por sprint, e esse pouco não aparece em relatório nenhum. Uma pergunta por mês resolve quase tudo: "que peça construímos há mais de três sprints e ninguém usou?".

Waterman chega ao lado oposto por outro caminho. Um desenho que só atende ao presente pode sair **mais caro** no total do que um que prevê o futuro, e o time precisa saber disso ao escolher [@waterman2014, p. 277]. Não existe opção gratuita. Existe escolher qual erro você prefere cometer, e deixar isso escrito.

## A evidência a favor é antiga, coerente e indireta
Três resultados sustentam a ideia de que investir em arquitetura e trabalhar em ciclos combinam. Vale saber o que cada um aguenta.

| Estudo | O que encontrou | O que ele não permite dizer |
|---|---|---|
| MacCormack, Verganti e Iansiti (2001): 29 projetos de software para a internet | Mais investimento em arquitetura, retorno mais cedo do mercado e experiência de gerações anteriores andavam com projetos de melhor resultado [@maccormack2001] | Que a arquitetura causou o resultado; empresas melhores podem investir mais |
| Honour (2010): 51 programas de engenharia | Mais engenharia de sistemas, até 15% a 20% do gasto, acompanhou melhor custo e prazo [@honour2010, p. 17] | Que valha para times ágeis: nenhum dos programas era |
| Boehm, Valerdi e Honour (2008): 161 projetos | O trabalho mínimo de arquitetura saiu mais caro, e muito mais em sistemas grandes [@boehm2008] | Quanto fazer em um projeto ágil |

O primeiro merece destaque. A arquitetura aparece ali com **dois** papéis: melhorar o produto e deixar o processo flexível, para que informação nova ainda possa entrar tarde. É a versão empírica do cano da horta. A base certa não substitui a descoberta, ela a torna barata.

O quadro geral é menos confortável. Em software, não encontramos nesta busca um estudo que tenha comparado, em condições controladas, times com horizontes de preparo diferentes. O conselho "uma sprint à frente" é uma heurística com boa teoria e bons casos. Não é um resultado medido.

## Em cidades, alguém mediu o cano que entra antes
Existe um lugar em que a pergunta da horta foi medida com rigor, quarenta anos depois. Nos anos 1970 e 1980, um programa financiado pelo Banco Mundial e pelo governo da Tanzânia abriu bairros em terreno vazio, na borda de sete cidades. O poder público marcou os lotes e pôs o básico: ruas e água encanada. As casas ficaram por conta das pessoas, cada uma no seu ritmo. Em outros lugares, o mesmo programa levou infraestrutura parecida a bairros que **já estavam construídos**. Projetos do tipo existiram em vários países, entre eles o Brasil [@michaels2021, p. 2-3 e 6].

Guy Michaels e colegas compararam os bairros que receberam a base antes com áreas vizinhas, também vazias na época, que não receberam nada. Usaram a fronteira entre as duas como experimento: de um lado e do outro da linha, o terreno era o mesmo. Nos anos 2010, os bairros com base tinham casas maiores, mais regulares e de melhor qualidade, e melhor acesso a ruas e água. O ganho estimado no valor da terra, na maior cidade, foi de pelo menos 75 a 100 dólares por metro quadrado, contra um custo de no máximo 8 a 13 [@michaels2021, p. 1 e 3-4].

O resultado que mais ensina é o outro. Nos bairros que receberam a mesma infraestrutura **depois** de prontos, a qualidade das casas ficou parecida com a do entorno, ou pior, e a própria infraestrutura parece ter se deteriorado. As autorias pedem cautela com essa parte, porque ali não há um grupo de comparação limpo [@michaels2021, p. 4].

O que se pode trazer para o software, com cuidado:

- **Pouca base, no lugar certo, puxa o resto.** Ninguém construiu as casas. A base combinou o que uma pessoa sozinha não conseguiria combinar: por onde passa a rua.
- **Consertar depois custou parecido e rendeu menos.** É o que acontece com o cadastro único instalado por cima de três que já têm donos.
- **A base se conservou onde houve investimento em cima dela.** Peça de base sem uso estraga.

E o que não se pode trazer. Rua não é código: muda em décadas, e não em semanas. Havia certeza de que gente moraria ali. A base favoreceu também quem tinha mais: em 2012, os bairros planejados atraíam moradores com mais escolaridade [@michaels2021, p. 4]. Planejar antes decidiu, em parte, quem ficaria.

## Quem perde com uma base mal repartida
**Quem mantém.** A peça de base não aparece na demonstração do fim da sprint. Quem cuida dela ouve "e vocês, o que entregaram?". Se o quadro não mostra que o mapa só existe porque o cadastro existe, a pessoa mais necessária parece a menos produtiva.

**Quem chega depois.** Um time novo herda regras que não ajudou a escrever. No programa norueguês, a quantidade delas dificultava a vida de quem entrava [@dingsoyr2018, p. 20]. Cada regra precisa dizer por que existe e como propor a sua troca.

**Quem não coube no desenho.** O cadastro com nome e telefone deixou de fora quem não tem telefone. A base transforma uma escolha de uma tarde em uma porta fechada para todas as entregas seguintes. Por isso a ficha pede "o que ficou de fora de propósito". Quando a lista tem gente, e não só função, a pressa precisa de uma justificativa melhor.

**Quem decide sozinha.** Uma arquiteta que olha à frente para cinco times vira o gargalo que queria evitar. Entre os times alemães, falta de tempo e de contato apareceu nos dois lados da conversa [@uludag2019, p. 6-7]. O grupo da Locaweb é uma saída, com um custo próprio: as pessoas viviam o conflito de agenda entre o time e o grupo, e em geral o time ganhava [@diana2010, p. 10].

## No Brasil, parte do horizonte está escrita na lei
A força "cliente ágil" tem um capítulo especial na compra pública. A Lei 14.133, de 2021, exige um **estudo técnico preliminar** na primeira etapa do planejamento da contratação. Ele descreve o interesse público e a melhor solução, e serve de base para o termo de referência [@lei14133, art. 6º, XX]. Nas contratações federais de tecnologia, a Instrução Normativa SGD/ME 94, de 2022, manda a pessoa da área técnica especificar, quando couber, os requisitos de arquitetura tecnológica [@in94].

Lidas às pressas, as duas normas parecem mandar desenhar tudo antes. O que elas pedem é que a **necessidade** e as exigências do conjunto sejam conhecidas. É quase a lista de cinco linhas da parte anterior. O detalhe de cada peça pode nascer durante o contrato, se ele disser como cada parte será aceita. Os painéis britânicos mostram o que acontece quando essa última frase é fraca. Esta é uma leitura técnica. O contrato do seu órgão é assunto para a área jurídica e para quem responde pela contratação.

A pesquisa brasileira sobre a parte de software ainda é pequena. Uma dissertação recente da Universidade Federal do Amazonas, de Leonardo Barreto, comparou modos de documentar arquitetura em contexto ágil. Não achou diferença significativa de correção entre dois deles. Achou que algumas vistas ajudam no começo e outras só mais tarde, e que ter uma pessoa do time cuidando do documento evita atrapalhar o ritmo [@barreto2024]. É o horizonte de preparo aplicado ao desenho: primeiro o contexto, depois as partes internas.

## Quando o passo curto é a escolha errada
- **A peça demora mais que o horizonte.** Certificação, compra de equipamento, contrato com banco. Comece quando o prazo mandar, mesmo que a entrega esteja longe.
- **O erro mata ou arruína.** Em um equipamento médico, a prova vem antes do uso. O ciclo curto continua útil, dentro de um ambiente de teste.
- **Muitos dependem da mesma fronteira.** Quando dezenas de instituições vão se conectar, a primeira versão pública do formato já é compromisso.
- **A ordem é fixa por lei.** Sem surpresa a esperar, preparar mais cedo custa menos. É a condição de revisão que a primeira passada já registrava.
- **O sistema vai durar um mês.** Aí nem a base compensa.

# agora
## Para segunda-feira: uma hora com a próxima janela
Reúna quem cuida do produto, quem constrói e quem olha o conjunto. Leve a lista das próximas entregas e um quadro vazio com quatro colunas: entrega, em quantas sprints, falta o quê, quem remove.

1. **Dez minutos: olhe longe.** O que virá nos próximos seis meses, em voz alta e sem detalhe? Anote só as surpresas possíveis: lei, contrato, outra área, volume.
2. **Vinte minutos: olhe perto.** Para as entregas das próximas duas ou três sprints, preencha "falta o quê" com as seis restrições: formato, dados, peça de base, autorização, ambiente, gente.
3. **Dez minutos: comprometa.** Cada restrição ganha uma pessoa e uma data. Sem as duas, a entrega volta uma sprint.
4. **Dez minutos: corte.** Que peça planejada não tem entrega que a peça nas próximas sprints? Tire da lista e escreva o sinal que a traz de volta.
5. **Dez minutos: olhe para trás.** Que peça pronta ninguém usou? Que entrega esperou por peça? A primeira resposta encurta o horizonte. A segunda alonga.

O quinto passo é o que mantém o método honesto. Ele é um ajuste por evidência: ninguém precisa acertar o horizonte da primeira vez.

## Dois números que dizem se o horizonte está certo
Acompanhe por seis sprints. Não use como meta, e não compare times: o número muda com o tipo de trabalho.

| Medida | Como contar | O que fazer |
|---|---|---|
| Entregas que esperaram por peça | Quantas começaram sem algo de que precisavam, no total de entregas | Se passa de uma em cinco, olhe mais longe |
| Sprints de prateleira | Quantas sprints cada peça ficou pronta antes do primeiro uso | Se a do meio passa de três, olhe mais perto |

Os limites são sugestão desta aula, e não resultado de pesquisa. Eles vêm da conta dos dois arrependimentos, com atraso custando cinco vezes a prateleira.

## Quatro frases que vão aparecer, e o que perguntar de volta
**"Não dá para começar sem saber tudo."** Pergunte: o que, exatamente, mudaria no primeiro mês se soubéssemos? Se nada, comecem. Se algo, essa é a primeira restrição a remover.

**"Arquitetura emerge, não precisa de reunião."** Pergunte: quem notou o segundo cadastro? Emergir exige alguém olhando. Se há um nome, a reunião pode mesmo ser dispensada.

**"Vamos fazer genérico, porque um dia vai precisar."** Pergunte: qual entrega, em que sprint? Se não houver, escreva o sinal e siga com a versão menor.

**"O cliente quer o desenho completo."** Pergunte o que ele precisa decidir com o desenho. Quase sempre é preço, prazo ou confiança. Às vezes um esqueleto no ar e uma faixa de custo respondem melhor.

## Exercícios
::: exercicio 1. Base, plataforma ou dívida?
Uma escola faz um aplicativo para as famílias. Classifique cada item como peça de base, plataforma, dívida ou simples trabalho da entrega: (a) identificar quem é responsável por qual criança, usado por boletim, autorização de passeio e cardápio; (b) a cor do botão do cardápio; (c) um serviço de mensagens que outras três escolas passaram a usar, com pedidos próprios; (d) o boletim que grava a nota em dois lugares; (e) registro de acesso aos dados das crianças.
:::

::: solucao
(a) Base: três entregas dependem dela. (b) Trabalho da entrega. (c) Plataforma: ganhou usuários de fora, com vontade própria, e precisa de quem cuide dela como produto. (d) Dívida: cada mudança na nota agora custa duas. (e) Base por exigência do conjunto: nenhuma família pediu, e a proteção de dados de crianças pede cuidado desde o começo.

O item (c) muda de resposta com o tempo. Enquanto servia só ao aplicativo, era base.
:::

::: exercicio 2. O melhor horizonte
Uma peça demora 1 sprint com chance 0,4; 2 com 0,3; 3 com 0,2; 4 com 0,1. Cada sprint de atraso custa 6 mil e cada sprint de prateleira custa 2 mil. A entrega é certa. (a) Qual é o melhor horizonte? (b) O gerente diz que a média é duas sprints e manda começar duas antes. Quanto isso custa a mais? (c) O que muda se o atraso custar 18 mil?
:::

::: solucao
(a) A razão é $6/(6+2) = 0{,}75$. As chances acumuladas são 0,4; 0,7; 0,9; 1. O primeiro valor que alcança 0,75 é 0,9: **três** sprints.

(b) Com $h = 2$: atraso esperado $0{,}2 \times 1 + 0{,}1 \times 2 = 0{,}4$, prateleira $0{,}4 \times 1 = 0{,}4$. Custo: $6 \times 0{,}4 + 2 \times 0{,}4 = 3{,}2$ mil. Com $h = 3$: atraso $0{,}1$, prateleira $0{,}4 \times 2 + 0{,}3 \times 1 = 1{,}1$. Custo: $0{,}6 + 2{,}2 = 2{,}8$ mil. A diferença é de 400 por peça. Pequena, como a curva previa.

(c) A razão vai a $18/20 = 0{,}9$. A chance acumulada em três sprints é exatamente 0,9, e três continua sendo resposta; quatro empata. Atraso três vezes mais caro mal mexeu no horizonte.
:::

::: exercicio 3. O ponto sem volta
Um time descobre na semana 14 que a base escolhida não atende a uma regra. Refazer custa o que foi gasto até aqui, menos 4 semanas que se aproveitam. Contornar custa 6 semanas agora e meia semana por mês enquanto o sistema viver. (a) Compare as duas saídas para um sistema que ainda vai viver um ano e para um que vai viver três. (b) Em que semana as duas empatariam, no caso de um ano? (c) O que faria o time descobrir antes?
:::

::: solucao
(a) Refazer: $14 - 4 = 10$ semanas. Contornar por um ano: $6 + 12 \times 0{,}5 = 12$ semanas. Por três anos: $6 + 36 \times 0{,}5 = 24$. Refazer vence nos dois casos, e com folga no segundo.

(b) Refazer custa a semana $s$ menos 4. O empate é $s - 4 = 12$, ou seja, semana 16. O time estava a duas semanas do ponto sem volta.

(c) Pôr o esqueleto no ambiente final logo no começo, e perguntar às outras áreas o que elas proíbem. O caso real desta aula mostrou que a pergunta faltou, e não a análise.
:::

::: exercicio 4. A regra que ninguém segue
Um grupo de arquitetura publicou 40 regras. Depois de seis meses, 9 são seguidas por todos os times, 6 por alguns e 25 por ninguém. A liderança propõe uma verificação automática que impeça a entrega de quem descumprir. O que você faz antes de responder?
:::

::: solucao
Lê as 25. Na experiência da Locaweb, regra não adotada é sinal de que não tinha valor, e o grupo assume a falha. Uma triagem honesta separa três pilhas.

As que **ninguém precisou**: saem. As que **ninguém conhecia**: vão para o lugar em que o time trabalha, com um exemplo que funciona. As que são **obrigação**, por lei ou segurança, e foram ignoradas: essas merecem a verificação automática, com um aviso antes e ajuda para cumprir.

Bloquear as 25 de uma vez ensinaria os times a contornar. E a pergunta mais útil é sobre as 9: o que elas têm que as outras não têm? Em geral nasceram de um pedido. O jeito de transformar regra em teste está em [aula:fitness].
:::

::: exercicio 5. O que a rua prova sobre o cadastro
Um diretor leu o estudo da Tanzânia e conclui: "está provado que infraestrutura antes dá retorno de quase dez vezes; vamos construir a plataforma completa antes da primeira entrega". Aponte três passos em que o raciocínio falha e escreva a frase que o estudo permite.
:::

::: solucao
**Primeiro:** a base estudada era **mínima**, lotes, ruas e água. Construir as casas era a outra opção, a cara, e não foi a testada. A plataforma completa parece mais com as casas. **Segundo:** a demanda era certa, porque a cidade crescia. A dele não é, e por isso a chance de a entrega sumir entra na conta. **Terceiro:** o retorno medido foi valor da terra em décadas, em um lugar, com uma comparação de vizinhança. Não é uma taxa que se transporta.

A frase permitida: "Há um caso bem medido, fora do software, em que uma base pequena posta antes rendeu mais do que a mesma base posta depois. Ele nos dá motivo para fazer cedo o pouco que organiza o resto, e nenhum para fazer tudo cedo."
:::

::: exercicio 6. Leia o quadro
Durante oito sprints um time anotou: 12 entregas, 5 começaram sem uma peça necessária. Das 7 peças construídas, os tempos de prateleira foram 0, 0, 0, 1, 1, 6 e 7 sprints. O time conclui: "o horizonte está bom; a média de prateleira é de 2,1 sprints". Concorda?
:::

::: solucao
Não. A média esconde dois problemas opostos. Cinco peças foram usadas quase na hora, e 5 de 12 entregas, 42%, esperaram: para o trabalho comum, o horizonte está **curto**. Duas peças ficaram 6 e 7 sprints paradas: alguém está construindo longe demais, provavelmente sem entrega que as peça.

A do meio é 1 sprint e também não conta a história. Pergunte pelas duas peças do fim da lista: quem as pediu? E pelas cinco esperas: que restrição faltou, a peça de base ou outra? Se três das cinco foram autorização, o problema não é de arquitetura.
:::

## Um caso de qualificação: o prontuário que a cidade inteira vai usar
::: exercicio 7. Seis meses, doze postos e uma eleição
A cidade de Pedra Clara é fictícia, e os números também. Ela quer um prontuário compartilhado entre 12 postos de saúde. Hoje, 5 usam um sistema antigo, 4 usam planilhas e 3 usam papel. A secretária de saúde quer mostrar algo em uso em **seis meses**; a eleição é em nove.

**O que está na mesa.**
- O time tem 8 pessoas. Uma já fez integração na área de saúde.
- A consultoria propõe quatro meses de arquitetura completa e depois a construção. Cita que "projetos grandes precisam de 40% de arquitetura".
- A liderança do time propõe começar na segunda-feira pelo agendamento de consultas, "e a arquitetura emerge".
- A identificação da pessoa é um problema real: 11% dos cadastros do sistema antigo parecem repetidos.
- A procuradoria avisa que dado de saúde é sensível e que ainda não analisou o compartilhamento entre postos. O prazo típico dela é de dez semanas.
- O governo do estado promete um identificador único "no ano que vem". A promessa já foi adiada uma vez.
- Duas enfermeiras de um posto com papel contam que a internet cai três vezes por semana.
- O contrato com a empresa que hospeda o sistema antigo vence em sete meses.

Escreva a recomendação, em até duas páginas: (1) as peças de base e o horizonte de cada uma; (2) a primeira entrega e onde; (3) a resposta à consultoria e à liderança; (4) o que fazer com a promessa do estado; (5) o que dizer à secretária; (6) quando a sua recomendação deixa de valer.
:::

::: solucao Uma resposta defensável, comentada
**(1) Peças e horizontes.** Identificação da pessoa: começa já. Tudo depende dela, e 11% de repetidos é risco para quem é atendido. Autorização de compartilhamento: começa **hoje**, porque leva dez semanas e não depende do time. É a restrição de maior prazo, e nem é técnica. Funcionamento sem internet: uma espiga de uma semana antes de escolher qualquer tecnologia, porque a resposta muda o desenho geral. Registro de acesso: junto com a identificação. Relatórios, integração com laboratório, modelo completo de prontuário: esperam uma entrega que os peça.

**(2) Primeira entrega.** Agendamento e identificação em **dois** postos muito diferentes: um do sistema antigo e um dos que usam papel e perdem a conexão. Dois obrigam a base a ser comum. Doze atrasariam. Nenhum dado clínico passa entre postos até a procuradoria responder. Prazo: dez a doze semanas.

**(3) As duas propostas.** À consultoria: os 40% saem de um modelo para sistemas de dez milhões de linhas, com projetos que não eram ágeis. Além disso, quatro meses de desenho não descobririam a queda da internet. Aproveite dela o que falta ao time: experiência em identificação e em normas de saúde. À liderança: começar pelo agendamento é bom. Começar **sem** decidir a identificação criaria doze cadastros, e juntar cadastros de saúde depois é perigoso.

**(4) O estado.** Não espere e não ignore. Use um identificador próprio, com um lugar separado para guardar o do estado quando existir. O custo é um campo e uma regra de correspondência. O sinal para agir: a publicação da norma, e não o anúncio.

**(5) À secretária.** "Em seis meses, quatro postos com agenda e identificação funcionando, e um plano datado para os outros. O prontuário compartilhado depende da procuradoria, e a pergunta foi feita hoje. Prometer doze postos seria prometer o que não sabemos." A eleição é um fato e entra na conversa sem ironia. O que não pode acontecer é ela decidir a segurança de quem é atendido. O contrato que vence em sete meses pede uma decisão à parte: negociar uma extensão curta **agora** custa menos do que descobrir a data na semana do vencimento.

**(6) Validade.** Rever se a espiga mostrar que é preciso trabalhar sem conexão por mais de um dia; se a procuradoria negar o compartilhamento; se o estado publicar a norma; se os repetidos passarem de 11% nos postos com papel.

**Outra resposta se sustenta:** dedicar seis semanas a identificação e funcionamento sem conexão, sem entrega visível, e só então abrir dois postos. É mais segura, e custa o apoio político de quem precisa mostrar algo. É preferível se a taxa de repetidos vier acompanhada de casos de troca de paciente.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Horizonte | Um só para tudo | Um por peça | Um por peça, com o prazo mais longo identificado e iniciado |
| Restrições | Só técnicas | Inclui a procuradoria | Inclui conexão, contrato e gente, com quem remove |
| Primeira entrega | Um posto fácil, ou os doze | Dois postos | Dois postos escolhidos por serem diferentes, com o motivo |
| Uso da evidência | Repete os 40% | Recusa os 40% | Explica de onde vieram e o que não medem |
| Pessoas | "Usuários" | Cita as enfermeiras | O aviso delas muda o desenho |
| Honestidade | Promete tudo | Diz o que não sabe | Diz o que não sabe e quando saberá |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em times que trabalham em ciclos, quanto tempo as peças de base ficam prontas antes do primeiro uso, e que restrições mais atrasam as entregas?

**Método.** Estudo de múltiplos casos, com análise de repositórios e entrevistas. Escolha de 6 a 10 times de pelo menos duas organizações, uma delas pública. Para cada peça de base dos últimos doze meses, registre a data em que ficou pronta e a do primeiro uso por outra entrega.

**Dado.** Repositório, quadro de tarefas e uma entrevista de 40 minutos com quem constrói e com quem prioriza. Duas pessoas classificam as peças em separado, com índice de concordância.

**Análise.** Distribuição dos tempos por time, sem média geral. Tabela de restrições. Comparação entre peças que nasceram de um pedido e peças que nasceram de uma previsão.

**Ameaças à validade.** O que conta como peça de base depende de quem classifica. O primeiro uso pode ser artificial, para justificar a peça. Times que aceitam participar tendem a ser os mais organizados.

**Ética.** Não compare times pelo nome, e devolva o resultado a eles antes de publicar.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Força | De onde vem |
|---|---|---|
| Pouco preparo aumenta o risco; muito atrasa o valor | Teoria construída com 44 entrevistas | [@waterman2014] |
| Tratar risco cedo sai mais barato, sobretudo em sistemas grandes | Modelo com 161 projetos, que não eram ágeis | [@boehm2008] |
| Investir em arquitetura acompanha projetos flexíveis com bom resultado | Associação em 29 projetos | [@maccormack2001] |
| Uma janela com análise de restrições aumenta o que se cumpre | Casos na construção civil, pelo autor do método | [@ballard2000] |
| Cumprir a semana melhora custo e prazo | Sinais fracos em dados brasileiros | [@moura2009] |
| O melhor horizonte cresce com o custo do atraso e encolhe com a incerteza da entrega | Demonstrável, dadas as suposições | Conta desta aula |
| Pôr o básico antes de as pessoas construírem rendeu mais do que pôr depois | Comparação de fronteira em sete cidades; outro mundo, transposição por analogia | [@michaels2021] |
| Quase tudo o que um time espera de outro vem do ciclo anterior | Um plano, em uma empresa | [@bajpai2020] |
| Uma sprint à frente é o melhor horizonte | Heurística sem comparação controlada que tenhamos encontrado | Prática |

## O debate que continua: a base é uma peça ou uma capacidade
::: debate Preparar a peça certa ou preparar o time para trocar a peça
**Preparar a peça.** Certas coisas não têm conserto barato. Quem já juntou dois cadastros de pacientes sabe. O trabalho da arquitetura é achar essas coisas e fazê-las a tempo.

**Preparar o time.** Ninguém acerta todas. O que dá segurança é conseguir mudar: testes, entregas pequenas, partes que se trocam. É a linha de Fowler [@fowler2000]. Com isso, quase nenhuma peça precisa vir muito antes.

**Onde cada um tem razão.** O segundo lado muda a conta do primeiro: quem consegue refazer em uma semana pode olhar mais perto. Ele não a elimina, porque algumas mudanças envolvem gente de fora, dados já gravados e promessas públicas. Hanseth e Lyytinen dariam razão aos dois, em tempos diferentes: útil e simples no arranque, partes que se trocam para o resto [@hanseth2010].
:::

**A máquina que desenha.** Modelos de linguagem escrevem uma peça de base em minutos. Se construir ficou barato, ainda vale olhar à frente? Uma revisão de 2025, da Universidade de Twente, reuniu 33 estudos sobre inteligência artificial generativa e arquitetura em ambientes ágeis. O apoio mais constante é para gerar opções, rascunhar artefatos e consultar conhecimento. Entre os riscos aparecem respostas erradas para o contexto, que geram retrabalho, e gente que se esforça menos porque a ferramenta está ali [@kooy2025, p. 1]. As autorias avisam que muitos estudos são conceituais ou exploratórios [@kooy2025, p. 12].

A leitura desta aula: o custo que cai é o de **construir**. O de obter autorização, combinar um formato com outra área e descobrir que a internet do posto cai continua igual. As restrições que não são código passam a mandar no horizonte. E três cadastros feitos em minutos continuam sendo três cadastros.

## Três problemas em aberto, e como investigá-los
::: aberto Qual horizonte funciona melhor, e para quem?
**Por que está aberto:** Waterman sugere estudos com casos e contextos mais específicos [@waterman2014, p. 281], e não encontramos comparação controlada.
**Método:** experimento de campo em uma organização com muitos times: por três meses, metade usa a janela semanal com análise de restrições, com sorteio da ordem de entrada.
**Dado:** entregas que esperaram, sprints de prateleira, tempo até o primeiro uso.
**Ameaça:** a conversa semanal pode ajudar por si, qualquer que seja o horizonte. Um grupo com reunião e sem análise de restrições separa os efeitos.
**O que mudaria a conclusão:** se os dois grupos com reunião empatarem, o valor está em conversar, e não na janela.
:::

::: aberto A complexidade ou o tamanho?
**Por que está aberto:** o modelo de Boehm usa o tamanho; as entrevistas de Waterman apontam a complexidade [@waterman2014, p. 249-254].
**Método:** reunir projetos com os dois dados, medindo a complexidade pelas dependências entre partes e pelo número de áreas que precisam autorizar.
**Dado:** esforço de base e retrabalho, tirados do repositório, e não da memória.
**Ameaça:** sistemas grandes também tendem a ser complexos, e separar os dois exige muitos casos.
**O que mudaria a conclusão:** se o tamanho sozinho previr o retrabalho, a regra simples vence, e a teoria perde uma força.
:::

::: aberto O que acontece com quem mantém a base?
**Por que está aberto:** os casos que lemos descrevem o conflito de agenda e a sobrecarga [@diana2010, p. 10; @uludag2019, p. 6-7], sem acompanhar as pessoas.
**Método:** entrevistas repetidas durante um ano com quem faz e com quem usa a base.
**Dado:** reconhecimento, promoção, saída do time, horas fora do expediente, sempre com consentimento.
**Ameaça:** quem já saiu não está na amostra, e é quem mais teria a dizer.
**O que mudaria a conclusão:** se o rodízio aliviar a carga sem piorar a base, o arranjo de um dono fixo perde a defesa.
:::

## O que faria esta aula mudar de conselho
Três achados mudariam o texto. Um estudo com times comparáveis em que preparar tudo antes desse resultado melhor **também** em ambiente instável. Uma medida mostrando que as peças de base quase nunca são o que atrasa, e que o foco deveria ser outro. Ou um modo confiável de trocar qualquer peça a qualquer hora, sem custo para quem já usa.

## Leve isto para a próxima conversa
1. Estamos falando de olhar longe ou de construir longe?
2. O que falta para a próxima entrega, incluindo o que não é código?
3. Que peça demora mais que o nosso horizonte, e ela já começou?
4. Que peça pronta ninguém usou?
5. Quem ficou de fora desta base, e nós escolhemos isso ou só aconteceu?

A última pergunta é a que menos aparece em reunião de arquitetura, e a que mais gente fora da sala gostaria de ouvir.
