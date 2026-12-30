# ideia
## O mundo tem três listas, e quase todo documento escreve uma
Pergunte a uma equipe o que está no escopo, e ela mostra uma lista. Tudo o que não está nela cai em um saco só. Mas nesse saco há duas coisas diferentes: o que foi pensado e recusado, e o que ninguém pensou. Quem lê o documento não tem como distinguir uma da outra.

::: definicao Item fora do escopo (definição de trabalho desta aula)
É algo que (1) uma pessoa razoável, conhecendo o objetivo, poderia **esperar** que fosse feito; (2) foi **considerado e recusado** por quem podia recusar; e vem escrito com (3) o **motivo** e (4) a **condição** que reabriria a conversa.
:::

A primeira condição limita a lista. O que não será feito é infinito: o sistema da biblioteca também não vai prever o tempo. Só entra na lista o que alguém esperaria. A segunda separa recusa de esquecimento. A terceira e a quarta são o que transforma um "não" em uma informação que outras pessoas podem usar.

Sobra um terceiro conjunto, o do **não decidido**. Ele não é uma falha do documento. Existe sempre, porque ninguém prevê todos os pedidos. A falha é não admitir que ele existe. Por isso o caso da aula termina com uma linha que parece óbvia e quase nunca é escrita: "o que não está em nenhuma das duas listas ainda não foi decidido". A parte "Veja acontecer" mostra que essa linha faz mais trabalho do que as outras.

```svg alt="Três colunas: dentro, com empréstimo, devolução e busca; fora, com multa e livro digital e o motivo; e não decidido, com borda tracejada, com sala, etiquetas e uma interrogação" legenda="Procure o pedido da esquerda para a direita. A borda tracejada marca a lista que nunca está completa. Embaixo, o que fazer em cada caso."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">para onde vai um pedido que chega?</text><rect x="10" y="44" width="120" height="150" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5" /><text x="70" y="68" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">dentro</text><text x="70" y="100" font-size="15" text-anchor="middle" fill="#e6edf3">empréstimo</text><text x="70" y="128" font-size="15" text-anchor="middle" fill="#e6edf3">devolução</text><text x="70" y="156" font-size="15" text-anchor="middle" fill="#e6edf3">busca</text><rect x="140" y="44" width="120" height="150" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" /><text x="200" y="68" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">fora</text><text x="200" y="100" font-size="15" text-anchor="middle" fill="#e6edf3">multa</text><text x="200" y="128" font-size="15" text-anchor="middle" fill="#e6edf3">livro digital</text><text x="200" y="156" font-size="15" text-anchor="middle" fill="#e6edf3">e o motivo</text><rect x="270" y="44" width="120" height="150" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="330" y="68" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">não decidido</text><text x="330" y="100" font-size="15" text-anchor="middle" fill="#e6edf3">sala</text><text x="330" y="128" font-size="15" text-anchor="middle" fill="#e6edf3">etiquetas</text><text x="330" y="156" font-size="15" text-anchor="middle" fill="#e6edf3">?</text><g font-size="15" text-anchor="middle"><text x="70" y="222" fill="#34d399">já vem</text><text x="200" y="222" fill="#fb8b8b">leia o motivo</text><text x="330" y="222" fill="#facc15">pergunte</text></g><text x="200" y="254" font-size="15" text-anchor="middle" fill="#e6edf3">a terceira lista existe, escrita ou não</text></svg>
```

## De onde vem a ideia
A prática tem várias origens, que chegaram ao mesmo lugar por necessidades diferentes.

**A engenharia de requisitos** tratou o assunto como seleção. Alan Davis tomou da medicina a palavra triagem: decidir quais requisitos um produto deve atender com o tempo e os recursos que existem, em um mercado que empurra para acrescentar funções e encurtar prazos [@davis2003]. O foco dele está em escolher bem o que entra. A dissertação de Darlan Dalsasso, na Universidade Estadual de Londrina, registra o outro lado da mesma literatura: os **requisitos inversos**, declarações do que o sistema ou o projeto não fará, também chamados de "fora do escopo", cuja função é deixar claro o que não faz parte [@dalsasso2018, p. 39].

**A arquitetura de software** chegou por outro caminho. Na classificação de Philippe Kruchten, há decisões que proíbem: afirmam que algo não existirá. Elas são as mais difíceis de encontrar depois, porque não deixam peça no sistema. A aula anterior, [aula:decisao], mostrou onde elas ficam entre as outras.

**Os documentos de projeto** da indústria deram o nome "não objetivos". Malte Ubl, ao descrever a prática do Google, faz a distinção que esta aula adotou: um não objetivo não é um objetivo negado, como "o sistema não deve cair". É algo que poderia razoavelmente ser um objetivo e foi escolhido não ser [@ubl]. O modelo de proposta do Kubernetes tem uma seção com esse nome, e explica o motivo em uma linha: listar o que está fora ajuda a focar a discussão e a avançar [@kep]. O formato completo desses documentos é assunto de [aula:docdesenho].

**As organizações de padrões** usam a fronteira como limite de poder. No processo do W3C, todo grupo de trabalho nasce com um documento que declara o escopo e os critérios de sucesso, e as tarefas que o grupo delega não podem ultrapassá-lo [@w3cprocess, seção 4.3]. Aqui a lista não serve só para economizar esforço. Ela diz até onde aquelas pessoas têm mandato para decidir em nome das outras.

Repare no que muda de uma origem para outra. Para Davis, o escopo é uma **escolha** sob restrição. Para a arquitetura, é uma **decisão** que precisa sobreviver a quem a tomou. Para o W3C, é um **limite de autoridade**. Um bom item fora do escopo carrega os três sentidos, e as brigas mais demoradas acontecem quando duas pessoas usam a mesma palavra com sentidos diferentes.

## Quatro recusas que parecem a mesma
"Isso está fora" pode querer dizer quatro coisas, e a pessoa que ouviu precisa saber qual.

| Tipo | O que diz | Quem pode mudar | Na Rede Girassol |
|---|---|---|---|
| agora não | queremos, e não cabe nesta entrega | quem define prioridade | busca por imagem da capa |
| falta algo | depende de um fato externo | quem controla o fato | livro digital, sem contrato |
| não somos nós | outra equipe ou sistema cuida | quem é dono do outro lado | folha de pagamento |
| nunca, por princípio | contraria o que o sistema é | quem definiu o princípio | vender o histórico de leitura |

Misturar os tipos cria dois erros simétricos. Escrever "agora não" para algo que é "nunca" cria uma esperança que vai ser cobrada. Escrever "nunca" para algo que é "agora não" fecha uma porta que alguém vai arrombar, com razão. O terceiro tipo tem uma armadilha própria: "não somos nós" só é verdade se **alguém** for. Uma fronteira entre duas equipes, em que cada lista diz que o assunto é da outra, é um buraco com dois documentos em volta.

## Toda fronteira é um julgamento
Até aqui, a fronteira pareceu técnica: some as semanas e veja o que cabe. Werner Ulrich passou décadas mostrando que ela é mais do que isso. Na abordagem dele, a heurística crítica de sistemas, toda afirmação sobre um problema depende de **juízos de fronteira**: o que se considera relevante e o que se deixa de fora. Fatos, valores e fronteiras se condicionam. Mude a fronteira, e mudam os fatos que importam [@ulrich2005, p. 6].

Ele propõe doze perguntas, em quatro grupos: de onde vem a motivação, o poder, o conhecimento e a legitimidade. Cada uma se faz de dois modos, como é e como deveria ser. Três delas mudam a conversa sobre escopo [@ulrich2005, p. 11]:

- **Quem se beneficia**, e quem deveria se beneficiar?
- **Quem decide** o que conta como melhoria?
- **Quem fala** pelas pessoas afetadas que não participam?

Ulrich insiste em um limite: nenhum método revela a fronteira *certa*. O que dá para fazer é torná-la visível, para que seja discutida por quem tem legitimidade para isso [@ulrich2005, p. 4]. Essa é a razão mais profunda para escrever a lista de fora. Uma exclusão escrita pode ser contestada. Uma exclusão silenciosa só pode ser descoberta, em geral por quem foi excluído.

## A fronteira é também o ponto em que se decide parar
Há uma razão mais seca para o escopo existir. Horst Rittel e Melvin Webber, ao estudar o planejamento urbano nos anos 1970, observaram que certos problemas não têm regra de parada. Em uma equação, você sabe quando terminou. Em um serviço público, sempre dá para melhorar mais um pouco. O trabalho não acaba por uma razão interna ao problema: acaba porque acabou o tempo, o dinheiro ou a paciência [@rittel1973, p. 162].

Um sistema de biblioteca é assim. Não existe o momento em que ele fica pronto no sentido da equação. **O escopo é a regra de parada que o problema não fornece.** Quando ninguém a escreve, ela aparece do mesmo jeito, no pior momento: a data chega, e o que não deu tempo vira exclusão, sem escolha e sem motivo. Toda entrega tem uma lista de fora. A pergunta é se ela foi escrita antes, por alguém, ou depois, pelo calendário.

A mesma ideia protege de um exagero. Se a parada vem de fora do problema, nenhuma lista de escopo pode se apresentar como "o que o sistema precisa". Ela é o que se decidiu fazer com estas pessoas, neste prazo. Outra equipe, com o mesmo problema, pararia em outro lugar, e não estaria errada.

## Vizinhas que se confundem
**Restrição** é algo que você não escolheu: a lei, o orçamento, a data. Ela explica exclusões e não é uma delas.

**Lista de tarefas futuras** guarda o que se pretende fazer. Um item fora do escopo pode morar nela, se for do tipo "agora não". "Nunca" não deveria estar lá.

**Suposição** é o que se toma como verdade. "As bibliotecas têm internet" é suposição; "não faremos o modo sem internet" é exclusão. As duas andam juntas, porque a exclusão só é aceitável enquanto a suposição valer.

**Opção recusada** é um caminho diferente para chegar ao mesmo objetivo. "Não usaremos o produto X" explica como o trabalho será feito, e o lugar dela é [aula:tradeoff]. "Não faremos multas" diz o que não será entregue.

