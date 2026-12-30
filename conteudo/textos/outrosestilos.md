# ideia
## Cada estilo responde a uma disputa diferente
A primeira passada deu a cada estilo uma dor. Para distinguir casos misturados, vale descer um degrau e perguntar **o que está sendo disputado**. Em todo sistema que incomoda, duas coisas querem ocupar o mesmo lugar ao mesmo tempo.

| Estilo | O que é disputado | Frase que se ouve no corredor | Onde a mudança bate |
|---|---|---|---|
| Microkernel | O mesmo programa por regras de clientes diferentes | "Cada cliente novo mexe no código de todos" | No centro, a cada variação |
| Pipeline | O mesmo trabalho por etapas que evoluem em ritmos diferentes | "Trocar o tradutor obriga a refazer o resto" | Na emenda entre dois passos |
| Space-based | O mesmo dado por muita gente no mesmo minuto | "No dia da venda, tudo espera o banco" | No lugar onde se grava |
| Micro-frontends | O mesmo lançamento por várias equipes | "Minha parte está pronta e não pode sair" | Na data de publicar |

A coluna do meio engana. As quatro frases podem sair da mesma boca, na mesma reunião, sobre o mesmo sistema. A última coluna engana menos, porque aponta um lugar que se pode visitar: um arquivo, uma emenda, uma tabela, um calendário.

::: definicao Dor completa, nesta aula
Três fatos juntos. Uma **força**: algo que cresce ou varia e não vai parar. Um **limite**: o ponto do desenho atual em que essa força bate. Uma **medida**: o número que mostra a batida, com data. A regra de Aurora pedia dois sinais, e eles são a força e o limite. O terceiro fato separa a dor vivida da dor imaginada.
:::

A definição é desta aula. Ela serve também para recusar com educação: quando falta um dos três, dá para dizer qual, e o que seria preciso medir para voltar ao assunto.

Como cada estilo funciona por dentro, quanto custa e onde quebra tem aula própria: [aula:microkernel], [aula:pipefilter], [aula:spacebased] e [aula:microfront]. O catálogo inteiro está em [aula:estilos]. O que fica aqui é o passo anterior, o de olhar para um caso sem etiqueta e reconhecer o que ele pede.

## Um estilo é uma lista de proibições, e não uma forma
Roy Fielding fez dessa ideia o eixo da tese de doutorado em que descreveu a arquitetura da web. Um estilo é um conjunto coordenado de **restrições** ao qual alguém deu um nome [@fielding2000, p. 2]. Quem aceita a restrição ganha uma propriedade em troca. A forma do desenho é consequência.

Lidos assim, os quatro estilos desta aula viram quatro contratos. A tabela é uma leitura nossa, feita com a ideia dele.

| Estilo | O que você se proíbe de fazer | O que ganha por isso | O que passa a dever |
|---|---|---|---|
| Microkernel | Colocar regra de cliente no centro | Um cliente novo não mexe nos outros | Manter um contrato estável com as peças |
| Pipeline | Deixar um passo conhecer o seguinte | Trocar um passo sem abrir os vizinhos | Traduzir tudo para o formato comum |
| Space-based | Esperar o banco durante o pedido | O pico não faz fila na gravação | Explicar o que acontece se a memória se perder |
| Micro-frontends | Publicar a tela inteira de uma vez | Cada equipe escolhe a própria data | Garantir que os pedaços combinem |

A segunda coluna é o melhor teste de sinceridade que existe para um pedido de estilo. Nádia, do site de receitas, disse que queria micro-frontends. Pergunte se ela aceita **nunca mais** publicar a tela inteira de uma vez. Com uma equipe só, a resposta natural é "por que eu faria isso?". Ela gostou do ganho e não tinha lido a proibição.

Fielding descreve também o que acontece quando ninguém lê. Projetos adotam a moda arquitetural do momento e descobrem mais tarde se os requisitos pediam aquilo. Ele chama isso de projetar pela palavra da moda e atribui parte do hábito a não se entender **por que** aquele conjunto de restrições é útil [@fielding2000, p. 2]. O texto é de 2000. A palavra da vez mudou muitas vezes desde então.

## A pergunta "qual estilo?" sempre foi "para qual problema?"
Os estudos que fundaram o assunto já partiam daí. Mary Shaw e Paul Clements abriram uma classificação de estilos, em 1997, dizendo que cada um serve a certas classes de problema e nenhum serve a todas. Para escolher, seriam necessárias duas informações: saber distinguir bem os candidatos e ter orientação sobre quando usar cada um [@shaw1997]. A classificação deles cuidou da primeira parte e adiantou um pouco da segunda, com regras de bolso que já começam pela dor: *se o seu problema* se divide em etapas sucessivas, considere um pipeline [@shaw1997, p. 10].

Dois anos antes, Shaw havia comparado onze projetos do mesmo sistema, o controle de velocidade de um carro. Estilos diferentes levaram a projetos com propriedades muito diferentes. O achado mais útil para nós é outro: os projetos variavam até **dentro** do mesmo estilo, porque a escolha do estilo muda o modo como quem projeta enxerga o ambiente em volta [@shaw1995].

Guarde a consequência. O estilo não chega depois que o problema foi entendido. Ele ajuda a decidir o que você vai enxergar como problema. Quem pensa em etapas vê etapas. Quem pensa em peças de encaixe vê variações. Por isso a ordem importa tanto: descreva o caso **antes** de pronunciar qualquer nome.

## O que gente experiente vê primeiro
Em 1981, Michelene Chi, Paul Feltovich e Robert Glaser pediram a pessoas novatas e experientes em física que separassem problemas em grupos. As novatas partiam do que o enunciado mostrava. As experientes, do princípio que resolvia o problema [@chi1981]. Lidas assim, duas questões com a mesma figura podem pedir soluções diferentes, e duas sem nada em comum na figura, a mesma.

A comparação com arquitetura é nossa, e não do estudo. Ela ajuda a dar nome ao erro mais comum desta aula. "Tem uma tela com vários pedaços" é aparência. "Três equipes esperam a mesma data" é estrutura. "O sistema processa vídeo" é aparência. "Um passo precisa mudar sem os outros" é estrutura.

| Aparência que puxa para o nome | Estilo que ela sugere | A estrutura que falta verificar |
|---|---|---|
| "Temos muitos clientes" | Microkernel | A regra muda de um para outro, ou só o logotipo? |
| "Nosso processo tem etapas" | Pipeline | As etapas trocam de lugar, de dono ou de versão? |
| "A gente tem pico" | Space-based | O pico bate na gravação, na leitura ou na tela? |
| "A página é enorme" | Micro-frontends | Quem espera quem para publicar? |

## Quem conta a dor escolhe as palavras dela
A mesma dor chega diferente conforme a cadeira de quem fala. A tabela é da aula, e serve para lembrar que uma entrevista só mostra uma das linhas.

| Quem conta | Como costuma contar | O que essa pessoa vê bem | O que ela não vê |
|---|---|---|---|
| Quem programa | "O código está impossível" | Onde a mudança bate | Quantas mudanças valiam a pena |
| Quem cuida da operação | "Cai toda sexta" | A hora, a frequência, o que parou primeiro | Por que o pico existe |
| Quem vende | "Perdemos o cliente por causa do prazo" | O custo da espera | Se a espera foi técnica ou de aprovação |
| Quem atende | "Ligam para perguntar a mesma coisa" | O efeito em quem usa | A causa |
| Quem dirige | "Precisamos nos modernizar" | A pressão de fora | Quase todo o resto |

Nádia dirige e falou como quem dirige. Isso não diminui o pedido dela; diz que faltam quatro cadeiras. Duas conversas de dez minutos, uma com quem atende e outra com quem opera, custam menos do que qualquer casca. E quando duas cadeiras contam a **mesma data**, a dor deixou de ser opinião.

## Quarenta atrasos lidos duas vezes
Uma empresa de letreiros atrasou 40 trabalhos em um trimestre. Um sistema só leva cada pedido do desenho à instalação. Lurdes, que dirige a casa, pediu duas leituras da mesma lista, sem que uma pessoa visse a da outra. Cida coordena o corte e a pintura. Silas cuida dos clientes. A empresa, as pessoas e os números desta cena são fictícios.

Cada um marcou, para cada atraso, a dor que via: **etapa** que não anda sozinha, **variação** de um cliente que mexe no trabalho dos outros, ou nenhuma das duas.

| | Silas: etapa | Silas: variação | Silas: nenhuma |
|---|---|---|---|
| **Cida: etapa** | 9 | 14 | 0 |
| **Cida: variação** | 2 | 11 | 0 |
| **Cida: nenhuma** | 0 | 0 | 4 |

Eles concordam em 24 dos 40, ou 60%. Parece razoável. Só que duas pessoas marcando ao acaso, com as mesmas proporções, concordariam em 37%. Descontado o acaso, sobra pouco mais de um terço do acordo possível, uma medida conhecida como kappa, que aqui dá 0,36.

Cida viu etapas em 23 trabalhos e propôs um pipeline. Silas viu variação em 25 e propôs um microkernel, com uma peça por cliente.

### O estilo também distribui mesas
A primeira leitura é que cada um puxou para o seu lado. Vale contar o que cada desenho faria com eles. No pipeline, a pintura vira a etapa que dita o ritmo, e Cida teria argumento para a vaga que pede há um ano. No microkernel, Silas poderia prometer uma regra especial sem entrar na fila de ninguém.

E cada um tem um motivo que não é interesse. Cida recebe desenhos com a medida errada às seis da tarde. Silas lê o e-mail do cliente que ameaça sair. Os dois descrevem com fidelidade a parte que alcançam.

A pesquisa sobre isso muda de resposta conforme se pergunta. Um estudo de 1958 ficou famoso por sugerir que executivos enxergam os problemas da própria área. James Walsh refez a ideia trinta anos depois, com medidas mais ricas, e não encontrou gestores tão presos assim [@walsh1988]. Janice Beyer e colegas repetiram os dois e atribuíram boa parte da diferença ao **modo de perguntar**: incentivados a apontar mais problemas, os gestores enxergam mais longe. A experiência também podia esconder assuntos, e não só destacá-los [@beyer1997]. Destes dois, lemos os resumos.

Lurdes tinha pedido uma marca por atraso. Foi a pergunta que estreitou a resposta.

### Os quatorze do meio
Ela juntou os dois diante dos 14 casos em que Cida viu etapa e Silas, variação. Trocou a pergunta: "o que precisaria ter sido diferente para este sair no prazo? Digam tudo o que lembrarem".

Em oito, a resposta não estava em marca nenhuma. O trabalho ficou pronto e esperou o cliente aprovar a amostra de cor. Às vezes, onze dias. Nem pipeline nem peça de encaixe encurta essa espera. Os outros seis se dividiram: quatro etapas, duas variações.

Havia três decisões razoáveis. Aprovar o pipeline, que atende 13 casos confirmados e a vaga de Cida. Aprovar o microkernel, com outros 13. Ou não aprovar estilo nenhum e mudar o contrato: a cor é aprovada antes do corte, em até três dias.

Lurdes ficou com a terceira, por 60 dias, e contou o preço em voz alta. Cida segue sem a vaga e com os desenhos das seis da tarde. Silas terá de levar a clientes difíceis uma cláusula que eles não pediram, e pode perder um. As duas propostas ficam guardadas com data de volta, e não arquivadas com um elogio.

Sarah Kaplan acompanhou por dentro a definição de estratégia de uma empresa e viu disputas como esta decidirem mais do que o desenho: quando as leituras não combinam, as pessoas trabalham para que a sua prevaleça, e quem consegue também ganha poder [@kaplan2008]. É o caso de uma empresa, e lemos o resumo. Ele ajuda a entender por que adiar os dois estilos desagradou aos dois. Quem dá o nome da dor costuma receber a chave da obra.

