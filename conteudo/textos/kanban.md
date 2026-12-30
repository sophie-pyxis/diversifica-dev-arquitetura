# ideia
## O cartão da fábrica dava uma ordem; o do escritório costuma dar uma notícia
A palavra japonesa *kanban* pode ser traduzida por cartão ou sinal. Na Toyota, ela nomeava um pedaço de papel com poder. Wallace Hopp e Mark Spearman descrevem a versão clássica, com dois cartões. Quem precisa de peças retira uma caixa. O cartão que estava nela fica solto e vai para um painel. Só então a etapa anterior pode produzir outra caixa igual. Sem cartão livre, sem material e sem máquina disponível, ninguém produz [@hopp2004].

O artigo que apresentou o sistema em inglês saiu em 1977, assinado por Sugimori e mais três pessoas. Elas o resumem em duas ideias: fabricar o necessário, na hora necessária e na quantidade necessária; e respeitar as pessoas, que participam de operar e melhorar a própria oficina [@sugimori1977]. O título junta as duas coisas, e a segunda quase nunca é citada quando alguém compra um programa de quadros.

Repare na diferença para o quadro de Tereza. O cartão da rua 3 anda para a frente e **conta** o que aconteceu. O cartão da fábrica volta para trás e **autoriza** o que vai acontecer. Muitas equipes adotam o primeiro e chamam pelo nome do segundo.

```svg alt="Em cima, uma caixa de peças vai de quem faz para quem usa, e o cartão volta como ordem de fazer outra. Embaixo, um cartão passa de fazendo para feito porque alguém o moveu" legenda="Compare a seta amarela de cima com o quadro de baixo. O cartão da fábrica volta e autoriza trabalho. O do escritório anda para a frente e só informa, a menos que o time acrescente uma regra de entrada."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">Na fábrica, o cartão manda</text><rect x="14" y="44" width="120" height="54" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2" /><text x="74" y="76" font-size="15" fill="#e6edf3" text-anchor="middle">quem faz</text><rect x="266" y="44" width="120" height="54" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2" /><text x="326" y="76" font-size="15" fill="#e6edf3" text-anchor="middle">quem usa</text><path d="M134 60H256" stroke="#94a3b8" stroke-width="2.5" fill="none"/><path d="M262 60l-10 -6v12z" transform="rotate(0 262 60)" fill="#94a3b8"/><text x="199" y="52" font-size="15" fill="#a9b7c6" text-anchor="middle">caixa com peças</text><path d="M266 86H144" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M138 86l-10 -6v12z" transform="rotate(180 138 86)" fill="#facc15"/><text x="199" y="108" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">cartão: faça outra</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M262 86H140"/></circle><text x="200" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">Sem cartão, ninguém produz.</text><path d="M14 156H386" stroke="#334155" stroke-width="2" stroke-dasharray="5 6"/><text x="200" y="184" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">No escritório, o cartão conta</text><rect x="14" y="200" width="120" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="74" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">fazendo</text><rect x="266" y="200" width="120" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><text x="326" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">feito</text><path d="M134 227H256" stroke="#94a3b8" stroke-width="2.5" fill="none"/><path d="M262 227l-10 -6v12z" transform="rotate(0 262 227)" fill="#94a3b8"/><text x="199" y="217" font-size="15" fill="#a9b7c6" text-anchor="middle">alguém moveu</text><text x="200" y="284" font-size="15" fill="#e6edf3" text-anchor="middle">O cartão diz o que já aconteceu.</text><text x="200" y="308" font-size="15" fill="#a9b7c6" text-anchor="middle">Falta a regra que autoriza começar.</text></svg>
```

As duas funções são úteis e pedem cuidados diferentes. Um quadro que informa precisa ser verdadeiro. Um quadro que autoriza precisa, além disso, ser obedecido. Esta aula fica com a primeira função: o que um quadro precisa mostrar para merecer confiança. A segunda, o controle de quanto trabalho pode começar, é de [aula:wip].

## A mesma palavra nomeia quatro coisas
Boa parte das discussões sobre Kanban é entre pessoas que falam de objetos distintos.

| Sentido | O que é | Quem fala assim | Pergunta que responde |
|---|---|---|---|
| Cartão | Autorização para produzir ou transportar | Engenharia de produção | Posso fazer mais uma caixa? |
| Sistema de produção | Etapas em série, com quantidade limitada entre elas | Pesquisa de operações | Quanto estoque existe no meio? |
| Estratégia para o fluxo | Três práticas e quatro medidas para qualquer trabalho | Guia de Kanban | O que está andando, parado e envelhecendo? |
| Quadro com cores | Sinal de permanência acima do previsto | Hospitais públicos brasileiros | Quem está aqui há tempo demais? |

O segundo sentido tem uma definição seca. Para Hopp e Spearman, um sistema kanban é, no fundo, uma linha em série com bloqueio: se a etapa seguinte está cheia, a anterior para [@hopp2004].

O terceiro é o do guia que a primeira passada usou. John Coleman e Daniel Vacanti o definem como uma estratégia para otimizar o fluxo de valor, com três práticas que funcionam juntas, e situam a origem do uso em trabalho de escritório em um time da empresa Corbis, em 2006 [@guide2025].

O quarto surpreende quem vem da tecnologia. No hospital universitário que Nara Silveira estudou em sua tese, no extremo sul do Brasil, "Kanban" é o nome de um quadro com cores. Verde é o paciente cuja permanência cabe no tempo de referência da tabela do SUS. Amarelo vai até o dobro. Vermelho passa disso [@silveira2024, p. 50-51]. Nenhum cartão volta, nenhuma produção é autorizada. O quadro mostra **idade**, justamente o que faltava no quadro da prefeitura.

::: definicao Quadro de fluxo, nesta aula
Uma representação compartilhada do trabalho em que (1) cada item aberto aparece uma vez, (2) a posição do item diz o que ele espera agora, (3) está escrito o que precisa ser verdade para ele mudar de posição e (4) dá para ver há quanto tempo ele começou. Um quadro sem o item 2 é uma lista de tarefas. Sem o item 3, é uma coleção de opiniões. Sem o item 4, é uma fotografia sem data.
:::

A definição é da aula. Ela é mais estreita que a do guia, que exige também uma forma de controlar a quantidade em andamento e uma expectativa de prazo [@guide2025]. Foi recortada para isolar a pergunta desta aula: o que faz um quadro **mostrar**.

## O cartão era a parte barata de um sistema caro
A história costuma ser contada assim: Taiichi Ohno viu um supermercado, onde a prateleira é reposta quando alguém leva um produto, e pôs cartões na fábrica. Falta a parte do meio. Uma prateleira pequena obriga a produzir em lotes pequenos, e cada troca de lote parava a prensa. Em 1945, preparar uma prensa grande levava de duas a três horas. Em 1962, 15 minutos. Em 1971, algumas já levavam 3 [@hopp2004].

Foram mais de vinte anos de melhoria no preparo das máquinas para que o cartão tivesse o que comandar. Quem visitou a fábrica nos anos 1980 viu o papel, que era visível, e levou o papel. Hopp e Spearman contam que Ohno, em uma entrevista de 1990, chegou a dizer que a empresa escolhia palavras enganosas de propósito, para que o resto do mundo demorasse a entender [@hopp2004]. Verdade ou bravata, a consequência foi a mesma: a parte copiada foi a que se via.

O paralelo com a prefeitura é direto. A fita na parede custou uma manhã. O que fez a vistoria andar foi o horário fixo do fiscal, e esse custou uma negociação. **O quadro mostra onde pagar. Ele não paga.** Uma equipe que monta a parede e não muda nenhuma espera em dois meses tem um retrato caro.

## Por que ver muda o que se pensa
Tereza já tinha toda a informação. Bastaria ler seis relatos. Ainda assim, só depois da fita na parede a equipe parou de pedir gente. O que o quadro acrescentou, se nenhum fato era novo?

Jill Larkin e Herbert Simon deram a resposta clássica em 1987. Eles compararam textos e diagramas que contêm a **mesma** informação e perguntaram quanto custa usá-la. O texto é uma sequência. O diagrama é organizado por lugar. Com isso, o que uma conclusão exige costuma estar junto, em um ponto só, e fatos que no texto seriam calculados aparecem explícitos [@larkin1987].

No quadro da prefeitura, "quatro dos seis esperam alguém de fora" estava implícito na folha. Para chegar lá, era preciso ler seis frases, classificar cada uma, guardar a contagem na cabeça e somar. Na parede, vê-se. O trabalho de classificar foi feito uma vez, por uma pessoa, e todas as outras o recebem pronto.

O próprio título do artigo traz um "às vezes". O ganho depende de quem lê ter as operações certas para aquele desenho [@larkin1987]. Uma cor cujo significado ninguém lembra custa mais do que uma palavra.

## Dividir uma coluna só vale quando a decisão muda
Agora dá para dizer com precisão quando uma coluna nova ajuda. Pense em um estado do mundo $s$, que a pessoa não conhece por inteiro, e em um conjunto de ações possíveis. Um quadro é uma **partição** dos estados: ele diz em que grupo o item está, e não qual é o estado exato. "Fazendo" junta conserto, espera de peça e espera de vistoria no mesmo grupo.

::: teorema Uma partição mais fina nunca vale menos, e só vale mais se separar decisões
Seja $u(a, s)$ o ganho da ação $a$ no estado $s$, e $V(\mathcal{P})$ o ganho esperado de quem vê o grupo e escolhe a melhor ação. Se $\mathcal{Q}$ divide grupos de $\mathcal{P}$, então $V(\mathcal{Q}) \ge V(\mathcal{P})$. Há igualdade quando, em cada grupo de $\mathcal{P}$, uma mesma ação é ótima em todas as partes em que ele foi dividido.
:::
::: demonstracao
Tome um grupo $B$ de $\mathcal{P}$, dividido em $B_1, \dots, B_k$. Escreva $U_i(a) = \sum_{s \in B_i} p(s)\, u(a, s)$. Quem vê só $B$ escolhe uma ação para o grupo todo e ganha $\max_a \sum_i U_i(a)$. Quem vê a parte escolhe uma ação para cada uma e ganha $\sum_i \max_a U_i(a)$. Para qualquer ação $a$ fixa, $\sum_i U_i(a) \le \sum_i \max_{a'} U_i(a')$, porque cada parcela da esquerda é no máximo a da direita. Vale também para a melhor $a$. Somando sobre os grupos, sai a desigualdade.

