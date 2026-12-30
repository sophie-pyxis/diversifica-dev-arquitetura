# ideia
## O cruzamento é um fato do desenho, e não do sistema
A primeira passada mostrou que a mesma rede pode ter quatro cruzamentos ou nenhum. Vale transformar isso em definição, porque metade das discussões sobre diagramas confunde duas coisas: a rede e o jeito de desenhá-la.

::: definicao Rede, desenho e cruzamento
Uma **rede** (os matemáticos dizem *grafo*) é uma lista de nós e uma lista de ligações entre pares de nós. Ela não tem posição, tamanho nem cor. Um **desenho** dá a cada nó um ponto da folha e a cada ligação uma linha entre os dois pontos, sem passar por cima de outros nós. Um **cruzamento** é um ponto interno comum a duas dessas linhas.
:::

Um desenho $D$ tem um número de cruzamentos, escrito $\text{cr}(D)$. A rede $G$ tem outro número, que não depende de ninguém: o menor $\text{cr}(D)$ entre todos os desenhos possíveis dela. É o **número de cruzamentos da rede**, $\text{cr}(G)$. A parede do terminal tinha $\text{cr}(D) = 4$ e $\text{cr}(G) = 0$. A diferença entre os dois é trabalho de quem desenha. O que sobra em $\text{cr}(G)$ não é culpa de ninguém.

Essa separação muda a conversa de revisão. "Seu desenho tem cruzamentos demais" pode querer dizer duas coisas. Ou o desenho está longe do melhor possível, e o remédio é mover caixas. Ou a rede é assim, e o remédio é mostrar menos dela. Mover caixas no segundo caso gasta uma tarde e não resolve.

## A regra nasceu entre sociólogos, e não entre programadores
Quem procura a origem do conselho espera achar um manual de engenharia. O levantamento de Marcus Schaefer, que reúne dezenas de versões do problema, conta outra história. A referência geral mais antiga que ele registra é de 1945. O psicólogo Urie Bronfenbrenner descrevia sociogramas, desenhos de quem escolhe quem em um grupo, e dizia que a posição das pessoas era achada por tentativa e erro para reduzir o número de linhas cortadas [@schaefer2013, p. 6].

Na edição de 1953 do livro de Jacob Moreno, o conselho já tem tom de lei: um sociograma legível é um bom sociograma, e para isso os cruzamentos devem ser reduzidos ao mínimo. Edgar Borgatta foi além em 1951. Propôs um procedimento em etapas e o mostrou em uma rede de 26 pessoas e 43 ligações, que caiu de 16 cruzamentos para 2. Schaefer observa que 2 é o mínimo possível naquele caso [@schaefer2013, p. 7].

O receio de Borgatta era de leitura. Na mesma década de 1940, o matemático Pál Turán chegou ao número por outro caminho: trilhos entre fornos de tijolos e pátios de armazenagem. Reduzir o número de trilhos cruzados era a pergunta, e ela segue em parte sem resposta [@hlineny2024, p. 1]. Voltaremos a ela, porque "todas as telas falam com todos os serviços" é exatamente o problema dos tijolos.

Repare no que faltava nas duas histórias. Moreno e Borgatta **afirmaram** que menos cruzamentos dão mais legibilidade. Ninguém mediu. O conselho virou axioma dos programas que desenham redes, e continuou axioma por mais de quarenta anos.

## Nos anos 1990, o axioma virou hipótese
Helen Purchase, então na Austrália, fez a pergunta que faltava: os critérios usados pelos programas ajudam mesmo quem lê? No estudo de 1997 ela comparou cinco. Pelo resumo, reduzir cruzamentos foi, de longe, o mais importante. Reduzir dobras e aumentar simetria tiveram efeito menor. Aumentar o menor ângulo entre linhas de um mesmo nó e alinhar tudo a uma grade não mostraram efeito significativo [@purchase1997].

É daí que sai a ordem desta aula: cruzamentos, dobras, simetria. Ela é um resumo fiel de **um** resultado. As próximas partes mostram o que acontece com ela quando muda a tarefa, o tamanho da rede ou o tipo de diagrama.

A própria autora organizou o que se pode perguntar em três eixos [@purchase2002, p. 256-257], úteis para ler qualquer estudo desta área:

| Eixo | Um lado | O outro lado |
|---|---|---|
| A rede tem sentido? | Abstrata: nós e linhas | De um domínio: classes, processos, sistemas |
| O que se mede? | Preferência: de qual você gosta? | Desempenho: você acerta? Em quanto tempo? |
| O que se varia? | Um critério por vez, à mão | Um programa contra outro |

O estudo de 1997 é abstrato, de desempenho, um critério por vez. O diagrama da sua equipe tem sentido e será usado para trabalhar. Entre uma coisa e outra há uma ponte, e ela precisa ser construída com outros estudos, não suposta.

## A mesma contagem esconde três perguntas
"Quantos cruzamentos?" é a pergunta que um programa responde. Quem lê sente outras duas: **onde** eles estão e **em que ângulo**.

```svg alt="Três desenhos do caminho de A até B: no primeiro, duas outras linhas se cruzam longe dele; no segundo, uma linha corta o caminho quase em ângulo reto; no terceiro, uma linha corta o caminho bem deitada" legenda="A contagem é a mesma nos três: um. Siga A até B com o dedo e repare onde dá vontade de trocar de linha."
<svg viewBox="0 0 400 348" font-family="system-ui"><rect width="400" height="348" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Um cruzamento em cada, três efeitos</text><text x="16" y="54" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">1. longe do caminho</text><path d="M40 88L360 88" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M206 102L262 136" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M262 102L206 136" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="234" cy="119" r="9" fill="none" stroke="#34d399" stroke-width="2.5"/><circle cx="40" cy="88" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="40" y="93" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><circle cx="360" cy="88" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="360" y="93" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">B</text><text x="16" y="160" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">2. sobre o caminho, aberto</text><path d="M40 194L360 194" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M200 170L206 232" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="202.3" cy="194" r="9" fill="none" stroke="#facc15" stroke-width="2.5"/><circle cx="40" cy="194" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="40" y="199" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><circle cx="360" cy="194" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="360" y="199" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">B</text><text x="16" y="266" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">3. sobre o caminho, fechado</text><path d="M40 300L360 300" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M96 284L310 318" fill="none" stroke="#a9b7c6" stroke-width="2"/><circle cx="197" cy="300" r="9" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="40" cy="300" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="40" y="305" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><circle cx="360" cy="300" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="360" y="305" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">B</text></svg>
```

Sobre o **onde**, Colin Ware, Purchase e duas colegas estudaram a busca do caminho mais curto. Depois do comprimento do próprio caminho, os dois fatores que mais pesaram foram a continuidade, isto é, o caminho seguir quase reto, e os cruzamentos [@ware2002]. Weidong Huang, ao citar esse trabalho, destaca o detalhe que muda a prática: contam as linhas que cortam **o caminho procurado**, e não o total do desenho [@huang2008, p. 2].

Sobre o **ângulo**, Huang, Seok-Hee Hong e Peter Eades viram o tempo de resposta cair à medida que o ângulo do cruzamento aumentava, com ganho cada vez menor perto de 90 graus [@huang2008b].

Daí uma definição mais útil para o trabalho do que a contagem pura.

::: definicao Cruzamento que custa, nesta aula
É o cruzamento que está **sobre um caminho que alguém vai seguir**, em **ângulo fechado**, entre linhas **parecidas**. Os três traços vêm de estudos diferentes. Juntá-los em um critério só é proposta desta aula, e não resultado de um experimento.
:::

A terceira condição, linhas parecidas, pertence à aula [aula:notacao]: cor, espessura e traço podem separar duas linhas que se encontram.

## Quatro parentes que se confundem com o cruzamento
Na revisão de um diagrama, quatro defeitos diferentes costumam receber o mesmo nome. Cada um pede um conserto.

| O que se vê | O que é | O que confunde | Conserto |
|---|---|---|---|
| Duas linhas passam uma pela outra | Cruzamento | Em qual das duas eu continuo? | Mudar a ordem, abrir o ângulo |
| Uma linha muda de direção | Dobra | A linha acabou ou virou? | Curva suave, menos cotovelos |
| Duas linhas correm juntas no mesmo trecho | Sobreposição | Quem entrou sai por onde? | Afastar as linhas |
| Uma linha passa por cima de uma caixa | Travessia | Ela para aqui ou segue? | Contornar a caixa |

A sobreposição é a pior das quatro, e contadores automáticos nem sempre a registram. No cruzamento, a continuação reta ainda dá uma pista. Na sobreposição não há pista nenhuma: as ligações A-C e B-D, encostadas em um trecho comum, são indistinguíveis de A-D e B-C. O desenho deixou de dizer qual é a rede. Essa classificação é da aula. No estudo com desenhos à mão que aparece na próxima parte, duas pessoas disseram algo parecido: linha sobre caixa as incomodava mais que linha sobre linha [@purchase2010, p. 86].

## O que a ordem promete e o que ela não promete
"Primeiro cruzamentos, depois dobras, por último simetria" é uma ordem de **desempate**. Os matemáticos chamam de ordem lexicográfica, a mesma do dicionário: a segunda letra só importa quando a primeira empata. Um desenho com 0 cruzamentos e 9 dobras ganha de um com 1 cruzamento e nenhuma dobra.

Ninguém lê diagramas assim. Trocar um cruzamento reto, longe de tudo, por nove cotovelos no caminho principal é um mau negócio. A ordem lexicográfica supõe que nenhuma quantidade de dobras compensa um cruzamento, e nenhum estudo lido aqui mostrou isso. A aula [aula:ponderar] discute o que muda quando critérios se compensam.

Por que ensinar a ordem, então? Porque ela é uma boa ordem de **trabalho**. Tirar cruzamentos mexe na posição das caixas e destrói qualquer alinhamento feito antes. Dobras dependem da posição final. Simetria depende das duas. Fazer na ordem inversa obriga a refazer. Esse argumento é de esforço, vale para qualquer rede e não depende de experimento nenhum.

São duas afirmações com a mesma frase. A ordem de trabalho é segura. A ordem de importância é uma média de poucos estudos, com exceções que este texto vai mostrar.

# imagine
## Onde os fios da caixa de som ajudam e onde enganam
A comparação acerta no principal: prender com fita antes de desembaraçar conserva o nó. Acerta também em um ponto que passa despercebido. Quem desembaraça fios não corta nenhum. As ligações são as mesmas no começo e no fim.

Ela engana em dois pontos. Fio trançado sempre se desfaz com paciência, desde que as pontas estejam soltas. Rede, nem sempre: com seis caixas e nove ligações já existe um caso em que todo desenho tem cruzamento, e a parte "Linha a linha" prova isso. Paciência não vence um teorema.

O segundo engano é o corpo. Um fio que passa sobre o outro continua sendo dois fios, um em cima e um embaixo. Na folha, as duas linhas ocupam o mesmo ponto. É por isso que se desenha uma pequena ponte ou uma folga no encontro: ela devolve ao papel a informação de profundidade que o fio tinha de graça.

## A cidade é uma comparação melhor para quando sobra cruzamento
Pense em uma avenida e nas ruas que a cortam. Ninguém exige uma cidade sem esquinas. O que se faz é tirar as esquinas da via expressa, deixar as que sobram em ângulo reto e pôr placa. São três ações diferentes, e só a primeira reduz a contagem. Um diagrama grande se arruma como a cidade: protege-se o caminho principal, abre-se o ângulo e sinaliza-se o resto.

