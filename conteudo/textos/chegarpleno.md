# ideia
## Uma parte inteira tem começo, vãos e um depois
A primeira passada contou uma semana. Agora vale abrir a expressão que Rosângela usou: "do pedido ao ar". Ela cobre seis trabalhos, e até ontem só um deles era de Caetana.

::: definicao Parte inteira, nesta aula
Uma **parte inteira** é um pedaço do produto que uma pessoa de fora consegue usar e que uma pessoa de dentro consegue explicar. Quem responde por ela cuida do pedido, dos vãos que o pedido deixou, do que foi combinado com outros times, da construção com testes, da ida ao ar e do que acontece nas semanas seguintes.
:::

"Ir ao ar" é passar a funcionar para o público, e não só no computador de quem fez. "Contrato", aqui, não é papel assinado em cartório. É o combinado entre dois programas: o que um pergunta, o que o outro responde e o que os dois fazem quando algo dá errado. As aulas [aula:pr] e [aula:ci], deste módulo, e [aula:openapi], mais adiante, ensinam a parte técnica de cada pedaço. Nada disso é necessário para seguir esta aula.

```svg alt="Seis caixas em caminho: pedido, vãos do pedido, contrato com o outro time, construção, ida ao ar e o depois. A construção é só a quarta" legenda="Siga as setas. Quem é júnior recebe a caixa de construção pronta para preencher. Quem é pleno recebe a primeira caixa e responde pelas seis."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">antes, só a caixa de construção era sua</text><rect x="14" y="44" width="178" height="52" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="103.0" y="65.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Pedido</text><text x="103.0" y="84.5" font-size="15" text-anchor="middle" fill="#e6edf3">uma frase</text><rect x="208" y="44" width="178" height="52" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="297.0" y="65.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Vãos</text><text x="297.0" y="84.5" font-size="15" text-anchor="middle" fill="#e6edf3">o que não foi dito</text><rect x="208" y="122" width="178" height="52" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="297.0" y="143.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Contrato</text><text x="297.0" y="162.5" font-size="15" text-anchor="middle" fill="#e6edf3">com o outro time</text><rect x="14" y="122" width="178" height="52" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="103.0" y="143.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Construção</text><text x="103.0" y="162.5" font-size="15" text-anchor="middle" fill="#e6edf3">código e testes</text><rect x="14" y="200" width="178" height="52" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="103.0" y="221.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Ar</text><text x="103.0" y="240.5" font-size="15" text-anchor="middle" fill="#e6edf3">ligar aos poucos</text><rect x="208" y="200" width="178" height="52" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="297.0" y="221.5" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Depois</text><text x="297.0" y="240.5" font-size="15" text-anchor="middle" fill="#e6edf3">alguém usa e liga</text><path d="M193 70L197.0 70.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M207 70L197.0 75.0L197.0 65.0z" fill="#a9b7c6"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M193 70L207 70"/></circle><path d="M297 97L297.0 111.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M297 121L292.0 111.0L302.0 111.0z" fill="#a9b7c6"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M297 97L297 121"/></circle><path d="M207 148L203.0 148.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M193 148L203.0 143.0L203.0 153.0z" fill="#a9b7c6"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M207 148L193 148"/></circle><path d="M103 175L103.0 189.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M103 199L98.0 189.0L108.0 189.0z" fill="#a9b7c6"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M103 175L103 199"/></circle><path d="M193 226L197.0 226.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M207 226L197.0 231.0L197.0 221.0z" fill="#a9b7c6"/><circle class="pulso" r="4.5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M193 226L207 226"/></circle></svg>
```

O desenho ajuda a ver a mudança de um degrau para o outro. Ela não está em escrever código mais difícil. Está em **quantas caixas são suas**.

| Pergunta | Júnior | Pleno | Sênior |
|---|---|---|---|
| O que chega até você? | uma tarefa com o caminho combinado | uma parte, com vãos | um sistema que já funciona e já dá problema |
| Quem acha o que falta no pedido? | quem passou a tarefa | você | você, e às vezes antes de existir pedido |
| Quem fala com o outro time? | outra pessoa | você | você, e em nome do sistema |
| Quando termina? | quando a revisão aprova | quando o público usa e as primeiras dúvidas param | não termina |

A tabela é da escada deste curso. Cada empresa corta em outro lugar, e várias nem usam esses nomes. Se a sua usa, peça a versão dela por escrito. Se não usa, a terceira linha costuma ser a mais reveladora: quem conversa com os outros times sobre o seu trabalho?

## Sem supervisão não quer dizer sem ninguém
O degrau é descrito como "entregar sem supervisão", e a frase assusta mais do que deveria. Há duas coisas diferentes com esse nome.

::: definicao Supervisão presente e supervisão disponível
Na **supervisão presente**, alguém acompanha o trabalho enquanto ele acontece. Na **supervisão disponível**, alguém pode ser chamado, e quem decide chamar é você. Chegar a pleno troca a primeira pela segunda. Não tira as duas.
:::

A medicina estudou essa troca com o cuidado que faltou à tecnologia, porque ali o erro machuca gente. Em um hospital dos Estados Unidos, pesquisadoras e pesquisadores compararam os dois arranjos por nove meses. Vinte e duas médicas e médicos responsáveis passaram pelos dois, em ordem sorteada. Em um, entravam na visita aos pacientes já internados, junto com quem estava em formação. No outro, ficavam à disposição e não entravam [@finn2018, resumo].

