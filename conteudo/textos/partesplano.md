# ideia
## Um plano é uma fila de apostas
O design aprovado diz o que vai existir. O plano diz em que ordem descobrir se ele estava certo. Essa segunda frase parece estranha, porque o costume é tratar o plano como uma lista de trabalho: fazer isto, depois aquilo, entregar no dia tal. A lista de trabalho responde "o que falta?". Ela não responde "o que ainda pode estar errado?", e é essa a pergunta que decide se nove semanas foram bem gastas.

::: definicao Parte, suposição e prova (definições de trabalho desta aula)
Uma **parte** é um pedaço do design que, pronto, muda algo que alguém consegue observar. Uma **suposição** é uma afirmação sobre o mundo que o plano trata como verdadeira sem ter conferido, e que, se fosse falsa, mudaria o plano. Uma **prova** é uma observação combinada antes, que poderia dar errado, e cujo resultado diz se a parte cumpriu o que prometeu.
:::

"Prova" não tem aqui o sentido da matemática. Nenhum ônibus de teste demonstra que todos os ônibus funcionarão. O que ele faz é dar ao mundo uma chance de discordar. Uma prova que não poderia falhar não informa nada.

## O teste do programa não testa a suposição
Por que separar parte e suposição? Porque elas falham por caminhos diferentes, e quase todo o esforço de teste vai para o caminho errado.

Pamela Zave e Michael Jackson deram a essa separação uma forma que cabe em uma linha. Chame de $R$ o que se quer que aconteça no mundo, os requisitos. Chame de $S$ a especificação, o que a máquina fará. Chame de $K$ o conhecimento do domínio, isto é, o que é verdade no mundo com ou sem a máquina. O projeto está correto quando [@zave1997, p. 20 do manuscrito]
$$ S, K \vdash R $$
O símbolo se lê "daí se deduz". A máquina sozinha não garante o resultado. Ela garante **junto com** o que se sabe do mundo.

Leve a fórmula ao terminal da Serra Azul. $R$ é "o passageiro sai do guichê com crédito no cartão". $S$ é "ao receber o valor, o sistema envia o crédito ao caixa". $K$ é "o caixa aceita créditos enviados por outro sistema". A equipe pode testar $S$ durante um mês, com simulador e tudo verde. Se $K$ é falso, $R$ não acontece.

::: teorema Testar só a máquina não é suficiente
Suponha que $R$ dependa de $K$: há uma situação possível em que $S$ vale, $K$ não vale, e $R$ não vale. Então nenhuma quantidade de testes que verifiquem apenas $S$ garante $R$.
:::

::: demonstracao
Um teste que verifica apenas $S$ dá o mesmo resultado em qualquer situação em que $S$ vale. Considere a situação do enunciado, em que $S$ vale e $K$ não. Todos esses testes passam nela. E $R$ é falso. Logo, "todos os testes passaram" é compatível com "o resultado não acontece".
:::

A demonstração é curta de propósito. Ela diz por que uma equipe competente, com cobertura de testes exemplar, pode ser surpreendida: as falhas estavam em $K$, que nenhum teste automático visitou. **Para testar $K$, é preciso sair do prédio.** Alguém vai ao guichê, telefona para a dona do caixa, lê o contrato, mede em um ônibus que balança.

Zave e Jackson acrescentam uma diferença gramatical útil. Frases sobre o mundo como ele é estão no modo indicativo: "o caixa aceita". Frases sobre o que se quer estão no modo optativo: "o passageiro deve sair com crédito" [@zave1997, p. 7 do manuscrito]. Um plano fica perigoso quando um desejo é escrito no indicativo. "Os terminais têm rede estável" pode ser um fato ou uma esperança, e a frase não avisa.

## Uma ideia nascida em planos de guerra
Em 1993, a RAND publicou um método chamado **planejamento baseado em suposições**, criado para o exército dos Estados Unidos por James Dewar e colegas. O ponto de partida é uma inversão. Em vez de prever o futuro e planejar para ele, comece pelo que dá para conhecer: as suposições em que o plano atual se apoia [@dewar2002, p. xi].

O relatório define cinco passos [@dewar2002, p. xii-xiii]:

| passo | o que se faz | no terminal |
|---|---|---|
| suposições importantes | uma suposição é importante se negá-la mudaria o plano | "o caixa aceita integração" |
| vulnerabilidade | que acontecimento plausível, dentro do prazo, a tornaria falsa? | a dona do caixa recusa ou cobra caro |
| sinais | um fato ou limite que avise que ela está ficando frágil | dez dias sem resposta ao pedido de teste |
| ações para moldar | o que fazer para que ela continue verdadeira | incluir a integração na renovação do contrato |
| ações de proteção | o que fazer desde já para o caso de ela falhar | negociar recarga na garagem |

Dois detalhes do texto original merecem mais atenção do que recebem. O primeiro: é raro uma organização deixar suas suposições escritas, e as mais perigosas são os juízos que **endureceram até virar fato** no pensamento de todos [@dewar2002, p. xii e 13]. O segundo: o método serve melhor a planos já maduros. Quanto mais vago o plano, menos ele revela as suposições que envolvem trocas de verdade [@dewar2002, p. xiv]. É mais um motivo para esta aula vir depois de [aula:docdesenho].

Os próprios autores dizem que nada feito no curto prazo prova que um método de planejamento funciona, a não ser que exista um plano paralelo para comparar [@dewar2002, p. xv]. Guarde essa franqueza. Há hoje experimentos com grupo de comparação, em outro campo, e a parte "Linha a linha" os traz.

No software, a ideia vizinha mais conhecida é a de deixar o **risco** conduzir cada volta do trabalho, e não a sequência de documentos. A versão desta aula é mais modesta: ela só pede que a primeira coisa construída seja a que mais ensina.

## Onde cortar decide o que se aprende
Qualquer pessoa divide um design. Dividir bem é outra história. O mesmo design da Serra Azul pode ser cortado de quatro modos.

| corte | primeira parte | o que ela prova |
|---|---|---|
| por camada | criar o banco de dados | que o banco existe |
| por equipe | "a parte do time do site" | que o time trabalhou |
| por caso de uso | um passageiro paga uma viagem | que um caminho inteiro funciona |
| por incerteza | uma recarga no guichê 4 | se o plano sobrevive |

Os dois primeiros dividem o **trabalho**. Os dois últimos dividem o **risco**, cada um a seu modo. O corte por caso de uso atravessa todas as camadas com pouca coisa em cada uma, e revela problemas de encaixe. O corte por incerteza vai direto ao ponto que pode derrubar o plano, ainda que o resultado não sirva para ninguém usar.

Christoph Loch, Christian Terwiesch e Stefan Thomke mostraram, com um modelo matemático, por que a forma do corte muda a conta dos testes. O exemplo deles é uma porta com dois mecanismos: três opções para fechar e duas para trancar. Se os mecanismos são independentes, cinco testes cobrem tudo: três mais dois. Se um interfere no outro, é preciso testar as combinações: seis, três vezes dois [@loch2001, p. 16 do texto para discussão]. Com cinco e seis, a diferença é pequena. Com dez mecanismos de dez opções, é a diferença entre cem testes e dez bilhões. **Partes independentes somam provas. Partes entrelaçadas multiplicam.**

A técnica para obter partes independentes é antiga: cada uma esconde uma decisão das outras. Está em [aula:ocultar]. A novidade aqui é o motivo. Além de facilitar mudanças, esconder decisões barateia a descoberta de que se estava errado.

## O cofre que faz clique
Falta explicar por que uma prova no fim de **cada** parte vale tanto mais do que uma prova no fim de tudo. Herbert Simon tem uma imagem para isso, que Loch e colegas retomam [@loch2001, p. 16 do texto para discussão].

Um cofre tem dez discos, cada um com cem posições. Quem tenta abri-lo às cegas enfrenta $100^{10}$ combinações, e precisaria examinar em média metade delas. Ninguém vive o bastante. Agora suponha um defeito: cada disco faz um clique quando chega à posição certa. Cada um pode ser acertado sozinho, sem voltar a ser tocado. O esforço médio cai para dez vezes cinquenta: 500 tentativas.

```svg alt="Duas fileiras de dez discos. Na de cima, pontos de interrogação e 100 elevado a 10 combinações. Na de baixo, marcas de certo e 500 tentativas" legenda="O mesmo cofre, com a mesma pessoa tentando. O que muda é saber, a cada disco, se ele está certo."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="16" y="26" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">sem clique: uma prova no fim</text><circle cx="32" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="32" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="69" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="69" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="106" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="106" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="143" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="143" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="180" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="180" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="217" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="217" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="254" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="254" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="291" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="291" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="328" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="328" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><circle cx="365" cy="60" r="14" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="365" y="66" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><text x="16" y="98" font-size="15" text-anchor="start" fill="#e6edf3">100 elevado a 10 combinações</text><text x="16" y="138" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">com clique: uma prova por disco</text><circle cx="32" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M26 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="69" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M63 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="106" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M100 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="143" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M137 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="180" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M174 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="217" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M211 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="254" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M248 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="291" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M285 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="328" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M322 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="365" cy="172" r="14" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><path d="M359 172l4 5 8-10" fill="none" stroke="#34d399" stroke-width="3"/><text x="16" y="210" font-size="15" text-anchor="start" fill="#e6edf3">em média, 500 tentativas</text></svg>
```

A diferença entre o impossível e uma tarde de trabalho não está na força nem na inteligência de quem tenta. Está no **clique**. Um projeto sem provas intermediárias é um cofre silencioso. Quando o conjunto falha no último dia, ninguém sabe qual das dez decisões estava errada, e mexer em uma pode estragar outra que estava certa.

A imagem também mostra a condição. O clique precisa dizer a verdade sobre **aquele** disco, não importa como estão os outros. Uma prova de parte que muda de resultado quando a parte vizinha muda é um clique falso. É por isso que a forma do corte e a qualidade da prova são o mesmo assunto visto de dois lados.

## Vizinhos
- **Tarefa** é trabalho. "Criar tabelas" termina quando a pessoa para. Uma parte termina quando alguém observa o resultado.
- **Marco** é uma data com evidência para continuar ou parar. Está em [aula:marcos].
- **Risco** é o que pode dar errado. A suposição é a versão afirmativa dele. "O caixa pode recusar" e "o caixa aceita" são o mesmo assunto, e a segunda forma tem uma vantagem: dá para testá-la. A lista que junta tudo é [aula:raid].
- **Estimativa** diz quanto custa. Está em [aula:estimativa]. O caminho que determina o prazo está em [aula:critico].
- **Protótipo** responde a uma pergunta e pode ser jogado fora. Uma parte fica.
- **Piloto** é uma parte já em uso, com pouca gente. É uma prova sobre o conjunto, e por isso vem no fim, ou perto dele.

# imagine
## A ponte, o telefonema e as barracas
**Onde acerta.** O telefonema para a guarda do parque custa cinco minutos e decide se a viagem existe. As barracas custam uma tarde e não decidem nada. A história mostra que o valor de um passo está no que ele pode mudar, e não no tamanho dele.