Se uma ação $a^*$ é ótima em todas as partes de $B$, então $\sum_i U_i(a^*)$ já é $\sum_i \max_a U_i(a)$, e os dois lados se igualam.
:::

O teorema supõe que olhar é de graça. No quadro real, cada coluna custa: alguém move o cartão, alguém decide o caso duvidoso. A regra prática sai da segunda metade: **crie uma coluna quando a pessoa que olha faria outra coisa ao ver o item ali**. "Espera peça" e "espera vistoria" pedem telefonemas diferentes. "Escada montada" e "escada desmontada" não mudam o que Tereza faz, por mais verdadeiras que sejam.

```svg alt="Seis itens de três formas misturados em uma caixa. Embaixo, três caixas com dois itens de cada forma, e o nome de quem pode agir" legenda="A forma mostra o motivo da espera. Em cima, os motivos estão juntos e a pessoa escolhe uma ação para todos. Embaixo, cada caixa aponta para uma ação diferente. É essa diferença que paga a coluna nova."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Uma coluna, três motivos misturados</text><rect x="14" y="42" width="372" height="62" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2" /><circle cx="52" cy="73" r="13" fill="#34d399"/><rect x="99" y="61" width="24" height="24" fill="#facc15"/><rect x="158" y="61" width="24" height="24" fill="#facc15"/><path d="M229 59l14 26h-28z" fill="#c084fc"/><circle cx="288" cy="73" r="13" fill="#34d399"/><path d="M347 59l14 26h-28z" fill="#c084fc"/><text x="200" y="128" font-size="15" fill="#fb8b8b" text-anchor="middle">olhando daqui, uma ação só para os seis</text><rect x="14" y="148" width="118" height="72" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2" /><circle cx="50" cy="184" r="13" fill="#34d399"/><circle cx="96" cy="184" r="13" fill="#34d399"/><text x="73" y="242" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">conserto</text><text x="73" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">mais mãos</text><rect x="141" y="148" width="118" height="72" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2" /><rect x="165" y="172" width="24" height="24" fill="#facc15"/><rect x="211" y="172" width="24" height="24" fill="#facc15"/><text x="200" y="242" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">peça</text><text x="200" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">Compras</text><rect x="268" y="148" width="118" height="72" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2" /><path d="M304 170l14 26h-28z" fill="#c084fc"/><path d="M350 170l14 26h-28z" fill="#c084fc"/><text x="327" y="242" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">vistoria</text><text x="327" y="264" font-size="15" fill="#a9b7c6" text-anchor="middle">fiscal</text><text x="200" y="290" font-size="15" fill="#34d399" text-anchor="middle">cada coluna já diz a quem ligar</text></svg>
```

Isso também explica por que o quadro bom de uma equipe não serve à vizinha. As ações disponíveis são outras. Copiar colunas é copiar as decisões de quem as inventou.

## O que se confunde com um quadro de fluxo
- **Lista de tarefas.** Diz o que falta fazer. Não diz o que está parado, nem por qual motivo.
- **Cronograma.** Diz quando as coisas deveriam acontecer. O quadro diz onde elas estão. Um não corrige o outro.
- **Painel de indicadores.** Resume muitos itens em um número. O quadro mostra cada item, e por isso permite agir em um deles hoje.
- **Quadro de sprint.** O [aula:scrum] começa cada ciclo com um conjunto de itens e o esvazia. O quadro de fluxo não recomeça: a espera atravessa o fim do mês e continua à vista.
- **Mapa do fluxo de valor.** Reconstrói, de tempos em tempos, o caminho inteiro de um pedido e quanto dele é espera. É o assunto de [aula:vsm]. O quadro acompanha os itens de hoje.

# imagine
## Onde a oficina acerta e o que as etiquetas não dizem
**Onde acerta.** A etiqueta fica presa na bicicleta. Informação e objeto andam juntos, e ninguém precisa abrir outro lugar para saber. É uma vantagem que o trabalho de escritório não tem: o conserto de um poste, um contrato ou um texto não ficam pendurados em lugar nenhum. O cartão é um substituto, e um substituto pode ficar para trás. A bicicleta sai da loja e o gancho esvazia sozinho. O poste acende e o cartão continua onde estava, até alguém se lembrar.

**Onde engana.** Na oficina, quem lê a etiqueta costuma ser quem pode agir. No quadro de uma equipe, o cartão "espera cliente" pode estar em uma sala onde a cliente nunca entra. A fila ficou visível para quem já sabia dela.

**O que esconde.** A etiqueta "espera a cliente aprovar" põe a demora na conta da cliente. Talvez ela não tenha recebido o orçamento. Talvez tenha recebido e não entendido. Toda etiqueta de espera aponta para alguém, e quem escreve a etiqueta escolhe para quem. Na história da prefeitura, o cartão dizia "espera peça", Compras parecia lenta, e o pedido tinha chegado incompleto. Antes de publicar uma coluna com o nome de outra área, mostre a coluna a ela.

# preveja
## A média do que terminou engana sempre na mesma direção
A primeira passada mostrou um relatório com a frase "a equipe resolve tudo em dois dias e meio". O erro não é azar daquele mês. Ele tem direção.

Imagine que os 20 serviços da lista do desafio comecem todos no mesmo dia. No décimo dia, 17 terminaram. A média deles é de $101/17 \approx 5{,}9$ dias. Os três que faltam levarão 14, 19 e 26. A média verdadeira, de todos, é 8. Quem calcula no décimo dia erra em dois dias para menos, com uma conta sem defeito. Os rápidos terminam primeiro **porque** são rápidos, e entram na média primeiro.

::: teorema A média dos que já terminaram nunca passa da média de todos
Considere $n$ itens que começaram juntos, com durações $d_1, \dots, d_n$. No instante $t$, seja $m(t)$ a média das durações que são no máximo $t$. Se ao menos um terminou, $m(t) \le \bar d$.
:::
::: demonstracao
Separe os itens em dois grupos: os $k$ com $d_i \le t$ e os $n-k$ com $d_i > t$. A média do primeiro grupo é no máximo $t$. A do segundo, se existir, é maior que $t$. A média geral é uma média ponderada das duas, com pesos $k/n$ e $(n-k)/n$, e por isso fica entre elas. Logo ela é maior ou igual à do primeiro grupo.
:::

A estatística chama esse problema de **censura**: a observação acabou antes do fato. O remédio dela é conhecido, e a versão de bolso cabe em um quadro. Nunca publique o tempo do que terminou sem pôr ao lado a idade do que continua aberto.

## Os itens abertos parecem piores do que são
Existe o erro oposto. Ao olhar a parede, muita gente se assusta: "tudo aqui está velho". A impressão também tem direção, e o motivo é bonito.

Uma equipe em regime regular substitui cada serviço que termina por outro, e as durações são as da mesma lista. Alguém entra na sala em um dia qualquer. Que serviço essa pessoa encontra aberto? Um serviço de 26 dias fica na parede por 26 dias. Um de 2, por dois. A visita tem 13 vezes mais chance de cair no primeiro.

```svg alt="Quatro linhas de barras de durações diferentes. Uma linha vertical, hoje, corta quatro barras, e três delas são das mais longas" legenda="A linha vermelha é o dia da visita. Uma barra comprida ocupa mais dias, então tem mais chance de ser cortada. Por isso os itens abertos parecem piores do que a média, mesmo quando nada mudou."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Quem olha o quadro hoje vê os demorados</text><rect x="24" y="52" width="52" height="18" rx="4" fill="#33506f"/><rect x="84" y="52" width="46" height="18" rx="4" fill="#33506f"/><rect x="138" y="52" width="150" height="18" rx="4" fill="#facc15"/><rect x="296" y="52" width="62" height="18" rx="4" fill="#33506f"/><rect x="24" y="84" width="218" height="18" rx="4" fill="#facc15"/><rect x="250" y="84" width="40" height="18" rx="4" fill="#33506f"/><rect x="298" y="84" width="60" height="18" rx="4" fill="#33506f"/><rect x="24" y="116" width="60" height="18" rx="4" fill="#33506f"/><rect x="92" y="116" width="186" height="18" rx="4" fill="#facc15"/><rect x="24" y="148" width="44" height="18" rx="4" fill="#33506f"/><rect x="76" y="148" width="60" height="18" rx="4" fill="#33506f"/><rect x="144" y="148" width="46" height="18" rx="4" fill="#33506f"/><rect x="198" y="148" width="60" height="18" rx="4" fill="#facc15"/><rect x="266" y="148" width="90" height="18" rx="4" fill="#33506f"/><path d="M222 40V182" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 4"/><text x="222" y="202" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">hoje</text><rect x="24" y="222" width="22" height="16" rx="3" fill="#facc15"/><text x="54" y="236" font-size="15" fill="#e6edf3" text-anchor="start">aberto hoje</text><rect x="24" y="250" width="22" height="16" rx="3" fill="#33506f"/><text x="54" y="264" font-size="15" fill="#e6edf3" text-anchor="start">terminou antes ou começa depois</text><text x="200" y="290" font-size="15" fill="#a9b7c6" text-anchor="middle">Cada barra é um item; o comprimento é a duração.</text></svg>
```

A apostila de filas de Ivo Adan e Jacques Resing faz a conta geral. A chance de encontrar uma duração $x$ é proporcional a $x$ e à frequência com que ela ocorre, e a parte que já passou, no momento da visita, tem média $E[D^2]/(2E[D])$ [@adan2015, p. 70-71]. Na apostila o assunto é o tempo que **resta**; por simetria, o tempo já decorrido tem a mesma média.

::: exemplo Com os 20 serviços da lista
A média das durações é 8 dias. A média dos quadrados é 96,1. Então:

- a duração total média dos serviços que alguém encontra abertos é $96{,}1/8 \approx 12{,}0$ dias, e não 8;
- a idade média deles, naquele momento, é $96{,}1/16 \approx 6{,}0$ dias.

Nada piorou. A equipe é a mesma, com a mesma lista.
:::

Os dois efeitos puxam para lados contrários. A média do que terminou, em pouco tempo de observação, é otimista. A coleção do que está aberto é pessimista. Um quadro honesto mostra os dois números e diz de quem cada um fala.