O que se poderia esperar é que mais supervisão trouxesse menos erro. A taxa foi de 107,6 erros por mil dias de internação com a supervisão à disposição e de 91,1 com a supervisão presente. A diferença não foi estatisticamente significativa: os intervalos de confiança vão de 85,8 a 133,7 e de 76,9 a 104,0 [@finn2018, resumo].

Leia isso com cuidado, porque é um bom treino. "Não significativa" não quer dizer "igual". O número com supervisão presente é menor, e um estudo maior poderia confirmar uma vantagem. O que o estudo autoriza é modesto: nesse hospital, com 1.259 pacientes, não se conseguiu mostrar que a presença reduziu os erros.

O outro resultado é mais nítido, e interessa a quem está chegando. Com a pessoa responsável na roda, quem estava no primeiro ano falou menos, 55 minutos em vez de 64. E a sensação de autonomia caiu: 72% se sentiram com autonomia quando ela estava, contra 91% quando não estava [@finn2018, resumo]. **A presença de quem sabe mais muda quem fala.** Isso não é culpa de ninguém, e por isso precisa de combinado, e não de boa vontade.

## Poder decidir e decidir de verdade são coisas separadas
Rosângela é quem tem o direito de definir a regra da diferença de preço. Na quinta-feira, quem definiu foi Caetana. As duas frases são verdadeiras ao mesmo tempo, e há uma teoria para isso.

Philippe Aghion e Jean Tirole chamam a primeira coisa de **autoridade formal**, o direito de decidir, e a segunda de **autoridade real**, o controle efetivo sobre a decisão. O que separa uma da outra é a informação. Quem tem o direito pode desfazer a escolha de quem está abaixo, mas deixa de fazer isso quando a outra pessoa sabe muito mais e quer mais ou menos a mesma coisa [@aghion1997, p. 2]. Quem está sobrecarregado e sabe pouco acaba carimbando a proposta que chega [@aghion1997, p. 3].

Essa é a situação de quase toda pessoa plena. Você olha o problema de perto o dia inteiro. Quem coordena olha oito problemas de longe. Sem que ninguém assine nada, boa parte das decisões passa a ser sua de fato.

Os autores mostram os dois lados. Entregar a decisão aumenta a iniciativa de quem recebe, e custa a quem entrega uma parte do controle [@aghion1997, p. 1]. É um modelo matemático, sem dados de empresas nesse trecho, e serve para dar nome às coisas. O nome útil é este: **ao ganhar autoridade real, você ganha também a obrigação de contar o que fez com ela**. Rosângela não tem como desfazer uma escolha que não sabe que existe.

## O que deixa de ser seu
Toda chegada tem uma lista de ganhos. A outra lista costuma ficar sem dono.

- **O pedido limpo.** Alguém tirava as dúvidas antes de a tarefa chegar a você. Agora as dúvidas chegam junto.
- **A nota na hora.** Uma tarefa aprovada por dia dava três ou quatro "muito bom" por semana. Uma parte inteira pode levar um mês até alguém dizer algo.
- **O direito de não saber do resto.** "Isso é com o outro time" era uma resposta completa. Passou a ser o começo de uma conversa.
- **O lugar de quem está aprendendo.** As pessoas continuam gentis, e a paciência com a mesma pergunta diminui.

Nada disso é ruim em si. Quem espera só ganhos, porém, interpreta a falta como sinal de que não serve para o degrau. Voltaremos a isso.

## Os vizinhos desta aula
O calendário dos primeiros meses está em [aula:diaspleno]. O que cabe em cinco dias está em [aula:semanapleno]. Como provar que você já trabalha no degrau seguinte está em [aula:dossiepleno]. A visão de quem entrega a parte, e não de quem recebe, está em [aula:delegar].

# imagine
## A escola de música acerta no telefone e engana na goteira
A analogia acerta no essencial: quem recebe a chave recebe também um limite, e uma ligação bem escolhida mostra cuidado, e não fraqueza.

Ela engana em dois pontos. A goteira se anuncia. Você olha para cima e vê a água. O vão da diferença de preço não pingava em lugar nenhum: só aparecia para quem imaginasse uma pessoa trocando R\$ 80 por R\$ 50. **Boa parte do trabalho novo é procurar goteira onde o teto parece seco.**

E na escola de música existe uma manhã seguinte em que alguém abre a porta e confere tudo. Em um time, pode não haver. O arquivo entra, a tela funciona, e a regra fica lá por dois anos, até alguém perguntar quem decidiu aquilo. Por isso a segunda coluna, "decido e aviso", faz falta na analogia e não pode faltar no trabalho.

# preveja
## "Se eu perguntar, vão achar que me promoveram cedo demais"
Esta é a previsão mais comum de quem chega, e ela tem uma parte certa.

Tara Kennedy e colegas acompanharam equipes de três hospitais-escola no Canadá. Foram 216 horas de observação, 65 entrevistas curtas e outras longas, com 124 pessoas ao todo, entre quem ensina e quem está em formação [@kennedy2009, métodos]. A pergunta era quando a pessoa em formação chama ajuda. A resposta não foi "quando o caso é grave". Gravidade contava, e contavam também o humor e a distância de quem seria chamado, a vontade de fazer sozinha e a avaliação do fim do estágio [@kennedy2009, resultados].