**Onde engana.** A ponte existe ou não existe, e a guarda sabe. A maioria das suposições de um projeto não tem uma pessoa que saiba. "Os passageiros vão querer recarregar no terminal" não se resolve por telefone. Além disso, a ponte pode estar de pé hoje e cair na véspera. Uma suposição conferida tem prazo de validade.

**O que esconde.** Alguém no grupo já sabia da ponte. Talvez uma pessoa tenha dito, na primeira conversa, "acho que caiu com a chuva", e ninguém anotou, porque todos estavam animados com as barracas. **Antes de testar, pergunte quem já desconfia.** É a prova mais barata que existe, e depende de as pessoas poderem dizer.

# preveja
## Procuramos a prova que esperamos ganhar
Dê a uma equipe a tarefa de "testar a suposição do terminal". A previsão honesta sobre o que ela fará é: vai escolher o terminal mais moderno, no horário calmo, com a atendente que ajudou no projeto. E vai dar certo.

Isso costuma ser chamado de viés de confirmação. Joshua Klayman e Young-Won Ha examinaram a ideia em 1987 e chegaram a algo mais fino. As pessoas seguem uma **estratégia de teste positivo**: testam casos em que esperam que a propriedade apareça, em vez de casos em que esperam que falte. Os autores mostram que isso é diferente de querer confirmar a crença, e que pode ser uma boa estratégia em muitas condições reais. Também pode levar a erros sistemáticos, conforme a relação entre a estratégia e a tarefa [@klayman1987].

A diferença interessa. Quem ouve "viés" conclui que a equipe é desonesta e manda testar o contrário de tudo. Quem entende a estratégia pergunta: **nesta situação, onde a suposição falharia primeiro?** No terminal da Serra Azul, testar no guichê moderno só informa sobre guichês modernos. Se 6 dos 8 terminais usam equipamento antigo, o teste positivo examinou justamente os casos em que a resposta importava menos.

Uma regra prática resume: escolha o caso de teste **antes** de saber qual é mais cômodo, e escolha-o pela pergunta "se der errado em algum lugar, será onde?".

## O que ninguém anota
Chen Yang, Peng Liang, Paris Avgeriou e colegas estudaram como 24 arquitetas e arquitetos lidam com suposições na indústria. Elas são feitas o tempo todo. Nem a palavra nem o conceito são de uso comum, e pessoas do mesmo projeto entendem coisas diferentes por eles. E uma suposição muda de validade durante a vida do sistema: a que valia deixa de valer, ou o contrário [@yang2017].

Por que não são anotadas? Uma parte da resposta está na definição. Suposição é o que se trata como verdadeiro. Quem a faz não sente que está supondo: sente que está descrevendo. "O leitor responde em 0,3 segundo" soa como especificação. Só vira suposição quando alguém pergunta "quem mediu?".

Peça a uma equipe a lista das suposições, e virão as que já preocupam. As outras aparecem com perguntas indiretas:

1. **De quem depende isto, fora desta sala?** Cada nome de fora esconde ao menos uma.
2. **O que precisa continuar igual até a estreia?** Preço, lei, versão, pessoa.
3. **Que número deste plano ninguém mediu?** Procure os redondos.
4. **Se este projeto fracassasse, o que diriam que era evidente?** Essa pergunta tem método próprio em [aula:premortem].

O relatório da RAND acrescenta um caso delicado: suposições que todos conhecem e ninguém pode dizer em voz alta. "O diretor vai ficar no cargo até o fim." "O fornecedor escolhido é bom." O método não obriga a publicá-las. Recomenda que sejam revisadas mesmo assim, ainda que em particular, e observa que uma lista feita com largueza abre um canal para quem discorda [@dewar2002, p. 14-15].

## Sete suposições boas fazem um plano duvidoso
Uma equipe revisa suas sete suposições. Cada uma parece sólida: "90% de chance de ser verdadeira". A sensação que fica na sala é de um plano 90% seguro. Qual é a chance de as sete valerem juntas?

Se não houver ligação entre elas, é $0{,}9^7$, ou 48%. **Menos que cara ou coroa.** Com dez suposições iguais, 35%. A segurança de cada peça não se transfere para o conjunto.

E se houver ligação? As suposições de um plano quase nunca são independentes. "A dona do caixa aceita", "o contrato permite" e "o técnico vem em agosto" podem depender todas do humor da mesma empresa. A conta muda, dentro de limites que se pode calcular.

::: teorema Entre que valores está a chance do conjunto
Se cada uma de $n$ suposições é verdadeira com probabilidade $1 - q$, a chance de todas valerem fica entre $\max(0,\ 1 - nq)$ e $1 - q$.
:::

::: demonstracao
O conjunto só vale se a primeira suposição valer; logo, a chance dele não passa de $1-q$. O conjunto falha se ao menos uma falhar, e a chance de ao menos uma falhar não passa da soma das chances, $nq$. Portanto o conjunto vale com chance de pelo menos $1 - nq$, e nunca menos que zero.
:::

Com sete suposições de 90%, a chance fica entre 30% e 90%. O teto acontece quando todas caem ou ficam de pé juntas, porque dependem da mesma causa. O curioso é que o teto traz a melhor notícia para quem planeja: se tudo depende de uma empresa, **um** teste com ela informa sobre as sete. Agrupe as suposições pela causa comum antes de ordená-las. Vinte dúvidas podem ser três conversas.

## Dividir muda a estimativa, e nem sempre para cima
Um conselho comum diz que dividir a tarefa em pedaços torna a estimativa mais realista, porque lembra o que se esqueceu. Constantinos Hadjichristidis, Barbara Summers e Kevin Thomas testaram a ideia em três estudos. Mencionar os componentes antes de estimar pode **aumentar, diminuir ou não mudar** a duração estimada. Pedaços incomuns e longos puxam para cima. Incomuns e curtos puxam para baixo. Pedaços típicos, que a pessoa já tinha em mente, não mudam nada [@hadjichristidis2014].

A consequência é prática e pouco conhecida. Se o plano detalha as quinze tarefas pequenas que a equipe domina e resume em uma linha "integração com o caixa", o detalhe torna o plano **mais otimista**. Ao dividir, comece pelo que é estranho e demorado.

São tarefas simuladas, com pessoas estimando o tempo, e não projetos de software. O motivo de os planos atrasarem mesmo quando bem divididos está em [aula:atraso].

## O estouro típico não existe
"Vamos prever uns 20% de margem" supõe que os estouros se espalham em volta de uma média. Bent Flyvbjerg, Alexander Budzier e colegas reuniram dados de 5.392 projetos de tecnologia terminados entre 2002 e 2014, em mais de 66 países. Muitos ficaram perto do orçamento: o valor mais comum e o do meio são próximos de zero. Só que a cauda é pesada, com casos extremos bem mais frequentes do que uma curva normal preveria. Eles concluem que o estouro **médio** não existe, no sentido de que a conta da média nunca se estabiliza [@flyvbjerg2022, p. 607, 615 e 631].

A explicação que propõem interessa a quem divide. Os componentes de um sistema dependem uns dos outros, e um problema em um pode desencadear problemas nos vizinhos, como fogo de árvore em árvore. Em simulação, o mecanismo reproduz a cauda. Os autores avisam que ele não foi testado com dados de componentes reais [@flyvbjerg2022, p. 607 e 633].

A leitura para um plano é direta, e é nossa. A margem protege contra o atraso comum. Contra o incêndio, o que protege é o **aceiro**: partes que possam falhar sozinhas, e a prova da parte mais perigosa antes de haver floresta em volta dela.

# rodar
## A melhor ordem não é "o mais arriscado primeiro"
A primeira passada pôs o terminal na frente por ser a suposição mais frágil. A escolha estava certa, e o motivo completo é outro. Vale fazer a conta, porque a regra "risco primeiro", seguida ao pé da letra, manda às vezes fazer a coisa errada.

Suponha que cada parte $i$ custe $c_i$ semanas e que a suposição dela seja falsa com probabilidade $q_i$, sem ligação com as outras. A equipe faz uma parte por vez e para na primeira que falhar. Que ordem gasta menos semanas, em média, até terminar ou parar?

::: teorema A ordem que gasta menos
O custo médio é mínimo quando as partes são feitas em ordem crescente do índice
$$ \frac{c_i}{q_i}. $$
:::

::: demonstracao
Compare duas ordens iguais em tudo, menos em duas partes vizinhas, $a$ e $b$. Seja $P$ a chance de chegar até elas, que é a mesma nos dois casos. Com $a$ antes, as duas custam em média $P\,[c_a + (1-q_a)\,c_b]$. Com $b$ antes, $P\,[c_b + (1-q_b)\,c_a]$. O que vem depois só acontece se as duas derem certo, com chance $P(1-q_a)(1-q_b)$ em qualquer das ordens, e o que vem antes não muda. A diferença entre a primeira e a segunda é $P\,(q_b\,c_a - q_a\,c_b)$. Ela é negativa quando $c_a/q_a < c_b/q_b$. Portanto, sempre que uma parte de índice maior estiver logo antes de uma de índice menor, trocar as duas diminui o custo. Repetindo as trocas, chega-se à ordem crescente, e nenhuma ordem é melhor do que ela.
:::

O resultado é clássico na teoria dos testes em sequência, que serve também a diagnóstico médico, busca e inspeção de peças. A revisão recente de Tonguç Ünlüyurt o apresenta como o caso resolvido mais simples do problema [@unluyurt2025, p. 7], e a dissertação de Gürkan Işık, orientada por ele, trata dos casos em que as partes se combinam de modos mais complicados [@isik2013].

O índice é um preço: quantas semanas se gastam para cada unidade de chance de descobrir um erro. **Compre primeiro a informação mais barata.** Com três partes há seis ordens possíveis, e dá para fazer a conta de cada uma no papel.

Primeiro caso, com o terminal de 3 semanas:

| parte | semanas | chance de a suposição ser falsa | índice |
|---|---|---|---|
| terminal | 3 | 40% | 3 ÷ 0,4 = 7,5 |
| catraca | 2 | 10% | 2 ÷ 0,1 = 20 |
| site | 4 | 10% | 4 ÷ 0,1 = 40 |

Pela ordem do índice, o terminal vem primeiro e sempre custa 3 semanas. A catraca só acontece se ele der certo, com chance 0,6. O site só acontece se os dois derem, com chance 0,6 × 0,9 = 0,54. A média é 3 + 0,6 × 2 + 0,54 × 4 = 3 + 1,2 + 2,16 = **6,36 semanas**.

Segundo caso: o terminal passa a custar 12 semanas, e a dúvida sobre a catraca sobe para 20%. Os índices viram 2 ÷ 0,2 = 10 para a catraca, 12 ÷ 0,4 = 30 para o terminal e 40 para o site. A mesma conta, para algumas ordens dos dois casos:

| caso | ordem | semanas gastas, em média |
|---|---|---|
| terminal de 3 semanas | terminal, catraca, site (a melhor) | 6,36 |
| terminal de 3 semanas | site, catraca, terminal (a pior) | 8,23 |
| terminal de 12 semanas | catraca, terminal, site (a melhor) | 13,52 |
| terminal de 12 semanas | terminal, catraca, site (o mais arriscado primeiro) | 15,12 |
| terminal de 12 semanas | site, terminal, catraca (a pior) | 15,88 |

No primeiro caso, o terminal tem o menor índice e vai na frente. No segundo, a suposição do terminal continua sendo a **mais frágil**, com 40%, e mesmo assim a catraca passa a vir antes: custa pouco e revela alguma coisa. Se a regra fosse "o mais arriscado primeiro", a equipe gastaria doze semanas antes de descobrir algo que duas semanas já podiam mostrar.

As probabilidades são inventadas, e as da sua equipe também serão. Não faz mal. Para ordenar, só importa comparar razões. Quem não tem coragem de dizer "40%" consegue dizer "o terminal é umas quatro vezes mais duvidoso do que o site", e isso é suficiente.

::: limite O que o modelo supõe
Que as falhas são independentes, que se faz uma parte por vez, que uma falha encerra o plano e que as partes podem ser feitas em qualquer ordem. Se o site precisa da catraca, a ordem livre acaba, e o método vira "escolha, entre as que já podem começar, o grupo que compra informação mais barato". E o modelo ignora o valor de entregar algo cedo, que volta mais adiante.
:::

## Quanto vale saber antes
Falta uma pergunta anterior a todas: vale a pena testar? Testar é comprar informação, e há um teto para o preço.

Pense no terminal. Se a suposição for verdadeira, seguir rende o equivalente a 20 semanas de trabalho poupado por ano. Se for falsa, seguir perde 9. A alternativa, recarga na garagem, rende 8 com certeza. Os números são inventados.

Com 40% de chance de ser falsa, seguir sem saber vale em média $0{,}6 \times 20 - 0{,}4 \times 9 = 8{,}4$. É um pouco melhor do que os 8 da garagem, e sem testar a equipe seguiria. Agora suponha que ela possa saber antes, com certeza. Em 60% dos casos segue e ganha 20. Em 40%, escolhe a garagem e ganha 8. A média é $0{,}6 \times 20 + 0{,}4 \times 8 = 15{,}2$. A diferença, $15{,}2 - 8{,}4 = 6{,}8$ semanas, é o máximo que faz sentido pagar por qualquer teste dessa suposição.

Repita com 2% de chance de ser falsa. Seguir vale $19{,}42$; saber antes, $19{,}76$. O teto cai para 0,34 semana, menos de dois dias.

A conta mostra três coisas que a intuição mistura. **O valor de saber não depende de quanto a suposição é importante, e sim de quanto a resposta mudaria a ação.** Uma suposição enorme e quase certa não merece teste. Uma dúvida meio a meio, entre duas opções que rendem o mesmo, também não. E quem não tem nenhuma alternativa não ganha nada em saber: sem a garagem, a equipe descobriria o fracasso e não teria o que fazer com ele. **Antes de testar, tenha um plano B. É ele que dá valor ao teste.**

## O teste barato na frente da parte cara
O conserto da primeira passada pôs dois dias de conversa antes das três semanas. Quando isso compensa?

Um teste custa $t$. Se a suposição é falsa, ele descobre com probabilidade $d$. Se é verdadeira, não atrapalha. A parte custa $c$, e a suposição é falsa com probabilidade $q$. Sem o teste, gasta-se $c$ e só então se sabe. Com o teste, gasta-se $t$ sempre, e se economiza $c$ quando a suposição é falsa **e** o teste percebe.

$$ \text{vale a pena quando} \quad t < q\,d\,c $$

No terminal, com $q = 0{,}4$, $d = 0{,}8$ e $c = 3$ semanas, o lado direito dá quase uma semana. A conversa custa 0,4. Compensa com folga. Se a suposição tivesse 5% de chance de ser falsa, o lado direito cairia para 0,12 semana, pouco mais de meio dia, e a mesma conversa já não se pagaria.

A fórmula ensina a barganhar com o tempo. Ninguém precisa de um teste perfeito. **Um teste que pega 80% dos casos e custa dois dias vence um que pega 99% e custa três semanas**, porque o segundo *é* a própria parte. E um teste com $d$ perto de zero, do tipo "perguntamos ao vendedor se funciona", não vale nem uma hora, por mais barato que seja.

```svg alt="Três pontos: perguntar ao vendedor, uma hora e 10%; chamada de teste, dois dias e 80%; fazer a parte inteira, três semanas e 99%" legenda="Quanto mais alto, mais o teste percebe uma suposição falsa. O ponto verde compra quase toda a informação por uma fração do preço. Valores inventados."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M40 24V204H386" fill="none" stroke="#94a3b8" stroke-width="2.5"/><circle cx="56" cy="188" r="9" fill="#fb8b8b"/><circle cx="110" cy="80" r="9" fill="#34d399"/><circle cx="378" cy="51" r="9" fill="#6aaeff"/><text x="70" y="193" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">perguntar ao vendedor</text><text x="126" y="75" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">chamada de teste</text><text x="126" y="95" font-size="15" text-anchor="start" fill="#b9c5d2">2 dias, e já muda o plano</text><text x="362" y="53" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">fazer a parte inteira</text><text x="34" y="54" font-size="15" text-anchor="end" fill="#a9b7c6">99%</text><text x="34" y="85" font-size="15" text-anchor="end" fill="#a9b7c6">80%</text><text x="34" y="194" font-size="15" text-anchor="end" fill="#a9b7c6">10%</text><text x="56" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6">1 hora</text><text x="112" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6">2 dias</text><text x="376" y="224" font-size="15" text-anchor="end" fill="#a9b7c6">3 semanas</text><text x="210" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">custo do teste</text></svg>
```

## Um de cada vez ou tudo junto
A conta acima fez uma parte por vez para aprender com cada resultado. O calendário reclama. Se há três equipes, por que não testar as três suposições ao mesmo tempo?

Loch, Terwiesch e Thomke estudaram a troca. Testar em sequência economiza testes, porque o resultado de um pode dispensar os outros. Testar em paralelo economiza tempo e paga por testes que não teriam sido necessários. A mistura ideal depende da razão entre os dois custos: teste **caro** pede sequência, teste **lento** pede paralelo [@loch2001].

| o teste é | barato | caro |
|---|---|---|
| rápido | faça já, em qualquer ordem | um por vez, começando pelo menor índice |
| lento | todos juntos, hoje | comece os lentos juntos e adie a construção |

O canto de baixo à esquerda é o mais esquecido. Pedir um parecer jurídico, encomendar uma peça de teste, marcar conversa com a dona do caixa: custam quase nada e demoram semanas. **Dispare no primeiro dia tudo o que é lento e barato**, inclusive para as partes que só virão no fim.

Há um preço escondido no paralelo. O piloto da Serra Azul começa quando o terminal **e** o site estiverem prontos. Se cada um cumpre o prazo com probabilidade 0,8, sem ligação entre eles, os dois cumprem juntos com probabilidade 0,64. Com três frentes, 0,51. O encontro atrasa mais do que qualquer uma das partes. A proteção do prazo nesse ponto é assunto de [aula:critico].

## Quando a parte que agrada deve vir antes
A direção pediu para começar pelo site. A aula mostrou o preço: quatro semanas a mais na conta da descoberta, da 5 para a 9. Mostrar o preço é diferente de dizer que o pedido é bobagem.

Três motivos podem justificar uma parte visível na frente.

- **Ela paga as outras.** Se o saldo no site convence a prefeitura a liberar a segunda parcela do dinheiro, a suposição mais perigosa do plano era "haverá dinheiro", e o site é o teste dela.
- **Ela rende enquanto se espera.** Um pedaço que já serve a alguém produz valor por semana. Se o benefício semanal da catraca é grande, atrasá-la tem custo, e o índice precisa descontá-lo.
- **Ela ensina a trabalhar junto.** Uma primeira parte pequena e segura revela como a equipe publica, testa e conversa. É uma prova sobre a própria equipe.

O que não vale é o quarto motivo, "para mostrar serviço", sem dizer a quem e para quê. O pedido da direção quase sempre esconde uma suposição que ninguém escreveu: **alguém lá em cima está perdendo a paciência**. Pergunte. Se for verdade, é a suposição mais importante do plano e merece a primeira posição.

# linhas
## O nome de uma parte tem alguém dentro
As linhas 1, 3 e 5 começam com um verbo e um lugar: cobrar na catraca, recarregar no terminal, mostrar no site. Troque por "módulo de cobrança", "integração do terminal" e "tela de saldo", e o plano continua parecendo o mesmo. Perdeu-se o teste que o nome fazia sozinho.

Um bom nome de parte responde a três perguntas: **quem** faz **o quê** e **o que muda** para essa pessoa. "Dona Cida recarrega dez reais no guichê 4 e o cartão aceita na catraca seguinte." Ficou comprido, e serve de roteiro para a prova. Se não houver uma pessoa na frase, desconfie: ou é uma tarefa, ou a pessoa foi esquecida.

Existe uma exceção honesta. Certas partes só protegem: cópia de segurança, registro de auditoria, volta para a versão anterior. A pessoa dentro delas aparece no dia ruim. "Caio apaga o banco de teste às 10h e o serviço volta às 10h20 com todos os saldos" é uma parte, com alguém dentro.

## Do documento às partes, um caminho em seis passos
Como sair de um design aprovado e chegar a uma lista como a da Serra Azul? O roteiro abaixo usa o museu da aula anterior, que quer vender ingresso com hora marcada.

1. **Sublinhe os verbos do resultado.** "Espera abaixo de 15 minutos aos sábados." O plano inteiro serve a essa frase, e a última prova será ela.
2. **Conte uma história inteira, a menor possível.** Uma pessoa compra pelo site um ingresso para as 14h e entra às 14h. Essa história é a candidata a esqueleto.
3. **Marque onde a história depende de algo que ninguém verificou.** "A portaria consegue usar uma tela com fila na frente." "As 10 vagas de reserva são suficientes quando cai a rede." "Quem compra na porta aceita escolher horário."
4. **Dê a cada marca um índice**, mesmo grosseiro: quanto custa conferir, quão duvidosa é.
5. **Engorde a história por fatias.** Depois da compra simples, vem a compra na porta, depois o grupo escolar, depois a rede fora do ar. Cada fatia acrescenta um caso e termina em uma prova.
6. **Leia a lista de trás para a frente.** Se o dinheiro acabar na terceira parte, o que existe serve para alguém? Se não, mude a ordem.

O sexto passo é uma seguradora barata. Um plano em que qualquer ponto de parada deixa algo útil atravessa mudança de governo, corte de verba e troca de chefia muito melhor do que um que só vale completo.

Repare no que ficou para o plano e não estava no design. O documento dizia "uma agenda única". Não dizia que a **aceitação das pessoas na porta** era uma suposição. Transformar design em plano revela suposições que o design não tinha como ver, e algumas mandam voltar e mudá-lo. Quando isso acontecer, o caminho é [aula:versaodesign].