# imagine
A mala acerta no essencial: há um limite que não se negocia com boa vontade, e o que fica em casa precisa ser dito antes da porta do aeroporto.

Ela engana em três pontos. O peso de uma bota não muda quando você já pôs o casaco. Em um projeto, muda: a multa fica mais cara depois que a devolução foi feita sem pensar nela, e mais barata se as duas saírem juntas. O segundo ponto é que a mala fecha uma vez. O plano fica aberto durante semanas, com gente passando ao lado e perguntando se cabe mais um par de meias.

O terceiro é o mais importante. Na mala, a pessoa que deixa a bota em casa é a que vai sentir frio. Em um projeto, quem escreve "fica em casa" raramente é quem vai precisar da bota. A lista de fora é escrita por uns e vivida por outros, e a analogia não tem lugar para essa segunda pessoa. As partes "Quebre" e "Para lembrar" voltam a ela.

# preveja
## Ninguém percebe o que falta em uma lista
A aula afirma que, sem a segunda lista, cada pessoa imagina a sua. Há uma pergunta anterior: ao ler a primeira lista, alguém percebe que ela está incompleta?

Baruch Fischhoff, Paul Slovic e Sarah Lichtenstein testaram isso em 1978, com um desenho que organizava as causas de um carro não pegar. A versão completa tinha seis ramos, como bateria e combustível, e um sétimo chamado "todos os outros problemas". Alguns grupos receberam uma versão podada, sem três dos ramos principais. Se percebessem a falta, teriam de aumentar bastante o "outros". Em uma das podas, "outros" deveria subir para 0,468 da soma, a julgar pelas respostas de quem viu o desenho completo. Subiu para 0,140. Na outra poda, deveria ir a 0,611 e foi a 0,227 [@fischhoff1978, p. 335].

O segundo resultado é o que mais interessa a quem escreve documentos. Os autores repetiram o teste **pedindo atenção ao que faltava**. A estimativa subiu cerca de 50% e continuou muito abaixo do certo [@fischhoff1978, p. 336]. O terceiro desfaz a esperança de que a experiência resolva. Mecânicos com muitos anos de profissão, diante do desenho podado, também atribuíram pouco ao "outros": 0,215, contra 0,441 do que seria esperado. Nem os anos de trabalho nem a confiança declarada tiveram relação sistemática com perceber a omissão [@fischhoff1978, p. 342].

::: limite O tamanho dessa evidência
A parte com mecânicos teve 29 respostas em 60 questionários enviados. O material é um diagrama de defeitos, e não um plano de projeto. O que se transporta para cá é o mecanismo: o que está fora da vista fica fora da conta. A frase "revisem e digam se falta algo" pede às pessoas justamente o que elas fazem mal.
:::

A consequência prática é trocar a pergunta. Em vez de "está completo?", mostre uma exclusão concreta e pergunte "você contava com isto?". É a diferença entre pedir que alguém veja um buraco e pôr uma placa ao lado dele.

## Lemos o silêncio com otimismo
Suponha que alguém tenha uma informação ruim e decida não contar. A teoria econômica diz que o silêncio deveria entregar tudo. Quem tem a melhor notícia conta; então, entre os calados, o melhor caso é o segundo; esse passa a ter motivo para contar também; e assim por diante, até que só o pior caso fique em silêncio, e todos saibam disso.

Ginger Zhe Jin, Michael Luca e Daniel Martin levaram isso ao laboratório. Uma pessoa via um número secreto de 1 a 5 e escolhia entre revelar e deixar em branco. A outra tentava adivinhar, e ganhava mais quanto mais perto chegasse. Quem via números ruins ficava em silêncio, como previsto. A média real dos números não revelados foi 1,58. O palpite médio de quem recebeu o silêncio foi 2,02 [@jin2021, p. 16-18 do texto de 2015]. As pessoas sabiam que havia algo ali e subestimaram o quanto. No artigo publicado depois, os autores concluem que muitos participantes são pouco céticos diante do que não foi dito, quando não recebem retorno repetido sobre os próprios erros [@jin2021].

Um projeto dá pouquíssimo retorno. A direção que supôs que a multa estava incluída só descobre o engano no fim, uma vez. A passagem do laboratório para o documento é inferência desta aula. No experimento, a outra pessoa tem interesse em esconder; em um projeto, quase sempre ela só esqueceu de avisar. O efeito em quem lê pode ser parecido, e a intenção não é.

## Acrescentar vem à cabeça antes de tirar
Quando alguém pede para melhorar um plano, que tipo de mudança aparece? Gabrielle Adams e colegas observaram isso em várias situações. Em um caso real, um reitor recém-chegado pediu sugestões para a universidade. Das 651 respostas que podiam ser classificadas, só 70, ou 11%, propunham tirar alguma coisa [@adams2021, p. 258].

Os experimentos sugerem que o problema é de lembrança, e não de gosto. Em um deles, era preciso estabilizar uma construção de blocos, e tirar um bloco era a solução mais barata. Sem aviso, 41% tiraram. Com um lembrete de que tirar era permitido, 61% [@adams2021, p. 259]. Um estudo com adultos da Suécia e dos Estados Unidos, e também com crianças, repetiu parte das tarefas e confirmou o resultado em parte: a tendência apareceu, e variou com a tarefa, a cultura e a idade [@juvrud2024].

Isso explica por que "o que mais falta?" enche uma reunião e "o que podemos deixar de fazer?" a esvazia. A segunda pergunta precisa estar na pauta por escrito, porque ela não ocorre sozinha.

## O preço que ninguém menciona é o do que deixa de ser feito
Aceitar a multa custa quatro semanas. Custa também aquilo que essas quatro semanas fariam. Esse segundo preço, o custo de oportunidade, some da conversa com regularidade suficiente para ter sido medido.

O estudo que abriu a linha mostrou que a disposição de comprar um produto caía quando se lembrava às pessoas que o dinheiro guardado serviria para outra coisa. Allegra Maguire, Emil Persson e Gustav Tinghög reuniram depois 39 experimentos, com 14.005 participantes. O efeito existe e é robusto, e é **menor do que se pensava**: d de Cohen de 0,22, contra 0,45 a 0,85 no estudo original [@maguire2023]. Em termos práticos, lembrar o custo de oportunidade muda a decisão de algumas pessoas, e não da maioria. É um lembrete barato com efeito pequeno, e não uma cura.

São decisões individuais, quase sempre de compra. Em um projeto há um agravante que o laboratório não tem: quem pede a função nova raramente é quem vai ficar sem a que saiu. Por isso, a frase útil não é "isso custa quatro semanas". É "isso custa a busca no acervo, e quem usa a busca é o balcão". **Dê ao custo de oportunidade um nome e um rosto**, porque sozinho ele não aparece.

::: exemplo Uma pergunta que cabe em qualquer reunião de escopo
"Se tivéssemos metade das semanas, o que sairia primeiro?" Peça que cada pessoa escreva a resposta antes de falar. O item que aparece em quase todas é um candidato à lista de fora agora. O item que só uma pessoa protege merece a pergunta: "o que você sabe que nós não sabemos?".
:::

# rodar
## O que o silêncio diz depende de quão completa é a outra lista
A linha "o que não está em nenhuma das listas ainda não foi decidido" parece um cuidado a mais. Uma conta mostra que ela é necessária, e que é **mais** necessária em documentos cuidadosos.

Considere alguém que quer saber se um item está no plano e não o encontra em lugar nenhum. Antes de ler, essa pessoa achava que o item estaria dentro com probabilidade $e$. Suponha que os itens de dentro às vezes não apareçam pelo nome, porque o documento os considera evidentes. E que os itens de fora sejam anunciados na lista de exclusões com probabilidade $c$: chame isso de completude.

::: teorema O paradoxo da lista quase completa
Se itens de dentro não listados ficam sempre calados e itens de fora ficam calados com probabilidade $1-c$, a chance de o item estar dentro, dado o silêncio, é
$$ P(\text{dentro} \mid \text{silêncio}) = \frac{e}{e + (1-e)(1-c)}. $$
Ela é igual a $e$ quando $c = 0$, cresce com $c$ e chega a 1 quando $c = 1$.
:::

::: demonstracao
Pela regra de Bayes, o numerador é a chance de estar dentro e calado, $e \cdot 1$. A chance total de silêncio soma os dois modos de haver silêncio: dentro e calado, $e$, e fora e calado, $(1-e)(1-c)$. A divisão dá a fórmula. Com $c = 0$, o denominador é $e + 1 - e = 1$, e o resultado é $e$. Aumentar $c$ diminui o segundo termo do denominador, e a fração cresce. Com $c = 1$, esse termo desaparece, e a fração vale 1.
:::

Faça um caso à mão. A pessoa esperava 50%, e a lista de fora está 80% completa. O item fora e esquecido tem chance $0{,}5 \times 0{,}2 = 0{,}1$. A fração é $0{,}5 / (0{,}5 + 0{,}1) = 83\%$. A tabela repete a conta. As colunas são a expectativa de cada pessoa antes de ler.

| Lista completa em | Esperava 30% | Esperava 50% | Esperava 80% |
|---|---|---|---|
| 0% | 30% | 50% | 80% |
| 50% | 46% | 67% | 89% |
| 80% | 68% | 83% | 95% |
| 95% | 90% | 95% | 99% |
| 100% | 100% | 100% | 100% |

Leia por linhas. Na primeira, não há lista de fora. O silêncio não informa nada, e cada pessoa sai com a expectativa que trouxe: é a frase da aula, "cada uma imagina a sua", em forma de conta. Nas de baixo, a lista de fora é boa. E quem não encontra o item conclui, com razão, que ele está dentro: "se estivesse fora, eles teriam escrito".

**Uma lista de exclusões quase completa transforma cada esquecimento em promessa.** Escrever a lista resolve o que está nela e agrava o que ficou de fora dela. O remédio não é escrever mais itens até acabar, porque eles não acabam. É mudar o significado do silêncio, com uma frase: "o que não aparece aqui não foi decidido; pergunte". Ela troca a dedução por uma ação.