## A Justiça brasileira publica os dois números, e eles diferem muito
O Conselho Nacional de Justiça mede as duas coisas. Em 2025, os processos encerrados tinham durado, em média, 2 anos e 4 meses. Os que continuavam abertos no fim do ano já tinham 3 anos e 7 meses [@cnj2026, p. 610].

Quem lê só o primeiro número diz a uma pessoa que o caso dela leva pouco mais de dois anos. Quem lê só o segundo conclui que os processos estão piorando. A conta acima mostra que uma diferença assim pode existir sem piora nenhuma, desde que as durações variem muito. Com durações iguais, a idade média dos abertos seria metade da duração. Para que a idade média seja 1,5 vez a duração média, como aqui, os tempos precisam ser muito desiguais, com um grupo de casos que fica por muitos anos.

O relatório aponta onde está esse grupo. Tirando os processos suspensos e as execuções, a média dos abertos cai para 1 ano e 10 meses [@cnj2026, p. 610]. Uma coluna que juntava coisas diferentes foi dividida, e a pergunta mudou de "por que a Justiça demora?" para "por que estes casos ficam parados?".

O texto traz ainda um aviso raro em relatórios. Quando o acervo diminui porque casos antigos foram julgados, o tempo dos julgados **sobe**, enquanto o dos pendentes cai [@cnj2026, p. 610]. Limpar a fila piora a média do que saiu. Uma chefia que só olhasse esse indicador puniria exatamente o mês em que os esquecidos foram atendidos.

::: limite O que esta leitura supõe
A fórmula $E[D^2]/(2E[D])$ vale quando chegadas e durações não mudam com o tempo. O acervo da Justiça mudou de tamanho nesses anos. A comparação serve para entender a direção e a ordem de grandeza, e não para estimar a variação dos tempos processuais.
:::

## Quem está fora do quadro erra por outro motivo
A última previsão ruim é achar que o quadro responde a quem não participa dele. Uma dissertação da Universidade Federal de São Carlos ouviu 10 pessoas de seis startups. Elas valorizam enxergar os gargalos. Reclamam que informação demais no quadro atrapalha a leitura, e várias sentem que gastam mais esforço do que deveriam para mantê-lo em dia [@santos2022, p. 45-48].

São dez pessoas, todas de tecnologia e em trabalho remoto. O achado não se generaliza, e ainda assim merece uma pergunta na sua equipe: quem ganha com o quadro é quem paga por ele? Se quem move os cartões não recebe nada em troca, o quadro envelhece, e a previsão de que "agora todos vão saber" falha em poucas semanas.

# rodar
## O mesmo mês, contado por três quadros
A equipe de Tereza dividiu a coluna em uma manhã. O que ela ganhou só aparece ao longo de semanas. Vale acompanhar um mês inventado, com números redondos, para ver **quando** cada forma de medir percebe um problema.

Chegam 2 pedidos por dia. A equipe conserta 2 por dia, e cada conserto leva um dia. O fiscal vistoria 2 por dia, no dia seguinte ao conserto. Tudo anda. No oitavo dia, metade das manhãs do fiscal passa a ser de outra secretaria. Ele vistoria 1 por dia, e ninguém avisa.

- **O quadro de três colunas** mostra "fazendo" crescendo um item por dia. Parece que a equipe perdeu ritmo.
- **O relatório mensal** soma o tempo do que terminou. Nos primeiros dias depois da mudança, quase nada aparece, porque os itens que saem ainda esperaram pouco.
- **O quadro com a coluna "espera vistoria"** tem 2 itens no sétimo dia, 3 no oitavo e 4 no nono. A coluna do conserto não muda.

```svg alt="Gráfico de fluxo acumulado com três linhas que sobem: chegados, consertados e acesos. A faixa entre consertados e acesos alarga a partir do oitavo dia" legenda="Leia na vertical: a altura de cada faixa é quantos itens estão naquele estado. Chegada e conserto sobem no mesmo passo. A vistoria passa a subir pela metade, e a faixa amarela engorda. Números inventados."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><text x="200" y="24" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">A faixa que engorda mostra a fila</text><polygon points="44,246 61,237 78,228 95,220 112,211 129,202 146,193 163,184 180,176 197,167 214,158 231,149 248,140 265,132 282,123 299,114 316,105 333,96 350,88 367,79 384,70 384,79 367,88 350,96 333,105 316,114 299,123 282,132 265,140 248,149 231,158 214,167 197,176 180,184 163,193 146,202 129,211 112,220 95,228 78,237 61,246 44,246" fill="#1f5a49"/><polygon points="44,246 61,246 78,237 95,228 112,220 129,211 146,202 163,193 180,184 197,176 214,167 231,158 248,149 265,140 282,132 299,123 316,114 333,105 350,96 367,88 384,79 384,145 367,149 350,154 333,158 316,162 299,167 282,171 265,176 248,180 231,184 214,189 197,193 180,198 163,202 146,211 129,220 112,228 95,237 78,246 61,246 44,246" fill="#7a6312"/><polygon points="44,246 61,246 78,246 95,237 112,228 129,220 146,211 163,202 180,198 197,193 214,189 231,184 248,180 265,176 282,171 299,167 316,162 333,158 350,154 367,149 384,145 384,246 367,246 350,246 333,246 316,246 299,246 282,246 265,246 248,246 231,246 214,246 197,246 180,246 163,246 146,246 129,246 112,246 95,246 78,246 61,246 44,246" fill="#23406a"/><polyline points="44,246 61,237 78,228 95,220 112,211 129,202 146,193 163,184 180,176 197,167 214,158 231,149 248,140 265,132 282,123 299,114 316,105 333,96 350,88 367,79 384,70" fill="none" stroke="#34d399" stroke-width="3"/><polyline points="44,246 61,246 78,237 95,228 112,220 129,211 146,202 163,193 180,184 197,176 214,167 231,158 248,149 265,140 282,132 299,123 316,114 333,105 350,96 367,88 384,79" fill="none" stroke="#facc15" stroke-width="3"/><polyline points="44,246 61,246 78,246 95,237 112,228 129,220 146,211 163,202 180,198 197,193 214,189 231,184 248,180 265,176 282,171 299,167 316,162 333,158 350,154 367,149 384,145" fill="none" stroke="#6aaeff" stroke-width="3"/><path d="M44 40V246H388" stroke="#94a3b8" stroke-width="2" fill="none"/><text x="48" y="54" font-size="15" fill="#a9b7c6" text-anchor="start">itens somados</text><text x="216" y="266" font-size="15" fill="#a9b7c6" text-anchor="middle">dias</text><path d="M333 105.19999999999999V158.0" stroke="#fff" stroke-width="3"/><text x="327" y="143.92000000000002" font-size="15" fill="#fff" text-anchor="end" font-weight="700">fila</text><text x="330" y="232" font-size="15" fill="#cfe2ff" text-anchor="middle" font-weight="700">acesos</text><text x="200" y="290" font-size="15" fill="#facc15" text-anchor="middle">Faixa amarela: à espera de vistoria.</text></svg>
```

Esse desenho se chama **diagrama de fluxo acumulado**. Ele conta, dia a dia, quantos itens já passaram por cada ponto. A altura entre duas linhas é a quantidade de itens naquele estado. Se os itens saem na ordem em que entraram, a distância na horizontal é o tempo que cada um passou ali. A relação entre as médias dessas grandezas é a lei de Little, com prova e condições em [aula:littleproc].

## A fila avisa sobre o futuro; o item pronto conta o passado
Quanto cada medida se atrasa? Dá para calcular. Conte os dias a partir da mudança e chame de $k$ o número de dias passados. Na véspera havia 2 itens à espera, e cada um aguardava um dia.

Depois de $k$ dias, entraram $2k$ na espera e saíram $k$. A fila tem $2 + k$ itens. Quem entra agora só sai depois de todos os que estão na frente, a 1 por dia. Vai esperar cerca de $2 + k$ dias.

E o item que sai hoje? Ele é o $k$-ésimo a sair desde a mudança. Antes dele havia os 2 da fila antiga. Por isso ele entrou quando tinham chegado $k - 2$ itens novos, ou seja, no dia $(k-2)/2$. Esperou $k - (k-2)/2 = 1 + k/2$ dias.

$$ \text{espera de quem sai} = 1 + \frac{k}{2} \qquad\qquad \text{espera de quem entra} = 2 + k $$

::: exemplo Dez dias depois
O serviço que acabou de ser vistoriado esperou 6 dias. O que acaba de entrar na coluna vai esperar 12. O relatório, que só conhece o primeiro, está dizendo a verdade sobre o passado e a metade da verdade sobre o que Lúcia deve responder ao telefone hoje.
:::

A conclusão não depende de os números serem estes. Sempre que uma etapa perde capacidade, o tempo de quem sai cresce mais devagar que o tempo prometido a quem entra. A contagem da coluna chega antes. É o melhor argumento para olhar a fila todos os dias e o relatório uma vez por mês.

## O que a idade permite prometer
A expectativa de prazo do desafio, 10 dias com chance de 85%, vale para um item que **começa** hoje. Lúcia recebe outra pergunta: "o poste da praça já está há 9 dias; quando fica pronto?". A resposta exige olhar para os serviços antigos que também passaram de 9 dias.

Na lista de 20, passaram de 9 dias os que levaram 10, 14, 19 e 26. De cada quatro, um terminou até o décimo. A chance de cumprir o prazo caiu de 85% para 25%, e ninguém errou nada no caminho.

| O item já tem | Quantos dos 20 passaram disso | Terminaram em até 10 dias | Dias que ainda faltaram, em média |
|---|---|---|---|
| 0 dia | 20 | 17 de 20 (85%) | 8,0 |
| 4 dias | 15 | 12 de 15 (80%) | 5,6 |
| 7 dias | 8 | 5 de 8 (63%) | 5,9 |
| 9 dias | 4 | 1 de 4 (25%) | 8,3 |
| 10 dias | 3 | nenhum | 9,7 |

Leia a última coluna de cima para baixo. No começo, a cada dia que passa o fim fica mais perto, como se espera. Depois de 7 dias, o contrário acontece: quanto mais velho o item, **mais** falta. Um item antigo não é um item novo que andou. Ele é, provavelmente, de outro tipo, e o que o prende não vai soltá-lo sozinho.

Essa é a razão de fundo para o quadro mostrar idade. A idade muda a previsão, e muda o que fazer. Aos 4 dias, espere. Aos 9, telefone.