## Anatomia de uma prova
As linhas 2, 4 e 6 são curtas e parecem suficientes. Compare com o que se escreve nos planos de verdade.

| prova fraca | por que não prova | prova que aguenta |
|---|---|---|
| "integração concluída" | ninguém consegue discordar | uma recarga de 10 reais no guichê 4, vista por alguém de fora da equipe |
| "testes passando" | testa a máquina, e não o mundo | a mesma recarga em um terminal antigo, no horário de pico |
| "80% pronto" | não há 80% de uma recarga | 3 de 5 terminais recarregam; os outros 2 têm data |
| "usuários gostaram" | gostar não estava no objetivo | 40 de 50 pessoas recarregam sem ajuda na primeira tentativa |
| "sem incidentes" | pode não ter havido uso | 1.000 cobranças em uma semana, diferença de caixa menor que 5 reais |

Seis elementos separam as duas colunas de fora:

1. **Uma ação observável.** Alguém faz algo, e outra pessoa vê.
2. **O lugar real**, ou o mais parecido com ele que se puder pagar. A Serra Azul testou o leitor em um ônibus, e não na bancada, porque ônibus balança.
3. **Um limite com número.** Escrito antes. "Rápido" combinado depois do teste é sempre rápido.
4. **Quantas vezes.** Uma recarga mostra que é possível. Mil mostram que é confiável. São provas de coisas diferentes, e o plano precisa dizer de qual fala.
5. **Quem confere.** Alguém que não perde nada se a resposta for não.
6. **O que se fará com cada resultado.** Se passar, o quê; se falhar, o quê.

O sexto é o que transforma uma demonstração em prova. **Se os dois resultados levam à mesma ação, não faça o teste.** Ele só vai atrasar o que já está decidido.

Vale notar uma relação entre o quarto elemento e a suposição. Se nenhuma falha aparece em $n$ tentativas independentes, ainda é compatível com os dados uma taxa de falha próxima de $3/n$, com 95% de confiança. Conta rápida: a chance de zero falhas é $(1-f)^n$; igualada a 5%, dá $f \approx 3/n$, porque o logaritmo natural de 0,05 é perto de $-3$. Dez recargas sem erro são compatíveis com uma taxa de falha de até uns 26%, pela conta exata. Quem promete um erro em mil precisa de umas três mil.

## Uma suposição escrita para poder cair
"O caixa do terminal aceita integração" é uma boa primeira versão. Para trabalhar por você, ela precisa de mais cinco campos.

| campo | exemplo |
|---|---|
| afirmação, com número e limite | os 8 terminais aceitam crédito enviado por outro sistema em até 10 segundos |
| de onde veio | folheto do fabricante, 2023; ninguém testou |
| o que cai se for falsa | parte 2 inteira; a parte 3 perde metade do sentido |
| como conferir, e quanto custa | chamada de teste ao equipamento, 2 dias, Rafa |
| sinal de que está ficando frágil | sem resposta da dona do caixa em 10 dias |
| se cair | recarga na garagem e em três bancas de jornal |

O segundo campo é o que mais rende por palavra escrita. "Folheto do fabricante" e "medimos em março" são suposições de forças muito diferentes, e na prosa do plano as duas aparecem como "o terminal aceita".

O quarto e o último campos vêm do método da RAND, que separa ações para **moldar** o futuro, aumentando a chance de a suposição valer, e ações de **proteção**, que preparam para o caso de não valer. A diferença, no relatório, é que as de proteção exigem replanejar como se a suposição já tivesse caído. O texto recomenda até inventar um mundo plausível em que ela falhou e passear por ele [@dewar2002, p. xiii-xiv]. Dá para fazer em quinze minutos: "é setembro, a dona do caixa disse não. O que fazemos na segunda-feira?".

Quantas anotar? O relatório brinca que não há regra, e que duas mil certamente são demais [@dewar2002, p. 12]. Para uma equipe pequena, três a sete por plano é um palpite razoável desta aula. O filtro é o segundo passo do método: fique com as que **podem cair dentro do prazo do plano** e que **mudariam o plano** se caíssem. "A cidade continuará existindo" não passa no primeiro filtro.

## Antes de pedir que outra equipe corra o risco
Algumas suposições pedem uma mudança grande no sistema de outra pessoa. Elas merecem um cuidado a mais: a prova de que não há caminho menor.

Suponha que, na Serra Azul, um ensaio de bancada tenha falhado em janeiro. A catraca não enviou a cobrança. O rascunho do plano concluiu: "trocar o programa de todas as catracas da frota antes da parte 3". Quem cuida das catracas é Breno. Ele lê e responde: "não mexo em catraca que funciona".

Rafa ouve resistência. Olhe os interesses. Rafa tem uma data e acha que perdeu semanas demais. Breno é quem recebe a ligação às 4h30, quando um ônibus não sai da garagem. O benefício da troca seria do projeto, e o risco, da equipe dele. A frase é seca e faz sentido.

Lúcia faz três perguntas. "Que mensagem apareceu na bancada?" Ninguém anotou. "O manual do fabricante exige a versão nova?" Não exige. "Alguém repetiu o teste?" Não. Em um mês, **uma falha sem registro virou lenda, e a lenda virou requisito**.

| caminho | a favor | contra |
|---|---|---|
| trocar todas já | uma obra só, e a dúvida acaba | o risco inteiro cai em quem não ganha nada, por um motivo que ninguém sabe explicar |
| trocar só nas linhas do piloto | risco menor | continua sem saber se a troca era necessária |
| repetir a prova em uma catraca de reserva, com o fabricante | mostra se existe caminho sem a troca | alguns dias a mais, e pode falhar de novo |

A escolha foi a terceira, com a segunda pronta para o caso de falha. Quando o plano foi aprovado, o resultado ainda não existia, e o plano diz isso. É uma forma honesta de aprovar: a parte 3 tem dois começos possíveis, e a data em que um deles morre.

O registro da prova segue uma ordem que quem conserta programas conhece bem. Em uma pesquisa com 466 respostas de pessoas que desenvolvem ou usam Apache, Eclipse e Mozilla, a maioria dos desenvolvedores apontou como úteis os passos para repetir o defeito, o rastro do erro e os casos de teste. São também os mais difíceis de fornecer para quem relata [@bettenburg2008]. Por isso, combine antes quem anota. Lemos o resumo, e o estudo trata de defeitos em programas abertos, não de pedidos entre equipes.

Na prática da autora, o pedido de uma mudança grande leva cinco linhas:

1. **O que falhou**, com a mensagem copiada, a data e a versão.
2. **O que o fabricante exige**, com a página.
3. **O que tentamos sem a mudança**, e o que aconteceu.
4. **O que pode dar errado do seu lado**, escrito por quem conhece o seu lado.
5. **Quem paga e quem atende** se der errado na madrugada.

Rafa pediu a Breno que escrevesse a quarta. Veio uma linha que o projeto não tinha: a catraca parada trava a porta da frente. A prova passou a incluir a porta. O plano registra: "risco da porta apontado por Breno". Dar o crédito aqui é dizer a verdade, e também mostra ao resto da oficina que apontar risco não atrasa ninguém de propósito.

**O preço da escolha.** Se a catraca de reserva funcionar, a prova parecerá tempo perdido para quem só olha a data. Se falhar, Breno terá de correr o risco mesmo assim. A diferença é que saberá por quê, e terá ajudado a escolher o dia.

::: exercicio Fale com quem disse não
Você precisa que a equipe de rede mude uma regra que afeta toda a empresa. A resposta foi: "isso a gente não faz". Escreva o que diria na primeira conversa, em até seis frases, e o que levaria por escrito.
:::
::: solucao
Uma versão: "Vim entender antes de pedir de novo. O que quebra do seu lado se essa regra mudar? Do nosso, a falha é esta, com a mensagem e a hora. Tentamos dois caminhos sem mexer na regra, e estão aqui. Existe um terceiro que não vimos? Se não existir, o que precisaria ser verdade para vocês aceitarem um teste em um lugar só?" Por escrito, as cinco linhas, com a quarta em branco para a equipe de rede preencher.

**Correção, de 0 a 5.** Pergunta pelo risco do outro antes de defender a data (2). Traz a falha com registro (1). Mostra que tentou caminhos menores (1). Aceita que a resposta final possa ser não, e diz a quem a decisão subiria (1).
:::

**Um degrau acima.** Quem é principal procura no plano toda frase do tipo "é preciso que a outra equipe..." e pede a prova de cada uma. Uma diretora olha a distribuição: se o ganho fica em uma área e o risco em outra, ela divide os dois, com meta, plantão ou orçamento em comum. Sem isso, o "não" de Breno é a única defesa que ele tem.

## Uma prova tem data de validade
A catraca respondeu em 0,2 segundo em março. Em agosto, a fabricante atualizou o leitor. A suposição continua marcada como "provada", com uma marca verde ao lado, e já não vale.

O estudo com 24 arquitetos encontrou justamente isso: suposições mudam de validade ao longo da vida do sistema [@yang2017]. O método da RAND tem uma peça para o problema, o **sinal**: um acontecimento ou limite que avisa, sem ambiguidade, que a suposição ficou mais frágil [@dewar2002, p. xiii]. A dificuldade está em "sem ambiguidade". "A fornecedora anda estranha" não é um sinal. "Dez dias sem resposta" é.

Três hábitos mantêm as provas vivas:

- **Ponha a data e a condição ao lado do resultado.** "0,2 s, em 12 de março, ônibus com 40 pessoas, leitor na versão 3."
- **Deixe a prova rodando, quando der.** Uma cobrança de teste por dia, com alarme se passar de 0,3 segundo, transforma uma observação em vigilância. A regra que se testa sozinha é o assunto de [aula:fitness].
- **Releia a lista em toda prova, e não só o item testado.** Dois minutos: "o que daqui deixou de ser verdade desde a última vez?".

Uma suposição que nunca volta à conversa depois de marcada como certa é o que a RAND chamaria de juízo endurecido em fato. Foi assim que ela ficou perigosa da primeira vez.

## Dependência tem dois lados, e cada um a vê de um jeito
Na lista da Serra Azul, o site depende da catraca. No papel é uma seta. Entre pessoas é outra coisa.

Mayara de Barros Souza, em tese de doutorado na Universidade Federal de Pernambuco, estudou duas equipes de software com 32 entrevistas, documentos e observação [@souza2026]. Ela distingue quem **inicia** a dependência, porque alguém espera pelo seu trabalho, e quem **recebe**, porque espera pelo dos outros. Quando os dois lados têm a mesma percepção, o trabalho flui melhor. Quando só um enxerga a ligação, surgem tensões. Em um caso, a pessoa que precisava aprovar todas as tarefas de uma designer via a relação nos dois sentidos; a designer só via um [@souza2026, p. 79]. Baixa autonomia e especialização alta favorecem essa cegueira, segundo a proposição da tese [@souza2026, p. 81].