A cidade também esconde algo. Nela, o cruzamento é um lugar de encontro. No diagrama, duas linhas que se cruzam **não** se encontram, e quem lê pela primeira vez pode achar que sim. Se na sua figura um ponto de junção existe de verdade, ele precisa de uma marca própria, como um círculo cheio.

# preveja
## Prevemos que as pessoas preferem menos cruzamentos, e acertamos
Purchase, Jo-Anne Allder e David Carrington mostraram a 70 estudantes pares de diagramas de classes com a mesma informação. Entre o desenho com menos cruzamentos e o desenho com mais, 93% ficaram com o primeiro. Em diagramas de colaboração, com outros 90 estudantes, foram 91% [@purchase2002, p. 264, 267]. Dos que escolheram o mais limpo, mais de oito em cada dez citaram as linhas cruzadas como motivo.

O resultado parece óbvio. O que veio junto não era. Entre os mesmos 90 estudantes, a preferência por menos dobras ficou em 53%, sem significância [@purchase2002, p. 268]. Depois de entrevistas, os autores propuseram esta prioridade para os dois tipos de diagrama: cruzamentos, alinhamento à grade, direção do fluxo, dobras, direção do texto, largura e fonte [@purchase2002, p. 274].

Compare com a ordem desta aula. Os cruzamentos continuam em primeiro. As **dobras caem para quarto**, atrás de dois critérios que o estudo abstrato não premiou ou nem testou. Para diagramas de software, "depois dos cruzamentos, cuide do sentido da leitura" tem tanto apoio quanto "cuide das dobras".

Há um limite evidente. Preferir não é acertar. Os próprios autores deixaram o desempenho para um estudo posterior [@purchase2002, p. 258]. Você já viu esse problema na aula [aula:eixo]: um desenho agradável pode ser lido errado com muita confiança.

## Prevemos que o olho conta cruzamentos, e ele não conta
Pergunte a alguém qual de dois desenhos tem mais cruzamentos. A resposta costuma vir em segundos, e pode estar invertida. Huang relata uma avaliação informal de Petra Mutzel com dois desenhos da mesma rede, um com 34 cruzamentos e outro com 24. O de 34 pareceu ter **menos** e ser mais legível [@huang2008, p. 1].

A avaliação era informal e não prova um efeito geral. Mesmo assim, é suficiente para derrubar a ideia de que contagem e impressão andam sempre juntas. Cruzamentos concentrados em um canto parecem um borrão só. Espalhados, parecem muitos. É mais um motivo para contar em voz alta, como Inês fez diante da parede.

## Prevemos que todo cruzamento atrasa, e depende do que se procura
Imagine três versões do mesmo desenho: sem cruzamento no caminho, com cruzamentos quase retos e com cruzamentos em ângulo fechado. Em quanto cresce o tempo para (a) seguir o caminho entre dois nós e (b) achar o nó com mais ligações?

Quase todo mundo prevê que os dois crescem parecido. No experimento de Huang, com 16 pessoas e rastreador ocular, o tempo mediano para seguir o caminho foi de 6,8 para 14,7 e 29,4 segundos. Para achar o nó, foi de 16,4 para 20,0 e 23,2 [@huang2008, p. 5]. A primeira tarefa ficou mais de quatro vezes mais lenta. A segunda, cerca de 40%.

A leitura do autor é que cruzamentos pesam quando é preciso **percorrer** linhas. Eles não mudam o lugar das caixas, e quem procura uma caixa não precisa das linhas. A parte "Linha a linha" abre esse estudo e mostra por que nem os 29,4 segundos podem ser atribuídos só ao ângulo.

## Prevemos que o dobro de setas dá o dobro de problema
Uma equipe passa de 10 para 20 ligações entre as duas colunas. Quantos cruzamentos a mais ela deve esperar, se ninguém cuidar da ordem? A intuição diz o dobro.

A conta diz mais de quatro vezes. Suponha que nenhuma caixa se repete e que a ordem é qualquer uma. Cada **par** de ligações tem metade da chance de se cruzar, porque inverter a ordem de duas caixas troca um caso pelo outro. O número esperado é metade do número de pares: com 10 ligações, $\frac{1}{2}\binom{10}{2} = 22{,}5$. Com 20, $\frac{1}{2}\binom{20}{2} = 95$.

Quem cresce é o número de pares, e pares crescem com o quadrado. Um diagrama não fica ruim aos poucos. Ele parece bom por meses e desaba em um trimestre com três integrações novas. É por isso que o momento de arrumar é antes de precisar.

## Prevemos que quem desenha percebe o que está fazendo
Em outro estudo, 17 pessoas receberam listas de ligações e um lápis digital. A instrução era desenhar a rede o melhor possível. Treze delas disseram na entrevista que era preciso evitar cruzamentos. Na rede menor, 11 dos 17 desenhos ficaram sem nenhum. Na maior, com 18 ligações, só 6, e um deles chegou a 22 [@purchase2010, p. 84, 86].

A experiência pesou mais do que a intenção. Quem tinha contato com computação ou redes deixou, em média, 0,75 cruzamento por desenho. Quem não tinha, 3,44 [@purchase2010, p. 86]. A amostra é pequena e os dois grupos podem diferir em muito mais do que isso. A lição para a equipe é modesta: querer um desenho limpo não produz um desenho limpo. É preciso um procedimento, e a próxima parte traz um.

::: experimento Um minuto com um colega
Escolha um diagrama da sua equipe com pelo menos dez setas. Escreva em um papel quantos cruzamentos você **acha** que há. Peça o mesmo a uma colega. Depois contem juntas, com o dedo. Compare os três números. Se a sua estimativa errou por mais de um terço, desconfie das próximas vezes em que disser "está limpo".
:::

# rodar
## Contar cruzamentos é contar pares fora de ordem
Inês contou quatro cruzamentos apontando com o dedo. Há um modo de contar sem olhar o desenho, só com as duas listas. Ele explica por que mudar a ordem resolve e por que alinhar não.

::: teorema Duas colunas
Ponha os nós em duas colunas paralelas, com ligações em linha reta de uma à outra. A ligação que sai da posição $a$ e chega à posição $b$ cruza a que sai de $c$ e chega a $d$ se, e somente se, $(a-c)(b-d) < 0$.
:::

::: demonstracao
Ande da coluna esquerda ($s=0$) até a direita ($s=1$). A altura da primeira linha é $(1-s)a + sb$, e a da segunda é $(1-s)c + sd$. A diferença entre as duas é $(1-s)(a-c) + s(b-d)$, uma função que varia em linha reta com $s$. Ela começa em $a-c$ e termina em $b-d$. Se os sinais são opostos, ela passa por zero em exatamente um ponto do meio, e as linhas se cruzam ali. Se os sinais são iguais, ela não troca de sinal e não há encontro. Se um dos dois é zero, as linhas partem do mesmo nó ou chegam ao mesmo nó, e o único encontro é no próprio nó, que não conta.
:::

Repare no que **não** aparece na fórmula: a distância entre as caixas, o alinhamento, o tamanho. Só a ordem conta. A régua de Hugo muda distâncias. Por isso ela não tira cruzamento nenhum.

```svg alt="Três telas ligadas a três serviços; abaixo, a sequência de chegadas 2, 3, 2, 1 e os quatro pares fora de ordem" legenda="Numere os serviços de cima para baixo. Leia as setas pela saída e anote a chegada. Cada par em que um número maior vem antes de um menor é um cruzamento."
<svg viewBox="0 0 400 328" font-family="system-ui"><rect width="400" height="328" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Contar é comparar duas ordens</text><path d="M80 70L320 132" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M80 70L320 194" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M80 132L320 132" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M80 194L320 70" fill="none" stroke="#f472b6" stroke-width="2.5"/><rect x="6" y="54" width="76" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="44" y="75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">App</text><rect x="6" y="116" width="76" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="44" y="137" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Totem</text><rect x="6" y="178" width="76" height="32" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="44" y="199" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Painel</text><rect x="318" y="54" width="76" height="32" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="356" y="75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Rotas</text><rect x="318" y="116" width="76" height="32" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="356" y="137" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Tarifas</text><rect x="318" y="178" width="76" height="32" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="356" y="199" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Avisos</text><text x="200" y="244" font-size="15" fill="#a9b7c6" text-anchor="middle">chegadas, na ordem de saída:</text><circle cx="116" cy="272" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="116" y="277" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><circle cx="172" cy="272" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="172" y="277" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">3</text><circle cx="228" cy="272" r="15" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="228" y="277" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2</text><circle cx="284" cy="272" r="15" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="284" y="277" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">1</text><text x="200" y="312" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">pares fora de ordem: 3-2, 2-1, 3-1, 2-1</text></svg>
```

Um par em que o maior vem antes do menor se chama **inversão**. É a mesma quantidade que mede o quanto uma lista está desordenada. Para uma lista de $m$ ligações, dá para contar inversões enquanto se ordena, juntando metades já ordenadas, em tempo proporcional a $m \log m$. Contar, portanto, é barato mesmo em redes grandes. O caro é outra coisa: escolher a ordem.

O programa abaixo faz com seis ordens o que a equipe fez com seis papéis.

```python rodar
from itertools import permutations

telas = ["App", "Totem", "Painel"]
ligacoes = [
    ("App", "Tarifas"),
    ("App", "Avisos"),
    ("Totem", "Tarifas"),
    ("Painel", "Rotas"),
]


def cruzamentos(ordem):
    pares = [(telas.index(a), ordem.index(b)) for a, b in ligacoes]
    return sum((a - c) * (b - d) < 0 for i, (a, b) in enumerate(pares) for c, d in pares[i + 1 :])


def todas():
    return sorted((cruzamentos(o), o) for o in permutations(["Rotas", "Tarifas", "Avisos"]))


for n, ordem in todas():
    print(n, " > ".join(ordem))
```

Há uma ordem com zero e uma com quatro, a que estava na parede. O organograma da gerência, na decisão da primeira passada, era a **pior** das seis. Não por azar: quem ordena por hierarquia ordena por outra coisa, e nada faz essa outra coisa coincidir com as ligações.

## A regra da média acha o zero quando ele existe
Com três serviços há seis ordens. Com dez, há mais de três milhões. Ninguém testa todas com papéis. A regra mais usada cabe em uma frase: **ponha cada caixa na altura média de quem fala com ela.**

No terminal, numere as telas de cima para baixo: App 1, Totem 2, Painel 3. Avisos só fala com o App: média 1. Tarifas fala com App e Totem: média 1,5. Rotas só fala com o Painel: média 3. Ordene pelas médias: Avisos, Tarifas, Rotas. É a resposta da primeira passada, em meio minuto e sem tentativa.

::: teorema A média não deixa escapar um zero
Fixe a ordem da esquerda. Se alguma ordem da direita dá zero cruzamentos, então ordenar a direita pela média das posições das vizinhas também dá zero.
:::

::: demonstracao
Tome uma ordem sem cruzamentos, e nela uma caixa $u$ antes de $v$. Nenhuma vizinha de $u$ pode estar abaixo de uma vizinha de $v$, porque isso seria um par fora de ordem. Então a vizinha mais baixa de $u$ está na altura da vizinha mais alta de $v$, ou acima dela. A média de $u$ não passa da sua vizinha mais baixa, e a média de $v$ não fica acima da sua vizinha mais alta. Logo a média de $u$ é menor ou igual à de $v$, e a regra respeita a ordem boa.

Falta o empate. Se as médias são iguais, todas as desigualdades viram igualdades: $u$ e $v$ têm uma única vizinha, a mesma. As duas ligações saem do mesmo nó e não se cruzam em nenhuma das ordens.
:::