::: limite Quatro serviços são quatro serviços
A linha de 9 dias tem quatro casos. "Vinte e cinco por cento" é uma frase precisa demais para tão pouco dado. A direção da tabela é o que se leva; os números, só depois de muitas dezenas de itens.
:::

## Montar o primeiro quadro em uma tarde
O roteiro abaixo é da aula. Os pontos em que há estudo por trás estão citados nas outras partes.

1. **Escolha um tipo de item (15 min).** Um serviço que alguém de fora reconheça como entrega. "Poste aceso" serve. "Comprar parafuso" é pedaço de um item.
2. **Marque o começo e o fim (20 min).** Escreva a frase: "começou quando..., terminou quando...". Discuta os casos estranhos agora. É aqui que os relatórios futuros serão honestos ou não.
3. **Liste tudo o que está aberto (40 min).** Telefone, abra a caixa de mensagens, ande até a oficina. A lista costuma ser maior do que se dizia.
4. **Faça a pergunta de Lúcia a cada item (30 min).** "Quem está com a mão neste, agora?" Se ninguém, "o que ele espera, e de quem?".
5. **Agrupe por ação (20 min).** Itens que pedem o mesmo telefonema ficam juntos. Cada grupo de duas ou mais respostas vira coluna. Os solitários ficam em "outra espera", com o motivo escrito no cartão.
6. **Escreva a regra de entrada de cada coluna (30 min).** Uma frase, com o porquê ao lado.
7. **Mostre a coluna a quem é dono da espera (20 min).** Antes de publicar. Pergunte o que falta no pedido para que essa pessoa consiga agir.
8. **Marque dez minutos por dia e uma data para rever (5 min).** Na conversa diária, comece pelo item mais velho da coluna mais próxima do fim.

O passo 8 tem uma ordem de propósito. Começar pelo fim do quadro põe na frente os itens em que falta pouco e que já custaram muito. Começar pela pessoa ("o que você fez ontem?") transforma a mesma reunião em prestação de contas.

::: experimento Meça o seu quadro antes de confiar nele
Durante duas semanas, uma vez por dia, sorteie três cartões e pergunte a quem cuida deles onde o item está **de verdade**. Anote quantos batem com a parede. Se de 30 cartões 27 batem, dá para decidir olhando o quadro. Se 18 batem, o quadro é uma história antiga. Anote também em que coluna estão os errados: quase sempre há uma transição que ninguém se lembra de registrar, e ela precisa de um gatilho melhor, não de uma bronca.
:::

# linhas
## Os seis elementos que o guia exige, preenchidos para a prefeitura
O guia de 2025 chama de **definição do fluxo** o entendimento comum que um grupo escreve sobre o próprio trabalho. Ele pede seis elementos no mínimo e diz que o quadro é a forma visível dessa definição [@guide2025]. A ordem de escrita não importa. A ausência de qualquer um importa.

| O que o guia pede | Como ficou na prefeitura | O que acontece quando falta |
|---|---|---|
| Quais são os itens | Um ponto de luz que alguém pediu para consertar | Entram "reunião" e "comprar fita", e a contagem perde sentido |
| Quando começa e quando termina | Começa na primeira visita; termina com a luz acesa e a vistoria aprovada | Cada pessoa mede um tempo diferente |
| Por quais estados passa | Conserto, espera peça, espera vistoria | A espera se esconde |
| Como a quantidade em andamento é controlada | A combinar; ver [aula:wip] | Todo pedido entra |
| Regras para mudar de estado | Modelo e data para "espera peça"; foto para "espera vistoria" | O cartão anda por opinião |
| Expectativa de prazo | 10 dias, em 85% dos casos | Cada morador ouve um prazo |

Duas mudanças dessa edição merecem nota. O texto ficou menos explícito sobre **como** controlar a quantidade em andamento, para dar mais liberdade. E saiu a frase que declarava o método imutável [@guide2025]. O guia do Scrum fez a escolha oposta e continua a se dizer imutável, como conta [aula:scrum]. São duas maneiras de proteger uma ideia: fechar o texto ou deixá-lo mudar.

## O começo e o fim decidem o número
Dag Sjøberg estudou uma empresa escandinava de software que trocou Scrum por Kanban em 2010. Ao apresentar o estudo, ele gasta um slide inteiro em uma definição. O tempo de entrega costuma ser contado do pedido do cliente até o uso. No estudo, foi contado do estado "próximo" ao estado "pronto para liberar", porque era o que o quadro registrava. E ele avisa: mesmo com dado objetivo, definições vagas levam pessoas a medir o mesmo fenômeno de modos diferentes [@sjoberg2025].

As duas pontas da vida do item ficaram fora: a espera antes de alguém escolhê-lo e a espera depois de pronto. Isso não invalida o estudo, que compara os dois métodos com a mesma régua. Só impede de ler o resultado como "o cliente passou a esperar metade".

Na prefeitura, há três começos possíveis: quando a moradora liga, quando o pedido é aceito e quando alguém vai ao poste. Cada um responde a uma pessoa. A moradora vive o primeiro. A equipe controla o último. **Escreva os dois** e publique os dois tempos com nomes diferentes. Escolher só o último e chamá-lo de "tempo de atendimento" é a forma mais comum de mentir sem dizer nada falso.

## Uma regra de passagem pode ajudar ou vigiar, e a frase é quase a mesma
"O cartão só entra em espera de peça com o modelo e a data do pedido." Essa regra nasceu para ajudar Renato. Em outra repartição, a mesma frase serviria para devolver pedidos e deixar Compras com a fila vazia.

Paul Adler e Bryan Borys propuseram, em 1996, uma distinção que resolve muita briga sobre burocracia. Regras escritas não são boas nem más por estarem escritas. Na lógica **coercitiva**, o procedimento existe para mostrar à chefia quem desobedeceu, e todo desvio é suspeito. Na lógica **habilitadora**, o procedimento ajuda quem trabalha a lidar com o imprevisto, e um desvio é sinal de que a regra precisa melhorar [@adler1996, p. 71]. Eles pedem também que a regra explique o próprio motivo e devolva a quem a usa informação sobre como está indo [@adler1996, p. 72].

| | Regra que vigia | Regra que ajuda |
|---|---|---|
| Texto | "Pedidos incompletos serão recusados." | "Para comprar hoje, Renato precisa do modelo e da data. O modelo está na placa do poste." |
| Quem escreveu | A chefia, para a equipe | Davi e Renato, juntos |
| O que um desvio provoca | Registro de falha | Uma pergunta: o que faltou na regra? |
| Quem vê a idade | A secretária, no relatório | Quem pode destravar, na parede |

O exemplo da indústria é brasileiro. Gustavo Bagni acompanhou a entrada de cartões em uma fábrica. Um dos trechos que ele registra diz que todas as pessoas receberam treinamento, e que elas entenderam as novas tarefas só como um meio de a gerência controlar o desempenho delas. Outro conta que alguém passava todo dia para verificar se as tarefas do kanban estavam sendo feitas do jeito certo [@bagni2019, p. 88-90]. O cartão era o mesmo da Toyota. A lógica era a outra.

## A cor é um alarme, e todo alarme erra de dois modos
O hospital pinta de vermelho quem passou do dobro da referência. A equipe de Tereza liga para Compras quando um item passa de 70% do prazo. As duas regras são **limiares**, e escolher um limiar é escolher entre dois erros: chamar atenção para o que se resolveria sozinho e deixar passar o que estava preso.

Com a lista de 20 serviços e o prazo de 10 dias, dá para medir. Chame de atrasado o que levou mais de 10 dias. São 3.

| O alarme toca quando a idade passa de | Vezes que toca | Atrasados pegos a tempo | Toques em itens que terminariam no prazo | Folga até o prazo |
|---|---|---|---|---|
| 4 dias | 15 | 3 de 3 | 12 de 15 | 6 dias |
| 7 dias | 8 | 3 de 3 | 5 de 8 | 3 dias |
| 9 dias | 4 | 3 de 3 | 1 de 4 | 1 dia |

Todas as linhas pegam os três atrasados. A diferença está no preço. Com 4 dias, a equipe corre atrás de 15 itens por causa de 3, e em um mês ninguém mais olha para a cor. Com 9, quase não há engano, e resta um dia para agir. Se Compras precisa de três dias para conseguir uma peça urgente, o alarme de 9 dias é preciso e inútil.

Então o limiar sai de uma conta para trás: **quanto tempo a ação de resgate demora?** Subtraia do prazo. O número que sobra é o mais tardio que ainda serve. Depois, veja quantos alarmes falsos a equipe aguenta. Setenta por cento ou o dobro da referência são pontos de partida, e não leis.

## Oitenta e cinco por cento, com vinte serviços, é um palpite educado
O desafio da primeira passada pegou o 17º de 20 serviços, que levou 10 dias, e prometeu 85%. Qual é a chance real de o **próximo** serviço caber em 10 dias? Ela não é conhecida. O que se pode calcular é quanto ela costuma variar.

::: teorema A cobertura do k-ésimo menor valor
Sejam $n$ durações independentes, vindas da mesma distribuição contínua, e $D_{(k)}$ a $k$-ésima menor. A probabilidade de uma nova duração não passar de $D_{(k)}$ é, em média, $k/(n+1)$.
:::
::: demonstracao
Junte a nova duração às $n$ antigas. São $n+1$ valores com a mesma distribuição e sem empate. Por simetria, a nova tem a mesma chance de ocupar qualquer uma das $n+1$ posições. Ela é menor que $D_{(k)}$ exatamente quando ocupa uma das $k$ primeiras. A chance é $k/(n+1)$.
:::

Com $k = 17$ e $n = 20$, a média é $17/21 \approx 81\%$, e não 85%. O desvio é pequeno. O espalhamento é que incomoda: a cobertura verdadeira só chega a 85% ou mais em cerca de 35% das vezes em que alguém faz essa conta com 20 serviços. A chance de ficar abaixo de 75% é de 22%.

| Usar o | Prazo na lista | Cobertura média | Chance de cobrir mesmo 85% |
|---|---|---|---|
| 17º de 20 | 10 dias | 81% | 35% |
| 18º | 14 dias | 86% | 60% |
| 19º | 19 dias | 90% | 82% |
| 20º, o maior | 26 dias | 95% | 96% |

