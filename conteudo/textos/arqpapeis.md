# ideia
## O papel aparece nas trocas, e não no crachá
Quem pergunta "o que faz uma arquiteta?" recebe uma lista de tarefas. A lista é longa, muda de empresa para empresa e não ajuda ninguém na segunda-feira. Esta aula faz outra pergunta: **o que muda no trabalho das outras pessoas porque ela existe?**

A resposta mora nas trocas. Teca não entrega software. Ela entrega uma opção que a product owner não tinha, um número que cabe no calendário do gerente, uma regra que evita que duas unidades se desencontrem. Se nada disso chega a tempo, o cargo existe e o papel não.

::: definicao Acordo de troca, nesta aula
Uma combinação escrita entre a arquiteta e outra pessoa, com cinco partes:

**o que ela recebe**, sem o que não consegue ajudar;

**o que ela leva**, em uma forma que a outra pessoa usa;

**quando**, com um primeiro encontro e um retorno;

**quem decide**, com nome;

**o que volta**, depois que a decisão encontrou a prática.
:::

A quinta parte não estava na primeira passada e é a que mais falta. Uma decisão que nunca volta para quem a propôs ensina zero.

Quem responde por cada tipo de decisão é assunto de [aula:papeis] e de [aula:raciprojeto]. O modo como **times** inteiros se relacionam está em [aula:interacao]. Aqui o foco é a conversa entre a arquiteta e **cada pessoa**.

## A palavra carrega uma separação antiga, e ela tem dono
"Arquitetura" veio da construção, e com ela veio uma história que raramente se conta nas empresas de tecnologia. Joana Silva, em tese de doutorado na Universidade Federal de Minas Gerais, segue o caminho pelo qual **desenhar** se separou de **construir**. No tratado de Alberti, impresso em 1485, a arquitetura já aparece como atividade da razão, autônoma da obra [@silva2021, p. 11]. Quando as decisões passaram a ser desenhadas fora do canteiro, os pedreiros deixaram de participar da criação, e o trabalho que eles coordenavam por dentro passou a receber comando de fora [@silva2021, p. 70].

A tese parte de Sérgio Ferro, arquiteto e pintor brasileiro, para quem esse desenho separado é também um instrumento de poder sobre quem constrói. E não para na crítica. Silva mostra o outro lado: solto da obra, o desenho virou ferramenta de pensar, e pode servir para uma conversa que inclua quem constrói e quem mora.

Um time de software não é um canteiro. Quem programa costuma ter salário, voz e a chance de mudar de emprego. Mesmo assim, o alerta atravessa a distância. **Todo desenho feito longe de quem executa faz duas coisas ao mesmo tempo: ajuda a pensar e distribui poder.** Um acordo de troca honesto olha para as duas. A pergunta "o que você leva?" cuida da primeira. "O que volta?" e "quem decide?" cuidam da segunda.

## Quatro desenhos do papel, e cada um muda a conversa
Não existe um papel de arquitetura. Existem desenhos, defendidos por pessoas diferentes, com motivos diferentes.

**Quem ensina.** Martin Fowler, escrevendo sobre a Programação Extrema, descreve uma referência técnica que passa o dia entre quem programa, ajudando e mostrando. Em vez de tomar as decisões importantes, ela ensina outras pessoas a tomá-las, e com isso multiplica o que sabe [@fowler2004].

**Quem presta serviço.** Roland Faber, citado na primeira passada, tratou a arquitetura como serviço a quem desenvolve. Segundo o resumo que um grupo da Universidade de São Paulo faz do trabalho, há uma fase de preparo, com requisitos de qualidade, visão geral e um esqueleto que roda, e uma fase de apoio, em que a pessoa se senta com o time e programa junto [@dediana2010, p. 9].

**Quem se reúne em grupo.** O mesmo grupo da USP descreve o terceiro desenho, usado na Locaweb: nenhum cargo separado. Cada time cede uma pessoa, e o conjunto delas cuida do que atravessa times [@dediana2010, p. 3].

**Quem ocupa três alturas.** Antonio Martini, em tese de doutorado na Universidade Chalmers, estudou grandes empresas suecas e propôs três papéis ligados: uma pessoa chefe, com as decisões de alto nível; pessoas intermediárias, cada uma cuidando de um conjunto de times; e uma pessoa dentro de cada time [@martini2015tese, p. 165-167].

| Desenho | De onde vem a autoridade | Onde costuma falhar |
|---|---|---|
| Ensinar | Do respeito técnico | Não alcança quarenta times |
| Prestar serviço | Da utilidade percebida | Só trabalha para quem pede |
| Grupo dos times | Da presença de todos | A agenda do time vence a do grupo |
| Três alturas | Do cargo, em parte | O degrau do meio não é reconhecido |

A última coluna reúne avisos dos próprios textos e inferências desta aula. Um detalhe de Martini vale ouro: nas empresas que estudou, o degrau do meio e o de dentro do time muitas vezes **já existiam na prática, sem nome**. Por não terem nome, não tinham hora na agenda, e a dívida de arquitetura crescia no vão entre os times [@martini2015tese, p. 165-166].

Antes de combinar trocas, então, descubra em qual desenho você está. Teca é uma pessoa para cinco unidades: está entre o serviço e as três alturas, sem ninguém nos degraus de baixo. Por isso a tech lead aparece na conversa mais importante da semana.

## Cada papel traz uma falta diferente
Por que combinar entradas com quatro pessoas, e não com uma? Porque o que falta à arquitetura mora em lugares diferentes.

Eduardo Almeida, da Universidade Federal da Bahia, com Iftekhar Ahmed e André van der Hoek, entrevistou 27 pessoas arquitetas, 13 delas no Brasil, e depois ouviu outras 46 em um questionário [@almeida2022, p. 4-5]. O assunto eram as reuniões em torno do quadro branco. Uma das perguntas foi o que **faltou** nas reuniões que deram trabalho depois. Cada pessoa marcava até cinco itens de uma lista de dezesseis.

```svg alt="Barras com o número de menções: informação sobre o problema, 29; o que pesa mais, 24; como saber se deu certo, 19; suposições que resistem, 19; detalhes da construção, 19" legenda="As cinco faltas mais marcadas por 46 pessoas arquitetas no estudo de Almeida e colegas. À direita, em leitura desta aula, a cadeira onde a resposta costuma estar."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="388" y="20" font-size="15" text-anchor="end" fill="#a9b7c6">marcações em 46 pessoas</text><text x="12" y="44" font-size="15" text-anchor="start" fill="#e6edf3">informação sobre o problema</text><rect x="12" y="52" width="203" height="16" rx="4" fill="#facc15"/><text x="223" y="66" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">29</text><text x="388" y="66" font-size="15" text-anchor="end" fill="#facc15">produto</text><text x="12" y="94" font-size="15" text-anchor="start" fill="#e6edf3">o que pesa mais</text><rect x="12" y="102" width="168" height="16" rx="4" fill="#facc15"/><text x="188" y="116" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">24</text><text x="388" y="116" font-size="15" text-anchor="end" fill="#facc15">produto</text><text x="12" y="144" font-size="15" text-anchor="start" fill="#e6edf3">como saber se deu certo</text><rect x="12" y="152" width="133" height="16" rx="4" fill="#c084fc"/><text x="153" y="166" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">19</text><text x="388" y="166" font-size="15" text-anchor="end" fill="#c084fc">produto e operação</text><text x="12" y="194" font-size="15" text-anchor="start" fill="#e6edf3">suposições que resistem</text><rect x="12" y="202" width="133" height="16" rx="4" fill="#34d399"/><text x="153" y="216" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">19</text><text x="388" y="216" font-size="15" text-anchor="end" fill="#34d399">quem programa</text><text x="12" y="244" font-size="15" text-anchor="start" fill="#e6edf3">detalhes da construção</text><rect x="12" y="252" width="133" height="16" rx="4" fill="#34d399"/><text x="153" y="266" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">19</text><text x="388" y="266" font-size="15" text-anchor="end" fill="#34d399">quem programa</text></svg>
```

Leia a lista perguntando quem tem cada resposta [@almeida2022, p. 14].

- *Informação suficiente sobre o problema* (29 de 46) e *o que pesa mais que o quê* (24). Quem tem é produto e quem é atendido.
- *Como saber se deu certo* (19). Produto e operação, juntos.
- *Se as suposições resistem na hora de construir* (19) e *detalhes da construção* (19). Quem programa.

As duas faltas mais citadas não são técnicas. **A arquitetura sofre menos por não saber desenhar e mais por desenhar sem a informação que estava em outra cadeira.** A associação de cada item a um papel é leitura desta aula; o estudo lista os itens sem dizer de quem são.

No mesmo questionário, quando as pessoas escolheram as qualidades mais valiosas de quem tem experiência, "interagir bem com a gerência do projeto" teve 4 menções em 46 [@almeida2022, p. 10]. Pode ser que a conversa vá bem e ninguém sinta falta. Pode ser que seja a cadeira esquecida.

::: limite Quem respondeu
As pessoas foram encontradas por convite e indicação, e falam de percepções, sem que ninguém tenha observado as reuniões. O questionário só ouviu arquitetas e arquitetos: o que as outras cadeiras acham que faltou, este estudo não conta.
:::

## Três fronteiras: a palavra, o sentido e o interesse
Paul Carlile, estudando o projeto de um veículo, propôs que as fronteiras entre especialidades têm três graus de dificuldade [@carlile2004]. A divisão ajuda a saber que tipo de conversa Teca está tendo.

**A fronteira da palavra.** Falta um vocabulário comum. "Ficha" quer dizer o cadastro do animal para a engenheira e o histórico da consulta para a recepção. Resolve-se transferindo: um glossário de uma linha.

**A fronteira do sentido.** As palavras são as mesmas e querem dizer coisas diferentes. "Pronto na sexta" significa funcionando para o time e treinado para a unidade. Resolve-se traduzindo, com exemplo na mão.

**A fronteira do interesse.** Todo mundo se entende e alguém perde. A regra comum da ficha obriga uma unidade a refazer trabalho pronto. Glossário nenhum resolve isso. É preciso negociar, e cada lado muda alguma coisa do que sabia fazer.

O erro clássico é tratar a terceira como se fosse a primeira. Teca explica a regra outra vez, mais devagar, com um desenho melhor. A tech lead já tinha entendido na primeira. Ela não discorda do desenho: discorda da conta que vai pagar.

Beth Bechky viu a fronteira do sentido de perto, em uma fábrica. Os desentendimentos entre quem projetava, quem fazia protótipos e quem montava vinham de linguagens, lugares de trabalho e modos de ver o produto diferentes. O que os desfazia era alguém criar um terreno comum que levasse em conta o trabalho do outro, e o entendimento de todos saía mudado [@bechky2003]. Em geral, esse terreno é uma coisa que se pode apontar. Para a engenheira, um exemplo que roda faz mais do que dez páginas.

# imagine
## O que a faixa da pista ensina e o que ela esconde
**Onde acerta.** Há um trecho em que a troca funciona, com começo e fim. Fora dele, as duas corredoras podem ser excelentes e a equipe perde. A próxima parte põe números nessa faixa.