A regra garante o zero quando o zero existe. Quando não existe, ela dá uma boa resposta, sem garantia de ser a melhor. A parte "Linha a linha" mede a distância.

## Um roteiro de oito passos para o seu diagrama
Este roteiro serve para papel, quadro branco ou editor. A ordem dos passos é da aula. Onde há estudo por trás, ele está citado.

1. **Escreva a pergunta da figura.** "Se este serviço parar, quem sente?" Sem pergunta não há caminho principal, e sem caminho principal todos os cruzamentos parecem iguais. A aula [aula:umponto] trata desse passo.
2. **Marque o caminho principal.** É a sequência de setas que responde à pergunta. Engrosse a linha.
3. **Conte.** Escreva o número total e, ao lado, quantos estão sobre o caminho principal.
4. **Fixe um lado.** Escolha a coluna, linha ou camada cuja ordem tem sentido para quem lê, e não mexa nela.
5. **Ordene o outro lado pela média.** Depois fixe esse e repita com o primeiro. Pare quando o número deixar de cair.
6. **Faça a conta do possível.** Compare o número de ligações com o limite da parte "Linha a linha". Se passou do limite, pare de mover caixas.
7. **Trate o que sobrou.** Tire do caminho principal, abra o ângulo, marque a passagem com uma folga. Só então cuide de dobras e simetria.
8. **Teste com duas pessoas** que não desenharam. Peça que sigam o caminho em voz alta. Onde a voz para, há um defeito.

```svg alt="Três caixas: se dá zero, mude a ordem; se sobram poucos, tire do caminho principal e abra o ângulo; se sobram muitos, divida, agrupe ou use tabela" legenda="Leia de cima para baixo e pare na primeira que servir. A ordem é proposta da aula."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Depois de contar: três saídas</text><rect x="16" y="42" width="368" height="52" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="28" y="62" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">1. Dá para chegar a zero?</text><text x="28" y="82" font-size="15" fill="#e6edf3" text-anchor="start">mude a ordem e pare aí</text><rect x="16" y="104" width="368" height="52" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="28" y="124" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">2. Sobraram poucos?</text><text x="28" y="144" font-size="15" fill="#e6edf3" text-anchor="start">tire do caminho principal e abra o ângulo</text><rect x="16" y="166" width="368" height="52" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="28" y="186" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">3. Sobraram muitos?</text><text x="28" y="206" font-size="15" fill="#e6edf3" text-anchor="start">divida, agrupe ou troque por tabela</text></svg>
```

## Três modos de mostrar menos
Quando o passo 6 diz que não há saída, restam três caminhos honestos. Nenhum deles é gratuito.

**Dividir.** Duas figuras, cada uma com a sua pergunta. O cruzamento some porque as linhas não estão mais na mesma folha. O preço é a leitora juntar as duas na cabeça. O conjunto de figuras é assunto da aula [aula:visoesconjunto].

**Agrupar.** Três serviços que recebem as mesmas ligações viram uma caixa, e nove setas viram três. O preço é que a figura deixa de dizer se **todas** as ligações existem ou só algumas. Se uma delas não existe, a caixa mente. Escreva a exceção.

**Repetir a caixa.** Tarifas aparece duas vezes, uma perto do App e outra perto do Totem. Pesquisadores chamam isso de dividir um vértice. Anaïs Villedieu, em tese na Universidade Técnica de Viena, lembra a vantagem sobre apagar ligações: nada se perde, e o custo é o peso visual das cópias [@villedieu2023, p. 82]. A ideia também foi estudada no Brasil, em dissertação da UFPR sobre tornar redes planas por divisão de vértices [@inacio2003]. O risco no trabalho é outro: a leitora vê duas caixas e conclui que há dois sistemas. Uma marca visível de repetição, com o mesmo nome, é obrigatória.

## Quando sobram muitos, cruze em bloco
Há uma saída intermediária, que veio dos mapas de metrô. Quando cinco linhas paralelas precisam trocar de lugar com outras quatro, os cruzamentos são vinte, qualquer que seja o traçado. Espalhados pelo mapa, são vinte dúvidas. Reunidos em um só ponto, em que um feixe inteiro passa por outro, viram **um** lugar para o olho resolver.

Os pesquisadores chamam isso de cruzamento em bloco. O levantamento de Hsiang-Yun Wu e colegas sobre mapas de transporte observa que ele pode dar uma aparência mais limpa mesmo quando o número de cruzamentos individuais é **maior** [@wu2020, seção 4.2]. É mais um caso em que a contagem crua aponta para o lado errado.

No seu diagrama, a versão caseira é escolher um corredor. Todas as setas de monitoramento descem por uma faixa à direita, por exemplo, e cruzam o fluxo principal em uma única altura, em ângulo reto. A contagem não muda. O número de lugares onde alguém precisa pensar, sim.

## Um teste A/B que cabe em uma tarde
Discutir gosto não termina. Medir termina. Este protocolo usa dois desenhos da mesma rede e poucas pessoas.

1. Escolha duas perguntas de caminho e uma de localização ("onde está o serviço de Tarifas?").
2. Metade das pessoas vê primeiro o desenho A, a outra metade vê primeiro o B. Troque os nomes das caixas entre um e outro, para ninguém responder de memória.
3. Anote o tempo e o acerto. Não ajude.
4. Para cada pessoa, veja em qual desenho ela foi melhor.

Quantas pessoas? Se os dois desenhos fossem iguais, cada pessoa teria chance 1/2 de ir melhor em cada um. A chance de **cinco em cinco** irem melhor no mesmo desenho, escolhido antes do teste, seria $1/2^5$, cerca de 3%. Sete ou mais em oito, 3,5%. Oito ou mais em dez, 5,5%.

::: limite O que cinco em cinco não diz
Diz que a direção provavelmente não é acaso, para pessoas como aquelas, naquela rede e naquelas perguntas. Não diz o tamanho do ganho. E perde o sentido se você olhar os resultados, trocar a pergunta e testar de novo até sair cinco.
:::

# linhas
## Quantas ligações cabem sem cruzar
No desafio da primeira passada, nove ligações entre três telas e três serviços não couberam sem cruzamento, e oito couberam. Isso não é um acidente do número seis. Existe um limite para qualquer rede, e ele se calcula com uma conta de subtrair.

O ponto de partida é a relação de Euler. Em um desenho sem cruzamentos de uma rede ligada, com $n$ nós, $m$ ligações e $f$ regiões (contando a região de fora), vale $n - m + f = 2$.

::: teorema O limite do plano
Seja uma rede com $n \ge 3$ nós, sem ligações repetidas nem laços, desenhada sem cruzamentos. Então $m \le 3n - 6$. Se os nós se dividem em dois grupos e só há ligações entre grupos diferentes, então $m \le 2n - 4$.
:::

::: demonstracao
Acrescentar ligações até a rede ficar ligada só torna a afirmação mais forte, então suponha que ela é ligada. Ande pela borda de cada região e conte as ligações percorridas. Cada ligação é percorrida duas vezes ao todo, uma de cada lado. A soma das contagens é $2m$. Como não há ligações repetidas, cada borda tem pelo menos 3 passos, e $3f \le 2m$. Pela relação de Euler, $f = 2 - n + m$. Substituindo, $6 - 3n + 3m \le 2m$, ou seja, $m \le 3n - 6$.

Com dois grupos, um passeio fechado alterna de grupo a cada passo e tem comprimento par. Cada borda tem então pelo menos 4 passos, e $4f \le 2m$. A mesma substituição dá $m \le 2n - 4$.
:::

O diagrama "telas de um lado, serviços do outro" é o segundo caso. Com três e três, $n = 6$ e o limite é $2 \times 6 - 4 = 8$. São nove ligações. A nona cruza alguma coisa, sempre, em qualquer desenho, com linhas retas ou curvas.

```svg alt="Anel de seis nós alternando telas e serviços; uma ligação por dentro, uma por fora, e a terceira, tracejada, corta a de dentro" legenda="Azul: telas A1, A2 e A3. Verde: serviços T, V e R. Qualquer desenho das nove ligações tem este problema em algum lugar."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">O anel separa dentro e fora</text><path d="M200 70L276.21 114" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M276.21 114L276.21 202" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M276.21 202L200 246" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M200 246L123.79 202" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M123.79 202L123.79 114" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M123.79 114L200 70" fill="none" stroke="#a9b7c6" stroke-width="3"/><path d="M200 70L200 246" fill="none" stroke="#facc15" stroke-width="3"/><path d="M276 202C350 260 330 20 200 38C130 44 90 70 124 114" fill="none" stroke="#c084fc" stroke-width="3"/><path d="M123.79 202L276.21 114" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 6"/><circle cx="200" cy="158" r="10" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle cx="200" cy="70" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">A1</text><circle cx="276.21" cy="114" r="15" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="276.21" y="119" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">T</text><circle cx="276.21" cy="202" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="276.21" y="207" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">A2</text><circle cx="200" cy="246" r="15" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="200" y="251" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">V</text><circle cx="123.79" cy="202" r="15" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="123.79" y="207" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">A3</text><circle cx="123.79" cy="114" r="15" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="123.79" y="119" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">R</text><text x="16" y="284" font-size="15" fill="#a9b7c6" text-anchor="start">amarela por dentro, roxa por fora,</text><text x="16" y="304" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">e a tracejada não tem por onde passar</text></svg>
```

A figura mostra a mesma prova com outro argumento, o da dica do desafio. O anel fecha uma curva, e uma curva fechada separa dentro de fora. Cada diagonal que passa por dentro bloqueia as outras duas por dentro. Uma vai por dentro, outra por fora, e a terceira não tem lado.

A conta vale também para o primeiro caso. Cinco sistemas em que cada um fala com todos os outros têm 10 ligações. O limite é $3 \times 5 - 6 = 9$. **Cinco sistemas totalmente integrados não cabem em uma folha sem cruzamento.** É um bom argumento para levar a uma reunião de integração, e ele não depende do talento de quem desenha.

O limite funciona em uma direção só. Passar dele prova que há cruzamento. Ficar abaixo não prova que não há. Uma rede de 100 caixas pode ter poucas ligações e esconder em um canto as nove ligações do desafio. Para decidir de verdade existe um critério completo: uma rede cabe no plano exatamente quando não contém, talvez com nós a mais no meio das linhas, um dos dois padrões que você acabou de ver, os cinco todos com todos ou os três com três. Alexandre Noma, em dissertação na USP, descreve e compara programas que decidem isso em tempo proporcional ao tamanho da rede. A resposta deles vem com justificativa: o desenho, quando existe, ou o padrão proibido encontrado [@noma2003].

## Quando não cabe, quantos sobram no mínimo
O limite vira uma estimativa do que sobra. Se um desenho tem $\text{cr}$ cruzamentos, apague uma ligação de cada um. São no máximo $\text{cr}$ ligações apagadas, e o que resta não tem cruzamento. Logo:

$$ \text{cr}(G) \ge m - (3n - 6), \qquad \text{ou } m - (2n - 4) \text{ com dois grupos.} $$

Uma plataforma com 20 serviços e 60 chamadas tem pelo menos $60 - 54 = 6$ cruzamentos, no melhor desenho que alguém possa fazer. Antes de pedir "um desenho limpo" de tudo, faça essa subtração.

Para redes densas a estimativa é fraca, porque cada ligação apagada costuma ter vários cruzamentos. Um argumento de sorteio a melhora muito. O resultado se chama **lema dos cruzamentos**. Foi provado de modo independente por Ajtai, Chvátal, Newborn e Szemerédi e por Leighton, e a prova abaixo é a versão probabilística usual, resumida por Schaefer [@schaefer2013, p. 4].