As duas últimas colunas vêm da distribuição binomial: a cobertura do $k$-ésimo passa de $q$ quando, em $n$ tentativas com chance $q$, no máximo $k-1$ caem abaixo. A lista do exercício tem durações em dias inteiros, com empates, e a conta vale como aproximação.

Três usos disso na segunda-feira. Diga "cerca de 8 em cada 10" e não "85%", enquanto houver poucos itens. Refaça a conta a cada mês. E, se a promessa for a alguém que vai se machucar com o atraso, use um valor mais alto da lista, e não o do guia.

::: limite O que nenhuma estatística do quadro conserta
O teorema pede que o próximo item venha da mesma distribuição. Uma equipe que perdeu o fiscal na semana passada está em outra. A lista antiga continua exata e deixou de falar do presente.
:::

## Três verificações que cabem em um guardanapo
Um quadro é também um conjunto de estados com setas. Antes de colar a fita na parede, desenhe as setas e verifique:

1. **Cada item aberto está em um lugar, e em um só.** Se um poste pode esperar peça e vistoria ao mesmo tempo, ou são dois itens, ou falta uma regra de qual espera manda.
2. **De todo estado há um caminho até o fim.** "Aguardando definição" costuma não ter saída. Se ninguém sabe dizer o que tira um cartão dali, a coluna é um arquivo com nome bonito.
3. **Toda espera tem um nome de pessoa.** "Compras" é um setor. "Renato, e na falta dele Joana" é alguém para quem se telefona.

Também precisa existir uma saída para o que **não** será feito. Um pedido cancelado que fica no quadro envelhece para sempre, estraga a idade média e esconde os vivos.

# quebre
## A meta que punia o hospital por atender quem esperava
O relatório bonito da primeira passada tem um parente famoso, com milhões de pessoas dentro.

Na Inglaterra, o serviço público de saúde promete iniciar o tratamento em até 18 semanas. Até 2015, a cobrança usava também o tempo de quem **já tinha sido tratado**: uma fração alta dos tratamentos do mês precisava ter esperado menos de 18 semanas. Pense em um hospital com 100 vagas de cirurgia no mês e uma fila em que alguns já esperam há 25 semanas. Cada um desses que ele operar conta como falha. Cada pessoa com 10 semanas de espera conta como acerto. A maneira segura de cumprir a meta é deixar os atrasados onde estão.

Em junho de 2015, o governo aceitou a recomendação de abandonar as metas sobre tratamentos concluídos e manter uma só: a parcela dos que **ainda esperam** dentro das 18 semanas. O relatório oficial diz o motivo com franqueza. As metas antigas penalizavam os hospitais por tratar pacientes que tinham esperado mais de 18 semanas [@nhs2016, p. 6].

É a troca da média do concluído pela idade do aberto, feita por um sistema inteiro. Ela não acabou com a fila. Em março de 2016, 91,5% dos que esperavam estavam dentro do prazo, um pouco abaixo da meta, e a lista passava de 3,5 milhões de pessoas [@nhs2016, p. 1]. Uma medida melhor tira o incentivo de esquecer os antigos. Ela não opera ninguém.

E a nova medida também pode ser enganada. Uma parcela melhora quando o denominador cresce: muitos pedidos novos, todos com poucos dias, fazem subir a fração "dentro do prazo" enquanto os antigos continuam parados. Por isso o quadro da prefeitura mostra o item mais velho, pelo nome, e não só a porcentagem.

## Quando a lista vira meta, alguém mexe na lista
Catorze anos antes, o tribunal de contas britânico tinha investigado outro defeito. Nove organizações do NHS haviam feito ajustes indevidos em suas listas de espera. A auditoria recomendou examinar com mais atenção os lugares em que mais de 10% dos pacientes estavam "suspensos" e mais de 2% esperavam há mais de um ano. Treze organizações cumpriam os dois critérios naquele momento [@nao2001].

O critério dos suspensos merece ser copiado. Uma lista com uma saída lateral sem dono, onde o relógio para, é o lugar para onde vão os casos incômodos. Em um quadro, essa saída se chama "pausado", "aguardando retorno" ou "bloqueado". A coluna em si é legítima. O sinal de alerta é ela **crescer** enquanto os números oficiais melhoram.

Faça a verificação dos auditores no seu quadro: que fração dos itens está em um estado em que ninguém conta o tempo? Se passar de um em cada dez, leia os cartões um por um. O corte de 10% é deles, para hospitais; use como ponto de partida.

Não conseguimos abrir o relatório completo, só o resumo oficial. Por isso não contamos aqui como cada lista foi alterada.

## O hospital brasileiro melhorou. Foi o quadro?
A tese de Nara Silveira oferece a maior base de dados que encontramos sobre um quadro com cores no Brasil: 13.637 prontuários de cinco unidades de um hospital universitário, de agosto de 2018 a setembro de 2022. No serviço de pronto atendimento, a permanência média era de 14,2 dias antes do quadro e passou a 7,7 [@silveira2024, p. 47-48].

Quase metade. A tentação de escrever "o Kanban cortou a internação pela metade" é grande. A própria tese traz os motivos para não fazer isso.

- **A porta mudou.** O pronto atendimento deixou de receber quem chegava por conta própria e passou a receber só pacientes encaminhados, o que diminuiu a demanda [@silveira2024, p. 48 e 58].
- **Houve uma pandemia no meio.** Os leitos dessa unidade foram usados para covid-19, e os hospitais evitavam internações longas por medo de contágio [@silveira2024, p. 58].
- **Não há comparação.** Nenhum hospital parecido, sem quadro, foi acompanhado no mesmo período.
- **O "antes" é um número só.** Sem a série de meses anteriores, não dá para saber se a permanência já vinha caindo.

A tese é honesta em descrever isso e fala em melhora "significativa" sem apresentar um teste para a comparação com o período anterior. O que ela sustenta com firmeza é menos vistoso e mais útil: o quadro mostrou diferenças enormes entre unidades. Na traumatologia, 67% das internações couberam no tempo de referência. Na clínica médica, menos de 10% [@silveira2024, p. 47]. A mesma cor vermelha pode dizer "esta pessoa ficou presa" em um lugar e "a referência não serve para estes pacientes" em outro.

Débora Petry tinha feito, em 2016, a pergunta que costuma vir antes. O quadro foi **mesmo** implantado? Dos 12 hospitais da primeira etapa de um programa federal, ela estudou sete. Um tinha o quadro por inteiro, quatro em parte, um de modo insatisfatório e um não tinha [@petry2016, p. 8]. Entre os fatores que atrapalharam, aparecem direção pouco interessada, falta de pessoal, controle manual, fluxos sem definição e resistência de profissionais. No hospital que foi mais longe, quem preenche a pendência do paciente é a médica ou o médico, e a prescrição só se encerra com isso feito [@petry2016, p. 100].

Esse detalhe vale por um capítulo. O registro foi preso a um ato que já acontecia todo dia. Ninguém precisava **lembrar** do quadro.

## Quem escolhe o próximo cartão tende a escolher o pequeno
O relatório que só conta o que terminou dá um motivo para fechar os itens rápidos. Existe um segundo motivo, que não depende de chefia nenhuma.

Christoph Matthies acompanhou uma turma de engenharia de software que usou Scrum em quatro ciclos e Kanban na semana final. Dezoito das 22 pessoas responderam a uma pesquisa. Elas gostaram: citaram eficiência e autonomia. Entre os pontos ruins, apontaram dois que interessam aqui: o time só trabalhava em itens pequenos, enquanto os grandes ficavam esquecidos, e a carga se dividia mal. O registro da ferramenta confirmou o segundo ponto [@matthies2018, p. 5].

É uma turma, em uma semana, no fim do projeto, quando sobram mesmo consertos pequenos. O mecanismo, porém, aparece em qualquer quadro. Cada pessoa que termina olha a coluna de entrada e puxa algo que possa acabar. A escolha é sensata para quem escolhe e ruim para o conjunto. O item grande perde todas as comparações, um dia depois do outro.

O quadro não resolve isso sozinho, e a idade ajuda. Um item que ninguém puxou há três semanas chama atenção na coluna de entrada, se ela também mostrar dias. A regra de passagem completa o serviço. Na prefeitura, ela poderia dizer: "a cada três cartões puxados, um é o mais velho da entrada". A proporção é uma escolha da equipe, e deve estar escrita.

## O que a pesquisa em software sabe, e com que força
Quatro pesquisadores brasileiros reuniram 20 estudos sobre Kanban em software e combinaram as evidências com um método que dá menos peso a estudos fracos. Quatro benefícios saíram com mais confiança: visibilidade do trabalho, controle das atividades, fluxo e tempo até a entrega. O que mais condiciona o resultado é a cultura da organização [@santos2018].

Duas ressalvas. A primeira é dos autores: o resultado pede cautela, porque estudos podem ter ficado de fora e quem resume uma pesquisa pode carregar a própria opinião para o resumo. A segunda é desta aula. "Kanban melhora a visibilidade" é quase uma tautologia: pôr o trabalho em um quadro o torna visível. A pergunta difícil é o que as pessoas fazem com o que passaram a ver.

O estudo de Nilay Oza e colegas entra exatamente aí. Um time de oito pessoas trabalhou sete semanas, respondendo ao mesmo questionário a cada iteração. No começo, o quadro pesou bastante na comunicação. Depois, à medida que as pessoas se conheciam, elas passaram a falar direto. Um participante disse que o quadro dava alguma estrutura e que o time preferia perguntar em voz alta. A colaboração, por sua vez, despencou no meio do projeto, sem relação demonstrada com o quadro [@oza2013, p. 126-128]. Os autores tratam tudo isso como proposições, e não como hipóteses testadas.

A leitura prática contraria um hábito. Se o quadro perdeu importância porque o time conversa, isso pode ser saúde. Se perdeu porque está desatualizado, é doença. Cobrar o preenchimento nos dois casos trata só o segundo, e mal.

E o número mais citado? Sjøberg e colegas analisaram cerca de 12 mil itens de uma empresa com dez times que saiu do Scrum e foi para o Kanban. O tempo de entrega caiu quase à metade, e a quantidade de defeitos, 10% [@sjoberg2025]. É o melhor dado de comparação que encontramos, e é de **uma** empresa, em que a mudança veio de uma vez, sem grupo que ficasse no método antigo. Nas entrevistas, as pessoas contaram que as caixas de tempo pareciam artificiais ali, porque chegavam defeitos e pedidos de suporte sem hora marcada. Talvez o resultado diga menos sobre dois métodos e mais sobre qual combina com trabalho que não se deixa agendar.