**Onde engana.** No revezamento, o bastão anda em um sentido. Na arquitetura, ele vai e volta. A corredora que recebeu descobre um buraco na pista e precisa avisar quem ainda vai correr. Se a volta não existe, a segunda corrida repete o tropeço da primeira.

**O que esconde.** As corredoras treinaram a passagem centenas de vezes, juntas. Em uma clínica, Teca e a product owner talvez se falem pela terceira vez na vida. A imagem faz a passagem parecer um gesto. Ela é um hábito, e hábito pede repetição com as **mesmas** pessoas.

Há mais uma coisa que a pista não mostra: quem ficou na arquibancada. O bastão passa entre quatro papéis, e a recepcionista que atende o telefone não está em nenhuma faixa.

# preveja
## Quem oferece ajuda se acha mais disponível do que é
Peça a uma arquiteta uma nota para a própria disponibilidade. Depois peça a mesma nota a um time. Os números não vão bater, e dá para prever o sentido do erro.

Niklas Reiter fez isso em seu mestrado na Universidade Técnica de Munique, em quatro grandes empresas alemãs, com 21 pessoas de três grupos: times ágeis, arquitetura corporativa e direção [@reiter2018, p. 2]. A escala ia de 1, "nunca disponível", a 10, "sempre disponível".

```svg alt="Três barras em escala de 1 a 10: os times dão 3,9; as pessoas arquitetas, 5,5; a direção, 6,3" legenda="A mesma disponibilidade, avaliada de três lugares, na dissertação de Reiter. Quem está mais longe do pedido dá a nota mais alta. São 21 pessoas."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">nota de 1 a 10 para a disponibilidade</text><text x="12" y="58" font-size="15" text-anchor="start" fill="#e6edf3">quem pede: os times</text><rect x="12" y="66" width="330" height="18" rx="5" fill="#17202c"/><rect x="12" y="66" width="129" height="18" rx="5" fill="#fb8b8b"/><text x="388" y="81" font-size="17" text-anchor="end" fill="#fb8b8b" font-weight="700">3,9</text><text x="12" y="114" font-size="15" text-anchor="start" fill="#e6edf3">quem atende: arquitetura</text><rect x="12" y="122" width="330" height="18" rx="5" fill="#17202c"/><rect x="12" y="122" width="182" height="18" rx="5" fill="#facc15"/><text x="388" y="137" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">5,5</text><text x="12" y="170" font-size="15" text-anchor="start" fill="#e6edf3">quem vê de longe: direção</text><rect x="12" y="178" width="330" height="18" rx="5" fill="#17202c"/><rect x="12" y="178" width="208" height="18" rx="5" fill="#6aaeff"/><text x="388" y="193" font-size="17" text-anchor="end" fill="#6aaeff" font-weight="700">6,3</text></svg>
```

Os times deram 3,9. As pessoas arquitetas se deram 5,5. A direção deu 6,3 [@reiter2018, p. 129]. **Quanto mais longe do pedido de ajuda, melhor ele parece atendido.** Todos os grupos apontaram a mesma causa: falta de tempo das pessoas arquitetas.

O detalhe que dói está em outra pergunta. Sobre a comunicação, 6 dos 7 entrevistados de times disseram que a expectativa não era atendida. Um motivo recorrente era o caminho indireto: a pergunta passava por um intermediário [@reiter2018, p. 122]. Já uma das pessoas arquitetas, satisfeita com o retorno que recebia, deu como prova que não havia reclamações [@reiter2018, p. 127]. Na direção, alguém explicou o silêncio de outro jeito: muitos times viam a arquitetura como torre de marfim, e por isso quase não davam retorno [@reiter2018, p. 127].

Silêncio, portanto, tem duas leituras opostas. Uma é "está tudo bem". A outra é "desistiram de falar". Só perguntando a quem parou de perguntar se descobre qual é.

::: limite Sete pessoas não são "os times"
As porcentagens da dissertação, como 85,71%, correspondem a 6 de 7. São quatro empresas, em 2018, todas no meio de uma mudança para métodos ágeis, e isso pesa nas respostas. A ordem das três notas é o que interessa. O tamanho da diferença pode ser outro na sua casa. Meça lá.
:::

## "Tem cinco minutinhos?" costuma dar conselho errado
A arquiteta acessível responde no corredor. Parece o melhor dos mundos: nenhuma reunião, nenhuma fila. A medicina estudou exatamente essa cena.

Em um hospital de Denver, médicas e médicos pediam a colegas opiniões rápidas, sem que o colega visse o paciente. Marisha Burden e sua equipe acompanharam 50 desses pedidos. Em 47, outra pessoa fez no mesmo dia uma consulta completa, com exame e prontuário, sem ser quem tinha dado a opinião rápida. A informação passada no corredor estava errada ou incompleta em 24 dos 47 casos. O conselho mudou em 28 dos 47. E, quando a informação era ruim, o conselho mudou em 22 de 24 [@burden2012].

Quem dava o conselho não era pior. Respondia bem à pergunta que ouviu. **O defeito entrava com a pergunta.** Quem pede já escolheu o que contar, e escolhe conforme o que acha que é o problema.

A transposição é desta aula, e o estudo é de um hospital só, com poucos casos. Mesmo assim, ele sugere uma regra barata para Teca. No corredor, ela dá **direção**: onde olhar, com quem falar, que risco conferir. Decisão que obriga alguém fica para quando ela tiver visto a coisa, com o time, na tela. E ela devolve a pergunta com outra: "o que você já descartou, e por quê?".

## Ser a ponte cansa uma pessoa e alivia um time
Quando a clínica cresce, a previsão natural é: "Teca é ótima com todo mundo, então que ela fale com todo mundo". Um estudo de campo com times ajuda a ver o preço.

Jennifer Marrone, Paul Tesluk e Jay Carson partiram de um paradoxo. Times que mantêm contato com o mundo de fora se beneficiam, e as pessoas que fazem esse contato costumam ficar sobrecarregadas. Ao separar os dois níveis, encontraram as duas coisas. Para cada **pessoa**, fazer mais pontes vinha com mais sobrecarga, e isso prejudicava a disposição do time de continuar junto. Para o **time**, mais pontes no total vinham com bem menos sobrecarga entre os membros [@marrone2007].

O resumo não diz quantas pontes são demais, e o estudo não é sobre software. A sugestão que dele tiramos para o acordo é repartir. Em vez de Teca falar com vinte pessoas, cada unidade tem alguém que fala com Teca e com as outras unidades. A soma das pontes cresce, e nenhuma pessoa vira **a** ponte.

## Produto e arquitetura discordam menos do que se imagina, e em lugares certos
Outra previsão comum: a product owner só quer função nova, e a arquiteta só quer arrumar a casa. Martini e Jan Bosch puseram os dois lados na mesma sala, com um questionário. Eram 15 pessoas de quatro grandes empresas, seis de produto e nove de arquitetura, dando notas de 0 a 4 ao peso de cada critério na hora de escolher entre uma função e um conserto [@martini2015tese, p. 153-156].

```svg alt="Cinco critérios com dois pontos cada. Mercado: arquitetura 2,05 e produto 3,1. Cliente: 2,15 e 3,1. Vantagem: 2,85 e 3,5. Manutenção: 2,05 e 1,8. Risco: 1,7 e 1,5" legenda="Quanto maior o traço entre o círculo e o quadrado, maior a discordância. Ela é grande no mercado e pequena em manutenção e risco. Dados de Martini, com 15 pessoas."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><circle cx="24" cy="20" r="7" fill="#6aaeff"/><text x="38" y="25" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">arquitetura</text><rect x="180" y="13" width="14" height="14" rx="2" fill="#facc15"/><text x="202" y="25" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">produto</text><text x="12" y="64" font-size="15" text-anchor="start" fill="#e6edf3">atração de mercado</text><path d="M30 78H370" stroke="#263241" stroke-width="2"/><path d="M204 78H294" stroke="#a9b7c6" stroke-width="4"/><circle cx="204" cy="78" r="7" fill="#6aaeff"/><rect x="286" y="71" width="14" height="14" rx="2" fill="#facc15"/><text x="12" y="108" font-size="15" text-anchor="start" fill="#e6edf3">valor para um cliente</text><path d="M30 122H370" stroke="#263241" stroke-width="2"/><path d="M213 122H294" stroke="#a9b7c6" stroke-width="4"/><circle cx="213" cy="122" r="7" fill="#6aaeff"/><rect x="286" y="115" width="14" height="14" rx="2" fill="#facc15"/><text x="12" y="152" font-size="15" text-anchor="start" fill="#e6edf3">vantagem sobre outros</text><path d="M30 166H370" stroke="#263241" stroke-width="2"/><path d="M272 166H328" stroke="#a9b7c6" stroke-width="4"/><circle cx="272" cy="166" r="7" fill="#6aaeff"/><rect x="320" y="159" width="14" height="14" rx="2" fill="#facc15"/><text x="12" y="196" font-size="15" text-anchor="start" fill="#e6edf3">custo de manutenção</text><path d="M30 210H370" stroke="#263241" stroke-width="2"/><path d="M204 210H183" stroke="#a9b7c6" stroke-width="4"/><circle cx="204" cy="210" r="7" fill="#6aaeff"/><rect x="176" y="203" width="14" height="14" rx="2" fill="#facc15"/><text x="12" y="240" font-size="15" text-anchor="start" fill="#e6edf3">risco</text><path d="M30 254H370" stroke="#263241" stroke-width="2"/><path d="M174 254H158" stroke="#a9b7c6" stroke-width="4"/><circle cx="174" cy="254" r="7" fill="#6aaeff"/><rect x="150" y="247" width="14" height="14" rx="2" fill="#facc15"/><text x="30" y="282" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="200" y="282" font-size="15" text-anchor="middle" fill="#a9b7c6">peso, de 0 a 4</text><text x="370" y="282" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text></svg>
```

As distâncias grandes estão onde se espera: atração de mercado (3,1 contra 2,05) e valor para um cliente específico (3,1 contra 2,15). As pequenas surpreendem. Em custo de manutenção e em risco, os dois lados deram notas baixas e **parecidas** [@martini2015tese, p. 156]. E, diante da lista de efeitos da dívida de arquitetura, concordaram em levar a sério o que se espalha para outras partes (2,8 e 3,0). O efeito com a nota mais alta de produto foi o esforço em dobro, com 3,2 [@martini2015tese, p. 157].

Oito dessas pessoas responderam quanto esforço dedicar a obter essa informação. Seis disseram 20% do tempo de desenvolvimento e duas, 10%, com a mesma divisão nos dois papéis [@martini2015tese, p. 158-159].

A lição para a troca é direta. "Isto vai dar problema de manutenção" fala com um critério que pesa pouco para **os dois**. "Isto vai se espalhar para as outras quatro unidades, e cada função nova ali vai levar o dobro" fala com o que os dois já levam a sério. Os autores avisam que a amostra é pequena demais para qualquer teste estatístico; use como pista do que perguntar.

# rodar
## A faixa de troca tem um fim, e ele chega antes da metade
A imagem do bastão diz que há uma hora certa. Dá para dizer algo mais preciso.

Um conselho dado no dia $t$ vale pelo produto de duas coisas. A primeira é quanto Teca já sabe do problema, que cresce depressa no começo e depois satura: $1 - e^{-kt}$, em que $k$ é o ritmo com que ela aprende. A segunda é quanto do trabalho ainda pode ser mudado, que cai de tudo a nada até o fim da entrega, no dia $T$: $1 - t/T$.

