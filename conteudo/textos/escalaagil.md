# ideia
## "Escala" junta quatro crescimentos que pedem remédios diferentes
Quando alguém diz que "precisa escalar o ágil", pode estar falando de quatro coisas. **Mais times no mesmo produto.** **Mais produtos na mesma empresa.** **Mais níveis de decisão**, da lista do time até o orçamento do ano. **Mais lugares**, com gente em cidades e fusos diferentes. A papelaria tem um pouco da primeira e um pouco da segunda. Um remédio feito para a quarta não a ajudaria em nada.

Os pesquisadores também não usam a mesma régua. Torgeir Dingsøyr, Tor Erlend Fægri e Juha Itkonen propuseram contar **times**: um time é pequena escala; de dois a nove, larga escala; dez ou mais, escala muito larga. A fronteira não é decorativa. Para eles, um encontro único de coordenação ainda serve até nove times, e deixa de servir depois disso, quando passam a ser precisos vários [@dingsoyr2014, p. 3-4]. Kim Dikert, Maria Paasivaara e Casper Lassenius, na revisão que a primeira passada cita, só aceitaram organizações com pelo menos cinquenta pessoas ou seis times. A mediana dos casos que acharam foi de 300 pessoas [@dikert2016, p. 19].

Pela primeira régua, a papelaria, com cinco times, é larga escala. Pela segunda, com quarenta pessoas, nem entraria no estudo. Vale lembrar disso quando alguém citar "as pesquisas sobre ágil em escala" para uma empresa do tamanho da sua.

::: definicao Ágil em escala, nesta aula
O conjunto de combinados com que **vários times que dependem uns dos outros** decidem o que fazer, em que ordem e como juntar o resultado, tentando manter ciclos curtos e decisão perto de quem faz o trabalho.

Onde os times não dependem uns dos outros, não há escala a tratar. Há vários times pequenos.
:::

A segunda frase da definição tira da conversa uma parte dos pedidos. Quarenta pessoas em cinco times independentes são cinco problemas de um time só.

## O problema é mais velho que o ágil e tem um nome: dependência
Em 1994, Thomas Malone e Kevin Crowston reuniram o que computação, economia, teoria das organizações e outras áreas diziam sobre trabalhar em conjunto. A síntese deles cabe em uma linha: coordenar é **administrar dependências entre atividades** [@malone1994]. A frase muda a primeira pergunta de uma reunião. Em vez de "que método vamos usar?", ela obriga a perguntar "**que dependência estamos administrando?**".

E dependências não são todas iguais. A distinção mais usada é de James Thompson, de 1967. Nancy Staudenmayer a expõe em uma tese de doutorado do MIT sobre grandes projetos de software, que é onde a lemos [@staudenmayer1997, p. 33].

Na dependência **reunida**, as partes não se tocam. Cada uma sustenta o todo, e todas perdem se uma falhar. É o caso das barracas da festa: dividem o terreno e o caixa. Na dependência **em sequência**, o que uma produz é a matéria-prima da outra, em uma ordem conhecida. É a contagem do Estoque chegando ao Balcão. Na dependência **recíproca**, cada uma altera a outra enquanto trabalha. É a quadrilha.

Thompson ligou cada tipo a um modo de coordenar. Para a reunida, regras comuns. Para a sequência, um plano com datas. Para a recíproca, ajuste mútuo, com troca de informação durante o trabalho [@staudenmayer1997, p. 39].

```svg alt="Três pares de times A e B: no primeiro, ligados só por baixo; no segundo, uma seta de A para B; no terceiro, setas nos dois sentidos" legenda="De cima para baixo, a ligação aperta e o jeito de coordenar fica mais caro. A cor não indica qualidade: cada linha tem o remédio que lhe serve."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="16" y="20" width="50" height="44" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5" /><rect x="116" y="20" width="50" height="44" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5" /><text x="41" y="48" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">A</text><text x="141" y="48" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">B</text><text x="184" y="36" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Reunida</text><text x="184" y="58" font-size="15" text-anchor="start" fill="#e6edf3">só dividem o caixa</text><text x="184" y="79" font-size="15" text-anchor="start" fill="#a9b7c6">regra comum</text><rect x="16" y="118" width="50" height="44" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2.5" /><rect x="116" y="118" width="50" height="44" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2.5" /><text x="41" y="146" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">A</text><text x="141" y="146" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">B</text><text x="184" y="134" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Em sequência</text><text x="184" y="156" font-size="15" text-anchor="start" fill="#e6edf3">B usa o que A fez</text><text x="184" y="177" font-size="15" text-anchor="start" fill="#a9b7c6">plano com datas</text><rect x="16" y="216" width="50" height="44" rx="7" fill="#17202c" stroke="#f472b6" stroke-width="2.5" /><rect x="116" y="216" width="50" height="44" rx="7" fill="#17202c" stroke="#f472b6" stroke-width="2.5" /><text x="41" y="244" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">A</text><text x="141" y="244" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">B</text><text x="184" y="232" font-size="16" text-anchor="start" fill="#f472b6" font-weight="700">Recíproca</text><text x="184" y="254" font-size="15" text-anchor="start" fill="#e6edf3">um muda o outro</text><text x="184" y="275" font-size="15" text-anchor="start" fill="#a9b7c6">ajuste e conversa</text><path d="M41 64V76H141V64" fill="none" stroke="#34d399" stroke-width="2.5" /><path d="M66 140H106" fill="none" stroke="#facc15" stroke-width="2.5" /><path d="M114 140l-11 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M66 140H112"/></circle><path d="M66 230H106" fill="none" stroke="#f472b6" stroke-width="2.5" /><path d="M114 230l-11 -6v12z" fill="#f472b6"/><path d="M116 247H76" fill="none" stroke="#f472b6" stroke-width="2.5" /><path d="M68 247l11 -6v12z" fill="#f472b6"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M66 230H112V247H70"/></circle></svg>
```

A consequência prática raramente aparece em uma apresentação de vendas. Uma reunião semanal para uma dependência **reunida** é desperdício: uma regra escrita resolveria. Um plano trimestral para uma dependência **recíproca** falha por outro motivo: na segunda semana, os dois lados já mudaram.

Aplique à folha da papelaria. Treinos espera de Folha uma lista: sequência simples, e um dia fixo de envio atende. Entrega e Estoque separam os pedidos da escola: sequência que se repete, e uma lista única de prioridades atende. O horário de retirada entre Entrega e Balcão pode ser recíproco, porque o Balcão muda o horário por causa da Entrega, e a Entrega muda a rota por causa do Balcão. Só este último caso pede conversa durante o trabalho.

Staudenmayer registra a crítica. O esquema de Thompson é teórico, sem dado que o sustente no livro, e outros autores mostraram que tarefas que nunca se tocam também podem depender muito umas das outras [@staudenmayer1997, p. 34]. Três equipes que disputam a mesma pessoa especialista não trocam nada entre si, e uma trava a outra.

## Crescer empurra para a regra, e a incerteza empurra para a conversa
Em 1976, Andrew Van de Ven e colegas estudaram o que faz uma organização mudar o jeito de coordenar. Dingsøyr e colegas usam a classificação deles, em três modos, para ler um grande programa público norueguês [@dingsoyr2018, p. 8-9].

| Modo | Como funciona | Exemplo na papelaria |
|---|---|---|
| Impessoal | Regra, plano, quadro, roteiro. Quase não exige fala | A lista única de prioridades |
| Pessoal | Uma pessoa fala com outra | Yumi liga para Folha |
| Em grupo | Reunião marcada ou improvisada | A conversa quinzenal |

Três forças mexem nessa mistura. Mais **incerteza** sobre a tarefa troca a regra pela conversa. Mais **dependência** entre as pessoas aumenta o contato pessoal. Mais **gente** aumenta o uso da regra e da hierarquia [@dingsoyr2018, p. 9-10].

Repare no nó que isso cria para quem cresce em um trabalho incerto. O tamanho pede regra. A incerteza pede conversa. As duas forças puxam ao mesmo tempo para lados opostos, e nenhum método desfaz esse puxão. O que cada um faz é escolher onde ceder.

Knut Rolland e colegas chegaram a algo parecido depois de acompanhar por anos um projeto grande. Eles recusam três ideias comuns na área: a de que ágil e plano se excluem, a de que times autônomos e hierarquia se excluem, e a de que escalar é somar times pequenos. A proposta deles é que plano e agilidade **se tornam possíveis um ao outro** em grande escala [@rolland2023].

## A economia perguntou até onde vale dividir
Por que não pôr um time em cada pedacinho do produto e ganhar com a especialização? Gary Becker e Kevin Murphy responderam em 1992, para a economia inteira. Dividir o trabalho aumenta a produção, porque quem se concentra em menos coisas aprende mais sobre elas. A explicação clássica dizia que o limite dessa divisão era o tamanho do mercado. Eles defendem que o limite costuma ser outro: o **custo de coordenar** gente especializada em tarefas que se completam, junto com a quantidade de conhecimento disponível [@becker1992].

A frase vale para a papelaria. Separar Balcão, Entrega e Estoque trouxe ganho, pois cada um ficou bom no que faz. As seis esperas são a outra coluna da mesma conta. Quando ela pesa demais, há duas saídas: baratear a coordenação ou **voltar atrás em parte da divisão**. A segunda quase nunca entra na reunião, porque juntar dois times parece um retrocesso. Pela teoria, pode ser o ponto certo. Lemos o resumo do artigo, e a passagem para times é desta aula.

## Duas famílias discordam: administrar a dependência ou acabar com ela
Os métodos conhecidos parecem variações do mesmo tema. Lidos com a pergunta de Malone e Crowston, dividem-se em duas famílias que discordam de verdade.