::: debate Se todo mundo relata melhora, por que tanta cautela?
**A favor de confiar.** Os relatos vêm de países, setores e pesquisadores diferentes, e apontam na mesma direção. O mecanismo é plausível.

**A favor de duvidar.** Quem adota um quadro costuma estar em crise, e crises tendem a passar sozinhas: o tempo voltaria a cair mesmo sem o quadro. Equipes em que não funcionou não escrevem artigo. E quase sempre outras mudanças vieram junto.

**A posição desta aula.** A visibilidade pode ser dada como certa e é barata. Prazos menores são uma hipótese boa para testar na sua equipe, com a data de início anotada e o tempo anterior guardado.
:::

## Visível para quem? O paradoxo da transparência
Ethan Bernstein estudou a segunda maior fábrica de celulares do mundo, na China. As linhas ficavam lado a lado, abertas, para que gerentes vissem e aprendessem. Ele fez um experimento de campo com linhas que ganharam um pouco mais de privacidade para o grupo. O desempenho delas melhorou, e a melhora se manteve [@bernstein2012].

A explicação veio de pessoas infiltradas entre os operários. Eles conheciam jeitos melhores e mais seguros de fazer o serviço, e os escondiam quando aparecia uma chefia. Explicar uma novidade a quem passa custa mais do que fingir que ela não existe. Nas palavras do autor, o que os gerentes viam era uma encenação [@nobel2013].

O mesmo Toyota que deu origem ao cartão recomenda controle visual para que nenhum problema se esconda, e o texto da escola de negócios lembra a contradição [@nobel2013]. As duas coisas convivem se separarmos o que fica à vista. **O quadro mostra o item. A cortina protege a pessoa.** O estado de um poste pode ser público. "Davi fez três consertos e Lia fez cinco" muda o que Davi vai registrar amanhã.

Sinais de que o quadro virou vitrine: cartões movidos cinco minutos antes da reunião; nenhum item bloqueado, nunca; itens grandes divididos em pedaços para que sempre haja um "feito"; a coluna do fim cheia na sexta-feira. Diante deles, pergunte o que acontece, nesta equipe, com quem mostra um atraso.

O autor não generaliza. Ele diz que o que valeu ali não vale necessariamente em outro lugar, e que o recado é sobre a corrida para enxergar tudo ter efeitos que ninguém quis [@nobel2013].

## Trocar a parede por uma tela muda mais do que o lugar
Muita equipe começa com fita e papel e passa para um programa. O programa guarda datas, serve a quem trabalha de longe e faz as contas desta aula sozinho. O que se perde é difícil de perceber antes.

O controle de tráfego aéreo é o caso mais estudado. Cada voo é representado por uma tira de papel. Wendy MacKay passou quatro meses com uma equipe em Paris e comparou oito salas de controle na França e nos Países Baixos. Várias tentativas de automatizar o trabalho tinham falhado porque as equipes não largavam o papel. A conclusão dela é que não se sabe o bastante sobre o que as tiras fazem para eliminá-las com segurança. Em lugar de trocar o papel pela tela, ela sugere manter a tira e ligá-la ao computador [@mackay1999].

Um pronto-socorro que trocou o quadro branco por um eletrônico deixou medir a perda. Ann Bisantz e colegas compararam fotos de um com telas do outro. As categorias de informação eram parecidas. O que mudou foi a frequência: as anotações que serviam para **coordenar** o tratamento apareciam muito mais no quadro escrito à mão. Copiar os campos do sistema antigo não foi suficiente para manter o modo de trabalhar [@bisantz2010].

Há uma explicação que combina com os dois casos, e ela é nossa. No papel, qualquer pessoa escreve qualquer coisa em qualquer canto. "Ligar depois das 14h" cabe. No programa, só cabe o que alguém previu. O campo livre existe, e fica a três cliques de distância.

Para quem vai mudar, três providências baratas. Fotografe a parede por duas semanas e liste tudo o que as pessoas escreveram **fora** dos campos. Reserve um lugar visível no cartão digital para uma frase livre. E mantenha uma tela grande ligada onde a conversa acontece, porque um quadro que cada pessoa abre sozinha perde a parte em que todos olham para o mesmo ponto.

## Mostrar a fila muda quem trabalha nela
Se esconder atrapalha e expor demais também, o que dizem os experimentos sobre **filas** à vista?

Masha Shunko, Julie Niederhoff e Yaroslav Rosokha puseram pessoas para atender filas em laboratório. Quem não enxergava bem o tamanho da fila atendia mais devagar. E uma fila única para todos também deixava o atendimento mais lento do que filas separadas, em parte porque a responsabilidade se dilui. A forma de pagamento podia reduzir ou até inverter o efeito [@shunko2018].

Hui Song, Anita Tucker e Karen Murrell viram algo parecido em um pronto-socorro. Quando cada médica ou médico passou a ter os próprios pacientes, em vez de todos retirarem de uma fila comum, a permanência caiu 17%, e a espera, 9%. As entrevistas sugerem que cada um passou a cuidar mais ativamente do caminho de seus pacientes [@song2015].

A teoria das filas, sozinha, diria o contrário: juntar filas reduz a espera. Ela supõe que a velocidade de quem atende não depende do desenho. Pessoas não são assim. Para o quadro, a lição é de nome: uma coluna de espera com dono anda mais que uma coluna de todos. O cuidado também é claro. Quem acelera porque a fila está à vista pode estar cortando uma conversa que o paciente precisava ter.

## O morador também olha
Boston tem um aplicativo em que as pessoas pedem consertos, inclusive de iluminação. Ryan Buell, Ethan Porter e Michael Norton aproveitaram uma mudança nele. Quem recebeu fotos do serviço sendo feito enviou 60% mais pedidos nos 13 meses seguintes, em mais categorias, do que quem não recebeu. Em outro estudo, moradores que viram um site com os pedidos e os consertos passaram a confiar 14% mais no governo. Mas, quando o site mostrava também a pilha crescente de pedidos sem solução, o ganho desaparecia [@buell2021].

Para Tereza, há duas leituras, e as duas são defensáveis. Uma: publique as fotos e guarde a fila. Outra: se a confiança só existe enquanto a fila está escondida, ela é frágil, e o morador da praça já sabe que a luz está apagada. O estudo mede confiança, e não se o governo a merece. A decisão de mostrar é ética antes de ser de comunicação, e fica melhor quando a fila publicada vem com a resposta a "e o que vocês vão fazer?".

## O trabalho que nunca vira cartão
Lúcia atende telefone, acalma moradores, percebe que três queixas são do mesmo poste. Nada disso está no quadro. No fim do ano, alguém compara cartões e conclui que ela produz menos que Davi.

O quadro mostra o que tem forma de item. Escapam dele o cuidado, a prevenção, a ajuda a quem está aprendendo, a conversa que evitou um pedido. Quanto mais o quadro ganha prestígio, mais o que está fora parece não existir. Esta observação é da aula, e a defesa é modesta: escreva embaixo do quadro uma linha com o que ele não mostra, e nunca o use para avaliar uma pessoa.

Pelo mesmo motivo, observe quem **mantém** a parede em dia. Se for sempre a mesma pessoa, a manutenção é trabalho dela, e merece hora e nome.

## Arrumar o quadro sem apagar a história nem parar o time
Seis meses depois, o quadro de Tereza tem 84 cartões abertos. Quarenta e sete não se mexem desde a chuva de março. São restos de dois planos: um mutirão que perdeu a verba e um inventário de postes que ficou pela metade.

Tereza quer apagar tudo na sexta e começar limpa na segunda. Lúcia pede que não. "Tem morador que me liga com o número do pedido." Davi tem outro receio: "vou perder dois dias arrumando ferramenta, com poste apagado". E o plano antigo tem dono, Anselmo, que hoje trabalha em outra secretaria e o montou com cuidado.

Cada um protege uma coisa verdadeira: a clareza, a memória, o tempo do conserto e o respeito por um trabalho anterior.

| Saída | A favor | Contra |
|---|---|---|
| Apagar e recomeçar | Quadro limpo na segunda | O morador liga, e o pedido dele nunca existiu |
| Cada pessoa arruma os seus | Ninguém decide por ninguém | Quem tem mais cartões tem menos tempo; em um mês, sobram os mesmos |
| Fechar o plano velho com motivo e vínculo, e abrir o novo ao lado | A história fica, e o time não para | Dois formatos convivem por um mês |

Ficou a terceira. Na prática da autora, ela tem quatro regras.

1. **Fechar não é apagar.** Cada cartão sai com um motivo e um caminho: "encerrado em 2 de setembro; a verba do mutirão acabou; o poste está no pedido 311". Quem chega por um número antigo encontra o novo.
2. **O que está andando não se mexe.** Os 19 cartões em conserto ou à espera terminam como começaram. Se Davi quiser passar um deles ao formato novo, passa. A regra nova vale para cartão novo.
3. **Avisar antes, em poucas linhas.** "Na segunda, os cartões parados de dois planos serão fechados, com o motivo escrito. Os que estão em andamento não mudam. Cartões novos usam o modelo novo. Se um dos fechados ainda importa, diga até sexta, e ele fica. Dúvidas, com Tereza."
4. **Encerramento por arrumação não conta como entrega.** Ele tem uma etiqueta própria. Sem ela, o gráfico de setembro mostraria mais de 40 consertos em um dia, e alguém cobraria outubro por isso.

Antes do aviso, Tereza telefonou a Anselmo. "Vou encerrar o que ficou do inventário. O que ali ainda vale?" Ele apontou seis postes perto de uma escola. Seis cartões voltaram à vida por causa de uma ligação de cinco minutos.

O cuidado com o aviso tem um dado interessante a favor, vindo do software livre. Um programa chamado Stale fecha sozinho as contribuições paradas. Um estudo com 20 projetos grandes viu o lado bom: nos primeiros meses, a pilha diminuiu, e o que era analisado andou mais rápido. E viu o outro: o número de colaboradores ativos **caiu** de forma considerável depois da adoção [@khatoonabadi2023]. Os autores concluem que confiar só no programa pode afastar gente. Lemos o resumo. O estudo compara antes e depois, e outra coisa pode ter mudado junto. A nossa leitura: quem recebe um "fechado por inatividade" de uma máquina entende que ninguém leu.