$$ V(t) = \left(1 - e^{-kt}\right)\left(1 - \frac{t}{T}\right) $$

No dia zero ela não sabe nada, e o conselho vale zero. No último dia ela sabe tudo, e vale zero também. O melhor dia fica no meio. Quanto no meio?

::: teorema O melhor dia único para aconselhar vem antes da metade
Para qualquer ritmo $k > 0$, a função $V$ tem um só ponto de máximo em $[0, T]$, e ele é menor que $T/2$.
:::

::: demonstracao
Derivando e multiplicando por $T e^{kt}$, que é positivo, o sinal de $V'(t)$ é o sinal de $g(t) = k(T - t) - \left(e^{kt} - 1\right)$. A primeira parcela diminui com $t$ e a que se subtrai aumenta; logo $g$ só diminui. Como $g(0) = kT > 0$ e $g(T) = -(e^{kT} - 1) < 0$, há exatamente um ponto em que $g$ se anula, e ali está o máximo.

No meio do caminho, com $x = kT/2 > 0$, temos $g(T/2) = x - (e^{x} - 1)$. Como $e^{x} > 1 + x$ para todo $x > 0$, esse valor é negativo. O ponto em que $g$ se anula já ficou para trás. Portanto o máximo vem antes de $T/2$.
:::

O resultado vale até para quem aprende muito devagar. Nesse caso, a melhor data se aproxima da metade, e nunca a ultrapassa.

Veja uma conta inteira, com números inventados. A entrega tem dez dias, e Teca aprende em ritmo médio, $k = 0{,}3$ por dia.

1. **No dia 3,6.** Ela já sabe $1 - e^{-1{,}08} = 0{,}66$ do que há para saber. Ainda dá para mudar 1 − 0,36 = 0,64 do trabalho. O conselho vale 0,66 × 0,64 = 0,42.
2. **No dia 8.** Ela sabe $1 - e^{-2{,}4} = 0{,}91$, e só 0,20 do trabalho ainda muda. O conselho vale 0,91 × 0,20 = 0,18.

A tabela repete a conta para três ritmos.

| Ritmo com que se aprende | $k$ | Melhor dia | Valor no melhor dia | Valor no dia 8 |
|---|---|---|---|---|
| Devagar | 0,1 | 4,4 | 0,20 | 0,11 |
| Médio | 0,3 | 3,6 | 0,42 | 0,18 |
| Depressa | 1,2 | 2,0 | 0,73 | 0,20 |

Em uma entrega de dez dias, quem aprende em ritmo médio rende mais por volta do terceiro dia e meio. Compare com a última coluna: no dia 8, o mesmo conselho vale menos da metade. A revisão marcada para a véspera, tão comum, cai justamente onde o saber é máximo e a utilidade é quase nenhuma.

```svg alt="Gráfico em que o que se sabe sobe, o que ainda muda desce, e o valor do conselho tem o ponto mais alto entre o terceiro e o quarto dia, antes da metade da entrega" legenda="A linha amarela é o produto das outras duas. O fundo marcado, do dia 2 ao dia 5, é onde ela fica perto do máximo: a faixa de troca."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><rect x="92" y="36" width="108" height="170" fill="#3a3312"/><path d="M20 206H384" stroke="#64748b" stroke-width="2"/><path d="M20.0 206.0L29.0 193.7L38.0 182.3L47.0 171.7L56.0 161.9L65.0 152.8L74.0 144.4L83.0 136.6L92.0 129.3L101.0 122.6L110.0 116.3L119.0 110.5L128.0 105.1L137.0 100.1L146.0 95.5L155.0 91.2L164.0 87.2L173.0 83.5L182.0 80.1L191.0 76.9L200.0 73.9L209.0 71.2L218.0 68.6L227.0 66.3L236.0 64.1L245.0 62.1L254.0 60.2L263.0 58.4L272.0 56.8L281.0 55.3L290.0 53.9L299.0 52.6L308.0 51.4L317.0 50.3L326.0 49.3L335.0 48.3L344.0 47.4L353.0 46.6L362.0 45.8L371.0 45.1L380.0 44.5" fill="none" stroke="#6aaeff" stroke-width="3" stroke-dasharray="8 5"/><path d="M20.0 36.0L29.0 40.2L38.0 44.5L47.0 48.8L56.0 53.0L65.0 57.2L74.0 61.5L83.0 65.8L92.0 70.0L101.0 74.2L110.0 78.5L119.0 82.8L128.0 87.0L137.0 91.2L146.0 95.5L155.0 99.8L164.0 104.0L173.0 108.3L182.0 112.5L191.0 116.8L200.0 121.0L209.0 125.2L218.0 129.5L227.0 133.8L236.0 138.0L245.0 142.2L254.0 146.5L263.0 150.8L272.0 155.0L281.0 159.2L290.0 163.5L299.0 167.8L308.0 172.0L317.0 176.2L326.0 180.5L335.0 184.8L344.0 189.0L353.0 193.2L362.0 197.5L371.0 201.8L380.0 206.0" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="2 5"/><path d="M20.0 206.0L29.0 194.0L38.0 183.5L47.0 174.3L56.0 166.3L65.0 159.5L74.0 153.6L83.0 148.7L92.0 144.6L101.0 141.3L110.0 138.7L119.0 136.8L128.0 135.4L137.0 134.5L146.0 134.2L155.0 134.2L164.0 134.7L173.0 135.6L182.0 136.7L191.0 138.2L200.0 140.0L209.0 142.0L218.0 144.2L227.0 146.6L236.0 149.2L245.0 152.0L254.0 155.0L263.0 158.0L272.0 161.2L281.0 164.6L290.0 168.0L299.0 171.5L308.0 175.1L317.0 178.8L326.0 182.5L335.0 186.3L344.0 190.1L353.0 194.0L362.0 198.0L371.0 202.0L380.0 206.0" fill="none" stroke="#facc15" stroke-width="4"/><path d="M150 134V206" stroke="#34d399" stroke-width="2"/><circle cx="150" cy="134" r="6" fill="#34d399"/><path d="M200 200V212" stroke="#e6edf3" stroke-width="3"/><text x="388" y="34" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">o que se sabe</text><text x="28" y="24" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">o que ainda muda</text><text x="388" y="122" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">valor do conselho</text><text x="145.6" y="228" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">melhor</text><text x="220" y="228" font-size="15" text-anchor="start" fill="#e6edf3">metade</text><text x="388" y="228" font-size="15" text-anchor="end" fill="#a9b7c6">fim</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="5s" repeatCount="indefinite" path="M20.0 206.0L29.0 194.0L38.0 183.5L47.0 174.3L56.0 166.3L65.0 159.5L74.0 153.6L83.0 148.7L92.0 144.6L101.0 141.3L110.0 138.7L119.0 136.8L128.0 135.4L137.0 134.5L146.0 134.2L155.0 134.2L164.0 134.7L173.0 135.6L182.0 136.7L191.0 138.2L200.0 140.0L209.0 142.0L218.0 144.2L227.0 146.6L236.0 149.2L245.0 152.0L254.0 155.0L263.0 158.0L272.0 161.2L281.0 164.6L290.0 168.0L299.0 171.5L308.0 175.1L317.0 178.8L326.0 182.5L335.0 186.3L344.0 190.1L353.0 194.0L362.0 198.0L371.0 202.0L380.0 206.0"/></circle></svg>
```

::: limite O que o modelo deixa de fora
O trabalho raramente fica pronto em ritmo constante, e "saber" não cresce sozinho: cresce porque alguém mostrou alguma coisa. Se a parte que Teca precisa ver é a última a ser feita, a faixa anda para a direita. O teorema depende da forma das duas curvas. O que ele ensina com segurança é o **motivo** da pressa: a cada dia, a margem de mudança cai para todos, e o ganho de saber mais um pouco diminui.
:::

## Uma passagem só é pouco: a segunda conversa corrige a primeira
O modelo escolhe **um** momento. Na prática, Teca pode ter dois, e o segundo faz outra coisa.

A pesquisa sobre o quadro branco perguntou o que muda entre o desenho combinado e o que foi construído. As interfaces dos componentes principais foram o item mais marcado, por 34 das 46 pessoas [@almeida2022, p. 13]. É a parte que atravessa times, a que a arquiteta mais precisa saber que mudou. E os motivos mais citados não acusam ninguém: algo tinha sido simplificado demais (28), ou apareceu uma solução melhor (23) [@almeida2022, p. 13]. "O time entendeu mal o desenho" teve 3 menções.

Então a volta tem uma pauta curta, com três perguntas à engenheira. O que era mais complicado do que parecia? O que você achou melhor do que o combinado? Alguma fronteira mudou? A terceira interessa às outras quatro unidades.

Um bom acordo tem as duas datas escritas: a primeira antes da metade, para mudar o rumo; a segunda logo depois de a prática responder, para mudar **o que se combina na próxima vez**.

## O mesmo teste vale para uma pessoa e não vale para outra
O desafio da primeira passada pediu um fato em três linguagens. Falta mostrar que a conta por trás dele tem uma parte que muda com quem olha.

A perda média sem teste é de R\$ 1.350, contra R\$ 900 do teste. Isso supõe um teste que acerta sempre. A engenheira sabe que três fichas não reproduzem um dia cheio. O gerente quer saber a partir de que chance vale a pena. A product owner quer saber o que muda se a resposta for ruim.

A economia média é a perda média multiplicada pela chance de o teste acertar. Refaça no papel: 0,25 × 6 × 900 = 1.350.

| O teste acerta | Economia média | Custo do teste | Vale a pena? |
|---|---|---|---|
| 100% das vezes | 1.350 × 1,0 = R\$ 1.350 | R\$ 900 | Sim |
| 80% das vezes | 1.350 × 0,8 = R\$ 1.080 | R\$ 900 | Sim |
| 60% das vezes | 1.350 × 0,6 = R\$ 810 | R\$ 900 | Não |

Com um teste que acerta 80% das vezes, a economia média cai para R\$ 1.080, e o teste ainda vale. Com 60%, cai para R\$ 810, e já não vale. O número que decide não estava em nenhuma das três mensagens. **Ele estava com a engenheira**, e só aparece se alguém perguntar "quanto você confia neste teste?".

Falta o ponto de virada. Um atraso inteiro custa 6 × 900 = R\$ 5.400, e 900 ÷ 5.400 = 16,7%. Com um teste perfeito, ele vale acima de 16,7% de chance de atraso. É a informação certa para o gerente, porque ele pode dizer se 25% é um palpite firme ou uma média entre 5% e 45%.

Traduzir, então, é mais do que trocar palavras. É levar a cada pessoa a parte da conta que **só ela** pode corrigir.

## A semana de Teca cabe em uma folha
Os exemplos têm números inventados. O roteiro serve para qualquer arquiteta que atenda mais de um time.