**A primeira aceita a dependência e a administra bem.** O SAFe é o representante mais conhecido. Ele reúne de 50 a 125 pessoas em um grupo estável, que chama de trem, e põe todos para planejar juntos, por cerca de dois dias, o que será feito nas 8 a 12 semanas seguintes [@putta2022tese, p. 19]. Entre os ganhos que a [página oficial do planejamento](https://framework.scaledagile.com/pi-planning) promete está justamente identificar dependências entre times.

**A segunda trata a dependência como defeito de desenho e tenta removê-la.** O LeSS diz que quer Scrum com vários times, e não vários Scrums: uma lista, uma pessoa responsável pelo produto, uma sprint, quer sejam 3 ou 33 times [@lessprincipios]. Os times são completos, sem especialistas isolados, para que cada um entregue algo inteiro [@lessframework]. O texto que tornou o Spotify famoso segue a mesma direção: reduzir ao máximo o que trava um time por causa do outro [@kniberg2012, p. 6].

| | Administrar | Remover |
|---|---|---|
| Pergunta de partida | Como enxergar e sincronizar as ligações? | Por que esta ligação existe? |
| Aposta | Um calendário comum | Times que entregam sozinhos |
| Custo principal | Tempo de muita gente, para sempre | Mudar times, sistemas e carreiras, uma vez |
| Quando falha | A ligação some do quadro e reaparece no trabalho | Ninguém consegue aprender tudo o que o produto exige |
| Quem sente primeiro | Quem fica dois dias na sala | Quem perde o time ou a especialidade |

A tese de Staudenmayer dá apoio à segunda família, com uma ressalva. Ela estudou seis projetos na Microsoft e na Lucent. Os de melhor desempenho trataram o padrão das dependências como algo que se **desenha**, com decisões no começo para tornar a coordenação mais leve. Os que só reagiram a cada dependência conforme ela aparecia atrasaram [@staudenmayer1997, p. 3, 202]. A ressalva: a liberdade para redesenhar tem limite, porque decisões técnicas e organizacionais antigas amarram as tarefas umas às outras [@staudenmayer1997, p. 3]. São seis projetos de duas empresas muito fortes nos seus mercados, nos anos 1990.

A papelaria escolheu um pouco de cada. A lista única administra. A conversa sobre por que o Estoque recebia três ordens remove.

## Pelo menos vinte e dois métodos, e um nasceu no Brasil
Ömer Uludağ e colegas listaram 22 métodos de escala publicados de 1997 a 2018 [@uludag2021, p. 127]. A maioria veio depois de 2011, criada por autores de métodos ágeis e por consultores que atendiam empresas grandes [@uludag2021, p. 130, 134].

Um deles é brasileiro. O **Mega Framework** foi criado em 2011 no Universo Online, o UOL, por Rafael Maranzato, Marden Neubert e Paula Herculano. Os autores contaram à pesquisa que a primeira versão derivava do Scrum of Scrums, em que representantes de cada time se encontram, e que a segunda recebeu ideias do Spotify [@uludag2021, p. 127, 130]. É um bom antídoto contra a impressão de que só se pode escolher entre marcas estrangeiras: uma empresa daqui olhou para o próprio problema e montou a sua resposta.

O mesmo estudo perguntou a quem criou 15 desses métodos por que o fez. As respostas mais comuns falam de adaptar a organização e de melhorar a colaboração, a coordenação e a sincronia entre times [@uludag2021, p. 130]. Produtividade, que costuma ser o argumento de quem compra, não foi citada por nenhum dos autores entre os benefícios [@uludag2021, p. 134]. Guarde esse detalhe para quando ouvir a promessa.

## Quatro vizinhos que resolvem outra coisa
**Portfólio** decide em que produtos pôr dinheiro. Pode haver portfólio bem cuidado sem nenhum time coordenado, e o contrário.

**Desenho dos times** decide quem fica com quê. É anterior à escala, e muitas vezes a dispensa. Está em [aula:topologies], e a relação entre o desenho dos times e o do sistema, em [aula:conway].

**Papéis** decidem quem responde por cada escolha, assunto de [aula:papeis]. Um método de escala acrescenta papéis; não diz se os antigos estavam claros.

**Arquitetura** decide quais ligações existem no sistema. Boa parte das esperas entre times é uma ligação entre sistemas que alguém criou anos atrás. [aula:arqagil] e [aula:emergente] cuidam dessa parte.

Quando a causa da espera mora em um desses quatro, um método de escala a organiza sem tocar nela.

# imagine
## A festa acerta no ensaio e esconde o dono do terreno
**Onde acerta.** A barraca e a quadrilha têm necessidades opostas, e as duas estão certas. Ninguém chamaria a barraca de milho de "resistente" por não ir ao ensaio.

**Onde engana.** Na festa, dá para ver de longe quem dança junto. Em uma empresa, a dependência costuma aparecer no dia em que alguém para. A barraca de pastel descobre que divide a tomada com o som da quadrilha quando a luz cai. Por isso a folha de esperas vem antes do método: ela mostra quem está dançando sem saber.

**O que esconde.** Quem organiza a festa também tem interesses. Um ensaio geral com todo mundo é uma cena bonita, e mostra poder. A reunião das barracas às seis da manhã, para dividir a tomada, ninguém fotografa. Se a sua empresa escolhe sempre a versão que rende foto, pergunte para quem é a festa.

# preveja
## Prevemos pelo tamanho, e o tamanho prevê pouco
"Somos cinco times, precisamos escalar." A frase parece razoável porque o tamanho se vê, e a espera não.

No maior estudo que encontramos, com 4.013 times, o tamanho da organização quase não ajudou a prever a eficácia do time nem os processos que a sustentam: onde houve diferença, os próprios autores a classificam como nenhuma, na prática [@verwijs2024, p. 15-17]. Já a **quantidade de dependências** pesou em outro estudo. Elvan Kula e colegas analisaram dados de 185 times do banco ING. Número de dependências, tamanho do projeto, histórico de entregas e familiaridade do time ajudaram a explicar boa parte dos desvios de prazo [@kula2022]. Lemos o resumo desse trabalho.

Um cuidado para não trocar um engano por outro: o tamanho **do projeto** apareceu no segundo estudo, e o tamanho **da empresa** não pesou no primeiro. São medidas diferentes.

## Chamamos de lento quem recebe três ordens
A sala da papelaria olhou para o Estoque e viu lentidão. Ubiratan mostrou três listas. O engano tem uma forma conhecida: atribuímos à pessoa o que vem da situação dela.

Lisa Crofoot encontrou a mesma cena em outra escala. No mestrado dela no MIT, que entrevistou seis organizações, um programa do governo americano com dez times tinha cinco pessoas donas de produto, cada uma alinhada a um cliente. Os times recebiam trabalho de várias delas. A pessoa que dirigia o programa disse que, na prática, os times respondiam a vários chefes, com interesses que nem sempre combinavam [@crofoot2020, p. 24, 26]. O programa já usava SAFe, com planejamento conjunto e quadro de dependências. O método estava instalado, e o problema de Ubiratan continuava lá.

O teste cabe em uma pergunta: "**quem decide a ordem do que chega até você?**". Se a resposta tiver mais de um nome, a espera tem uma causa que mais reuniões não alcançam.

## Esperamos do método um ganho que quem usa não relata
Abheeshta Putta e colegas perguntaram a 100 pessoas que usavam SAFe o que havia melhorado.

| Benefício | Concordam que melhorou |
|---|---|
| Colaboração entre times | 71% |
| Administração das dependências | 68% |
| Transparência | 66% |
| Chegar mais rápido ao mercado | 50% |
| Qualidade do software | o de menor concordância entre os onze |

Os quatro percentuais e a posição da qualidade estão em [@putta2021, p. 180-181]. A lista combina com a teoria: um método de coordenação melhora a coordenação. E contraria o anúncio, pois o site do SAFe falava, na época, em ganho de 50% na qualidade [@putta2021, p. 180].

Antes de usar a tabela, veja quem respondeu. Mais da metade, 57%, tinha papel ligado ao processo, como treinar times no método. Outros 26% eram da gestão. Quem desenvolve somava 8% [@putta2021, p. 177-178]. É como perguntar a quem organiza a festa se a festa foi boa.

## "Coordenar mais nunca faz mal" foi testado, e faz
A intuição diz que, na dúvida, mais contato entre times ajuda. Robert Davison e colegas puseram isso à prova com 233 grupos, cada um formado por três times especializados de seis pessoas, em um exercício com cara de laboratório e de campo ao mesmo tempo.

O contato direto entre membros de times diferentes, espalhado por todos, pôde **piorar** o resultado. A coordenação feita por pessoas de ligação e pela liderança ajudou, com uma condição: só quando se concentrou em torno do time mais crítico para a situação [@davison2012].

Thomas de Vries e colegas acrescentam a outra metade, com 236 grupos de 14 pessoas em simulação. Gente que conhece várias funções facilita o contato entre times, e também se distrai do trabalho especializado. O ganho apareceu sem o prejuízo quando havia coordenação entre um time encarregado de integrar o todo e os times especializados [@devries2016].

São exercícios, com equipes montadas para o estudo, e lemos os resumos. A leitura para a papelaria é desta aula: concentre a coordenação em volta do Estoque, com poucas pessoas de ligação, em vez de aproximar todo mundo de todo mundo.

# rodar
## Quanto o remédio precisa acertar para se pagar
O desafio da primeira passada comparou custos: 80 dias de trabalho para planejar todos juntos, 1,9 dia para o encontro curto. Falta a outra metade da decisão. Um remédio caro pode valer se resolver quase tudo, e um barato pode ser desperdício se não mudar nada.

A pergunta útil é: **que parte das esperas este remédio precisa eliminar para empatar?** Chame de $E$ o que as esperas custaram, em dias de trabalho, e de $C$ o que o remédio custa no mesmo período. Ele elimina uma fração $e$ das esperas. Compensa quando $e\,E > C$, isto é, quando

$$ e > \frac{C}{E}. $$

Chame essa fração de **eficácia de empate**. No trimestre da papelaria, as quatro esperas da loja custaram 72 dias. Se as outras duas tiverem custado o mesmo por espera, 18 dias cada, o total das seis é 108.

| Remédio | Custo | Esperas que ele alcança | Precisa eliminar |
|---|---|---|---|
| Encontro curto, um representante por time da loja | 1,9 dia | 72 | 2,6% |
| Dois dias de planejamento, só com a loja (24 pessoas) | 48 dias | 72 | 67% |
| Dois dias de planejamento, com as 40 pessoas | 80 dias | 108 | 74% |

A tabela supõe oito pessoas por time. Leia a última coluna como uma aposta. O encontro curto se paga se evitar uma parte mínima do problema: perto de uma hora em cada quarenta horas de espera. O planejamento com todos precisa eliminar três quartos de **todas** as esperas. Pode acontecer. Quem o propõe deveria dizer por que acredita nisso.

A conta também mostra o que falta nela. O planejamento conjunto traz ganhos que não são esperas evitadas: conhecer gente, ouvir a mesma direção, recusar trabalho que não cabe. Se a diretoria valoriza isso em 30 dias por trimestre, a eficácia de empate cai de 74% para $(80-30)/108 \approx 46\%$. O número 30 é um palpite, e agora está à vista, onde alguém pode contestá-lo.

::: limite O que esta conta não vê
Ela trata toda espera como igual. Uma espera que atrasa o material escolar de uma cidade não vale o mesmo que uma que adia um curso. Também supõe que as pessoas ficaram paradas de verdade. Quem espera costuma puxar outra tarefa, e o custo real pode ser menor, ou pode aparecer como trabalho pela metade em todo lugar. Os números são inventados.
:::

## Quando vale juntar dois grupos na mesma sala
Reuniões grandes encarecem de um jeito que engana. Quando entra mais gente, há mais pessoas ouvindo **e** mais assuntos para ouvir. Se cada pessoa traz uma quantidade parecida de assunto, a duração cresce com o tamanho $n$ do grupo, e o custo, que é duração vezes pessoas, cresce com $n^2$:

$$ C(n) = a\,n^2. $$

A constante $a$ sai de um caso conhecido. Se 40 pessoas gastam 2 dias, são 80 dias de trabalho, e $a = 80/1600 = 0{,}05$. Com essa constante, a loja sozinha, com 24 pessoas, gastaria 28,8 dias, e o sistema de pessoas, com 16, gastaria 12,8. Somados, 41,6: pouco mais da metade dos 80. A sala menor custa menos duas vezes, porque tem menos gente e também termina antes: 1,2 dia para a loja, e não 2.

::: teorema O preço de juntar
Com custo $C(n) = a\,n^2$, juntar dois grupos de $n_1$ e $n_2$ pessoas acrescenta $2a\,n_1 n_2$ ao custo de coordenar cada um em separado. Se as esperas **entre** os dois grupos custam $W$ por período e a reunião conjunta elimina delas uma fração $e$, juntar só compensa quando
$$ e\,W > 2a\,n_1 n_2. $$
:::

::: demonstracao
O custo dos grupos juntos é $a(n_1+n_2)^2 = a n_1^2 + a n_2^2 + 2a n_1 n_2$. O custo separado é $a n_1^2 + a n_2^2$. A diferença é $2a n_1 n_2$. As esperas de dentro de cada grupo são tratadas nos dois arranjos, e por isso não entram na comparação. O que a sala comum traz de novo é tratar as esperas entre os grupos, o que vale $e\,W$. Juntar compensa quando o ganho novo passa do custo novo.
:::

```svg alt="Quadrado de lado 40 dividido em quatro partes: loja, 24 por 24; sistema de pessoas, 16 por 16; e dois retângulos tracejados de 24 por 16" legenda="O lado é o número de pessoas e a área é o preço da reunião. Juntar os grupos cria os dois retângulos vermelhos: é isso que a espera entre eles precisa pagar."
<svg viewBox="0 0 400 308" font-family="system-ui"><rect width="400" height="308" fill="#0f1419"/><rect x="20" y="40" width="129.6" height="129.6" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><rect x="149.6" y="169.6" width="86.4" height="86.4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><rect x="149.6" y="40.0" width="86.4" height="129.6" fill="#3a1a20" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><rect x="20.0" y="169.6" width="129.6" height="86.4" fill="#3a1a20" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="84.80000000000001" y="98.80000000000001" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">Loja</text><text x="84.80000000000001" y="121.80000000000001" font-size="15" text-anchor="middle" fill="#e6edf3">24 pessoas</text><text x="192.8" y="208.8" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">Pessoas</text><text x="192.8" y="229.8" font-size="15" text-anchor="middle" fill="#e6edf3">16</text><text x="192.8" y="109.80000000000001" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">19,2</text><text x="84.80000000000001" y="217.8" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">19,2</text><text x="20" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">dias de trabalho = área</text><text x="250" y="64" font-size="15" text-anchor="start" fill="#e6edf3">separados</text><text x="250" y="86" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">28,8 + 12,8 = 41,6</text><text x="250" y="122" font-size="15" text-anchor="start" fill="#e6edf3">o que juntar soma</text><text x="250" y="144" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">19,2 + 19,2 = 38,4</text><text x="250" y="180" font-size="15" text-anchor="start" fill="#e6edf3">todos juntos</text><text x="250" y="202" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">80</text></svg>
```

Aplique à papelaria. Entre loja e sistema de pessoas, o preço de juntar é $2 \times 0{,}05 \times 24 \times 16 = 38{,}4$ dias. A única espera que cruza os dois produtos, a das horas extras, custou 18. Mesmo que a sala comum acabasse com ela por completo, faltariam 20,4 dias. Seriam precisas três esperas desse tamanho, todas eliminadas, para passar do empate.

Entre Balcão e Estoque, com oito pessoas cada, o preço é $2 \times 0{,}05 \times 8 \times 8 = 6{,}4$ dias, e as duas esperas entre eles custaram 36. Eliminar 18% delas já empata. **A fronteira da coordenação sai das esperas, e não do organograma nem da quantidade de times.**

O conserto da primeira passada usava um limite combinado de três esperas. Este modelo chega ao mesmo número entre os dois produtos, e isso é coincidência dos dados inventados. O que se transfere é a forma da pergunta: o limite depende de quanta gente vai ouvir o que não lhe diz respeito.

::: limite Onde o quadrado exagera
Uma reunião bem conduzida não dá tempo igual a cada pessoa. O planejamento do SAFe, por exemplo, alterna momentos com todos e momentos por time, e o custo cresce menos que o quadrado. O modelo vale como teto. Se o ganho não paga nem uma conta mais branda, com metade do valor, a decisão fica bem mais firme: aqui, 18 ainda perderia de 19,2, por pouco.
:::

## O próximo trimestre pode mentir para Helena
Helena pôs uma condição: ver o número de novo no fim do trimestre. É um ótimo hábito, com uma armadilha dentro.

Suponha que nada mude de verdade, e que as esperas continuem surgindo no mesmo ritmo, seis por trimestre em média, sem combinar entre si. O número de cada trimestre vai variar mesmo assim. Um modelo comum para contagens desse tipo é o de Poisson, em que a chance de contar $k$ quando a média é $m$ vale $e^{-m} m^k / k!$.

```svg alt="Barras da chance de cada número de esperas, de 0 a 12, quando a média é 6; as barras de 0 a 3 estão em amarelo" legenda="Cada barra é a chance de um trimestre terminar com aquele número de esperas, se o ritmo continuar o mesmo. As amarelas somam 15%."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><path d="M24 202H388" fill="none" stroke="#64748b" stroke-width="2.5" /><rect x="30.0" y="199.9" width="20" height="2.1" rx="3" fill="#facc15"/><text x="40.0" y="220" font-size="15" text-anchor="middle" fill="#facc15">0</text><rect x="57.5" y="189.2" width="20" height="12.8" rx="3" fill="#facc15"/><text x="67.5" y="220" font-size="15" text-anchor="middle" fill="#facc15">1</text><rect x="85.0" y="163.6" width="20" height="38.4" rx="3" fill="#facc15"/><text x="95.0" y="220" font-size="15" text-anchor="middle" fill="#facc15">2</text><rect x="112.5" y="125.3" width="20" height="76.7" rx="3" fill="#facc15"/><text x="122.5" y="220" font-size="15" text-anchor="middle" fill="#facc15">3</text><rect x="140.0" y="86.9" width="20" height="115.1" rx="3" fill="#6aaeff"/><text x="150.0" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><rect x="167.5" y="63.9" width="20" height="138.1" rx="3" fill="#6aaeff"/><text x="177.5" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><rect x="195.0" y="63.9" width="20" height="138.1" rx="3" fill="#6aaeff"/><text x="205.0" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><rect x="222.5" y="83.6" width="20" height="118.4" rx="3" fill="#6aaeff"/><text x="232.5" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><rect x="250.0" y="113.2" width="20" height="88.8" rx="3" fill="#6aaeff"/><text x="260.0" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><rect x="277.5" y="142.8" width="20" height="59.2" rx="3" fill="#6aaeff"/><text x="287.5" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><rect x="305.0" y="166.5" width="20" height="35.5" rx="3" fill="#6aaeff"/><text x="315.0" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><rect x="332.5" y="182.6" width="20" height="19.4" rx="3" fill="#6aaeff"/><text x="342.5" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">11</text><rect x="360.0" y="192.3" width="20" height="9.7" rx="3" fill="#6aaeff"/><text x="370.0" y="220" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="24" y="30" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">15% de chance: 3 ou menos</text><text x="24" y="51" font-size="15" text-anchor="start" fill="#e6edf3">sem que nada tenha mudado</text><text x="388" y="242" font-size="15" text-anchor="end" fill="#a9b7c6">esperas no trimestre</text><text x="388" y="54" font-size="15" text-anchor="end" fill="#a9b7c6">média: 6</text></svg>
```

A chance de o próximo trimestre mostrar três esperas ou menos, **sem nenhuma melhora**, é de 15%. Uma queda pela metade, comemorada com bolo, aconteceria por acaso em cerca de um trimestre a cada sete.

E a situação real é pior que o modelo, porque a média de seis também não é conhecida: ela veio de um único trimestre. Quando se comparam duas contagens, a pergunta passa a ser como o total se dividiu entre os dois períodos.

| Antes | Depois | Chance de cair tanto assim, ou mais, por acaso |
|---|---|---|
| 6 | 3 | 25% |
| 4 | 1 | 19% |
| 4 | 0 | 6% |
| 6 | 1 | 6% |
| 24 | 12 | 3% |

Nem zerar as quatro esperas da loja daria uma prova forte. A mesma queda pela metade, com quatro vezes mais dados, já convence bem mais. A coluna da direita supõe ritmo igual nos dois períodos e divide o total ao meio, como em lançamentos de moeda.

Há ainda um segundo engano, que anda junto. Ninguém mede esperas em um trimestre tranquilo. Mede-se quando a dor está alta. Depois de um pico, o normal é descer, com ou sem método. Quem trouxe o remédio no pico leva o crédito da descida.

## O que medir, então
Quatro ajustes deixam a medida de Helena mais difícil de enganar, sem precisar de uma estatística por trimestre.

1. **Anote dias, e não só ocorrências.** "Balcão parou três dias" traz mais informação que "Balcão esperou".
2. **Anote o motivo em poucas palavras.** Se a lista única era o remédio, as esperas por ordem trocada deveriam sumir, e as outras não. Um remédio que melhora justamente o que prometeu convence mais que um total menor.
3. **Escreva a previsão antes.** "Esperamos no máximo uma espera por prioridade na loja. Se houver três, o remédio falhou." Combinado antes, o resultado fica difícil de reinterpretar.
4. **Use quem não mudou como espelho.** Folha e Treinos seguem como estavam. Se as esperas caírem nos dois lugares, algo de fora mexeu com todos: um trimestre fraco, um feriado longo, uma contratação.

| Data | Quem parou | Por quem | Dias × pessoas | Motivo | Tipo |
|---|---|---|---|---|---|
| 12/3 | Balcão | Estoque | 3 × 6 | três pedidos "urgentes" no mesmo dia | sequência, ordem trocada |
| 19/3 | Entrega | Balcão | 1 × 4 | horário de retirada mudou sem aviso | recíproca |
| 2/4 | Treinos | Folha | 2 × 2 | lista dos contratados sem data combinada | sequência, sem data |

A última coluna usa os tipos de Thompson, e é ela que aponta o remédio. As linhas são fictícias.

Cuidado com o uso da folha. No dia em que o número de esperas virar nota de um time, as esperas param de ser anotadas. Combine em voz alta que a folha descreve **ligações**, e não pessoas.

# linhas
## O SAFe, lido pelo que ele pede de cada pessoa
O SAFe tem versões de vários tamanhos. A menor, chamada Essential, gira em torno do trem: um grupo estável de times, de 50 a 125 pessoas, que trabalha em períodos de 8 a 12 semanas [@putta2022tese, p. 19]. Cada período começa com um planejamento conjunto, em geral de dois dias. A [página do período de planejamento](https://framework.scaledagile.com/planning-interval) mostra um desenho típico com quatro iterações de desenvolvimento e uma reservada a inovação e planejamento. O texto apresenta isso como sugestão, e diz preferir períodos mais curtos.

O trem traz papéis que um time de Scrum não tem. A [página do trem](https://framework.scaledagile.com/agile-release-train) cita quatro: quem cuida do produto no conjunto, quem cuida da arquitetura do sistema, quem conduz o trem, e as pessoas que respondem pelo resultado do negócio.

Traduza em pedidos concretos. A quem desenvolve, o método pede dois dias por período em uma sala grande, e antes disso as tarefas detalhadas o bastante para estimar. À diretoria, pede que não mude a prioridade no meio do período. A quem conduz o trem, uma função de tempo integral. A todos, que o ritmo do time se ajuste ao do trem.

Boa parte do material fica atrás de cadastro. As três páginas citadas foram lidas no trecho aberto, em 28/12/2026. O que se afirma aqui sobre o conteúdo do método vem delas e da tese de Abheeshta Putta, defendida na Universidade Aalto.

Quem já viveu o planejamento conjunto costuma defendê-lo. No programa do governo americano que Crofoot visitou, as 83 pessoas se reuniam por dois dias, e a pessoa que o dirigia chamou isso de a melhor mudança já feita ali. Antes, cada time planejava sozinho, e as colisões apareciam na hora de juntar o trabalho [@crofoot2020, p. 25]. Na Swisscom, quem conduzia o trem disse duas coisas na mesma conversa: que o evento é bem caro e que ajuda muito, porque um barbante só vai para o quadro quando os dois lados concordam [@crofoot2020, p. 46]. Esse é o benefício mais específico que encontramos: a dependência deixa de ser suposição de um e vira acordo de dois.

## O LeSS, lido pelo que ele proíbe
O LeSS é curto porque trabalha por restrição. Até oito times, de oito pessoas cada. **Uma** lista, **uma** pessoa responsável pelo produto, **uma** definição de pronto, **uma** sprint, **um** produto pronto para entregar no fim dela. Nenhum time de especialidade única [@lessframework].

Cada "uma" retira algo que alguém tem hoje. Uma lista única tira a lista própria de cada time. Uma pessoa responsável tira o poder de três. Nenhum time de especialidade única desfaz o time de banco de dados, com a sua chefia e a sua carreira. O próprio site avisa que o LeSS exige mudança organizacional profunda e que não deve ser tratado como uma prática a mais [@lessframework].

O planejamento tem duas partes. Na primeira, gente de todos os times divide os itens com a pessoa responsável pelo produto. A segunda acontece em cada time, em paralelo. Para o resto, a coordenação recomendada começa por conversar diretamente. Existe uma reunião que o Scrum não tem: uma retrospectiva do conjunto, com a duração máxima de 45 minutos por semana de sprint, para melhorar o sistema e não um time [@lessframework].

Acima de oito times, muda o nome e a estrutura. O LeSS Huge divide a lista em áreas de requisito, cada uma com uma pessoa responsável pela área, e continua com um só produto e uma só sprint [@lesshuge].

## A parte difícil do LeSS foi testada na Ericsson, e não coube
A aposta do LeSS é o time completo, capaz de pegar qualquer item do topo da lista. Uma equipe da Ericsson tentou exatamente isso, sem usar o nome do método, e Maria Paasivaara e colegas acompanharam a mudança com 45 entrevistas [@paasivaara2018, p. 2561].

A organização cresceu de 2 para 15 times em cerca de dois anos, espalhada por cinco lugares [@paasivaara2018, p. 2564, 2567], e partia de times por componente, com tarefas que passavam de mão em mão. Trocou-os por times que juntavam as especialidades. A meta era que qualquer um fizesse qualquer funcionalidade. Ao longo do caminho, as pessoas concluíram que isso não funcionaria: cada componente exigia conhecimento fundo, e uma das pessoas donas de produto dizia que não se pode pedir a ninguém que aprenda mais de um em dois anos [@paasivaara2018, p. 2564, 2578].

A saída ficou no meio. Alguns times por **fluxo de negócio**, como cobrança ou assinaturas, cada grupo com o seu pedaço da lista [@paasivaara2018, p. 2567, 2582]. É parecido com as áreas do LeSS Huge, e apareceu antes de a organização ter o tamanho que o método prevê para elas.

A lição não é que o LeSS está errado. É que a segunda família tem um custo que só aparece quando se pergunta **quanto tempo uma pessoa leva para aprender a parte da outra**. Na papelaria, alguém do Balcão aprende a contar estoque em uma semana, e um time que faz os dois trabalhos é possível. Em uma central telefônica, pode não ser.

## O encontro de representantes falha por um motivo que se conserta
O Scrum of Scrums é a prática mais antiga da área e a mais barata: um representante por time, uma conversa curta. Paasivaara e colegas estudaram dois projetos grandes, com pelo menos vinte times cada, em 58 entrevistas. O encontro com todos os times ia mal nos dois. A plateia era ampla demais para que o assunto interessasse a todos. As pessoas não sabiam o que valia contar, e muitas acabavam não contando nada [@paasivaara2012].

Um dos projetos dividiu o encontro por funcionalidade, com três a cinco times que trabalhavam no mesmo pedaço. Aí funcionou bem, embora a coordenação do projeto inteiro continuasse difícil [@paasivaara2012]. Um dos casos reunidos por Dikert e colegas conta a mesma história: o encontro serviu para até cinco times e não aguentou a escala global [@dikert2016, p. 27].

Crofoot ouviu o contrário nas organizações que visitou: quem usava o encontro o achava útil [@crofoot2020, p. 52]. As duas coisas são compatíveis, e um detalhe da Swisscom explica. No começo, contou a pessoa que conduzia o trem, a reunião discutia dependências sem fim, toda semana. Com o tempo, a regra virou outra: traga só o que você **não consegue resolver sozinha**; se a sua dependência é uma única pessoa, vá falar com ela. A reunião com treze times passou a caber em uma hora [@crofoot2020, p. 46].

Um roteiro que junta essas lições:

1. **Convide só os times ligados entre si.** Use a folha de esperas para montar a lista.
2. **Antes de entrar, cada pessoa responde a uma pergunta:** "o que o meu time fará nas próximas duas semanas que muda o trabalho de alguém aqui?".
3. **Sem resposta, não precisa vir.** Ausência avisada é informação, e não falta de compromisso.
4. **Problema de duas pessoas sai da sala com as duas.**
5. **Três encontros seguidos sem assunto:** acabe com ele.

## O quadro com barbante mostrou uma ligação em cada sete
No planejamento do SAFe, as dependências entre times viram barbantes vermelhos em um quadro. Siddharth Bajpai acompanhou um desses planejamentos na Swisscom, em novembro de 2019, para o mestrado dele no MIT. Depois, somou as tarefas dos quadros de cada time e entrevistas, e montou uma matriz com todas as interações esperadas [@bajpai2020, p. 21-22].

O quadro mostrava 32 dependências. A matriz mostrou quase **sete vezes** mais interações [@bajpai2020, p. 26, 34]. O barbante registra o que é grande e técnico: esta entrega não termina sem aquela. O que some é o miúdo e frequente: uma validação, uma tarde de trabalho junto, uma informação que falta.

Isso explica uma queixa comum, a de que o plano parecia ótimo na sexta e desandou na quarta. O plano não estava errado. Estava **ralo**.

O segundo achado serve até a quem nunca usará SAFe. Bajpai comparou dois jeitos de prever quais times precisariam conversar em uma iteração.

| Previsão baseada em | Das interações que ocorreram, previu | Das que previu, ocorreram |
|---|---|---|
| Desenho oficial dos times e do produto | 41,9% | 16,5% |
| Interações da iteração anterior | 53,7% | 51,3% |

Os números estão em [@bajpai2020, p. 29]. O organograma chuta muito e acerta pouco. **O que aconteceu na quinzena passada prevê melhor a próxima do que o desenho oficial.** Vem de um único período, em um só programa, e o plano é que foi medido, e não o que de fato ocorreu depois. Mesmo assim, dá uma ideia barata: antes de reunir todo mundo, junte a folha de esperas do último trimestre e convide os pares que aparecem nela.

## As melhores reuniões deram lugar a conversas
O programa que Dingsøyr e colegas chamam de Omega fez um sistema para um órgão público norueguês, de 2008 a 2012. No auge, tinha 12 times de desenvolvimento e 175 pessoas, quase todas no mesmo prédio, com orçamento final perto de 140 milhões de euros. Foi escolhido por ser visto como um sucesso por quem participou [@dingsoyr2018, p. 11-12].

O estudo achou bem mais mecanismos do que os manuais sugerem: demonstração a cada três semanas para todos, encontros de representantes em cada subprojeto, rodízio de pessoas entre times, almoços com tema, quadros visíveis, guias escritos, um plano mestre [@dingsoyr2018, p. 15]. O mais interessante é o que aconteceu com eles. Várias reuniões **acabaram**. Quem participou contou que elas serviram para descobrir quem sabia o quê. Depois disso, era possível ir direto à pessoa [@dingsoyr2018, p. 20]. Os autores consideram provável que as reuniões marcadas do começo tenham sido a condição para as conversas espontâneas do fim [@dingsoyr2018, p. 21].

Isso muda o critério de sucesso de um encontro entre times. **Ele deu certo quando deixa de ser necessário.** Um calendário que só cresce é sinal de que as pessoas se encontram e não se conhecem.

Outros estudos longos confirmam que o arranjo precisa se mexer. Marthe Berntzen e colegas passaram um ano e meio em uma organização em crescimento e viram cada mudança, de um cliente novo a um time dividido, pedir mecanismos novos ou ajustes nos que existiam [@berntzen2023]. Dingsøyr e outra equipe acompanharam um programa público de dez times que trocou de método no caminho: contaram 27 mecanismos na primeira fase e 14 na segunda [@dingsoyr2022]. Dos dois, lemos os resumos.

Repare no limite do Omega. Os dados foram colhidos depois do fim, com quem ficou, em um caso escolhido por ter dado certo [@dingsoyr2018, p. 11, 22]. E o mesmo prédio ajudou de um jeito que uma equipe espalhada não copia.

## Os bombeiros crescem e encolhem no mesmo dia
Outra área resolveu um problema parecido sob pressão maior. Nos anos 1970, órgãos que combatiam incêndios florestais na Califórnia analisaram as suas grandes operações. O maior problema não era falta de recursos. Era a coordenação: rádios incompatíveis, palavras diferentes para a mesma coisa, linhas de autoridade confusas e objetivos desencontrados [@ibama2025, p. 8]. A resposta foi o Sistema de Comando de Incidentes, usado hoje também no Brasil. O Ibama publica o manual de formação.

Três regras dele conversam com esta aula.

**A estrutura segue o tamanho do problema, nos dois sentidos.** Ela se expande e se retrai conforme o incidente, e funções desnecessárias ficam vazias [@ibama2025, p. 18]. Nenhum método de escala que lemos diz com a mesma clareza **quando desmontar** o que montou.

**Cada pessoa responde a uma só** [@ibama2025, p. 75]. É o contrário das três listas do Estoque.

**Quem coordena cuida de três a sete, com cinco como ideal** [@ibama2025, p. 67]. O número lembra os três a cinco times em que o encontro de representantes funcionou.

A distância também importa. Um incêndio tem comando de cima para baixo, objetivo que ninguém discute e fim visível. Um produto tem disputa legítima sobre o que fazer e não termina. Copiar a hierarquia seria um erro. O que se transfere é a ideia de **estrutura temporária**: monte para o pico, escreva o sinal que a desmonta e desmonte.

## O Spotify avisou que era uma foto
Em 2012, Henrik Kniberg e Anders Ivarsson descreveram como cerca de trinta times do Spotify se organizavam em esquadrões, tribos, capítulos e guildas. O texto traz um aviso logo na primeira página: o relato era um retrato daquele momento, e quando alguém o lesse as coisas já teriam mudado [@kniberg2012, p. 1].

O modelo viajou mesmo assim, até para bancos e órgãos de governo [@conboy2019, p. 2]. O que raramente foi copiado é a parte que interessa a esta aula. O Spotify perguntava com frequência a cada time **de quem ele dependia e se isso o travava**. Depois, discutia como acabar com as dependências que travavam, sobretudo as que cruzavam tribos. O resultado podia ser mudar a prioridade, a organização, a arquitetura ou a técnica [@kniberg2012, p. 6]. E quase não se faziam encontros de representantes, porque a maioria dos times não precisava. Eles surgiam sob demanda, em projetos que uniam vários times por alguns meses [@kniberg2012, p. 7].

Ou seja: a folha de esperas de Inês está no texto original. Os nomes viajaram, e a pergunta ficou.

A pesquisa de Putta com 204 pessoas dá um sinal do que isso custa. A disposição de recomendar o próprio método a uma organização parecida teve média de 2,6, em uma escala de 5, entre quem usava o modelo do Spotify, contra 3,95 no SAFe e 4,21 no LeSS [@putta2022tese, p. 56]. Quase metade das respostas vinha de quem usava SAFe, os demais grupos eram menores, e a amostra foi de voluntários [@putta2022tese, p. 48].

## Uma pessoa para cada entrega que cruza
Três das seis organizações que Crofoot visitou usavam algo que ela não encontrou em nenhum dos métodos conhecidos: uma pessoa que responde por **uma entrega que atravessa times**, do começo ao fim. Ela acompanha os prazos dos dois lados, conhece a situação e intervém quando algo trava [@crofoot2020, p. 52].

A diferença para um papel de método é o alcance. Quem conduz um trem cuida de tudo o que o trem faz. Essa pessoa cuida de uma coisa só, e o papel acaba quando a entrega acaba. Para uma empresa pequena, é um remédio proporcional: a espera das horas extras, entre Folha e Balcão, precisa de um nome por três semanas, e não de um calendário para sempre.

## Cinco degraus, do mais barato ao mais caro
Crofoot agrupa o que viu em cinco funções: reduzir as dependências, identificá-las cedo, fazer aparecer as que surgem, acompanhá-las e criar entendimento comum [@crofoot2020, p. 50]. A escada abaixo é desta aula. Usa essa lista, os tipos de Thompson e a conta de empate.

```svg alt="Escada de cinco degraus, de acabar com a ligação até planejar todos juntos" legenda="Suba um degrau só quando o de baixo não resolver. O vermelho não é proibido: é o que mais custa e o último a testar."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><rect x="12" y="214" width="376" height="36" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5" /><text x="26" y="238" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">1</text><text x="50" y="238" font-size="15" text-anchor="start" fill="#e6edf3">acabar com a ligação</text><rect x="26" y="170" width="362" height="36" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2.5" /><text x="40" y="194" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">2</text><text x="64" y="194" font-size="15" text-anchor="start" fill="#e6edf3">combinar a regra e o dia da entrega</text><rect x="40" y="126" width="348" height="36" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" /><text x="54" y="150" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">3</text><text x="78" y="150" font-size="15" text-anchor="start" fill="#e6edf3">dar um dono à entrega que cruza</text><rect x="54" y="82" width="334" height="36" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2.5" /><text x="68" y="106" font-size="17" text-anchor="start" fill="#facc15" font-weight="700">4</text><text x="92" y="106" font-size="15" text-anchor="start" fill="#e6edf3">encontro curto entre representantes</text><rect x="68" y="38" width="320" height="36" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" /><text x="82" y="62" font-size="17" text-anchor="start" fill="#fb8b8b" font-weight="700">5</text><text x="106" y="62" font-size="15" text-anchor="start" fill="#e6edf3">planejar todos juntos</text><text x="388" y="24" font-size="15" text-anchor="end" fill="#a9b7c6">mais gente parada</text><text x="12" y="268" font-size="15" text-anchor="start" fill="#a9b7c6">comece por aqui</text></svg>
```

| Degrau | Serve para | Quem paga | Quando subir |
|---|---|---|---|
| 1. Acabar com a ligação | Espera que se repete pelo mesmo motivo | Quem muda o sistema ou o time, uma vez | Se remover custar mais que dois anos de espera |
| 2. Regra e dia de entrega | Dependência reunida ou sequência simples | Quase ninguém | Se a regra for quebrada por boas razões |
| 3. Dono da entrega que cruza | Uma entrega, dois ou três times | Uma pessoa, por um tempo | Se houver várias ao mesmo tempo |
| 4. Encontro de representantes | De três a oito times que se influenciam | Uma hora por time | Se os representantes não puderem decidir |
| 5. Planejar todos juntos | Muitas ligações recíprocas e um prazo comum | Todo mundo, dias por trimestre | Não há degrau acima |

O "dois anos" da primeira linha é um critério prático desta aula, para começar a conversa. Troque pelo tempo que a sua empresa costuma manter um sistema.

É comum a conversa começar pelo quinto degrau, porque é ele que vem com nome, curso e certificado. Os quatro primeiros raramente têm quem os venda. Essa observação é desta aula, e a próxima parte mostra dados que a apoiam.

# quebre
## O que o estudo dos 4.013 times diz, e o que não consegue dizer
Christiaan Verwijs e Daniel Russo compararam times que usavam SAFe, LeSS, Scrum of Scrums, método próprio, outros métodos e nenhum. É a maior comparação que encontramos. O resultado, com números, é este: saber qual método o time usa explica **1,2%** da diferença de eficácia entre os times. Quando entram a experiência do time com ágil e o tamanho da organização, o modelo passa a explicar 38,4% [@verwijs2024, p. 17]. Quase tudo isso vem da experiência.

```svg alt="Duas barras: o método de escala sozinho explica 1,2% da diferença de eficácia; com experiência e tamanho da organização, o modelo explica 38,4%" legenda="A barra inteira seria 100% da diferença de eficácia entre os times. O método ocupa um fio dela. Quase todo o resto da parte verde vem da experiência declarada."
<svg viewBox="0 0 400 196" font-family="system-ui"><rect width="400" height="196" fill="#0f1419"/><text x="16" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">quanto da diferença entre times cada modelo explica</text><text x="16" y="62" font-size="15" text-anchor="start" fill="#e6edf3">só o método de escala</text><rect x="16" y="72" width="368" height="22" rx="4" fill="#17202c" stroke="#334155"/><rect x="16" y="72" width="4.4" height="22" fill="#fb8b8b"/><text x="30" y="89" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">1,2%</text><text x="16" y="128" font-size="15" text-anchor="start" fill="#e6edf3">método, experiência e tamanho</text><rect x="16" y="138" width="368" height="22" rx="4" fill="#17202c" stroke="#334155"/><rect x="16" y="138" width="141.3" height="22" rx="4" fill="#34d399"/><text x="168" y="155" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">38,4%</text><text x="384" y="184" font-size="15" text-anchor="end" fill="#a9b7c6">4.013 times</text></svg>
```

O texto acerta ao não vender mais do que tem. As diferenças que sobraram são tão pequenas que os autores as classificam como nenhuma, inclusive a do SAFe na autonomia dos times, que foi negativa [@verwijs2024, p. 16]. A opinião de quem recebe o trabalho, ouvida em 529 times, também quase não mudou conforme o método [@verwijs2024, p. 18-21].

Agora leia pelos buracos.

**Ele não mediu coordenação.** Mediu eficácia do time, vista pelo time e por quem recebe. A promessa central de um método de escala é reduzir a espera **entre** times, e nenhuma pergunta do questionário mede isso diretamente. O estudo mostra que o método não muda a vida dentro do time. Sobre a espera entre eles, fica devendo.

**Ele não sabe quantos times cada organização tinha.** Os autores levantam a possibilidade de que um método mais completo só mostre valor quando há muitos times, e deixam isso para outra pesquisa [@verwijs2024, p. 23].

**Um dos grupos quase não existe na segunda parte.** Entre os times avaliados por quem recebe o trabalho, só sete usavam LeSS [@verwijs2024, p. 26]. Sobre a satisfação com o LeSS, esse estudo não autoriza conclusão.

**Experiência foi medida com uma pergunta**, respondida pelo próprio time [@verwijs2024, p. 11]. Quem se acha experiente tende a se achar eficaz. Parte dos 38% pode ser esse eco.

**É uma fotografia.** Não diz o que acontece com um time que troca de método.

**Há interesse declarado.** Um dos autores tem participação em uma empresa do ramo [@verwijs2024, p. 29]. Isso não invalida o trabalho, cujos dados são públicos. É informação que se dá junto.

A versão aberta que lemos ainda traz três totais diferentes de participantes: 15.078, 12.534 e 11.376, conforme a página [@verwijs2024, p. 14, 20, 28]. O número de times é sempre o mesmo. Citamos os times.

::: limite Então o método não importa?
Não é o que o estudo mostra. Ele mostra que a **escolha entre eles**, na média, não separa times bons de times ruins. Um método pode ajudar muito uma empresa e atrapalhar outra, e a média das duas dar zero. O próprio conselho dos autores é escolher pelo encaixe com a experiência, a cultura e a gestão de cada lugar [@verwijs2024, p. 24]. A folha de esperas é um jeito de medir esse encaixe antes de pagar por ele.
:::

## Popularidade aparece como motivo, e com esse nome
Se os métodos dão resultado parecido, o que decide a escolha? Putta perguntou. O SAFe se destacou dos demais por três motivos: ser muito adotado, ter bastante treinamento e apoio, e ser bem documentado [@putta2022tese, p. 48]. No caso que ela estudou a fundo, em uma organização financeira, cinco das pessoas entrevistadas não souberam dizer por que a empresa adotou o método. Outras três citaram a popularidade entre instituições financeiras [@putta2022tese, p. 58].

Kieran Conboy e Noel Carroll viram o mesmo em 13 transformações acompanhadas ao longo de 15 anos. A escolha muitas vezes vinha de uma ou duas pessoas que leram um livro ou foram a uma palestra, e às vezes ninguém conseguia mais dizer de onde veio. Uma pessoa resumiu o arrependimento: a empresa imitou o Spotify, e não era uma empresa de música [@conboy2019, p. 4].

A teoria para isso é de 1996. Eric Abrahamson chamou de **moda de gestão** a crença coletiva e passageira de que certa técnica está na frente do progresso. Ela é disseminada por consultorias, gurus, imprensa de negócios e escolas. O ponto mais fino do argumento é que ninguém engana gestores ingênuos. Quem lança modas compete para **perceber** o que os gestores já começam a desejar e devolver esse desejo com boa retórica, antes dos concorrentes [@abrahamson1996].

Isso explica Helena sem diminuí-la. Ela tinha um problema real e viu uma empresa admirada fazendo algo grandioso. O nome do método deu forma a uma vontade que já existia. E popularidade tem utilidade de verdade: fica mais rápido contratar quem já conhece os papéis, e há material pronto. Um banco com mais de 12 mil pessoas, estudado por pesquisadores da Suécia, escolheu o SAFe em parte por isso, e em parte porque teria mais chance de ser aceito por quem decide [@tengstrand2021, p. 6]. São motivos legítimos. Só não são evidência de que o método reduz espera.

A pergunta que separa os dois casos: "**se este método tivesse outro nome e nenhum cliente famoso, ainda o escolheríamos para as nossas esperas?**"

## Um banco brasileiro, visto por dentro
Leonardo Feitosa e Wagner Ferreira acompanharam em 2020 um projeto de internet banking em uma das maiores instituições financeiras do país. Eram 98 profissionais em quatro trens, em uma versão própria do SAFe, com mais de 250 mil horas somadas [@feitosa2021, p. 206, 210].

As entregas cresceram: de 46 funcionalidades no primeiro trimestre para 146 no terceiro, enquanto os times passavam de 20 para 29 [@feitosa2021, p. 206, 210]. O estudo não compara com um projeto sem SAFe, então o crescimento não prova nada sobre o método.

O que ele documenta melhor são os atritos.

**O imprevisto que vem de fora.** A maior dificuldade foi o trabalho pedido por reguladores no meio do período, com prazo e multa. Ele desfazia o plano conjunto. O tempo de entrega passava muitas vezes de 100 dias [@feitosa2021, p. 212, 214]. Um plano de trimestre em um setor em que a norma chega sem avisar precisa de folga reservada, e não de mais detalhe.

**A presença que não é presença.** Os autores registraram quem entrava na reunião e ficava "em espera", em outra chamada ao mesmo tempo.

```svg alt="Barras de presença e de ociosidade: reunião diária 77% e 5%; planejamento da sprint 89% e 8%; planejamento do trem 92% e 18%" legenda="Compare as barras amarelas. A reunião maior foi a de maior presença e também a que mais teve gente ligada em outra chamada ao mesmo tempo."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="16" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">um projeto, uma instituição financeira</text><text x="16" y="52" font-size="15" text-anchor="start" fill="#e6edf3">Reunião diária</text><rect x="16" y="58" width="200.2" height="14" rx="3" fill="#6aaeff"/><text x="224.2" y="71" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">77%</text><rect x="16" y="76" width="13.0" height="14" rx="3" fill="#facc15"/><text x="37.0" y="89" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">5%</text><text x="16" y="116" font-size="15" text-anchor="start" fill="#e6edf3">Planejamento da sprint</text><rect x="16" y="122" width="231.4" height="14" rx="3" fill="#6aaeff"/><text x="255.4" y="135" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">89%</text><rect x="16" y="140" width="20.8" height="14" rx="3" fill="#facc15"/><text x="44.8" y="153" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">8%</text><text x="16" y="180" font-size="15" text-anchor="start" fill="#e6edf3">Planejamento do trem inteiro</text><rect x="16" y="186" width="239.2" height="14" rx="3" fill="#6aaeff"/><text x="263.2" y="199" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">92%</text><rect x="16" y="204" width="46.8" height="14" rx="3" fill="#facc15"/><text x="70.8" y="217" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">18%</text><rect x="16" y="238" width="16" height="12" rx="3" fill="#6aaeff"/><text x="38" y="249" font-size="15" text-anchor="start" fill="#a9b7c6">presentes</text><rect x="150" y="238" width="16" height="12" rx="3" fill="#facc15"/><text x="172" y="249" font-size="15" text-anchor="start" fill="#a9b7c6">em outra chamada</text></svg>
```

A reunião com mais gente presente foi também a que teve mais gente ausente de corpo presente: 18% [@feitosa2021, p. 213]. Era o começo da pandemia, com todos em casa. O dado dá um jeito barato de saber se uma reunião grande interessa a quem está nela.

**Nome novo, cargo velho.** Papéis mudaram de nome. O papel equivalente ao de Scrum Master passou a cuidar de vários times, acompanhar indicadores e apoiar a prioridade, sem que o acúmulo aparecesse no salário. A recompensa continuou individual, e os autores ligam isso à rotatividade alta [@feitosa2021, p. 213-215].

**Terceirizados do lado de fora.** Um terço das pessoas do projeto, 33 de 98, era de consultorias. O treinamento ficava em uma ferramenta que elas não podiam abrir [@feitosa2021, p. 211, 214]. A organização corrigiu depois, em parte. No Brasil, a lei trata do assunto. Quando o serviço é feito nas dependências de quem contrata, os empregados da prestadora têm direito às mesmas condições em uma lista de itens. Um deles é treinamento adequado, fornecido pela empresa contratada, quando a atividade exigir [@lei13467, art. 2º, que incluiu o art. 4º-C na Lei 6.019]. Deixar um terço das pessoas sem o treinamento do método é um problema de coordenação e pode ser também um problema de contrato. A leitura do seu caso cabe a quem tem essa habilitação.

Os autores eram consultores do próprio projeto. Eles dizem isso com clareza [@feitosa2021, p. 204]. O papel deu acesso ao que ninguém de fora veria, e também proximidade demais com o resultado.

Há relatos brasileiros mais favoráveis. Alexandre Hernandes e Claudio Larieira concluem, em uma grande seguradora, que a governança de tecnologia combinada ao SAFe ajudou a organização a ficar mais ágil. Ouviram quatro pessoas em cargos de direção ou de condução da própria mudança [@hernandes2025, p. 6-7]. É o mesmo cuidado da tabela de Putta: quem conduz conta uma parte da história. Juliano de Morais comparou três carteiras digitais em uma empresa estatal de energia. O retorno acompanhou menos o **número** de práticas adotadas e mais a maturidade das que importavam para aquele caso [@morais2026]. Deste, lemos o resumo. Os dois são casos únicos. Juntos com Feitosa e Ferreira, sugerem uma pergunta melhor que "funciona no Brasil?": em que parte do trabalho, e com qual das práticas?

Greice Roman já alertava para isso em 2016. No mestrado na PUC do Rio Grande do Sul, ela comparou dois times de duas organizações grandes. Um tinha pouca agilidade, o outro tinha mais da metade das características que ela procurava. A conclusão dela é que times em larga escala não podem ser generalizados [@roman2016, p. 112].

## Liberdade total também falhou
Seria cômodo concluir que o melhor é não ter método. A organização da Ericsson testou essa saída. Para respeitar os times, deixou cada um escolher como trabalhar, sem uma base comum. Resultado: palavras básicas, como "pronto", significavam coisas diferentes, o apoio aos times não sabia por onde começar, e as próprias pessoas pediam um ritmo em comum [@paasivaara2018, p. 2574-2576]. Uma das quatro lições do estudo é que a falta de base e de treinamento comuns pode levar à falta de direção [@paasivaara2018, p. 2589].

A revisão de Dikert e colegas registra a mesma tensão nos seus números. Entre os 42 casos, 11 citaram **adaptar o método com cuidado** como fator de sucesso, e 6 citaram **seguir um jeito só** [@dikert2016, p. 32]. Os autores incluíram relatos de quem viveu a mudança, e só seis trabalhos tinham método de pesquisa claro [@dikert2016, p. 10].

As duas coisas cabem juntas, se a pergunta for "comum em quê?". Uma papelaria precisa que "pronto" tenha um só sentido e que a lista da loja tenha uma só ordem. Não precisa que os times de pessoas façam sprint do mesmo tamanho.

## Mandar ajuda ou atrapalha? A mesma revisão diz as duas coisas
Uma decisão como a de Helena vem de cima. Isso é bom ou ruim? Em 4 dos 42 casos, a ordem de cima criou resistência. Quando não havia objetivo claro, as pessoas achavam que o método logo seria trocado por outro [@dikert2016, p. 20, 23]. Em outros 4, avisar que a mudança **não era negociável** apareceu como fator de sucesso [@dikert2016, p. 32].

A contradição diminui quando se separa o que está sendo mandado. "Vamos parar de fazer o Estoque escolher entre três ordens" é uma decisão que só a diretoria pode tomar, e tomá-la com firmeza protege Ubiratan. "Todos farão a reunião diária às nove, de pé" é uma decisão que o time toma melhor. **Seja firme no problema e na data, e flexível na prática.** Essa divisão é desta aula; os casos permitem a leitura e não a testam.

## A autonomia sobe em um lugar e desce em outro
"SAFe acaba com a autonomia" e "SAFe dá autonomia" aparecem na mesma pesquisa. Tomas Gustavsson, Marthe Berntzen e Viktoria Stray acompanharam três organizações que adotaram o SAFe: um órgão público sueco, um banco escandinavo e uma fabricante de veículos. Foram 28 entrevistas e 17 visitas [@gustavsson2022, p. 29].

| Subiu | Desceu |
|---|---|
| Ver o conjunto e entender por que se faz algo | Escolher em que funcionalidade trabalhar |
| Decidir com horizonte mais longo | Decidir quanto detalhar antes de começar |
| Pedir e oferecer ajuda a outros times | |
| Mostrar o limite e recusar o que não cabe | |

A maioria das pessoas disse que a autonomia do time aumentou [@gustavsson2022, p. 35-39]. O quarto item da coluna da esquerda surpreende: com o plano à vista de todos, ficou mais viável dizer não à diretoria.

A coluna da direita tem a voz de quem produz. Houve funcionalidades que apareceram na lista sem o time saber de onde vieram, e gente cansada de reuniões para preparar a reunião [@gustavsson2022, p. 38-39].

E há um achado que merece ser lido em voz alta. No órgão público, a autonomia cresceu quando os especialistas em método **foram embora**, depois de um ano. Várias pessoas achavam que eles aplicavam o livro sem olhar para o lugar [@gustavsson2022, p. 36].

Casper Lassenius e Torgeir Dingsøyr propõem parar de falar de autonomia como uma coisa só. Eles separam 21 tipos de decisão, em três áreas, e cinco níveis de quem decide, da pessoa ao projeto [@lassenius2025, p. 1, 5]. É uma proposta preliminar, com um uso imediato: em vez de discutir se o método "tira autonomia", liste as decisões e marque quem decide hoje e quem decidirá depois.

## A previsão que virou cobrança ensina a prever menos
Comece pelos números, que são inventados. Uma concessionária de rodovias tem seis times que planejam o trimestre juntos: pedágio, câmeras, guincho, painéis de aviso, aplicativo e cobrança.

| Trimestre | Itens previstos | Itens entregues | "Previsibilidade" |
|---|---|---|---|
| 1 | 52 | 37 | 71% |
| 2 | 38 | 37 | 97% |

Evandro, o vice-presidente, mostrou os 97% ao conselho como a grande melhoria do ano. Olhe a segunda e a terceira colunas. A estrada recebeu 37 coisas nos dois trimestres. O que mudou foi o que as pessoas se dispuseram a dizer em voz alta.

Entre um e outro, houve uma reunião. Evandro projetou a lista dos seis times, da maior para a menor taxa. O time de painéis ficou em último, com 4 de 11. Jurandir, que o lidera, explicou que sete itens dependiam de uma obra. "Então não prometesse", respondeu Evandro. Ele não gritou. Bastou a frase, e no trimestre seguinte Jurandir previu quatro.

Suzana conduz o planejamento conjunto e viu tudo da primeira fila. Soube também o que sumiu. No trimestre 1, a lista de painéis trazia "avisar neblina na serra, depende da obra". Era uma previsão ruim e uma informação ótima: dizia à obra que alguém esperava por ela. No trimestre 2, o item não estava em lugar nenhum. A obra terminou em agosto, e a neblina ficou sem aviso até novembro, porque ninguém mais tinha dito que precisava dela.

**De onde vinha a cobrança.** Evandro tem uma data com o órgão que fiscaliza a concessão, e atraso ali vira multa. Quando pergunta "posso contar com isto?", ele quer uma resposta em que caiba uma multa. A pergunta é legítima. O planejamento dava a ele uma lista de 52 desejos, sem dizer quais aguentavam peso. Os times queriam poder errar uma previsão sem audiência. E Suzana tinha um interesse que preferia não olhar: o bônus dela sobe com a taxa de previsibilidade. A melhora de 71% para 97% também lhe pagou.

A economia tem um nome para o que Jurandir fez, **efeito catraca**: se mostrar mais hoje sobe a exigência de amanhã, vale a pena mostrar menos. Charness, Kuhn e Villeval montaram a situação em laboratório. Quem trabalhava restringia a produção de modo considerável quando não havia concorrência entre empresas ou trabalhadores. Quando havia, o efeito quase desaparecia [@charness2011]. A segunda metade incomoda a nossa explicação, porque um ranking também é uma concorrência. Só que ali se competia **por contratos**, com liberdade de ir para outro lugar. Jurandir compete pelo direito de não ser constrangido, e não pode levar os painéis para outra concessionária. A transposição é da aula, e do artigo lemos o resumo.

**O desenho novo.** Suzana levou a Evandro uma folha com duas listas, e não uma.

- **Compromissos.** No máximo um por time, com folga, assinados pelo time e por Evandro. São os que ele pode dizer ao fiscal. Se um deles balançar, o aviso sai no mesmo dia, e a conversa é sobre o que tirar do caminho.
- **Previsões.** Todo o resto, em faixa, com a dependência escrita ao lado. Ninguém calcula taxa sobre elas. O que se mede é outra coisa: quantas dependências apareceram a tempo de alguém agir.

Havia outra saída razoável, que era manter a taxa e parar de mostrá-la por time. Dá menos trabalho e tira a vergonha. Deixa de pé o incentivo, que continuaria a pagar Suzana para que todos prevejam pouco.

Evandro aceitou, e o preço foi dele primeiro. A tabela do conselho perdeu a linha bonita, e um conselheiro perguntou por que os 97% tinham sumido. A lista de compromissos tinha seis itens, e ele esperava vinte. Dois times disseram que se sentiam menos cobrados e, no começo, entregaram menos. Suzana pediu que o seu bônus deixasse de depender da taxa antes de propor a mudança. Se pedisse depois, a proposta pareceria sacrifício. Se não pedisse, alguém acabaria notando.

::: exercicio Duas listas para quem quer uma
Pegue a última previsão que o seu time deu. Escolha **um** item que você assinaria com multa e escreva o compromisso, com a condição que o derruba. Escolha outro que você só previa e escreva-o em faixa, com a dependência. Por fim, responda em duas frases a quem disser: "se não vão cumprir, para que me contam?".
:::
::: solucao
Compromisso: "Os painéis do trecho sul mostram o limite de velocidade certo até 20 de junho. Cai se a energia do quilômetro 40 não voltar até 1º de junho; aviso no dia 2." Previsão: "Aviso de neblina na serra: de julho a setembro, depende de a obra liberar o poste." Resposta: "Contamos porque a obra precisa saber que alguém espera por ela. Se cobrarmos esta lista como a outra, ela encolhe, e o senhor descobre a neblina pelo jornal."

**Correção, de 0 a 5.** O compromisso tem data, condição e dia do aviso (2). A previsão está em faixa e nomeia de quem depende (1). A resposta diz para que serve a previsão a quem a recebe (1). Não promete que tudo dará certo, nem usa a incerteza para fugir do compromisso (1).
:::

**Um degrau acima.** Quem é principal desconfia de uma previsibilidade que sobe sem que a entrega suba junto, e pergunta o que sumiu da lista. Uma diretora ou um vice-presidente repara no que comprou: com uma tabela em ordem e uma frase curta, Evandro trocou a informação de seis times por um número para o conselho. A neblina sem aviso começou naquela tela. As três conversas que se misturaram ali, prever, querer e prometer, são separadas em [aula:estimativa].

## O trimestre em que tudo piora
Quem adota um método de escala aprende enquanto entrega. Dina Koutsikouri e colegas seguiram por um ano um trem em uma fabricante sueca, com 25 entrevistas e grupos de conversa, do ponto de vista de quem trabalha. As pessoas descreveram confusão, ansiedade e um período longo com menos produção, apesar de a meta ser acelerar. Uma pessoa que testa software contou que queria só voltar ao nível de antes [@koutsikouri2020, p. 157-159].

A conta de empate precisa incluir esse vale. Se os três times da loja renderem 10% menos por um trimestre de 50 dias úteis, são $24 \times 50 \times 0{,}10 = 120$ dias de trabalho, mais do que todas as esperas do trimestre, que somavam 108. O 10% é inventado. A ordem de grandeza mostra que **o custo de aprender pode passar do custo do problema**.

Trocar de método várias vezes repete o vale. Conboy e Carroll contam de times que em três anos passaram por quatro arranjos. As pessoas ou se irritam e resistem, ou fazem algo mais discreto: mudam os nomes e continuam trabalhando como antes [@conboy2019, p. 4].

## O que está fora da empresa continua fora
Sarah Beecham e colegas montaram uma lista de 63 riscos de projetos feitos em vários países. Depois, verificaram em dois estudos longos quais deles o SAFe e o Disciplined Agile ajudavam a tratar. Em uma das empresas, 53% dos riscos com a prática correspondente não apareceram como problema; na outra, 40% [@beecham2020, p. 36]. Os autores avisam que isso pode ser coincidência, pois um risco pode nunca acontecer [@beecham2020, p. 40]. Os que persistiram estavam, na maior parte, no **ambiente**, fora do controle direto da organização, e os autores suspeitam que nenhum método os alcançaria [@beecham2020, p. 1, 37].

É a mesma parede em que bateu o banco brasileiro, com as normas que chegavam no meio do trimestre. Um estudo em outro banco, com quatro entrevistas, também pôs a regulação externa entre os obstáculos próprios do setor, ao lado do receio de abalar a confiança de quem está de fora [@tengstrand2021, p. 8, 11].

Para esses riscos, o remédio é reserva, e não reunião. Deixe uma parte do período sem dono, do tamanho do que a norma tomou nos últimos quatro trimestres. Se ninguém mediu, comece a medir na mesma folha, com "regulador" na coluna de quem fez esperar.

## Quem paga, e quem não aparece na conta
**Quem está na ponta do contrato.** Terceirizados sem treinamento, equipes em outro país, turnos da noite. No caso da Ericsson, a única localidade que não foi às oficinas de valores comuns era a da consultoria, na Ásia [@paasivaara2018, p. 2569, 2578]. A decisão sobre "um só time" foi tomada sem uma parte dele.

**Quem cuida de alguém.** Dois dias inteiros em uma sala, talvez em outra cidade, são triviais para uns e impossíveis para outros. Quem tem filho pequeno, faz tratamento de saúde ou não suporta oito horas de barulho falta, ou vai e paga caro. Ofereça participação por escrito antes do encontro, pausas de verdade e um jeito de entrar à distância que não seja de segunda classe. São ajustes que ajudam o grupo todo.

**Quem perde o cargo.** Um método que promete menos camadas mexe com a chefia do meio. Na revisão de Dikert e colegas, o papel dela ficou obscuro em 7 dos 42 casos [@dikert2016, p. 21]. E entre os benefícios que os criadores de métodos declararam a Uludağ, um deles listou **reduzir o número de pessoas** [@uludag2021, p. 132]. Se essa é a intenção, quem vai para a sala tem o direito de saber antes.

**Quem fica mais visível.** O mesmo quadro que permite recusar trabalho permite vigiar. Transparência para cima, sem transparência para baixo, é controle. Um teste: os times conseguem ver a lista de decisões que esperam pela diretoria, e há quantos dias?

## Quando cada resposta é a certa
Nenhuma das três opções da primeira passada é ingênua. Cada uma tem o seu terreno.

| Se a folha de esperas mostra | E além disso | Comece por |
|---|---|---|
| Poucas esperas, motivos variados | | Nenhum método. Resolva uma a uma |
| Muitas esperas pelo mesmo time | Ele recebe ordens de vários lados | Uma lista só |
| Muitas esperas pelo mesmo time | A ordem é clara e falta gente ou saber | Reforço ou ensino, e não método |
| Muitas esperas recíprocas em um produto, até oito times | As pessoas conseguem aprender as partes umas das outras | As ideias do LeSS |
| Muitas esperas recíprocas, dezenas de pessoas, prazo comum | Especialidades profundas, regulação, pouca experiência | O planejamento conjunto do SAFe, sem o resto no começo |
| Esperas concentradas em um sistema | | Arquitetura antes de método |
| Muitas esperas entre produtos diferentes | | Rever o desenho dos times |

As linhas são julgamento desta aula, com base nos casos lidos. A quinta se apoia em uma sugestão de Verwijs e Russo, que consideram o SAFe talvez mais adequado a lugares muito regulados e com pouca experiência em ágil [@verwijs2024, p. 24]. É hipótese deles, e não resultado.

Repare no "sem o resto no começo". Conboy e Carroll viram gestores medirem o progresso pela aderência ao método, porque é o que se conta mais depressa: quantas tribos, quantos times na reunião. E perto de 80% do esforço e do desgaste iam para os últimos 5% da adoção [@conboy2019, p. 5]. Você pode usar o quinto degrau por um trimestre e devolver.

::: debate Coordenar melhor ou depender menos?
**A favor de coordenar:** remover dependência custa caro e demora; há conhecimento que não se divide; quem usa SAFe relata melhora justamente em colaboração e dependências [@putta2021]; planejar junto cria relações que depois dispensam reunião [@dingsoyr2018].

**A favor de depender menos:** o custo de coordenar volta todo trimestre; o plano enxerga uma parte pequena das ligações [@bajpai2020]; os projetos de melhor desempenho desenharam as dependências no começo [@staudenmayer1997]; contato demais entre times pode atrapalhar [@davison2012].

**Onde a briga é falsa:** as duas famílias trabalham em prazos diferentes. Coordenar alivia o próximo trimestre. Depender menos melhora os próximos anos. O erro é usar a primeira para sempre e nunca começar a segunda, porque a reunião funciona bem o bastante para esconder o defeito.
:::

# agora
## Para segunda-feira: quarenta minutos e uma folha
Você não precisa de aprovação para começar. Precisa de uma folha e de duas semanas.

1. **Cinco minutos.** Escreva o nome dos times e agrupe por produto, do ponto de vista de quem é atendido.
2. **Dez minutos.** Peça a uma pessoa de cada time as três últimas vezes em que parou por causa de outro. Anote data, dias, motivo.
3. **Dez minutos.** Classifique cada espera: reunida, em sequência ou recíproca. Na dúvida, pergunte: "enquanto espero, o que eu faço muda o que o outro está fazendo?".
4. **Dez minutos.** Circule o time que mais aparece como motivo. Pergunte a ele, em particular, de quem recebe ordens.
5. **Cinco minutos.** Escolha **um** degrau da escada e escreva a previsão, com data.

Leve à diretoria uma frase com quatro números: "perdemos tantos dias, tantos deles neste ponto; o remédio custa tantos; ele se paga se evitar esta parte". Se alguém já chegou com o nome de um método, não brigue com o nome. Pergunte qual das linhas da folha ele resolve.

## Exercícios

::: exercicio 1. Que tipo de dependência é esta?
Classifique e diga o remédio mais barato. (a) Três corais ensaiam em dias diferentes na mesma sala, e às vezes a encontram trancada. (b) A equipe de figurino só corta o tecido depois que a direção define as cores. (c) Quem escreve a letra e quem compõe a melodia de uma mesma canção trabalham ao mesmo tempo.
:::

::: solucao
(a) Reunida: os corais não trocam trabalho, só dividem a sala. Uma regra resolve, como uma chave em lugar fixo e uma tabela de horários. Reunião seria exagero. (b) Em sequência: uma data combinada para as cores, com aviso se atrasar. (c) Recíproca: cada mudança na letra mexe na melodia. Precisam se falar durante o trabalho, e trabalhar perto ajuda. Um plano com datas daria a falsa sensação de controle.
:::

::: exercicio 2. Eficácia de empate
Uma empresa de transporte escolar tem 60 pessoas. O planejamento conjunto proposto dura um dia e meio por trimestre. No último trimestre houve 5 esperas, cada uma parando 8 pessoas por 3 dias. (a) Que parte das esperas o planejamento precisa eliminar? (b) A diretora diz que o encontro vale 30 dias de trabalho em integração, mesmo sem evitar espera alguma. E agora? (c) Que pergunta você faria a ela?
:::

::: solucao
(a) Custo: 60 × 1,5 = 90 dias. Esperas: 5 × 8 × 3 = 120. Precisa eliminar 90/120 = 75%. (b) (90 − 30)/120 = 50%. (c) "Que outra forma de integração compraríamos com 30 dias de trabalho?" Se houver uma melhor, o encontro não merece esse crédito. A resposta (b) não está errada. Ela mostra que uma boa parte da decisão depende de um número que ninguém mediu.
:::

::: exercicio 3. Juntar ou não
Dois grupos, de 30 e 10 pessoas, fazem planejamentos separados. Um encontro anterior com 50 pessoas custou 100 dias de trabalho. No trimestre houve duas esperas entre os grupos, de 10 dias cada. Pelo modelo do quadrado, vale juntar? E se a sala comum só evitasse metade das esperas, a partir de quantas valeria?
:::

::: solucao
$a = 100/50^2 = 0{,}04$. O preço de juntar é $2 \times 0{,}04 \times 30 \times 10 = 24$ dias. As esperas custam 20. Mesmo eliminando todas, não compensa. Com $e = 0{,}5$, é preciso $W > 48$, isto é, cinco esperas de 10 dias. Antes disso, uma pessoa de cada grupo conversando toda semana custa muito menos.
:::

::: exercicio 4. A comemoração
Um time mediu 8 esperas em um trimestre, adotou o Scrum of Scrums e mediu 4 no seguinte. O cartaz diz "reduzimos as esperas em 50%". Calcule a chance de ver uma queda assim, ou maior, se nada tivesse mudado, e reescreva o cartaz.
:::

::: solucao
O total é 12. Se o ritmo for igual, cada espera cai em um dos dois períodos com chance de 1/2. A chance de o segundo ter 4 ou menos é $(1 + 12 + 66 + 220 + 495)/2^{12} = 794/4096 \approx 19\%$. Um cartaz honesto: "Contamos 8 esperas antes e 4 depois. Pode ser melhora e pode ser acaso. Vamos medir mais dois trimestres e olhar se as esperas por prioridade trocada, que o encontro deveria resolver, foram as que sumiram." É menos bonito e resiste a uma pergunta.
:::

::: exercicio 5. Nunca no meio? Uma demonstração
Uma organização de $n$ pessoas pode se dividir em $g$ grupos iguais que se coordenam por dentro. O custo de coordenar um grupo de $m$ pessoas é $a m^2$. As esperas estão espalhadas **por igual** entre todos os pares de pessoas, com custo total $W$, e coordenar um grupo elimina uma fração $e$ das esperas de dentro dele. Mostre que o melhor é sempre um dos extremos: todos juntos ou ninguém coordenado. O que isso ensina sobre os métodos de escala, que vivem no meio?
:::

::: solucao
Cada grupo tem $n/g$ pessoas, e coordenar todos custa $g \cdot a (n/g)^2 = a n^2/g$. Com esperas espalhadas por igual, a parte que fica dentro dos grupos é aproximadamente $1/g$. O custo total é
$$ T(g) = \frac{a n^2}{g} + W - \frac{e W}{g} = W + \frac{a n^2 - e W}{g}. $$
Se $eW > a n^2$, a fração é negativa, e $T$ é menor quando $g = 1$: todos juntos. Se $eW < a n^2$, a fração é positiva, e $T$ diminui conforme $g$ cresce: quanto mais dividido, melhor, até ninguém se coordenar. Não existe meio-termo ótimo.

A conclusão parece absurda porque a premissa é. Esperas **não** se espalham por igual. O meio-termo, isto é, trens, áreas, tribos, só faz sentido quando as esperas se concentram em algum lugar e os grupos são desenhados em volta dessa concentração. **Copiar a divisão de outra empresa copia a concentração de esperas dela.** Na papelaria, quatro das seis esperas cabiam em três times, e por isso o meio-termo venceu.
:::

## Uma questão de qualificação: a cooperativa que comprou o método
::: exercicio 6. Onze times, três produtos, uma norma
Uma cooperativa fictícia de saúde tem 90 pessoas em 11 times. **Exames**: 4 times, 32 pessoas. **Agenda**: 3 times, 26. **Faturas**: 4 times, 32. No último trimestre anotaram 26 esperas, de 10 dias de trabalho cada, em média.

- 15 esperas dentro de Exames. Uma arquiteta afirma que 9 delas têm a mesma causa: um banco de dados que os quatro times alteram.
- 6 entre Agenda e Exames. 2 dentro de Faturas. 3 entre Faturas e os outros dois.
- A diretoria já assinou com uma consultoria: planejamento de dois dias com as 90 pessoas, todo trimestre. O argumento é que "um banco grande faz assim". O contrato pode ser reduzido sem multa nos próximos 30 dias.
- 20 das 90 pessoas são terceirizadas, sem acesso à plataforma de treinamento. Doze delas estão em Exames.
- Uma norma nova exige mudanças coordenadas nos três produtos em 5 meses.
- A coordenação de Exames diz que as esperas "sempre foram assim". A de Agenda diz que o trimestre medido foi o pior em dois anos.

Escreva até duas páginas para a diretoria: o que fazer com o contrato, o que coordenar e com quem, o que fazer com a norma, como saber em seis meses se deu certo, e o que faria você mudar de ideia.
:::

::: solucao Uma resposta defensável, comentada
**A conta de partida.** As esperas custaram 260 dias. O planejamento com todos custa 180, e precisa eliminar 69% delas para empatar. Possível, e pouco provável, pois 9 das 26 têm uma causa técnica que reunião não remove.

**O que coordenar.** Pelo modelo do quadrado, $a = 180/90^2 \approx 0{,}022$. Juntar Exames e Agenda acrescenta $2a \times 32 \times 26 \approx 37$ dias, contra 60 dias de esperas entre os dois: compensa se eliminar 62%. É uma aposta razoável e apertada, e um encontro de representantes por quinzena testa a mesma ideia por muito menos. Trazer Faturas para a sala dos dois acrescenta $2a \times 58 \times 32 \approx 82$, contra 30: não compensa em tempo normal.

**O banco de dados.** É o maior ganho isolado: 90 dias por trimestre. Pedir à arquiteta a evidência das nove esperas, uma a uma, e uma primeira separação em seis semanas. Se ela estiver enganada, isso aparece cedo e custa pouco.

**A norma.** Muda o cálculo por cinco meses. Um prazo legal que cruza os três produtos cria dependências que ainda não estão na folha. Aqui um planejamento com todos, **uma vez**, pode valer, seguido de uma pessoa que responda pela entrega até o fim. Terminada a norma, o arranjo acaba. A leitura da norma cabe a quem tem essa habilitação.

**O contrato.** Reduzir nos 30 dias: um evento, voltado à norma, e apoio ao encontro de Exames e Agenda. Não é preciso dizer que a diretoria errou. A decisão foi tomada antes da folha, e agora há uma folha.

**As 20 pessoas.** Acesso ao treinamento antes do evento, ou o evento não acontece. Um plano feito com um terço de Exames desinformado será desfeito por ele, sem má vontade nenhuma.

**Como saber.** Agenda pode ter razão: se o trimestre foi o pior em dois anos, parte da queda virá sozinha. Por isso, medir por motivo. Previsão escrita: esperas pelo banco de dados caem de 9 para no máximo 3; as de Agenda e Exames, de 6 para no máximo 2; as de Faturas não mudam. Se as de Faturas caírem junto, a causa está fora dos remédios.

**O que mudaria a resposta.** As nove esperas não serem do banco de dados. A norma revelar muitas ligações recíprocas e permanentes entre os três produtos. Ou os representantes voltarem toda quinzena sem poder para decidir.

**Outra resposta que se sustenta.** Manter o contrato inteiro por dois trimestres, por causa da norma, com data de revisão e a mesma medida. Custa cerca de 180 dias a mais e compra segurança em um prazo que não se negocia. É melhor se a cooperativa já perdeu um prazo legal antes, ou se ninguém ali tiver experiência em conduzir algo que cruza produtos.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Uso dos dados | Conta times ou cita o banco grande | Soma as esperas por lugar | Separa por causa e desconfia do "pior trimestre" |
| Remédio | Um método para tudo, ou nenhum | Remédios diferentes por produto | Trata a norma como caso temporário, com fim marcado |
| Evidência | "Pesquisas mostram que funciona" | Diz que a escolha do método pesa pouco na média | Diz também que esse estudo não mediu esperas |
| Pessoas | Não cita os terceirizados | Pede treinamento para eles | Mostra que sem eles o plano de Exames nasce furado |
| Aprendizado | "Avaliar depois" | Define um número | Escreve previsão por motivo e usa Faturas como espelho |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Um remédio dirigido ao ponto de maior espera reduz os dias parados mais do que um planejamento conjunto de igual custo?

**Método.** Doze grupos de três a oito times, em organizações diferentes. Todos anotam esperas por oito semanas. Depois, por sorteio, metade recebe o remédio dirigido e metade o planejamento conjunto, por mais doze semanas. Se o sorteio não for aceito, comece em datas diferentes e compare cada grupo com ele mesmo.

**Dado.** Dias parados por espera, com motivo e tipo, anotados por quem parou. Uma segunda pessoa classifica uma parte, sem saber em que grupo está.

**Análise.** Diferença entre os grupos, com intervalo, e o plano registrado antes. Com doze grupos, só um efeito grande aparece. Diga isso no título do relatório, e não no rodapé.

**Ameaças.** Anotar esperas já muda o comportamento. Quem conduz o planejamento conjunto pode ser mais experiente. E o efeito de um método talvez só apareça depois do vale de aprendizado, que doze semanas podem não cobrir.

# lembrar
## O que está firme, o que é medido e o que é opinião
**É conta.** Um remédio só se paga se eliminar uma parte das esperas maior que a razão entre o custo dele e o delas. Uma contagem pequena, de um trimestre só, quase nunca separa melhora de acaso. As duas seguem das premissas escritas, e caem com elas.

**É medido, com limites.** Na média de milhares de times, a escolha do método explica muito pouco da eficácia relatada [@verwijs2024]. Número de dependências ajuda a explicar atraso, em um banco [@kula2022]. O quadro de planejamento mostrou uma parte pequena das interações, em um programa [@bajpai2020]. Contato espalhado entre times pode atrapalhar, em exercícios [@davison2012].

**É relato de quem vive.** O SAFe melhora colaboração e dependências, segundo quem o usa [@putta2021]. Encontros grandes de representantes perdem o interesse, e os pequenos funcionam [@paasivaara2012]. Reuniões do começo viram conversas do fim [@dingsoyr2018].

**É leitura desta aula.** As duas famílias, a escada de cinco degraus, a tabela de quando usar cada resposta e o modelo do quadrado aplicado a reuniões.

## O debate de hoje: a segunda geração, e agora os agentes
Em 2016, Dikert e colegas lamentavam que quase tudo o que se sabia vinha de relatos de experiência [@dikert2016, p. 10]. O quadro melhorou: há levantamentos grandes, estudos de vários anos e teses. O que não se resolveu é o centro da questão. Ninguém, nesta busca, mostrou com comparação cuidadosa que um método de escala **reduz a espera** entre times mais que outro, ou mais que nenhum.

O discurso, enquanto isso, já mudou de assunto. Em dezembro de 2026, as [páginas abertas do SAFe](https://framework.scaledagile.com/pi-planning) anunciam uma versão feita para inteligência artificial, e a do LeSS se apresenta como a disciplina para redesenhar a organização nessa época [@lessframework]. Não encontramos, nesta busca, estudo independente que sustente uma coisa ou outra. A teoria da moda de gestão prevê esse movimento: quem lança métodos lê o desejo novo dos gestores e o devolve com o nome da vez [@abrahamson1996].

Há uma pergunta séria embaixo do anúncio. Se um agente escreve em uma hora o que um time fazia em uma semana, o trabalho de dentro do time encolhe, e a espera **entre** times passa a pesar mais no total. Nesse mundo, medir esperas importa mais, e não menos. É uma previsão desta aula, ainda sem dado.

## Três perguntas abertas, e como investigar cada uma
::: aberto O número de times muda a resposta?
**Por que está aberta:** Verwijs e Russo levantam a hipótese de que métodos completos valham mais com muitos times, e não puderam testá-la [@verwijs2024, p. 23].

**Método:** repetir o levantamento perguntando quantos times dividem o mesmo produto, e medir dias de espera, além da eficácia.

**Dado:** esperas anotadas por quem parou, por quatro trimestres.

**Ameaça:** organizações com muitos times escolhem o SAFe com mais frequência, e a comparação mistura tamanho e método.

**O que mudaria a conclusão:** se acima de dez times o método completo reduzir a espera de forma clara, a escada desta aula precisa de um ponto de entrada mais alto para organizações grandes.
:::

::: aberto Quanto autonomia se perde, em qual decisão e para quem?
**Por que está aberta:** a mesma adoção sobe a autonomia em algumas decisões e a reduz em outras [@gustavsson2022], e a lista de tipos de decisão ainda é preliminar [@lassenius2025].

**Método:** aplicar a lista antes da adoção, seis e dezoito meses depois, a pessoas de todos os papéis, incluindo terceirizadas.

**Dado:** quem decide cada tipo de coisa, segundo cada pessoa, e o quanto as respostas discordam.

**Ameaça:** as pessoas podem responder o que o método diz, e não o que acontece. Peça um exemplo da última semana para cada resposta.

**O que mudaria a conclusão:** se a perda se concentrar em quem tem menos poder, a média positiva dos estudos esconde uma transferência.
:::

::: aberto O que acontece com quem desiste do método?
**Por que está aberta:** há relatos de abandono e de troca sucessiva [@conboy2019, p. 3-4], e não encontramos nesta busca um estudo dedicado a eles.

**Método:** entrevistar pessoas de dez organizações que deixaram um método de escala, com documentos da época para corrigir a memória.

**Dado:** motivo da adoção, motivo da saída, o que ficou, o que voltou a doer.

**Ameaça:** quem abandonou reluta em falar, e quem fala tem uma versão pronta.

**O que mudaria a conclusão:** se a maioria manteve partes e melhorou, o abandono é uma forma de adaptação, e o retrato de fracasso está errado.
:::

## O que faria esta aula mudar de conselho
Se uma comparação bem feita mostrar que o planejamento conjunto reduz a espera em organizações pequenas, com esperas concentradas ou não, o quinto degrau deixa de ser o último. Se a folha de esperas se mostrar pouco confiável, com times que esquecem ou escondem, o começo de tudo cai, e será preciso outra medida. Até lá, a regra curta fica de pé com três acréscimos: **conte as esperas em dias e por motivo, suba a escada um degrau por vez, e escreva antes o que você espera ver.**