```svg alt="Três curvas que começam em 0,3, 0,5 e 0,8 quando a lista de fora está vazia e sobem todas até 1 quando ela está completa, com a subida mais forte no fim" legenda="Cada curva é uma pessoa com uma expectativa diferente antes de ler. Ande para a direita: as três acabam acreditando na mesma coisa, inclusive quando houve esquecimento."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><path d="M56 36V206H380" fill="none" stroke="#94a3b8" stroke-width="2.5"/><polyline points="56,78 64,77 72,77 79,76 87,75 95,75 103,74 111,73 118,73 126,72 134,71 142,71 150,70 157,69 165,68 173,68 181,67 189,66 196,65 204,65 212,64 220,63 228,62 235,61 243,61 251,60 259,59 267,58 274,57 282,56 290,55 298,55 306,54 313,53 321,52 329,51 337,50 345,49 352,48 360,47 368,46" fill="none" stroke="#c084fc" stroke-width="4"/><polyline points="56,126 64,125 72,124 79,123 87,122 95,121 103,120 111,118 118,117 126,116 134,115 142,113 150,112 157,110 165,109 173,108 181,106 189,104 196,103 204,101 212,99 220,98 228,96 235,94 243,92 251,90 259,87 267,85 274,83 282,81 290,78 298,75 306,73 313,70 321,67 329,64 337,61 345,57 352,54 360,50 368,46" fill="none" stroke="#6aaeff" stroke-width="4"/><polyline points="56,158 64,157 72,156 79,155 87,154 95,153 103,152 111,151 118,150 126,149 134,148 142,147 150,145 157,144 165,142 173,141 181,139 189,138 196,136 204,134 212,132 220,130 228,128 235,126 243,123 251,121 259,118 267,115 274,112 282,109 290,105 298,101 306,97 313,92 321,87 329,82 337,76 345,70 352,63 360,55 368,46" fill="none" stroke="#34d399" stroke-width="4"/><g font-size="15" fill="#e6edf3" text-anchor="end"><text x="48" y="51">1</text><text x="48" y="83">0,8</text><text x="48" y="131">0,5</text><text x="48" y="163">0,3</text><text x="48" y="211">0</text></g><text x="60" y="22" font-size="15" fill="#e6edf3">chance de estar dentro, dado o silêncio</text><text x="58" y="225" font-size="15" fill="#94a3b8">lista vazia</text><text x="378" y="225" font-size="15" text-anchor="end" fill="#94a3b8">lista completa</text><text x="216" y="252" font-size="15" text-anchor="middle" fill="#94a3b8">quanto a lista de fora anuncia</text><text x="270" y="170" font-size="15" text-anchor="middle" fill="#facc15">aqui, silêncio soa como sim</text><path d="M300 154L348 80" stroke="#facc15" stroke-width="2"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(346 83) rotate(-57)"/></svg>
```

O modelo é da aula, e simplifica. Supõe que quem lê raciocina com cuidado, quando a parte anterior mostrou que as pessoas subestimam o que falta. As duas coisas empurram para o mesmo lado: ler o silêncio como "sim".

## Quais itens merecem uma linha
Se o que não será feito é infinito, onde parar? A mesma lógica de custo esperado responde. Uma linha custa o tempo de escrevê-la mais o tempo de todos que vão lê-la. Ela evita uma surpresa, que custa $D$, com a chance $e$ de alguém estar contando com aquele item. Vale escrever quando $e\,D$ passa do custo da linha.

Com números inventados: dez minutos para escrever, trinta pessoas lendo por vinte segundos cada uma, outros dez minutos. São vinte ao todo. Se descobrir tarde a falta de um item custa três dias de retrabalho e conversa, 1.440 minutos, a linha se paga a partir de uma chance de 1,4%. **O limiar é baixíssimo.** Se uma única pessoa em setenta contaria com aquilo, escreva.

A conta também diz em que ordem. Ponha primeiro as linhas de maior $e\,D$: as que muita gente espera e as que doem mais quando faltam. E mostra quando a linha não é suficiente. Se quase todos contam com o item, a chance de alguém não ler vira o problema principal, e o caso pede uma conversa antes do documento.

Fica de fora da conta um custo que ela não sabe medir. Cada linha a mais dilui a atenção dada às outras. Uma lista de sessenta itens de igual aparência esconde os cinco que importam tão bem quanto o silêncio. Agrupe por assunto, corte o que ninguém esperaria e deixe os cinco no alto.

## "Só mais 4" muda o prazo de um jeito que não é uma soma
O plano da parte "Quebre" foi de 11 para 23 semanas somando três pedidos. Na vida real, os pedidos não chegam todos no mesmo dia. Eles chegam **enquanto** se trabalha, e o trabalho a mais abre mais tempo para novos pedidos.

::: teorema O prazo com pedidos chegando
Se a equipe faz uma semana de trabalho por semana e aceita, em média, $\rho$ semanas de trabalho novo a cada semana que passa, com $0 \le \rho < 1$, um plano de $W$ semanas termina em
$$ T = \frac{W}{1 - \rho}. $$
Se $\rho \ge 1$, não termina.
:::

::: demonstracao
Durante as $W$ semanas do plano original, chegam $\rho W$ semanas de trabalho. Enquanto elas são feitas, chegam $\rho^2 W$. O total é $W(1 + \rho + \rho^2 + \dots)$, uma soma geométrica, que vale $W/(1-\rho)$ quando $\rho < 1$ e cresce sem limite quando $\rho \ge 1$.
:::

| Trabalho novo aceito por semana | Prazo do plano de 11 semanas |
|---|---|
| nenhum | 11,0 semanas |
| meio dia (0,1) | 12,2 semanas |
| um dia e um quarto (0,25) | 14,7 semanas |
| dois dias e meio (0,5) | 22,0 semanas |
| quase quatro dias (0,75) | 44,0 semanas |

Meio dia por semana quase não aparece. Metade da semana dobra o projeto. A curva engana porque o começo dela é manso, e é no começo que se forma o hábito de aceitar. Repare também em quem não aparece na conta: o tempo de discutir cada pedido. Uma lista de fora não muda só o que se aceita. Ela evita que o mesmo pedido, recusado em março, volte a ocupar uma hora em abril, em maio e em junho.

Quanto trabalho novo chega em projetos reais? O número mais repetido é o de Capers Jones, consultor com longa coleção de dados de clientes. Ele fala em taxas de mudança de requisitos entre menos de 1% e mais de 4% por mês [@jones2011, p. 2]. Use com cuidado: a coleção não é pública, e o texto não descreve como os casos foram escolhidos. Se a taxa for essa, os juros compostos fazem o resto. Em doze meses, 1% ao mês dá 13% a mais; 4% dá 60%.

## A condição para voltar pode ser calculada
A aula pede que cada item recusado venha com a condição que o traria de volta. De onde tirar essa condição, quando o motivo é só "não coube"?

Dê a cada item um tamanho e um valor, e procure o conjunto de maior valor que cabe nas semanas. É o problema da mochila. Anthony Bagnall e colegas o formularam para a escolha da próxima versão de um produto e mostraram que, na forma geral, ele é NP-difícil: não se conhece um método que garanta a melhor resposta em tempo razoável para qualquer lista grande [@bagnall2001]. Com seis itens, há 64 grupos possíveis, e uma planilha dá conta de todos. Os valores são inventados.

| Item | Semanas | Valor |
|---|---|---|
| empréstimo | 5 | 10 |
| devolução | 3 | 7 |
| busca | 3 | 5 |
| multa | 4 | 4 |
| livro digital | 6 | 8 |
| sala | 2 | 2 |

O melhor grupo para cada número de semanas:

| Semanas | Valor | Dentro |
|---|---|---|
| 12 | 22 | empréstimo, devolução, busca |
| 13 | 24 | empréstimo, devolução, busca, sala |
| 14 | 25 | empréstimo, devolução, livro digital |
| 15 | 26 | empréstimo, devolução, busca, multa |
| 16 | 27 | empréstimo, devolução, livro digital, sala |

Agora volte às 12 semanas e obrigue a multa a entrar. Ela ocupa 4, e sobram 8. Nas 8 cabem empréstimo e devolução, que valem $10 + 7 = 17$. Sem a multa, o plano valia 22. Ela só compensa se valer mais do que a diferença, $22 - 17 = 5$. A mesma conta para os três pedidos:

| Pedido | Vale | Melhor uso do que sobra | Entra se valer mais de |
|---|---|---|---|
| multa | 4 | 8 semanas, valor 17 | 22 - 17 = 5 |
| livro digital | 8 | 6 semanas, valor 12 | 22 - 12 = 10 |
| sala | 2 | 10 semanas, valor 17 | 22 - 17 = 5 |

A última tabela responde à pergunta. A multa vale 4 e entraria se valesse mais de 5. **Isso é uma condição para reabrir**: "volta se a direção mostrar que ela vale mais do que a busca". Está quase na fronteira, então é honesto dizer à direção que foi por pouco. O livro digital vale 8 e precisaria passar de 10. A sala está longe, com 2 para mais de 5.

A tabela do meio guarda uma surpresa. Com 13 semanas, a sala entra. Com 14, ela **sai**, e a busca também, para dar lugar ao livro digital. Com 15, a busca volta. Com 16, sai de novo, e a sala reaparece.

A lista de fora não é uma fila. Quem escreve "a sala é a próxima, se sobrar tempo" está prometendo algo que a conta desmente: com um pouco mais de tempo ela entra, com ainda mais ela perde o lugar. Por isso, a condição deve descrever **o que precisa ser verdade**, e não a posição na espera.

Três avisos sobre essa conta. Os valores são opiniões com cara de número; mude cada um em 20% e veja se a escolha resiste, como ensina [aula:tradeoff]. Os itens raramente são independentes: a devolução pode não funcionar sem uma parte da multa. E a mochila otimiza a soma dos valores sem perguntar **de quem** é o valor. Dois itens de valor 5 são iguais para a conta, ainda que um sirva a mil pessoas com pressa e o outro às dez que não têm alternativa.