::: exercicio Devolva a leitura sem ofender
Escreva a Cida e a Silas, em uma mensagem só, o que Lurdes decidiu. Até sete frases. Os dois precisam reconhecer o próprio trabalho nela.
:::
::: solucao
Uma versão: "Obrigada pelas duas leituras; foi a diferença entre elas que mostrou o que faltava. Vocês marcaram os mesmos 40 atrasos, e em 14 cada um viu uma dor. Quando os três olhamos esses 14, oito estavam esperando o cliente aprovar a cor. Por 60 dias, vamos aprovar a cor antes de cortar. Isso adia o pipeline e as peças por cliente, e sei que Cida continua com o desenho errado no fim do dia e que Silas terá uma conversa difícil com dois clientes. Em 2 de março, refazemos a contagem juntos. Se as etapas ou as variações passarem de dez casos, a proposta correspondente volta com prioridade."

**Correção, de 0 a 5.** Usa a discordância como achado, e não como erro de alguém (1). Dá o número que mudou a decisão (1). Diz o que cada um perde (2, um por pessoa). Marca data e critério de volta (1).
:::

**Um degrau acima.** Uma principal pede duas leituras antes de aceitar um nome de estilo, e olha primeiro para a célula em que elas brigam. Uma diretora repara que aprendeu o tamanho do problema por um pedido de vaga e uma ameaça de cliente. Se o único jeito de conseguir gente ou autonomia na casa é propor uma obra, ela continuará recebendo obras.

## O outro lado: e se o problema não estiver pronto para ser reconhecido?
Existe uma teoria respeitável que põe o título desta aula em dúvida. Paul Ralph reúne dois jeitos de explicar como se projeta software. No primeiro, racional, há objetivos, restrições e uma busca pela melhor opção. No segundo, empírico, há uma pessoa falível, com objetivos ambíguos, que explora soluções de modo improvisado. A teoria dele descreve o trabalho como um vaivém: organizar o que se percebe do contexto, refinar **ao mesmo tempo** a compreensão do contexto e a das soluções possíveis, e construir [@ralph2013sci, p. 1-3].

Se isso estiver certo, "primeiro o problema, depois o estilo" é uma fila que não existe. A gente só descobre o que doía ao esboçar um remédio.

::: debate Primeiro o problema, ou os dois juntos?
**A favor da ordem.** Quem começa pelo nome do estilo procura no caso o que confirma o nome. A parte sobre previsões traz experimentos que mostram isso em outras profissões.

**A favor do vaivém.** Um esboço é uma pergunta. Ao desenhar micro-frontends para Nádia, em dez minutos alguém pergunta "e quem é o dono deste pedaço?", e a falta de equipes aparece antes de qualquer obra.

**Onde cada um tem razão.** O vaivém descreve bem como se **pensa**. A ordem é uma regra sobre o que se **assina**. Esboce à vontade, inclusive com o estilo preferido. Antes de pôr a proposta no papel, volte e escreva a força, o limite e a medida sem usar o nome de estilo nenhum. Se a frase não ficar de pé sozinha, o esboço ensinou alguma coisa e ainda não provou nada. Esta conciliação é da aula.
:::

O parente mais radical desse argumento, o de que muitos requisitos nem existem, está em [aula:atributos].

# imagine
## A caixa de ferramentas acerta na pergunta e engana no resto
**Onde acerta.** Ninguém escolhe entre um serrote e um macaco por comparação de qualidades. O que decide é a situação. É por isso que uma tabela de estrelas, sozinha, ajuda pouco nesta hora: ela compara ferramentas, e a dúvida está no carro parado.

**Onde engana.** Ferramenta se guarda depois do uso. Estilo fica. O macaco erguido por engano desce em um minuto; a casca que junta pedaços de tela será mantida por anos, por gente que não estava na conversa. A pergunta sobre a volta é de [aula:reversivel].

**O que esconde.** Na oficina, o objeto preso está à vista de todos. Em software, a dor chega contada, e quem conta já escolheu as palavras. A caixa de ferramentas não ensina a desconfiar do relato, e boa parte do trabalho de reconhecer é isso.

# preveja
## A primeira ideia continua mandando depois que você acha que a largou
Dário prevê micro-frontends porque ouviu "tela". Se alguém pedir que ele considere outras opções, ele dirá que considerou, e estará sendo sincero. Um experimento com xadrez mostra como isso funciona.

Merim Bilalić, Peter McLeod e Fernand Gobet deram a jogadores fortes um problema com duas saídas: uma famosa, em cinco lances, e outra menos conhecida, em três. O pedido era achar a mais curta. Quem viu o problema com as duas saídas encontrou a famosa em 37 segundos, em média, e afirmou que não havia outra menor. Todos disseram ter continuado a procurar. A câmera que seguia os olhos contou outra história: eles seguiram olhando para as casas da solução que já tinham [@bilalic2008, p. 12-13].

Quando a saída famosa foi retirada do tabuleiro, o mesmo grupo achou a curta. O conhecimento estava lá. A primeira ideia é que o encobria. Em um trabalho anterior, que o artigo resume, o tamanho desse efeito foi comparado a uma queda de cerca de três desvios-padrão de habilidade, o que é um abismo [@bilalic2008, p. 6-7].

O mesmo trabalho anterior traz uma boa notícia. Os grandes mestres não caíam nesse problema: todos achavam a saída curta. Caíam em outros, nos quais a melhor saída era mais escondida [@bilalic2008, p. 7]. Experiência empurra o engano para mais longe. Não o elimina.

São grupos pequenos, de um jogo com resposta certa, e arquitetura raramente tem uma. O que se transporta é a forma do engano: **a pessoa não percebe que parou de procurar**. Pedir "pense em alternativas" não resolve, porque ela acha que já pensou. Funciona melhor retirar a solução do tabuleiro: "suponha que micro-frontends é proibido nesta empresa; o que você proporia?".

## O que chega primeiro no relato encurta a escuta
A medicina estuda há décadas o que acontece quando um detalhe chamativo aparece no começo da história. Um ensaio de 2026, com 58 estudantes do quarto ano de medicina e 12 casos escritos, comparou três versões do mesmo caso: sem o detalhe enganoso, com ele no início e com ele no fim.

| Versão do caso | Acerto médio (0 a 1) | Tempo por palavra |
|---|---|---|
| Sem detalhe enganoso | 0,27 | 0,49 s |
| Detalhe no início | 0,11 | 0,44 s |
| Detalhe no fim | 0,17 | 0,46 s |

Os números são do artigo [@alessa2026]. Com o detalhe no início, o acerto caiu 61% e as pessoas leram **mais depressa** o resto. A equipe de pesquisa interpreta a pressa como fechamento precoce: a hipótese já estava aceita, e o que veio depois recebeu menos atenção. Ela mesma avisa que a pressa também combina com outra explicação, a de quem lê só para confirmar.

Com o detalhe no fim, o acerto também caiu, em 36%, e o tempo não mudou de forma distinguível do caso limpo. A pressa só apareceu quando o detalhe veio primeiro.

Três limites antes de levar isso para o escritório. Eram estudantes. A instrução pedia rapidez e dizia que a primeira impressão costuma estar certa, o que pode ter aumentado o efeito. E a diferença entre início e fim, no acerto, não foi estatisticamente significativa.

A tradução para o nosso caso é de cada dia. Nádia abriu a conversa com o nome do estilo. "Quero micro-frontends" é o detalhe chamativo na primeira linha. Se a consultoria começa por ele, lê o resto mais depressa. Uma contramedida barata, e que é proposta desta aula, muda a ordem da entrevista: *conte a última vez que doeu; que número mostra isso; e, por último, o que vocês pensaram em fazer*.

O mesmo artigo termina com uma observação que justifica esta aula inteira. Em estudos anteriores do grupo, o efeito não aparecia quando a pessoa conhecia bem os achados que **distinguem** doenças parecidas [@alessa2026]. Saber muito sobre cada doença não bastava. Era preciso saber o que separa uma da outra.

## Praticar misturado parece pior e ensina a escolher
Quase todo material sobre estilos ensina em blocos: um capítulo para cada um, com exemplos que só servem àquele. Quem termina o capítulo de microkernel acerta todos os exercícios de microkernel, e isso não quer dizer nada. O capítulo já deu a resposta.

O maior teste em sala de aula que encontramos foi feito em matemática, com 54 turmas do sétimo ano. Um mês depois da última revisão, em uma prova sem aviso, quem tinha recebido folhas com tipos misturados acertou 61%, e quem tinha recebido folhas em blocos, 38% [@rohrer2020, p. 2]. [aula:revisao14] discute esse estudo por dentro, com seus limites. Aqui interessa a explicação dos autores, que serve como definição de reconhecer: no treino misturado, a pessoa precisa **escolher** a estratégia, e não só executá-la [@rohrer2020, p. 6].

Rose Hatala, Lee Brooks e Geoffrey Norman haviam visto algo parecido em medicina, com a leitura de eletrocardiogramas. Estudantes que praticaram com exemplos de várias categorias misturados acertaram 46% dos casos novos. Quem praticou uma categoria por vez acertou 30% [@hatala2003].

A metanálise do assunto esfria um pouco o entusiasmo e diz onde ele vale. Matthias Brunmair e Tobias Richter reuniram 59 estudos. O efeito médio foi moderado, 0,42 desvio-padrão, e nos estudos com tarefas de matemática, 0,34. Com textos explicativos, não deu para afirmar que havia efeito. Com listas de palavras, o bloco ganhou. E a mistura ajudou **mais** quando as categorias se pareciam entre si [@brunmair2019].

As duas pontas desse resultado nos dizem respeito. Microkernel e pipeline se parecem no desenho, o que favorece a mistura. Mas um caso de arquitetura chega escrito, e com texto o ganho é incerto. Nenhum desses estudos tratou de software. A parte "Agora você" traz doze casos embaralhados por essa aposta, e não por uma prova. Se eles parecerem mais difíceis do que os exemplos de cada aula separada, é o esperado: em um estudo com universitários, a maioria julgou melhores justamente os calendários com pouca mistura [@hartwig2022].

## Quem propõe também tem um interesse, e ele costuma ficar calado
Há uma razão menos cognitiva para o nome chegar antes da dor. [aula:estilos] mostra que muita gente vê vantagem de carreira em usar tecnologia em alta. O mesmo questionário traz um número mais incômodo. Entre as 558 pessoas que responderam do ponto de vista técnico, cerca de 20% disseram já ter escolhido uma tecnologia em alta **sabendo** que ela não era ideal para o caso [@fritzsch2021, p. 5].

Quando a pergunta era o que pesa na escolha, os requisitos do sistema ficaram em primeiro lugar, com média de 3,54 em uma escala de 1 a 4, e a tecnologia em alta ficou com 1,72 [@fritzsch2021, p. 5]. As duas respostas convivem. A amostra foi de quem quis responder, cerca de 90% na Alemanha, com 102 estudantes entre as pessoas do lado técnico, e o que se mede é o que elas dizem [@fritzsch2021, p. 4 e 8].

Não leia isso como acusação. Dário quer aprender, e aprender é um motivo legítimo. O problema é ele não aparecer na ata. "Parte do ganho desta escolha é a equipe aprender" pode ser discutido, ter preço e ter limite. Escondido atrás de "é a melhor prática", não pode.

# rodar
## Um sinal que aparece em todo mundo não separa ninguém
Aurora exige os dois sinais. Por que não um, se for forte? A resposta depende de uma propriedade que os sinais têm e que quase nunca se escreve ao lado deles: **com que frequência aparecem em quem não tem a dor**.

Chame de $E$ a hipótese "este cliente tem a dor que o estilo resolve" e de $s$ um sinal observado. A regra de Bayes, escrita em chances, diz:

$$ \frac{\Pr[E \mid s]}{\Pr[\bar{E} \mid s]} = \frac{\Pr[E]}{\Pr[\bar{E}]} \times \frac{\Pr[s \mid E]}{\Pr[s \mid \bar{E}]} $$

A última fração é a **razão de verossimilhança**. Ela é tudo o que o sinal tem a dizer. Se o sinal aparece com a mesma frequência em quem tem e em quem não tem a dor, a fração vale 1, e ouvi-lo não muda nada, por mais enfático que seja o tom.

O programa compara duas versões do mesmo assunto, uma que se ouve e outra que se mede. As frequências são inventadas para a aula: supõem que seis de cada dez clientes não precisam de estilo especial nenhum.

```python rodar
antes = {
    "nenhum": 0.60,
    "microkernel": 0.10,
    "pipeline": 0.10,
    "space-based": 0.10,
    "micro-frontends": 0.10,
}

# com que frequência a frase aparece em cada tipo de cliente
sinais = {
    "'temos picos'": (0.50, 0.50, 0.50, 0.95, 0.50),
    "pico medido acima do que o banco grava": (0.02, 0.02, 0.03, 0.80, 0.02),
    "'muita gente mexe na tela'": (0.40, 0.40, 0.40, 0.40, 0.95),
    "mudança pronta esperou outra equipe, com dias": (0.05, 0.08, 0.05, 0.05, 0.75),
}

for frase, freq in sinais.items():
    peso = {e: antes[e] * f for e, f in zip(antes, freq)}
    total = sum(peso.values())
    quem = max(list(antes)[1:], key=peso.get)
    print(frase)
    print(
        f"   {quem}: {100 * peso[quem] / total:.0f}%   nenhum: {100 * peso['nenhum'] / total:.0f}%"
    )
```

```svg alt="Barras. Depois de ouvir a frase temos picos, space-based tem 17 por cento e nenhum tem 55. Depois de medir o pico acima do banco, 81 e 12" legenda="Compare as duas barras de cada quadro. A frase ouvida deixa a resposta “nenhum” na frente. A medida inverte a ordem. As frequências são inventadas."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="12" y="24" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">ouvido: “temos picos”</text><text x="12" y="54" font-size="15" fill="#a9b7c6" text-anchor="start">space-based</text><rect x="150" y="36" width="200" height="24" rx="4" fill="#17202c"/><rect x="150" y="36" width="34" height="24" rx="4" fill="#facc15"/><text x="392" y="54" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">17%</text><text x="12" y="86" font-size="15" fill="#a9b7c6" text-anchor="start">nenhum</text><rect x="150" y="68" width="200" height="24" rx="4" fill="#17202c"/><rect x="150" y="68" width="110" height="24" rx="4" fill="#94a3b8"/><text x="392" y="86" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">55%</text><text x="12" y="126" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">medido: acima do que o banco grava</text><text x="12" y="156" font-size="15" fill="#a9b7c6" text-anchor="start">space-based</text><rect x="150" y="138" width="200" height="24" rx="4" fill="#17202c"/><rect x="150" y="138" width="162" height="24" rx="4" fill="#facc15"/><text x="392" y="156" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">81%</text><text x="12" y="188" font-size="15" fill="#a9b7c6" text-anchor="start">nenhum</text><rect x="150" y="170" width="200" height="24" rx="4" fill="#17202c"/><rect x="150" y="170" width="24" height="24" rx="4" fill="#94a3b8"/><text x="392" y="188" font-size="15" fill="#e6edf3" text-anchor="end" font-weight="700">12%</text><text x="200" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">antes de ouvir: 10% contra 60%</text></svg>
```

"Temos picos" leva o space-based de 10% para 17%, e a resposta "nenhum estilo especial" continua na frente. O pico **medido contra o limite do banco** leva a 81%. É o mesmo assunto, e a diferença está em quantos clientes sem a dor diriam a mesma frase.

Daí sai uma regra de entrevista. Antes de anotar um sinal, pergunte: *um cliente sem esse problema também diria isso?* Se sim, o sinal serve para continuar a conversa e não serve para decidir.

A pergunta é menos natural do que parece. Richard Anderson e Michael Doherty estudam o que as pessoas procuram quando já têm uma pista. Exemplo deles: você sabe que 70% dos quadros verdadeiros de um pintor são paisagens e quer saber se um quadro é verdadeiro. A informação que falta é quantos quadros **falsos** são paisagens. A tendência é pedir outra: quantos dos verdadeiros são aquarelas [@anderson2023]. As pessoas juntam mais pistas sobre a hipótese que já têm e deixam de perguntar pela rival.

Em arquitetura, o hábito tem uma forma reconhecível. Quem suspeita de space-based pergunta por mais picos. Deveria perguntar em quantos sistemas **sem** esse problema também há picos.

## Dois sinais que contam a mesma história valem um
A conta sugere um atalho perigoso: juntar muitos sinais e multiplicar as razões. Isso só vale quando um sinal traz notícia que o outro não trazia. Para dois sinais $s_1$ e $s_2$, a razão conjunta é

$$ \frac{\Pr[s_1, s_2 \mid E]}{\Pr[s_1, s_2 \mid \bar{E}]} = \frac{\Pr[s_1 \mid E]}{\Pr[s_1 \mid \bar{E}]} \times \frac{\Pr[s_2 \mid s_1, E]}{\Pr[s_2 \mid s_1, \bar{E}]} $$

É a definição de probabilidade condicional, aplicada em cima e embaixo. Leia a segunda fração: ela pergunta pelo segundo sinal **em quem já mostrou o primeiro**. Se o site ficou lento na sexta, clientes reclamaram na sexta. A reclamação aparece quase sempre depois da lentidão, seja qual for a causa. A segunda fração vale 1, e o segundo sinal não acrescenta nada.

```python rodar
def certeza(antes, *razoes):
    chance = antes / (1 - antes)
    for r in razoes:
        chance *= r
    return round(100 * chance / (1 + chance))


# em cem clientes com e sem a dor, quantos mostram o sinal
lento = 0.90 / 0.30

# reclamação: 95% de quem ficou lento, 5% dos outros
com = 0.90 * 0.95 + 0.10 * 0.05
sem = 0.30 * 0.95 + 0.70 * 0.05
sozinha = com / sem  # razão vista isoladamente
depois_do_lento = 0.95 / 0.95

# o banco recusou gravações, entre os que ficaram lentos
recusa_depois_do_lento = 0.80 / 0.10

print("só a lentidão:", certeza(0.10, lento), "%")
print("mais a reclamação, conta errada:", certeza(0.10, lento, sozinha), "%")
print("mais a reclamação, conta certa:", certeza(0.10, lento, depois_do_lento), "%")
print("lentidão e recusa do banco:", certeza(0.10, lento, recusa_depois_do_lento), "%")
```

Os números são inventados. A conta errada quase dobra a certeza, de 25% para 47%, com uma reclamação que só repete a lentidão. A recusa do banco leva a 73%, porque explica **onde** bateu, e muita lentidão tem outra causa.

É aqui que a regra de Aurora mostra o seu melhor desenho. Os dois sinais de cada estilo vêm de lugares diferentes: um fala do que cresce ou varia, e o outro, do que o desenho atual não aguenta. "Muitas equipes" e "mesma tela" são fatos separados. Já "temos picos", "o site cai na promoção" e "a diretoria reclamou da promoção" são três frases e um fato. Ao preencher a folha, faça o teste: *se o primeiro sinal for verdade, eu ainda teria dúvida sobre o segundo?* Sem dúvida, sem sinal novo.

## Por que a régua de Aurora é alta
Falta dizer quão seguro é preciso estar. Propor um estilo especial a quem não precisa custa $c$: a obra, a operação de todo mês e a volta. Deixar de propor a quem precisa custa $b$: a dor continua por mais um tempo, até o sinal ser revisto. Vale propor quando o ganho esperado supera a perda esperada:

$$ p\, b > (1-p)\, c \quad\Longleftrightarrow\quad p > \frac{c}{b+c} $$

Se o erro de complicar custa três vezes o erro de esperar, o corte é $3/4$. Com 17% não se propõe nada. Com 81%, propõe-se. Se os dois erros custam o mesmo, o corte cai para metade.

A regra dos dois sinais é uma versão de bolso dessa conta. Ela funciona bem quando esperar é barato, que é o caso de Nádia. Ela funciona mal quando a data não perdoa. Um estádio que vai abrir a venda de uma final daqui a três semanas não terá segunda chance de medir o pico, e aí um sinal forte, com o segundo apenas provável, pode ser suficiente. Se você mudar o corte, escreva por quê: a mudança é uma afirmação sobre o custo de esperar, e alguém pode contestá-la.

## Os pares que mais se confundem
Reconhecer é sobretudo não confundir. Estes cinco pares respondem por boa parte das discussões. Cada um tem uma pergunta que os separa.

**Peça de encaixe ou etapa?** Um leitor de boletos com "regra do cliente A, regra do cliente B" e um conversor com "limpar, dividir, traduzir" parecem iguais no desenho: um conjunto de módulos que se liga e desliga. A pergunta é: *em um mesmo pedido, quantos deles rodam, e a ordem muda o resultado?* Se um pedido usa **um** ou alguns, e a ordem não importa, são peças de encaixe. Se passa por **todos**, em sequência, são etapas. A próxima parte prova que há um teste exato para isso.

**Etapa ou aviso?** Um pedido que "passa por" pagamento, estoque e entrega pode ser uma sequência ou uma notícia que três áreas escutam. A pergunta é: *o segundo precisa do que o primeiro produziu?* Se precisa, é etapa. Se os três precisam da mesma notícia original, ninguém está na frente de ninguém, e a conversa é de [aula:eventos].

**Pico largo ou pico fundo?** Um milhão de pessoas comprando um milhão de livros diferentes é um pico largo. Um milhão de pessoas querendo os mesmos 40 mil lugares é um pico fundo. Dados em memória repartidos entre máquinas resolvem o primeiro. No segundo, todos batem na mesma porta. Se uma fração $h$ dos pedidos disputa um único item, e uma máquina atende $\mu$ pedidos por segundo, nenhuma quantidade de máquinas passa de $\mu/h$ pedidos por segundo sem mudar a regra do item, porque a máquina que guarda esse item recebe $h$ de tudo. Com $h = 20\%$, o teto é de cinco máquinas de ganho. A pergunta que separa: *qual é o item mais disputado, e que parte dos pedidos ele recebe?* O que fazer com ele está em [aula:spacebased].

**Escrever ou ler?** Muita dor de "o banco não aguenta" é de leitura: a mesma lista de filmes, pedida mil vezes. Uma cópia guardada perto de quem lê resolve isso com muito menos obra. A pergunta: *no pior minuto, quantos pedidos gravam?* Martin Fowler faz uma distinção parecida ao comentar a arquitetura da bolsa LMAX: muitos sites mostram informação existente a muita gente, e o desafio ali costuma estar em acertar as cópias, enquanto a LMAX cuidava de eventos que **mudam** o mundo [@fowler2011].

**Tela grande ou lançamento preso?** Uma página lenta, um código difícil de achar e um visual desencontrado são dores de tela. Nenhuma delas é a dor dos micro-frontends. A pergunta: *na última mudança, quantos dias a parte pronta esperou por outra equipe?* Zero dias encerra o assunto, com cinquenta equipes ou com uma.

## Cinco perguntas, nesta ordem
A ordem vai do fato mais barato de verificar ao mais caro. Pare na primeira que derrubar o estilo.