Em uma das equipes, quem estava do lado que inicia relatava urgência constante, e quem esperava com pouco trabalho relatava ansiedade e angústia. Na segunda equipe, a urgência apareceu e a angústia, não [@souza2026, p. 81 e 96]. São dois casos, e a autora trata a proposição como confirmada em parte.

Para o plano, isso vira três hábitos. Escreva cada dependência com **dois nomes**, o de quem entrega e o de quem espera. Pergunte aos dois, separadamente, para que dia combinaram; datas diferentes são comuns. E dê a quem espera algo que não dependa da entrega, para que a espera não vire culpa. O tema tem aula própria em [aula:dependencia].

## O esqueleto que anda
Entre todos os cortes possíveis, um merece ser considerado para a primeira posição em quase todo projeto novo: a versão mais magra que atravessa o sistema de ponta a ponta. Um cartão, um ônibus, um terminal, uma pessoa, um saldo na tela, tudo feio e tudo ligado.

Ela não é a parte mais arriscada em nenhum item isolado. É a que testa a suposição que ninguém lista: **as peças se encaixam**. Partes provadas sozinhas podem falhar juntas, porque cada uma foi conferida com uma ideia diferente do que a vizinha faria. O modelo de Flyvbjerg e colegas, em que um problema passa de componente em componente, é uma descrição do que acontece quando essa conferência fica para o fim [@flyvbjerg2022, p. 607].

Na conta do índice, o esqueleto costuma ter $c$ médio e $q$ alto, porque a chance de **algum** encaixe falhar é grande. Com cinco encaixes, cada um com 10% de chance de surpresa, a chance de haver ao menos uma é $1 - 0{,}9^5$, ou 41%.

Quando não começar por ele? Quando existe uma suposição que mata o projeto e se testa em dois dias. O telefonema vem antes do esqueleto.

## O que a lei brasileira sabe sobre dividir
A administração pública brasileira é obrigada a pensar no assunto. O estudo técnico preliminar precisa trazer as justificativas **para o parcelamento ou não** da contratação, e esse item está entre os cinco que não podem faltar [@lei14133, art. 18, § 1º, VIII, e § 2º]. Repare no "ou não". A lei não manda dividir. Manda explicar.

Para compras, ela diz quando a divisão deve ser recusada [@lei14133, art. 40, § 3º]:

- quando a economia de escala, o custo de administrar vários contratos ou a vantagem do conjunto recomendam o mesmo fornecedor;
- quando o objeto é um **sistema único e integrado**, e dividi-lo traz risco ao conjunto;
- quando a padronização leva a um fornecedor exclusivo.

Para serviços, manda pesar a responsabilidade técnica e o custo de vários contratos contra as vantagens da divisão [@lei14133, art. 47, § 1º].

É um bom checklist fora do governo também. Dividir em cinco fornecedores cria ao menos quatro fronteiras que alguém tem de administrar, e a pergunta "de quem é a culpa quando o conjunto não funciona?" precisa de resposta antes do contrato. Em contratação pública de verdade, a interpretação é da assessoria jurídica e dos órgãos de controle.

## Parar é um resultado previsto
A prova falhou. O plano precisa já ter dito o que acontece. Há quatro saídas, e a escolha fica mais honesta se os critérios foram escritos na semana zero.

| resultado | quando | exemplo |
|---|---|---|
| seguir | a prova passou | catraca responde em 0,2 s |
| ajustar | falhou por pouco, e o conserto cabe no prazo | respondeu em 0,4 s; trocar a antena |
| virar | a suposição caiu, e existe outro caminho | recarga na garagem |
| encerrar | a suposição caiu, e nada a substitui | sem recarga em lugar nenhum, não há cartão |

A quarta linha é a que ninguém escreve. Sem ela, "encerrar" só aparece como fracasso pessoal, e as pessoas farão muito esforço para não ver o resultado. Anote também o que já foi gasto e **não entra na decisão**: as semanas passadas estão pagas nos quatro casos.

## O que muda quando se testa de propósito
Existe prova de que tratar um plano como conjunto de hipóteses funciona? Há a melhor evidência que esta aula encontrou, e ela vem de empresas nascentes.

Arnaldo Camuffo e colegas reuniram quatro experimentos com sorteio, em Milão, Turim e Londres, com 759 empresas. Os dois grupos fizeram o mesmo número de aulas, com os mesmos professores e os mesmos assuntos. Um deles aprendeu também a agir como cientista: formular o problema, declarar hipóteses, desenhar testes que pudessem negá-las e avaliar o resultado [@camuffo2024, p. 7-9]. Depois, o que aconteceu?

| resultado | efeito do treino |
|---|---|
| encerrar a ideia | 9,8 pontos percentuais a mais (p = 0,001) |
| quando encerraram | cerca de 2,7 semanas antes (p = 0,009) |
| mudanças radicais de rumo | sem efeito linear claro; mais empresas com uma ou poucas, menos com nenhuma ou muitas |
| receita acumulada | cerca de 7 mil euros a mais (p = 0,030) |

Os números são do artigo [@camuffo2024, p. 12-17]. O primeiro é o mais instrutivo: **quem testa direito desiste mais, e mais cedo.** Os autores leem isso como dinheiro e tempo poupados em ideias sem futuro.

Cuidados. Muitas empresas não tiveram receita nenhuma, poucas tiveram muita, e em cada experimento separado o efeito na receita é incerto. Quem dava as aulas sabia qual grupo era qual. São empresas novas, e não projetos dentro de uma organização, em que desistir tem outro preço.

Um quinto estudo complica de um jeito útil. Elena Novelli e Chiara Spina examinaram 261 empresas e viram que o efeito depende do estágio. Quem já tinha o modelo de negócio desenhado usou o método para afinar escolhas e foi melhor. Quem ainda estava no começo passou a questionar os fundamentos, ficou com **mais** incerteza e teve resultado econômico pior no curto prazo do que o grupo de comparação [@novelli2024, p. 15 e 17-18]. Testar cedo demais, quando ainda não se sabe o que se está testando, rende dúvida. É a mesma observação da RAND, feita trinta anos antes: o método serve melhor a planos maduros.

# quebre
## Phoenix: a prova cancelada porque ia falhar
Começar pelo que agrada adia a descoberta. Existe um modo mais grave de errar: marcar a prova, perceber que ela vai dar errado e cancelá-la. O caso mais bem documentado que encontramos é o do sistema de pagamento de salários do governo do Canadá, chamado Phoenix.

O plano nasceu em 2009: trocar um sistema de quarenta anos que pagava 290 mil pessoas em 101 órgãos. O orçamento era de 310 milhões de dólares canadenses, metade para o programa, e a economia prometida, de 70 milhões por ano. A estreia veio em fevereiro e abril de 2016. Um ano depois, havia 494.500 pedidos de pagamento pendentes, e os erros somavam 520 milhões entre pagamentos a mais e a menos [@pacp2018]. Atrás de cada pedido, alguém com aluguel para pagar.

O que segue vem do relatório da comissão de contas públicas da Câmara dos Comuns, que se apoia na auditoria federal [@pacp2018]. Leia como quem procura suposições.

| suposição do plano | o que se soube antes da estreia | o que se fez |
|---|---|---|
| cabe em 155 milhões | em 2012, a fornecedora estimou 274 milhões | cortaram funções, sem reexaminar os benefícios prometidos |
| tem o necessário para pagar | das 111 funções examinadas pela auditoria, 30 ficaram fora ou para depois | a estreia seguiu |
| as funções funcionam | das 81 restantes, 20% falharam no teste | não foram testadas de novo |
| cada atendente passará de 200 para 400 pastas | em julho de 2015, faziam cerca de 150 | a meta foi mantida |
| os órgãos estão prontos | consultoria independente recomendou começar por poucos órgãos, com os dois sistemas em paralelo | o relatório não foi considerado |

No centro da tabela falta uma linha. O plano **tinha** uma prova de conjunto: um piloto com um só departamento, em que o sistema antigo continuaria pagando. Em junho de 2015, o piloto foi cancelado, por causa de defeitos graves em funções críticas, de instabilidade e porque não havia tempo de remarcá-lo sem atrasar a estreia. Decidiu-se que, em vez de atrasar, não haveria piloto.

```svg alt="Linha do tempo do Phoenix: 2009 plano; 2012 estimativa de 274 milhões; junho de 2015 piloto cancelado; julho de 2015 produtividade de 150; fevereiro de 2016 aviso ignorado; junho de 2017 pedidos pendentes" legenda="De cima para baixo. Entre o plano e o dano houve quatro momentos em que uma suposição já tinha caído e podia ter mudado a ordem."
<svg viewBox="0 0 400 372" font-family="system-ui"><rect width="400" height="372" fill="#0f1419"/><path d="M92 26V340" stroke="#64748b" stroke-width="3"/><circle cx="92" cy="30" r="8" fill="#6aaeff"/><text x="76" y="35" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">2009</text><text x="110" y="31" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">o plano</text><text x="110" y="51" font-size="15" text-anchor="start" fill="#b9c5d2">economia de 70 milhões por ano</text><circle cx="92" cy="88" r="8" fill="#facc15"/><text x="76" y="93" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">2012</text><text x="110" y="89" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">estimativa: 274 milhões</text><text x="110" y="109" font-size="15" text-anchor="start" fill="#b9c5d2">orçamento: 155; cortam funções</text><circle cx="92" cy="146" r="8" fill="#facc15"/><text x="76" y="151" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">06/2015</text><text x="110" y="147" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">piloto cancelado</text><text x="110" y="167" font-size="15" text-anchor="start" fill="#b9c5d2">defeitos demais para testar</text><circle cx="92" cy="204" r="8" fill="#facc15"/><text x="76" y="209" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">07/2015</text><text x="110" y="205" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">150 pastas por pessoa</text><text x="110" y="225" font-size="15" text-anchor="start" fill="#b9c5d2">o plano contava com 400</text><circle cx="92" cy="262" r="8" fill="#facc15"/><text x="76" y="267" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">02/2016</text><text x="110" y="263" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">aviso: comece por poucos</text><text x="110" y="283" font-size="15" text-anchor="start" fill="#b9c5d2">o relatório não é considerado</text><circle cx="92" cy="320" r="8" fill="#fb8b8b"/><text x="76" y="325" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">06/2017</text><text x="110" y="321" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">494.500 pedidos pendentes</text><text x="110" y="341" font-size="15" text-anchor="start" fill="#b9c5d2">520 milhões em erros</text></svg>
```

Pense no que esse cancelamento fez com a informação. Um piloto que não pode acontecer por excesso de defeitos **já deu o resultado**. A prova falhou antes de começar. Em vez de contar como falha, foi contada como tarefa retirada do cronograma. O plano ficou mais curto, e a suposição, intacta.

O caso tem um segundo ensinamento, sobre quem confere. Houve uma avaliação de prontidão. A direção do projeto tinha autoridade sobre quem avaliava, participou do roteiro das entrevistas e aprovou a lista de pessoas ouvidas. A lista só tinha gente do próprio projeto. **É possível fazer uma prova inteira sem que ninguém de fora da sala saiba de nada.**