::: teorema Lema dos cruzamentos
Se $m \ge 4n$, então $\text{cr}(G) \ge \dfrac{m^3}{64\, n^2}$.
:::

::: demonstracao
Tome um desenho com o menor número de cruzamentos. Nele, duas ligações que saem do mesmo nó não se cruzam: se cruzassem, trocar os trechos entre o nó e o cruzamento daria um desenho com menos. Então cada cruzamento envolve quatro nós diferentes.

Sorteie nós: cada um fica com probabilidade $p$, de modo independente. Uma ligação sobrevive com probabilidade $p^2$, e um cruzamento, com $p^4$. No que restou, vale a estimativa anterior, na forma mais fraca $\text{cr} \ge m - 3n$, que serve para qualquer $n$. Tirando a média dos dois lados, $p^4\,\text{cr}(G) \ge p^2 m - 3pn$. Divida por $p^4$ e escolha $p = 4n/m$, que é no máximo 1 por hipótese:

$$ \text{cr}(G) \ge \frac{m}{p^2} - \frac{3n}{p^3} = \frac{m^3}{16 n^2} - \frac{3 m^3}{64 n^2} = \frac{m^3}{64 n^2}. $$
:::

O que importa no trabalho é o **cubo**. Dobrar o número de ligações entre os mesmos sistemas multiplica por oito o piso garantido pelo lema. Um mapa de integrações que cresce sem ganhar caixas piora muito mais depressa do que a intuição sugere.

A constante 1/64 melhora aos poucos. Schaefer registra 1/29, para $m > 7n$ [@schaefer2013, p. 45]. Em 2024, Aaron Büngener e Michael Kaufmann chegaram a 1/27,48, para $m > 6{,}77n$ [@bungener2024]. Para o seu diagrama, a diferença não existe. Para a teoria, é um dos modos de medir o quanto ainda não se entende.

## Todos com todos: o problema dos tijolos
E quando cada tela fala com cada serviço? Em duas colunas, cada par de telas e cada par de serviços produzem um cruzamento. Com $m$ telas e $n$ serviços são $\binom{m}{2}\binom{n}{2}$. Com quatro e quatro, 36.

Agora ponha as telas em uma linha horizontal e os serviços em uma vertical, metade de cada lado do centro.

```svg alt="À esquerda, quatro telas e quatro serviços em duas colunas, um novelo; à direita, as telas em uma linha horizontal e os serviços em uma vertical, com quatro cruzamentos marcados" legenda="As ligações são as mesmas: todas com todos. Só a posição mudou. O número 4 é o menor possível para este caso."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">16 ligações, 36 ou 4 cruzamentos</text><path d="M34 70L140 70" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 70L140 120" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 70L140 170" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 70L140 220" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 120L140 70" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 120L140 120" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 120L140 170" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 120L140 220" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 170L140 70" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 170L140 120" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 170L140 170" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 170L140 220" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 220L140 70" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 220L140 120" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 220L140 170" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M34 220L140 220" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><circle cx="34" cy="70" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><circle cx="140" cy="70" r="8" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="34" cy="120" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><circle cx="140" cy="120" r="8" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="34" cy="170" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><circle cx="140" cy="170" r="8" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="34" cy="220" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><circle cx="140" cy="220" r="8" fill="#34d399" stroke="#34d399" stroke-width="2"/><path d="M198 146L286 62" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M198 146L286 104" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M198 146L286 188" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M198 146L286 230" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M242 146L286 62" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M242 146L286 104" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M242 146L286 188" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M242 146L286 230" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M330 146L286 62" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M330 146L286 104" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M330 146L286 188" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M330 146L286 230" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M374 146L286 62" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M374 146L286 104" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M374 146L286 188" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><path d="M374 146L286 230" fill="none" stroke="#a9b7c6" stroke-width="1.6"/><circle cx="315.3" cy="174" r="7" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="315.3" cy="118" r="7" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="256.7" cy="174" r="7" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="256.7" cy="118" r="7" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><circle cx="198" cy="146" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><circle cx="242" cy="146" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><circle cx="330" cy="146" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><circle cx="374" cy="146" r="8" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><circle cx="286" cy="62" r="8" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="286" cy="104" r="8" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="286" cy="188" r="8" fill="#34d399" stroke="#34d399" stroke-width="2"/><circle cx="286" cy="230" r="8" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="87" y="260" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">em colunas: 36</text><text x="286" y="260" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">em cruz: 4</text></svg>
```

::: teorema Desenho em cruz
Esse desenho tem $Z(m,n) = \left\lfloor\frac{m}{2}\right\rfloor \left\lfloor\frac{m-1}{2}\right\rfloor \left\lfloor\frac{n}{2}\right\rfloor \left\lfloor\frac{n-1}{2}\right\rfloor$ cruzamentos.
:::

::: demonstracao
As duas linhas dividem a folha em quatro cantos, e cada ligação fica em um só. Em um canto, tome duas telas e dois serviços. Das ligações entre eles, só um par se cruza: a da tela de dentro com o serviço de fora e a da tela de fora com o serviço de dentro. Então cada canto tem um cruzamento por par de telas e par de serviços daquele lado.

Somando os lados, o total é o produto de dois fatores. O das telas é $\binom{\lfloor m/2 \rfloor}{2} + \binom{\lceil m/2 \rceil}{2}$. Se $m = 2k$, ele vale $k(k-1)$. Se $m = 2k+1$, vale $k^2$. Nos dois casos é $\lfloor m/2 \rfloor \lfloor (m-1)/2 \rfloor$. O fator dos serviços é igual, com $n$.
:::

O programa confere a fórmula desenhando e contando.

```python rodar
def formula(m, n):
    return (m // 2) * ((m - 1) // 2) * (n // 2) * ((n - 1) // 2)


def eixo(k):
    metade = k // 2
    return [-i for i in range(1, metade + 1)] + [i for i in range(1, k - metade + 1)]


def cruzam(x1, y1, x2, y2):
    mesmo_lado = x1 * x2 > 0 and y1 * y2 > 0
    return mesmo_lado and ((abs(x1) - abs(x2)) * (abs(y1) - abs(y2)) > 0)


def desenho(m, n):
    fios = [(x, y) for x in eixo(m) for y in eixo(n)]
    return sum(cruzam(*p, *q) for i, p in enumerate(fios) for q in fios[i + 1 :])


print("telas x servicos  ligacoes  desenho  formula")
for m, n in [(3, 3), (3, 4), (4, 4), (5, 5), (6, 6), (4, 10)]:
    print(f"{m:5} x {n:<9}{m * n:9}{desenho(m, n):9}{formula(m, n):9}")
```

Kazimierz Zarankiewicz publicou em 1955 a prova de que esse desenho é o melhor possível. A prova tinha um erro, descrito depois por Richard Guy. Hoje se sabe que a fórmula está certa quando o menor dos dois lados tem até 6 nós, e em mais alguns casos, como 8 por 10. No geral, continua uma **conjectura** [@clancy2020, p. 9-10, 74]. Uma pergunta que cabe em um guardanapo está aberta há mais de setenta anos.

Para o seu trabalho, a resposta conhecida chega longe: até seis telas com qualquer número de serviços. E a lição prática é a comparação. A posição em cruz tira 32 dos 36 cruzamentos. Quem só reordena colunas todos-com-todos não tira nenhum, porque todas as ordens dão o mesmo número.

## Por que nenhum programa garante o melhor desenho
Editores de diagrama têm um botão "organizar". Ele não promete o mínimo, e não é preguiça de quem o fez.

Michael Garey e David Johnson provaram em 1983 que achar o número de cruzamentos de uma rede é um problema NP-completo [@garey1983]. Em palavras comuns: não se conhece método que resolva todos os casos em tempo razoável, e achar um resolveria de uma vez milhares de outros problemas tidos como difíceis. A dificuldade resiste a quase tudo que se tentou para contorná-la.

| Restrição que parece ajudar | O que se provou |
|---|---|
| Rede que seria plana sem **uma** ligação | Continua difícil [@cabello2013, p. 1] |
| Cada nó com só três ligações | Continua difícil [@cabello2013, p. 1] |
| Rede parecida com uma linha grossa, de largura 12 | Continua difícil [@hlineny2024, p. 1] |
| Aceitar uma resposta perto da melhor | Existe um fator abaixo do qual também é difícil [@cabello2012, p. 1] |
| Perguntar só "dá com até $k$ cruzamentos?", com $k$ pequeno e fixo | Fica tratável [@hlineny2024, p. 2] |

A primeira linha é a mais surpreendente. Saber que a rede fica plana sem uma única seta não facilita achar o melhor desenho com ela. A última é a que salva o dia a dia: diagramas bons têm poucos cruzamentos, e para poucos a busca é viável.

Entre os dois extremos, a teoria tem um vão. Julia Chuzhoy e Zihan Tan mostraram em 2022 um método com garantia melhor que as anteriores para redes em que nenhum nó tem ligações demais, e descrevem a distância entre o que se sabe fazer e o que se sabe impossível como grande [@chuzhoy2022, p. 1].

::: limite O que "difícil" não quer dizer
NP-completo fala do pior caso, com redes que crescem sem limite. Não diz que o **seu** diagrama de 15 caixas é difícil. Um programa resolve muitos casos pequenos por completo, e você resolve vários à mão. O resultado diz que é inútil esperar uma garantia geral de um botão.
:::

## Duas colunas: difícil no papel, mansa na prática
O caso da parede é mais restrito: duas colunas, uma delas fixa. Mesmo assim, achar a melhor ordem da outra é difícil no mesmo sentido [@junger1997, p. 1]. A regra da média resolve quando a resposta é zero. E quando não é?

A chave é que o total se separa em pares. Para duas caixas $u$ e $v$ da direita, chame de $c_{uv}$ os cruzamentos entre as ligações delas quando $u$ fica acima. O total de qualquer ordem é a soma de um número por par, $c_{uv}$ ou $c_{vu}$. Nenhuma ordem pode fazer melhor que escolher o menor dos dois em todos os pares:

$$ \text{cr} \ge \sum_{\{u,v\}} \min(c_{uv}, c_{vu}). $$

É um piso. Pode não ser atingível, porque as escolhas de par podem se contradizer: $u$ acima de $v$, $v$ acima de $w$ e $w$ acima de $u$. É daí que vem a dificuldade. Quando não há contradição, o piso **é** a resposta.

O programa compara a ordem original, a da média, a melhor de todas e o piso, em seis redes sorteadas com seis caixas de cada lado.

```python rodar
from itertools import permutations
import random


def cruza(viz, ordem):
    total = 0
    for i, u in enumerate(ordem):
        for v in ordem[i + 1 :]:
            total += sum(a > b for a in viz[u] for b in viz[v])
    return total


def rede(semente, n=6, ligacoes=14):
    r = random.Random(semente)
    todas = [(a, b) for a in range(n) for b in range(n)]
    viz = {b: [] for b in range(n)}
    for a, b in r.sample(todas, ligacoes):
        viz[b].append(a)
    return {b: v for b, v in viz.items() if v}


def pela_media(viz):
    return sorted(viz, key=lambda b: sum(viz[b]) / len(viz[b]))


def piso(viz):
    nos = list(viz)
    return sum(
        min(cruza(viz, (u, v)), cruza(viz, (v, u))) for i, u in enumerate(nos) for v in nos[i + 1 :]
    )


print("rede  sorteada  media  melhor  piso")
for s in range(1, 7):
    v = rede(s)
    melhor = min(cruza(v, o) for o in permutations(v))
    print(f"{s:4}{cruza(v, sorted(v)):10}{cruza(v, pela_media(v)):7}{melhor:8}{piso(v):6}")
```