1. **Liste as conversas da semana**, uma por linha, com o papel, o que veio e o que foi.
2. **Marque as que chegaram tarde.** O trabalho já tinha passado da metade? Anote quem poderia ter avisado antes, e se essa pessoa sabia que devia.
3. **Marque as que não tiveram volta.** São as que você acha que deram certo.
4. **Conte as decisões que foram suas.** Para cada uma, escreva que outro time sentiu o efeito. Se não houver nenhum, a decisão não era sua.
5. **Procure o papel que não aparece.** Quatro semanas sem falar com quem cuida das datas é um dado, e não um alívio.
6. **Peça a nota.** Uma vez por trimestre, uma pessoa de cada time dá de 1 a 10 para a sua disponibilidade. Escreva a sua antes de olhar.

## O mesmo problema em cinco dias de trabalho
Na clínica, Teca é a única arquiteta e muda de chapéu durante o dia. Para enxergar os chapéus, imagine uma rede maior, com uma pessoa em cada um. O problema é o que Keila contou na quarta-feira: a internet cai à tarde, e a ficha do animal some da tela. A divisão abaixo é modelo da autora, e os nomes mudam de empresa para empresa.

| Papel | A pergunta | O dia | Sinal de um bom dia |
|---|---|---|---|
| Soluções, com Teca | Como o agendamento atende sem internet? | Ouve a recepção da Norte, desenha duas opções, fala com projeto, fornecedor e segurança, escreve o registro | O time sabe o que construir e por quê |
| Corporativa, com Moema | Que outras unidades têm isto, e quem já resolveu sozinha? | Acha na lista de compras duas soluções diferentes para a mesma queda, liga para as duas unidades, prepara a conversa do fórum | Uma unidade usa a regra comum sem ninguém mandar |
| De domínio, com Jonas | Que parte da ficha pode ficar velha por uma tarde? | Senta com duas veterinárias, separa o que é ficha do que é consulta, escreve a regra com as palavras delas | Duas unidades dizem "ficha" e falam da mesma coisa |
| Técnica, com Keila | Como gravar aqui e juntar depois, sem perder nada? | Constrói um teste com Bia, desliga a rede de propósito, revisa o que quebrou | O time decide sozinho a próxima parecida |
| De nuvem, com Otto | Por que a conexão cai, e quanto custa não cair? | Lê as medidas da rede, compara o preço de uma linha reserva, ajusta os acessos | Uma unidade nova abre com a reserva já ligada |

No fim da tarde, as cinco pessoas conversam por quinze minutos.

"Alergia e dose não podem ficar velhas", diz Jonas. "O resto da ficha pode."

"Então a cópia local guarda pouca coisa", responde Keila. "Cai de três semanas para uma."

"A linha reserva resolve as quedas curtas", diz Otto. "As longas, não."

"A Sul já comprou uma", conta Moema. "Ninguém sabia."

Teca apaga a segunda opção do desenho. Ela estava certa com o que sabia de manhã. Nenhuma das cinco pessoas tinha a resposta, e cada uma trouxe a parte que faltava às outras. Tire Jonas da conversa, e a clínica atende com uma dose antiga. Tire Moema, e a rede paga duas vezes.

Pouca gente trabalha com cinco cadeiras. Nas nove empresas brasileiras que Mayara Figueiredo e colegas estudaram, os papéis de soluções e de software apareciam em todas, com nomes variados, e o corporativo nem sempre. Em três delas, quem fazia soluções acumulava o corporativo [@figueiredo2014, p. 1239-1240]. O estudo também avisa que não se trata de uma escada, em que um papel termina e o outro começa: as pessoas trabalham em paralelo e se encontram muitas vezes [@figueiredo2014, p. 1243]. Domínio e nuvem não estão nessa divisão. Entram aqui pela prática da autora.

Em outra pesquisa, com 105 profissionais de 24 estados, 59% disseram que a empresa não tem uma pessoa contratada como arquiteta de software, e 68% que alguém sem o título faz esse trabalho [@gracianoneto2025, p. 5]. Quando se perguntou o que essas pessoas fazem, as respostas mais citadas foram desenvolver, com 27 menções, desenhar a arquitetura, com 25, e definir soluções, com 20. Orientar times veio com 15 [@gracianoneto2025, p. 5]. São menções, e não horas. Não encontramos nesta busca um estudo que tenha medido a semana de quem faz arquitetura com relógio ou diário.

Por isso o exercício vale mais que o organograma. Pegue a sua última terça-feira e escreva, hora por hora, o que você fez e com que chapéu. Se um chapéu não aparece em duas semanas, alguém está sem resposta para a pergunta dele. Se aparecem os cinco, combine qual fica para depois. A comparação entre soluções e corporativa, com um dia inteiro de cada uma, está em [aula:ea].

# linhas
## Com quem cuida do produto: opções que ela possa recusar
A pessoa de produto decide o que vem primeiro. Teca ajuda quando muda o **conjunto** de escolhas, e atrapalha quando leva uma só embrulhada para presente.

Uma boa opção para essa conversa tem quatro frases: o que passa a ser possível, o que custa, o que ela **impede** depois, e até quando dá para escolher. A terceira frase é a que mais falta. "Dá para fazer em uma semana" é verdade e esconde que, depois disso, cada unidade nova vai exigir outra semana.

O que ela recebe em troca também precisa de forma. "Prioridade" costuma vir como uma lista ordenada, e uma lista não diz a distância entre o primeiro e o segundo. Pergunte: "se só o primeiro item ficar pronto até março, o que acontece com você?". A resposta revela o peso, que foi a segunda maior falta nas reuniões estudadas por Almeida e colegas [@almeida2022, p. 14].

De onde saem os três caminhos? Quem só domina uma ferramenta leva uma opção com três nomes. Richards e Ford usam os produtos de cache como exemplo: para quem projeta, conhecer dez deles, com os prós e contras de cada um, vale mais do que ser especialista em um só [@richardsford2020, p. 11]. Quem constrói precisa de profundidade; quem escolhe precisa de alcance. Eles também dizem o preço: a pessoa abre mão de parte da especialidade, e quem tenta manter todas se esgota [@richardsford2020, p. 28-29]. É conselho de prática, sem medida. No acordo de Teca, ele explica por que ela precisa de Keila e de Bia: a profundidade que ela deixou para trás mora nas duas. Um começo que cabe na semana: ler sobre uma alternativa a uma ferramenta que você já usa.

Martini encontrou um ponto sensível nessa fronteira. Quando as empresas criaram um grupo com arquitetura e produto para dividir o tempo entre função e conserto, os participantes avaliaram bem a ideia, com mediana 5 em 6. A dificuldade foi política: algumas pessoas de produto tinham medo de perder gente dedicada às funções [@martini2015tese, p. 169]. É a terceira fronteira de Carlile, a do interesse. Quem entra nessa conversa com um diagrama melhor está respondendo à pergunta errada.

## Com quem cuida do projeto: dias, dependências e o que está escondido
O gerente recebe três coisas que ninguém mais traz: uma faixa em dias, com a chance ao lado; a lista do que precisa estar pronto **antes** de quê; e o que parece terminado e não está.

A terceira é a mais valiosa. "A integração está pronta" pode querer dizer que os dois lados responderam a uma mensagem de teste. Teca sabe o que falta: o caso da ficha sem dono, a unidade sem internet, a volta depois do erro. Dizer isso na segunda-feira é informação. Dizer na sexta é acusação.

Dele, ela recebe as datas e, principalmente, **o motivo de cada uma**. Uma data que vem de contrato com o laboratório e uma data que vem de um desejo merecem projetos diferentes. A mesma palavra "prazo" esconde as duas. Como estimar em faixa está em [aula:faixa].

## O relato de sexta que mudou quem mandava
Começou como gentileza. Teca visitava as cinco unidades e, às sextas, mandava dez linhas a todos: como está cada uma, o que travou, o que vem. As pessoas agradeciam. A diretora, Helena, respondia sempre.

Na décima sexta-feira, Helena respondeu a todos: "Teca, por que a Norte atrasou? Qual é a nova data?".

Teca sabia. Escreveu: "faltou o teste com o laboratório; deve ficar para o dia 18".

Raul, o gerente de projeto, leu a data nova do projeto dele em uma resposta a outra pessoa. Keila, da Norte, leu que a unidade "atrasou", sem ter sido ouvida. Na segunda, ela não abriu a porta para a visita de Teca: "manda por escrito, que eu respondo".

### Ninguém tomou o lugar de ninguém
Teca não queria o papel de Raul. Queria que as unidades se enxergassem, e o relato era o único trabalho dela que alguém elogiava. Helena tem vinte minutos na sexta e pergunta a quem já escreveu. Raul não reclamou, porque reclamar de um relato útil pareceria ciúme. E ele mesmo tinha parado de escrever o seu: "a Teca já manda".

Scott DeRue e Susan Ashford propuseram que a liderança se forma em trocas assim. Uma pessoa **reivindica**, com um gesto; as outras **concedem**, ou não; e o papel vai ficando reconhecido por todos [@derue2010]. É uma teoria. Lisa Marchiondo, Christopher Myers e Shirli Kopelman a puseram à prova com cenas em vídeo e por escrito. Quando um colega aceitava a reivindicação, quem assistia passava a ver mais liderança em quem reivindicou. Quando o colega a rejeitava, era **ele** quem subia aos olhos de quem assistia [@marchiondo2015]. Lemos os dois resumos. São pessoas avaliando cenas curtas, e não dez semanas de trabalho.

Com essas lentes, a história muda de cor. O relato foi uma reivindicação que Teca não percebeu fazer. Os agradecimentos, o silêncio de Raul e a pergunta de Helena foram concessões. **Quem publica o andamento dos outros acaba respondendo por ele.** A última frase é prática da autora, e o estudo não a testou.

### A sexta seguinte
Parar de mandar, sem explicação, puniria as unidades. Pôr Raul em cópia não muda nada: ele já lia. Teca o procura na segunda, antes do café.

"Eu dei a sua data na sexta. Não era minha para dar."

"Estava certa", diz Raul.

"Estava. E a Helena agora vai perguntar a mim."

Combinam por escrito. O relato do andamento passa a ser de Raul, com o modelo dela. Cada unidade escreve a própria linha, e Keila aprova a da Norte. Teca fica com três linhas sobre **fronteiras**: o que uma unidade mudou que afeta outra. E os dois usam a mesma regra quando a pergunta cai na mesa errada: se a pessoa está presente, passar a palavra; se não está, dizer só o que está registrado e levar a pergunta a ela.

Na sexta, Helena escreve de novo a Teca. A resposta tem uma linha: "essa é do Raul, que está em cópia; do meu lado, a cópia local da ficha da Norte já serve para a Sul".

**Quem pagou.** Os dois primeiros relatos de Raul saíram na segunda-feira, e Helena disse que "antes era melhor". Teca perdeu o trabalho que mais aparecia, em um papel que já aparece pouco. E as linhas escritas pelas unidades são mais otimistas do que as dela eram: alguém vai precisar conferi-las.

**Um degrau acima.** Uma principal confere de tempos em tempos quem responde às perguntas de cima, e devolve as que não são suas, inclusive as que a lisonjeiam. Uma diretora olha para a própria caixa de saída. Helena nunca nomeou Teca para nada. Respondeu dez vezes a quem escrevia melhor, e **dez respostas valem uma nomeação**. O gerente que ela mesma tinha escolhido foi rebaixado sem que ela percebesse.