O centro da história é o **crédito profissional**. As pessoas acreditavam que pedir a ajuda certa aumentava o seu crédito, como sinal de quem conhece os próprios limites. Pedir demais, ou pedir algo que já deveriam saber, diminuía [@kennedy2009, resultados]. Repare que a crença tem dois lados. Quem se lembra só do segundo fica quieta na goteira.

Elas usavam quatro estratégias para pedir sem perder crédito: mostrar por que o caso merecia atenção, juntar perguntas para um bom momento, **chegar com um plano** e perguntar primeiro a alguém menos poderoso [@kennedy2009, resultados]. Um dos médicos responsáveis descreveu a melhor aluna como a que traz a informação, a impressão dela, o plano, e pede que confiram antes de agir. Do outro lado ele pôs dois tipos: quem age e conta depois, e quem não traz plano nenhum [@kennedy2009, resultados]. Caetana foi as duas coisas na mesma semana.

A estratégia de juntar perguntas tem um risco que o estudo flagrou. Uma residente guardou a dúvida sobre um exame para a hora conveniente, e, quando perguntou, o exame seguinte já tinha sido feito antes da decisão que dependia do primeiro [@kennedy2009, resultados]. Guardar pergunta barata é educação. Guardar pergunta cara é a quinta-feira de Caetana.

::: limite O que esse estudo não mede
São relatos e observações em duas especialidades, em uma cidade grande. O próprio grupo pede cautela com o efeito da presença de quem observa e com outros lugares [@kennedy2009, limitações]. Ele descreve o que as pessoas **temem**. Se o crédito cai mesmo, é outra pergunta.
:::

## A forma do pedido muda a nota mais do que a quantidade
A outra pergunta tem resposta parcial. Yihao Liu e colegas separaram dois jeitos de pedir ajuda. No **autônomo**, a pessoa quer aprender a resolver. No **dependente**, quer a solução pronta. Em um estudo de campo, o primeiro se ligou a avaliações melhores, porque a pessoa passou a se ver como mais competente. O segundo se ligou a avaliações piores, porque os colegas passaram a vê-la como menos competente. Três experimentos com cenas escritas apontaram na mesma direção [@liu2021, resumo].

Peter Bamberger e D. Geller encontraram algo parecido com gente nova. Entre 110 pessoas recém-contratadas para atender clientes, pedir muita ajuda só andou junto com desempenho melhor em quem pedia para aprender, ou em quem dependia pouco da solução dos outros [@bamberger2011, resumo]. A medida de desempenho vinha dos registros da empresa, e não da opinião da chefia, o que torna o achado mais interessante.

Nenhum dos dois foi feito com quem programa. Lidos juntos, eles trocam a pergunta de "estou perguntando demais?" para "o que a minha pergunta pede: um peixe ou uma aula de pesca?". A mensagem da parte "Quebre de propósito" pedia o peixe.

## "Se ninguém reclamou, estava combinado"
Mayara Souza estudou duas equipes brasileiras de software em sua tese de doutorado na Universidade Federal de Pernambuco. Fez 32 entrevistas, leu documentos e observou o trabalho [@souza2026, resumo]. Uma das perguntas era: quem depende do que você faz? Um desenvolvedor respondeu que achava que ninguém, parou, e disse que a pergunta o tinha feito pensar [@souza2026, p. 78]. Havia quem dependesse.

A tese chama isso de **assimetria de percepção**: de um lado, alguém espera; do outro, ninguém sabe que está sendo esperado. Onde a assimetria era maior, apareceram mais ansiedade e frustração do lado que recebe [@souza2026, p. 148].

Nilo estava nessa posição. Ele dependia de uma regra que Caetana estava escrevendo, e ela não sabia. O silêncio dele não era concordância. Era falta de notícia.

## "Autonomia é me deixarem quieta"
A última previsão confunde liberdade com isolamento. Frederick Morgeson e colegas mediram, em um estudo de campo, a autonomia das pessoas, a habilidade e o tamanho do papel, isto é, quantas tarefas cada uma considerava suas. Mais autonomia andou junto com papel mais **largo**, e papel mais largo andou junto com desempenho melhor [@morgeson2005, resumo]. As três medidas juntas explicaram 23% das diferenças de tamanho do papel. É associação, e sobra muita coisa de fora.

Mesmo assim, a direção contraria a intuição. Quem ganha autonomia costuma acabar conversando com mais gente, e não com menos. Se a sua agenda ficou vazia depois da promoção, desconfie: talvez a parte que lhe entregaram seja menor do que o título.

# rodar
## Quando vale perguntar: uma conta que cabe no guardanapo
A regra das três colunas nasceu de uma conversa. Dá para chegar a ela também por uma conta, e a conta mostra **por que** a coluna da direita é curta.

Perguntar custa tempo: o seu, para escrever, e o da outra pessoa, para parar e entender. Digamos 15 minutos no total. Não perguntar também custa, às vezes: a chance de você errar, multiplicada pelo tempo de refazer. Se essa perda esperada for maior do que 15 minutos, pergunte.