```svg alt="Cinco perguntas em coluna. Cada uma tem uma saída para a direita, que encerra a conversa sobre estilo. Só quem passa pelas cinco chega a propor" legenda="Desça enquanto a resposta existir. Em vermelho, o que fazer quando ela falta. Todas as saídas custam menos do que um estilo."
<svg viewBox="0 0 400 324" font-family="system-ui"><rect width="400" height="324" fill="#0f1419"/><rect x="10" y="14" width="182" height="36" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="20" y="37" font-size="15" fill="#e6edf3" text-anchor="start">1. O que aconteceu?</text><path d="M194 32h12" stroke="#fb8b8b" stroke-width="2.5"/><path d="M214 32l-9 -5v10z" fill="#fb8b8b"/><text x="219" y="37" font-size="15" fill="#fb8b8b" text-anchor="start">sem episódio: receio</text><path d="M100 52v6" stroke="#34d399" stroke-width="2.5"/><path d="M100 65l-6 -8h12z" fill="#34d399"/><rect x="10" y="66" width="182" height="36" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="20" y="89" font-size="15" fill="#e6edf3" text-anchor="start">2. Onde bateu?</text><path d="M194 84h12" stroke="#fb8b8b" stroke-width="2.5"/><path d="M214 84l-9 -5v10z" fill="#fb8b8b"/><text x="219" y="89" font-size="15" fill="#fb8b8b" text-anchor="start">faltou gente: não é estilo</text><path d="M100 104v6" stroke="#34d399" stroke-width="2.5"/><path d="M100 117l-6 -8h12z" fill="#34d399"/><rect x="10" y="118" width="182" height="36" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="20" y="141" font-size="15" fill="#e6edf3" text-anchor="start">3. O que cresce?</text><path d="M194 136h12" stroke="#fb8b8b" stroke-width="2.5"/><path d="M214 136l-9 -5v10z" fill="#fb8b8b"/><text x="219" y="141" font-size="15" fill="#fb8b8b" text-anchor="start">nada: conserto local</text><path d="M100 156v6" stroke="#34d399" stroke-width="2.5"/><path d="M100 169l-6 -8h12z" fill="#34d399"/><rect x="10" y="170" width="182" height="36" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="20" y="193" font-size="15" fill="#e6edf3" text-anchor="start">4. O que já tentaram?</text><path d="M194 188h12" stroke="#fb8b8b" stroke-width="2.5"/><path d="M214 188l-9 -5v10z" fill="#fb8b8b"/><text x="219" y="193" font-size="15" fill="#fb8b8b" text-anchor="start">nada: suba um degrau</text><path d="M100 208v6" stroke="#34d399" stroke-width="2.5"/><path d="M100 221l-6 -8h12z" fill="#34d399"/><rect x="10" y="222" width="182" height="36" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="20" y="245" font-size="15" fill="#e6edf3" text-anchor="start">5. Quem opera aceita?</text><path d="M194 240h12" stroke="#fb8b8b" stroke-width="2.5"/><path d="M214 240l-9 -5v10z" fill="#fb8b8b"/><text x="219" y="245" font-size="15" fill="#fb8b8b" text-anchor="start">não: pare</text><path d="M100 260v6" stroke="#34d399" stroke-width="2.5"/><path d="M100 273l-6 -8h12z" fill="#34d399"/><rect x="10" y="274" width="182" height="36" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="101" y="297" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">proponha o estilo</text></svg>
```

1. **O que aconteceu na última vez?** Peça um episódio, com data. Sem episódio, não há dor, há receio. Receio pode ser legítimo e pede outra conversa, a de risco.
2. **Onde bateu?** Arquivo, emenda, tabela ou calendário. Se bateu em pessoas que faltavam ou em decisão que não saía, nenhum estilo ajuda.
3. **O que cresce?** Clientes, etapas, pedidos por minuto, equipes. Se nada cresce nem varia, um conserto local resolve de vez.
4. **O que você já tentou, mais barato que isto?** O estilo compete com o degrau de baixo, e não com o nada. A escada de cada dor está logo depois desta lista.
5. **Quem vai operar, e o que essa pessoa disse?** Leve a segunda coluna da tabela das proibições e leia em voz alta.

| Dor | Primeiro degrau | Segundo degrau | O estilo entra quando |
|---|---|---|---|
| A regra varia por cliente | Um dado na tabela: preço, cor, prazo | Uma tela de opções, com poucas combinações | A variação é de **regra**, e as combinações já não cabem em um teste |
| Uma etapa precisa mudar sozinha | Uma função por etapa, no mesmo programa | Um formato escrito entre as etapas | As etapas têm ritmo, dono ou máquina diferentes |
| O pico bate na gravação | Índice, gravação em lote | Uma fila que recebe agora e confirma depois | A pessoa precisa da resposta na hora, e o banco não dá conta |
| Equipes esperam a mesma data | Uma pasta e um dono por área | Partes desligadas por uma chave, publicadas juntas | A espera continua, medida, depois disso |

Os degraus são da aula. Pular um deles não é proibido; é uma dívida de explicação.

Nádia parou na primeira: a página demorava por causa das fotos. Dário levou uma ligação para descobrir. A visita que Aurora faria ao leitor de boletos passa pelas cinco, e é por isso que o microkernel fica.

## A visita ao leitor de boletos, com as cinco perguntas
Aurora foi ver Wagner. A conversa durou vinte minutos, e a ficha saiu dela. O caso e os números são fictícios.

**Aurora:** Qual foi a última mudança que deu dor de cabeça?
**Wagner:** Uma cooperativa quis que boleto vencido no sábado contasse como segunda. Mudamos a conta de vencimento.
**Aurora:** E o que doeu?
**Wagner:** Dois outros clientes passaram a aceitar atraso sem multa. Soubemos por telefone, no dia 9.
**Aurora:** Quantas mudanças assim por mês?
**Wagner:** Umas seis. Quatro são de um cliente só.
**Aurora:** O que vocês já tentaram?
**Wagner:** Uma tela de configuração. Começou com cinco opções. Hoje são sessenta e uma, e ninguém sabe quais podem ficar ligadas juntas.
**Aurora:** Se cada regra de cliente virar uma peça separada, vocês ficam proibidos de pôr regra de cliente no leitor. Mesmo com pressa, na sexta-feira.
**Wagner:** Na sexta-feira é que é bom estar proibido.

| Campo | Leitor de boletos |
|---|---|
| Força | A regra muda por cliente: seis mudanças por mês, quatro delas de um cliente só |
| Limite | A conta de vencimento é uma para todos |
| Medida | Dia 9: dois clientes afetados por mudança de um terceiro |
| Mais barato que já foi tentado | Tela de configuração; 61 opções, combinações desconhecidas |
| Proibição aceita | Nenhuma regra de cliente no núcleo, por quem opera |
| Onde começa e termina | Só o cálculo; leitura e envio continuam iguais |
| Desfazer se | Em seis meses, mais da metade das mudanças exigir mexer no núcleo |

A resposta sobre a tela de configuração é a mais informativa. Sessenta e uma opções de liga e desliga dariam mais de dois quintilhões de combinações, e ninguém testa isso. Ela mostra que a variação já venceu o remédio barato. Sem essa linha, a proposta de microkernel seria um palpite com boa aparência. E a última linha inverte o ônus: se as mudanças continuarem batendo no centro, o corte foi feito no lugar errado, e a ficha diz como saber.

::: experimento Meça a sua taxa de alarme falso
Junte dez propostas de estilo feitas na sua empresa nos últimos anos. Para cada uma, escreva só os fatos que havia **antes** da proposta. Peça a duas pessoas que não participaram que digam, para cada caso, se a força, o limite e a medida estavam lá. Conte quantas propostas tinham os três. Depois procure, entre os projetos que ficaram no desenho comum, quantos tinham os três e ninguém propôs nada. O primeiro número mostra o excesso de zelo por nomes. O segundo mostra a dor que ninguém viu.
:::

# linhas
## Linhas 1 e 2: há um teste exato para saber se são peças ou etapas
"Núcleo estável com variação" e "etapas em ordem" ficam lado a lado na folha de Aurora, e no desenho as duas viram um conjunto de caixas trocáveis. O que as separa é a **ordem**. Dá para dizer isso com precisão.

Pense em cada módulo como uma função que recebe um estado e devolve outro. Duas funções $f$ e $g$ **comutam** quando $f(g(x)) = g(f(x))$ para todo estado $x$. Aplicar um desconto de 10% e depois somar uma taxa fixa não é o mesmo que fazer o contrário. Marcar o idioma e marcar a cor da capa comutam.

::: teorema Quando a ordem não faz parte do problema
Seja $\mathcal{F}$ um conjunto finito de módulos. O resultado de aplicar qualquer escolha de módulos de $\mathcal{F}$ não depende da ordem se, e somente se, os módulos comutam dois a dois.
:::

::: demonstracao
*Se comutam dois a dois, a ordem não importa.* Tome uma escolha de módulos e duas ordens para ela. Qualquer ordem vira qualquer outra por trocas de vizinhos: leve o módulo que deve ser o primeiro até a frente, uma posição por vez, depois o segundo, e assim por diante. Cada troca de vizinhos substitui $f \circ g$ por $g \circ f$ no meio da composição, e isso não altera o resultado, porque os dois comutam.

*Se a ordem não importa para nenhuma escolha, comutam dois a dois.* Aplique a hipótese às escolhas de dois módulos. Ela diz exatamente que $f(g(x)) = g(f(x))$ para todo $x$.
:::

A expressão "qualquer escolha" é indispensável. Testar só a lista completa engana. Se um dos módulos zera tudo e os outros deixam o zero como está, toda ordem da lista completa termina em zero, e mesmo assim dois dos outros podem não comutar entre si. No dia em que um cliente desligar o módulo que zera, a ordem volta a importar, e ninguém estará esperando.

```python rodar
from itertools import combinations


def desconto(b):
    return {**b, "valor": b["valor"] - b["valor"] // 10}


def taxa(b):
    return {**b, "valor": b["valor"] + 500}


def idioma(b):
    return {**b, "idioma": "pt"}


def arquivo(b):
    return {**b, "arquivo": f"{b['valor']}.txt"}


modulos = [desconto, taxa, idioma, arquivo]
amostra = [{"valor": v} for v in (0, 990, 12_345, 80_000)]

for f, g in combinations(modulos, 2):
    iguais = all(f(g(x)) == g(f(x)) for x in amostra)
    print(f"{f.__name__:9} {g.__name__:9}", "tanto faz" if iguais else "a ordem importa")
```

Desconto, taxa e arquivo dependem da ordem entre si: são etapas, mesmo que alguém os tenha chamado de *plug-ins*. Idioma comuta com todos: é uma peça de encaixe. O mesmo produto pode ter os dois tipos, e então o desenho honesto mostra um trecho em sequência e um conjunto solto.

A amostra tem quatro valores. Passar nela não prova que os módulos comutam sempre; falhar prova que não comutam. Para um caso real, use como amostra os pedidos da semana passada.

## Quantas ordens é preciso documentar
Com quatro módulos há 24 ordens possíveis. Ninguém vai testar 24, e não precisa. Só interessam os pares que **não** comutam.

::: teorema A ordem que importa é a dos pares que brigam
Tome uma lista de módulos diferentes, cada um usado uma vez. Se duas ordens colocam na mesma posição relativa todos os pares que não comutam, elas produzem o mesmo resultado para toda entrada.
:::

::: demonstracao
Sejam $u$ e $v$ as duas ordens. Seja $a$ o primeiro módulo de $v$. Em $u$, há alguns módulos antes de $a$. Todos eles vêm depois de $a$ em $v$. Logo, cada um está em posição relativa diferente nas duas ordens e, pela hipótese, comuta com $a$. Dá para levar $a$ até a frente de $u$ trocando vizinhos que comutam, sem mudar o resultado. A posição relativa dos outros pares fica como estava. Retire $a$ das duas listas e repita com o que sobrou. No fim, $u$ virou $v$.
:::