::: exercicio A pergunta na mesa errada
Em uma reunião com a direção, perguntam a você por que o time de Davi, um colega ausente, perdeu o prazo. Você sabe o motivo por conversa de corredor: ele perdeu uma pessoa e não contou à chefia. O que você diz ali, em até três frases, e o que faz depois?
:::
::: solucao
Ali: "Quem responde por isso é o Davi, e ele não está. O que está registrado é a nova data, dia 18. Peço a ele que escreva a vocês até amanhã." Depois, liga para Davi no mesmo dia, conta a pergunta e a resposta que deu, e avisa: "eles vão querer o motivo. Acho melhor ouvirem de você".

**Correção, de 0 a 5.** Diz de quem é a resposta, sem deixar a direção no vazio (1). Limita-se ao que está registrado, e não mostra que sabe mais do que diz para parecer importante (2). Avisa o colega no mesmo dia, com as palavras usadas (1). Deixa com ele a notícia difícil (1). Se o motivo escondido puser alguém em risco, muda tudo: diga a Davi que o assunto precisa subir hoje, com ele ou sem ele.
:::

## Com a referência técnica do time: a regra e o seu porquê
Esta é a conversa em que Teca decide, e por isso é a que pede mais cuidado. A tech lead conhece os limites reais: quem sai de férias, o que quebra à tarde, a parte do código em que ninguém gosta de mexer.

Uma regra comum que sobrevive traz quatro partes: o que deve acontecer, o motivo, como conferir e **quando não vale**. Sem o motivo, a primeira exceção vira briga. Sem a última parte, a primeira exceção vira segredo.

O tamanho da regra importa. No grupo da Locaweb, os padrões diziam o que deve ser feito, e não como, e tratavam só das fronteiras entre sistemas. E havia um teste de humildade: se os times não adotavam um padrão, o grupo concluía que **o grupo** tinha falhado em criar algo de valor [@dediana2010, p. 6].

Repare na inversão. A reação comum à regra ignorada é cobrar. Ali, a regra ignorada voltava para a mesa como defeito de quem a escreveu. Não é sempre justo: há regras de segurança que ninguém adota por gosto. Serve como primeira hipótese.

## Com quem constrói: algo que funciona, e um caminho de volta
A engenheira recebe de Teca um exemplo pequeno que funciona, com o caso difícil dentro. Um exemplo que só cobre o caminho feliz transfere confiança, e não conhecimento.

O que volta dela é a parte mais rica do acordo: a interface que precisou mudar, o tempo que uma chamada leva de verdade, a suposição que caiu. Para isso acontecer, o caminho tem de ser curto. Nas empresas estudadas por Reiter, quem programava quase não conseguia falar direto com a arquitetura [@reiter2018, p. 122].

A arquiteta deve programar? A discussão é antiga. Almeida e colegas citam uma pesquisa com projetos abertos e entrevistas que encontrou benefício quando arquitetas e arquitetos escrevem código [@almeida2022, p. 3]. Não lemos o estudo original. Nas empresas alemãs, o pedido dos times era parecido: soluções concretas, com a mão na massa, em lugar de apresentações [@reiter2018, p. 103]. O motivo que nos parece mais forte é o da informação. Quem escreve um pouco de código recebe a volta sem precisar pedir. O limite também é claro: se Teca pega as tarefas urgentes da semana, vira mais uma pessoa no time e abandona as outras quatro unidades.

Richards e Ford dão nome a esse risco, a armadilha do gargalo. A arquiteta fica com o código de que todo mundo depende, em geral o de base, e divide o dia com reuniões. O time espera por ela. A saída que sugerem é entregar a parte crítica ao time e construir uma função de negócio que só será necessária de uma a três iterações adiante [@richardsford2020, p. 34]. Na clínica, a cópia local da ficha fica com o time de Keila; Teca faz a tela de aviso de vacina, prevista para o mês que vem. Se uma reunião comer a tarde dela, ninguém para. A pergunta que mostra se a armadilha já fechou: que tarefa está esperando por você hoje?

## As conversas que a lista não tinha
A primeira passada listou quatro papéis. Uma arquitetura real encosta em outros, e a ausência deles costuma aparecer só no incidente.

| Quem | O que só essa pessoa sabe | O que ela precisa de Teca | Sinal de que a conversa não existe |
|---|---|---|---|
| Recepção das unidades | O que se faz quando o sistema cai | Saber o que vai mudar no balcão, antes | Há um caderno embaixo do teclado |
| Tutoras e tutores dos animais | Por que desistem no meio | Um caminho que não exija aplicativo | Só há relatos de quem conseguiu |
| Quem opera o sistema | O que falha às três da manhã | Limites, sinais e o que desligar primeiro | O plantão pergunta "isso é nosso?" |
| Segurança e privacidade | O que não pode acontecer | O mapa dos dados, cedo | A revisão é a última etapa |
| Quem usa leitor de tela, ou tem baixa visão | O que a tela não diz | Ser chamado no protótipo | "Acessibilidade fica para a fase 2" |
| Fornecedor do laboratório | O que muda sem aviso | O volume e os horários de pico | A mudança chega por erro |

Não é preciso um encontro semanal com cada um. É preciso que exista um acordo, mesmo que diga "duas vezes por ano, e me ligue se mudar tal coisa".

## Um pedido de ajuda em cinco linhas
Os corredores de Denver mostraram que a pergunta ruim estraga o conselho. A medicina também testou o conserto, na troca de plantão, quando uma pessoa passa seus pacientes a outra.

Um programa chamado I-PASS padronizou essa passagem em cinco partes. No estudo original, em nove hospitais e 10.740 internações, os erros médicos caíram de 24,5 para 18,8 por 100 internações, e os eventos evitáveis que causaram dano, de 4,7 para 3,3 [@starmer2014]. A comparação é entre antes e depois, no mesmo hospital, e o pacote incluía treinamento e acompanhamento, além do formato. Não dá para saber quanto se deve às cinco partes.

No Brasil, Deydson Soares implantou o sistema na enfermaria de pediatria de um hospital universitário de São Paulo, em mestrado defendido na USP em 2022. As passagens foram gravadas antes e depois. Mais informação relevante passou a ser transmitida **sem aumentar a duração**, e o que mais cresceu foi a menção ao que estava pendente e ao plano para o caso de algo dar errado [@soares2022]. São os dois itens que uma conversa apressada costuma pular.

Adaptado por esta aula para um pedido à arquitetura, fica assim:

1. **Peso.** "Isto trava a entrega de sexta" ou "é curiosidade".
2. **Situação.** O que o sistema faz hoje, em duas frases.
3. **O que já foi tentado e descartado**, com o motivo.
4. **O que pode acontecer, e o plano se acontecer.**
5. **Volta.** Quem recebeu repete com suas palavras o que entendeu e o que vai fazer.

A quinta linha é a que parece dispensável e a que pega o erro. Ela custa trinta segundos. A aula [aula:interacao] mostra o mesmo formato no encerramento de uma parceria entre times.

## O mesmo pedido, em duas versões
O formato parece burocrático até ser usado. Compare. O caso é fictício.

**Versão de corredor.** "Teca, tudo bem se a gente guardar a foto do animal junto com a ficha?" Ela pensa em uma foto de documento, pequena, e responde que sim.

**Versão em cinco linhas.**

1. *Peso:* trava a entrega de sexta na unidade Norte.
2. *Situação:* a ficha fica no banco comum das cinco unidades; hoje só tem texto.
3. *Já descartado:* guardar no celular da veterinária, porque ela troca de aparelho; mandar por mensagem, porque a tutora não autorizou.
4. *O que pode acontecer:* são três fotos de ferida por consulta, de uns 4 megabytes cada. Se a unidade ficar sem internet, precisamos continuar atendendo.
5. *Volta:* escrevo na sexta o que ficou.

A resposta muda inteira. As fotos vão para outro lugar, e a ficha guarda o endereço delas. A foto de uma ferida em casa pode mostrar pessoas, e isso traz a privacidade para a conversa. E a unidade sem internet reaparece. Teca responde repetindo: "entendi que são fotos de ferida, três por consulta, e que a consulta não pode parar. Vou pedir à Norte que grave localmente e envie depois. Isso vira regra para as cinco se funcionar por duas semanas".

A engenheira gastou quatro minutos a mais para escrever. O que ela comprou não foi uma resposta melhor à mesma pergunta. **Foi outra pergunta.**

**Quando o pedido é bom e não cabe na semana.** Teca tem três respostas ruins à mão: aceitar e atrasar outra coisa em silêncio, recusar sem explicar ou dizer "vou ver". Um modelo de frase, tirado da prática da autora, mostra a troca: "Consigo olhar. Minha entrega agora é a regra da ficha, para sexta. Prefere trocar por ela ou fazer isto na segunda?"

A primeira parte diz que o pedido conta. A segunda põe na mesa o que ficaria para trás. A terceira devolve a escolha. Há um limite: quem pede só pode trocar o que é seu. Se a regra da ficha é esperada por outra unidade, a pergunta vai às duas, juntas. E pedido que envolve perigo para alguém não entra em troca. Ele passa na frente.

## No Brasil, quem assina uma obra diz por que parte responde
A construção tem uma instituição que a tecnologia não tem. Todo contrato de obra ou serviço de engenharia, escrito ou verbal, está sujeito à Anotação de Responsabilidade Técnica, a ART, que define para os efeitos legais quem são os responsáveis técnicos pelo empreendimento [@lei6496, art. 1º e 2º]. Para arquitetas e arquitetos existe desde 2010 o Registro de Responsabilidade Técnica, o RRT, que parte da autoria e da coautoria dos serviços [@lei12378, art. 45 e 46].

O que interessa aqui é a forma, e não a multa. Uma pessoa registra que responde **por aquele serviço**. Projetar e executar podem ter registros de pessoas diferentes. A pergunta "quem respondia por isto?" tem resposta antes do problema.

Nada disso se aplica a Teca. A lei trata de profissões regulamentadas, e desenhar um sistema de agendamento não pede registro em conselho. A ideia pode ser copiada mesmo assim: ao lado de cada desenho que muda de mãos, uma linha dizendo **quem responde por qual parte e o que ficou sem ninguém**. A última metade é a que mais trabalha. Sobre o que um contrato seu exige, pergunte a quem tem habilitação jurídica.

## Um grupo de arquitetura, com os números na mesa
O desenho em grupo, da Locaweb, tem a descrição mais concreta que encontramos sobre uma empresa brasileira. Vale ver as engrenagens [@dediana2010, p. 3, 7-8].

- Cerca de vinte pessoas, uma ou mais de cada um dos treze times. Os autores estimam que acima de vinte o formato quebra.
- Dez por cento do tempo de cada uma. Uma reunião de três horas no começo do mês e uma de uma hora duas semanas depois.
- A pessoa que lidera **facilita e não decide**. As decisões saem por consenso aproximado.
- Quando o consenso não sai, ela decide para não travar. E o grupo trata o fato como sintoma: volta depois à pergunta "por que não conseguimos concordar?". A causa mais comum era falta de conhecimento.
- Uma lista de pedidos aberta à empresa inteira.
- Metas trimestrais, poucas e iguais para todos os times.