::: limite O que não se pode concluir
Um piloto teria evitado o desastre? É provável que o mostrasse a tempo. É honesto dizer que não sabemos o que teria sido feito com o resultado, já que outros avisos foram ignorados. O relatório é de um parlamento, apoiado em auditoria, e descreve falhas de gestão; não ouvimos aqui a versão de cada pessoa. E a escala é rara: poucas equipes pagam 290 mil salários.
:::

## A prova que passou e não devia
Existe o erro contrário ao do Phoenix. A prova é feita, passa, e estava errada. Três caminhos levam a isso, e os três são comuns.

**O limite mudou depois do resultado.** O combinado era 0,3 segundo. Deu 0,45. Alguém observa que o passageiro nem percebe, e todos concordam. Talvez estejam certos. Só que agora a prova não informa mais nada, porque qualquer número teria sido aceito. Se o limite estava errado, corrija-o, registre por quê e **repita o teste**. Mudar a régua e aproveitar a medida é escolher o resultado.

**Provaram uma versão que não vai existir.** O piloto funcionou com duas pessoas da equipe ao lado do guichê, resolvendo tudo na hora. Quando elas forem embora, vai junto a condição que fazia funcionar. Conte a ajuda como parte do resultado: "passou, com 11 intervenções em 50 recargas".

**Só contaram os acertos.** "Fizemos cinquenta recargas" não diz que houve sessenta tentativas. Registre quantas pessoas desistiram antes de completar, porque desistência não gera erro no sistema, e ninguém a vê no painel.

O remédio para os três cabe em uma frase escrita antes: ação, lugar, limite, quantidade, quem confere e o que se fará. A ciência chegou à mesma solução para um problema parecido, e a aula anterior, [aula:docdesenho], conta como.

## Pix: a mesma pergunta, com outra resposta
Quatro anos depois, o Banco Central do Brasil precisava ligar muitas instituições a um sistema de pagamentos que não podia parar. O desenho da entrada está no regulamento, com datas [@bcb217, p. 12 e 38-40].

1. **Antes de tudo, cada instituição prova a sua parte.** Só participa do lançamento quem for aprovado nas etapas de cadastro e de homologação até 16 de outubro de 2020.
2. **5 de outubro: só o catálogo de chaves.** O diretório começa sozinho, em operação restrita. Mais de 25 milhões de chaves foram registradas nos primeiros dias [@bcbpix2023, p. 7].
3. **3 de novembro: pagamentos de verdade, com pouca gente pagando.** Cada instituição escolhe quem pode pagar. A amostra deve refletir o perfil dos clientes, e recomenda-se incluir pessoas da própria casa e quem tenha conta em outras instituições.
4. **16 de novembro: todos.**

Três escolhas merecem ser copiadas. **A prova acontece no ambiente real**, com dinheiro real, em horário reduzido. **A amostra foi desenhada para achar problemas**: quem tem conta em dois bancos testa a ligação entre eles, que é onde os sistemas costumam quebrar. E **a falha estava prevista**. O regulamento diz o que acontece com quem apresentar problema e não resolver: participantes obrigatórios entram na operação plena assim que consertarem, e os facultativos voltam para a homologação a partir de 1º de dezembro [@bcb217, p. 39]. O resultado "não passou" tinha um caminho escrito.

| | Phoenix | Pix |
|---|---|---|
| prova de conjunto antes da estreia | prevista e cancelada | prevista e feita |
| quem participou da prova | equipe do projeto | amostra de clientes reais |
| o que acontece com quem falha | nada previsto | regra escrita |
| o que o sistema antigo fazia enquanto isso | deu lugar ao novo | TED, DOC e cartões seguiram |

A última linha é a mais importante e a menos comentada. O Pix **acrescentava** um meio de pagamento; se falhasse em novembro, o país continuaria pagando contas. O Phoenix **substituía**. Quando o novo substitui o velho, a proteção é manter os dois por um tempo. A comparação para por aí: um caso é narrado por quem o auditou, e o outro, por quem o fez. Um relatório de gestão do próprio Banco Central tem interesse em contar uma boa história. As datas e as regras, por estarem em norma, são verificáveis.

Escolher por onde a mudança começa e em que ondas avança está em [aula:primeirajornada] e [aula:ondas].

## Entregar em partes funciona? O que se sabe
A convicção de que partes pequenas e frequentes dão certo é quase unânime. A evidência aponta para o mesmo lado e é mais fraca do que a convicção.

| estudo | o que olhou | o que achou |
|---|---|---|
| Eisenhardt e Tabrizi, 1995 [@eisenhardt1995] | 72 projetos de produto em empresas de computadores | várias iterações, muito teste e marcos frequentes acompanham mais velocidade; planejar e premiar prazo, não |
| MacCormack e outros, 2001 [@maccormack2001] | 29 projetos de software para internet | retorno cedo do mercado e investimento em arquitetura acompanham melhor desempenho |
| Mohagheghi e Jørgensen, 2017 [@mohagheghi2017] | 35 projetos do setor público da Noruega | entrega frequente e escopo flexível acompanham mais sucesso |
| Holgeid e Jørgensen, 2020 [@holgeid2020] | respostas de 71 profissionais da Noruega sobre projetos de 2016 a 2018 | escopo flexível e entregas frequentes em produção acompanham mais benefício percebido |

Repare no verbo. Todos os estudos observam o que **acompanha** o sucesso. Ninguém sorteou projetos para entregar em partes ou de uma vez. Equipe competente, cliente presente e problema bem entendido produzem entregas frequentes **e** bons resultados, e a entrega frequente pode ser em parte sintoma. Há ainda a escolha de quem responde. As 71 pessoas do último estudo participavam de um seminário sobre desenvolvimento ágil em grande escala, como os próprios autores avisam [@holgeid2020, p. 53]. No mesmo levantamento, as práticas ágeis eram mais raras quanto maior o projeto: 76% nos pequenos e 41% nos muito grandes [@holgeid2020, p. 52]. Ou seja, a prática falta justamente onde o risco é maior.

O segundo estudo traz um detalhe que corrige um exagero comum. As equipes flexíveis tinham investido **mais** em arquitetura, e não menos. Para mudar de ideia barato, é preciso que as partes já estejam separadas.

A posição defensável é esta: dividir em partes com prova tem um bom argumento teórico, apoio observacional coerente em contextos diferentes e nenhum experimento que conheçamos em projetos de software. O apoio causal vem de longe, das empresas nascentes.

## Quando a organização aprende a matar cedo: o laboratório que mudou a ordem
A indústria de remédios vive o problema desta aula em escala cruel. A maior parte das moléculas falha, e a falha costuma aparecer no fim, depois de anos de gasto. A ordem tradicional prepara tudo com cuidado, como se a molécula fosse dar certo, e só então pergunta se ela funciona.

A Eli Lilly criou uma unidade pequena e independente, a Chorus, com a missão de chegar depressa e barato à **prova de conceito**, o primeiro sinal de que a molécula faz efeito em pessoas, deixando para depois o que só interessa às sobreviventes. Os responsáveis relatam, em um balanço de dez anos, ganhos substanciais de tempo e de custo em relação ao caminho tradicional [@owens2015].

É a ordem do índice aplicada a laboratórios: antes de aperfeiçoar a fábrica do comprimido, descubra se o comprimido merece uma fábrica. Duas ressalvas. O balanço foi escrito por quem trabalha na unidade, e lemos dele só o resumo. E "matar cedo" tem um erro próprio, o de descartar uma ideia boa por causa de um teste apressado. O custo desse erro não aparece em relatório nenhum, porque ninguém vê o remédio que não existiu. Nos seus planos, pergunte dos dois lados: quanto custa seguir com algo ruim, e quanto custa abandonar algo bom?

## Quando dividir estraga
**A fronteira cai no lugar errado.** Se "cobrar" e "recarregar" compartilham a regra de arredondamento do saldo, separar as partes cria duas versões da regra. Cada prova passa, e o saldo não fecha. O sinal é uma parte que precisa pedir licença à outra toda semana.

**O custo fixo de cada parte é alto.** Se cada publicação exige um dia de aprovação e um fim de semana de gente acordada, doze partes custam doze fins de semana. Barateie a publicação primeiro. Enquanto ela for cara, partes maiores são uma resposta sensata.

**A parte provisória fica para sempre.** A recarga na garagem era um desvio de três meses. Funcionou, e ninguém mais voltou ao assunto. Escreva, na própria parte, a condição que a retira.

**As partes difíceis ficam sempre para depois.** Um plano em que o próximo passo nunca é o perigoso parece saudável por meses: tudo verde, tudo entregue. Olhe a lista das suposições, e não a das entregas. Se nenhuma mudou de estado em um mês, o plano não está aprendendo.

## E se você não souber o que está supondo?
Todo o método desta aula parte de uma lista. Svenja Sommer e Christoph Loch estudaram a situação em que ela não pode ser feita: a **incerteza imprevisível**, quando a equipe nem sabe quais fatores importam. Nesse caso, dizem, há duas estratégias. Aprender por tentativa e erro, ajustando o alvo ao que aparece. Ou correr vários caminhos ao mesmo tempo e escolher o melhor no fim. O modelo deles compara as duas conforme a complexidade do projeto e o custo de cada uma [@sommer2004].

A crítica acerta. Um plano com sete suposições escritas dá uma sensação de controle que pode ser falsa: a oitava é a que derruba. Duas defesas ajudam. Reserve uma parte do tempo para **olhar sem pergunta**, como passar um dia inteiro no terminal só observando. E trate a primeira surpresa como informação sobre a lista, e não só sobre o item. Se algo que ninguém tinha escrito acabou de acontecer, a pergunta seguinte é "o que mais, da mesma família, também não escrevemos?".

## Quem paga pela prova
**Quem está no piloto.** A linha de ônibus escolhida para testar recebe os defeitos primeiro. Se ela é sempre a do bairro que reclama menos, o risco está sendo distribuído pela força de cada bairro. Alterne, avise, ofereça a volta ao jeito antigo e pague pelo incômodo: passagem grátis no dia em que a catraca falhar.

**Quem pode dizer que a suposição é falsa.** A atendente do guichê 4 sabe há dois anos que o caixa não conversa com nada. Ela não está na reunião. Quando a equipe "descobre" na semana 5, o mérito vai para o método, e ninguém menciona que uma pessoa já sabia.

**Quem propõe encerrar.** Nos experimentos com empresas, desistir mais cedo contou como bom resultado. Dentro de uma organização, quem encerra um projeto pode perder a equipe e a promoção. Se desistir é castigado, as provas serão desenhadas para passar. A regra que muda isso não é técnica: a direção precisa agradecer em público, com nome, pela primeira parte que terminou em "não".

**Quem espera pelo que mais precisa.** Pôr o risco na frente deixou o saldo no site para o fim, e era o que os passageiros mais pediam. É uma escolha com custo para gente real. Diga a eles a data e o motivo.

# agora
## O plano da Serra Azul, refeito
**Cartão recarregável. Plano, versão 2.** Responsável: Rafa. Prazo de validade das suposições: até 30 de setembro. Resultado final: em outubro, 60% dos passageiros da linha 12 pagam com cartão, e a diferença de caixa fica abaixo de 5 reais por dia.