A ideia tem família. Listas em que certos pares podem trocar de lugar são estudadas em matemática e em computação com o nome de *traços*, e servem de modelo básico para sistemas em que coisas acontecem ao mesmo tempo [@abbes2015, p. 1-2]. A prova acima é um caso pequeno, escrito para esta aula.

O ganho é prático. Desenhe um ponto por módulo e uma linha entre os pares que não comutam. **Cada linha é uma decisão a registrar; cada ausência de linha é liberdade.** Um grupo de pontos sem ligação com o resto é um pipeline à parte. Um ponto solto é uma peça de encaixe.

```svg alt="Três módulos, desconto, taxa e arquivo, ligados dois a dois. O módulo idioma está solto, sem linha" legenda="Uma linha liga dois módulos que não comutam. O triângulo é um pequeno pipeline. O ponto solto encaixa em qualquer lugar."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><path d="M90 60L250 60" stroke="#fb8b8b" stroke-width="3"/><path d="M90 60L170 170" stroke="#fb8b8b" stroke-width="3"/><path d="M250 60L170 170" stroke="#fb8b8b" stroke-width="3"/><rect x="44" y="41" width="92" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="90" y="65" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">desconto</text><rect x="204" y="41" width="92" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="250" y="65" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">taxa</text><rect x="124" y="151" width="92" height="38" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="170" y="175" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">arquivo</text><rect x="302" y="96" width="90" height="38" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="347" y="120" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">idioma</text><text x="170" y="216" font-size="15" fill="#fb8b8b" text-anchor="middle">etapas: três pares a decidir</text><text x="347" y="160" font-size="15" fill="#34d399" text-anchor="middle">peça</text></svg>
```

```python rodar
from itertools import combinations, permutations

passos = {
    "desconto": lambda b: {**b, "valor": b["valor"] - b["valor"] // 10},
    "taxa": lambda b: {**b, "valor": b["valor"] + 500},
    "idioma": lambda b: {**b, "idioma": "pt"},
    "arquivo": lambda b: {**b, "arquivo": f"{b['valor']}.txt"},
}


def aplicar(ordem, b):
    for nome in ordem:
        b = passos[nome](b)
    return tuple(sorted(b.items()))


def contar(entrada):
    brigam = [
        p for p in combinations(passos, 2) if aplicar(p, entrada) != aplicar(p[::-1], entrada)
    ]
    ordens = list(permutations(passos))
    classes = {tuple(o.index(x) < o.index(y) for x, y in brigam) for o in ordens}
    saidas = {aplicar(o, entrada) for o in ordens}
    return len(ordens), len(brigam), len(classes), len(saidas)


ordens, brigam, classes, saidas = contar({"valor": 12_345})
print("ordens possíveis:", ordens)
print("pares que não comutam:", brigam)
print("escolhas de verdade:", classes)
print("resultados diferentes:", saidas)
```

De 24 ordens sobram seis escolhas, e as seis dão resultados diferentes. Três frases em um registro de decisão resolvem o assunto: a taxa entra depois do desconto, o arquivo é gerado por último, o idioma pode vir em qualquer lugar. As duas primeiras já fixam os três pares.

Na prática, o teste paga por si. Um sistema de *plug-ins* em que a ordem importa, e em que ninguém escreveu isso, produz a pior reclamação que existe: "na empresa vizinha funciona". As duas instalaram as mesmas peças em ordem diferente.

## Linha 3: "cabe na memória" tem duas letras miúdas
Dois sinais pedem conferência antes de virarem space-based. O pico precisa bater na gravação, e o item mais disputado não pode receber uma parte grande dos pedidos, pela conta do pico fundo na parte anterior. E "cabe" precisa valer com cópias e com folga, no dia do pico, e não na média do mês. As contas de memória, cópia e perda estão em [aula:spacebased].

## Linha 4: a dor é de calendário
"Muitas equipes na mesma tela" é o único dos quatro sinais que não aparece no código. Ele aparece na agenda. Por isso a prova é uma lista de datas: quando a parte ficou pronta, quando saiu, e o que ela esperou. Uma lista com oito mudanças já permite ver se o padrão existe. [aula:microfront] mostra o preço por equipe.

## Linhas 5 a 7: por que não somar os sinais
Dário quis escolher o estilo com mais sinais. A parte "Quebre de propósito" mostra que isso esconde a resposta "nenhum". Há um segundo motivo. Os sinais do mesmo estilo não valem o mesmo: "temos picos" e "pico medido" contariam um ponto cada, e o programa da parte anterior mostrou que um quase não informa e o outro decide. Somar sinais de força desigual é o assunto de [aula:matrizestilo].

## O festival, com dinheiro: quando dois estilos valem mais que um
O desafio da primeira passada deu um estilo a cada parte do festival. Falta a conta. Chame de $u_p(s)$ o valor anual de usar o estilo $s$ na parte $p$. Se o sistema inteiro usa um estilo só, o melhor que se consegue é o maior total. Se cada parte escolhe, o melhor é a soma dos maiores.

::: teorema Escolher por parte nunca vale menos, antes de pagar a junção
Para qualquer tabela de valores, $\displaystyle\max_s \sum_p u_p(s) \;\le\; \sum_p \max_s u_p(s)$. A igualdade vale se, e somente se, existe um estilo que é o melhor em todas as partes.
:::

::: demonstracao
Para cada estilo $s$ e cada parte $p$, $u_p(s) \le \max_t u_p(t)$. Somando em $p$, o total de $s$ não passa da soma dos maiores. Isso vale para todo $s$, inclusive o de maior total. Se há igualdade, o estilo de maior total atinge o máximo em cada parcela, porque uma soma de números que não passam de seus limites só alcança a soma dos limites quando cada um alcança o seu. A volta é imediata.
:::

David Garlan e Mary Shaw já observavam, em 1994, que a maioria dos sistemas combina vários estilos [@garlan1994, p. 15]. O teorema dá um motivo. Ele não diz que misturar compensa. A diferença entre os dois lados é o ganho **bruto** da mistura, e a junção tem preço: mais um jeito de publicar, de vigiar, de contratar, de explicar a quem chega.

O festival tem agora uma terceira parte, a preparação dos trailers. Os valores, em milhares de reais por ano, são inventados.

| Parte | Módulos | Space-based | Micro-frontends | Pipeline |
|---|---|---|---|---|
| Venda | 100 | 260 | 90 | 60 |
| Catálogo | 120 | 40 | 170 | 50 |
| Trailers | 90 | 30 | 60 | 130 |
| Um estilo para tudo | 310 | 330 | 320 | 240 |

Com um estilo só, o maior bruto é o de space-based em tudo, com 330, e o catálogo fica péssimo. Escolhendo por parte, o bruto é $260 + 170 + 130 = 560$. Suponha que cada estilo especial custe 60 por ano para conviver com o resto. Aí o space-based em tudo sobra com 270 e perde para os módulos.

```svg alt="Quatro colunas. Módulos em tudo sobram 310. Só a venda especial, 410. Venda e catálogo, 400. As três, 380. O preço da junção cresce de 0 a 180" legenda="A altura total é o bruto e cresce sempre. A parte cheia é o que sobra depois da junção, e a maior é a segunda."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><text x="12" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">mil reais por ano, por desenho</text><rect x="20" y="127" width="76" height="99" fill="#6aaeff"/><text x="58" y="150.8" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">310</text><text x="58" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">módulos</text><text x="58" y="264" font-size="15" fill="#e6edf3" text-anchor="middle">em tudo</text><rect x="114" y="95" width="76" height="131" fill="#34d399"/><text x="152" y="118.80000000000001" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">410</text><rect x="114" y="76" width="76" height="19" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="152" y="90.20000000000002" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">60</text><text x="152" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">só a</text><text x="152" y="264" font-size="15" fill="#e6edf3" text-anchor="middle">venda</text><rect x="208" y="98" width="76" height="128" fill="#6aaeff"/><text x="246" y="122.0" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">400</text><rect x="208" y="60" width="76" height="38" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="246" y="83.8" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">120</text><text x="246" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">venda e</text><text x="246" y="264" font-size="15" fill="#e6edf3" text-anchor="middle">catálogo</text><rect x="302" y="104" width="76" height="122" fill="#6aaeff"/><text x="340" y="128.39999999999998" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">380</text><rect x="302" y="47" width="76" height="58" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="340" y="80.6" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">180</text><text x="340" y="246" font-size="15" fill="#e6edf3" text-anchor="middle">as três</text><text x="340" y="264" font-size="15" fill="#e6edf3" text-anchor="middle">especiais</text><path d="M12 226H388" stroke="#a9b7c6" stroke-width="2"/><rect x="40" y="280" width="14" height="14" rx="2" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="60" y="293" font-size="15" fill="#e6edf3" text-anchor="start">sobra</text><rect x="190" y="280" width="14" height="14" rx="2" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="210" y="293" font-size="15" fill="#e6edf3" text-anchor="start">junção</text></svg>
```

| Desenho | Bruto | Junção | Sobra |
|---|---|---|---|
| Módulos em tudo | 310 | 0 | 310 |
| Só a venda especial | 470 | 60 | **410** |
| Venda e catálogo especiais | 520 | 120 | 400 |
| As três especiais | 560 | 180 | 380 |

O melhor desenho dá um estilo especial a **uma** parte. O catálogo ganharia 50 com micro-frontends e pagaria 60. A regra que sai daí é curta: *uma parte só troca o estilo comum por um especial se o ganho **dela** paga a junção **dela***. Comparar o sistema todo especial com o sistema todo comum, 380 contra 310, faria aprovar três estilos onde um rende mais.

E o preço da junção decide mais do que parece. Se ele cair para 30, porque a empresa já tem uma casca e um modo comum de publicar, o desenho com as três especiais sobe para 470 e passa à frente. É um motivo honesto para duas empresas com o mesmo festival chegarem a desenhos diferentes.

A primeira passada pôs micro-frontends no catálogo porque lá havia os dois sinais. As duas respostas são compatíveis: os sinais dizem que a dor existe, e a conta diz se vale pagar por ela agora.

## Juntar estilos em cadeia: o preço de um é a força do próximo
Quando alguém propõe dois estilos juntos, há uma pergunta que separa combinação de acúmulo: **o segundo paga uma conta do primeiro, ou só veio na mesma mala?**

O melhor exemplo público é a web, montada por Fielding uma restrição por vez; [aula:estilos] percorre a sequência inteira. Dois passos bastam para a nossa pergunta. Proibir o servidor de guardar a conversa entre um pedido e outro barateou a recuperação de falhas e criou uma dor nova, a repetição de dados na rede. A restrição seguinte, dizer se cada resposta pode ser guardada, foi acrescentada para ganhar eficiência na rede [@fielding2000, p. 78-80]. O preço de uma regra virou a força da outra.

Teste o par do festival. A venda em memória cria um preço: o número de lugares visto pelo resto do sistema pode estar atrasado. O catálogo dividido em pedaços paga essa conta? Não. Ele resolve outra dor, em outro lugar. São dois estilos lado a lado, e não uma cadeia, e cada um precisa se justificar sozinho. Já uma fila na entrada da venda paga: ela segura quem chega enquanto a memória confirma. Esse par é uma cadeia.

E há a surpresa boa. Uma combinação pode produzir o ganho de um estilo que ninguém escolheu. Interface comum mais camadas dão à web propriedades parecidas com as de canos e filtros: um intermediário consegue ler e transformar o que passa [@fielding2000, p. 83-84]. Antes de acrescentar o terceiro estilo, veja se o efeito dele já não está na casa.

## Sistemas de verdade são misturas com fronteira
Quatro produtos abertos documentam a própria mistura. As leituras em termos de estilo são da aula; os fatos são da documentação, lida em 29/12/2026.