**O preço da escolha.** Por quatro semanas, houve dois jeitos de escrever um cartão na mesma parede, e uma estagiária perguntou qual era o certo. Foi confuso, e coube em uma resposta. Dois dias sem consertar poste não caberiam.

::: exercicio Quarenta cartões velhos
Você herdou um quadro com 40 cartões parados, de uma colega que mudou de área. Escreva o aviso, em até seis linhas, a pergunta que faria a ela e a frase do relatório do mês.
:::
::: solucao
Aviso: o de Tereza serve de medida. Pergunta: "do que ficou aqui, o que você não deixaria morrer?". Relatório: "Concluímos 14 pedidos. Encerramos outros 33 por arrumação, sem execução: 21 perderam o sentido e 12 foram unidos a pedidos ativos. Sete voltaram à fila".

**Correção, de 0 a 5.** O aviso diz o que muda, o que não muda e até quando reclamar (2). Consulta quem criou o plano antes de fechá-lo, sem tratá-lo como erro (1). Todo cartão fechado tem motivo e destino (1). O relatório separa arrumação de entrega (1).
:::

**Um degrau acima.** Quem é principal pergunta por que 47 cartões puderam morrer sem que ninguém notasse, e combina uma data de validade para o próximo plano. Uma diretora reconhece ali a própria assinatura: os dois planos perderam a verba em reuniões dela, e ninguém avisou a parede. Encerrar um plano em voz alta é trabalho de quem o abriu.

## Quando não montar um quadro
- **Um item por vez, do começo ao fim, por uma pessoa só.** Não há espera a mostrar.
- **Itens que duram minutos.** Uma central de emergência precisa de despacho em tempo real. Quando o cartão fica pronto, o caso acabou.
- **Quando a fila já é conhecida e ninguém pode agir.** Se o fiscal só vem uma vez por mês por lei, desenhar a espera por seis meses produz desânimo. Leve o fato a quem muda a lei.
- **Para vigiar.** Se o pedido é "quero ver o que cada um está fazendo", o quadro dará o que se pede: uma encenação.
- **Quando há risco com dados pessoais.** Nome de paciente, de aluno ou de quem deve não fica em parede. Use um código e guarde a chave. Em caso de dúvida sobre a lei de proteção de dados, fale com a pessoa encarregada na sua organização.

# agora
## Para segunda-feira: uma página ao lado do quadro
O quadro mostra os itens. Esta página, presa ao lado, mostra o acordo. Está preenchida para a prefeitura fictícia; troque o conteúdo e mantenha as perguntas.

| Pergunta | Resposta de hoje | Quando rever |
|---|---|---|
| O que é um item? | Um ponto de luz que alguém pediu para consertar | Se entrar um pedido que não cabe |
| Quando começa? | Na primeira visita ao local | A cada seis meses |
| Quando termina? | Luz acesa e vistoria aprovada | A cada seis meses |
| O que cada coluna espera, e de quem? | Peça: Renato, e na falta dele Joana. Vistoria: o fiscal da semana | Quando mudar alguém |
| O que precisa ser verdade para entrar? | Peça: modelo e data. Vistoria: foto | Quando um cartão voltar |
| Com que idade a equipe age? | 7 dias. Lúcia telefona | Todo mês, com a lista nova |
| O que dizemos a quem pede? | "Cerca de 8 em cada 10 terminam em 10 dias" | Todo mês |
| O que este quadro não mostra? | Atendimento ao telefone, ronda preventiva, treinamento | A cada seis meses |
| Para que ele nunca será usado? | Comparar pessoas | Nunca |

A penúltima e a última linha são as que mais protegem o quadro. Escreva-as no primeiro dia, quando ninguém ainda tem motivo para discordar.

## A conversa de dez minutos, com as palavras
Comece pela coluna mais perto do fim e pelo cartão mais velho dela. Quatro perguntas, na mesma ordem:

1. O que está nesta coluna há mais tempo?
2. O que ele espera, e quem pode agir?
3. Quem faz isso hoje, e até que horas?
4. Há algum cartão no lugar errado?

Uma frase útil para a chefia que aparece: "hoje a conversa é sobre os postes; sobre as pessoas, conversamos em particular". Outra, para quem vê o próprio nome em uma fila: "o cartão parou aqui, e queremos saber o que faltou da nossa parte".

## Exercícios
::: exercicio 1. Básico: ler etiquetas
Uma secretaria de escola tem estas colunas: "novo", "em análise", "pendente", "concluído". Em qual delas um item pode estar parado sem que ninguém saiba por quê? Proponha a mudança mínima.
:::
::: solucao
Em "em análise" e em "pendente". A primeira mistura quem está sendo analisado com quem espera a vez. A segunda diz que algo falta, sem dizer o quê nem de quem.

Mudança mínima: trocar "pendente" por duas colunas com dono, "espera documento da família" e "espera assinatura da direção", e pedir que "em análise" só tenha itens com alguém trabalhando agora. "Novo" passa a guardar os que aguardam a vez. São cinco colunas, e cada uma pede uma ação diferente.
:::

::: exercicio 2. Básico: qual tempo é este?
Uma equipe registra: pedido em 3 de março, início em 10 de março, espera de peça de 12 a 20 de março, fim em 22 de março. Hoje é 25 de março. Calcule o tempo que a moradora esperou, o tempo de ciclo pelo guia, com o início em 10 de março, e a fração do ciclo em que o item ficou parado. Existe idade para este item?
:::
::: solucao
A moradora esperou de 3 a 22 de março: 19 dias. O tempo de ciclo vai de 10 a 22: 12 dias. A espera de peça tomou 8 dos 12, ou 67%. Idade não existe mais, porque o item terminou.

Repare que 7 dos 19 dias da moradora ficaram antes do início e não aparecem em nenhuma medida do quadro. Se o relatório disser "12 dias", diga de quem são esses 12.
:::

::: exercicio 3. Intermediário: a coluna vale o que custa?
Uma equipe pensa em dividir "em revisão" em "revisão técnica" e "revisão de texto". Hoje, quando a coluna enche, ela sempre chama Ana, que faz as duas. Use o teorema da partição para decidir. O que mudaria a resposta?
:::
::: solucao
Se a ação é a mesma para as duas partes, chamar Ana, a divisão não muda a decisão e vale zero. Como mover cartões custa, não divida.

Muda se a ação passar a depender do grupo: Ana faz só o texto e Bruno a parte técnica; ou a equipe pode adiantar a revisão de texto por conta própria. Também muda se a divisão servir a outra decisão, como descobrir se vale treinar mais alguém. Nesse caso, uma contagem de duas semanas responde, sem coluna permanente.
:::

::: exercicio 4. Intermediário: a fila que avisa
Use o modelo do mês inventado. A capacidade do fiscal cai de 2 para 1 por dia. Em que dia, contado a partir da mudança, o item que **sai** terá esperado 5 dias? Quanto esperará quem **entra** nesse mesmo dia? E se a equipe só agir quando o relatório mostrar 5 dias, quantos itens haverá na fila?
:::
::: solucao
A espera de quem sai é $1 + k/2$. Ela chega a 5 em $k = 8$. Quem entra nesse dia espera $2 + 8 = 10$ dias. A fila tem $2 + 8 = 10$ itens.

Se a regra fosse agir quando a coluna passasse de 5 itens, a equipe agiria em $k = 4$, quatro dias antes e com 6 itens em vez de 10. Para esvaziar o que se acumulou, o fiscal precisa fazer mais de 2 por dia por algum tempo; voltar a 2 só impede a fila de crescer.
:::

::: exercicio 5. Avançado: quantos itens para prometer?
Quantos serviços concluídos são necessários para que o **maior** deles cubra 85% dos próximos com pelo menos 90% de confiança? Deduza a fórmula.
:::
::: solucao
O maior de $n$ valores deixa de cobrir uma fração $q$ dos futuros exatamente quando todos os $n$ ficaram abaixo do ponto que marca a fração $q$. Isso tem chance $q^n$. Queremos $1 - 0{,}85^n \ge 0{,}90$, ou $0{,}85^n \le 0{,}10$. Então $n \ge \ln 0{,}10 / \ln 0{,}85 \approx 14{,}2$: são 15 serviços.

Três comentários valem pontos. A promessa feita com o maior valor é segura e longa: na lista da aula, 26 dias. Um único serviço excepcional a define. E a conta supõe que os 15 e os próximos vêm do mesmo mundo.
:::

::: exercicio 6. Avançado: a idade média que melhora sozinha
Na primeira semana, o quadro tem 10 itens com idade média de 12 dias. Na segunda, chegam 20 pedidos novos, nenhum item termina, e a chefia comemora: "a idade média caiu". Os novos têm, em média, 3 dias. Calcule a nova média e proponha duas medidas que não caiam nesse truque.
:::
::: solucao
Os 10 antigos agora têm 19 dias em média. A nova média é $(10 \cdot 19 + 20 \cdot 3)/30 = 250/30 \approx 8{,}3$ dias. Caiu de 12 para 8,3 sem que nada andasse.

Medidas melhores: a idade do item mais velho, que subiu sete dias; e a **quantidade** de itens acima do limiar de ação, e não a fração. A soma das idades também serve: foi de 120 para 250. Uma medida de fila que melhora quando a fila cresce não deveria ir a relatório.
:::

::: exercicio 7. Avançado: leia o estudo como quem o avalia
Um folheto afirma: "hospital reduz internação de 14,2 para 7,7 dias com quadro Kanban". Você tem os fatos relatados nesta aula sobre a tese. Liste três explicações rivais, diga que dado separaria cada uma e escreva a frase que você assinaria.
:::
::: solucao
(1) **A entrada mudou.** Pacientes encaminhados podem ser diferentes dos que chegavam sozinhos. Dado: gravidade e diagnóstico na entrada, antes e depois. (2) **A pandemia encurtou internações.** Dado: a permanência no mesmo período em hospitais parecidos, sem quadro. (3) **A queda já vinha.** Dado: a série mensal dos dois anos anteriores.

Uma quarta, menos lembrada: altas mais cedo com volta do paciente. Dado: reinternação em 30 dias.