```python rodar
PERGUNTAR = 15
escolhas = [
    ("cor do botão", 0.3, 5),
    ("texto do aviso", 0.4, 10),
    ("nome da pasta", 0.5, 10),
    ("diferença de preço", 0.5, 960),
]
for nome, erro, refazer in escolhas:
    perda = erro * refazer
    virada = PERGUNTAR / refazer
    vale = "decida"
    if perda > PERGUNTAR:
        vale = "pergunte"
    print(f"{nome:18} perda {perda:5.1f} min |", f"virada {virada:6.1%} | {vale}")
```

Os números são inventados para a aula, e 960 minutos são os dois dias de oito horas da sexta-feira. A coluna **virada** é a mais útil. Ela diz com que chance de erro a pergunta passa a valer a pena. Para a cor, seria preciso errar mais de 100% das vezes: nunca vale. Para a diferença de preço, 1,6% de chance de estar errada já paga a conversa.

```svg alt="Barras: cor 1,5 minuto, texto 4, pasta 5 e diferença de preço 480. Uma linha tracejada marca 15 minutos, o custo de perguntar" legenda="Só a barra que passa da linha tracejada paga a pergunta. Os números são inventados; a distância entre as barras é o que importa."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">minutos que se espera perder sem perguntar</text><text x="150" y="68" font-size="15" text-anchor="end" fill="#e6edf3">cor do botão</text><rect x="160" y="48" width="3.0" height="28" rx="4" fill="#34d399" fill-opacity=".45" stroke="#34d399" stroke-width="2"/><text x="171" y="68" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">1,5</text><text x="150" y="112" font-size="15" text-anchor="end" fill="#e6edf3">texto do aviso</text><rect x="160" y="92" width="3.0" height="28" rx="4" fill="#34d399" fill-opacity=".45" stroke="#34d399" stroke-width="2"/><text x="171" y="112" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">4</text><text x="150" y="156" font-size="15" text-anchor="end" fill="#e6edf3">nome da pasta</text><rect x="160" y="136" width="3.0" height="28" rx="4" fill="#34d399" fill-opacity=".45" stroke="#34d399" stroke-width="2"/><text x="171" y="156" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">5</text><text x="150" y="200" font-size="15" text-anchor="end" fill="#e6edf3">diferença de preço</text><rect x="160" y="180" width="170.0" height="28" rx="4" fill="#fb8b8b" fill-opacity=".45" stroke="#fb8b8b" stroke-width="2"/><text x="338.0" y="200" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">480</text><path d="M165.3 40V220" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="172" y="238" font-size="15" text-anchor="start" fill="#facc15">15 min: o preço de perguntar</text></svg>
```

Pense agora no mês inteiro. Se aparecerem 40 escolhas parecidas com as três primeiras, perguntar sobre todas custa 600 minutos, dez horas de conversa. Decidir sozinha e refazer as que saírem erradas custa, em média, 3,5 minutos cada uma: 140 minutos no total. **Deixar de perguntar o que é barato libera as horas em que você pergunta o que é caro.**

## O que a conta esconde
A conta é boa para mostrar a forma do problema e ruim para decidir um caso. Quatro motivos.

**Você não sabe a chance de errar.** Uma pessoa em formação, no estudo canadense, disse que só pergunta quando parece urgente, e que não tem certeza de ser a melhor juíza disso [@kennedy2009, resultados]. Quem chega erra justamente em achar que não vai errar.

**O custo cai em outra pessoa.** Os 960 minutos eram de Caetana. A conversa difícil ao telefone seria de Nilo, e os R\$ 30 seriam de quem comprou. Nenhum dos dois está na conta.

**Perguntar ensina.** Uma resposta com motivo serve para as próximas dez escolhas. A conta trata cada pergunta como se fosse a última.

**Algumas coisas não se refazem.** Dinheiro devolvido a mais, mensagem enviada a três mil pessoas, dado apagado. Para isso, "refazer" não tem número.

Daí sai a versão prática. Em vez de estimar chances, separe por **tipo**. Dinheiro, promessa ao público, dado de pessoas, trabalho de outro time e qualquer coisa sem volta vão para "pergunto antes", mesmo que você tenha certeza. O resto você decide.

## A mesma semana, com o combinado
Refaça o calendário de Caetana com a folha de três colunas.

| Dia | Como foi | Com o combinado |
|---|---|---|
| Segunda | pergunta a cor | decide a cor e procura vãos no pedido com Nilo, por meia hora |
| Terça | pergunta o texto | escreve o texto e manda a Nilo: "vai assim, me diga se alguém vai estranhar" |
| Quarta | pergunta a pasta | olha onde estão os outros arquivos |
| Quinta | decide a diferença, calada | leva a diferença com um plano; segue nos testes até a resposta |
| Sexta | descobre a regra em público | mostra a troca com a regra já combinada |

São três conversas em vez de três perguntas e um susto. A primeira delas, com Nilo, é a que mais rende: **quem atende o público conhece os vãos antes de existir programa**. Meia hora com ele, na segunda, provavelmente teria mostrado a diferença de preço. "Provavelmente" é inferência da aula: não há medida disso aqui.

# linhas
## O combinado, preenchido e comentado
Esta é a folha que Rosângela e Caetana escreveram na sexta, já com um mês de uso.