# linhas
## Anatomia de uma linha que aguenta a primeira discussão
As linhas da aula têm item e motivo. Para durar meses e servir a quem não estava na reunião, uma linha precisa responder a cinco perguntas.

| Campo | Pergunta que responde | Exemplo da Rede Girassol |
|---|---|---|
| item | o que alguém poderia esperar? | cobrança de multa por atraso |
| motivo | por que não, em um fato? | a regra municipal muda em julho |
| condição | o que precisa ser verdade para reabrir? | a regra nova publicada |
| enquanto isso | quem fica sem, e o que cobre a falta? | o balcão segue anotando no sistema antigo |
| quem responde | quem pode reabrir a conversa? | a coordenação de atendimento |

O quarto campo é o que mais se esquece e o que mais evita brigas. Recusar um item não faz a necessidade sumir. Alguém vai continuar fazendo aquilo à mão, em uma planilha ou no sistema velho. Se ninguém escreve esse custo, ele aparece como surpresa na vida de outra pessoa.

Linhas fracas falham de modos parecidos. Compare.

| Linha fraca | O que há de errado | Linha que funciona |
|---|---|---|
| "o sistema não deve ser lento" | é um requisito ao contrário | "relatórios com mais de um ano de dados ficam no sistema antigo" |
| "integrações: fora" | ninguém sabe quais eram esperadas | "não haverá troca de dados com a biblioteca da universidade" |
| "multa: fora por falta de tempo" | o motivo vale para tudo e não diz o que mudaria | "multa: a regra muda em julho; fazer agora é fazer duas vezes" |
| "acessibilidade: versão 2" | não é opcional, como se verá adiante | não há linha que funcione aqui |
| "a definir" | não é uma recusa | mandar para a lista de não decididos, com data e dono |

Um teste simples de fazer: dê a linha a alguém de outra área e pergunte "o que você faria se precisasse disto?". Se a pessoa souber a quem recorrer e com que argumento, a linha está pronta.

## Por que o motivo muda a recusa
A aula diz que um "não" seco vira disputa. Existe pesquisa sobre isso, vinda dos estudos de justiça nas organizações. John Shaw, Eric Wild e Jason Colquitt reuniram 54 amostras independentes e encontraram efeitos fortes das explicações, tanto na percepção de justiça quanto nas reações de quem ouviu: cooperar, retaliar, afastar-se. O efeito foi maior quando o resultado era desfavorável, que é exatamente o caso de quem ouve que o pedido ficou de fora [@shaw2003].

Há um detalhe incômodo no mesmo estudo. Os autores comparam dois tipos de explicação. Na **justificativa**, a pessoa assume a escolha e diz por que ela era certa. Na **desculpa**, diz que não tinha escolha. As desculpas funcionaram melhor [@shaw2003]. Quem lê isso depressa conclui que convém dizer "a regra não deixa", mesmo quando deixa.

Não faça isso, por uma razão ética e uma prática. A ética é que se trata de uma mentira sobre quem decidiu, e ela tira da outra pessoa a chance de contestar. A prática está na própria lista: a condição para reabrir depende do motivo verdadeiro. Se o motivo escrito é "falta contrato" e o contrato é assinado, a pessoa volta, com razão. O que o estudo autoriza é mais modesto. **Se o impedimento externo é real, diga-o com clareza. Se a escolha foi sua, assuma-a e explique o critério**, sabendo que vai doer um pouco mais.

Lemos só o resumo desse artigo, e as amostras são de contextos variados, e não de projetos de software. O tamanho exato do efeito em uma reunião de escopo é desconhecido.

## Nenhuma lista fecha: por isso alguém precisa ter a palavra final
Um contrato que previsse tudo dispensaria conversa. Oliver Hart recebeu o prêmio de economia em memória de Alfred Nobel, em 2016, por levar a sério o fato de que isso não existe. As partes muitas vezes não conseguem descrever com realismo, antes, tudo o que pode acontecer. A ideia central do trabalho dele é que um contrato incapaz de dizer *o que* fazer em cada situação futura deve dizer **quem tem o direito de decidir** quando as partes não concordarem [@nobel2016, p. 3].

Troque "contrato" por "documento de escopo", e o ensinamento se mantém. As duas listas cobrem o que foi imaginado. Para o resto, o texto precisa de um nome. No caso da biblioteca, a linha final manda para a reunião, e a reunião tem alguém que decide. Sem isso, o não decidido é resolvido por quem estiver com as mãos no teclado, ou por quem insistir mais.

O mesmo raciocínio avisa de um risco. Quem tem o direito de decidir o que não está escrito ganha poder a cada coisa que não se escreve. Um fornecedor que sabe que as mudanças serão cobradas à parte tem pouco interesse em apontar o que falta na lista. Um contratante que pode dizer "isso estava implícito" também não tem. **A ambiguidade costuma ter dono.**

## Fora da entrega não é o mesmo que fora do desenho
Até aqui, um item ou entra ou fica de fora. Para quem desenha o sistema, há uma terceira resposta. A multa não será feita agora, e o desenho pode **deixar a porta pronta** para ela: guardar a data prevista de devolução, que ninguém usa hoje, e sem a qual a multa de julho não teria sobre o que calcular.

Há um conselho popular contra isso, o "você não vai precisar". Michael Waterman, em sua tese sobre arquitetura em times ágeis, o descreve como parte de manter o desenho simples: não preparar o que talvez seja necessário nem o que pode ser adiado, porque excesso de engenharia desperdiça trabalho e deixa o sistema mais difícil de entender e de mudar [@waterman2014, p. 157, 242]. O conselho é bom como padrão. A pergunta é quando abrir exceção, e ela tem uma conta.

::: exemplo Quando vale deixar a porta pronta
Preparar agora custa $a$ semanas. Se o item voltar, a preparação poupa $s$ semanas. A chance de ele voltar é $p$. Preparar compensa, na média, quando $p\,s > a$, isto é, quando $p > a/s$.

Guardar a data de devolução custa 0,2 semana e, se a multa voltar, poupa 3 semanas de reconstruir datas à mão. Compensa a partir de 7% de chance. Preparar um cálculo genérico de multas, com regras configuráveis, custa 2 semanas e pouparia as mesmas 3. Só compensa acima de 67%, e a regra ainda nem foi publicada.
:::

A diferença entre os dois casos é um critério que se aprende a enxergar: **guarde o dado que não volta, e não construa a função que pode esperar.** Uma data que não foi gravada em março não existe em julho. Um cálculo que não foi feito em março se faz em julho, sabendo mais. A decisão sobre a porta merece uma frase na própria linha da lista: "fora; o desenho guarda a data prevista, e nada além disso".

O erro oposto também acontece. "Já que vamos deixar preparado" é um modo comum de fazer entrar pela janela o que foi recusado na porta. Se a preparação custa uma fração grande do item, ela é o item, com outro nome.

## A fronteira entre duas equipes se confere dos dois lados
Uma exclusão do tipo "não somos nós" é uma afirmação sobre o trabalho de outra pessoa. Ela só está completa quando essa pessoa concorda. O modo de verificar é pôr as duas listas lado a lado.

| Assunto | Lista da equipe A | Lista da equipe B | O que significa |
|---|---|---|---|
| cadastro de leitores | dentro | fora: é da A | combinado |
| aviso de atraso | dentro | dentro | trabalho dobrado, e dois avisos para a mesma pessoa |
| troca de senha | fora: é da B | fora: é da A | buraco |
| endereço desatualizado | não aparece | não aparece | ninguém pensou |

As duas primeiras linhas se resolvem com uma mensagem. A terceira é perigosa porque **cada documento, lido sozinho, está perfeito**. Só a comparação mostra o buraco. A quarta não se acha comparando listas, porque o silêncio dos dois lados concorda. Para ela, é preciso seguir uma pessoa de verdade pelo serviço inteiro e perguntar, a cada passo, quem cuida disso.

Meia hora com as duas listas na mesa, antes de começar, é a reunião mais barata do projeto. Repita quando uma das duas mudar.

## O que o silêncio vale na lei brasileira
A frase "o silêncio vira promessa" tem uma versão jurídica, e ela é mais equilibrada do que o ditado "quem cala consente". Pelo Código Civil, o silêncio importa anuência quando as circunstâncias ou os usos o autorizarem **e** não for necessária a declaração de vontade expressa (art. 111). Em contrato de adesão, aquele que uma parte escreve e a outra aceita em bloco, a cláusula ambígua ou contraditória se interpreta a favor de quem aderiu (art. 423) [@codigocivil].

Lidas por quem escreve escopo, as duas regras apontam para o mesmo cuidado. Os usos contam: se em todos os projetos anteriores a carga dos dados antigos estava incluída, calar sobre ela agora é arriscado. E quem redige o texto carrega o peso da ambiguidade em certas relações.

Na contratação pública, o escopo tem um limite numérico. A Lei 14.133, de 2021, permite que a Administração altere o contrato por decisão própria, e obriga quem foi contratado a aceitar acréscimos ou supressões de até 25% do valor inicial atualizado, em obras, serviços e compras (art. 125). E proíbe que essas alterações **transfigurem o objeto** da contratação (art. 126) [@lei14133]. São duas travas diferentes, uma de quantidade e outra de natureza. Uma equipe privada faria bem em copiar a segunda: pergunte, a cada mudança, se o projeto ainda é o mesmo.

Essa rigidez tem custo, e há pesquisa brasileira sobre ele. Joanna Bistene, na PUC-Rio, estudou a contratação de software pela Administração Federal sob a lei anterior e descreveu o conflito: a norma pede requisitos definidos cedo, e requisitos evoluem [@bistene2016, p. 6]. Entre 38 servidores que responderam, metade concordou, e outros 16% concordaram fortemente, que o contrato fluiria melhor se existissem políticas para tratar mudanças sem precisar de aditivo [@bistene2016, p. 107]. São 38 respostas a 142 convites [@bistene2016, p. 81], e a lei mudou depois. O problema de fundo continua: um escopo que não prevê como muda força as pessoas a escolher entre descumprir o texto e entregar o que ninguém precisa mais.

Nada disto é orientação jurídica. Antes de usar uma dessas regras em um contrato, chame a pessoa habilitada.