Em cinco das seis redes a média chegou ao melhor. Na sexta ficou um cruzamento acima. Nas seis, o piso e o melhor coincidem. São seis redes pequenas, não uma prova.

Para uma medida séria, Michael Jünger e Petra Mutzel calcularam a resposta exata em centenas de casos e compararam sete regras. Com um lado fixo e redes ralas, a média ficou entre 1% e 4% acima do ótimo, e a mediana, cerca de 10% [@junger1997, p. 11]. O piso também ficou muito perto do ótimo. Quando os **dois** lados podiam mudar, o quadro virou: nas redes mais ralas, a melhor regra ficou de 5 a 33 vezes acima do mínimo [@junger1997, p. 13].

O contraste ensina onde gastar esforço. Fixe um lado que tenha sentido para quem lê, e a regra da média serve. Se os dois lados estão soltos, não confie na primeira resposta: comece de várias ordens diferentes.

Em dissertação na Unicamp, João Marchete Filho usou outra estrutura de dados, a árvore PQR, para melhorar a média e a mediana em desenhos por camadas. Os métodos novos reduziram mais os cruzamentos em 42% dos casos e empataram em 45%, em tempo que permite uso interativo [@marchete2013]. Os empates dizem tanto quanto as vitórias: perto da metade das redes de teste já estava bem servida pela regra velha.

## Um experimento por dentro: 6,8, 14,7 e 29,4 segundos
Agora o outro lado da aula: o que cruzamentos fazem com pessoas. O estudo de Huang é bom para ler devagar, porque o autor publicou os desenhos, os tempos e as próprias dúvidas.

**O desenho.** Dezesseis pessoas, seis figuras. Três delas mostravam a mesma rede de 32 nós e 43 ligações. O caminho certo ficou no mesmo lugar nas três. Em volta dele, o resto da rede foi movido: sem cruzar o caminho, cruzando quase em 90 graus, cruzando em ângulo fechado. Cada pessoa fez três tarefas: seguir o caminho com as pontas destacadas, seguir sem destaque e achar o nó com mais ligações [@huang2008, p. 2-3].

```svg alt="Barras: no caminho, 6,8, 14,7 e 29,4 segundos; no nó, 16,4, 20,0 e 23,2" legenda="Tempo mediano de 16 pessoas. Em cima, a espera mais que quadruplica. Embaixo, cresce bem menos."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">O mesmo caminho, três vizinhanças</text><text x="16" y="54" font-size="15" fill="#a9b7c6" text-anchor="start">seguir um caminho</text><rect x="16" y="64" width="42.903" height="24" rx="3" fill="#34d399"/><text x="66.903" y="81" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">6,8 s, sem cruzar</text><rect x="16" y="95" width="92.862" height="24" rx="3" fill="#facc15"/><text x="116.862" y="112" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">14,7 s, ângulo aberto</text><rect x="16" y="126" width="185.283" height="24" rx="3" fill="#fb8b8b"/><text x="209.283" y="143" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">29,4 s, ângulo fechado</text><text x="16" y="180" font-size="15" fill="#a9b7c6" text-anchor="start">achar o nó com mais ligações</text><rect x="16" y="190" width="103.131" height="24" rx="3" fill="#34d399"/><text x="127.131" y="207" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">16,4 s, sem cruzar</text><rect x="16" y="221" width="125.811" height="24" rx="3" fill="#facc15"/><text x="149.811" y="238" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">20,0 s, ângulo aberto</text><rect x="16" y="252" width="146.286" height="24" rx="3" fill="#fb8b8b"/><text x="170.286" y="269" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">23,2 s, ângulo fechado</text></svg>
```

**O que os olhos fizeram.** Com cruzamentos quase retos, o olhar ficou mais lento e continuou suave. Com ângulos fechados, ia e voltava em torno do ponto de encontro. Uma pessoa comentou que cruzamentos a afetam, exceto em ângulo reto [@huang2008, p. 5].

**O que o estudo não separa.** O desenho de ângulo fechado tem também **mais** cruzamentos que o de ângulo aberto. O autor avisa que não dá para atribuir a diferença só ao ângulo [@huang2008, p. 6]. E, nesses três desenhos, ninguém errou o caminho, porque só havia um. O efeito medido é de tempo.

**O achado que ninguém procurava.** No outro conjunto de figuras, o caminho mais curto passava longe da reta entre os dois nós. Quinze das 16 pessoas começaram por um caminho mais comprido que seguia na direção do destino [@huang2008, p. 5]. Huang chamou isso de tendência ao caminho geométrico: o olho vai para onde o alvo está, mesmo quando a seta não vai.

Essa tendência tem consequência direta para a sua figura. **Um caminho que volta atrás engana mais que um cruzamento reto.** Se a resposta certa é uma seta que dá a volta, as pessoas a encontrarão por último.

E ela não parece ser só do olho. Em um estudo com oito pessoas cegas ou com baixa visão que liam redes em relevo, uma participante seguiu com o dedo a ligação que apontava para o destino, achou um beco e voltou [@yang2020, p. 9]. É um caso, não uma medida. Mostra que a mão também usa a geometria como palpite.

## Por que a linha vizinha freia o olho
Os tempos de Huang têm uma explicação possível em outra ciência. Desde os anos 1980, psicólogos estudam uma tarefa mínima: há duas curvas na tela, e a pessoa diz se dois pontos estão na mesma curva. Parece instantâneo. Não é. O tempo cresce com o comprimento da curva, como se algo andasse por ela.

Daniel Schmid e Heiko Neumann resumem o que se sabe em um artigo de 2025. A atenção se espalha pela curva a partir do ponto de partida, e a velocidade depende dos **vizinhos**. Quando a outra curva está longe, a atenção avança em passos largos. Quando está perto, avança em passos curtos, porque só uma parte mais fina da visão consegue separar as duas [@schmid2025]. Os autores constroem um modelo do cérebro que reproduz esse comportamento. O modelo é uma hipótese. A dependência da distância vem de experimentos anteriores, que eles citam.

A ligação com diagramas é inferência desta aula, e dá três previsões que combinam com o que foi medido:

- Um cruzamento em **ângulo fechado** mantém as duas linhas próximas por um trecho longo. A freada dura mais. Em ângulo reto, a vizinhança acaba logo.
- Duas linhas **paralelas e coladas** freiam sem nunca se cruzar. O contador de cruzamentos marca zero, e a leitura continua lenta.
- Um cruzamento **longe do caminho** não freia nada, porque a atenção não passa por ali.

A segunda previsão vale um teste no seu próprio diagrama. Afaste as linhas paralelas antes de comemorar o zero.

## O segundo e o terceiro lugar: dobras e simetria
Falta falar dos outros dois critérios da frase. Os dados sobre eles são mais escassos e menos concordantes.

**Dobras.** No estudo abstrato de 1997, reduzir dobras ajudou, com efeito menor que o dos cruzamentos [@purchase1997]. Em diagramas de classes, 91% preferiram o desenho sem dobras. Em diagramas de colaboração, a preferência sumiu [@purchase2002, p. 265, 268]. Há um conflito embutido: alinhar tudo a uma grade, que os mesmos estudantes puseram em segundo lugar, **cria** dobras. Quem rejeitou o desenho em grade citou justamente os cotovelos. Não dá para maximizar os dois.

Philipp Kindermann, Wouter Meulemans e André Schulz testaram uma ideia próxima, com 84 voluntários na internet: usar menos segmentos de reta, fazendo várias ligações seguirem na mesma direção. Esperavam desenhos mais legíveis. Em redes esparsas, a hipótese caiu: achar o caminho foi, em geral, melhor no desenho comum, e a vantagem só apareceu em redes sorteadas grandes. No gosto, a formação pesou. Pessoas de matemática ou computação preferiram a árvore clássica, de cima para baixo. As outras preferiram a versão de poucos segmentos [@kindermann2017, p. 11]. Quem desenha software e quem lê o desenho podem gostar de coisas diferentes por profissão.

**Simetria.** O apoio é o mais fino dos três. No estudo de 1997 ela ajudou menos que os cruzamentos. A maior parte do argumento a favor dela é de percepção: partes simétricas são vistas como um conjunto. Isso ajuda quando a simetria é **verdadeira**, como duas zonas idênticas de um sistema redundante. Atrapalha quando é decorativa, porque sugere uma equivalência que não existe. Duas caixas espelhadas dizem "somos iguais".

O conflito com os cruzamentos é real. Huang lembra que eliminar todos os cruzamentos pode esconder a simetria da rede [@huang2008, p. 1]. Pense em cinco sistemas todos ligados entre si. O desenho em pentágono com estrela tem cinco cruzamentos e mostra na hora que ninguém é especial. O desenho com um só cruzamento, o mínimo, faz parecer que um deles é o centro. Se a mensagem é "todos dependem de todos", o pentágono diz a verdade melhor.

::: exemplo Uma regra de desempate mais fiel aos dados
Para diagramas de sistemas, a aula propõe ler a ordem assim. **Primeiro**, cruzamentos sobre o caminho principal. **Segundo**, sentido do fluxo e continuidade desse caminho, o que inclui as dobras dele. **Terceiro**, os cruzamentos restantes. **Por último**, dobras fora do caminho, alinhamento e simetria, salvo quando a simetria for a mensagem. É uma combinação nossa de estudos diferentes, e não um resultado testado em conjunto.
:::

## Rede grande: o que a tabela diz e o que o resumo diz
Stephen Kobourov, Sergey Pupyrev e Bahador Saket perguntaram se a regra sobrevive em redes grandes. Usaram redes reais, de receitas e de coautoria, com 40 e 120 nós. Para cada uma, geraram 10 mil desenhos e escolheram dois: o de menos cruzamentos e outro com cerca do dobro. Dezesseis pessoas fizeram quatro tarefas em cada [@kobourov2014, p. 236-239].

| Redes | Tempo, menos e mais cruzamentos | Diferença | Acerto, menos e mais cruzamentos |
|---|---|---|---|
| 40 nós | 48,8 s e 56,6 s | 7,8 s, 16% | 94,1% e 89,4% |
| 120 nós | 58,0 s e 62,2 s | 4,2 s, 7% | 86,3% e 83,1% |

Os números são das tabelas 1 e 2 [@kobourov2014, p. 241-242]. A conclusão dos autores: o efeito é significativo em redes pequenas e não significativo em grandes, e por isso reduzir cruzamentos importa menos nas grandes.

Os testes comparam cada pessoa com ela mesma. Dividindo o $t$ de cada teste por $\sqrt{16}$ se obtém um tamanho de efeito padronizado, e a conta é nossa. No tempo, dá 0,72 nas pequenas. Nas grandes, pelo $t$ impresso, 0,50. No acerto, 0,70 e 0,50. Efeitos médios a grandes, nos dois tamanhos. A parte "Quebre de propósito" mostra por que a palavra "não significativo" faz a segunda linha parecer zero sem que ela seja.

# quebre
## "Em desenho grande, cruzamento não importa" lê demais
É a frase que mais circula sobre o estudo de Kobourov e colegas. Ela tropeça em três pontos, e os três servem para ler qualquer artigo com "significativo" no resumo.