Faça a conta que o texto não faz. Vinte pessoas a 10% somam duas pessoas em tempo integral. É o mesmo custo de contratar duas arquitetas. O que se compra é outra coisa: vinte pontos de contato com o sistema real, em vez de dois. O que se perde também é outra coisa: ninguém acorda pensando no conjunto. O relato confirma o preço. Quando a reunião do time e a do grupo caíam no mesmo horário, em geral ganhava a do time [@dediana2010, p. 10].

As metas existiam por um motivo que interessa à conversa com produto. Quando a escolha ficava só com quem cuida do produto, o trabalho de arquitetura podia ser descartado em favor de funções, porque essa pessoa raramente tinha como avaliá-lo [@dediana2010, p. 6]. As metas puseram a arquitetura na mesa **como mais uma interessada**, com pedidos claros, em vez de uma voz que reclama no fim.

## O degrau do meio faz o recado subir
Na proposta de Martini, a pessoa intermediária cuida de um conjunto de times. Ela recebe da direção técnica o rumo, leva aos times o que pode fazer um atrapalhar o outro, e devolve para cima o estado real do sistema [@martini2015tese, p. 165-166].

O fluxo para cima é o que as empresas menos tinham. Quem estava no topo assumia compromissos com base em suposições erradas sobre o sistema, por falta de um caminho confiável para a informação chegar [@martini2015tese, p. 165]. A validação foi boa e fraca ao mesmo tempo: em um questionário com participantes de sete unidades, a mediana de concordância foi 5 em 6, e depois de seis meses de uso as empresas contaram sinais de conversa melhor [@martini2015tese, p. 169]. São opiniões de quem ajudou a construir a proposta. O próprio autor chama a avaliação de preliminar.

Para a clínica, a versão mínima cabe em uma frase: em cada unidade, uma pessoa que já conhece o sistema por dentro tem **meia hora por semana, com nome na agenda**, para dizer a Teca o que mudou. Sem a hora, é boa vontade. Boa vontade acaba na primeira semana difícil.

## O tamanho da casa muda o acordo
O mesmo modelo não serve para um time e para quarenta. A tabela resume os textos desta parte com o juízo da aula, e as faixas são aproximadas.

| Tamanho | Quem faz o papel | O que escrever | Primeiro sinal de que passou do ponto |
|---|---|---|---|
| Um a dois times | Uma pessoa do time, por algumas horas | Quem decide quando discordarem | A mesma pessoa explica a mesma coisa pela terceira vez |
| Três a oito times | Uma arquiteta e uma pessoa por time com hora marcada | As cinco partes, para quatro papéis | Há decisão esperando mais de uma semana |
| Nove a vinte times | Grupo com gente dos times, e alguém que facilita | As fronteiras, e metas poucas e iguais | A reunião do grupo é sempre a primeira a ser desmarcada |
| Mais que isso | Três alturas, com o degrau do meio reconhecido | O caminho do recado para cima | O topo promete o que o sistema não faz |

Mudar de linha cedo demais custa reuniões. Mudar tarde custa desencontros. O erro que vimos mais descrito é outro: copiar a última linha em uma empresa que está na segunda.

## O acordo de Teca, preenchido
| | Product owner | Gerente de projeto | Tech lead | Engenheira |
|---|---|---|---|---|
| Teca recebe | O que vem primeiro e o que acontece se o segundo atrasar | Datas e o motivo de cada uma | Limites do time e da unidade | O que falhou e o que ficou melhor que o combinado |
| Teca leva | Três caminhos: o que permite, custa e impede | Faixa em dias, com chance e dependências | Regra comum, com motivo e exceção | Exemplo que roda, com o caso difícil |
| Primeiro encontro | Antes de entrar na sprint | Na segunda da sprint | Antes da metade | No primeiro dia da tarefa |
| Volta | Na revisão | Quando a faixa mudar | Um mês depois da regra | Quando uma fronteira mudar |
| Quem decide | Product owner | Gerente de projeto | Teca | Engenheira |
| Se discordarem | Fica a escolha dela, com o risco escrito | Fica a data dele, com a chance escrita | Exceção com prazo, revista em um mês | Fica a dela, e Teca muda o exemplo |

A última linha foi escrita com todos em um dia calmo. É ela que faz o acordo valer em um dia ruim. Pessoas e regras são fictícias; o que o acordo precisa ter vem da definição do começo da aula.

# quebre
## Três carimbos em um desenho que ninguém conferiu
Na noite de 17 de julho de 1981, duas passarelas suspensas no saguão de um hotel em Kansas City caíram. Morreram 113 pessoas, segundo o relatório do órgão técnico do governo dos Estados Unidos, e 186 ficaram feridas [@nbs1982, p. v]. O caso é ensinado como erro de cálculo. Lido pelos papéis, é um caso de trocas.

O projeto original pendurava a passarela do segundo andar e a do quarto nas **mesmas** hastes de aço, que desciam do teto. Por dificuldade de fabricação, a metalúrgica propôs dividir cada haste em duas: uma do teto ao quarto andar, outra do quarto ao segundo. Parecia um detalhe de montagem. O quarto andar passou a carregar também o peso do segundo, e a carga na sua ligação dobrou [@nbs1982, p. vi-vii; @hyatt1988, p. 529].

```svg alt="Dois esquemas. À esquerda, uma haste única do teto sustenta os dois andares, e a ligação do quarto andar carrega uma passarela. À direita, uma haste vai do teto ao quarto andar e outra do quarto ao segundo, e a ligação do quarto andar carrega duas" legenda="Olhe o círculo amarelo do quarto andar. Com uma haste, a ligação segura só a sua passarela. Com duas, segura também a de baixo. O desenho simplifica a peça real."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><path d="M20 52H190M210 52H380" stroke="#a9b7c6" stroke-width="7"/><rect x="20" y="120" width="170" height="16" rx="3" fill="#334155" stroke="#94a3b8"/><text x="24" y="111" font-size="15" text-anchor="start" fill="#a9b7c6">4º andar</text><rect x="20" y="200" width="170" height="16" rx="3" fill="#334155" stroke="#94a3b8"/><text x="24" y="191" font-size="15" text-anchor="start" fill="#a9b7c6">2º andar</text><rect x="210" y="120" width="170" height="16" rx="3" fill="#334155" stroke="#94a3b8"/><text x="214" y="111" font-size="15" text-anchor="start" fill="#a9b7c6">4º andar</text><rect x="210" y="200" width="170" height="16" rx="3" fill="#334155" stroke="#94a3b8"/><text x="214" y="191" font-size="15" text-anchor="start" fill="#a9b7c6">2º andar</text><path d="M140 52V214" stroke="#34d399" stroke-width="5"/><path d="M130 138h20M130 218h20" stroke="#34d399" stroke-width="6"/><path d="M318 52V136" stroke="#fb8b8b" stroke-width="5"/><path d="M346 118V214" stroke="#fb8b8b" stroke-width="5"/><path d="M308 139h20M336 114h20M336 218h20" stroke="#fb8b8b" stroke-width="6"/><circle cx="140" cy="128" r="13" fill="none" stroke="#facc15" stroke-width="3"/><circle cx="318" cy="128" r="17" fill="none" stroke="#facc15" stroke-width="4"/><text x="105" y="24" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">como foi projetado</text><text x="295" y="24" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">como foi feito</text><text x="105" y="40" font-size="15" text-anchor="middle" fill="#e6edf3"></text><text x="105" y="246" font-size="15" text-anchor="middle" fill="#34d399">uma haste</text><text x="295" y="246" font-size="15" text-anchor="middle" fill="#fb8b8b">duas hastes</text><text x="105" y="272" font-size="15" text-anchor="middle" fill="#e6edf3">carga na ligação: 1</text><text x="295" y="272" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">carga na ligação: 2</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M346 200V118L318 128V56"/></circle></svg>
```

Um tribunal examinou depois a conduta dos engenheiros responsáveis pela estrutura. A decisão descreve cinco trocas que falharam [@hyatt1988, p. 528-530].

**A entrega ambígua.** O engenheiro do projeto disse que esperava que a metalúrgica desenhasse aquela ligação. O desenho que ele enviou dizia, pelas convenções da área, que a ligação **já estava** projetada. A metalúrgica trabalhou com essa leitura. Cada lado achava que a decisão era do outro.

**O dado que ficou no rascunho.** Informações sobre cargas estavam nos esboços preliminares e não passaram para o desenho final.

**A pergunta certa, da pessoa com menos poder.** Um técnico do escritório notou a troca de uma haste por duas e levou a dúvida ao engenheiro. Ouviu que era basicamente o mesmo conceito.

**A pergunta de outro papel.** Uma das pessoas da arquitetura também perguntou se o arranjo era seguro, e recebeu a garantia de que sim. A comissão que julgou o caso concluiu que a garantia foi dada sem os cálculos necessários.

**O carimbo.** Os desenhos de fabricação voltaram com os carimbos de revisão da construtora, da engenharia estrutural e da arquitetura [@nbs1982, p. vi]. O procedimento interno do escritório exigia conferir em detalhe as ligações daquele tipo, e ninguém conferiu aquela.

Três papéis assinaram. **Três carimbos somaram zero conferências, porque cada um valia como prova para os outros dois.**

O relatório técnico guarda um fato que complica a história fácil. Mesmo com a haste única, a ligação original teria só cerca de 60% da resistência que as regras de construção da cidade exigiam [@nbs1982, p. iii]. A mudança não estragou um projeto bom. Ela tirou a margem que restava de um projeto já frágil. A troca malfeita foi o último lugar em que o erro poderia ter sido visto.

Leve daqui quatro perguntas para qualquer desenho que muda de mãos:

1. O que este documento diz que **já está decidido**? Quem recebe leu a mesma coisa?
2. O que estava no rascunho e não veio?
3. "É basicamente a mesma coisa": quem fez a conta?
4. O meu "revisado" quer dizer o quê? Escreva: "conferi as medidas; não conferi a carga".

::: limite O que esta leitura omite
A decisão judicial trata do registro profissional de dois engenheiros e da empresa deles e olha para o que eles deviam. Construtora, metalúrgica, arquitetura e proprietária aparecem de passagem. Outras investigações podem distribuir as causas de outro modo. E um caso escolhido por ter terminado em tragédia não diz com que frequência uma troca ruim termina bem.
:::

## A torre de marfim às vezes é falta de tempo
É tentador ler a distância entre arquitetura e times como arrogância. Nas quatro empresas de Reiter, a palavra que mais volta é **capacidade**. As pessoas arquitetas não tinham horas para atender. A demanda era muito maior que o tempo disponível, e os times diziam sentir-se mal atendidos [@reiter2018, p. 122-123].

A diferença importa, porque os remédios são opostos. Contra arrogância, treina-se escuta. Contra falta de tempo, treinar escuta piora: a pessoa escuta melhor e responde ainda mais tarde. O conserto é o da primeira passada, deixar de decidir o que não precisa.

Há uma pista para separar os dois casos. Pergunte à arquiteta quais pedidos ela **recusou** no último mês. Quem está sem tempo tem uma lista e pena dela. Quem está distante não percebeu que houve pedidos.

A falta de tempo é um de vários caminhos pelos quais o papel fracassa sem que ninguém tenha agido mal. A lista abaixo é prática da autora, sem estudo por trás, contada com Teca.