## Uma lista de fora escrita pelo Estado
Existe uma norma brasileira que faz, em escala nacional, o que esta aula recomenda para um projeto. A Instrução Normativa SGD/ME 94, de 2022, regula as contratações de tecnologia de boa parte do governo federal. Antes de dizer como contratar, ela diz **o que não pode ser contratado**: mais de uma solução de tecnologia em um único contrato, e a própria gestão dos processos de tecnologia e da segurança da informação (art. 3º). O apoio técnico a essa gestão é permitido, sob supervisão exclusiva de servidores [@in94].

Leia como quem estuda exclusões. A linha tem item, tem exceção e deixa claro onde fica a fronteira entre apoiar e decidir. O que ela não traz, ao lado, é o motivo; ele precisa ser buscado em outro lugar. O tipo é "nunca, por princípio": quem governa não pode entregar a outro o ato de governar.

Outro artigo olha para o dia a dia. É vedado pedir a quem trabalha na empresa contratada tarefas **fora do escopo do objeto** da contratação (art. 5º, inciso IV) [@in94]. A regra revela uma coisa que os livros de gestão pouco dizem. O escopo protege o orçamento e protege também **pessoas**. "Já que você está aqui, dá uma olhada nisto?" costuma ser dito a quem não está em posição de recusar. Uma lista de fora dá a essa pessoa uma frase que não é dela, e por isso é mais segura de dizer.

Vale para equipes sem contrato público. Se quem recebe os pedidos informais é a pessoa mais nova, ou a terceirizada, a lista não está completa até dizer a quem ela deve encaminhá-los.

## Quem pode dizer não, e o que acontece quando essa pessoa some
As metodologias ágeis dão um nome a quem responde pela fronteira: a pessoa dona do produto, ou *Product Owner*. O que ocorre quando ela existe no papel e pouco aparece?

Ana Paula Lima estudou isso em seu mestrado na USP, em três projetos de uma mesma organização. Dois não tinham ninguém nesse papel. O terceiro tinha alguém designado pelo cliente, pouco presente. Sem ela por perto, de 35% a 47% das tarefas dela foram parar com quem cuida do processo da equipe [@lima2022, p. 61]. E o arranjo que mais pesou sobre quem desenvolve foi o do terceiro projeto: a pessoa existia, não pensava em todos os cenários, e isso gerava retrabalho [@lima2022, p. 66].

A autora trata esse achado como hipótese, e com razão, pois são três casos de um lugar só. Mas o mecanismo é plausível e familiar a muitas equipes. **Um papel vago deixa claro que alguém precisa decidir; um papel ocupado por alguém ausente faz todo mundo esperar.** Outra observação do estudo aponta na mesma direção: algumas tarefas não foram feitas por ninguém, entre elas a de comunicar expectativas no início, durante e no fim de cada ciclo [@lima2022, p. 62]. É justamente a conversa que a lista de fora exige.

Daí uma regra para o quinto campo da linha, "quem responde": escreva um nome e também **em quanto tempo essa pessoa responde**. Se ela não puder responder em uma semana, nomeie quem decide na falta dela.

## O que não pode ficar de fora
Nem tudo o que poderia ser recusado pode ser recusado. Há um piso, e ele vem de fora do projeto.

O caso mais comum no Brasil é a acessibilidade. A Lei 13.146, de 2015, torna obrigatória a acessibilidade nos sítios da internet mantidos por empresas com sede ou representação comercial no país e por órgãos de governo (art. 63) [@lbi]. Escrever "acessibilidade: versão 2" em um documento de projeto não cria uma exceção à lei. Cria uma prova de que alguém sabia.

A mesma lógica vale para a proteção de dados pessoais, para a segurança de quem usa e para as obrigações de guarda e registro do setor. O critério prático é perguntar, para cada exclusão: **se alguém for prejudicado por esta ausência, a nossa lista serve de explicação ou de acusação?** Se a resposta for a segunda, o item não pertence à lista de fora. Ele é uma restrição, e o que se pode negociar é o resto.

# quebre
## Trilogy: o projeto que não tinha linha de base
No começo dos anos 2000, o FBI tentou modernizar seus computadores e seu sistema de casos em um programa chamado Trilogy. A parte do sistema de casos, o Virtual Case File, ainda não estava implantada depois de três anos. O inspetor-geral do Departamento de Justiça dos Estados Unidos publicou uma auditoria em 2005, que descreve com calma o que aconteceu com o escopo.

A primeira causa apontada são requisitos mal definidos, que evoluíam enquanto o projeto andava. Houve razões legítimas para mudar: depois dos ataques de setembro de 2001, a ideia de adaptar o sistema antigo deixou de servir, e um caso de espionagem interna aumentou as exigências de segurança. Mas durante os primeiros anos não existia uma linha de base firme do projeto. Um dos gerentes disse aos auditores que o escopo cresceu cerca de 80% desde o início. Como a base não existia, também não se fixaram custo e prazo finais [@oig2005].

O contrato completa o quadro. Segundo a auditoria, ele não exigia marcos específicos de conclusão, não previa pontos de decisão críticos e não trazia penalidade por atraso. As pessoas ouvidas disseram que descrições de trabalho fracas foram uma causa principal dos problemas [@oig2005].

O caso é usado como lição sobre "escopo que incha", e essa leitura é curta. O que faltou não foi alguém que dissesse não. **Faltou a base contra a qual um não faria sentido.** Oitenta por cento a mais de quê? Só se mede crescimento a partir de um ponto escrito. O relatório, aliás, lista oito fatores, entre eles troca de liderança, falta de uma arquitetura corporativa e prazos irreais. Atribuir tudo ao escopo é escolher uma causa entre várias, porque ela rende um bom slide.

## Healthcare.gov: a lista de fora que a data escreveu
O segundo caso mostra a regra de parada chegando pelo calendário. Em 1º de outubro de 2013, o governo dos Estados Unidos abriu o site em que as pessoas comparariam e contratariam planos de saúde. A data estava fixada. O órgão de auditoria do Congresso, o GAO, reconstruiu o que houve.

O documento de trabalho de 2011 dizia que o sistema ofereceria **toda** a capacidade necessária [@gao2015, p. 16]. Dois anos depois, na abertura, partes inteiras não estavam prontas. As pessoas não conseguiam comparar planos antes de criar uma conta e entregar seus dados. Pequenas empresas não conseguiam contratar pelo módulo. O pagamento às seguradoras dependia de um processo manual [@gao2015, p. 16-17].

Todo projeto grande entrega menos do que sonhou. O que interessa é como se soube o que estava dentro. O GAO tomou uma amostra de 37 requisitos do módulo de inscrição que já tinham sido desenvolvidos. Nove haviam sido aprovados antes. Oito, depois de já terem ido para desenvolvimento. **Vinte nunca foram aprovados.** De 67 requisitos de outro sistema, nenhum foi [@gao2015, p. 22]. A equipe explicou que não conseguiu seguir o processo por causa da pressa. Para o GAO, sem aprovação não havia como garantir que o órgão e as empresas contratadas entendessem a mesma coisa.

Leia isso com a definição do começo da aula. Um requisito sem aprovação não está dentro nem fora: está na terceira lista, e alguém o está construindo. Quando a data chegou, a escolha do que ficaria de fora foi feita pelo que não estava pronto.

Há um detalhe com consequência para as pessoas. Comparar antes de se cadastrar era a parte que mais protegia quem ainda estava decidindo, e que teria poupado carga ao sistema. Essa segunda metade é dedução nossa, e não do relatório. Uma lista de fora escrita meses antes teria obrigado alguém a defender essa exclusão em voz alta.

O relatório também limita a lição. Aponta falta de capacidade dos servidores, erros de código e testes incompletos, ao lado dos requisitos. E o GAO é um órgão de auditoria: ele procura processo descumprido, e encontra. Um requisito aprovado a tempo pode ser ruim do mesmo jeito.

## O que ia ficar de fora para sempre, e entrou
Listas de fora também erram. Um dos melhores exemplos é público e bem-humorado. Durante o projeto da versão 3 do Python, a comunidade escreveu um documento só com o que **não** mudaria, a PEP 3099. Ela tem um motivo curto, ou um endereço da discussão, ao lado de cada item. E sugere, a quem quiser reabrir um deles, sair de casa e aproveitar o dia [@pep3099].

Duas linhas daquele documento dizem que não haveria um operador de atribuição alternativo como `:=`, e que `zip` não ganharia um parâmetro para impedir que ele pare na sequência mais curta. As duas coisas existem no Python de hoje, e testamos para confirmar:

| O que a lista recusava | O que acontece hoje |
|---|---|
| o operador `:=` | guarda um resultado e já o usa na mesma linha |
| o aviso no `zip` | com `strict` ligado, duas sequências de tamanhos diferentes dão erro |

O operador `:=` entrou na versão 3.8 [@pep572]. O parâmetro `strict` do `zip` entrou na 3.10 [@pep618]. O segundo faz justamente o que a lista dizia que não seria feito.

A lista fracassou? Há dois argumentos. O primeiro diz que não: o título fala do Python 3000, a transição para a versão 3.0, e naquela entrega nada disso entrou. Cumpriu o papel por anos, poupando uma equipe voluntária de discutir de novo. O segundo é um defeito real, visível de perto. As linhas dizem "não haverá" sem dizer *até quando*, nem o que mudaria a resposta. Procuramos no texto das duas propostas posteriores uma menção à PEP 3099 e não encontramos. A recusa antiga não ajudou quem reabriu o assunto, a não ser como discussão a descobrir.

**"Nunca" é um prazo que quase ninguém tem autoridade para dar.** Prefira "nesta entrega, não" e escreva o que faria mudar.

## O que ficou de fora com condição, e voltou bem
A linguagem Go oferece o contraste. Ela foi lançada sem tipos genéricos, e a ausência estava entre os pedidos mais comuns desde 2009. A página de perguntas do projeto explica por que ficaram de fora no início: não pareciam essenciais aos objetivos de então, e trazem um custo de complexidade no sistema de tipos e na execução. O critério de volta também está lá, contado no passado: levou tempo até haver um desenho cujo valor fosse proporcional à complexidade [@gofaq].