**Primeiro: a tabela tem uma incoerência.** Para o tempo nas redes de 120 nós, ela traz $t(15) = 2{,}0$ e $p = 0{,}24$ [@kobourov2014, p. 241]. Os dois não combinam. Com 15 graus de liberdade, $t = 2{,}0$ corresponde a $p \approx 0{,}064$. Para dar $p = 0{,}24$, o $t$ seria cerca de 1,2. Um dos dois números foi impresso errado, e não sabemos qual. O texto também diz que o tempo piorou de modo significativo nas redes grandes e ralas, e a tabela traz $p = 0{,}13$ para elas.

**Segundo: os intervalos se sobrepõem.** Calculamos os intervalos de 95% a partir da tabela, com as duas leituras possíveis do caso grande.

```svg alt="Três intervalos: 40 nós, de 2,1 a 13,5 segundos; 120 nós, de menos 0,3 a 8,7 ou de menos 3,1 a 11,5" legenda="Bolinha: diferença média. Traço: intervalo de 95% calculado pela aula a partir da tabela do artigo, que traz t e p incompatíveis no caso grande. Os traços se sobrepõem."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><text x="16" y="26" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Segundos a mais com o dobro de cruzamentos</text><path d="M70 44L70 206" fill="none" stroke="#e6edf3" stroke-width="2"/><text x="70" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><path d="M172.5 44L172.5 206" fill="none" stroke="#2a3646" stroke-width="1"/><text x="172.5" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><path d="M275 44L275 206" fill="none" stroke="#2a3646" stroke-width="1"/><text x="275" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">10</text><text x="78" y="62" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">40 nós</text><path d="M113.05 80L346.75 80" fill="none" stroke="#6aaeff" stroke-width="4"/><circle cx="229.9" cy="80" r="7" fill="#0f1419" stroke="#6aaeff" stroke-width="3"/><text x="78" y="114" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">120 nós, pelo t impresso</text><path d="M63.85 132L248.35 132" fill="none" stroke="#c084fc" stroke-width="4"/><circle cx="156.1" cy="132" r="7" fill="#0f1419" stroke="#c084fc" stroke-width="3"/><text x="78" y="166" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">120 nós, pelo p impresso</text><path d="M6.45 184L305.75 184" fill="none" stroke="#c084fc" stroke-width="4"/><circle cx="156.1" cy="184" r="7" fill="#0f1419" stroke="#c084fc" stroke-width="3"/></svg>
```

O atraso nas redes grandes pode ser nenhum e pode ser maior que o das pequenas. O estudo não sabe. Com 16 pessoas, não tinha como saber.

**Terceiro: "um passou e o outro não" não é uma comparação.** Andrew Gelman e Hal Stern mostraram que a diferença entre um resultado significativo e um não significativo muitas vezes não é, ela mesma, significativa [@gelman2006]. A pergunta certa é se o atraso das pequenas **difere** do atraso das grandes: 7,8 contra 4,2 segundos, 3,6 de diferença. Tratando os dois erros como independentes, o que é grosseiro porque são as mesmas pessoas, o erro dessa diferença fica perto de 3,4 segundos. Não encontramos no artigo um teste dessa diferença.

O que fica de pé é mais modesto e ainda útil. Dobrar os cruzamentos de um desenho grande não produziu um desastre. Nas redes grandes, duas medidas até melhoraram com mais cruzamentos: listar vizinhos ficou 10 segundos mais rápido, e achar vizinhos em comum teve mais acertos [@kobourov2014, p. 241-242]. Se o orçamento é curto, o desenho pequeno, lido todo dia, merece o cuidado primeiro.

## Cruzamento é também um termômetro do tamanho
Vahan Yoghourdjian e colegas mediram 22 pessoas, todas da computação, procurando caminhos em 42 redes de 25 a 175 nós. Registraram acerto, tempo e três sinais do corpo: olhos, coração e atividade elétrica do cérebro. Acima de 50 nós em redes densas, e de 100 em redes ralas, as pessoas passaram a ter grande dificuldade. O esforço medido subia com a dificuldade e depois **caía**, provavelmente porque elas desistiam [@yoghourdjian2020, p. 1].

O que previa a dificuldade? O número de nós explicou 70% da variação. O número de ligações, 70%. O total de cruzamentos, 69% [@yoghourdjian2020, p. 9]. Os três empatam porque andam juntos: rede maior tem mais ligações e mais cruzamentos. O estudo não consegue dizer qual dos três cansa.

::: debate O total do desenho ou o caminho procurado?
**Ware e colegas** apontam para o caminho: contam as linhas que o cortam. Usaram redes desenhadas por programa e estimaram o custo de cada fator.
**Yoghourdjian e colegas** apontam para o conjunto: medidas do desenho inteiro previram melhor a dificuldade do que as do caminho, que explicaram de 45% a 53%.
As duas posições podem estar certas em condições diferentes. Quando a leitora acha logo o caminho, só ele importa. Quando precisa explorar vários antes de decidir, cruza a rede toda. Os autores do segundo estudo levantam essa explicação. Em um diagrama de arquitetura com o caminho principal engrossado, a primeira condição é a mais provável, mas isso é inferência desta aula.
:::

## Zero cruzamentos pode ser o desenho pior
Huang mostra duas versões da mesma rede plana. A primeira, de um programa que garante zero cruzamentos, espreme nós e linhas em um canto. A segunda tem alguns cruzamentos e espaço para respirar, e as relações se percebem melhor [@huang2016, p. 2]. É um exemplo escolhido pelo autor, não uma medida. Quem já viu um programa entregar esse tipo de resultado o reconhece.

Há casos em que o cruzamento **ajuda**. Em sociogramas, quando a pergunta era quantos grupos havia, foi melhor deixar cruzar as ligações dentro de cada grupo do que afastar as pessoas dele [@huang2008, p. 1]. A posição estava dizendo "estes andam juntos", e isso valia mais que a limpeza.

Bonita Sharif e Jonathan Maletic viram algo parecido em diagramas de classes. Com 15 participantes e rastreador ocular, compararam dois arranjos em tarefas de reconhecer padrões de projeto. Melhor foi o arranjo em que as classes do mesmo padrão ficavam próximas e na posição consagrada, **mesmo quebrando critérios gerais de desenho** [@sharif2010].

A regra que sai daí: antes de mover uma caixa para tirar um cruzamento, pergunte o que a posição dela dizia. Se dizia "mesma equipe", "mesma camada" ou "mesmo momento", o cruzamento era o preço de uma informação. A decisão da primeira passada, com o organograma da gerência, é esse dilema em miniatura.

## Em diagramas de software, o efeito some no meio dos outros
Harald Störrle juntou os dados de vários experimentos seus: 156 participantes, 60 diagramas dos cinco tipos mais usados de UML. Contou em cada um as falhas de traçado, entre elas cruzamentos e dobras, e comparou com o acerto em perguntas de compreensão. Mais falhas, menos acerto, com correlação de $-0{,}42$. Mais elementos, menos acerto, com $-0{,}27$ [@storrle2016, tabela 3].

Antes de comemorar, três cuidados:

- **É correlação entre diagramas**, e não entre um diagrama e a sua versão limpa. Cerca de 18% da variação das notas médias acompanha as falhas. O resto, não.
- **A conta mistura falhas.** Não dá para saber quanto é dos cruzamentos.
- **Depende de quem lê.** Para o grupo de maior perícia, de 11 pessoas, a correlação foi de $-0{,}17$, sem significância. Para estudantes de engenharia, $-0{,}51$ [@storrle2016, tabela 3].

O próprio autor diz que a perícia pesa mais que tamanho e qualidade do traçado, e lembra que experimentos anteriores com UML acharam efeitos muito pequenos. Em outro artigo, com 78 participantes, recomenda, na falta de informação melhor, diagramas de 30 a 60 elementos, contando rótulos entre eles [@storrle2016b, p. 13].

A consequência é de justiça. Quem revisa o diagrama costuma ser quem menos sofre com os cruzamentos: conhece o sistema e compensa o defeito de memória. Quem chegou na semana passada sofre mais e reclama menos. **"Eu entendi" não é um teste.**

## Em três dimensões, o ângulo muda de sinal
Realidade virtual promete acabar com o problema: em um espaço de três dimensões, duas linhas quase nunca se tocam. Ying Zhang e colegas testaram com 28 pessoas. As linhas não se tocam, mas parecem se cruzar conforme o ponto de vista. O número desses cruzamentos aparentes piorou acerto e tempo, como na folha [@zhang2025, p. 12-13].

O ângulo fez o **contrário** do esperado. Na busca do caminho mais curto, ângulos fechados deram mais acerto. Os autores contam que refizeram a conferência da análise, tão estranho era o resultado, e notam que ele não vale para as outras tarefas [@zhang2025, p. 13]. É um estudo só. Ele avisa que "abra o ângulo" é uma regra da folha, e não uma lei da percepção.

## O mapa de Paris: mais rápido de usar e menos bonito
O caso documentado mais instrutivo sobre linhas e pessoas não vem do software. Mapas de metrô são redes desenhadas para seguir caminhos, com milhões de leitoras por dia. A convenção mundial usa retas em quatro direções. Pesquisadores compararam o mapa oficial do metrô de Paris, que segue a convenção, com uma versão feita só de curvas suaves.

No planejamento de rotas, a versão de curvas foi mais rápida em vários experimentos. As pessoas, porém, não preferiam a versão que as ajudava mais. O levantamento descreve essa separação entre o que se prefere e o que funciona como persistente: aparece em todos os estudos que perguntaram as duas coisas [@wu2020, seção 5.3].

O que explica a vantagem? O próprio levantamento pede cautela. Os dois mapas diferiam em mais de um aspecto, e o de curvas tinha sido projetado para dar **trajetórias simples** a cada linha, com poucas mudanças bruscas de direção. Concluir "curvas são melhores que retas" seria errado, mesmo para Paris [@wu2020, seção 5.3]. É a mesma prudência que pedimos com os 29,4 segundos de Huang.

Três lições para quem desenha sistemas:

- **Continuidade é um critério próprio.** Um caminho sem cruzamentos e com seis cotovelos pode perder para um com um cruzamento e nenhum cotovelo. É o que Ware e colegas já apontavam.
- **Votação não escolhe mapa.** Se a equipe escolher por preferência, pode escolher o mais lento.
- **Quem conta a história tem lado.** Maxwell Roberts, autor dos experimentos de Paris, desenha mapas de curvas e é um dos autores do levantamento. Isso não invalida os dados. É um motivo para querer repetições feitas por outros grupos.

## A posição também distribui poder
A gerência queria os serviços na ordem do organograma. Parece um capricho estético, e raramente é. Quem fica no alto da folha parece mandar. Quem fica no centro parece essencial. Quem fica no canto, com muitas linhas chegando, parece ser o problema.

A regra da média tem aqui um efeito político que convém dizer em voz alta: ela tira da hierarquia o direito de decidir a ordem e o entrega às ligações. Uma área pode descobrir, pela figura, que está no fim da fila. Antes de publicar, mostre o desenho a quem mudou de lugar e explique o critério. "A ordem segue quem fala com quem" é uma frase que se aceita. Um lugar no rodapé sem explicação vira reunião.

## Dezesseis empates e uma escolha que ninguém assinou
"Foi a conta que pôs você aí embaixo." Heitor disse isso a Valdete achando que ajudava.

O aquário desta cena é fictício. Cinco áreas usam cinco sistemas, com nove ligações. Valdete dirige a Visitação, e a caixa dela abria a folha. Heitor, que cuida do desenho, aplicou a regra desta aula. O mapa caiu de 3 cruzamentos para 1, e a Visitação foi do primeiro para o quarto lugar. No alto ficaram os Tanques, de Ciro. Na quinta-feira, a mesma folha abriria a reunião que divide o orçamento do ano.