Frase defensável: "a permanência nessa unidade era menor no período com o quadro; outras mudanças grandes aconteceram junto, e o estudo não permite dizer quanto se deve a ele". Vale ponto extra para quem notar que o quadro ainda pode ser recomendado: é barato, e mostrou onde as referências de tempo não servem.
:::

::: exercicio 8. De qualificação: o quadro perfeito da central de matrículas
**O caso, fictício.** Uma rede de escolas técnicas tem uma central de matrículas com nove pessoas. Há dez meses ela usa um quadro digital com 14 colunas. A diretora quer levar o modelo a outras seis centrais e pede um parecer. Os dados:

- tempo médio dos pedidos concluídos no mês: 4,1 dias, contra 6,3 há dez meses;
- pedidos abertos: 210, contra 95 há dez meses;
- idade média dos abertos: 17 dias; não existe o número antigo;
- 62 dos abertos estão na coluna "aguardando família", que não tem prazo nem dono;
- a coluna "aguardando família" foi criada há oito meses;
- a pesquisa de clima mostra satisfação de 8,1 em 10;
- três pessoas da equipe pediram transferência; duas citaram "o painel da sala da diretora";
- o painel mostra quantos cartões cada pessoa concluiu por dia;
- a procura por matrículas cresceu 10% no período.

Escreva um parecer de até duas páginas: o que os dados permitem dizer, o que não permitem, o que você recomenda e o que faria mudar de ideia.
:::
::: solucao
**O que os dados permitem.** O tempo dos concluídos caiu 35%, e a pilha de abertos mais que dobrou com uma procura só 10% maior. As duas coisas juntas têm uma leitura provável: a central conclui os pedidos rápidos e deixa os outros. A idade média dos abertos, quatro vezes o tempo dos concluídos, combina com isso. Trinta por cento dos abertos (62 de 210) estão em uma coluna sem relógio nem dono, criada pouco depois do quadro. É o sinal que os auditores britânicos procuravam.

O painel por pessoa dá o motivo. Quem é contado por cartões concluídos escolhe cartões fáceis. As duas menções nos pedidos de transferência apontam na mesma direção.

**O que os dados não permitem.** Dizer que o quadro piorou o serviço: não há idade antiga dos abertos, nem outra central para comparar. Dizer que a equipe engana: "aguardando família" pode ser verdade em todos os 62. Confiar no 8,1: a nota pode conviver com medo de responder.

**Recomendação.** Não copiar ainda. Em seis semanas: (1) desligar a contagem por pessoa hoje, porque é barato e reversível; (2) ler os 62 cartões um por um e dar a cada um uma ação, um dono e uma data, ou encerrá-lo com aviso à família; (3) publicar juntos o tempo dos concluídos, a idade do mais velho e a quantidade acima de 15 dias; (4) reduzir as 14 colunas às que mudam uma decisão, com a equipe escolhendo; (5) contar também o tempo desde o primeiro contato da família.

**Outra resposta defensável.** Levar já às outras centrais uma versão mínima, sem painel por pessoa e com a idade do mais velho em destaque, e usar a comparação entre centrais como experimento, com ordem de entrada sorteada. É mais rápido e gera a evidência que falta. O risco é espalhar um defeito que ainda não se entende.

**O que mudaria a opinião.** Se a leitura dos 62 mostrar que quase todos são famílias que desistiram, o problema é de encerramento, e o quadro vai melhor do que parece. Se as idades antigas forem recuperadas do sistema e já fossem de 17 dias, a tese dos rápidos enfraquece.

**Como corrigir.** Dois pontos por pôr lado a lado concluídos e abertos; dois por desconfiar da coluna sem relógio; dois por ligar o painel por pessoa ao comportamento sem acusar a equipe; um por notar a falta do "antes"; um por separar pedido e início; dois por uma recomendação com prazo e reversível. Quem escreve só "treinar a equipe no método" fica com no máximo dois. Quem recomenda copiar por causa dos 4,1 dias não passa.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Mostrar a idade no cartão muda o que as equipes fazem com os itens mais velhos?

**Método.** Dez equipes que já usam um quadro digital. Em metade delas, sorteada, a idade em dias aparece no cartão por oito semanas. Depois, troca. A posição e as regras do quadro não mudam.

**Dado.** Do registro da ferramenta: idade de cada item aberto por dia, e o intervalo entre o item passar do limiar e a primeira ação registrada. Uma pergunta semanal a cada pessoa: "você sentiu pressa por causa do quadro?".

**Análise.** Compare a mesma equipe com e sem a idade visível. O resultado principal é um só, escolhido antes: a mediana do intervalo até a primeira ação.

**Ameaças à validade.** Quem viu a idade por oito semanas pode continuar a procurá-la depois. Equipes que aceitam participar já se importam com o assunto. E a ação registrada pode ser um comentário vazio: leia uma amostra às cegas, sem saber de que fase veio.

**Ética.** As chefias não recebem dados por pessoa, e isso é escrito no convite. Com dez equipes, um resultado nulo diz pouco; combine antes que ele será publicado assim mesmo.

# lembrar
## O que está em disputa hoje
::: debate Um quadro sem limite ainda é Kanban?
Para Hopp e Spearman, não. O que faz um sistema ser puxado é um limite explícito para a quantidade em andamento; o cartão, o painel e a cor são meios [@hopp2004]. O guia de 2025 concorda no essencial, pois exige que a quantidade seja controlada, e deixa livre a forma [@guide2025].

Nas seis startups da pesquisa de São Carlos, ninguém usava limite formal; havia acordos de boca [@santos2022, p. 48]. Nos hospitais brasileiros, o nome designa um quadro de idades. Pela definição estrita, nada disso é Kanban. Pela prática, é o que o nome significa para quem o usa todo dia.

A posição desta aula: a palavra pode ficar com quem quiser. A pergunta que importa é se alguém deixa de começar algo por causa do quadro. Se a resposta é não, a equipe tem um bom informante e nenhum freio, e deve saber disso.
:::

::: debate O quadro ajuda porque informa ou porque compromete?
Uma explicação é cognitiva: o desenho poupa busca e deixa o implícito à vista [@larkin1987]. Outra é social: um item com nome e idade, diante dos colegas, cria um compromisso. Os experimentos com filas visíveis e com pacientes próprios apontam para a segunda [@shunko2018; @song2015].

A diferença tem consequência. Se o efeito é de informação, um quadro lido em casa por cada pessoa serve igual. Se é de compromisso, a conversa diante dele é a parte ativa, e um painel eletrônico que ninguém olha junto não faz nada. O time finlandês, que passou a conversar e largou o quadro, sugere que a conversa pode até substituir a parede [@oza2013]. Nenhum desses estudos separou os dois mecanismos.
:::

::: debate Transparência é virtude?
O estudo da fábrica mostra um caso em que esconder um pouco melhorou o trabalho [@bernstein2012]. O de Boston mostra um caso em que revelar aumentou a confiança, até o ponto em que a fila apareceu [@buell2021]. Os dois juntos sugerem que "transparente" é uma palavra incompleta. Falta dizer o quê, para quem, e o que essa pessoa pode fazer com o que vê.
:::

## Problemas em aberto, e como investigá-los
::: aberto Qual parte do ganho relatado é do quadro?
A síntese brasileira reúne 20 estudos e encontra poucas contradições, mas seus autores pedem cautela e apontam a falta de estudos primários em vários benefícios e dificuldades [@santos2018]. Nesta busca não encontramos experimento com sorteio de equipes.

*Como investigar:* entrada em etapas, com a ordem sorteada, em uma organização que já decidiu adotar o quadro em muitas equipes. *Dado:* tempos e idades tirados do sistema, dos doze meses anteriores em diante. *Ameaça:* as equipes da segunda etapa ouvem falar do quadro e se antecipam.
:::

::: aberto A referência de tempo serve para quem?
No hospital da tese, quase nenhuma internação da clínica médica coube no verde, e a maioria das da traumatologia coube [@silveira2024, p. 47]. Um alarme que está sempre vermelho deixa de ser alarme.

*Como investigar:* recalcular as cores com a distribuição local de cada grupo de pacientes e comparar, às cegas, que casos a equipe clínica considera de fato presos. *Ameaça:* uma referência local normaliza um atraso antigo; é preciso guardar as duas.
:::

::: aberto O que acontece quando parte dos cartões é movida por programas?
Um relato de 2026 descreve um quadro em que pessoas e agentes de linguagem publicam e retomam tarefas. As autorias, que trabalham na empresa que o vende, defendem que o quadro serve às máquinas pelos mesmos motivos: dura mais que a conversa, todos o leem, a tarefa espera por quem possa fazê-la e o motivo do bloqueio está escrito em texto [@hunt2026, p. 2]. Eles notam uma diferença: uma pessoa bloqueada vai fazer outra coisa, e um agente bloqueado, não.

A pergunta sem resposta é a da confiança. Se um programa move o cartão para "feito", quem verificou? *Como investigar:* sortear cartões movidos por pessoas e por agentes, e conferir o estado real de cada um, com o experimento da parte anterior. *Ameaça:* tarefas dadas a agentes costumam ser de outro tipo.
:::

## O que faria esta aula mudar de conclusão
A aula defende três coisas: uma coluna para cada espera que pede ação diferente, a idade à vista, e o quadro longe da avaliação de pessoas. Cada uma cairia diante de um dado.

- **Colunas de espera.** Se equipes sorteadas com três colunas simples tivessem os mesmos tempos e a mesma idade máxima que as de colunas divididas, o custo de atualizar não se pagaria.
- **Idade à vista.** Se mostrar a idade fizesse as pessoas encerrarem itens antigos no papel, sem resolvê-los, a medida estaria produzindo o defeito que deveria revelar.
- **Longe da avaliação.** Se o paradoxo da transparência não se repetisse em trabalho de escritório, o motivo principal da regra enfraqueceria. Restaria o argumento ético, que não depende de produtividade.

## O que levar para uma conversa difícil
Alguém dirá: "já temos um quadro". Três perguntas mostram o que ele é.

1. Aponte o item mais velho. O que ele espera, e de quem?
2. Qual foi a última decisão que mudou porque alguém olhou para isto?
3. O que acontece, aqui, com quem deixa um atraso à vista?

Se a primeira não tem resposta, faltam colunas. Se a segunda não tem, falta conversa. Se a terceira provoca silêncio, o quadro é o menor dos problemas.