O caminho não foi curto. Uma primeira tentativa, reconhecida como falha, é de 2010; outras vieram na década seguinte; a proposta que levou ao desenho atual foi publicada em janeiro de 2021 [@goproposta], e a versão 1.18 trouxe o recurso [@gofaq].

```svg alt="Duas portas: a da esquerda, fechada e vermelha, com a frase não haverá; a da direita, entreaberta e verde, com a frase ainda não e a condição para voltar" legenda="Compare o texto embaixo de cada porta. As duas recusam. Só a da direita diz a quem pede em que vale a pena trabalhar."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="100" y="32" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">não haverá</text><text x="300" y="32" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">ainda não</text><rect x="63" y="54" width="74" height="120" fill="#0f1419" stroke="#fb8b8b" stroke-width="4"/><rect x="68" y="59" width="64" height="112" fill="#43262a"/><circle cx="119" cy="118" r="4" fill="#facc15"/><rect x="263" y="54" width="74" height="120" fill="#0f1419" stroke="#34d399" stroke-width="4"/><path d="M263 54L309 68V186L263 174z" fill="#1f5a48" stroke="#34d399" stroke-width="3"/><circle cx="299" cy="126" r="4" fill="#facc15"/><path d="M200 40V276" stroke="#334155" stroke-width="2"/><rect x="24" y="174" width="152" height="6" fill="#64748b"/><rect x="224" y="186" width="152" height="6" fill="#64748b"/><g font-size="15" text-anchor="middle"><text x="100" y="212" fill="#e6edf3">sem dizer até quando</text><text x="100" y="234" fill="#e6edf3">nem o que mudaria</text><text x="100" y="264" fill="#fb8b8b">quem volta, insiste</text><text x="300" y="212" fill="#e6edf3">custo alto hoje;</text><text x="300" y="234" fill="#e6edf3">volta se valer o custo</text><text x="300" y="264" fill="#34d399">quem volta, projeta</text></g></svg>
```

Compare as duas histórias. A PEP 3099 responde "o que não". O texto do Go responde "por que não, e o que precisaria ser verdade". No segundo caso, quem pedia sabia em que trabalhar: não em insistir, mas em achar um desenho melhor. **Um critério de volta transforma uma disputa em um problema de projeto.** Dois casos de linguagens de programação não provam uma regra, e o segundo só é citado porque terminou bem. O que eles mostram é que a diferença entre os dois textos cabe em uma frase.

## O que a pesquisa sabe sobre o escopo que cresce
A palavra em inglês *scope creep* aparece em todo curso de gestão de projetos. A evidência por trás dela é mais modesta do que a certeza com que é ensinada.

**Um estudo de caso profundo.** Elizabeth Bjarnason, Krzysztof Wnuk e Björn Regnell investigaram uma grande empresa de software que aceitava mais do que conseguia fazer. Entrevistaram nove pessoas e validaram com outras seis [@bjarnason2012, p. 1]. A causa com maior impacto foi o fluxo contínuo de requisitos por vários canais; a segunda, a falta de uma visão clara do objetivo geral [@bjarnason2012, p. 13-14]. Entre os efeitos estão problemas de qualidade, atrasos e desânimo com o trabalho jogado fora: "descopar" tinha virado uma palavra comum na empresa [@bjarnason2012, p. 9]. É uma empresa só, e os números de impacto vêm de seis pessoas. O que o estudo dá é um mecanismo, e não uma frequência.

O achado mais útil contraria um conselho comum. Detalhar os requisitos demais, cedo, também apareceu como causa, porque o esforço gasto em especificar algo que depois sai faz falta em outro lugar. Os autores concluem que especificar de menos e de mais podem levar ao mesmo excesso, e deixam em aberto como achar o equilíbrio [@bjarnason2012, p. 14]. A lista de fora ajuda nesse ponto por um motivo de custo: recusar com uma linha é muito mais barato do que especificar e recusar depois.

**Uma pesquisa de opinião grande.** Bakhtawar Komal e colegas reuniram 250 respostas em empresas de software do Paquistão e encontraram associação negativa entre fatores de crescimento de escopo e sucesso do projeto [@komal2020, p. 1, 13]. A amostra não é probabilística, causa e efeito foram medidos na mesma hora, pela opinião das mesmas pessoas, e os autores reconhecem que o modelo explica uma parte pequena da variação [@komal2020, p. 17]. Quem viveu um projeto ruim tende a lembrar de tudo como pior, inclusive do escopo. É associação, e não causa.

**Uma dissertação que ouviu a equipe inteira.** Geleta Kera, na Universidade de Adis Abeba, consultou as 56 pessoas de projeto de uma empresa de tecnologia da Etiópia. Lidar com mudança de escopo foi a dificuldade mais marcada. E a origem de mudança mais citada foi "clientes veem o resultado e querem mudar", à frente dos erros de levantamento [@kera2022, p. 62, 64]. A definição ruim do escopo foi a menos citada de todas, embora quem responde seja parte de quem definiu.

Esse último dado muda o tom da aula. Se a principal fonte de mudança é a pessoa **ver** o que pediu e entender melhor o que precisa, então nem toda entrada no plano é um vazamento. Parte dela é aprendizado, e recusar aprendizado é um modo de entregar no prazo a coisa errada.

## Tirar depois dói mais do que recusar antes
A medicina estuda um problema irmão com um nome próprio, desimplementação: como fazer um sistema de saúde parar de oferecer um exame ou tratamento que não ajuda. Wynne Norton e David Chambers mostram que parar não é o contrário de começar. Aparecem obstáculos que a adoção não tem. Pacientes sentem medo de ficar sem o exame, e muita gente acredita que mais cuidado é sempre melhor cuidado. Quem atende pode ser visto como alguém que está negando algo necessário. Há ainda receio de processo e receita em jogo [@norton2020].

Os autores separam quatro ações: **remover** de vez, **substituir** por outra coisa, **reduzir** a frequência e **restringir** a quem de fato se beneficia [@norton2020]. As quatro servem inteiras para um item de escopo. "Fora" parece ter uma forma só. A multa pode sair, pode ser trocada por um aviso, pode valer só para livros reservados por outra pessoa ou só em algumas bibliotecas. Muitas negociações travadas em sim ou não destravam quando alguém pergunta qual das quatro.

A comparação tem outra consequência, sobre o momento. Uma função recusada antes de existir tem contra si quem a pediu. Uma função retirada depois tem contra si quem se acostumou com ela, quem escreveu o manual e quem fez carreira cuidando dela. **O "não" fica mais caro a cada dia em que é adiado**, o que reforça escrever a lista cedo. O paralelo é nosso: um exame inútil causa dano, e uma multa mal pensada causa irritação. Os sentimentos em torno da perda se parecem; as consequências, não.

## Quem paga pela linha escrita
**A fronteira segue o mapa do poder.** Nos projetos, os itens que ficam de fora raramente são os da diretoria. Costumam ser os de quem não está na sala: a tradução, o leitor de tela, a pessoa sem internet, a equipe de atendimento que vai digitar duas vezes. A pergunta de Ulrich, quem fala por quem é afetado e não participa, é a defesa mais barata [@ulrich2005, p. 11]. Antes de fechar a lista, leia cada linha e diga em voz alta o nome do grupo que vai sentir a falta.

**"Está fora do escopo" pode virar escudo.** A frase encerra a conversa e dispensa de pensar. Quando alguém aponta um risco e ouve isso, o risco continua existindo, agora sem dono. Um risco não é um pedido: ele merece resposta própria, ainda que a solução não caiba.

**"Depois" costuma ser um "não" educado.** Se nenhum item de "agora não" jamais voltou em dois anos, a categoria está mentindo. Mude o nome para "não" e devolva às pessoas o direito de procurar outra solução.

**A lista longa tem o defeito da conta da parte anterior.** Quanto mais completa ela parece, mais cada ausência é lida como "sim". Dez linhas com a frase sobre o não decidido protegem mais do que cem sem ela.

## Tirar o que já estava desenhado
Recusar um pedido novo é uma conversa. Tirar algo que já apareceu em uma apresentação é outra, porque alguém já contou com aquilo.

No primeiro desenho da Rede Girassol havia um gráfico com a procura por livros nos próximos dez anos, bairro por bairro. Igor o fez em uma tarde, e Selma, da direção, o mostrou na prefeitura. O sistema novo, porém, só terá alguns meses de dados quando o gráfico entrar no ar. O sistema antigo contava empréstimo de outro jeito, e as duas séries não se juntam.

"Isso é chute", diz Igor. "É a única folha que o prefeito entendeu", responde Selma. Os dois têm razão. Ela precisa defender o orçamento diante de quem tem três minutos. Ele sabe que o número vai circular sem ninguém ao lado para explicar. Repare que Igor critica um desenho que é dele: ajuda dizer "eu fiz isso cedo demais", em vez de "vocês pediram isso".

| caminho | ganha | perde |
|---|---|---|
| manter, com um aviso embaixo | Selma cumpre o que mostrou | o aviso some na primeira cópia, e uma obra pode ser decidida por um chute |
| tirar e não comentar | a tela fica honesta | Selma descobre na reunião |
| trocar por um ano, com faixa, e escrever o que traria os dez de volta | um número que se defende | a sensação de controle que dez anos davam |

Ficaram com a terceira. A linha foi para a lista de fora:

**Procura para dez anos.** Motivo: o sistema novo tem poucos meses de dados, e a contagem antiga é diferente. Volta quando houver dois anos completos, e só até onde o erro medido couber na decisão. Enquanto isso, vale a estimativa de um ano, em faixa. Quem reabre: Selma, com Igor.

Por que dois anos? Com um só, uma queda em janeiro pode ser férias ou tendência, e nada no dado separa as duas. Dois ainda são pouco. São o mínimo para ver um mês se repetir. É critério da aula, e não regra de estatística. Na prática da autora, **tirar um quadro também é uma decisão de arquitetura**, e merece motivo e condição como qualquer outra.