Valdete não discutiu a conta. Pediu para vê-la. Eis as duas versões, com as áreas de cima para baixo:

| Versão | Ordem das áreas | Ordem dos sistemas | Cruzamentos |
|---|---|---|---|
| De Heitor | Tanques, Quarentena, Cozinha, Visitação, Educação | Sensores, Fichas, Ração, Bilheteria, Agenda | 1 |
| De Valdete, feita à mão | Visitação, Educação, Tanques, Quarentena, Cozinha | Bilheteria, Agenda, Sensores, Fichas, Ração | 1 |

Empate. Um programa testou as 14.400 combinações de ordem: dezesseis têm um cruzamento, e nenhuma tem zero. Em quatro dessas dezesseis, a Visitação abre a folha.

A regra da média é honesta e não é completa. Ela descarta quase tudo e devolve um grupo de folhas igualmente limpas. Entre elas, alguém escolhe. Heitor escolheu sem notar, porque o programa mostrou aquela primeiro. A frase "a ordem segue quem fala com quem", que a seção anterior recomenda, só é verdadeira se vier com o resto: **"e, entre as que empataram, eu escolhi esta por tal motivo"**.

### O que cada pessoa defendia
Valdete tem 60 pessoas na equipe e já perdeu verba em um ano em que a Visitação apareceu no fim de um relatório. Pode ter sido coincidência. Ela não quer pagar para descobrir.

Ciro cuida da água. Se o oxigênio cai, há quarenta minutos para agir. Ele nunca pediu para ficar no alto. Mas gostou, e disse a Heitor, no corredor: "finalmente entenderam".

Heitor queria uma folha limpa e uma semana tranquila. Também queria não ser visto como alguém que toma partido, e por isso atribuiu à conta uma decisão que era dele.

E faltava alguém. O último cruzamento vem da Quarentena, que lê os sensores de água. Alguém sugeriu: "tira essa seta, é só uma consulta, e fica zero". Iolanda, que cuida da Quarentena, não estava na conversa. Sem a seta, a folha do orçamento diria que os sensores servem a uma área, quando servem a duas.

### O tamanho do medo de Valdete
Steffen Giessner e Thomas Schubert mostraram a estudantes o organograma de uma empresa inventada. Para metade, a linha entre a chefia e a equipe tinha 2 centímetros. Para a outra metade, 7. Com a linha longa, o gerente pareceu mais poderoso: 5,01 contra 4,62, em uma escala de 1 a 7, com 64 participantes [@giessner2007, p. 9 a 11 do manuscrito]. Alongar a folha para os lados não teve efeito [@giessner2007, p. 14 do manuscrito].

Então ela tem razão? Em parte. A diferença é de quatro décimos, medida em quem não sabia mais nada sobre o gerente. Os autores avisam que os estudos são artificiais e que talvez seja cedo para levá-los a situações reais [@giessner2007, p. 31 do manuscrito]. No aquário, todo mundo conhece Valdete. O estudo não diz que a posição na folha muda um orçamento. Diz que ela não é neutra para quem conhece pouco, como um conselheiro novo.

### O que fizeram, e o que custou
Havia três caminhos com algum mérito. Voltar à folha antiga agradaria a Valdete e levaria o plantão de volta aos três cruzamentos. Publicar a de Heitor pouparia tempo e deixaria a dúvida no ar. Adotar a de Valdete seria tão limpo quanto, e Ciro leria como derrota.

Heitor levou o empate às três pessoas, Iolanda incluída, com uma pergunta: "para que serve esta folha?". Serve ao plantão. No plantão, a primeira pergunta é sobre a água. Ficou a versão com os Tanques no alto, a seta de Iolanda permaneceu, e o rodapé ganhou duas linhas: *Ordem escolhida entre dezesseis de mesmo resultado, pela urgência no plantão. Não indica importância nem prioridade de verba.*

A reunião de orçamento passou a abrir com uma tabela em ordem alfabética. Heitor perdeu dois dias e a comodidade de dizer que foi a conta. Valdete perdeu o alto da folha, e soube disso por ele, antes de quinta. Ela não ficou contente. Ficou informada, e apontou um erro em outra seta.

::: exercicio Avise quem desceu
Você redesenhou um mapa. A área de uma colega foi do primeiro para o último lugar, e havia outras ordens com o mesmo número de cruzamentos. Escreva a mensagem a ela, em até seis frases, antes de publicar.
:::
::: solucao
Uma versão: "Rosa, no mapa novo o Atendimento passou para o fim da coluna. Os cruzamentos caíram de 9 para 2. Outras ordens dariam o mesmo resultado, e eu escolhi esta porque a folha é usada para seguir pedidos, que terminam aí. Ela não mede importância, e isso está escrito no rodapé. Você vê algum uso em que essa posição atrapalhe? Publico na sexta, e até lá dá para mudar."

**Correção, de 0 a 5.** Conta a mudança de lugar na primeira frase (1). Admite o empate e assume a escolha (2). Liga a escolha ao uso da folha (1). Pergunta algo que ainda pode mudar o resultado, com data (1). Perde 1 ponto quem escreve "o algoritmo decidiu".
:::

**Um degrau acima.** Uma principal desconfia de todo resultado que chega como único e pergunta quantos empataram. Uma diretora olha para a própria mesa. Foi ela quem pôs um mapa de plantão para abrir a divisão do dinheiro, e com isso ensinou cinco áreas a brigar por um lugar na folha.

## Quem fica de fora quando a figura é a única resposta
Nenhum estudo desta parte, até aqui, incluiu quem não vê a folha. Yalong Yang e colegas compararam quatro formas de apresentar redes a oito pessoas cegas ou com baixa visão. Desenhos em relevo com nós e linhas foram melhores para seguir caminhos e achar grupos. Tabela e lista em braille foram melhores para perguntas de vizinhança [@yang2020, p. 1].

O detalhe que interessa aqui é de oficina. A pessoa que transcreve material para relevo recomendou uma **folga** em cada cruzamento, para o dedo não trocar de linha. Uma leitora experiente testou folga pequena e grande e preferiu a pequena [@yang2020, p. 4]. A mesma folga ajuda quem vê uma cópia ruim.

A conclusão para o seu documento é barata: toda figura de caminhos deveria vir com a lista das ligações em texto. Serve a quem usa leitor de tela, a quem vai pesquisar o nome de um sistema e a quem vai conferir se a figura está certa.

## Quando a contagem vira meta
Suponha que a equipe adote "zero cruzamentos" como critério de aceite. O modo mais barato de cumprir é **apagar setas**. O segundo mais barato é passar a linha por trás de uma caixa. O desenho fica limpo e falso.

Não é um risco imaginário para quem já leu a aula [aula:goodhart]: medida que vira meta deixa de medir. O antídoto é declarar junto do número o que ficou de fora. "Doze ligações de monitoramento omitidas; lista na página 4." A leitora perdoa uma omissão escrita. Uma omissão descoberta durante um incidente, não.

# agora
## Exercícios, da contagem à demonstração
::: exercicio 1. Conte sem desenhar
Quatro telas, numeradas de 1 a 4 de cima para baixo, ligam-se a quatro serviços, também numerados. As ligações são 1-3, 1-4, 2-1, 3-3, 4-2. Quantos cruzamentos há? Quais ligações participam de mais de um?
:::

::: solucao
Leia as chegadas na ordem de saída: 3, 4, 1, 3, 2. Os pares fora de ordem são 3-1, 3-2, 4-1, 4-3, 4-2 e 3-2 (o segundo 3, da tela 3, com o 2). São **6**. A ligação 1-4 está em três deles, 4-2 está em três, 1-3 e 2-1 em dois cada, e 3-3 em dois. A soma das participações é $3+3+2+2+2 = 12$, o dobro de 6, como tem de ser: cada cruzamento envolve duas ligações.
:::

::: exercicio 2. Aplique a média
Use as ligações do exercício anterior, mantendo as telas fixas. Reordene os serviços pela média e conte de novo.
:::

::: solucao
Serviço 1: só a tela 2, média 2. Serviço 2: só a tela 4, média 4. Serviço 3: telas 1 e 3, média 2. Serviço 4: só a tela 1, média 1. A ordem é 4, depois 1 e 3 empatados, depois 2.

Com 4, 1, 3, 2, as chegadas passam a ser: 1-3 vai para a posição 3; 1-4, para 1; 2-1, para 2; 3-3, para 3; 4-2, para 4. Lidas por saída e, dentro da mesma saída, por chegada: 1, 3, 2, 3, 4. Um par fora de ordem, 3-2. **Um cruzamento.** Com o empate invertido, 4, 3, 1, 2, as chegadas são 1, 2, 3, 2, 4: também um.

Dá zero? Não. O serviço 3 fala com as telas 1 e 3, e a tela 2 só fala com o serviço 1. Acima ou abaixo de 3, a ligação da tela 2 corta uma das duas. Empate de médias não é garantia de zero: só vale quando o zero existe.
:::

::: exercicio 3. O limite responde
Para cada caso, diga se dá para prometer um desenho sem cruzamentos, se dá para provar que não existe, ou se falta informação: (a) 12 sistemas, 20 integrações; (b) 6 canais e 6 serviços, 21 chamadas; (c) 20 serviços, 60 chamadas; (d) uma árvore de menus com 200 telas.
:::

::: solucao
(a) O limite é $3 \times 12 - 6 = 30$. Vinte está abaixo, e isso não prova nada: **falta informação**. (b) Dois grupos: $2 \times 12 - 4 = 20$. Com 21, **não existe**; sobra pelo menos 1. (c) $54 < 60$: **não existe**; sobram pelo menos 6. (d) Árvore não tem volta fechada, e **sempre dá**: desenhe cada tela com as filhas embaixo, em faixas que não se misturam.
:::

::: exercicio 4. O que o ganho compra
Uma equipe leva 15 segundos a mais por consulta por causa de cruzamentos no mapa. São 20 consultas por dia, em 220 dias úteis. Uma pessoa gastaria 6 horas para redesenhar. Vale a pena? O que a conta esconde?
:::

::: solucao
O atraso soma $15 \times 20 \times 220 = 66.000$ segundos, ou 18,3 horas por ano. Seis horas de trabalho se pagam em cerca de quatro meses. A conta esconde duas coisas que puxam para lados opostos. O mapa muda, e o redesenho não é feito uma vez só. E o custo maior talvez não seja o tempo, e sim a ligação para a equipe errada, como a de Selma, que a conta nem menciona. Os 15 segundos são inventados para o exercício. Meça os seus.
:::

::: exercicio 5. Leia a tabela contra o resumo
Um artigo relata: "o efeito foi significativo em novatos ($n=16$, diferença média de 6 s, $t = 2{,}5$) e não significativo em especialistas ($n=16$ outras pessoas, 4 s, $t = 1{,}6$); logo, o traçado importa para novatos e não para especialistas". Avalie a conclusão com contas.
:::

::: solucao
O erro padrão de cada diferença é a média dividida pelo $t$: $6/2{,}5 = 2{,}4$ s e $4/1{,}6 = 2{,}5$ s. A afirmação do artigo compara os dois grupos, e a diferença entre eles é de 2 s. Como são pessoas diferentes, os erros se combinam por $\sqrt{2{,}4^2 + 2{,}5^2} \approx 3{,}5$ s. A razão é $2/3{,}5 \approx 0{,}6$, muito longe de qualquer limite usual. Os dados são compatíveis com efeito igual nos dois grupos. A frase correta: "vimos atraso nos novatos; nos especialistas a estimativa vai na mesma direção e é incerta".
:::