| Modo de fracassar | Como aparece na clínica | Cura |
|---|---|---|
| Invisível | Ela mapeia as cinco unidades por três meses, e nada circula | Uma página na segunda semana: a regra da ficha e o seu motivo |
| Bloqueio | A regra vira pedágio, e a Norte abre uma planilha própria | Um caminho pronto, que poupe trabalho à Norte |
| Lado escolhido | Os times dizem "a Teca fala pela direção" | Critério escrito antes do caso, igual para as cinco |
| Linguagem errada | O desenho está certo, e ninguém o usa | A mesma decisão contada em custo, prazo e risco |
| Só reage | A semana inteira é de convocações | Duas horas fixas para a própria pauta |

As curas puxam umas contra as outras. Publicar cedo resolve o primeiro modo e pode abrir o segundo, se o que circula for uma ordem. Por isso convém que a primeira página **ajude** alguém a fazer algo. A que proíbe vem depois, salvo quando há perigo. Isso pesa mais para quem inaugura a função: o costume que ela cria, bom ou ruim, é o que a próxima pessoa vai herdar.

Para saber em que modo você está, pergunte a dois times: "o que eu escrevi que vocês usaram neste mês?".

## O acordo também vira ritual
Seis meses depois, a folha de Teca continua na parede. As conversas de segunda acontecem, com as mesmas quatro perguntas, e as respostas já vêm prontas. Nada do que é dito muda nada. Como perceber?

- **Nenhuma volta trouxe surpresa** nas últimas quatro semanas. Ou o desenho ficou perfeito, ou pararam de contar.
- **Quem decide nunca foi contestado.** Um acordo vivo é usado para discordar de vez em quando.
- **O primeiro encontro foi andando para o fim.** Começou no terceiro dia da sprint e hoje cai no oitavo.
- **Alguém preenche a folha por todos.** O campo está certo, e a conversa não houve.

O remédio é diminuir. Corte a conversa que não muda nada, avise que cortou e espere quinze dias. Se ninguém sentir falta, ela não era uma troca. Se alguém reclamar, essa pessoa acabou de dizer para que a conversa servia, e o acordo pode ser reescrito a partir da frase dela.

Vale o mesmo para o acordo inteiro. Ele é uma muleta para pessoas que ainda não têm o costume de se procurar. Quando o costume chega, a folha pode ir embora. O perigo está em jogá-la fora no dia em que uma pessoa nova entra: para quem chega, o costume é invisível.

## O papel muda enquanto a empresa muda
Um acordo é uma fotografia. Thomas Mayer e Jan Recker acompanharam por dois anos uma montadora alemã durante a passagem para métodos ágeis em escala e olharam só para o papel de arquitetura. Encontraram expectativas em disputa sobre o que a pessoa deveria fazer, mais pressão para se conformar, mais conflito de papel. As pessoas reagiram acumulando responsabilidades, comunicando mais, estudando mais e decidindo com mais intensidade. O ambiente de trabalho delas ficou **menos** estável, e não mais [@mayer2026].

Lemos só o resumo, e é um caso. Ele avisa para uma armadilha: no meio da mudança, a arquiteta dedicada aceita tudo o que ficou sem dono. Seis meses depois, a descrição do papel é a soma das lacunas da empresa. Se Teca notar que o acordo cresceu três linhas sem perder nenhuma, está na hora de rever.

## Traduzir é trabalho, e costuma ficar invisível
Quem leva o mesmo fato a quatro pessoas faz quatro versões, responde a quatro séries de perguntas e aparece em zero entregas. No fim do trimestre, a product owner tem uma função para mostrar e a engenheira tem código. A arquiteta tem uma reunião que não deu errado.

Isso produz dois vícios. O primeiro é fabricar documentos para ter o que mostrar. O segundo é voltar a decidir tudo, porque decisão aparece. Os dois são respostas compreensíveis a uma medida ruim. A solução parcial é registrar o efeito na voz do outro: "por causa da faixa em dias, o gerente adiantou o teste". Uma linha por mês, escrita por ele.

A tradução também pesa de modo desigual **sobre quem ouve**. A pessoa mais nova, a que fala português como segunda língua, a surda em uma reunião sem legenda, a que trabalha em outro turno: para elas, a versão falada chega pela metade. Um acordo que só existe em conversa favorece quem está sempre na conversa.

## Quem é novato muda a reunião, e isso é bom
As arquitetas e os arquitetos ouvidos por Almeida e colegas têm uma visão dupla das pessoas novatas nas reuniões de desenho. Dizem que elas exigem mais contexto e desviam o assunto. Dizem também que importa tê-las ali, porque não carregam a ideia do que "não dá" [@almeida2022, p. 8]. Uma das pessoas entrevistadas conta que a pergunta de quem não sabe obriga a explicar, e que nessa hora se descobre que não se entendia o que se pensava entender [@almeida2022, p. 10].

Junte isso ao técnico do hotel. A pergunta que teria evitado o pior foi feita, por alguém sem poder para insistir. O problema não estava em falta de gente atenta. Estava no que aconteceu com a pergunta. Um acordo decente diz o que fazer quando quem pergunta não aceita a resposta: **a dúvida fica aberta, com nome e data, até alguém mostrar a conta.** Como cuidar desse clima é assunto de [aula:segpsico].

## Quando uma das cadeiras é ocupada por um agente
Um agente que escreve código também recebe e leva, e a troca com ele tem um defeito próprio. Em uma demonstração publicada em 2026, mudar só a redação do pedido fez o mesmo atendimento nascer com estruturas bem diferentes, de 141 a 827 linhas, sem registro do porquê [@konrad2026, p. 2-3]. É um exemplo dos autores, e não um experimento.

No acordo de Teca, o agente entra **pela cadeira de quem o usa**. A engenheira continua respondendo pelo que volta. Mudam duas linhas. O que Teca leva passa a incluir a regra comum em uma forma que o agente leia. E o que volta passa a incluir a lista do que ele escolheu sem perguntar. "O agente fez" não é nome de quem decide.

## O que não se sabe sobre tudo isto
Vale dizer com clareza, antes que alguém cole esta aula em uma apresentação.

- Não encontramos, nesta busca, um estudo que compare times com e sem um acordo de troca escrito e meça o produto depois. A definição do começo é uma proposta organizada a partir de estudos vizinhos.
- Os estudos sobre arquitetas e arquitetos lidos aqui são, quase todos, de **percepção**. Contam o que as pessoas acham.
- Zhiyuan Wan e colegas ouviram 32 pessoas em 21 organizações sobre arquitetura na prática, e a maior parte das dificuldades apareceu em gestão, documentação, ferramentas e processo, e não em técnica de desenho [@wan2023, p. 1]. Isso apoia o foco desta aula, e é mais um conjunto de entrevistas.
- Os números mais firmes vêm da medicina e da construção. Neles, uma pessoa pode morrer, os papéis são regulados e a passagem se repete todo dia. O seu projeto difere nos três pontos.

::: debate É melhor ter uma arquiteta ou treinar o time?
**A favor de ter a pessoa:** alguém precisa acordar pensando no conjunto; o degrau do meio, sem nome, deixou a dívida crescer entre os times; e um grupo a 10% do tempo perde para a agenda do dia.

**A favor de treinar o time:** cada decisão que sai do time perde informação; uma pessoa sem horas vira fila; e o conhecimento que fica em uma cabeça vai embora com ela.

**Onde cada um tem razão:** com um ou dois times, treine e distribua. Com muitos times e fronteiras que mudam, tenha a pessoa **e** o grupo, e meça a fila. O erro é contratar a pessoa para não precisar conversar.
:::

# agora
## Exercícios, do reconhecimento à decisão

::: exercicio 1. O que falta neste acordo?
"Teca vai apoiar o time de agendamento sempre que preciso." Reescreva com as cinco partes do acordo de troca. Invente o que faltar e marque o que inventou.
:::

::: solucao
Uma versão possível: "Do time de agendamento, Teca **recebe** a lista de integrações da sprint, na segunda-feira. Ela **leva** a regra comum de cada integração e um exemplo que roda. **Quando:** até o terceiro dia da sprint, e de novo na revisão. **Quem decide:** Ravi, a referência técnica do time, exceto o formato da ficha, que é de Teca. **Volta:** Ravi conta que fronteira mudou."

Tudo nela foi inventado, e esse é o ponto: "apoiar sempre que preciso" não diz nada que possa ser cumprido ou cobrado. Repare que "sempre que preciso" também transfere ao time o trabalho de perceber que precisa.
:::

::: exercicio 2. Que fronteira é esta?
Para cada cena, diga se o problema é de palavra, de sentido ou de interesse, e o que fazer primeiro. (a) A recepção chama de "encaixe" o que o time chama de "reserva sem horário". (b) Produto e engenharia combinam "funciona sem internet"; para um é consultar, para a outra é também gravar. (c) A unidade do centro entende a regra nova e se recusa a adotá-la, porque perderá o relatório que o dono pede toda semana.
:::

::: solucao
(a) Palavra. Uma linha de glossário, com o termo da recepção na tela. (b) Sentido. Um exemplo resolve: "a internet cai às 15h; a consulta marcada às 15h10 aparece onde?". (c) Interesse. Explicar de novo não ajuda. Descubra o que o relatório garante a quem o faz, e negocie: a regra vale, e o relatório continua existindo por outro caminho até uma data.

O erro mais comum é responder (c) com um treinamento.
:::

::: exercicio 3. O melhor dia
Use o modelo da faixa com uma entrega de 20 dias. (a) Sem calcular, diga o maior dia em que o conselho único pode ser o melhor. (b) Teca aprende no ritmo $k = 0{,}2$ por dia. Verifique que o melhor dia está entre o sexto e o sétimo.
:::

::: solucao
(a) Antes do dia 10, pelo teorema. (b) O sinal de $V'$ é o de $g(t) = k(20 - t) - (e^{kt} - 1)$. Para $t = 6$: $0{,}2 \times 14 - (e^{1{,}2} - 1) = 2{,}8 - 2{,}32 = 0{,}48 > 0$. Para $t = 7$: $0{,}2 \times 13 - (e^{1{,}4} - 1) = 2{,}6 - 3{,}06 = -0{,}46 < 0$. Como $g$ só diminui, o zero está entre os dois.
:::

::: exercicio 4. Quanto o teste precisa acertar?
No caso do laboratório, com chance de 25%, atraso de 6 dias e R\$ 900 por dia, a partir de que taxa de acerto o teste de R\$ 900 compensa? E se a engenheira disser que o teste acerta 70%, qual chance mínima de atraso o justifica?
:::

::: solucao
A economia média é $0{,}25 \times a \times 6 \times 900 = 1350a$. Para passar de 900, $a > 900/1350 \approx 66{,}7\%$. Com $a = 0{,}7$, a economia é $c \times 0{,}7 \times 5400 = 3780c$, e o teste compensa quando $c > 900/3780 \approx 23{,}8\%$.

Com 25%, o teste compensa por pouco. Uma decisão assim apertada pede a pergunta que não custa nada: o que mais aprenderíamos com ele? E a conta ignora o caso em que o teste acusa um atraso que não viria.
:::

::: exercicio 5. O carimbo
Escreva o texto que deveria acompanhar a palavra "revisado" em três situações: você conferiu só os nomes dos campos; você leu tudo e não entendeu uma parte; você não teve tempo.
:::