| Produto | O que a documentação diz | A mistura |
|---|---|---|
| GStreamer, de áudio e vídeo | O núcleo oferece uma arquitetura de *plug-ins* e uma de sequência; são mais de 250 *plug-ins* e mais de 1.000 elementos [@gstreamer2026] | Microkernel que fornece as etapas de um pipeline |
| Envoy, de tráfego de rede | Um filtro é um módulo em uma sequência de tratamento do pedido, com analogia explícita aos canos do Unix [@envoy2026] | Pipeline cujas etapas são peças plugáveis |
| VS Code, editor | Extensões rodam em um hospedeiro próprio, que as impede de atrasar a abertura ou a interface [@vscode2026] | Microkernel com isolamento de falha |
| Backstage, portal interno | Na tela, as peças conversam por composição; no servidor, só pela rede, cada uma como um serviço [@backstage2026] | Microkernel na tela, serviços atrás |

GStreamer e Envoy combinam os dois estilos que mais se confundem, e em papéis distintos. O encaixe resolve **de onde vêm** as etapas. A sequência resolve **em que ordem** elas trabalham. No Envoy, a documentação diz que a resposta passa pelos filtros na ordem inversa da do pedido [@envoy2026]: a ordem faz parte do contrato, e só o encaixe é livre.

O Backstage mostra a terceira coisa que um nome só esconde. A palavra *plug-in* aparece na tela e no servidor com **contratos opostos**: de um lado, as peças se compõem; do outro, são proibidas de se falar pelo código. Se alguém disser "é um sistema de *plug-ins*", falta perguntar qual dos dois.

## Na junção, cinco perguntas
[aula:estilos] descreve as formas de misturar e conta o caso das quatro peças boas que levaram dois anos para conversar. A causa, ali, foram suposições que ninguém tinha escrito, agrupadas em quatro famílias: sobre as peças, sobre as conexões, sobre o desenho geral e sobre a ordem de montagem [@garlan1995, p. 3-4]. A lista abaixo leva a ideia para a junção entre dois estilos no mesmo produto. A adaptação é da aula.

```svg alt="Venda, em space-based, com dona. Catálogo, em micro-frontends, com dono. O catálogo pergunta à venda se há lugar e espera 300 milissegundos. A junção não tem dona" legenda="Cada caixa tem nome embaixo. A seta entre elas não tem. É na seta que moram as cinco perguntas da tabela."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><rect x="10" y="30" width="120" height="120" rx="8" fill="#3a3312" stroke="#facc15" stroke-width="2"/><text x="70" y="56" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">venda</text><text x="70" y="84" font-size="15" fill="#facc15" text-anchor="middle">space-based</text><text x="70" y="112" font-size="15" fill="#a9b7c6" text-anchor="middle">dona: Lia</text><rect x="270" y="30" width="120" height="120" rx="8" fill="#3d2738" stroke="#f472b6" stroke-width="2"/><text x="330" y="56" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">catálogo</text><text x="330" y="84" font-size="15" fill="#f472b6" text-anchor="middle">micro-</text><text x="330" y="102" font-size="15" fill="#f472b6" text-anchor="middle">frontends</text><text x="330" y="130" font-size="15" fill="#a9b7c6" text-anchor="middle">dono: Ravi</text><path d="M268 74H142" stroke="#a9bdd3" stroke-width="2.5"/><path d="M132 74l11 -6v12z" fill="#a9bdd3"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M268 74H142"/></circle><text x="200" y="62" font-size="15" fill="#e6edf3" text-anchor="middle">há lugar?</text><text x="200" y="98" font-size="15" fill="#a9b7c6" text-anchor="middle">300 ms</text><path d="M200 108V172" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><rect x="70" y="174" width="260" height="40" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="199" font-size="17" fill="#fb8b8b" text-anchor="middle" font-weight="700">dona da junção: ?</text></svg>
```

| Pergunta na junção | Venda (space-based) com catálogo (micro-frontends) |
|---|---|
| Quem chama quem, e quem espera? | O catálogo pergunta se há lugares e desiste em 300 ms |
| Que cópia do dado vale? | A da venda. O número no catálogo pode estar atrasado, e a tela diz isso |
| O que cada lado faz quando o outro cai? | O catálogo mostra o filme com aviso; a venda nem percebe |
| Quem muda o formato combinado? | A venda, com aviso e com o formato antigo por três meses |
| Quem recebe a ligação às 3 da manhã? | Uma pessoa por parte, e uma decidida para a junção |

A última linha é a que falta quase sempre. Cada parte tem dono, e a emenda não. Se ninguém atende pela junção, a mistura ainda não está pronta para existir.

# quebre
## O sempre-escolhe tem um parente: o catálogo que parece saber mais do que sabe
Dário quis uma regra que sempre respondesse. Há uma tentação maior, que é procurar a resposta em uma tabela de estilos com notas prontas. Vale perguntar quanto as pessoas que entendem do assunto concordam sobre essas notas.

Mikael Svahnberg e Claes Wohlin pediram a oito especialistas da universidade, eles próprios entre os oito e a maioria com experiência na indústria, que comparassem cinco estilos em seis qualidades. O microkernel estava na lista, e os canos e filtros também. Entre os cinco estilos, o microkernel foi o que **mais** dividiu opiniões: a medida de espalhamento deu 0,693, contra 0,150 para as camadas [@svahnberg2005, p. 14 do arquivo]. O grupo discordou principalmente sobre o quanto ele ajuda na manutenção e na passagem para outra plataforma. Oito pessoas é pouco, e o estudo comparou estilos no abstrato, sem um sistema concreto na mesa.

A literatura mostra o mesmo sintoma por outro caminho. Na revisão de Siamak Farshidi e colegas, apresentada em [aula:estilos], há estudos que tratam a eficiência como ponto forte dos canos e filtros e outro que a trata como ponto fraco [@farshidi2020, p. 15].

As duas afirmações podem ser verdadeiras. Canos e filtros são eficientes quando as etapas trabalham ao mesmo tempo sobre muita coisa, e ineficientes quando um pedido pequeno atravessa dez traduções. **O estilo não tem a qualidade. O estilo naquele caso tem.** É por isso que a ordem desta aula é caso primeiro. O que fazer com essas notas quando a matriz é inevitável está em [aula:matrizestilo].

## Programas que leem o pedido e devolvem um nome
Se o catálogo não resolve, um programa poderia ler o pedido e sugerir o estilo? Duas tentativas ajudam a ver o que se ganha e o que se perde.

Rafael Azevedo, na Universidade Federal de Viçosa, definiu em 2014 um método que recomenda padrões de arquitetura pela presença de **termos-chave** e de seus sinônimos na descrição do problema e na descrição do padrão. O motivo é razoável: há padrões demais para uma pessoa conhecer todos. O resumo relata desempenho satisfatório, comparado com recomendações da literatura [@azevedo2014].

Shipra Sharma e Balwinder Sodhi, do Instituto Indiano de Tecnologia Ropar, foram além das palavras iguais. O sistema deles compara o sentido das frases e soma a isso o que se diz de cada padrão em um fórum de programação. Em 30 aplicações descritas por eles, o padrão esperado saiu em primeiro lugar em 25, em segundo em três e em terceiro em duas [@sharma2017, p. 5]. "Esperado" quer dizer o padrão usado por sistemas conhecidos do mesmo tipo [@sharma2017, p. 4-5].

Leia essa última frase com o olhar da aula. A régua do acerto é **o que os parecidos fazem**. Se o pedido é um gerenciador de conteúdo, acertar é responder o que os gerenciadores famosos usam. Isso mede bem a semelhança entre descrições. Não pergunta se a dor existe ali. E a descrição do método trata de escolher e ordenar padrões; não encontramos nela a resposta "nenhum". É o sempre-escolhe de Dário, com uma busca melhor. A comparação é nossa.

Um assistente de texto de hoje pode ser mais esperto e herdar o mesmo defeito, porque recebe a frase de Nádia, e não a visita a Nádia. Use-o ao contrário: em vez de "que estilo combina com isto?", peça "que fatos faltam nesta descrição para eu recusar micro-frontends?". A segunda pergunta aproveita o que ele leu e devolve o trabalho para onde estão os fatos.

## A bolsa que tinha o problema certo e o primeiro estilo errado
O reconhecimento falha também com gente excelente, e o conserto é medir. A LMAX construiu uma bolsa de negociação aberta ao público em geral. A história foi contada por Martin Fowler em 2011, a partir do relato da equipe [@fowler2011].

A força estava clara: muitos pedidos, com rajadas de centenas em um microssegundo, e cada negócio mudando as condições do seguinte. O limite também: a empresa controladora já operava um site de apostas com banco de dados tradicional e sabia o quanto era difícil mantê-lo no ritmo. A equipe então fez o que o momento recomendava. Montou um protótipo com muitos componentes independentes, cada um com a própria linha de execução, que conversavam por filas.

O teste de desempenho mostrou que os processadores gastavam mais tempo **cuidando das filas** do que negociando. O problema não era falta de trabalho em paralelo. Era a coordenação. O desenho final faz o contrário do que se esperava: toda a regra de negócio em uma única sequência, na memória, com as tarefas de entrada e saída organizadas em volta em um arranjo de etapas. O artigo relata 6 milhões de pedidos por segundo em um servidor comum da época.

Leia pelo olhar desta aula. O sistema final é uma mistura: dados na memória no centro, etapas em ordem nas bordas. O caminho até ele passou por reconhecer mal, testar cedo e **aceitar o resultado**. A distinção que faltava era a do pico fundo: como cada negócio altera o próximo, quase tudo disputa o mesmo item, e espalhar o trabalho só acrescentava conversa.

::: limite O que este caso não prova
É um relato de sucesso, contado por um autor simpático ao resultado, sobre uma empresa que não divulgou seus volumes reais. O número vem de um teste, e não do dia a dia. O próprio Fowler avisa que a técnica era pouco conhecida e que seus limites ainda seriam explorados. Use o caso pelo método, protótipo com medida antes da obra, e não pela arquitetura.
:::

## A dor passou, e o estilo ficou
A segunda condição de revisão da primeira passada diz: "o estilo ficou, e a dor passou". A Zalando, varejista alemã, publicou um caso de quase isso. Dividiu a tela em pedaços com lançamento próprio, ganhou velocidade e, três anos depois, começou a juntar de novo a publicação, porque a dor principal tinha virado outra: experiência desigual e custo alto para contribuir. [aula:microfront] conta a história inteira e discute o que ela prova.

O que interessa aqui é o estilo novo. A plataforma que substituiu os pedaços tem um motor central e peças que declaram do que precisam. Com o vocabulário desta aula, a tela saiu de micro-frontends e foi para perto de um microkernel. A disputa pelo **lançamento** tinha dado lugar a uma disputa pela **variação**: muitas combinações de peças para muitos públicos. A leitura é nossa.

Por isso a proposta precisa guardar a frase da dor, com a medida. Daqui a três anos, alguém vai perguntar por que a tela é dividida. Se a resposta escrita for "boa prática", ninguém saberá quando parar.

## Quando os estilos convivem e um fura o outro
Neil Harrison e Paris Avgeriou propuseram uma revisão rápida que começa por achar os padrões presentes no sistema e perguntar que qualidades eles atrapalham. Aplicaram em nove projetos, quase todos pequenos e cerca de metade deles de estudantes com clientes reais. Encontraram, em média, quase quatro problemas por projeto, com menos de dois dias de trabalho somando todas as pessoas [@harrison2011, p. 68-70].

Um dos problemas é um clássico das misturas. A arquitetura era em camadas, e alguém tinha aberto um caminho direto por fora delas para ganhar velocidade [@harrison2011, p. 68]. Cada decisão, sozinha, tinha motivo. Juntas, a promessa das camadas deixou de valer.