::: exercicio 6. Demonstre: repetir uma caixa resolve o desafio
Mostre que as nove ligações entre três telas e três serviços cabem sem cruzamento se **um** serviço puder aparecer duas vezes. Quantas repetições são necessárias para quatro telas e quatro serviços? Dê um limite inferior e um desenho que o alcance.
:::

::: solucao
Três e três: apague a ligação Painel com Tarifas. As oito restantes cabem, como na primeira passada. Agora desenhe ao lado do Painel, na região que ele já toca, uma segunda caixa Tarifas ligada só a ele. A caixa nova tem uma ligação, e uma ponta solta nunca obriga a cruzar.

Quatro e quatro: são 16 ligações, e repetir caixas não muda esse número. Com $r$ repetições há $8 + r$ caixas em dois grupos, e o limite é $2(8+r) - 4 = 12 + 2r$. É preciso $12 + 2r \ge 16$, logo $r \ge 2$. O argumento dá só o limite inferior. Para afirmar que 2 é suficiente, falta mostrar um desenho.

Ele existe. Chame as telas de A, B, C e D e os serviços de w, x, y e z. Ponha C no alto, D embaixo e os quatro serviços em fila entre as duas. As 8 ligações de C e D cabem sem cruzar e formam regiões, uma delas entre w e x e outra entre y e z. Divida A em duas cópias, uma para w e x, outra para y e z, e faça o mesmo com B. Na região entre w e x, a cópia de A fica junto de C e a de B, junto de D. Na região entre y e z, igual. São 16 ligações, nenhum cruzamento e duas caixas repetidas. A resposta é exatamente 2.
:::

::: exercicio 7. Demonstre: em todos com todos, a ordem não importa
Prove que, em duas colunas com cada tela ligada a cada serviço, qualquer ordem das caixas dá o mesmo número de cruzamentos, e calcule-o.
:::

::: solucao
Tome duas telas e dois serviços. As quatro ligações entre eles formam um par que se cruza e um que não se cruza: a tela de cima com o serviço de baixo corta a tela de baixo com o serviço de cima. Isso vale qualquer que seja a ordem, porque depende só de quem está acima. Cada escolha de duas telas e dois serviços contribui com 1, e todo cruzamento vem de exatamente uma escolha. O total é $\binom{m}{2}\binom{n}{2}$, sem que a ordem apareça.

Consequência: diante de um "todos com todos", a regra da média empata em tudo e não ajuda. Mude a **forma** do desenho ou agrupe.
:::

## Um caso de qualificação: três mapas para a rede de postos
A rede de postos de saúde do município fictício de Vale do Sossego tem 9 sistemas e 13 ligações. O mapa fica na sala de plantão, em papel, e serve para uma pergunta principal: **se este sistema parar, quem deixa de receber?** Doze pessoas do plantão testaram três versões, cada uma vendo as três em ordem sorteada, com nomes trocados. Todos os números são inventados.

| Medida | Mapa A | Mapa B | Mapa C |
|---|---|---|---|
| Cruzamentos no total | 0 | 3 | 7 |
| Cruzamentos no caminho principal | 0 | 0 | 4 |
| Sentido da leitura | dá voltas, em parte da direita para a esquerda | da esquerda para a direita | da esquerda para a direita |
| Posição das caixas | sem significado | por etapa do atendimento | por secretaria |
| Seguir a falha: tempo mediano e erros | 21 s, 1 em 12 | 24 s, 1 em 12 | 41 s, 4 em 12 |
| "Onde está Vacinas?": tempo mediano | 19 s | 9 s | 8 s |

A diretora quer o C, porque é a ordem do organograma e "todo mundo conhece". Um analista quer o A, porque tem zero cruzamentos e foi o mais rápido na pergunta principal. A coordenadora do plantão pergunta se 21 e 24 segundos são mesmo diferentes. **Escreva uma recomendação de até uma página.**

::: solucao
**Resposta defensável 1: o mapa B.** Na pergunta principal, B e A empatam em erros, e 3 segundos entre medianas de 12 pessoas não sustentam uma escolha. Na localização, B leva metade do tempo de A. Os três cruzamentos de B não tocam o caminho principal. E a posição por etapa ensina algo a cada consulta. É a resposta que aproveita mais dados.

**Resposta defensável 2: o mapa A, com índice.** Se a sala só usa o mapa em incidentes, a pergunta principal é tudo. A lentidão para achar uma caixa se corrige com uma lista alfabética e coordenadas na margem. É preciso dizer que essa correção não foi testada.

**O mapa C não se defende para esta sala.** Quatro erros em 12 na pergunta que importa. Serve em outro documento, para outra pergunta: "quem responde por quê?". Recusar C para o plantão e oferecê-lo para a gestão é melhor que dizer não à diretora. A aula [aula:doisdesenhos] trata disso.

**Sobre a dúvida da coordenadora.** Faltam os tempos de cada pessoa. Com eles, conte quantas foram mais rápidas em A do que em B. Se foram 7 em 12, isso é compatível com acaso. Se foram 11, não é.

**Critérios de correção (10 pontos).** Liga a escolha à pergunta principal (2). Separa cruzamentos totais dos que estão no caminho (2). Não trata 21 contra 24 como diferença provada (2). Reconhece o que a posição informa em B e C (1). Diz o que não foi medido: pessoas novas, cópia ruim, leitura sem visão (1). Oferece saída para a diretora (1). Define como saber se errou: por exemplo, revisar após três incidentes (1). Perde 3 pontos quem escolhe A **só** porque tem zero cruzamentos.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em diagramas de arquitetura, um cruzamento sobre o caminho consultado atrasa mais que o mesmo número de cruzamentos fora dele?

**Por que ainda não se sabe.** Os estudos que lemos usam redes abstratas, receitas, coautoria ou UML. Não encontramos, nesta busca, um experimento que mexesse na posição dos cruzamentos em diagramas de contexto ou de contêineres.

**Método.** Oito redes de 10 a 15 caixas, com nomes de sistemas fictícios. Três versões de cada: sem cruzamentos, com três cruzamentos fora do caminho, com três no caminho. O caminho ocupa o mesmo lugar nas três, como fez Huang. O ângulo é igual em todos. Cada pessoa vê todas as condições, em ordem equilibrada.

**Dado.** Tempo e acerto por pergunta, e experiência da pessoa. Registre antes de coletar qual comparação decide: tempo com cruzamentos dentro contra fora.

**Quantas pessoas.** Para detectar um efeito médio, de 0,5 desvio, com 80% de chance e 5% de risco, a conta usual para medidas repetidas pede cerca de 34 pessoas. Kobourov e colegas tiveram 16.

**Ameaças à validade.** Quem participa pode ser só da computação. Três cruzamentos podem ser poucos para fazer diferença. Figuras inventadas não trazem o conhecimento que a equipe tem do próprio sistema, e é esse conhecimento que compensa desenhos ruins. Uma segunda fase com uma equipe e o seu mapa real responderia a isso, com menos controle.

# lembrar
## O que está provado, o que foi medido e o que é conselho
| Afirmação | Tipo | Apoio |
|---|---|---|
| Alinhar não muda a contagem em duas colunas | Provado | Teorema das duas colunas |
| Mais de $3n-6$ ligações obriga a cruzar | Provado | Relação de Euler |
| Nenhum método rápido conhecido garante o mínimo | Provado, se P for diferente de NP | [@garey1983] |
| Cruzamento atrapalha mais que dobra e assimetria | Medido, em rede abstrata | [@purchase1997] |
| As pessoas preferem menos cruzamentos | Medido, em UML | [@purchase2002] |
| Pesa quando se segue caminho, pouco quando se procura caixa | Medido, 16 pessoas | [@huang2008] |
| Ângulo aberto atrapalha menos | Medido na folha, contrário em 3D | [@huang2008b; @zhang2025] |
| Em rede grande importa menos | Incerto | [@kobourov2014] |
| Arrumar nesta ordem: cruzamentos, dobras, simetria | Conselho de trabalho | Evita refazer |

A última linha é a frase da aula. Ela está na tabela com o rótulo certo: um bom hábito, apoiado em um argumento de esforço e em um resultado de 1997, e não uma lei.

## Perguntas em aberto e como investigar cada uma
::: aberto O desenho em cruz é mesmo o melhor?
**Pergunta.** A fórmula de Zarankiewicz vale para todo número de telas e serviços? **Situação.** Provada quando o menor lado tem até 6 nós, aberta no geral [@clancy2020, p. 9-10]. **Como investigar.** Busca exaustiva por computador nos menores casos abertos, com verificação independente. **O que mudaria.** Um único desenho com menos cruzamentos derrubaria a conjectura. **Ameaça.** A história do problema: a primeira prova passou anos com um erro.
:::

::: aberto Perto do ótimo, dá para chegar?
**Pergunta.** Existe método rápido que garanta um número de cruzamentos a um fator fixo do mínimo? **Situação.** A distância entre o melhor método e o melhor resultado negativo é grande [@chuzhoy2022, p. 1]. **O que mudaria na prática.** Pouco para diagramas de 15 caixas. Muito para circuitos e mapas de milhares de nós.
:::

::: aberto O que é "grande" para uma pessoa?
**Pergunta.** A partir de que tamanho vale mais mostrar menos do que desenhar melhor? **Situação.** Um levantamento de 152 estudos com pessoas achou que 28 nem informam o número de nós, e só 87 informam o de ligações [@yoghourdjian2018, p. 6-7]. As faixas que existem vêm de tarefas e públicos diferentes. **Como investigar.** Mesmas pessoas, mesmas perguntas, tamanhos crescentes, com o ponto em que elas desistem medido e não suposto. **Ameaça.** Tamanho, ligações e cruzamentos crescem juntos, e é preciso desenhar o experimento para separá-los.
:::

## O que faria esta aula mudar de conselho
Três resultados. Um estudo com diagramas de arquitetura em que a direção da leitura pesasse mais que os cruzamentos: o conselho passaria a começar pelo sentido do fluxo. A pista já existe, porque estudantes de UML puseram a direção à frente das dobras [@purchase2002, p. 274]. Mas um experimento-piloto com 44 pessoas e modelos de processo achou que elas se adaptam bem a direções incomuns [@figl2015, p. 1], o que puxa para o outro lado.

Um estudo em que pessoas experientes, no próprio sistema, não ganhassem nada com a limpeza: o cuidado se concentraria nos documentos para quem chega. E uma repetição do experimento de 1997 com centenas de pessoas em que as dobras empatassem com os cruzamentos: cairia a ordem de importância, e a ordem de trabalho continuaria.

## Para a segunda-feira
- **Antes de mover caixas, subtraia.** Ligações menos $3n - 6$. Deu positivo? Divida a figura.
- **Escreva dois números na revisão:** cruzamentos no total e no caminho principal. Discuta o segundo.
- **Ordene pela média de quem fala com cada caixa.** Leva um minuto por coluna.
- **Pergunte o que a posição dizia** antes de tirar uma caixa do lugar.
- **Peça o teste a quem chegou por último.** Quem conhece o sistema não vê o defeito.
- **Publique a lista das ligações** ao lado da figura.

E quando não aplicar nada disto? No esboço de quadro branco que será apagado em dez minutos. No desenho que só você vai ler. E na figura cuja mensagem **é** o emaranhado: para convencer alguém de que há integrações demais, o novelo é a prova.