| Coluna | O que entra | Como a outra pessoa fica sabendo |
|---|---|---|
| **Decido** | nomes, pastas, cores do padrão da casa, ordem do trabalho, testes | não precisa |
| **Decido e aviso** | textos que o público lê, atraso de até dois dias, ferramenta nova só para mim | uma linha no canal do time, no mesmo dia |
| **Pergunto antes** | dinheiro, prazo prometido fora do time, dado de quem compra, trabalho de outro time, qualquer coisa sem volta | mensagem com plano e hora |
| **Não é meu** | preço dos ingressos, contrato com os teatros, quem entra na escala de plantão | levo a quem é dono |

Quatro detalhes fazem a folha funcionar.

**A quarta linha.** Dizer o que não é seu protege tanto quanto dizer o que é. Sem ela, em dois meses Caetana estaria decidindo a escala de plantão porque ninguém mais decidiu.

**"No mesmo dia".** Avisar na sexta o que se decidiu na segunda é contar uma novidade velha. Quem lê já não tem o que fazer com ela.

**Exemplos, e não princípios.** "Decisões importantes" não ajuda, porque todo mundo acha que sabe quais são. "Atraso de até dois dias" ajuda.

**Uma data para rever.** Elas marcaram trinta dias. Na revisão, o texto do aviso desceu para "decido", porque Nilo nunca tinha mudado nada. A folha que só cresce para a direita virou controle.

A ideia de definir antes o que sempre merece um chamado aparece também no estudo canadense, como recomendação às escolas: deixar explícito, para cada fase, que tipo de situação sempre justifica procurar a pessoa responsável [@kennedy2009, discussão]. O grupo propõe e não testa. A folha acima é modelo desta aula.

## A pergunta com plano, peça por peça
Leia de novo a mensagem consertada da primeira passada, agora como quem vai escrever a próxima.

| Peça | Na mensagem de Caetana | Se faltar |
|---|---|---|
| o fato | "a sessão nova pode estar esgotada" | a outra pessoa adivinha o assunto |
| dois caminhos | esconder, ou mostrar com aviso | parece que só existe o seu |
| a sua preferência | "prefiro mostrar" | a decisão volta para quem sabe menos |
| o motivo, com fonte | o que Nilo ouve ao telefone | vira gosto contra gosto |
| a hora | "até amanhã às 10h" | a resposta vem na semana que vem |
| o custo de voltar | "é uma linha" | ninguém sabe se pode errar |
| o que segue andando | "continuo nos testes" | um dia parado sem ninguém notar |

A quinta e a sexta peças andam juntas. **Só dê ao silêncio o valor de um sim quando voltar é barato.** Se a troca mexesse em dinheiro, a frase certa seria: "não sigo sem a sua resposta; se ficar para depois de quinta, a data muda". É mais dura, e é honesta.

## Quem responde também ensina a perguntar
Falta a outra metade da folha: o que quem coordena faz com a pergunta. Nancy Sturman e colegas ouviram, em grupos de conversa, pessoas em formação para a medicina de família na Austrália. O modo como a primeira pergunta era recebida pesava muito nas seguintes. As pessoas voltavam a quem respondia depressa, a quem consideravam competente naquele assunto e a quem não as diminuía na frente do paciente [@sturman2020, resumo].

São poucas pessoas, quase todas de cidades grandes [@sturman2020, limitações]. O recado para Rosângela, porém, cabe em qualquer lugar: a folha não funciona se toda pergunta da terceira coluna receber um suspiro. Combine também a resposta. "Respondo até o fim do dia, mesmo que seja para dizer que ainda não sei" vale mais do que a frase "pode me chamar para tudo", que ninguém sabe usar.

## A ajuda que toma a parte de volta
O combinado resolve a relação com quem coordena. Falta outra, menos falada.

Amadeu é o sênior do time. Ele foi quem mais defendeu a promoção de Caetana. Na segunda semana, ela pede que ele olhe um pedaço do código. Ele olha, à noite reescreve metade e de manhã manda: "dei uma ajeitada, ficou mais limpo". Ficou mesmo. Caetana agradece e passa a tarde tentando entender a própria parte.

Os interesses são generosos dos dois lados. Amadeu quer que ela não passe vergonha na entrega; mostrar o jeito certo é como ele cuida. Caetana quer responder pelo que é dela, e não sabe como dizer isso a quem a ajudou a chegar ali. E há um interesse que ninguém disse: se a parte quebrar em um domingo, quem vai saber consertar?

Ela tem três saídas, e as três custam.

- **Aceitar e estudar o código novo.** Preserva a relação e ganha uma aula. O preço é a parte virar dos dois, sem que isso tenha sido combinado, e a cena se repetir no mês seguinte.
- **Desfazer o que ele mudou.** Recupera a parte. Custa a amizade de uma manhã, e talvez perca uma melhoria de verdade.
- **Conversar antes de mexer no código.** "Aprendi com o que você mudou, e quero manter duas coisas. Quando algo quebrar, o telefone toca comigo, e eu preciso reconhecer cada linha. Da próxima vez, você me mostra o ponto e eu mudo?" Custa uma conversa constrangida, e Amadeu pode se magoar.

Caetana escolheu a terceira. Amadeu se magoou um pouco, durante um almoço. Depois passou a escrever perguntas no lugar de consertos. Nada garante que termine assim. O que muda as chances, na leitura desta aula, é o motivo que ela deu: ela não falou de respeito nem de território, falou de quem atende quando quebra.

O outro lado também merece defesa. Há horas em que quem sabe mais deve tomar o teclado: o ingresso está sendo vendido em dobro, o público está na porta. Em emergência, ajuda-se primeiro e conversa-se depois. O problema é o conserto que chega sem emergência e sem aviso.