**Primeiro dia (lento e barato).** Pedir teste de recarga à dona do caixa. Encomendar dois leitores. Pedir ao jurídico a leitura do contrato dos terminais.

| ordem | parte | suposição e origem | prova | se falhar |
|---|---|---|---|---|
| 0 | conversa e chamada de teste, 2 dias | o caixa aceita crédito de fora; folheto de 2023 | um crédito de 1 real aparece no caixa do guichê 4 | recarga na garagem |
| 1 | uma viagem inteira, 2 semanas | as peças se encaixam; ninguém testou | Dona Cida recarrega, viaja e vê o saldo, em um dia útil | parar e refazer o encaixe |
| 2 | recarga nos 8 terminais, 3 semanas | o equipamento antigo funciona; não sabemos | 50 recargas em cada um dos 3 mais antigos, sem erro | bancas de jornal perto dos 3 |
| 3 | cobrança na linha 12, 2 semanas | leitor responde em 0,3 s com o ônibus cheio; medido em bancada | 1.000 cobranças, 95% abaixo de 0,3 s | trocar a antena; adiar a linha |
| 4 | saldo no site, 3 semanas | as pessoas olham o saldo antes de sair; palpite | 200 consultas na primeira semana | aviso por mensagem |

**Sinais de alerta.** Dona do caixa sem resposta em 10 dias. Mais de 2 leitores com defeito no mês. Prefeitura adia a renovação da linha 12.

**Encerramos se** não houver nenhum lugar para recarregar a menos de dez minutos a pé do ponto final. **Quem decide:** Lúcia, diretora de operação, em até dois dias depois de cada prova.

**Fora deste plano.** Aplicativo de celular; as outras 14 linhas.

Os números são inventados. Repare que a prova da parte 2 não usa os terminais modernos, que a linha de "se falhar" nunca diz "resolver", e que a decisão de encerrar foi escrita por gente que gosta do projeto.

## Um caminho só, quando as frentes se parecem
A linha 12 funcionou. Lúcia quer o cartão nas outras cinco garagens da Serra Azul no ano seguinte, e pede um plano a cada gerente. Chegam cinco documentos. Um tem 40 linhas. Outro cabe em um bilhete. Um terceiro diz "80% pronto" sem dizer de quê.

Rafa propõe trocar os cinco por um caminho único. Ivo, da garagem menor, responde: "aqui são nove ônibus. Seu caminho vai me dar mais trabalho do que o cartão". Uma gerente da garagem grande diz o contrário: quatro passos não descrevem o que ela tem de fazer.

Os dois têm um ponto. Ivo paga por passos de que não precisa. A gerente teme que a dificuldade dela suma em uma tabela igual para todos. Rafa quer comparar, e Lúcia quer saber, sem ligar para cinco pessoas, onde pôr ajuda.

| Saída | A favor | Contra |
|---|---|---|
| Cinco planos próprios | Cada um serve a quem o escreveu | Ninguém compara, e a segunda garagem não aprende com a primeira |
| Um método comprado pronto | Já vem completo | O time aprende o método antes de instalar o primeiro leitor |
| Um caminho com os mesmos passos, e o tamanho livre | Cinco situações cabem em uma folha | Um passo inútil aqui ou ali, e a conversa para dispensá-lo |

Ficou a terceira. Na prática da autora, o caminho se desenha **uma vez**, e cada passo termina em algo que se vê.

| Passo | Terminou quando |
|---|---|
| 1. Acesso | A equipe entra na garagem e na rede sem pedir favor |
| 2. Leitores | Todo ônibus cobra um cartão de teste |
| 3. Recarga | Um passageiro recarrega no ponto mais usado da região |
| 4. Entrega | O caixa fecha sete dias com diferença abaixo do limite, e a garagem resolve um defeito sem ligar para o projeto |

O acordo com Ivo tem uma linha: **o caminho é igual, o tamanho não**. Quando um passo não se aplica, ele é marcado assim, com o motivo. "Passo 3: não se aplica, porque a região já recarrega no terminal central." Isso é diferente de pular calado. A garagem grande anexa a lista dela ao passo 2 e mostra 60 ônibus onde Ivo mostra nove.

A folha de cima cabe em uma página, com nove linhas: recomendação; o que se pede, a quem e até quando; o que entra, o que sai e o que fica para depois; o caminho; a ordem das garagens e o porquê; dependências; o que cada pessoa já disse que faz; se as horas fecham, e as saídas se não fecharem; riscos. O que ficou para depois é anotado, e não construído às escondidas.

No alto, vai uma frase que muda o tom da leitura: **"Versão 1. Serve para começar e vai mudar. Revisão em 12 de março."** Ela convida à crítica cedo. Só funciona se a revisão acontecer no dia marcado e se alguém escrever o que mudou e por quem. Uma "versão 1" que chega intacta a dezembro era um contrato disfarçado.

Repetir o mesmo caminho rende? Bradley Staats e Francesca Gino examinaram dois anos e meio de registros de uma linha de análise de crédito imobiliário em um banco japonês. No mesmo dia, quem repetia a mesma tarefa produzia mais. Ao longo de vários dias, a **variedade** é que ajudava [@staats2012]. O achado apoia o caminho repetido e avisa do limite: a mesma dupla instalando leitores por cinco garagens seguidas tende a parar de aprender. Troque alguém de passo no meio. Lemos o resumo, e são tarefas curtas, longe de uma obra de semanas.

**O preço da escolha.** Ivo preencheu uma linha que não lhe serviu. E a primeira garagem andou devagar, porque era ela quem descobria os defeitos do caminho.

::: exercicio O seu caminho em poucos passos
Escolha um trabalho que a sua equipe repete em lugares diferentes. Escreva até cinco passos, cada um com "terminou quando". Depois escreva a resposta a quem diz: "o meu caso é diferente".
:::
::: solucao
Para levar uma exposição a quatro bibliotecas: espaço medido (a planta tem as tomadas marcadas), transporte (as caixas foram conferidas na chegada), montagem (uma visitante faz o percurso sozinha), semana aberta (sete dias sem peça fora do lugar), devolução (a lista volta assinada). À colega: "Em que passo ele é diferente? Se um passo não serve, escrevemos por quê. Se falta um, talvez falte para os outros também".

**Correção, de 0 a 5.** Os passos terminam em algo que outra pessoa pode ver (2). O caminho aceita "não se aplica" com motivo (1). A resposta pergunta onde está a diferença antes de defender o padrão (1). Há uma data para rever o caminho (1).
:::

**Um degrau acima.** Quem é principal protege a diferença verdadeira: se três garagens dispensam o mesmo passo, o caminho está errado, e não as garagens. Uma diretora usa a folha para mandar ajuda ao passo parado. No dia em que a usar para premiar a garagem mais rápida, os passos passarão a terminar no papel.

## O que fazer na segunda-feira
1. **Escolha um plano em andamento** e escreva, ao lado de cada item, "o que alguém verá quando isto terminar". Os itens sem resposta são tarefas. Junte-as à parte a que servem.
2. **Faça a pergunta dos três nomes:** quem, fora da equipe, pode sozinho parar este plano? Cada nome é uma suposição.
3. **Dê um índice às suposições.** Uma coluna para o custo de conferir, outra para a dúvida, de 1 a 5. Divida. Comece pela menor.
4. **Procure o teste de dois dias** para a primeira da fila. Se não houver, pergunte a quem usa o sistema hoje.
5. **Escreva a frase de encerramento** antes de saber o resultado.
6. **Dispare o que é lento e barato.**
7. **A cada prova, mude o plano por escrito**, nem que seja para dizer "nada mudou". Três "nada mudou" seguidos pedem provas mais duras.

Quando **não** fazer isso tudo: trabalho repetido e conhecido, de poucos dias, com volta barata. Um plano de suposições para trocar uma lâmpada é teatro.

## Exercícios
::: exercicio 1. Tarefa, parte ou suposição?
Classifique e conserte o que não for parte: (a) "criar o banco de dados"; (b) "uma leitora renova o empréstimo pelo telefone sem falar com ninguém"; (c) "a operadora de telefonia aceita o nosso volume de chamadas"; (d) "testes de carga"; (e) "80% do cadastro migrado".
:::

::: solucao
(a) Tarefa. Vira parte quando servir a alguém: "a leitora vê seus empréstimos na tela". (b) Parte, com prova embutida no nome. (c) Suposição. Falta o número, a origem e quem confere: "aceita 30 chamadas simultâneas; site da operadora; Bia liga na terça". (d) Tarefa que se confunde com prova. Diga o que se quer saber: "com 30 chamadas ao mesmo tempo, a renovação leva menos de 2 minutos". (e) Medida de avanço. Pode esconder o problema, porque os 20% que faltam costumam ser os registros estranhos. Prefira "os 200 registros mais estranhos foram migrados e conferidos à mão".
:::

::: exercicio 2. A ordem certa
Quatro partes independentes: A custa 6 semanas e a suposição tem 30% de chance de ser falsa; B, 1 semana e 5%; C, 4 semanas e 50%; D, 2 semanas e 20%. (a) Ordene. (b) Qual é a de maior risco, e em que posição ficou? (c) O que muda se C depende de D?
:::

::: solucao
(a) Índices: A, $6/0{,}3 = 20$; B, $1/0{,}05 = 20$; C, $4/0{,}5 = 8$; D, $2/0{,}2 = 10$. A ordem é C, D e depois A e B em qualquer ordem, porque empatam.

(b) C é a mais duvidosa e ficou em primeiro. Aqui a regra popular acertou. Se C custasse 12 semanas, o índice iria a 24 e ela ficaria em último, com a mesma dúvida de 50%.

(c) C não pode mais ser a primeira. Compare o par D e C, tratado como um bloco, com A e B. O bloco custa em média $2 + 0{,}8 \times 4 = 5{,}2$ semanas e falha com chance $1 - 0{,}8 \times 0{,}5 = 0{,}6$. Índice 8,7, ainda o menor. A ordem fica D, C, A, B. O truque do bloco vale para esse caso, em que uma parte puxa a outra.
:::

::: exercicio 3. Vale o teste?
Uma parte custa 5 semanas. A suposição tem 20% de chance de ser falsa. Há três testes: perguntar ao fornecedor (1 hora, percebe 10% dos casos falsos); chamada de teste (3 dias, percebe 70%); protótipo completo (4 semanas, percebe 98%). Semana de 5 dias de 8 horas. Quais se pagam? Qual você faria?
:::

::: solucao
Cada teste poupa, em média, $q\,d\,c$. Perguntar: $0{,}2 \times 0{,}1 \times 5 = 0{,}1$ semana, isto é, 4 horas, por 1 hora. Paga-se. Chamada de teste: $0{,}2 \times 0{,}7 \times 5 = 0{,}7$ semana, ou 3,5 dias, por 3 dias. Paga-se por pouco. Protótipo: $0{,}2 \times 0{,}98 \times 5 = 0{,}98$ semana, por 4. Não se paga.