### "Vão achar que não sabemos"
É o medo de Selma, e é razoável. Anne Marthe van der Bles e colegas fizeram cinco experimentos, com 5.780 pessoas ao todo, sobre contar ao público que um número é incerto. As pessoas perceberam a incerteza. A confiança no número e em quem o deu caiu pouco, e sobretudo quando a incerteza vinha em palavras, e não em números [@vanderbles2020]. "De 38 a 46 mil empréstimos" arrisca menos do que "cerca de 42 mil, podendo variar bastante". O estudo tratava de fatos e notícias. Uma prefeitura que decide verba pode reagir de outro modo.

Igor não entrega só a recusa. Senta com Selma e pergunta o que o prefeito decidiu olhando a folha antiga. Foi uma coisa: abrir ou não a biblioteca aos sábados. Para isso, um ano chega. A folha nova responde à pergunta, e quem corrige a anterior é Selma, com uma frase pronta: "aquela projeção ia longe demais para os dados que temos. Esta eu defendo". Igor vai junto e assume a autoria da primeira.

::: exercicio Tire um item que já foi prometido
Escolha algo que aparece em um plano seu e que os dados não sustentam. Escreva a linha para a lista de fora, com cinco campos, e a mensagem para a pessoa que mais contava com ele.
:::
::: solucao
A linha traz item, motivo, condição, o que cobre a falta e quem reabre. A mensagem diz primeiro o que muda para a pessoa, depois o motivo, e termina com o que ela pode usar já.

**Correção, de 0 a 5.** A condição descreve um fato que se verifica, e não "quando der" (1). A mensagem chega antes da reunião, e em particular (1). Quem escreveu o item original se inclui (1). Há um substituto que serve à mesma decisão (1). O motivo é o verdadeiro (1).
:::

**Um degrau acima.** Quem é principal pergunta que decisão cada quadro muda, e propõe a saída dos que não mudam nenhuma. Uma diretora aceita levar menos à reunião e protege quem disse "não sabemos": se o próximo Igor aprender que admitir custa caro, ela receberá mais gráficos bonitos e menos avisos.

## Quando não usar
- **Em exploração.** Se o trabalho é descobrir o que fazer, defina o tempo e a pergunta, e deixe o conteúdo aberto. Uma lista de fora em um protótipo de duas semanas é cerimônia.
- **No lugar de uma conversa difícil.** Se a diretoria acha que a multa está incluída, não deixe que ela descubra lendo. Conte antes e escreva depois.
- **Para vencer uma discussão técnica.** "Não usaremos aquele banco" é uma decisão com alternativas, e merece ser tratada como tal.
- **Quando nada limita.** Se o item cabe, serve e ninguém se opõe, faça.

# agora
## Um modelo preenchido, para copiar
Este é o trecho de escopo da Rede Girassol com tudo o que a aula acrescentou. Os nomes e números são fictícios.

::: exemplo Escopo da troca do sistema de empréstimo, versão 3
**Objetivo.** Emprestar e devolver livros sem depender do sistema antigo, cujo suporte termina em dezembro.

**Capacidade.** 12 semanas de equipe. **Dentro (11):** empréstimo, 5; devolução, 3; busca no acervo, 3. A semana que sobra é para imprevisto e não está à venda.

**Fora desta entrega:**

- **Multa por atraso.** Motivo: a regra municipal muda em julho. Volta quando a regra for publicada. Enquanto isso, o balcão anota no sistema antigo. Quem reabre: coordenação de atendimento.
- **Livro digital.** Motivo: não há contrato com as editoras. Volta quando houver contrato assinado e 6 semanas. Enquanto isso, vale o serviço atual do consórcio. Quem reabre: direção do acervo.
- **Dados da biblioteca universitária.** Motivo: quem cuida é a universidade; confirmado com ela em 3 de março. Não volta por nós.

**Nunca, por princípio:** ceder ou vender o histórico de leitura de alguém.

**Não decidido.** O que não aparece acima não foi decidido. Escreva para a coordenação; a resposta sai na reunião de quinta e volta para este documento.

**Quem sente falta.** Quem lê com leitor de tela foi consultado: a busca nova só substitui a antiga quando funcionar com ele.
:::

## O que dizer quando o pedido chega
Recusar por escrito é a metade da tarefa. A outra é a conversa. Esta sequência cabe em dois minutos e segue o que as partes anteriores mostraram.

1. **Entenda a necessidade antes do pedido.** "O que você não consegue fazer hoje?" Às vezes a resposta já está dentro do plano, com outro nome.
2. **Mostre o preço no total.** "São 4 semanas. Iríamos de 11 para 15, e temos 12."
3. **Ofereça a troca ou a data.** "O que sairia para entrar? Ou que data mudaria?" Quem pede costuma conhecer uma prioridade que você não conhece.
4. **Dê o motivo verdadeiro e a condição.** "Fica fora porque a regra muda em julho. Publicada a regra, reabrimos."
5. **Diga o que cobre a falta.** "Até lá, o balcão continua como hoje."
6. **Escreva na frente da pessoa.** Se ela não reconhecer o próprio pedido na linha, a linha está errada.

## Acompanhe a lista, e não só o plano
A lista de fora também conta uma história ao longo do tempo. Krzysztof Wnuk, Björn Regnell e Lena Karlsson criaram um gráfico em que cada função é uma linha horizontal, colorida enquanto está no escopo e apagada quando sai. Usado em três projetos de uma grande empresa, ele ajudou a dirigir a investigação para os motivos das decisões [@wnuk2009]. Você não precisa do gráfico para começar. Uma vez por mês, olhe três números:

- **Quantos itens saíram depois de começados.** É trabalho jogado fora, e o sinal de que a recusa está chegando tarde.
- **Quantos "agora não" voltaram.** Se for sempre zero, a categoria virou um jeito educado de dizer nunca.
- **Quantos pedidos repetidos a lista respondeu sozinha.** É o ganho dela. Se ninguém a consulta, ela está no lugar errado.

## Exercícios
::: exercicio 1. Recusa ou requisito?
Classifique cada frase como item fora do escopo, requisito ao contrário, restrição, opção recusada ou não decidido: (a) "o sistema não deve perder empréstimos"; (b) "não haverá aplicativo para celular; o site funciona no celular"; (c) "a lei exige guardar os registros"; (d) "não usaremos mensagens por SMS, e sim por e-mail"; (e) "relatório por bairro: ver com a direção".
:::

::: solucao
(a) Requisito ao contrário: ninguém esperaria um sistema que perde empréstimos de propósito. (b) Fora do escopo, e bom: alguém esperaria um aplicativo, e a frase diz o que cobre a falta. Faltam motivo e condição. (c) Restrição. (d) Opção recusada: o objetivo de avisar continua de pé, e mudou o meio. Se quem não tem e-mail fica sem aviso, há também uma exclusão escondida, que precisa ser escrita. (e) Não decidido. Precisa de data e de dono para não virar silêncio.
:::

::: exercicio 2. Leia o silêncio
Um documento anuncia, pela sua experiência com a equipe, 80% do que ficou de fora. Você esperava com 50% de chance que a impressão de etiquetas estivesse incluída, e ela não aparece. (a) Qual é a chance de estar dentro? (b) A equipe melhora e passa a anunciar 95%. A chance sobe ou desce? (c) O que você faz nos dois casos, e quanto custa?
:::

::: solucao
(a) $0{,}5 / (0{,}5 + 0{,}5 \times 0{,}2) = 0{,}5/0{,}6 \approx 83\%$. (b) Sobe: $0{,}5/(0{,}5 + 0{,}5 \times 0{,}05) \approx 95\%$. Quanto melhor a equipe escreve, mais convincente fica o silêncio.

(c) Pergunta, nos dois casos. Custa uma mensagem. Mesmo com 95%, resta 1 chance em 20 de descobrir no fim que ninguém fará as etiquetas. A conta ainda supõe que itens de dentro podem faltar no documento. Se a equipe lista **tudo** o que está dentro, o silêncio quer dizer outra coisa: fora ou esquecido. Por isso, a frase sobre o não decidido vale mais do que qualquer dedução.
:::

::: exercicio 3. O fluxo que cabe
Um plano tem 18 semanas. A direção promete a entrega em 24. (a) Quanto trabalho novo por semana a equipe pode aceitar, em média? (b) Nas quatro primeiras semanas entraram 2 semanas de trabalho novo. Se o ritmo continuar, quando termina? (c) Escreva a frase que você diria à direção.
:::

::: solucao
(a) De $24 = 18/(1-\rho)$ sai $1 - \rho = 0{,}75$, logo $\rho = 0{,}25$: um dia e um quarto por semana. (b) O ritmo é $2/4 = 0{,}5$. O prazo iria para $18/0{,}5 = 36$ semanas. (c) Por exemplo: "No ritmo atual de pedidos, terminamos na semana 36, e não na 24. Para manter a data, podemos aceitar até um dia e um quarto de trabalho novo por semana. Quem escolhe o que entra nesse espaço?".

Quatro semanas são poucas para estimar um ritmo, e pedidos costumam chegar juntos perto de demonstrações. Diga isso também. O aviso cedo, com ressalva, vale mais que a certeza na semana 20.
:::

::: exercicio 4. Qualificação: o portal de matrículas
Uma secretaria de educação, fictícia, vai lançar um portal de matrículas em 16 semanas, antes do período letivo. O plano tem 15. Você chega para fechar o escopo. O que há na mesa:

- **Lista de espera** (4 semanas). A secretária quer. O jurídico diz que a regra de prioridade está em disputa.
- **Versão para leitor de tela** (3 semanas). O documento atual diz "versão 2". O fornecedor garante que "ninguém reclamou no piloto".
- **Atendimento sem internet.** Não aparece em lista nenhuma. Uma diretora de escola rural conta que um terço das famílias não tem conexão. Ninguém mediu.
- **Aplicativo para celular** (8 semanas). O vice-prefeito anunciou em entrevista.
- **Integração com a saúde, para conferir vacinas** (estimativas de 2 e de 9 semanas). A equipe da saúde diz que é tarefa da educação. O documento da educação diz que é da saúde.