# quebre
## Cinco jeitos de fazer o trabalho antigo com o título novo
Quem chega raramente erra por falta de técnica. Erra porque continua fazendo bem o que já fazia. Os cinco jeitos abaixo são modelo da aula, e quase toda pessoa passa por dois ou três.

1. **Pedir a próxima tarefa.** Você termina a tela e pergunta "o que faço agora?". A parte ainda tem quatro caixas abertas. A pergunta nova é "o que falta para alguém usar isto?".
2. **Entregar código e chamar de entrega.** Está tudo pronto e ninguém ligou. O público continua sem trocar de sessão.
3. **Resolver tudo sem contar.** É o erro de quinta. Parece maturidade e deixa regras escondidas.
4. **Aceitar o prazo que veio pronto.** "Dá para sexta?" "Dá." No degrau anterior, a data era problema de outra pessoa. Agora a data é uma promessa sua. O assunto continua em [aula:diaspleno].
5. **Virar ajudante de todo mundo.** Você sabe mais do que há um ano, as pessoas perguntam, e é gostoso responder. No fim da semana, a parte não andou. A conta disso está em [aula:semanapleno].

O terceiro e o primeiro parecem opostos e têm a mesma raiz: a pessoa ainda não sabe qual é o tamanho da parte. Por isso o remédio é o mesmo combinado.

## A perda que ninguém conta
Caetana levou três semanas para dizer a uma amiga: "eu estava melhor antes". Não era o trabalho. Era a falta de alguém dizendo, todo dia, que estava bom.

No degrau anterior, o elogio vinha embutido no processo. Cada tarefa revisada era uma pequena nota. Em uma parte de seis semanas, o processo fica quieto, e a cabeça preenche o silêncio com a pior hipótese. Some a isso o fim da licença para não saber, e a pessoa mais elogiada do trimestre passado se sente uma fraude com crachá novo.

Três coisas ajudam, e nenhuma é um conselho para ter mais confiança.

- **Dividir a parte em pedaços que alguém usa.** Um pedaço no ar a cada semana devolve a nota que sumiu, e dessa vez dada por quem usa.
- **Pedir a conversa que antes vinha pronta.** "Em quinze minutos, por mês: o que eu deveria continuar e o que deveria mudar?" Quem coordena muitas vezes acha que o silêncio dela já é elogio.
- **Nomear a perda.** Dizer "sinto falta de alguém conferindo" não é pedir para voltar. É informação para quem distribui o trabalho.

::: limite Quando não é a chegada
Tristeza que não passa, noites sem dormir e vontade de sumir não são um degrau de carreira. Procure um serviço de saúde e, se der, conte a alguém de confiança. Esta aula fala do desconforto comum de um papel novo.
:::

## Eliseu não quer subir
Eliseu é pleno há nove anos na mesma empresa. Conhece o mapa de lugares de cada teatro da cidade, entrega o que promete e sai às cinco para buscar a neta. Todo ano alguém pergunta quando ele vai virar sênior. Todo ano ele responde que não vai.

As pessoas em volta têm teorias. "Acomodou." "Tem medo." Ninguém perguntou o que Eliseu ganha ficando: ele gosta de fazer, e não quer o telefone de madrugada.

A pesquisa tem um nome para quem fica muito tempo no mesmo degrau: **platô de carreira**. Uma revisão de quarenta anos, com 72 fontes, encontrou o quadro que se esperaria. Quem se vê no platô relata, em geral, menos satisfação e mais vontade de sair [@yang2019, resumo]. Mas a revisão separa dois platôs que a conversa de corredor mistura.

::: definicao Platô de cargo e platô de conteúdo
No **platô de cargo**, a pessoa não espera novas promoções. No **platô de conteúdo**, o trabalho parou de trazer algo novo. Os dois podem vir juntos ou separados [@yang2019, resumo].
:::

E ela traz três achados que defendem Eliseu.

**Querer importa.** O platô de cargo pesou mais em quem desejava a promoção [@yang2019, p. 18 do manuscrito]. Para quem não quer, a falta dela é só um fato.

**Desafio protege.** Quem recebia trabalho interessante sentiu menos o efeito de não subir [@yang2019, p. 19 do manuscrito].

**Expectativa quebrada machuca.** Em um estudo menor, com 87 pessoas acompanhadas por oito meses, parte do dano passava pela distância entre o que a pessoa esperava e o que veio. Só o platô de conteúdo se ligou diretamente a menos satisfação [@yang2018, resumo].

Ficar é uma escolha legítima, e ela tem preço. O salário do degrau para em algum ponto. A tecnologia muda, e alguém que só faz o que já sabe pode acordar no platô de conteúdo sem ter escolhido. Se você quer ficar, diga em voz alta e negocie a outra parte: "não quero o cargo de sênior. Quero, uma vez por ano, um assunto que eu nunca fiz". E quem coordena pode retribuir com uma coisa rara: parar de tratar a resposta como fase.

## Quando a empresa dá o título e não dá a parte
Até aqui, a culpa parecia de quem chega. Muitas vezes não é.

Há lugares em que a promoção muda o crachá e o salário, e a pessoa continua recebendo tarefas com o caminho pronto. Outros entregam a parte e reabrem cada decisão na reunião de quinta. Há também o caso contrário: a parte inteira chega sem o título, por um ano, com a promessa de que "vai sair".