::: solucao
"Conferi os nomes dos campos com a regra comum. Não conferi volumes nem o que acontece sem internet." "Li tudo. Não entendi por que a ficha é gravada duas vezes; minha revisão não vale para essa parte até alguém me explicar." "Não revisei. Quem pode olhar até quarta é Ravi." A terceira é a mais difícil de escrever, e é a que teria mudado mais coisas no hotel de Kansas City: ela tira a falsa prova da frente dos outros dois.
:::

## Uma questão de qualificação: a rede que cresceu
::: exercicio 6. Onze unidades e uma arquiteta
A clínica comprou outra rede e passou de cinco para onze unidades, com sete times. Teca continua sozinha. A direção pede uma proposta para o papel de arquitetura, em duas páginas, até sexta-feira. Os fatos:

- Teca se deu nota 7 em disponibilidade. Os times deram, em média, 4. Dois times não responderam.
- O diretor quer contratar mais duas arquitetas "para dar conta da fila".
- Uma das redes tem Anselmo, que há nove anos resolve todos os problemas de integração, sem cargo. Ele diz que não quer ser chefe e que está cansado.
- Nos últimos três meses, chegaram a Teca 96 pedidos. Ela classificou 70 como "de um time só". Uma tech lead contesta: diz que em 15 desses o outro time só descobriu depois.
- A product owner mais experiente é contra um grupo de arquitetura: "vai tirar gente das funções que pagam as contas".
- As recepcionistas da rede comprada usam um caderno para anotar o que o sistema não aceita. Ninguém perguntou o que há nele.

Escreva a proposta. Trate destes pontos: (1) o que os números dizem e não dizem; (2) que desenho do papel você escolhe e por quê; (3) o que fazer com Anselmo; (4) a resposta à product owner; (5) o que você faria antes de sexta.
:::

::: solucao Uma resposta defensável, comentada
**(1) Números.** A distância entre 7 e 4 vai no sentido esperado, e os dois silêncios valem mais que a média: ligue para os dois times. Os 70 pedidos "de um time só" são a classificação de Teca, e a contestação muda a conta. Se 15 afetavam outros times, os que cruzam passam de 26 para 41 em três meses, de 27% para 43%. O critério de alcance está sendo aplicado por quem vê menos o efeito. Nada disso diz se as decisões foram boas.

**(2) Desenho.** Contratar duas pessoas para a fila aumenta a vazão de um processo que não deveria existir. Proponho um grupo com uma pessoa de cada time, a 10% do tempo, com Teca facilitando, e uma hora semanal para o que cruza. Sete pessoas a 10% somam 0,7 de uma pessoa: menos que uma contratação, e com sete pontos de contato. O grupo escreve só as fronteiras. **Preço:** sete agendas e o risco de o time sempre vencer. **Revisão** em três meses, com a nota dos times e a contagem dos que cruzaram sem aviso.

**(3) Anselmo.** Ele já ocupa o degrau do meio, sem nome e sem hora. Perguntar o que ele quer vem antes de qualquer desenho. Uma oferta honesta: tempo reconhecido, duas pessoas aprendendo com ele, e plantão dividido. Se a resposta for não, o risco é da empresa, e o registro do que só ele sabe começa na semana que vem, com hora paga. Tratá-lo como "ponto único de falha" descreve o problema da rede como se fosse dele.

**(4) A product owner.** Ela tem razão no fato: serão horas a menos em funções. A conversa é de interesse, e não de explicação. Leve os 15 casos em que outro time descobriu depois, com os dias perdidos em cada um, e peça a ela que diga qual número a convenceria. Convide-a para definir as metas do grupo. Se os 15 casos custaram menos do que o grupo vai custar, ela ganhou a discussão.

**(5) Antes de sexta.** Ler o caderno das recepcionistas, com elas. Ali estão os casos difíceis que faltam em todos os exemplos.

**Outra resposta que se sustenta:** contratar **uma** pessoa para a rede comprada, com Anselmo, e adiar o grupo até a integração terminar. É preferível se os times da rede comprada ainda não confiam nos outros: um grupo com metade das cadeiras em silêncio toma decisões da outra metade.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Números | Usa 7, 4 e 70 como fatos | Nota os dois silêncios | Refaz a conta com os 15 contestados e diz quem classificou |
| Desenho | "Contratar" ou "criar um comitê" | Escolhe um e dá motivo | Dá preço, revisão e a condição em que escolheria o outro |
| Anselmo | Aparece como risco | Aparece com o cansaço | É consultado antes, e a proposta aceita um não |
| Interesse | Explica melhor à product owner | Reconhece a perda dela | Diz que evidência faria a proposta cair |
| Quem falta | Só os papéis técnicos | Cita a recepção | Vai ao caderno antes de escrever |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quando a pessoa que revisa um desenho escreve **o que não conferiu**, os defeitos de fronteira aparecem mais cedo?

**Método.** Estudo em etapas, com times de uma organização que aceitem. Em semanas sorteadas, cada time passa a escrever duas linhas em cada revisão: "conferi" e "não conferi". As semanas anteriores do mesmo time servem de comparação.

**Dado.** Para cada defeito que envolva mais de um time, a data em que nasceu e a data em que foi visto. Duas pessoas classificam, sem saber a semana de origem.

**Análise.** Diferença no tempo até a descoberta, por time, com intervalo. Registre o plano antes.

**Ameaças à validade.** Escrever "não conferi" pode fazer o time procurar mais defeitos, e não só mais cedo. Quem aceita participar talvez já se comunique bem. E o efeito da novidade costuma sumir: observe por pelo menos três meses.

**Ética.** A frase "não conferi" pode virar prova contra quem a escreveu. Combine antes que ela não entra em avaliação de desempenho, e interrompa o estudo se entrar.

# lembrar
## O que está firme, o que é medido e o que é opinião
**É conta.** No modelo da faixa, o melhor dia para um conselho único vem antes da metade da entrega. Vale enquanto valerem as duas curvas.

**É medido, em outras áreas.** Pergunta de corredor chega errada ou incompleta em cerca de metade das vezes, em um hospital [@burden2012]. Passagens padronizadas vieram junto com menos erros [@starmer2014] e com mais informação no mesmo tempo [@soares2022].

**É relato de quem trabalha com arquitetura.** O que mais falta nas reuniões é informação sobre o problema [@almeida2022]. Quem oferece se avalia melhor do que quem recebe avalia [@reiter2018]. Produto e arquitetura se aproximam quando o assunto é dívida que se espalha [@martini2015tese].

**É proposta desta aula.** O acordo de cinco partes, o pedido em cinco linhas e a folha da semana.

## O debate de hoje: papel, pessoa ou função espalhada?
Há trinta anos se discute se a arquitetura precisa de uma pessoa. A conversa atual mudou de pergunta. As empresas grandes têm a pessoa, os times autônomos fazem as escolhas, e o difícil é o meio. Mayer e Recker mostram que esse meio se mexe enquanto a empresa muda [@mayer2026]. Uma pesquisa polonesa com 54 profissionais mostra que decisões de arquitetura são tomadas com frequência por quem não tem o cargo [@borowa2026], assunto que [aula:papeis] desenvolve.

Se a função se espalha, a palavra "arquiteta" passa a descrever **uma conversa que alguém precisa conduzir**, e a pergunta útil deixa de ser quem tem o crachá. Passa a ser: nesta semana, quem recebeu, quem levou, quem decidiu e o que voltou?

A contrapartida é séria. Uma função de todos pode ser de ninguém. Os times da Locaweb estavam bem, cada um por dentro, quando o conjunto ficou sem quem cuidasse dele [@dediana2010, p. 3].

## Três perguntas abertas, e como investigar cada uma
::: aberto Um acordo escrito melhora a troca ou só a documenta?
**Por que está aberta:** as propostas de papéis em larga escala foram avaliadas por opinião, e o próprio autor pede validação mais longa [@martini2015tese, p. 171].

**Método:** sortear quais times começam o acordo primeiro e quais começam três meses depois.

**Dado:** defeitos de fronteira, tempo de espera por decisão e nota de disponibilidade, antes e depois.

**Ameaça:** times conversam entre si e copiam a prática antes da hora.

**O que mudaria a conclusão:** se o ganho aparecer já na semana de **escrever** o acordo e não crescer depois, o mérito é da conversa.
:::

::: aberto Quem as pesquisas sobre arquitetura deixam de ouvir?
**Por que está aberta:** o estudo do quadro branco ouviu só arquitetas e arquitetos [@almeida2022], e o de produto e arquitetura teve seis pessoas de produto [@martini2015tese, p. 153].

**Método:** repetir a pergunta "o que faltou?" para as quatro cadeiras da **mesma** reunião, em separado.

**Dado:** as quatro listas, e o quanto se sobrepõem.

**Ameaça:** cada pessoa pode citar o que falta nas outras cadeiras, e não na sua.

**O que mudaria a conclusão:** se as listas coincidirem, falta informação a todos por igual, e a tradução entre papéis importa menos do que esta aula supõe.
:::

::: aberto O que acontece com o papel quando a tradução é feita por uma máquina?
**Por que está aberta:** resumir o mesmo fato para quatro públicos é algo que modelos de linguagem já fazem, e não encontramos estudo que acompanhe o efeito sobre o papel.

**Método:** diário de quatro semanas com arquitetas que usam essas ferramentas, com cópia dos textos gerados e entrevistas com quem os recebeu.

**Dado:** o que o texto omitiu, quem percebeu e quando.

**Ameaça:** quem usa a ferramenta por gosto tende a relatar bem.

**O que mudaria a conclusão:** se quem recebe não notar diferença e as voltas continuarem, a parte valiosa do papel estava em perguntar, e não em redigir.
:::

## Leve isto para a segunda-feira
Escolha **uma** pessoa com quem você troca trabalho, de qualquer papel. Quinze minutos.

1. "O que você precisa receber de mim para decidir melhor, e em que forma?"
2. "Até que dia isso ainda muda alguma coisa para você?"
3. "O que eu preciso saber que só você sabe?"
4. "Quem decide quando a gente discordar?"
5. "Que nota, de 1 a 10, você dá para a minha disponibilidade?" Diga a sua depois.

Escreva as respostas em cinco linhas e mande de volta para ela corrigir. A correção é a parte que vale.

**Quando não usar.** Em um time pequeno, que se senta junto, o acordo já existe na conversa; escrevê-lo só acrescenta papel. Quando a pessoa está sobrecarregada, o primeiro passo é tirar trabalho, e não acrescentar uma reunião sobre como pedir trabalho. E, se a organização quer o acordo para ter a quem culpar depois, recuse: um papel que serve de prova contra alguém deixa de receber a verdade.

## O que faria esta aula mudar de conselho
Se um estudo com comparação mostrar que times sem nenhuma pessoa de arquitetura, com fronteiras bem escritas, produzem tão bem quanto os que a têm, a defesa do papel encolhe para os momentos de mudança. Se a volta da prática puder ser lida direto do código e da operação, sem ninguém contar, a quinta parte do acordo muda de forma. O que esta aula aposta que fica é o motivo das duas coisas: **quem decide longe do efeito precisa de alguém que lhe diga, a tempo, o que não está vendo.**