O plano tem ainda "painel de indicadores" (3 semanas) e "matrícula, transferência e comprovante" (12). Escreva a lista de fora, a de dentro e o que falta descobrir. Justifique em até 250 palavras. Há mais de uma resposta defensável.
:::

::: solucao
**Leitor de tela.** Não é negociável: há obrigação legal, e "ninguém reclamou" descreve quem conseguiu chegar ao piloto. Entra, com 3 semanas. A conta passa a exigir que algo saia: 15 + 3 = 18, para 16.

**Painel de indicadores.** É o candidato natural a sair, com 3 semanas. Volta a 15. Quem sente falta: a própria secretaria, que pode usar uma planilha exportada. É uma resposta defensável cortar o painel; outra é reduzi-lo a um relatório. Fraca é cortar o leitor de tela, ou aceitar 18 e esperar um milagre.

**Lista de espera.** Fora, do tipo "falta algo". Condição: a regra de prioridade definida. Programar uma regra em disputa seria decidir a disputa por meio do código, e isso não cabe à equipe. Enquanto isso, a escola registra em ordem de chegada, com data e hora, o que serve a qualquer regra futura.

**Sem internet.** É a armadilha: está no silêncio. Não é possível decidir ainda, e é preciso dizer isso por escrito. Descobrir em uma semana quantas famílias são, por escola. Uma saída barata é o atendimento presencial com a mesma tela, usada por quem trabalha na escola. "Um terço" é a palavra de uma pessoa, e ela é a única que conhece aquele lugar.

**Aplicativo.** Fora, "agora não". O portal que funciona no celular cobre a necessidade. A parte difícil é o anúncio: alguém precisa falar com o vice-prefeito antes que ele leia. O documento não faz isso.

**Vacinas.** Dois documentos dizem "não somos nós". Antes de estimar, marque uma conversa com as duas equipes. A distância entre 2 e 9 semanas diz que cada pessoa imaginou uma integração diferente. Fora por enquanto, com dono e data para a conversa, e o comprovante de papel cobrindo a falta.

**Critérios de correção (10 pontos).** Trata a acessibilidade como piso, e não como item a priorizar (2). Percebe o item que não está em lista nenhuma (2). Fecha a conta em 16 semanas ou diz que data muda (2). Dá motivo, condição e cobertura para cada exclusão (2). Percebe o buraco entre as duas secretarias (1). Lembra que o anúncio pede uma conversa, e não uma linha (1). Perde pontos quem resolve a disputa jurídica no lugar de quem deve resolvê-la.
:::

## Um projeto de pesquisa que cabe em quatro meses
**Pergunta.** Uma lista de fora com a frase sobre o não decidido reduz a diferença entre o que as pessoas supõem e o que está planejado?

**Método.** Peça a 90 pessoas, de áreas diferentes, que leiam a descrição de um projeto fictício. Sorteie três versões: só o que está dentro; dentro e fora; dentro, fora e a frase. Depois, mostre doze itens e pergunte, para cada um, se será entregue, com que confiança, e o que a pessoa faria se precisasse dele.

**Medidas.** Acerto por item, separando listados e não listados. Confiança nos erros. Proporção que responde "eu perguntaria". A previsão do modelo desta aula é arriscada, e por isso boa: nos itens **não listados**, a segunda versão deve produzir *mais* certeza errada do que a primeira.

**Ameaças.** Ler um texto por dez minutos não é conviver com um projeto. Quem participa não perde nada se errar. A descrição pode sugerir as respostas; teste-a antes com cinco pessoas. Registre a hipótese antes de coletar, e calcule a amostra com base em um piloto, porque 90 pode ser pouco.

# lembrar
## Fechar o escopo ou abraçar a mudança
Há um debate antigo atrás desta aula. Uma tradição diz: defina bem, congele, controle as mudanças. Outra responde: ninguém sabe o que precisa antes de ver, então entregue pouco, aprenda e mude.

O caso Trilogy alimenta a primeira. Sem linha de base, 80% de crescimento passou sem que alguém pudesse dizer quando foi demais. A pesquisa na Etiópia alimenta a segunda: a maior fonte de mudança foi ver o resultado. O estudo sueco fica no meio. A empresa estava migrando para práticas ágeis, e quem respondeu achou que o excesso continuava existindo e ficava mais manejável, com uma só fila de prioridades e times que reuniam várias funções [@bjarnason2012, p. 13, 15].

As duas tradições concordam mais do que admitem. Nenhuma defende que a mudança entre calada. A diferença está em **de quanto em quanto tempo a lista reabre**: por aditivo, uma vez por ano, ou por reunião, a cada duas semanas. Uma lista de fora serve às duas. Na primeira, é parte do contrato. Na segunda, é o que impede que cada ciclo recomece a discussão do anterior.

A escolha entre as duas depende do preço de mudar, e não de temperamento. Onde mudar é barato, reabra sempre. Onde há contrato, equipamento, lei ou outra equipe apoiada no que foi dito, reabra em datas marcadas e com motivo.

## A teoria rival: às vezes a ambiguidade trabalha
Esta aula inteira supõe que clareza é boa. Há uma tradição que discorda, e ela tem argumentos.

Eric Eisenberg defendeu em 1984 que a clareza não é um padrão sensato para medir a comunicação nas organizações. As pessoas têm objetivos múltiplos, que muitas vezes se chocam, e se comunicam de modos que nem sempre reduzem a ambiguidade e ainda assim funcionam. Para ele, a ambiguidade estratégica faz três coisas: permite unidade entre pessoas que discordam, facilita a mudança e **preserva posições de privilégio** [@eisenberg1984]. O terceiro item não é um elogio. É a parte que os defensores apressados da ideia esquecem de citar.

Ib Gulbrandsen encontrou algo parecido ao acompanhar o departamento de comunicação de uma grande empresa privada. A estratégia escrita era clara no papel e tratada como ambígua no dia a dia, e isso dava a cada pessoa espaço para achar seu lugar sem travar o trabalho. Ele registra também o custo: parte da equipe não sentia que a estratégia fosse sua. E avisa que a empresa tinha dinheiro e folga para errar [@gulbrandsen2019, p. 19-21 do manuscrito].

Transporte isso para a sala da Rede Girassol. A direção quer acabar com a multa; a prefeitura quer cobrá-la. Se a primeira linha do documento disser "o sistema nunca terá multa", o projeto pode morrer na primeira reunião. "A multa não faz parte desta entrega" deixa as duas partes assinarem, cada uma com sua esperança. É ambiguidade estratégica, e pode ser a coisa certa a fazer.

Os dois lados se encaixam quando se pergunta **sobre o que** convém ser vago. Uma proposta, que é da aula e não dos autores:

| Pode ficar em aberto | Precisa ser claro |
|---|---|
| por que cada parte apoia o projeto | o que será entregue e quando |
| o que acontecerá daqui a dois anos | o que **não** será entregue agora |
| qual visão de futuro vai prevalecer | quem fica sem, e o que cobre a falta |

O critério por trás da tabela é quem arca com o engano. Se a vagueza deixa duas diretorias em paz, e ninguém toma uma decisão ruim por causa dela, ela faz seu trabalho. Se alguém vai planejar o ano, dispensar uma pessoa ou desligar um sistema contando com o que não virá, ela é uma promessa falsa, ainda que ninguém tenha mentido. **Seja vago sobre as razões, se precisar. Nunca sobre a falta.** E, quando a ambiguidade for proposital, que pelo menos duas pessoas saibam disso e tenham marcado a data de desfazê-la.

## O que está em aberto
::: aberto Uma lista de fora melhora o resultado de um projeto?
Não encontramos nesta busca um estudo que isolasse o efeito de escrever exclusões. O que existe é a recomendação de quem usa [@ubl; @kep], um mecanismo plausível, vindo da psicologia [@fischhoff1978; @jin2021], e estudos sobre escopo que não medem essa prática. **Como investigar:** o experimento da parte "Agora você" mede compreensão. Para medir resultado, seria preciso acompanhar projetos parecidos com e sem a lista. **Ameaça:** equipes que escrevem boas listas provavelmente fazem outras coisas bem. **O que mudaria a conclusão:** se a compreensão melhorasse e o prazo não, a lista serviria à honestidade, e não à eficiência. Ainda valeria a pena, por outro motivo.
:::

::: aberto Como separar aprendizado de vazamento?
Os estudos contam mudanças de escopo como se fossem de um tipo só. Uma mudança que corrige um engano e uma que acomoda quem gritou mais alto entram na mesma coluna. **Como investigar:** pedir, para cada mudança aceita, a frase "o que sabemos hoje que não sabíamos?", e comparar o destino das que têm resposta com o das que não têm. **Ameaça:** aprende-se depressa a escrever uma boa resposta.
:::

::: aberto Quem é deixado de fora pela lista de fora?
A crítica de Ulrich tem décadas, e não achamos nesta busca uma medida de quais grupos perdem mais quando o escopo aperta em projetos de software. **Como investigar:** recolher documentos públicos de projetos de governo, classificar cada exclusão pelo grupo que ela afeta e verificar quantas voltaram. **Ameaça:** as exclusões mais graves são as que ninguém escreveu, e elas não aparecem na amostra.
:::

## O que levar desta aula
**Escreva três coisas: o que está dentro, o que está fora e o que fazer com o resto.** A terceira é a que quase todo mundo esquece.

**Só entra na lista de fora o que alguém esperaria.** Se ninguém contava com aquilo, a linha é ruído.

**Motivo verdadeiro, condição e cobertura.** O motivo permite contestar, a condição permite voltar, e a cobertura diz quem vive com a falta até lá.

**Uma lista quase completa faz o silêncio parecer um "sim".** Diga o que o silêncio quer dizer.

**"Só mais 4" se compara com o total, e não com 4.** E trabalho que chega toda semana estica o prazo mais do que a soma sugere.

**Há coisas que não podem ficar de fora.** A lei, a segurança e a dignidade de quem usa são o chão, e a escolha começa acima dele.

**Leia a lista com os olhos de quem não está na sala.** É a pessoa que vai viver com ela.