Os três têm um teste em comum. Pegue as seis caixas do desenho e escreva, em cada uma, quem decidiu na última entrega. Se o seu nome aparece em uma só, você mudou de título e não de trabalho. Se aparece em cinco e o seu salário é de outro degrau, você mudou de trabalho e não de título. Nos dois casos, a folha é o começo de uma conversa com data, e não uma acusação. Como juntar essa prova é assunto de [aula:dossiepleno].

::: debate O problema é seu ou da casa?
De um lado: a pessoa precisa ocupar o espaço, e quem espera autorização para tudo nunca chega. Do outro: Aghion e Tirole lembram que a autoridade real depende do que os outros deixam acontecer. Se quem tem o direito de decidir reabre tudo, a iniciativa não compensa, e parar de propor é uma resposta racional [@aghion1997, p. 3]. Esta aula fica com a ordem prática: ocupe por seis semanas, com aviso e registro. Se depois disso as decisões continuarem voltando, o assunto deixou de ser a sua postura.
:::

## O que estes estudos não dizem
Quase tudo o que há de medido nesta aula vem de hospitais, de atendimento a clientes e de amostras de várias profissões. Só a tese de Mayara Souza olhou para equipes de software. Procuramos um estudo que acompanhasse desenvolvedoras e desenvolvedores na passagem de júnior para pleno, antes e depois, e não encontramos nesta busca. Pode existir.

Levar a medicina para o software também pede cuidado. Em um hospital, a formação tem etapas, exame e supervisão obrigatória. Em uma empresa, "pleno" é um nome que cada casa define. A semelhança que justifica o uso é uma só: nos dois lugares, uma pessoa passa a decidir sem alguém ao lado, e tem de escolher quando chamar.

# agora
## Exercícios
::: exercicio 1. Ache os vãos
O pedido diz: "Quem comprou meia-entrada precisa poder trocar de sessão". Meia-entrada é o ingresso com desconto para quem tem direito a ele, como estudantes, com comprovante. Escreva quatro coisas que o pedido não diz, e em que coluna do combinado cada uma entra.
:::
::: solucao
Quatro possíveis, entre outras. (1) O comprovante precisa ser mostrado de novo na nova sessão? Envolve regra legal: pergunto antes, a quem cuida do jurídico. (2) Se as meias da nova sessão acabaram, a pessoa pode trocar pagando a diferença? Dinheiro: pergunto antes. (3) O texto do botão muda para quem tem meia? Decido e aviso. (4) O nome do campo que guarda o tipo de ingresso? Decido.

Correção de 0 a 5: um ponto por vão real, até quatro; um ponto se pelo menos um deles foi para alguém de fora do time. Uma lista só de detalhes de tela vale no máximo dois.
:::

::: exercicio 2. Refaça a conta
Perguntar a uma pessoa de outro fuso horário custa 15 minutos de trabalho e um dia de espera, em que você consegue fazer metade do que faria. O dia tem 480 minutos. Uma escolha leva 90 minutos para refazer. Com que chance de erro a pergunta passa a valer a pena?
:::
::: solucao
O custo da pergunta é $15 + 480/2 = 255$ minutos. A perda máxima, errando com certeza, é 90. Como $255 > 90$, a pergunta não vale a pena com chance nenhuma: decida, avise e deixe pronto o caminho de volta. A conta muda se você tiver outro trabalho para fazer enquanto espera. Aí o custo volta a 15 minutos, e a virada é $15/90$, cerca de 17%. **Ter um segundo pedaço pronto para tocar barateia as suas perguntas.**
:::

::: exercicio 3. Responda a Amadeu
São nove da manhã. Você abre o computador e lê: "dei uma ajeitada no seu código ontem, ficou mais limpo". A entrega é na quinta. Escreva ou grave a sua resposta, em até cinco frases.
:::
::: solucao
Uma resposta possível: "Obrigada por olhar com cuidado. Gostei de como você separou o cálculo da diferença; vou manter. Preciso reconhecer cada linha, porque se quebrar no domingo quem atende sou eu. Podemos passar juntos pelas outras duas mudanças às dez, por quinze minutos? Da próxima vez, me aponte o lugar e eu mudo."

Correção de 0 a 5. Um ponto por agradecer algo específico. Um por dizer o que fica. Dois por explicar o motivo sem acusar. Um por propor o jeito da próxima vez, com hora. Perde dois pontos quem escreve "tudo bem!" e guarda a raiva, e também quem escreve "por favor, não mexa no meu código": as duas frases escondem o motivo.
:::

## Um caso para resolver com calma
Você chegou a pleno há um mês. A coordenadora saiu, e a nova só começa daqui a três semanas. O combinado de três colunas era com quem saiu. Na sua terceira coluna há duas decisões abertas: o que fazer com quem trocou de sessão e quer trocar de novo, e a data que o comercial já anunciou aos teatros, dez dias antes do que você acha possível. Um colega sênior diz: "decide aí, todo mundo confia em você". Escreva o que você faz em cada uma das duas, com quem fala e o que deixa registrado.

::: solucao Uma leitura e os critérios
Há mais de uma resposta defensável. Uma boa separa as duas decisões.