A escolha madura olha para a combinação. Pergunte primeiro. Se o fornecedor disser "sim", isso quase não muda nada, porque ele diria sim de qualquer jeito, e a chamada de teste continua valendo quase o mesmo. Se disser "não", você ganhou cinco semanas em uma hora. E veja se a chamada não sai mais barata: com 1 dia em vez de 3, ela deixa de ser uma decisão apertada.
:::

::: exercicio 4. Uma prova que não prova
"Fizemos o piloto com 20 funcionárias da própria empresa, na sede, durante uma semana. Zero reclamações. Podemos liberar para as 40 lojas." Aponte quatro defeitos e reescreva a prova.
:::

::: solucao
As funcionárias conhecem o sistema e têm motivo para não reclamar. A sede tem rede boa, e as lojas talvez não. Uma semana não inclui fim de mês. "Zero reclamações" não diz quantos usos houve: com 20 usos sem falha, ainda cabe uma taxa de falha de até uns 14%. Falta um quinto: ninguém disse o que faria se houvesse reclamação.

Uma versão melhor: "duas lojas, escolhidas entre as de pior conexão, usam o sistema por cinco semanas, incluindo um fechamento de mês, com o processo antigo à mão. Passa se 95% das vendas forem registradas sem ajuda e o caixa fechar com diferença menor que 10 reais em todos os dias. Quem confere é a auditoria. Se não passar, as outras 38 lojas esperam, e a equipe volta para as duas."
:::

::: exercicio 5. Qualificação: o plano que não pode atrasar
**O caso, fictício.** O estado de Araripe vai trocar o sistema que paga 60 mil professoras. O contrato do sistema antigo termina em 31 de dezembro. Estamos em 1º de agosto. Você recebeu:

1. O plano tem quatro partes por camada: banco, cálculo, telas, integração com o banco pagador. O piloto, em novembro, é a quinta.
2. Banco e cálculo estão "95% prontos". Integração não começou.
3. Existem 212 regras de pagamento. A equipe conferiu 60, as mais usadas, e todas bateram com o sistema antigo.
4. A supervisora da folha, há 22 anos no cargo, escreveu em junho: "as regras de licença por doença não estão em documento nenhum". Ninguém respondeu.
5. A fornecedora antiga aceita prorrogar por três meses, por um preço que o secretário chama de "absurdo": 4 milhões.
6. O secretário anunciou a data na televisão.
7. Em um teste interno, a folha de uma escola rodou em 40 minutos. São 1.900 escolas, e a janela é de 12 horas.

Em até uma página, diga ao secretário o que fazer nas próximas quatro semanas, que plano B manter e o que não prometer. Há mais de uma resposta defensável.
:::

::: solucao
**As suposições que mandam.** O item 7 é uma conta. Se as escolas rodarem uma por vez, são $1.900 \times 40$ minutos, cerca de 1.270 horas, mais de cem vezes a janela. Pode ser que rodem em paralelo, ou que o tempo não cresça com o número de escolas. Ninguém sabe, e o teste custa dias. O item 4 é o segundo: há regras que ninguém escreveu, e quem as conhece já avisou. O item 3 esconde um teste positivo. As 60 mais usadas são as que mais gente já conferiu; as 152 restantes são onde moram as licenças, os atrasados e as decisões judiciais.

**O defeito do plano.** Partes por camada deixam a primeira prova real para novembro. "95% prontos" não é observação. E o piloto, na quinta posição, repete o arranjo do Phoenix: se faltar tempo, será o primeiro corte.

**Quatro semanas.** (1) Dias 1 a 3: rodar a folha de 50 escolas juntas e medir. (2) Semana 1: sentar com a supervisora e escrever as regras de licença, com crédito a ela. (3) Semanas 1 a 4: uma escola inteira, da matrícula da professora ao arquivo aceito pelo banco pagador, com valor de 1 real. (4) Ao mesmo tempo, sortear 30 das 152 regras, com peso para as que envolvem doença e atrasados. (5) Imediatamente, porque é lento e barato: pedir à fornecedora a minuta da prorrogação.

**Plano B.** Uma resposta: assinar a prorrogação já. Quatro milhões divididos por 60 mil pessoas são cerca de 67 reais por professora, e um mês de salários errados custa mais do que isso em dinheiro, em processos e em aluguel atrasado. Outra resposta, também defensável: negociar uma **opção**, com pagamento menor agora pelo direito de prorrogar até 30 de setembro, e decidir com o resultado das quatro semanas. A segunda é melhor se a fornecedora aceitar, e pior se a demora em assinar fizer a proposta sumir. Quem escolhe precisa dizer o que faz em cada caso. A contratação tem regras legais próprias: o jurídico entra no primeiro dia.

**O que não prometer.** A data para todos. Dá para prometer que ninguém ficará sem salário em janeiro, porque o plano B garante isso, e que em 1º de setembro o secretário terá um fato, e não uma porcentagem.

**Correção, de 0 a 10.** Fazer a conta do item 7 e tratá-la como dúvida a testar, e não como sentença (2). Trazer a supervisora para o centro, com reconhecimento (2). Ver o teste positivo no item 3 (1). Trocar o corte por camada por uma escola inteira (1). Pôr o plano B em termos de quem sofre, com preço por pessoa (2). Separar o que se promete do que se espera (1). Dar critério de decisão com data (1). Quem recomenda "trabalhar nos fins de semana" não passa de dois.
:::

## Um estudo pequeno que dá para fazer
**Pergunta.** Pedir à equipe um índice de custo e dúvida, em vez de uma lista de riscos, muda a ordem do plano para melhor?

**Método.** Reúna 12 planos antigos, de projetos encerrados, em que se sabe qual suposição caiu e quando. Apague o desfecho. Trinta pessoas recebem três planos cada e propõem a ordem das partes. Metade faz antes uma lista de riscos; metade calcula o índice. O sorteio decide quem faz o quê.

**Medida.** Semanas que a ordem proposta teria gasto até descobrir a suposição que de fato caiu. Compare também com a ordem original.

**Ameaças.** Só se conhece a queda que aconteceu; outra poderia ter caído antes. Quem lembra do projeto precisa sair da amostra. Trinta pessoas mostram apenas diferenças grandes, e isso deve estar escrito no plano, publicado antes da coleta.

**O que mudaria a prática.** Se a lista de riscos fizer igual, use a lista, que dá menos trabalho. Se as duas perderem para "pergunte a três pessoas que usam o sistema", jogue fora o índice e saia do prédio.

# lembrar
## Quanto planejar o que não se conhece
::: debate Hipóteses escritas ou exploração
**A favor de escrever suposições e testá-las em ordem.** Quatro experimentos com 759 empresas mostram gente desistindo mais cedo de ideias ruins e, em média, com receita maior [@camuffo2024]. O raciocínio do índice diz por onde começar. E uma suposição escrita pode ser contestada por quem sabe mais.

**A favor de explorar sem lista.** Quando nem os fatores são conhecidos, a lista dá falsa segurança. Sommer e Loch propõem aprender por tentativa ou manter vários caminhos em paralelo [@sommer2004]. Novelli e Spina viram que o método trouxe mais incerteza e resultado pior, no curto prazo, para quem ainda não tinha definido o negócio [@novelli2024].

**Em que condição cada lado tem razão.** A pergunta que separa os dois é "vocês conseguem dizer o que os faria desistir?". Se conseguem, há hipóteses: teste-as em ordem. Se não conseguem, ainda não há plano, e o trabalho da vez é explorar, com prazo e orçamento pequenos. A maioria dos projetos de software em organizações existentes está no primeiro caso para a tecnologia e no segundo para o comportamento das pessoas. Esta última frase é juízo da aula.
:::

## Prometer uma data ou uma descoberta
Quem paga quer uma data. Quem constrói só pode prometer, com honestidade, a próxima descoberta. Há um acordo possível: prometer com firmeza o **dia da próxima prova** e, com faixa, o dia do resultado final. Cada prova estreita a faixa. Uma direção que recebe, a cada três semanas, um fato e uma faixa menor costuma parar de pedir porcentagens. "Costuma" é experiência relatada, e não medida; não encontramos estudo que a teste. A conversa sobre faixas e compromissos está em [aula:estimativa].

## O que está em aberto
::: aberto Dividir em partes com prova causa projetos melhores?
**Pergunta.** Os estudos em software mostram associação [@mohagheghi2017; @holgeid2020]. O efeito existe quando se compara o mesmo tipo de equipe e de problema?

**Como investigar.** Uma organização com muitos projetos pequenos pode sortear quais recebem um dia de apoio para reescrever o plano em partes, suposições e provas. Medir, um ano depois, semanas gastas até a primeira suposição derrubada, e benefício avaliado por quem não sabe do sorteio. **Ameaça.** As equipes conversam, e o método se espalha para o grupo de comparação. **Mudaria a conclusão** um ganho igual em equipes que receberam um dia de apoio sobre outro assunto.
:::

::: aberto Quem consegue pôr número na dúvida?
**Pergunta.** O índice precisa da chance de uma suposição ser falsa. As equipes acertam a ordem dessas chances, ainda que errem os valores? A teoria dos testes em sequência supõe probabilidades conhecidas [@unluyurt2025, p. 3], e aqui elas são palpites.

**Como investigar.** Registrar as chances antes, em dezenas de projetos, e conferir depois quantas suposições de cada faixa caíram. **Ameaça.** Suposição declarada duvidosa recebe mais cuidado e por isso cai menos. **Mudaria a prática** descobrir que quem está fora da equipe ordena melhor do que quem está dentro.
:::

::: aberto Encerrar cedo é bom para quem trabalha no projeto?
**Pergunta.** Nos experimentos, encerrar conta como sucesso para a empresa [@camuffo2024, p. 6]. Dentro de organizações, o que acontece com a carreira, a saúde e a disposição de falar de quem encerra?

**Como investigar.** Acompanhar por dois anos pessoas de projetos encerrados cedo, encerrados tarde e concluídos, com entrevistas e dados de carreira, com consentimento. **Ameaça.** Quem se saiu mal pode ter saído da empresa e do estudo. **Mudaria a prática** ver que encerrar cedo custa caro para quem teve coragem: nesse caso, ensinar o método sem mudar a recompensa seria pedir sacrifício.
:::

## O que levar desta aula
**Um plano é uma fila de apostas.** Escreva cada parte com a suposição de que depende e com a prova que poderia derrubá-la.

**Teste verde na máquina não prova nada sobre o mundo.** Para conferir uma suposição, alguém precisa sair do prédio.

**Ordene pelo preço da informação**, custo dividido pela dúvida, e não só pelo tamanho do risco. Dispare no primeiro dia o que é lento e barato.

**Tenha um plano B antes do teste.** Sem ele, a resposta não muda nada.

**Escreva quando vai parar** enquanto ainda gosta do projeto.

**Uma prova cancelada porque ia falhar já falhou.** Conte-a como resultado.

**Pergunte quem já sabe.** Na maioria dos planos, alguém conhece a ponte caída e está esperando ser perguntado.