Os autores citam também pares que pedem atenção de saída, como tolerância a falhas com canos e filtros [@harrison2011, p. 71]. E notam que padrões estão quase sempre lá, mesmo quando ninguém os escolheu pelo nome [@harrison2011, p. 71]. Em um estudo anterior dos dois, com a documentação de 47 sistemas, a maioria tinha dois ou mais [@harrison2008].

O furo tem versões para cada estilo desta aula:

| Estilo | O furo típico | Como aparece |
|---|---|---|
| Microkernel | Uma peça lê a tabela de outra | Desligar a peça A quebra a B |
| Pipeline | A etapa 4 pergunta algo direto à 1 | Reprocessar da 3 em diante dá resultado diferente |
| Space-based | Um relatório lê o banco como se fosse a verdade | O total do painel não bate com o da venda |
| Micro-frontends | Um pedaço guarda estado para o vizinho | A tela só funciona se os dois forem publicados juntos |

Cada linha dá um teste automático, assunto de [aula:fitness]. Escreva o teste no dia em que o estilo entra. Depois que o furo existe, a discussão deixa de ser sobre a regra e passa a ser sobre o prazo de quem furou.

## Copiar a vizinha às vezes é razoável, e quase sempre é distração
A diretoria do caso 12, que você vai encontrar adiante, quer o que a concorrente tem. Isso é sempre erro? A pesquisa em sistemas de informação leva a pergunta a sério. Burton Swanson e Neil Ramiller chamam de **atenta** a organização que examina uma inovação a partir dos próprios fatos, e de **desatenta** aquela cujas ações não mostram esse cuidado. Eles registram que boa parte da inovação em tecnologia pode ser do tipo "eu também" [@swanson2004]. O artigo é um ensaio teórico, e não uma contagem.

Há um argumento a favor de seguir a vizinha. Se ela tem o mesmo problema e já pagou para aprender, a escolha dela é informação barata. O argumento cai quando falta qualquer uma das duas metades. Três perguntas verificam as metades:

1. **O que doía lá?** Um texto público sobre uma arquitetura costuma contar a solução em dez parágrafos e a dor em um. Procure o parágrafo.
2. **O que lá é diferente daqui?** Quantas equipes, que volume, que dinheiro para manter a casca.
3. **O que aconteceu depois?** Relatos saem no lançamento. A desistência, quando vem, sai anos mais tarde ou não sai.

A terceira pergunta aponta um defeito das fontes desta própria aula. LMAX e Zalando escreveram porque tinham o que contar. As empresas que fizeram o mesmo e se arrependeram em silêncio não aparecem em lista nenhuma, e nenhuma contagem de casos de sucesso corrige isso.

## A regra dos dois sinais também erra
Uma aula sobre reconhecer precisa dizer onde a própria regra falha.

- **A dor que ainda não tem número.** Um produto novo não tem histórico. Exigir medida é proibir qualquer aposta. O conserto é trocar "medida" por "o que mediremos, até quando", e escolher o desenho mais fácil de refazer.
- **A dor que o sistema esconde.** Se as equipes já desistiram de pedir mudanças, a lista de esperas fica vazia. Pergunte o que elas **deixaram** de pedir.
- **O sinal copiado da solução.** "Precisamos de *plug-ins*" escrito na coluna de força. A frase da dor tem de sobreviver sem o nome do estilo.
- **O limite que é de gente.** Cinco equipes esperam porque uma pessoa aprova tudo. Dividir a tela muda o desenho e mantém a fila na mesma mesa.
- **A resposta "nenhum" usada como vaidade.** Recusar estilos também pode virar pose. Se os três fatos estão lá e a recusa vem mesmo assim, quem recusa deve a mesma explicação que cobraria de Dário.

Rahul Mohanani, Paul Ralph e Ben Shreeve deixam mais um aviso. Em um experimento com 42 participantes, um grupo recebeu uma lista de desejos com o título "requisitos" e o outro a recebeu com o título "ideias". O primeiro grupo produziu projetos menos originais [@mohanani2014]. É pouca evidência: um mapa de 65 estudos sobre vieses em software achou um único que investigava essa fixação, e é este [@mohanani2020, p. 8]. A folha de sinais pode ter o mesmo efeito. Ela ajuda a recusar um estilo mal pedido e, se for a única ferramenta da sala, ajuda também a não imaginar a saída que não está em catálogo nenhum. No caso das receitas, a melhor resposta foi foto menor. Isso não está na lista de estilos.

# agora
## Doze casos embaralhados
Cubra as respostas. Para cada caso, escreva a força, o limite, o que falta medir e a sua resposta: um dos quatro estilos, uma mistura ou nenhum. Os casos são fictícios.

::: exercicio 1. Doze pedidos, sem etiqueta
1. Um sistema de folha de pagamento atende 40 prefeituras. Cada lei municipal muda duas ou três fórmulas. A cada mudança, todas as prefeituras recebem versão nova e testam tudo.
2. Uma rádio comunitária recebe áudio, tira ruído, corta silêncios e publica. Quer trocar o removedor de ruído, e hoje ele está misturado com o corte.
3. Uma loja tem picos na sexta-feira. A página de ofertas demora oito segundos. As compras gravam sem fila.
4. A inscrição em um concurso abre às 9h. São 300 mil pessoas em vinte minutos, cada uma grava a própria ficha, e o banco começa a recusar às 9h04.
5. Uma equipe de seis pessoas mantém uma página com nove áreas. O código é confuso, e ninguém acha nada.
6. Quatro equipes mantêm a página de um banco. Nos últimos dez lançamentos, a parte de cartões esperou, em média, onze dias pela de investimentos.
7. Um editor de mapas para agricultores precisa aceitar ferramentas feitas por universidades, que a empresa nem conhece.
8. Um laudo de exame passa por captura, leitura automática, revisão médica e entrega. A revisão pode demorar dois dias. A equipe quer "um pipeline".
9. Uma campanha de vacinação tem um único lote raro por cidade, com 500 doses, e 60 mil pessoas tentando reservar ao mesmo minuto.
10. Um aplicativo de cardápio atende 200 restaurantes. A única diferença entre eles é o nome, a cor e o preço.
11. Um sistema de notas fiscais valida, calcula imposto, assina e transmite. As regras de imposto mudam por estado, e as outras etapas são iguais.
12. A diretoria leu que uma concorrente adotou micro-frontends e pede "o mesmo", com verba aprovada. Não sabe dizer o que incomoda.
:::

::: solucao Leitura comentada
**1. Microkernel.** Força: leis municipais. Limite: o centro muda para todos. Falta medir quantas entregas do último ano nasceram de uma cidade só. Cuidado: se as fórmulas de uma cidade precisam rodar em sequência, dentro da peça há etapas.

**2. Pipeline.** Os dois sinais aparecem, e a emenda entre ruído e corte é o lugar exato. Falta o formato comum: áudio com que taxa e com que marcação de tempo?

**3. Nenhum.** É pico, e o pico é de leitura. Uma cópia da página de ofertas e fotos menores vêm antes de qualquer estilo. Quem respondeu space-based leu a palavra "picos".

**4. Space-based é candidato.** Pico largo, na gravação, com hora marcada e medida: 9h04. Antes de propor, compare com uma fila que recebe a ficha e confirma depois. Se a pessoa pode esperar um minuto pela confirmação, a fila custa menos.

**5. Nenhum.** Uma equipe. A dor é de organização do código, e módulos com fronteira resolvem. A mesma tela com nove áreas parece micro-frontends e não é.

**6. Micro-frontends.** Força: quatro equipes. Limite: a data. Medida: onze dias em dez lançamentos. Falta perguntar por que onze dias: se a espera é por uma aprovação única, dividir a tela não a remove.

**7. Microkernel.** O sinal decisivo é que **desconhecidos** escreverão as peças. Isso obriga a contrato publicado, limites e isolamento, como o editor da tabela de produtos faz.

**8. Cuidado com o nome.** Há etapas em ordem e formato comum, os sinais do pipeline. A revisão humana de dois dias muda a natureza do caso: é um processo longo, com estado, prazos e retomada. Pipeline para a captura e a leitura; para o resto, um fluxo que sabe esperar gente.

**9. Nenhum dos quatro, como está.** Pico fundo. Toda a disputa bate no mesmo item, e máquinas a mais não ajudam. A saída está na regra: sortear, abrir por horário, dividir o lote antes. É uma decisão de saúde pública antes de ser de software.

**10. Nenhum.** Nome, cor e preço são dados. Uma tabela resolve. Quem respondeu microkernel viu "200 clientes" e não perguntou se a **regra** muda.

**11. Mistura.** Uma sequência de quatro etapas, em que a segunda aceita peças por estado. É o arranjo do GStreamer: a sequência dá a ordem, e o encaixe dá a variação. Quem respondeu um dos dois acertou metade.

**12. Nenhum, ainda.** Falta tudo. Faça a primeira pergunta: o que aconteceu na última vez? E trate a verba aprovada como informação, e não como sinal: ela mostra que há vontade de investir, e não onde.
:::

Conte os seus acertos por **par confundido**, e não no total. Se você trocou 3 com 4 e 4 com 9, o que falta é a distinção entre ler, gravar e disputar o mesmo item. Se trocou 5 com 6, falta procurar o calendário. Refaça os doze daqui a duas semanas, em outra ordem.

::: exercicio 2. Comutam?
Um sistema de pedidos tem quatro módulos: (a) arredonda o total para cima, em reais inteiros; (b) aplica 5% de desconto; (c) grava o nome da loja no cupom; (d) recusa pedidos acima de R\$ 1.000, pelo total. Diga quais pares comutam e que desenho isso sugere. Mostre um contraexemplo numérico para cada par que não comuta.
:::

::: solucao
O módulo (c) comuta com todos: mexe em um campo que os outros não leem. É peça de encaixe.

(a) e (b): com R\$ 10,00, arredondar e depois descontar dá 9,50; descontar e depois arredondar dá 10,00. Não comutam.

(b) e (d): com R\$ 1.020, recusar primeiro devolve recusa; descontar primeiro dá 969, e o pedido passa. Não comutam, e a diferença é uma política da empresa, e não um detalhe técnico.

(a) e (d): com R\$ 1.000, nada muda. Com qualquer total acima de 1.000, os dois caminhos recusam. Com total até 1.000, o arredondamento chega no máximo a 1.000, e os dois aceitam. Comutam **para este limite**. Com limite de R\$ 999,50 e pedido de 999,20, deixam de comutar: arredondar antes dá 1.000 e recusa. A comutação depende do valor configurado, e vale escrever isso ao lado da configuração.

O desenho: uma sequência com (b), (a) e (d) em ordem decidida pelo negócio, e (c) solto.
:::

::: exercicio 3. O corte de quem propõe
Uma empresa estima que um estilo especial desnecessário custa R\$ 300 mil e que deixar de adotá-lo quando a dor é real custa R\$ 200 mil. (a) A partir de que certeza vale propor? (b) Um sinal apareceu e levou a certeza a 55%. O que fazer? (c) Um teste de três semanas, por R\$ 15 mil, separaria perfeitamente os dois casos. Vale a pena?
:::

::: solucao
(a) $300/(200 + 300) = 60\%$. (b) Com 55%, ficar no desenho comum. A perda esperada de ficar é $0{,}55 \times 200 = 110$ mil; a de propor é $0{,}45 \times 300 = 135$ mil. (c) Com o teste perfeito, nenhuma das duas perdas ocorre. Ele economiza os 110 mil de perda esperada e custa 15. Vale, com folga. Um teste real é imperfeito, e a conta fica menos generosa: por isso escreva antes o que cada resultado vai significar.
:::

::: exercicio 4. A junção decide
No festival desta aula, a partir de que custo de junção por estilo especial o desenho com três especiais deixa de ser melhor que o desenho só com a venda especial? E em que faixa o melhor é ficar em módulos?
:::