A **segunda troca** é regra para o público e, por enquanto, tem volta: dá para começar com "uma troca por ingresso" e liberar depois. Você pode propor isso a Nilo e a alguém do comercial, escrever quem concordou e pôr uma data para a nova coordenadora rever. Começar restrito é o lado de onde se volta com menos dano.

A **data** é uma promessa que outra área já fez. "Decide aí" não dá a ninguém o direito de mudá-la. O caminho é procurar quem responde pela área enquanto o cargo está vago e levar o que cabe na data anunciada, o que não cabe e o que muda se ela ficar. Sem resposta, a data anunciada continua de pé, e o risco fica escrito com o nome de quem foi avisado.

Correção de 0 a 5: um ponto por separar as duas pela possibilidade de voltar; um por falar com quem vive a consequência; um por achar quem tem o direito de decidir na vaga; um por registrar com data de revisão; um por dizer o que fica sem resposta. Zero para quem decide a data sozinha, e para quem espera três semanas em silêncio.
:::

## Para usar na segunda-feira
1. Escreva as três colunas para a sua parte atual, com dois exemplos em cada uma. Acrescente a quarta: o que não é seu.
2. Mostre a quem coordena e pergunte: "o que está na coluna errada?".
3. Procure a pessoa que atende o público e peça meia hora: "o que as pessoas vão perguntar sobre isto?".
4. Pergunte a três colegas: "alguma coisa sua espera por mim?". Anote as respostas que surpreenderam.
5. Marque a revisão da folha para daqui a trinta dias.

## Uma pesquisa pequena que cabe em um semestre
**Pergunta:** quais perguntas quem acabou de chegar a pleno deixa de fazer, e quanto custam? **Método:** um diário de quatro semanas com dez a quinze pessoas recém-promovidas, de pelo menos três empresas. Toda vez que alguém decidir sozinha ou pensar em perguntar, anota o assunto, o que fez e o motivo. Depois, uma entrevista por pessoa. **Comparação:** as escolhas caladas que precisaram ser refeitas e as que não precisaram. **Ameaças:** o diário muda o comportamento, como o próprio estudo canadense teme da observação; e quem aceita participar talvez já pergunte mais. Dados de trabalho pedem consentimento e cuidado para que a chefia não leia respostas individuais.

# lembrar
## O que está firme, o que é indício e o que é da aula
| Afirmação | Situação |
|---|---|
| Quem está em formação pesa o próprio crédito ao pedir ajuda | descrito com cuidado em hospitais [@kennedy2009, resultados]; plausível em outros lugares |
| Mais supervisão presente reduz a sensação de autonomia | medido em um experimento, em um hospital [@finn2018, resumo] |
| Mais supervisão presente reduz erros | não demonstrado nesse experimento; também não descartado |
| Pedir para aprender combina com avaliação melhor do que pedir pronto | um estudo de campo e três experimentos [@liu2021, resumo] |
| Ficar no degrau faz mal | depende de querer subir e de o trabalho ter novidade [@yang2019, p. 18 e 19 do manuscrito] |
| Três colunas evitam surpresas | prática proposta pela aula; ninguém testou aqui |

## Um degrau acima
Quem é sênior lê a sexta-feira de Caetana e pergunta onde mais há regras escritas por alguém que não sabia que estava escrevendo uma regra. O interesse passa da parte para o sistema.

Quem dirige lê outra coisa. A empresa promoveu Caetana em uma segunda-feira e não reservou nem uma hora para dizer o que mudava. A diretora que promove dez pessoas por ano produz dez sextas-feiras como aquela, e costuma saber delas como "problemas de maturidade" de cada pessoa. Se três pessoas recém-promovidas tropeçam no mesmo ponto, o ponto não está nelas. Pergunta para a próxima reunião de diretoria: **quem conversa com a pessoa promovida na primeira semana, e o que essa conversa precisa deixar escrito?**

## O que continua em aberto
**Quanto tempo dura a chegada?** As aulas falam em noventa dias por convenção. Não achamos medida para esta passagem em software.

**As três colunas funcionam com qualquer pessoa na coordenação?** Com alguém que muda de ideia toda semana, a folha pode virar prova contra quem a escreveu. Seria útil comparar times com e sem o combinado, sorteando quem começa primeiro.

**Assistentes de inteligência artificial mudam o que se pergunta?** Uma pergunta feita a um programa não gasta crédito diante de ninguém, e isso pode ajudar quem teme perguntar. Também pode esconder de vez a regra que só Nilo conhecia. Fica como hipótese da aula.

## O que faria esta aula mudar de conselho
Um experimento em times de software mostrando que o combinado escrito atrasa sem reduzir retrabalho. Ou uma medida mostrando que quem decide calada e corrige depois chega ao mesmo lugar, com menos custo para os outros. Até lá, o conselho se apoia em uma conta pequena, em estudos de outras áreas e na experiência de quem já esteve do lado de Nilo.

## Leve isto
- A parte inteira inclui os vãos do pedido e as semanas depois da entrega.
- Separe por tipo, e não por confiança: dinheiro, promessa, dado de pessoas, trabalho alheio e coisa sem volta pedem conversa.
- Leve um plano junto com a pergunta. O silêncio só vale como sim quando voltar é barato.
- Pergunte quem espera por você. Muita gente não sabe a resposta.
- Ficar no degrau é uma escolha. Escolha com o trabalho interessante dentro.