::: solucao
Três especiais: $560 - 3j$. Só a venda: $470 - j$. Empate em $2j = 90$, ou seja, $j = 45$. Entre os dois há ainda venda e catálogo, $520 - 2j$, que empata com o de três em $j = 40$ e com o de uma em $j = 50$. Então: até 40, três; de 40 a 50, duas; de 50 a 160, só a venda; acima de 160, módulos em tudo, porque $470 - j$ cai abaixo de 310. Com $j = 60$, o melhor é só a venda, como na tabela.

Repare que o ganho próprio de cada parte aparece como limite: 40 nos trailers, 50 no catálogo e 160 na venda.
:::

## Um caso de qualificação: a Feira do Livro de Aroeira
::: exercicio 5. Reconheça, recuse e combine
A Feira do Livro de Aroeira, fictícia, dura dez dias. O sistema tem três anos e um desenho em módulos. A direção chamou você com 14 semanas de antecedência. Os números são inventados.

- **Venda de oficinas.** Abre uma vez, às 10h. São 180 oficinas com 30 vagas. No ano passado houve 40 mil tentativas em cinco minutos. O banco recusou gravações das 10h01 às 10h09. Oito oficinas de autores famosos receberam 45% das tentativas.
- **Página da feira.** Três equipes: programação, livrarias e oficinas. Nos últimos doze lançamentos, houve espera em cinco, com mediana de três dias. Uma pessoa da comunicação aprova todo texto antes de publicar.
- **Fichas de livros.** Trinta livrarias mandam listas em formatos diferentes. Um programa único lê tudo. No ano passado, corrigir a leitura de uma livraria estragou a de outras duas, na véspera.
- **Trailers de livros.** Vídeos passam por corte, legenda e publicação. Funciona. Quem cuida disso quer "modernizar para pipeline".
- **Equipe.** Sete pessoas, uma delas de operação. A diretora de tecnologia pretende contratar duas e ouviu que "micro-frontends atrai gente boa".
- **Dinheiro.** Verba para cerca de 60 semanas-pessoa até a abertura.

Escreva a recomendação em até duas páginas. Para cada parte: força, limite, medida, resposta e o que mudaria a resposta. Diga o que fica para depois e quem atende por cada junção.
:::

::: solucao Uma resposta defensável, comentada
**Venda de oficinas.** Força e limite estão medidos. O pico, porém, tem duas partes. As 172 oficinas comuns são um pico largo: 22 mil tentativas repartidas. As oito famosas são um pico fundo: 18 mil tentativas para 240 vagas. Guardar as vagas em memória resolve o primeiro. Para o segundo, a resposta está na regra: sorteio com inscrição na véspera, só para as oito. Recomendo o sorteio, que é barato, e uma fila de entrada para o resto. Dados em memória ficam como segunda opção, com um ensaio de carga na semana 8. **O que mudaria:** se o ensaio com 22 mil tentativas ainda recusar gravações, a parte em memória entra. Uma resposta que já começa por space-based também se defende, desde que trate as oito oficinas em separado.

**Página.** Há três equipes e espera medida, em cinco de doze lançamentos. O sinal é real e fraco. E há uma pessoa aprovando todo texto, o que explicaria a espera sem nenhuma culpa do desenho. Recomendo tirar da aprovação os textos de rotina e medir de novo por dois meses. **O que mudaria:** espera acima de cinco dias com a aprovação resolvida.

**Fichas de livros.** Microkernel. É a dor mais completa das quatro: trinta variações, um centro que todos dividem e um episódio com data. Um núcleo que conhece "a ficha", e uma peça por formato de livraria, com exemplos guardados como teste. Cada peça roda isolada: se uma falha, as outras seguem. Estimativa: 15 semanas-pessoa. **O que mudaria:** se as livrarias aceitarem um formato único, a peça vira uma tela de envio.

**Trailers.** Nada. Já são etapas, e ninguém contou uma dor. "Modernizar" é um desejo legítimo de quem cuida, e merece uma conversa sobre o que incomoda.

**Contratação.** O argumento é honesto e precisa ficar visível: "a escolha X ajudaria a contratar" entra na ata como interesse, com o custo de operar aquilo com uma pessoa de operação. Não sustenta sozinho uma arquitetura.

**Junções.** Fichas com página: quem cuida das fichas atende. Sorteio com venda: quem cuida da venda.

**Sobra.** Das 60 semanas-pessoa, cerca de 35 ficam comprometidas, com o ensaio de carga. O resto é folga para a abertura, que não muda de data.

**Resposta fraca.** Um estilo para a feira inteira. Ou os quatro, um em cada parte, "porque cada parte tem a sua dor". Trailers não têm, e a página ainda não provou a dela.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Pico | "Space-based" | Separa gravação de leitura | Separa pico largo de fundo e muda a regra das oito |
| Página | Propõe ou recusa pelo número de equipes | Usa a espera medida | Acha a explicação rival e propõe medir depois de removê-la |
| Fichas | "Pipeline de leitura" | Microkernel | Trata isolamento, testes por peça e a saída de um formato único |
| Recusas | Não há | Recusa os trailers | Recusa com o que faria mudar de ideia |
| Gente | Ignora | Cita a equipe | Põe a contratação na ata como interesse, com preço |

## Uma pesquisa que cabe em um semestre
**Pergunta.** Praticar com casos misturados melhora o reconhecimento de estilos mais do que praticar um estilo por vez?

**Método.** Duas turmas ou mais de uma disciplina de arquitetura, com sorteio por pessoa. As duas metades leem os mesmos textos e resolvem os mesmos 24 casos. Uma recebe os casos em blocos por estilo, e a outra, embaralhados. Um mês depois, sem aviso, 16 casos novos, dos quais quatro têm resposta "nenhum" e quatro pedem mistura. Registre a hipótese antes.

**Medida.** Acerto e, sobretudo, a tabela de confusões: quem foi trocado por quem. Duas pessoas que não sabem o grupo de cada resposta corrigem as justificativas.

**Dado extra.** Peça a cada pessoa que preveja a própria nota. Os estudos em matemática sugerem que o grupo misturado vai se achar pior.

**Ameaças à validade.** Não há gabarito absoluto em arquitetura: use casos em que três profissionais concordaram em separado e descarte os outros, dizendo quantos foram descartados. Casos escritos já chegam limpos, e a vida não. E estudantes podem reconhecer o autor da aula no estilo do enunciado.

**Ética.** A nota do experimento não entra na nota da disciplina, e a turma em blocos recebe o material misturado depois.

# lembrar
## O que está firme, e com que força
| Afirmação | Que tipo de apoio tem |
|---|---|
| Sistemas de algum porte misturam estilos | Observado: na documentação de 47 sistemas, a maioria tinha dois ou mais [@harrison2008] |
| Peças que comutam dois a dois dispensam ordem; as outras são etapas | Provado nesta aula, para módulos vistos como funções |
| Escolher por parte vale ao menos tanto quanto um estilo só, antes da junção | Provado; o preço da junção é estimativa de cada empresa |
| A primeira ideia desvia a busca sem a pessoa notar | Medido em xadrez e em medicina, com grupos pequenos |
| Casos misturados ensinam a escolher | Medido em matemática e em medicina, com ganho menor na metanálise do que no maior estudo; com textos, incerto; em arquitetura, aposta |
| Notas de estilo por qualidade são consenso | Contrariado: oito especialistas discordaram, e a literatura também |
| A regra dos dois sinais acerta mais do que a intuição | Ninguém mediu, que saibamos |

A última linha é um lembrete contra o entusiasmo. A regra de Aurora é um bom hábito, com razões por trás. Ela não é uma descoberta.

## Reconhecer de olho ou por roteiro?
Daniel Kahneman e Gary Klein vêm de duas linhas de pesquisa vistas como rivais: uma cataloga os erros da intuição, e a outra estuda como profissionais decidem em campo. No artigo que escreveram juntos, concordam em duas condições para confiar em quem "bate o olho": o ambiente precisa ter regularidades, e a pessoa precisa ter tido a chance de aprendê-las. A sensação de certeza não é um indicador confiável [@kahneman2009].

::: debate Uma arquiteta experiente precisa das cinco perguntas?
**Não precisa.** Ela viu dezenas de sistemas, e o reconhecimento é rápido porque é treinado. O roteiro a atrasa e faz dela uma preenchedora de folha.

**Precisa.** O retorno em arquitetura demora anos e vem misturado. Quem propôs micro-frontends em 2021 talvez já estivesse em outra empresa quando a conta chegou. Muitos casos vistos não são muitos casos **aprendidos**.

**Onde cada lado tem razão.** Nas dores com retorno rápido, como um pico que derruba o banco na sexta-feira, a experiência ensina bem. Nas dores de organização, que se revelam em anos, desconfie do olho, inclusive do seu. Use o reconhecimento para gerar a hipótese e o roteiro para tentar derrubá-la. A divisão é da aula.
:::

## O que continua em aberto
::: aberto Que estilos podem ser combinados, e a que custo?
**Por que está aberta:** Farshidi e colegas afirmam que ainda não se consegue dizer que padrões são compatíveis e costumam ser usados juntos, embora praticamente todo sistema use mais de um [@farshidi2020, p. 22]. **Como investigar:** partir de sistemas de código aberto com a arquitetura documentada, identificar as misturas e medir, na junção, defeitos e mudanças simultâneas dos dois lados. **Ameaça:** quem documenta bem a arquitetura pode ser também quem junta bem.
:::

::: aberto As frases de dor preveem alguma coisa?
**Por que está aberta:** não encontramos, nesta busca, estudo que ligasse os sinais registrados antes da escolha ao resultado depois. **Como investigar:** recolher registros de decisão com data, codificar força, limite e medida sem olhar o desfecho e comparar, dois anos depois, quem manteve o estilo, quem voltou e por quê. **Ameaça:** registros são escritos por quem ganhou a discussão.
:::

::: aberto Uma ferramenta que sugere estilos ajuda ou fixa?
**Por que está aberta:** a pergunta é nossa, e nasce da soma de dois achados: quem lê "requisito" imagina menos [@mohanani2014], e a primeira solução encobre as outras [@bilalic2008]. Os sistemas de sugestão que lemos foram avaliados pelo acerto do nome, e não pelo efeito em quem recebe o nome [@sharma2017]. Um assistente que responde "use micro-frontends" em dois segundos põe o detalhe chamativo na primeira linha de toda conversa. **Como investigar:** sortear pessoas para receber a sugestão antes ou depois de descreverem a dor, e comparar as propostas. **Ameaça:** a ferramenta muda a cada mês.
:::

## Seis perguntas para a segunda-feira
1. Qual foi a última vez que doeu, e que dia era?
2. A frase da dor fica de pé sem o nome do estilo?
3. Um cliente sem este problema diria a mesma coisa?
4. O que esta escolha nos **proíbe** de fazer, e quem vai cumprir a proibição já leu?
5. O ganho desta parte paga a junção desta parte?
6. Que fato, com número e data, nos faria desfazer isto?

## Quando não usar nada disto
Se o sistema é pequeno, tem uma equipe e a volta é barata, escolha o que a equipe conhece e siga. Se o estilo já foi decidido por contrato ou por um produto comprado, gaste a energia nas junções. E se a pessoa que pediu o estilo é quem vai operá-lo, com verba própria e sem prender ninguém, uma boa conversa pode terminar em "então experimente, e nos conte". Nem todo pedido sem dor completa é um erro. Alguns são aprendizado, e o único defeito é não se apresentarem com esse nome.

**O que mudaria esta aula.** Um estudo que mostrasse que equipes sem roteiro reconhecem tão bem quanto as que têm. Uma medida confiável do preço das junções, que hoje cada empresa chuta. Ou a repetição, em arquitetura, dos experimentos de prática misturada, com resultado contrário ao da matemática.
