# ideia
## Os três papéis guardam a mesma relação de maneiras diferentes
Na primeira passada, cada artefato ganhou uma pergunta. Falta dizer o que eles são por dentro, porque é aí que se descobre o que cada um perde.

Tome dois conjuntos: $A$, as aplicações, e $D$, os dados. "Matrícula cria aluno" liga um elemento de $A$ a um elemento de $D$. O conjunto de todas essas ligações é uma **relação**, $R \subseteq A \times D$. O sinal $\times$ quer dizer "todos os pares possíveis"; $\subseteq$ quer dizer "uma parte deles".

::: definicao Catálogo, matriz e diagrama, nesta aula
Um **catálogo** é um conjunto com atributos: a lista de $A$, e para cada item o que se sabe dele. Uma **matriz** é a relação $R$ escrita em uma grade, com uma célula para cada par possível, inclusive os pares que não se ligam. Um **diagrama** é a mesma relação desenhada como pontos e linhas, em que só aparecem os pares ligados.
:::

A última frase contém uma diferença que passa despercebida. Na matriz, a ausência ocupa espaço: há uma célula para "Transporte e aluno", e alguém precisa decidir o que escrever nela. No diagrama, a ausência é a falta de uma linha, e ninguém repara em uma linha que não está lá. Por isso a matriz é um instrumento de pergunta, e o diagrama, de explicação.

```svg alt="No alto, quatro nomes de aplicações em caixas; no meio, uma grade de dois dados por quatro aplicações com quatro marcas e quatro células vazias tracejadas; embaixo, as mesmas aplicações ligadas por linhas a aluno e rota" legenda="Leia de cima para baixo. As células tracejadas da grade são perguntas à espera de resposta. No desenho de baixo elas somem: uma linha que falta não chama a atenção de ninguém."
<svg viewBox="0 0 400 388" font-family="system-ui"><rect width="400" height="388" fill="#0f1419"/><text x="16" y="28" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Catálogo: o que existe</text><rect x="16" y="40" width="86" height="30" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="59" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">Matríc.</text><rect x="110" y="40" width="86" height="30" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="153" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">Merenda</text><rect x="204" y="40" width="86" height="30" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="247" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">Bibliot.</text><rect x="298" y="40" width="86" height="30" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="341" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">Transp.</text><text x="16" y="104" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Matriz: todos os pares</text><text x="166" y="130" font-size="15" text-anchor="middle" fill="#a9b7c6">Matríc.</text><text x="226" y="130" font-size="15" text-anchor="middle" fill="#a9b7c6">Merenda</text><text x="286" y="130" font-size="15" text-anchor="middle" fill="#a9b7c6">Bibliot.</text><text x="346" y="130" font-size="15" text-anchor="middle" fill="#a9b7c6">Transp.</text><text x="120" y="164" font-size="15" text-anchor="end" fill="#e6edf3">aluno</text><rect x="138" y="142" width="54" height="30" rx="4" fill="#17202c" stroke="#64748b" stroke-width="2"/><circle cx="165" cy="157" r="8" fill="#facc15"/><rect x="198" y="142" width="54" height="30" rx="4" fill="#17202c" stroke="#64748b" stroke-width="2"/><circle cx="225" cy="157" r="8" fill="#facc15"/><rect x="258" y="142" width="54" height="30" rx="4" fill="#17202c" stroke="#64748b" stroke-width="2"/><circle cx="285" cy="157" r="8" fill="#facc15"/><rect x="318" y="142" width="54" height="30" rx="4" fill="#0f1419" stroke="#475569" stroke-width="2" stroke-dasharray="4 4"/><text x="120" y="200" font-size="15" text-anchor="end" fill="#e6edf3">rota</text><rect x="138" y="178" width="54" height="30" rx="4" fill="#0f1419" stroke="#475569" stroke-width="2" stroke-dasharray="4 4"/><rect x="198" y="178" width="54" height="30" rx="4" fill="#0f1419" stroke="#475569" stroke-width="2" stroke-dasharray="4 4"/><rect x="258" y="178" width="54" height="30" rx="4" fill="#0f1419" stroke="#475569" stroke-width="2" stroke-dasharray="4 4"/><rect x="318" y="178" width="54" height="30" rx="4" fill="#17202c" stroke="#64748b" stroke-width="2"/><circle cx="345" cy="193" r="8" fill="#facc15"/><text x="16" y="252" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Diagrama: só os pares ligados</text><rect x="16" y="266" width="86" height="30" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="59" y="286" font-size="15" text-anchor="middle" fill="#e6edf3">Matríc.</text><rect x="110" y="266" width="86" height="30" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="153" y="286" font-size="15" text-anchor="middle" fill="#e6edf3">Merenda</text><rect x="204" y="266" width="86" height="30" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="247" y="286" font-size="15" text-anchor="middle" fill="#e6edf3">Bibliot.</text><rect x="298" y="266" width="86" height="30" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="341" y="286" font-size="15" text-anchor="middle" fill="#e6edf3">Transp.</text><rect x="90" y="340" width="96" height="32" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="138" y="361" font-size="15" text-anchor="middle" fill="#e6edf3">aluno</text><rect x="270" y="340" width="96" height="32" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="318" y="361" font-size="15" text-anchor="middle" fill="#e6edf3">rota</text><path d="M59 296L115 339" stroke="#a9bdd3" stroke-width="2.5"/><path d="M153 296L138 339" stroke="#a9bdd3" stroke-width="2.5"/><path d="M247 296L161 339" stroke="#a9bdd3" stroke-width="2.5"/><path d="M341 296L318 339" stroke="#a9bdd3" stroke-width="2.5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M59 296L115 339"/></circle></svg>
```

Jill Larkin e Herbert Simon deram nome a essa situação em 1987. Duas representações têm **equivalência de informação** quando cada uma pode ser reconstruída a partir da outra. Têm **equivalência de cálculo** quando, além disso, o que se conclui com rapidez em uma também se conclui com rapidez na outra [@larkin1987, p. 67]. A primeira pode existir sem a segunda. A matriz da Jatobá e um diagrama com os mesmos pares têm a mesma informação, e a pergunta "quem mais cria este dado?" custa um olhar em uma linha na matriz e uma caça a setas no diagrama.

O artigo traz um aviso que as apresentações de consultoria costumam deixar de fora. O ganho de um diagrama depende de como ele foi construído e de quem lê. Um desenho qualquer não herda a vantagem por ser desenho [@larkin1987].

## A ideia nasceu para dividir sistemas, nos anos 1970
A tríade costuma ser apresentada como invenção do TOGAF. Svyatoslav Kotusev seguiu os documentos para trás e achou uma família. O Business Systems Planning, da IBM, já trabalhava com matrizes de relação, redes de sistemas e fluxogramas. O Enterprise Architecture Planning, que veio depois, usava listas, matrizes de relação e diagramas. O TOGAF fala em catálogos, matrizes e diagramas [@kotusev2016, p. 34]. Mudou o nome da primeira peça.

O uso original ajuda a entender a matriz. O planejamento de dados dos anos 1980 anotava, para cada processo, os dados que ele usa ou cria. Depois reunia os dados que andavam juntos, em uma **análise de afinidade**, e desenhava os limites dos sistemas em torno desses grupos [@goodhue1990]. A matriz decidia onde cortar. Quem a preenche hoje sem nenhum corte em vista está repetindo o gesto sem o motivo.

Os mesmos pesquisadores do MIT e de Minnesota que descreveram o método acompanharam quem o aplicou. O resultado aparece na parte sobre o que dá errado, e não é animador.

::: limite O que não foi lido na fonte
As páginas do padrão TOGAF que definem as três formas pedem cadastro, e esta aula não as leu por inteiro. A linhagem acima vem do trabalho histórico de Kotusev, que é crítico declarado dos arcabouços. O que se afirma aqui é a existência das três formas e a ordem em que apareceram, e não um julgamento sobre o padrão. O padrão em si é assunto de [aula:togafpartes].
:::

## Três maneiras de classificar artefatos, com três consequências
A divisão em catálogo, matriz e diagrama olha a **forma**. Existem pelo menos duas outras, e cada uma muda o que a arquiteta faz na segunda-feira.

**Pela função na decisão.** Kotusev estudou 27 organizações e classificou o que encontrou por conteúdo, público, uso, ciclo de vida e propósito. Contou 288 artefatos, cerca de 10,7 por organização. Vinte e um eram únicos. Os outros 267 cabiam em 24 tipos [@kotusev2019, p. 106]. Nenhum tipo se chama "catálogo" ou "matriz". Eles se chamam inventário, portfólio de sistemas, desenho de paisagem, roteiro, princípios. A forma virou detalhe.

**Pela pressão.** Stefan Bischoff, Stephan Aier e Robert Winter, de São Galo, cruzaram duas perguntas: quanto um artefato é usado, e quanto o uso cresce quando alguém cobra. Saíram quatro classes, e os nomes dizem tudo: os que ficam na prateleira, as estrelas, os incômodos e os que se beneficiam da cobrança [@bischoff2014, p. 5]. Kotusev critica a base: os 26 artefatos do questionário foram tirados do TOGAF sem justificativa aparente [@kotusev2019, p. 105]. O resultado sobre a matriz de aplicação por dado é o mais incômodo desta aula, e tem uma seção só para ele.

| Classificar por | Pergunta que orienta | Erro que evita | O que deixa de ver |
|---|---|---|---|
| Forma | Lista, grade ou desenho? | Usar um desenho onde era preciso uma grade | Se alguém usa |
| Função | Quem decide o quê com isto? | Manter artefato sem público | Como a forma ajuda ou atrapalha a leitura |
| Pressão | Alguém leria se ninguém cobrasse? | Confundir obediência com utilidade | O artefato raro e vital |

Esta aula escolhe pela decisão, que é a segunda linha, e usa a primeira para decidir o formato. A terceira serve de auditoria: uma vez por ano, pergunte o que aconteceria se a cobrança parasse.

## A biblioteca chegou antes e começou pela pessoa que procura
Quem estuda catálogos há mais tempo não é a tecnologia. É a biblioteconomia, e o modelo de referência atual da federação internacional da área parte de um lugar diferente do nosso. Antes de listar campos, ele lista **tarefas de quem usa**: achar, identificar, escolher, obter e explorar [@ifla2017, p. 15]. Os dados que servem só à administração interna do acervo ficam fora do modelo, de propósito [@ifla2017, p. 15].

Traduza para as aplicações de uma empresa, e a tradução é desta aula:

1. **Achar.** "Que sistemas temos para merenda?" Pede nome, apelidos e finalidade.
2. **Identificar.** "Este 'Escola Web' é o mesmo que o 'EW2'?" Pede código único e nomes antigos.
3. **Escolher.** "Qual dos dois serve?" Pede dono, situação, custo e obrigação.
4. **Obter.** "Com quem falo para ter acesso?" Pede contato e caminho.
5. **Explorar.** "O que mais depende dele?" Pede as ligações, isto é, a matriz.

O ganho é imediato. Um campo que não ajuda em nenhuma das cinco tarefas está no catálogo por hábito. E o item 5 explica por que a lista sozinha frustra: explorar é uma tarefa sobre relações, e a lista não as tem.

## Vizinhos com que os três são confundidos
| Coisa | O que é | Diferença em relação aos três artefatos |
|---|---|---|
| Repositório | O lugar que guarda decisões e versões | Guarda os três e diz qual vale hoje; veja [aula:repositorio] |
| Base de configuração | O registro operacional do que está instalado | Vem de varredura e muda todo dia; o catálogo registra propósito e responsável |
| Inventário de dados pessoais | O registro das operações de tratamento | É um catálogo pedido por lei; veja [aula:lgpdregistro] |
| Visão | Um recorte para um público | Sai dos três; veja [aula:visoes] |
| Modelo | As regras de que tipos de coisa e de ligação existem | Diz o que pode ser cruzado; veja [aula:archimate] |
| Catálogo de dados | O registro de conjuntos de dados, com significado e linhagem | Tem outro público e outro ritmo; veja [aula:catalogo] |

A fronteira mais disputada é a segunda. A base de configuração responde "o que está rodando nesta máquina?". O catálogo responde "por que pagamos por isto, e quem decide?". Uma varredura acha programas. Ela não acha motivos.

# imagine
## O que a festa ensina e o que ela esconde
**Onde acerta.** A lista, a tabela e a planta nascem dos mesmos convidados e servem a três pessoas: quem encomenda os pratos, quem confere as mesas e quem chega à porta. Escolher o papel é escolher a pessoa.

**Onde engana.** A festa acontece uma vez. No dia seguinte, os três papéis vão para o lixo sem prejuízo. O catálogo de uma empresa precisa continuar certo enquanto os convidados entram e saem todas as semanas, e é essa manutenção que decide se ele vale a pena. A festa também tem uma lista de convidados definida por alguém com autoridade. Em uma empresa, metade do trabalho é descobrir quem está no salão.

**O que esconde.** Quem não foi convidado não aparece em nenhum dos três papéis. A cozinheira, a pessoa da limpeza e o músico estão na festa e fora da tabela. Todo catálogo tem uma regra de entrada, e o que fica fora dela some das decisões. A parte sobre o que dá errado volta a isso com nomes reais.

# preveja
## A célula vazia é o erro de leitura mais caro
Veja de novo a matriz da Jatobá. A linha **aluno** tem uma célula em branco sob Transporte. Quase todo mundo lê "Transporte não cria aluno". O papel não diz isso. Ele diz que ninguém escreveu nada ali.

Raymond Reiter separou as duas leituras em 1977, para bancos de dados. Na **suposição de mundo fechado**, o que não está escrito é tomado como falso. Na **suposição de mundo aberto**, o que não está escrito é desconhecido, e só vale o que pode ser demonstrado [@reiter1977, p. 1]. A primeira é cômoda quando o registro é completo por construção. A lista de passageiros de um avião é assim: quem não está nela não embarcou.

Um catálogo de aplicações quase nunca é completo por construção. Ler suas ausências como negativas é aplicar a regra do avião a uma lista de convidados que alguém fez de memória.

::: exemplo A mesma célula, três significados
**"Não."** Alguém perguntou ao time do Transporte, e a resposta foi não.

**"Não sabemos."** A pergunta não foi feita.

**"Não se aplica."** O Transporte foi desligado em março, e a coluna ainda está ali.

Um ponto na grade serve para os três. Três sinais diferentes custam a mesma tinta.
:::

A tese de Simon Razniewski, defendida em Bolzano, no norte da Itália, nasceu desse problema, e em uma rede de escolas de verdade. A província reunia em um banco central os dados que as escolas enviavam, por caminhos variados, e era comum faltar parte deles quando alguém tirava um relatório [@razniewski2014, p. 9]. A história que abre o trabalho é inventada pelo autor e instrutiva: uma gestora vê as notas máximas em matemática caírem 37%, assusta-se, e descobre que as notas ainda não tinham chegado [@razniewski2014, p. 11-12].

A solução dele é registrar, ao lado dos dados, **declarações de completude**: "os alunos do ensino médio estão todos aqui". Com elas, um programa consegue dizer se a resposta de uma consulta é confiável ou parcial. Um arquiteto pode copiar a ideia sem programa nenhum. Escreva, em cima da matriz: "completa para Matrícula, Merenda e Biblioteca, em 14 de março; Transporte não respondeu".

## A lista escondeu o conflito, e a intuição não reclamou
A segunda previsão errada é a que a aula provoca. Diante de quatro nomes, a maioria não sente falta de nada. A lista parece completa porque ela é bem formada: todas as linhas estão preenchidas. O que falta é uma dimensão inteira, e uma dimensão que falta não deixa buraco.

Há uma conta que mostra o tamanho do que a lista não diz. Quatro aplicações e cinco dados formam 20 células. Cada célula pode ser "cria" ou "não cria". São $2^{20}$, ou 1.048.576 matrizes possíveis. Suponha que você saiba, pelas listas, que toda aplicação cria algo e que todo dado é criado por alguém. Ainda sobram 693.601 matrizes compatíveis com o que você sabe. Em uma delas, cada dado tem uma origem. Em outra, todos têm quatro.

## Grade ou desenho: as pessoas leem melhor o quê?
A terceira previsão comum é "um desenho é sempre mais claro". Ela foi testada muitas vezes, com resultados que dependem da pergunta.

Mershack Okoe, Radu Jianu e Stephen Kobourov puseram pessoas recrutadas pela internet diante de uma rede real com 258 pontos e 1.090 ligações. Cerca de 50 pessoas viram cada formato. Em dez tarefas sobre caminhos e vizinhos, o diagrama teve mais acertos em cinco e menos em duas. Em quatro tarefas sobre grupos, empate, com uma exceção a favor da matriz [@okoe2017, p. 2 e 8]. O estudo anterior mais citado, de Ghoniem e colegas, tinha concluído quase o contrário para redes grandes e densas: a matriz ganhava em todas as tarefas testadas, e o diagrama só levava vantagem em redes pequenas e esparsas, em tarefas de ligação. É assim que Okoe e colegas o resumem [@okoe2017, p. 3].

As duas pesquisas usaram grades em que linhas e colunas são as mesmas coisas. A matriz da Jatobá tem aplicações de um lado e dados do outro, e o seu desenho natural são duas fileiras com linhas no meio. Moataz Abdelaal e colegas compararam esse formato com os outros dois, com 150 pessoas, em redes de 500 pontos para as tarefas de visão geral. O desenho em duas fileiras ajudou a ver a estrutura geral. A matriz foi a mais confiável no conjunto das tarefas [@abdelaal2022, p. 1-2].

| A pergunta é | Prefira | Por quê |
|---|---|---|
| Quem mais toca neste dado? | Matriz | A resposta está em uma linha |
| Que grupos existem? | Matriz com linhas e colunas reordenadas | Os blocos aparecem |
| Por onde o dado passa até chegar aqui? | Diagrama | Seguir caminho em grade cansa |
| Isto está muito ou pouco ligado? | Matriz, sobretudo se for denso | As linhas do desenho se cobrem |
| Como explico em dois minutos? | Diagrama com poucas caixas | A história tem começo e fim |

::: limite Até onde levar esses experimentos
As pessoas eram voluntárias pagas da internet, sem relação com arquitetura. Das 240 recrutadas por Abdelaal e colegas, 150 passaram nos filtros de atenção [@abdelaal2022, p. 9]. As redes eram sintéticas ou de ingredientes de cozinha. Ninguém tinha interesse no resultado. Em uma reunião de verdade, quem lê a matriz também defende o próprio sistema, e isso nenhum desses estudos mediu.
:::

## O que as organizações mantêm de fato
Pergunte a um grupo de arquitetas que artefatos uma empresa madura tem, e a resposta costuma vir do manual. Nas 27 organizações de Kotusev, inventários apareceram em 11, portfólios que ligam sistemas a capacidades em 7, desenhos de paisagem em 15 [@kotusev2019, p. 107-108]. Mais da metade não tinha inventário mantido pela arquitetura. E nenhuma tinha uma descrição completa do estado atual; tinham recortes práticos [@kotusev2019, p. 111].

O declarado também não previu o praticado. Cinco das organizações constavam da lista oficial de usuárias do TOGAF, outras diziam usá-lo como base, outras não usavam arcabouço nenhum. O autor não encontrou diferença clara no conjunto de artefatos [@kotusev2019, p. 113]. Se você previu "quem adota o método tem os artefatos do método", a amostra discorda.

# rodar
## Uma tarde para montar a matriz que responde a uma pergunta
A equipe da Jatobá não começou pela planilha. Começou pela frase da direção: "de onde sai o cadastro de aluno?". Este é o roteiro que ela seguiu, com os tempos que a aula sugere.

1. **Escreva a decisão (10 min).** "Escolher uma única origem para o cadastro de aluno até junho." Se ninguém consegue completar "vamos escolher...", pare aqui.
2. **Escolha os dois lados da grade (10 min).** A decisão fala de aplicações e de dados. Fornecedores, servidores e pessoas ficam para outra matriz.
3. **Escolha o verbo da célula (15 min).** "Usa" é vago. A Jatobá escolheu "cria", porque a decisão é sobre origem. Um verbo diferente produz outra matriz.
4. **Corte as linhas (15 min).** Entram os dados que a decisão toca, de cinco a quinze. "Todos os dados" é a maneira mais segura de não terminar.
5. **Pergunte a quem opera (60 min).** Uma conversa de quinze minutos por aplicação, com quem digita, e não com quem comprou.
6. **Marque os três estados (10 min).** Sim, não e sem resposta, com a data.
7. **Leia por linha, depois por coluna (20 min).** Linha com duas origens é conflito. Linha sem origem é dado órfão. Coluna vazia é aplicação sem papel, ou pergunta que ninguém fez.
8. **Decida e escreva o que faria mudar de ideia (20 min).** O registro da escolha é assunto de [aula:adr].

O passo 5 é o que mais pesa. Ehrensperger e colegas ouviram 26 especialistas em arquitetura corporativa sobre como a informação é coletada. O desafio mais citado, por 26,9% deles, foi o de recursos: a coleta manual consome tempo, e as equipes acabam recolhendo só o que julgam mais importante [@ehrensperger2020, p. 8]. O roteiro faz esse corte antes, às claras, em vez de deixá-lo acontecer por cansaço.

## O cruzamento com os três estados, em uma folha
A tabela abaixo refaz a matriz com duas mudanças. Cada aplicação tem um código, para o nome poder variar. E apareceu uma quinta aplicação, o Portal, para a qual ninguém respondeu.

| Aplicação | Aluno | Endereço |
|---|---|---|
| A1, Matrícula | cria | cria |
| A2, Merenda | cria | não cria |
| A3, Biblioteca | cria | não cria |
| A4, Transporte | não cria | não cria |
| A5, Portal | sem resposta | sem resposta |

Agora conte cada coluna duas vezes. Na primeira, só as casas "cria": é o mínimo de origens. Na segunda, some as casas "sem resposta": é o máximo, se todas elas forem "cria".

| Dado | Mínimo | Máximo | A quem perguntar |
|---|---|---|---|
| Aluno | 3 | 3 + 1 = 4 | Portal |
| Endereço | 1 | 1 + 1 = 2 | Portal |

Leia as duas colunas do meio como um intervalo. O dado **aluno** tem no mínimo 3 origens e no máximo 4. O dado **endereço** tem entre 1 e 2. A decisão sobre **aluno** pode ser tomada hoje: com 3 ou com 4, há conflito. A decisão sobre **endereço** não pode: se o Portal também cria endereço, o caso muda de figura.

Repare na ordem do trabalho. Primeiro se escrevem todos os pares possíveis, com todas as aplicações do catálogo. Só depois se procuram as respostas. É isso que separa a matriz da lista de ligações: quem começa pelas respostas recebidas deixa o Portal de fora, em silêncio, e o intervalo vira um número falso.

::: experimento Mude uma casa e preveja antes de contar
Copie a primeira tabela em um papel ou em uma planilha. Troque a casa de Transporte e aluno para "sem resposta". O mínimo não muda, e o máximo sobe para 5. Depois acrescente uma coluna, **rota**, criado só pelo Transporte. A quantas aplicações será preciso perguntar? Às outras quatro, porque ninguém disse nada sobre elas.
:::

## Quantas aplicações faltam na lista? Duas listas incompletas respondem
Um catálogo tem um defeito que ele mesmo não mostra: o que falta. A ecologia resolveu um problema parecido, contar peixes em um lago sem esvaziá-lo. Pesca-se, marca-se, devolve-se, pesca-se de novo, e a fração de marcados na segunda vez diz algo sobre o total. Os institutos de estatística usam a mesma conta para estimar quantas pessoas ficaram fora de dois cadastros. O manual de métodos do instituto holandês a descreve com as condições que ela exige [@cbs2026, p. 4].

Suponha que a tecnologia da Jatobá liste 90 aplicações e o financeiro, pelos contratos, liste 70. As duas têm 45 em comum. Os números são inventados. Então 45 estão só na lista da tecnologia, 25 só na do financeiro, e 115 foram vistas por alguém.

$$ \hat m = \frac{n_{A}\, n_{B}}{n_{AB}} = \frac{45 \times 25}{45} = 25 $$

Aqui $n_A$ é quantas estão só na primeira lista, $n_B$ só na segunda, e $n_{AB}$ nas duas. O resultado estima as que não estão em **nenhuma**. O total seria perto de 140. A correção de Chapman, recomendada para amostras pequenas, soma 1 ao denominador e dá 24,5 [@cbs2026, p. 4].

```svg alt="Dois círculos que se cruzam dentro de uma moldura tracejada: 45 só na lista da tecnologia, 45 nas duas, 25 só na do financeiro, e fora dos círculos cerca de 25 que nenhuma lista viu" legenda="Cada círculo é uma lista. O espaço entre os círculos e a moldura é o que falta, e a conta o estima a partir do tamanho do cruzamento. Se o cruzamento estiver errado, a estimativa também estará."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><circle cx="150" cy="140" r="98" fill="#6aaeff" fill-opacity=".22" stroke="#6aaeff" stroke-width="2.5"/><circle cx="260" cy="140" r="98" fill="#34d399" fill-opacity=".22" stroke="#34d399" stroke-width="2.5"/><rect x="6" y="6" width="388" height="268" rx="14" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="7 6"/><text x="108" y="136" font-size="26" text-anchor="middle" fill="#e6edf3" font-weight="700">45</text><text x="205" y="136" font-size="26" text-anchor="middle" fill="#facc15" font-weight="700">45</text><text x="302" y="136" font-size="26" text-anchor="middle" fill="#e6edf3" font-weight="700">25</text><text x="104" y="160" font-size="15" text-anchor="middle" fill="#6aaeff">tecnologia</text><text x="205" y="160" font-size="15" text-anchor="middle" fill="#facc15">nas duas</text><text x="308" y="160" font-size="15" text-anchor="middle" fill="#34d399">financeiro</text><text x="20" y="262" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">nenhuma lista viu: cerca de 25</text></svg>
```

A conta tem quatro condições, e um catálogo de empresa costuma violar pelo menos duas [@cbs2026, p. 4-6].

**As listas precisam ser independentes.** Se a tecnologia aprendeu metade dos nomes lendo os contratos do financeiro, a interseção cresce por cópia. A estimativa do que falta encolhe, e a empresa se tranquiliza à toa. O manual observa que essa dependência é muito comum, porque entrar em um cadastro leva a entrar no outro.

**Os nomes precisam casar.** Suponha que 5 das 45 comuns estejam escritas de maneiras diferentes e contem como distintas. A interseção cai para 40, as exclusivas sobem para 50 e 30, e a estimativa do que falta salta de 25 para 37,5. O total vai de 140 para 157,5. O erro de ortografia inventou aplicações.

**Toda aplicação precisa ter alguma chance de aparecer.** A planilha que uma professora mantém em casa não está em contrato nem em servidor. Nenhuma das listas a pescaria, e a conta não a inclui.

Os dois primeiros desvios empurram para lados opostos. Por isso o número serve como ordem de grandeza e como argumento, e não como medida. "Vimos 115 e provavelmente há mais de 130" muda uma reunião em que alguém acabou de dizer que o levantamento está pronto.

::: limite De quem é esta aplicação do método
O método e as condições são do manual estatístico. Usá-lo para contar sistemas de uma empresa é proposta desta aula. Não encontramos, nesta busca, um estudo que o tenha validado em catálogos de arquitetura.
:::

## Quando a matriz se paga
A última conta do lado prático é a mais curta. Manter um artefato custa horas. Ele rende quando muda uma decisão para melhor. Chame de $c$ o custo por ano, de $n$ o número de decisões por ano em que alguém o consulta, de $p$ a chance de a consulta mudar a escolha e de $g$ o que se ganha quando ela muda. O artefato se paga se

$$ n \cdot p \cdot g > c $$

Na Jatobá, com números inventados: Lia gasta 60 horas por ano. A matriz é aberta em 10 decisões. Ela muda uma em cada cinco. Cada mudança evita, em média, 50 horas de correção de cadastro. São $10 \times 0{,}2 \times 50 = 100$ horas, contra 60. Vale. Se as decisões caírem para cinco por ano, são 50 contra 60, e deixa de valer.

O número mais difícil é $p$. Uma pergunta ajuda: nas últimas decisões em que alguém abriu a matriz, o que a pessoa teria feito sem ela? Se a resposta é sempre "a mesma coisa", $p$ é zero, e nenhum $n$ salva o artefato. Consultar muito um documento que nunca muda nada é um hábito caro. A teoria por trás dessa desigualdade, o valor da informação, abre a próxima aula, [aula:medirea].

O cálculo tem um ponto cego conhecido. Os artefatos de proteção são abertos raramente e valem muito em um único dia. Com $n$ perto de zero e $g$ enorme, a conta depende de um produto entre dois números que ninguém sabe estimar bem. Nesses casos, decida pelo pior dano aceitável, e não pela média.

# linhas
## O que se perde ao passar de uma forma para outra
As três formas guardam a mesma relação, com uma ressalva que muda a rotina de quem mantém os arquivos.

::: teorema As listas não determinam a matriz, e a relação não determina as listas
**(a)** Conhecer $A$ e $D$ não permite saber $R$, se os dois conjuntos não forem vazios. **(b)** Conhecer os pares de $R$ permite recuperar $A$ e $D$ se, e somente se, todo elemento de $A$ e todo elemento de $D$ participar de pelo menos um par.
:::

::: demonstracao
**(a)** Se $A$ tem $m$ elementos e $D$ tem $n$, há $mn$ pares possíveis e $2^{mn}$ relações. Com $mn \ge 1$ existem pelo menos duas: a vazia e a que tem todos os pares. As duas têm as mesmas listas.

**(b)** De $R$ se recuperam exatamente os elementos que aparecem em algum par. Se todos aparecem, a lista recuperada é a lista inteira. Se algum elemento não aparece em nenhum par, ele não está em $R$ de forma alguma, e nada em $R$ permite saber que existe.
:::

A parte (a) justifica a matriz. A parte (b) justifica manter os catálogos mesmo depois que a matriz existe. Uma aplicação sem nenhuma ligação é justamente a que alguém gostaria de discutir: ou é candidata à aposentadoria, ou é um buraco no levantamento. Se a empresa guarda os pares e joga as listas fora, ela some.

O diagrama padece do mesmo mal, com um agravante. Uma caixa solta, sem setas, parece erro de desenho, e a primeira coisa que alguém faz é apagá-la para limpar a figura.

## Duas matrizes certas podem dar uma conclusão falsa
Depois da primeira matriz vem a tentação de encadear. Sabemos que aplicação usa que dado. Sabemos que processo usa que dado. Multiplicando uma pela outra, saberíamos que aplicação apoia que processo.

Não saberíamos. Veja a Jatobá: o Transporte lê o cadastro de aluno, por causa do endereço. O processo "controlar alergias" usa o cadastro de aluno, por causa da ficha de saúde. A composição conclui que o Transporte apoia o controle de alergias, e isso é falso.

::: teorema Três pares não fazem um trio
Existem duas relações diferentes entre aplicação, dado e processo que têm exatamente as mesmas três matrizes de dois lados.
:::

::: demonstracao
Tome duas aplicações, dois dados e dois processos, cada um numerado 0 e 1. Seja $P$ o conjunto dos trios cuja soma é par e $I$ o dos trios cuja soma é ímpar. Cada um tem quatro trios, e os dois não têm nenhum em comum. Escolha agora quaisquer dois valores, por exemplo a aplicação $a$ e o dado $d$. Existe um único processo $p$ que torna $a+d+p$ par, e um único que a torna ímpar. Logo o par $(a, d)$ aparece na projeção de $P$ e na de $I$. O mesmo vale para os outros dois tipos de par. As três matrizes de $P$ e as três de $I$ são iguais: todas cheias.
:::

A consequência é prática. Se a decisão depende de um trio ("que aplicação cria que dado **em que processo**?"), pergunte pelo trio. Uma maneira barata é pôr o terceiro elemento dentro da célula: em vez de um "C", escreva "C, na matrícula". A tabela continua legível até a célula ter duas ou três palavras.

A composição continua útil como **lista de suspeitas**. Ela nunca esquece um apoio que passe por um dado registrado, e inventa alguns. Serve para decidir a quem perguntar, e não para responder.

## Quantas ligações cabem em um desenho sem que as linhas se cruzem
A matriz cresce com calma: dez aplicações e dez dados são cem células, estejam elas cheias ou vazias. O diagrama tem um limite que não depende de quem desenha.

::: teorema Um limite para o desenho em duas famílias de caixas
Se um diagrama liga aplicações a dados, tem $V \ge 3$ caixas ao todo e mais de $2V - 4$ ligações, então qualquer desenho dele no papel tem linhas que se cruzam.
:::

::: demonstracao
Suponha um desenho sem cruzamentos e, para o caso mais apertado, com tudo conectado. Ele divide o papel em $R$ regiões, contando a de fora. A fórmula de Euler diz que $V - E + R = 2$, em que $E$ é o número de ligações. Toda ligação vai de uma aplicação a um dado, então qualquer volta fechada tem um número par de lados, e no mínimo quatro. Cada região é cercada por pelo menos quatro lados, e cada ligação é lado de no máximo duas regiões. Logo $4R \le 2E$, isto é, $R \le E/2$. Pondo na fórmula, $2 = V - E + R \le V - E/2$, e daí $E \le 2V - 4$. Se o desenho tiver partes soltas, ligá-las aumentaria $E$ sem criar cruzamento, e o limite continua valendo.
:::

Três aplicações que tocam, cada uma, os mesmos três dados dão 6 caixas e 9 ligações. O limite é 8. Não existe maneira de desenhar isso sem cruzar. Com dez aplicações e dez dados, o limite é 36 ligações, para cem pares possíveis.

O teorema não diz que cruzamento impede a leitura. Ele diz quando a briga com a ferramenta de desenho está perdida. Se a equipe passou uma tarde afastando caixas para desembaraçar linhas, conte $E$ e $V$ antes de continuar. Acima do limite, há duas saídas honestas: volte à grade, ou corte o assunto até caber. Um desenho para explicar o caminho do endereço usa quatro caixas, e as outras vinte ficam no arquivo de onde ele saiu.

## Trocar a ordem das linhas é uma análise, e não uma arrumação
A ordem das linhas e das colunas não faz parte da relação. Pode-se embaralhar tudo sem mudar um único par. É o que torna a matriz uma ferramenta de descoberta: entre as muitas ordens possíveis, algumas mostram o que as outras escondem.

```svg alt="Duas grades com os mesmos doze pontos. Na de cima os pontos estão espalhados. Na de baixo formam um bloco da merenda, um da secretaria e um do transporte, que se tocam na coluna do endereço" legenda="Colunas: aluno, turma, endereço, rota, cardápio e estoque. As duas grades dizem a mesma coisa. Só a de baixo mostra a merenda separada e o endereço como ponte entre secretaria e transporte."
<svg viewBox="0 0 400 414" font-family="system-ui"><rect width="400" height="414" fill="#0f1419"/><text x="14" y="24" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Na ordem da entrevista</text><text x="168" y="50" font-size="15" text-anchor="middle" fill="#a9b7c6">card</text><text x="209" y="50" font-size="15" text-anchor="middle" fill="#a9b7c6">alun</text><text x="250" y="50" font-size="15" text-anchor="middle" fill="#a9b7c6">rota</text><text x="291" y="50" font-size="15" text-anchor="middle" fill="#a9b7c6">esto</text><text x="332" y="50" font-size="15" text-anchor="middle" fill="#a9b7c6">turm</text><text x="373" y="50" font-size="15" text-anchor="middle" fill="#a9b7c6">ende</text><text x="142" y="76" font-size="15" text-anchor="end" fill="#e6edf3">traçar rotas</text><circle cx="168" cy="71" r="2" fill="#64748b"/><circle cx="209" cy="71" r="2" fill="#64748b"/><circle cx="250" cy="71" r="8" fill="#facc15"/><circle cx="291" cy="71" r="2" fill="#64748b"/><circle cx="332" cy="71" r="2" fill="#64748b"/><circle cx="373" cy="71" r="8" fill="#facc15"/><text x="142" y="100" font-size="15" text-anchor="end" fill="#e6edf3">servir merenda</text><circle cx="168" cy="95" r="8" fill="#facc15"/><circle cx="209" cy="95" r="2" fill="#64748b"/><circle cx="250" cy="95" r="2" fill="#64748b"/><circle cx="291" cy="95" r="8" fill="#facc15"/><circle cx="332" cy="95" r="2" fill="#64748b"/><circle cx="373" cy="95" r="2" fill="#64748b"/><text x="142" y="124" font-size="15" text-anchor="end" fill="#e6edf3">matricular</text><circle cx="168" cy="119" r="2" fill="#64748b"/><circle cx="209" cy="119" r="8" fill="#facc15"/><circle cx="250" cy="119" r="2" fill="#64748b"/><circle cx="291" cy="119" r="2" fill="#64748b"/><circle cx="332" cy="119" r="8" fill="#facc15"/><circle cx="373" cy="119" r="8" fill="#facc15"/><text x="142" y="148" font-size="15" text-anchor="end" fill="#e6edf3">comprar comida</text><circle cx="168" cy="143" r="8" fill="#facc15"/><circle cx="209" cy="143" r="2" fill="#64748b"/><circle cx="250" cy="143" r="2" fill="#64748b"/><circle cx="291" cy="143" r="8" fill="#facc15"/><circle cx="332" cy="143" r="2" fill="#64748b"/><circle cx="373" cy="143" r="2" fill="#64748b"/><text x="142" y="172" font-size="15" text-anchor="end" fill="#e6edf3">emprestar livros</text><circle cx="168" cy="167" r="2" fill="#64748b"/><circle cx="209" cy="167" r="8" fill="#facc15"/><circle cx="250" cy="167" r="2" fill="#64748b"/><circle cx="291" cy="167" r="2" fill="#64748b"/><circle cx="332" cy="167" r="2" fill="#64748b"/><circle cx="373" cy="167" r="2" fill="#64748b"/><text x="142" y="196" font-size="15" text-anchor="end" fill="#e6edf3">montar turmas</text><circle cx="168" cy="191" r="2" fill="#64748b"/><circle cx="209" cy="191" r="8" fill="#facc15"/><circle cx="250" cy="191" r="2" fill="#64748b"/><circle cx="291" cy="191" r="2" fill="#64748b"/><circle cx="332" cy="191" r="8" fill="#facc15"/><circle cx="373" cy="191" r="2" fill="#64748b"/><text x="14" y="222" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Depois de juntar as parecidas</text><rect x="149" y="256" width="79" height="50" rx="6" fill="#34d399" fill-opacity=".18" stroke="#34d399" stroke-width="2"/><rect x="231" y="305" width="79" height="72" rx="6" fill="#6aaeff" fill-opacity=".18" stroke="#6aaeff" stroke-width="2"/><rect x="313" y="353" width="79" height="48" rx="6" fill="#c084fc" fill-opacity=".18" stroke="#c084fc" stroke-width="2"/><text x="168" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">card</text><text x="209" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">esto</text><text x="250" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">turm</text><text x="291" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">alun</text><text x="332" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">ende</text><text x="373" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">rota</text><text x="142" y="274" font-size="15" text-anchor="end" fill="#e6edf3">servir merenda</text><circle cx="168" cy="269" r="8" fill="#facc15"/><circle cx="209" cy="269" r="8" fill="#facc15"/><circle cx="250" cy="269" r="2" fill="#64748b"/><circle cx="291" cy="269" r="2" fill="#64748b"/><circle cx="332" cy="269" r="2" fill="#64748b"/><circle cx="373" cy="269" r="2" fill="#64748b"/><text x="142" y="298" font-size="15" text-anchor="end" fill="#e6edf3">comprar comida</text><circle cx="168" cy="293" r="8" fill="#facc15"/><circle cx="209" cy="293" r="8" fill="#facc15"/><circle cx="250" cy="293" r="2" fill="#64748b"/><circle cx="291" cy="293" r="2" fill="#64748b"/><circle cx="332" cy="293" r="2" fill="#64748b"/><circle cx="373" cy="293" r="2" fill="#64748b"/><text x="142" y="322" font-size="15" text-anchor="end" fill="#e6edf3">emprestar livros</text><circle cx="168" cy="317" r="2" fill="#64748b"/><circle cx="209" cy="317" r="2" fill="#64748b"/><circle cx="250" cy="317" r="2" fill="#64748b"/><circle cx="291" cy="317" r="8" fill="#facc15"/><circle cx="332" cy="317" r="2" fill="#64748b"/><circle cx="373" cy="317" r="2" fill="#64748b"/><text x="142" y="346" font-size="15" text-anchor="end" fill="#e6edf3">montar turmas</text><circle cx="168" cy="341" r="2" fill="#64748b"/><circle cx="209" cy="341" r="2" fill="#64748b"/><circle cx="250" cy="341" r="8" fill="#facc15"/><circle cx="291" cy="341" r="8" fill="#facc15"/><circle cx="332" cy="341" r="2" fill="#64748b"/><circle cx="373" cy="341" r="2" fill="#64748b"/><text x="142" y="370" font-size="15" text-anchor="end" fill="#e6edf3">matricular</text><circle cx="168" cy="365" r="2" fill="#64748b"/><circle cx="209" cy="365" r="2" fill="#64748b"/><circle cx="250" cy="365" r="8" fill="#facc15"/><circle cx="291" cy="365" r="8" fill="#facc15"/><circle cx="332" cy="365" r="8" fill="#facc15"/><circle cx="373" cy="365" r="2" fill="#64748b"/><text x="142" y="394" font-size="15" text-anchor="end" fill="#e6edf3">traçar rotas</text><circle cx="168" cy="389" r="2" fill="#64748b"/><circle cx="209" cy="389" r="2" fill="#64748b"/><circle cx="250" cy="389" r="2" fill="#64748b"/><circle cx="291" cy="389" r="2" fill="#64748b"/><circle cx="332" cy="389" r="8" fill="#facc15"/><circle cx="373" cy="389" r="8" fill="#facc15"/></svg>
```

As duas grades têm os mesmos doze pares, entre seis processos e seis dados da Jatobá. Na de baixo aparecem um bloco da merenda, isolado, um bloco da secretaria e uma ponta do transporte, presa à secretaria pelo endereço. A primeira ordem é a da entrevista. A segunda foi escolhida para juntar marcas vizinhas.

Existe medida para isso. A **medida de eficácia** soma, para todas as células vizinhas na horizontal e na vertical, o produto dos seus valores; quanto mais marcas encostadas, maior a soma [@zhu2024, p. 2]. Na grade de cima ela vale 2. Na de baixo, 12. Nenhuma ordem dos mesmos pares passa disso; conferimos todas.

$$ ME = \sum_{i,j} m_{ij}\, m_{i+1,j} + \sum_{i,j} m_{ij}\, m_{i,j+1} $$

A primeira soma só depende da ordem das linhas, e a segunda, só da ordem das colunas. Por isso dá para procurar uma de cada vez. Mesmo assim, o número de ordens cresce depressa: seis linhas têm 720, e quinze têm mais de um trilhão. Programas usam atalhos. Uma pessoa com papel quadriculado resolve quinze linhas em uma tarde, movendo as parecidas para perto.

O bloco é a pergunta de volta à origem, a análise de afinidade. Ele sugere onde um sistema pode começar e acabar. A marca fora do bloco é ainda mais útil: o endereço, criado na matrícula e usado nas rotas, é a ligação que vai precisar de contrato entre dois times.

::: limite O bloco sugere, e não prova
O desenho depende dos pares que você incluiu e do verbo da célula. Com "lê" em vez de "cria ou mantém", quase tudo usa aluno e os blocos se fundem. E um algoritmo sempre devolve alguma ordem bonita, inclusive para marcas postas ao acaso. Antes de cortar um sistema por causa de um bloco, embaralhe as marcas, reordene de novo e veja se a figura falsa convence você do mesmo jeito.
:::

## Cada coluna precisa pagar o próprio aluguel
O modelo da Jatobá começou com 34 colunas por aplicação, vindas de uma ferramenta. Lia, que cuida da matriz, cortou para nove. O critério foi a pergunta da biblioteconomia: qual tarefa de qual pessoa este campo atende?

| Campo | Tarefa e pessoa | Decisão que ele muda | O que obriga a rever |
|---|---|---|---|
| Código | Identificar; todos | Nenhuma sozinho; sustenta os cruzamentos | Nunca muda |
| Nome e apelidos | Achar; atendimento | Para quem encaminhar o chamado | Mudança de marca |
| Para que serve, em uma frase | Escolher; compras | Comprar outro ou usar este | Contrato novo |
| Quem responde | Obter; todos | A quem perguntar | Saída da pessoa |
| Situação | Escolher; projetos | Pode ligar algo novo a ele? | Decisão de aposentar |
| Fim do contrato | Escolher; compras | Renovar ou trocar | Aditivo |
| Dados pessoais? | Identificar; encarregada de dados | Entra no registro da lei | Campo novo em formulário |
| O que para se ele parar | Escolher; direção | Ordem de recuperação | Incidente |
| Conferido em, por quem | Todos | Quanto confiar | Cada conferência |

O corte tem custo. "Linguagem de programação" saiu, e um dia alguém vai perguntar. A resposta de Lia: quando a decisão existir, a coluna volta, preenchida para as aplicações que ela toca.

A última linha merece destaque. A data de conferência é o único campo que fala do catálogo, e não da aplicação. Sem ela, uma linha certa e uma linha de 2019 têm a mesma aparência.

## Quanto da lista ainda é verdade, e o que conferir primeiro
Um catálogo envelhece célula a célula. A engenharia da web estudou um problema com a mesma forma: um buscador guarda cópias de páginas que mudam sem avisar, e tem um número limitado de visitas para fazer. A suposição comum nessa literatura é que cada página muda ao acaso, a uma taxa média própria [@avrachenkov2020, p. 3]. Vale emprestá-la.

Se um campo muda $\lambda$ vezes por ano em média, e você o confere $f$ vezes por ano, em intervalos iguais, a fração do tempo em que o catálogo está certo é

$$ F(f) = \frac{f}{\lambda}\left(1 - e^{-\lambda/f}\right) $$

::: demonstracao De onde vem a fórmula
Logo depois da conferência, o campo está certo. Passado um tempo $t$, a chance de não ter havido mudança é $e^{-\lambda t}$. O intervalo entre conferências dura $1/f$. A média de $e^{-\lambda t}$ nesse intervalo é $f \int_0^{1/f} e^{-\lambda t}\,dt$, que dá a expressão acima.
:::

Uma conferência por ano, de um campo que muda em média uma vez por ano, deixa o catálogo certo em 63% do tempo. Se o campo muda quatro vezes por ano, 25%.

Agora a pergunta de quem tem uma pessoa e pouco tempo. Quatro campos mudam 0,2, 1, 4 e 12 vezes por ano: o responsável, a situação, a lista de integrações e a versão instalada. Há quatro conferências por ano para dividir entre eles. Os números são inventados. A intuição manda conferir mais o que muda mais.

```svg alt="Três conjuntos de quatro barras. Na proporção das mudanças, todas em 23%. Em partes iguais, 91, 63, 25 e 8%. Na melhor divisão, 87, 72, 41 e 0%" legenda="Cada barra diz em quanto do tempo o campo está certo, com quatro conferências por ano para os quatro. Compare as médias à direita. A melhor divisão desiste do campo que muda doze vezes por ano. Números inventados."
<svg viewBox="0 0 400 388" font-family="system-ui"><rect width="400" height="388" fill="#0f1419"/><text x="14" y="30" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Na proporção das mudanças</text><text x="386" y="30" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">média 23%</text><rect x="26" y="94.03999999999999" width="70" height="11.96" rx="3" fill="#fb8b8b" fill-opacity=".75"/><text x="61" y="90.03999999999999" font-size="15" text-anchor="middle" fill="#e6edf3">23%</text><rect x="118" y="94.03999999999999" width="70" height="11.96" rx="3" fill="#fb8b8b" fill-opacity=".75"/><text x="153" y="90.03999999999999" font-size="15" text-anchor="middle" fill="#e6edf3">23%</text><rect x="210" y="94.03999999999999" width="70" height="11.96" rx="3" fill="#fb8b8b" fill-opacity=".75"/><text x="245" y="90.03999999999999" font-size="15" text-anchor="middle" fill="#e6edf3">23%</text><rect x="302" y="94.03999999999999" width="70" height="11.96" rx="3" fill="#fb8b8b" fill-opacity=".75"/><text x="337" y="90.03999999999999" font-size="15" text-anchor="middle" fill="#e6edf3">23%</text><path d="M14 107H386" stroke="#64748b" stroke-width="1.5"/><text x="14" y="142" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Partes iguais</text><text x="386" y="142" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">média 47%</text><rect x="26" y="170.68" width="70" height="47.32" rx="3" fill="#6aaeff" fill-opacity=".75"/><text x="61" y="166.68" font-size="15" text-anchor="middle" fill="#e6edf3">91%</text><rect x="118" y="185.24" width="70" height="32.76" rx="3" fill="#6aaeff" fill-opacity=".75"/><text x="153" y="181.24" font-size="15" text-anchor="middle" fill="#e6edf3">63%</text><rect x="210" y="205.0" width="70" height="13.0" rx="3" fill="#6aaeff" fill-opacity=".75"/><text x="245" y="201.0" font-size="15" text-anchor="middle" fill="#e6edf3">25%</text><rect x="302" y="213.84" width="70" height="4.16" rx="3" fill="#6aaeff" fill-opacity=".75"/><text x="337" y="209.84" font-size="15" text-anchor="middle" fill="#e6edf3">8%</text><path d="M14 219H386" stroke="#64748b" stroke-width="1.5"/><text x="14" y="254" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Melhor divisão</text><text x="386" y="254" font-size="16" text-anchor="end" fill="#e6edf3" font-weight="700">média 50%</text><rect x="26" y="284.76" width="70" height="45.24" rx="3" fill="#34d399" fill-opacity=".75"/><text x="61" y="280.76" font-size="15" text-anchor="middle" fill="#e6edf3">87%</text><rect x="118" y="292.56" width="70" height="37.44" rx="3" fill="#34d399" fill-opacity=".75"/><text x="153" y="288.56" font-size="15" text-anchor="middle" fill="#e6edf3">72%</text><rect x="210" y="308.68" width="70" height="21.32" rx="3" fill="#34d399" fill-opacity=".75"/><text x="245" y="304.68" font-size="15" text-anchor="middle" fill="#e6edf3">41%</text><rect x="302" y="328" width="70" height="2" rx="3" fill="#34d399" fill-opacity=".75"/><text x="337" y="324" font-size="15" text-anchor="middle" fill="#e6edf3">0%</text><path d="M14 331H386" stroke="#64748b" stroke-width="1.5"/><text x="61" y="356" font-size="15" text-anchor="middle" fill="#a9b7c6">responsável</text><text x="61" y="376" font-size="15" text-anchor="middle" fill="#a9b7c6">0,2 por ano</text><text x="153" y="356" font-size="15" text-anchor="middle" fill="#a9b7c6">situação</text><text x="153" y="376" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="245" y="356" font-size="15" text-anchor="middle" fill="#a9b7c6">integrações</text><text x="245" y="376" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="337" y="356" font-size="15" text-anchor="middle" fill="#a9b7c6">versão</text><text x="337" y="376" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text></svg>
```

A intuição é a pior das três. Dividir as visitas na proporção das mudanças deixa cada campo certo em 23% do tempo. Dividir por igual dá uma média de 47%. A melhor divisão dá 50%, e ela faz algo estranho: **abandona** a versão instalada, que muda doze vezes por ano, e usa o tempo dela nos outros três.

::: teorema Há campos que não vale a pena conferir à mão
Com um orçamento fixo de conferências e pesos iguais, a divisão que maximiza a média de $F$ dá zero visita a todo campo cuja taxa $\lambda$ passe de certo limite.
:::

::: demonstracao
O ganho de uma visita a mais é a derivada $F'(f) = \frac{1}{\lambda}\left(1 - e^{-x}\right) - \frac{x}{\lambda}e^{-x}$, com $x = \lambda/f$. Quando $f$ se aproxima de zero, $x$ cresce sem limite e $F'(f)$ se aproxima de $1/\lambda$. Quando $f$ cresce, $x$ diminui e $F'$ diminui, porque a derivada de $1 - e^{-x} - xe^{-x}$ em relação a $x$ é $xe^{-x}$, positiva. Logo $F$ é côncava, e o maior ganho possível de um campo é o da primeira visita, $1/\lambda$.

Na divisão ótima, todos os campos visitados têm o mesmo ganho marginal, $\mu$; se não tivessem, valeria mover uma visita do menor para o maior. Um campo com $1/\lambda \le \mu$ nunca alcança esse ganho e fica com zero.
:::

No exemplo, $\mu \approx 0{,}158$, e o limite é $1/0{,}158 \approx 6{,}3$ mudanças por ano. A versão instalada passa dele. A lição para o catálogo tem duas metades. O que muda depressa sai da conferência humana e vai para uma varredura automática, ou sai do catálogo. O que muda devagar parece não precisar de atenção e é onde a conferência rende mais.

::: limite Três cuidados com o modelo
Os pesos são iguais, e na vida real errar o responsável por um sistema de pagamento custa mais que errar o de um mural. Pesos mudam o limite, e não a ideia. A mudança ao acaso também falha quando tudo muda junto, em uma reorganização. E o modelo supõe que a conferência acerta sempre.
:::

## A lei brasileira pede um catálogo, e a maioria não o tinha
O artigo 37 da Lei Geral de Proteção de Dados manda que quem decide sobre o tratamento e quem o executa mantenham registro das operações que realizam, em especial quando a base for o legítimo interesse [@lgpd2018, art. 37]. É um catálogo por obrigação. A lei não diz o formato.

Em 2022, o Tribunal de Contas da União publicou o retrato de 382 organizações federais. Dessas, 82% não tinham um registro instituído que reunisse as características do tratamento de dados pessoais [@tcu2022]. A auditoria se baseou em respostas das próprias organizações. Uma autoavaliação costuma mostrar a casa mais arrumada do que está, o que torna o número mais incômodo.

O governo federal publicou um modelo de inventário para preencher a lacuna. Nadine D'Oliveira examinou esse modelo em dissertação na Universidade Federal da Bahia, comparando-o com os métodos de auditoria de informação. Encontrou um bom ponto de partida que pergunta pouco sobre o caminho da informação, os recursos de tecnologia, os serviços e, sobretudo, o custo e o valor do dado [@doliveira2024, p. 100-101]. Em termos desta aula: o modelo é um catálogo bem feito, e o que falta nele é a matriz.

A observação dela sobre valor é a mais fina. Sem perguntar quanto um dado vale para o serviço, o formulário registra que ele é coletado e não ajuda ninguém a decidir que deveria deixar de ser [@doliveira2024, p. 87]. O registro cumpre a lei e não muda nada.

# quebre
## Uma empresa procurou e não achou, e a resposta estava errada
O caso mais instrutivo sobre catálogos aconteceu em uma empresa de informações de crédito dos Estados Unidos, a Equifax, em 2017. A fonte principal é o relatório da equipe da maioria em uma comissão da Câmara dos Deputados daquele país, com documentos e depoimentos.

Em 8 de março, o governo avisou de uma falha crítica no Apache Struts, um componente de software. No dia 9, a equipe de vulnerabilidades mandou o aviso por correio eletrônico a mais de 400 pessoas, com prazo de 48 horas para corrigir [@equifax2018, p. 2 e 8]. No dia 15, a segurança passou uma varredura à procura do componente nos sistemas expostos. A varredura não achou nada [@equifax2018, p. 8].

O componente estava lá, em um portal de contestação construído sob medida, com raízes na década de 1970. Segundo o depoimento do chefe interino da segurança, a varredura olhou o diretório raiz, e o Struts estava em um subdiretório [@equifax2018, p. 29]. O aviso dependia de alguém saber que usava o componente. O executivo responsável pelo ambiente declarou que, na época do anúncio, nem sabia que o Struts rodava ali [@equifax2018, p. 74]. Os dados de 148 milhões de pessoas foram expostos [@equifax2018, p. 2].

```svg alt="Três pastas em escada. Uma lupa olha a primeira, a raiz. O ponto vermelho do componente está na terceira, dentro do portal. No alto, a frase nenhum componente encontrado" legenda="Leia da esquerda para a direita, descendo. A frase do alto é verdadeira para a pasta que a lupa olhou e falsa para a empresa. Os nomes das pastas são ilustrativos."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><path d="M24 70q0-6 6-6h22l8 9h70q6 0 6 6v29q0 6-6 6h-100q-6 0-6-6z" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="80" y="98" font-size="15" text-anchor="middle" fill="#e6edf3">raiz</text><path d="M144 146q0-6 6-6h22l8 9h70q6 0 6 6v29q0 6-6 6h-100q-6 0-6-6z" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="200" y="174" font-size="15" text-anchor="middle" fill="#e6edf3">apps</text><path d="M264 222q0-6 6-6h22l8 9h70q6 0 6 6v29q0 6-6 6h-100q-6 0-6-6z" fill="#17202c" stroke="#64748b" stroke-width="2"/><text x="320" y="250" font-size="15" text-anchor="middle" fill="#e6edf3">portal</text><path d="M80 114V165H140M200 190V241H260" fill="none" stroke="#94a3b8" stroke-width="2.5"/><circle cx="164" cy="82" r="17" fill="none" stroke="#34d399" stroke-width="5"/><path d="M176 94l16 16" stroke="#34d399" stroke-width="6" stroke-linecap="round"/><text x="200" y="34" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">“Nenhum componente encontrado”</text><text x="204" y="74" font-size="15" text-anchor="start" fill="#a9b7c6">a busca parou aqui</text><circle cx="376" cy="216" r="9" fill="#fb8b8b"/><text x="320" y="294" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">estava aqui</text></svg>
```

Olhe a varredura com os olhos de Reiter. O resultado "nenhum componente encontrado" tinha duas leituras: "não existe" ou "não existe onde olhei". A empresa ficou com a primeira. É a célula vazia da matriz, com consequência medida em milhões de pessoas.

O relatório traz outros três detalhes que um curso de arquitetura deveria guardar.

**Havia listas demais.** Segurança e tecnologia mantinham inventários separados e incompletos, e a chefe de segurança depôs que havia várias listas em circulação [@equifax2018, p. 60-61 e 74-75]. Duas listas parciais podem ser cruzadas, como na seção sobre quantas aplicações faltam. Ninguém cruzou.

**O problema estava escrito.** Uma auditoria de 2015 já registrava que não existia um inventário completo dos ativos [@equifax2018, p. 69-70]. E, em janeiro de 2017, funcionários tinham visto o Struts naquele mesmo portal, ao tratar de outra falha. A informação não foi anotada [@equifax2018, p. 70]. O conhecimento existiu por alguns dias, em algumas cabeças.

**A culpa foi para uma pessoa.** A empresa demitiu um executivo por não ter encaminhado o aviso [@equifax2018, p. 4]. Um processo que precisa que um correio eletrônico seja encaminhado entre 400 pessoas já falhou antes de alguém esquecer.

::: limite O que este caso prova
A falta de inventário foi uma das causas, ao lado de um certificado vencido havia 19 meses que cegou o monitoramento, de sistemas antigos e de decisões de prioridade [@equifax2018, p. 3]. O relatório é de uma equipe política e afirma que o vazamento era evitável. Não há como saber o que teria acontecido com um inventário bom. Há como saber que, sem ele, o aviso não encontrou quem precisava agir.
:::

## Horas em vez de semanas: de onde vem essa promessa
Em dezembro de 2021, o mesmo tipo de susto atingiu quase toda organização que faz ou usa programas, com o componente Log4j. Todas precisaram descobrir, de repente, onde ele estava. Existe um catálogo feito para esse momento, a **lista de materiais de software**, que enumera os componentes de cada programa.

Nusrat Zahan e colegas, da Universidade Estadual da Carolina do Norte, abrem um artigo com o melhor argumento a favor dela: quem tinha a lista achou o componente em poucas horas, e quem não tinha levou semanas [@zahan2023, p. 82]. A frase é repetida em toda parte, e vale ver o que a sustenta. As duas referências dadas são textos da internet. O próprio artigo é uma revisão de literatura não acadêmica: 200 páginas achadas em um buscador, das quais 62 ficaram. As autorias dizem que não havia, então, pesquisa sistemática publicada em revista com revisão por pares [@zahan2023, p. 84]. A promessa é plausível. Medida, ainda não estava.

O mesmo levantamento reúne o outro lado, contado por quem tentou. Muitas ferramentas acusam componentes que não existem ali. Outras deixam passar os que foram embutidos sem registro. A atualização costuma ser manual. E a lista pode dar uma falsa sensação de que está completa [@zahan2023, p. 85]. É a varredura de antes, com outro nome: a célula vazia que parece um "não".

Uma pesquisa com 17 entrevistas e 65 respostas de quem trabalha com essas listas aponta a mesma fragilidade. Entre as pessoas que responderam, 87,7% concordam que nem todo software da organização tem a sua, e 53,8% concordam que ela nem sempre é refeita quando o software muda [@xia2023, p. 5-6]. São os dois defeitos de qualquer catálogo: o que falta e o que envelheceu. Mais detalhe não cura nenhum dos dois. Costuma piorar o segundo, porque há mais coisa para envelhecer.

## A coleta tem fim, a atualização não
O órgão de auditoria do Congresso dos Estados Unidos avaliou em 2016 os inventários de aplicações de 24 grandes agências, por quatro práticas. Os números, lado a lado, contam uma história [@gao2016, p. 11].

| Prática | Cumpre | Em parte | Não cumpre |
|---|---|---|---|
| Inclui sistemas de negócio e de uso geral | 20 | 4 | 0 |
| Inclui todas as unidades da agência | 16 | 8 | 0 |
| Traz nome, descrição, dono e função | 16 | 8 | 0 |
| É atualizado com controle de qualidade | 5 | 15 | 4 |

Quatro agências cumpriam as quatro práticas. As três primeiras linhas melhoraram às vésperas de um prazo do governo, em maio de 2016, e o relatório atribui a melhora ao prazo [@gao2016, p. 11]. A quarta linha não tem prazo que a resolva. Uma ordem produz uma lista. Só um uso recorrente produz uma lista atual.

O remédio que esta aula defende é ligar o inventário a um ato que já acontece: não se renova contrato, não se libera orçamento e não se abre exceção sem um código de aplicação válido. Aí a lista se corrige porque alguém precisa dela para receber uma assinatura. A próxima seção mostra por que essa forma de cobrar é melhor que uma ordem.

## A matriz é útil, pouco usada, e obrigar pode piorar
Volte ao estudo de Bischoff, Aier e Winter. Foram 60 questionários de pessoas de países de língua alemã e de comunidades profissionais, entre novembro de 2013 e fevereiro de 2014. Em uma escala de 1 a 5, o mapa de aplicações teve uso médio de 3,30. A matriz de aplicação por dado ficou em 2,44. Entre os 26 artefatos, as quatro notas mais baixas são das quatro matrizes de cruzamento [@bischoff2014, p. 4-5]. Todas caíram na classe dos incômodos: pouco uso, e uso que sobe quando há cobrança.

Agora a outra metade. Quando compararam o uso de cada artefato com os benefícios que as pessoas relatavam, a mesma matriz apareceu entre os que mais se associavam a flexibilidade e consistência [@bischoff2014, p. 7]. A conclusão da equipe é direta: aplique pressão, com regra que torne a manutenção da matriz obrigatória nos projetos [@bischoff2014, p. 6].

Três freios antes de seguir o conselho. A mesma pessoa informou o uso, a pressão e o benefício, e quem gosta da prática tende a dar nota alta em tudo. A associação não diz o que causa o quê: organizações arrumadas podem ter matrizes **e** consistência. E as próprias autorias avisam que não avaliaram na prática os riscos de pressionar [@bischoff2014, p. 8].

Seis anos depois, dois dos três voltaram ao tema com um experimento. Trataram a arquitetura como um **bem coletivo**: contribuir custa a mim, agora, e beneficia a todos, depois. Em um jogo com essa estrutura, pela internet, variaram três pressões: punir quem não contribui, deixar o grupo conversar e deixar todos verem o que cada um faz. Sem punição, a pontuação final média foi de 44 a 50 pontos. Com punição e sem conversa nem visibilidade, caiu para 27. Com as três juntas, 41 [@beese2020, p. 10]. Quando as ações eram anônimas, as pessoas puniam quase ao acaso, e todos perdiam [@beese2020, p. 10-11].

O piloto é pequeno. Cada combinação teve 3 grupos de 4 pessoas, recrutadas pela internet, e as autorias dizem que não se sabe se o resultado passa para a arquitetura [@beese2020, p. 9 e 11]. Ainda assim, ele põe em dúvida o conselho anterior da mesma casa. Na leitura desta aula, os dois cabem em uma regra: **só exija a matriz de quem pode ver para que ela serviu**.

Há um motivo mais antigo para o incômodo, e Jonathan Grudin o descreveu em 1994 ao estudar por que programas de trabalho em grupo fracassavam. Quem faz o trabalho extra não é quem recebe o benefício. O exemplo dele é a agenda eletrônica: quem marca a reunião ganha, e todos os outros precisam manter o calendário em dia [@grudin1994]. Troque "agenda" por "matriz". A arquiteta lê; o time do Transporte preenche. Grudin nota que em sistemas grandes a direção resolve isso criando um cargo para o trabalho extra. A Jatobá fez uma coisa e outra: Lia preenche, e cada aplicação recebe de volta a lista de quem depende dela, que é o que o time quer saber antes de mudar qualquer coisa.

## A matriz completa já foi tentada, com método e com dinheiro
Volte ao planejamento de dados dos anos 1980. Dale Goodhue e colegas acompanharam organizações que aplicaram o método por inteiro. Em uma agência chamada de LSA no estudo, nove grupos de 12 a 15 pessoas trabalharam por cerca de dez semanas em tempo integral. Entre 70% e 80% das horas foram para modelar dados. O resultado saiu desigual entre os grupos e volumoso demais para a direção, e virou um resumo sem nenhum modelo. O ministério elogiou o documento e o achou grande e complexo demais para pedir verba com ele [@goodhue1990, p. 11].

Em outra empresa, a divisão financeira logo viu que o método produziria mais informação do que a equipe conseguiria tratar. Reduziu o escopo e terminou com onze grupos de dados e dezoito diretrizes [@goodhue1990, p. 14-15]. O estudo se pergunta se onze grupos não sairiam por muito menos [@goodhue1990, p. 24]. E a empresa ganhou uma coisa que não estava no plano: oito diretorias descobriram que cuidavam de dados da empresa, e não de dados seus [@goodhue1990, p. 15].

Essa última frase complica a crítica fácil. O artefato foi caro e pouco usado, e a conversa para fazê-lo mudou a atitude de quem participou. Quem mede só o uso do documento perde o efeito da conversa. Quem invoca o valor da conversa para defender qualquer documento está fugindo da conta: dá para ter a conversa com uma matriz de dez linhas.

::: debate Inventariar tudo ou só o que a decisão pede?
**Tudo.** A auditoria do Congresso pede inventário completo, e com razão no terreno dela: em segurança, o item que falta é o que machuca. Ninguém sabe de antemão qual componente será o próximo.

**Só o necessário.** Em 27 organizações com prática estabelecida, nenhuma tinha descrição completa do presente, e trabalhavam com recortes [@kotusev2019, p. 111]. O planejamento completo dos anos 1980 afundou no próprio detalhe.

**Quando cada lado vence.** Se o dano vem de um item **desconhecido**, a cobertura importa mais que a profundidade: todos os sistemas, com três campos. Se a decisão compara opções **conhecidas**, a profundidade importa mais que a cobertura: dez sistemas, com o que a escolha pede. Os dois lados costumam brigar porque imaginam uma lista só, funda e completa, que ninguém consegue manter.
:::

## O Brasil contou 3.570 sistemas e olhou de perto 279
Entre outubro de 2019 e fevereiro de 2020, o Tribunal de Contas da União quis saber quais eram os sistemas críticos da administração federal. Ouviu 58 organizações. Elas relacionaram 3.570 sistemas. Em vez de aprofundar todos, a auditoria pediu a cada uma até cinco, os mais relevantes, e chegou a 279. Um modelo de impacto e vulnerabilidade classificou 45 como de alta criticidade, 93 de média e 141 de baixa [@tcu2020].

É a combinação do debate acima, executada: cobertura larga e rasa, profundidade estreita. E ela produziu um achado que muda decisão. Dos 279 sistemas que as próprias organizações chamaram de mais relevantes, 202 não tinham passado por um processo de tratamento de riscos e vulnerabilidades [@tcu2020].

O desenho também tem um ponto cego, e ele é de formato. "Até cinco por organização" trata um ministério enorme e uma fundação pequena da mesma forma. O sexto sistema de um órgão grande pode ser mais crítico que o primeiro de um pequeno, e não entrou. Quem escolheu os cinco foi a própria organização auditada. A síntese pública não discute isso, e a observação é desta aula.

## Dois inventários na mesma casa: telecomunicações e universidade
Duas dissertações da Universidade de Brasília mostram o problema por dentro, em setores diferentes.

Ana Luísa Distéfano estudou, em 2008, operadoras de telefonia em que a engenharia guardava um inventário da rede e a informática guardava outro. Quando os serviços passaram a depender de programas, os dois precisaram conversar. A proposta dela junta os inventários por uma camada de correlação com identificadores únicos, e aceita uma margem declarada: menos de 5% de erros na conciliação dos itens [@distefano2008, p. 54 e 95]. Recomenda ainda a conferência **por porções** da rede, em ciclos, em vez de um censo geral [@distefano2008, p. 68]. O limite do trabalho é que a arquitetura foi aplicada a uma empresa hipotética. Ela mostra que o desenho é coerente, e não que funciona.

Everton Agilar descreveu, em 2016, os sistemas da própria universidade. Cada plataforma usada ao longo dos anos trazia o seu pacote de cadastros básicos: pessoa, usuário, aluno, município. As regras se repetiram junto [@agilar2016, p. 3]. Em volta, espalharam-se planilhas e pequenos sistemas feitos pelos departamentos para cobrir o que faltava [@agilar2016, p. 4]. É a história da Jatobá, com endereço verdadeiro. Ela também mostra a causa que a matriz não registra: o cadastro repetido nasceu da plataforma nova, e não de descuido de alguém.

## Quem fica fora da lista
Todo catálogo tem uma porta, e a porta costuma ser a do orçamento de tecnologia. A planilha da enfermagem, o formulário da secretaria e o aplicativo que a merendeira montou no celular não passam por ela.

A literatura chama isso de tecnologia nas sombras. Andreas Kopper e colegas propõem separar duas situações: o que está escondido e o que é gerido abertamente por uma área de negócio. O segundo grupo não é sombra nenhuma, e merece outro nome e outra regra [@kopper2018, p. 53]. Um dos quatro casos alemães que eles descrevem é um sistema de vendas pela internet construído por uma área de negócio e que processava mais de 90% dos pedidos da empresa [@kopper2018, p. 62].

A palavra escolhida muda o catálogo. Se a convocação é "declare os sistemas irregulares", a lista volta vazia, e a célula vazia será lida como "não há". Se é "conte o que você usa para trabalhar, e ninguém vai desligar nada sem conversar", ela volta cheia. A equipe precisa cumprir a segunda metade da frase.

Há também quem entre na lista sem ter pedido. Um campo "quem responde" com o nome de uma pessoa cria um alvo quando algo dá errado, como na demissão contada acima. Combine antes o que o nome significa: quem **sabe a quem perguntar**, e não quem **paga pela falha**. E uma lista de sistemas com dados de saúde, publicada para todos na empresa, é um mapa para quem quer fazer mal. O catálogo também tem classificação de acesso.

## A promessa que Lia não podia fazer
Em outubro, Lia escreveu às escolas da Jatobá: "Contem o que vocês usam para trabalhar, planilha de celular incluída. **Ninguém vai desligar nada sem conversar.**" Vieram 31 itens que nenhuma lista tinha. Caio conferiu dez que ele conhecia de passagem. Nove estavam declarados.

Em janeiro entrou Evaldo, diretor financeiro, com a missão de cortar R\$ 200 mil. Ele achou a lista e gostou: "Finalmente alguém sabe o que temos. Me mande tudo até sexta. Vou cancelar o que está repetido". Os números são inventados.

Lia descobriu naquela hora uma coisa sobre a própria frase. Ela cuida da matriz. Não assina contrato, não corta licença, não decide o que é desligado. Tinha prometido em nome de quem assina, sem perguntar.

### Quatro pessoas, quatro razões
**Evaldo** não quebrou promessa nenhuma, porque ninguém lhe contou que ela existia. A rede atrasa pagamento a fornecedor pequeno, e cada licença repetida é merenda que falta. **A merendeira** que montou o aplicativo de estoque declarou porque confiou em Lia. **Caio** precisa que a próxima chamada também volte cheia. **Marta**, da direção, quer o corte e quer a lista, e ainda não notou que um pode acabar com a outra.

### O que cada resposta compra
Lia escreve as opções em uma folha, para levar a Marta.

- **Entregar tudo.** Evaldo economiza ainda em fevereiro. O boato chega às escolas no mesmo dia.
- **Recusar.** A palavra dela fica inteira, e a pessoa que paga as contas aprende que a arquitetura esconde dados.
- **Separar.** Evaldo recebe já o que o financeiro tem direito de ver sem ela: contratos, valores e datas, com o código de cada aplicação. Os 31 itens declarados vão como total, sem nome de escola. Cada um só entra na conta de corte depois de uma conversa, com trinta dias e um substituto testado.

Marta escolhe a terceira e assina a regra. É a assinatura que faltava desde outubro. A promessa deixa de ser de Lia e passa a ser da rede.

**O preço.** R\$ 40 mil da economia ficam para o trimestre seguinte. Evaldo terá de explicar a diferença a quem o contratou. E Lia escreveu às escolas: "Em outubro eu prometi algo que não dependia só de mim. Agora está assinado por quem decide, e esta é a regra". A frase custou caro a ela, e foi a mais encaminhada do mês.

A assinatura, porém, chegou depois do boato. Na chamada de abril, Caio repetiu o teste com dez ferramentas novas que tinha visto nas escolas. Quatro estavam declaradas. Antes eram nove. Dez casos escolhidos por ele não medem a rede. Dizem para onde olhar: a coluna vazia voltou a crescer, e agora ela não quer dizer "não perguntamos".

### O que se sabe sobre promessa quebrada
Hao Zhao e colegas reuniram, em uma metanálise, estudos sobre a quebra do que as pessoas acreditavam ter sido combinado com a organização. A quebra se ligou a confiança menor, menos satisfação, menos ajuda espontânea e desempenho mais baixo. A exceção foi a saída de fato da empresa, que não apareceu ligada. O caminho passa pelo sentimento de ter sido enganado [@zhao2007].

Dois cuidados. São associações: quem já está descontente enxerga mais promessas quebradas. E os estudos tratam da relação de trabalho, e não de um catálogo; a ponte é da aula. Lemos o resumo. Ainda assim, a exceção é a parte mais útil. As pessoas ficam e ajudam menos. Em uma lista feita de declarações voluntárias, "ajudar menos" quer dizer célula vazia, e ninguém recebe um aviso.

::: exercicio Prometa só o que é seu
Você vai pedir às equipes que contem as planilhas críticas que usam. Escreva a convocação em até seis frases. Ela precisa dizer para que a lista serve, o que **não** será feito com ela, quem garante isso e até quando a garantia vale.
:::

::: solucao
Um exemplo: "Queremos saber que planilhas seguram o seu trabalho, para incluí-las no plano de recuperação deste ano. Conte o nome, para que serve e o que para se ela sumir. A lista não será usada para avaliar ninguém. Nenhuma planilha será desligada sem trinta dias de conversa e um substituto testado. Quem garante é Marta, da direção, que assina abaixo, até dezembro; depois disso, a regra é revista com vocês. Se alguém pedir a lista para outro fim, vocês saberão antes."

**Correção, de 0 a 5.** Diz a finalidade (1). Promete algo concreto, e não "fiquem tranquilos" (1). A garantia vem de quem tem poder de cumpri-la (1). Tem prazo (1). Diz o que acontece se surgir outro uso (1).
:::

**Um degrau acima.** Quem é principal testa a convocação com uma pergunta: "quem poderia me desmentir em janeiro?". Leva a frase a essa pessoa antes de enviá-la. Marta, na cadeira dela, tem uma parte que não aparece na matriz. Viu a mensagem de outubro, achou simpática e não disse que a decisão era sua. Depois contratou um diretor pela meta de corte e não lhe contou o que a rede tinha prometido. Entre a promessa e a ordem, só ela conhecia as duas. A chegada de quem corta custos pede uma folha a mais: "o que já prometemos, a quem, e quem assinou".

## Quando a máquina preenche a matriz
Modelos de linguagem já escrevem catálogos a partir de documentos, e a promessa é acabar com a coleta manual. Benedikt Reitemeyer e Hans-Georg Fill testaram uma parte disso: que elemento da linguagem ArchiMate serve para descrever um conceito de um domínio. Compararam o modelo com doze especialistas, repetindo o teste vinte vezes [@reitemeyer2025, p. 11-12]. O modelo e as pessoas costumavam concordar sobre o melhor elemento. A diferença estava no que **não** servia: o modelo deu alta probabilidade a 25% dos elementos irrelevantes [@reitemeyer2025, p. 14].

Para uma matriz, esse é o pior defeito possível. O valor dela está nas células vazias corretas. Um assistente que preenche demais apaga a diferença entre "sim" e "não perguntamos". Use-o para propor linhas e apelidos, com a coluna "conferido por" em branco até uma pessoa olhar. O estudo tem doze especialistas, casos simplificados e uma versão de um modelo; trate o número como sinal, e não como taxa.

# agora
## Exercícios, do reconhecimento à prova
::: exercicio 1. Qual artefato, e para quem
Para cada pedido, diga se a resposta começa por catálogo, matriz ou diagrama: (a) a compradora quer saber quais contratos vencem neste semestre; (b) o time de dados vai trocar o formato do código de turma e quer saber quem quebra; (c) uma mãe pergunta por que o endereço novo demora dois dias para chegar ao ônibus; (d) a direção quer saber se há aplicações que não servem a nenhum dado.
:::
::: solucao
(a) Catálogo, filtrado pela data de fim. (b) Matriz de aplicação por dado, com o verbo "lê", e não "cria". (c) Diagrama do caminho do endereço, com três ou quatro caixas. (d) Os dois: a matriz mostra a coluna vazia, e o catálogo garante que a aplicação sem ligações ainda exista para ser vista. O item (b) é o que mais derruba, porque a matriz da primeira passada tem o verbo errado para ele.
:::

::: exercicio 2. O intervalo de uma linha
Uma matriz tem oito aplicações. Para o dado "telefone", três dizem que criam, três dizem que não e duas não responderam. A direção só vai agir se houver mais de uma origem. É preciso esperar as duas respostas? E se o critério fosse "mais de quatro origens"?
:::
::: solucao
O número de origens está entre 3 e 5. Para o critério "mais de uma", a decisão já está tomada em todo o intervalo, e esperar é adiar sem motivo. Para "mais de quatro", o intervalo atravessa o limite: só com as duas respostas positivas o critério é atingido. Vale perguntar, e uma única resposta "não" encerra o assunto.
:::

::: exercicio 3. O que falta na lista
A tecnologia listou 90 sistemas e o financeiro, 48. Trinta aparecem nas duas. (a) Estime quantos não estão em nenhuma. (b) Uma colega conta que o financeiro montou a lista dele copiando a da tecnologia e somando contratos. Para que lado a estimativa erra?
:::
::: solucao
(a) Só na tecnologia: 60. Só no financeiro: 18. A estimativa é $60 \times 18 / 30 = 36$, ou 34,8 com a correção de Chapman. O total fica perto de 144. (b) A cópia aumenta a interseção, e a interseção está no denominador. A estimativa do que falta sai baixa. O número real tende a ser maior que 36, e não se sabe quanto maior sem uma terceira lista.
:::

::: exercicio 4. Uma visita a mais
O campo X muda em média duas vezes por ano; o campo Y, uma vez a cada dois anos. Os dois são conferidos uma vez por ano. Há tempo para uma conferência extra. Em qual?
:::
::: solucao
Com uma visita, X está certo em 43,2% do tempo e Y em 78,7%. Com duas, X sobe para 63,2% e Y para 88,5%. O ganho é de 20 pontos em X e de 9,8 em Y. A visita vai para X. Compare com a versão instalada do texto, que mudava doze vezes por ano e não recebia nenhuma. Mudar mais atrai conferência até certo ponto, e depois dele a repele.
:::

::: exercicio 5. O que a composição garante
Seja $U$ a relação "aplicação usa dado" e $Q$ a relação "processo usa dado". Suponha que toda vez que uma aplicação apoia um processo ela o faça por meio de um dado que os dois usam, e que as duas matrizes estejam completas. Prove que a composição de $U$ com $Q$ contém todos os apoios verdadeiros. Mostre com um exemplo que ela pode conter apoios falsos.
:::
::: solucao
Seja $(a, p)$ um apoio verdadeiro. Pela hipótese, existe um dado $d$ que $a$ usa e $p$ usa. Como as matrizes estão completas, $(a,d) \in U$ e $(p,d) \in Q$. Logo $(a,p)$ está na composição. Para o apoio falso, o caso do Transporte serve: usa o cadastro de aluno, o controle de alergias também usa, e um não apoia o outro.

O resultado cai se uma das hipóteses cair. Uma aplicação que apoia um processo por uma tela, sem dado registrado, fica fora. É mais uma razão para escrever até onde cada matriz está completa.
:::

## Uma questão de qualificação: cinco papéis que não combinam
A cooperativa de saúde Aroeira é fictícia, e os números foram inventados. Depois de um incidente de segurança, a direção pede um parecer de uma página: **que catálogo fazer nos próximos seis meses, com uma pessoa em tempo integral e R\$ 300 mil?** Chegam cinco papéis.

1. **Tecnologia:** há um catálogo do ano passado com 212 aplicações e 31 campos. "Está pronto, falta atualizar."
2. **Auditoria interna:** sorteou 30 linhas desse catálogo. Em 11, o responsável ou a situação estavam errados.
3. **Financeiro:** 148 contratos de programas. Casando pelo nome, 96 coincidem com o catálogo.
4. **Enfermagem:** 23 planilhas usadas todos os dias, duas delas para dose de medicamento. Nenhuma está no catálogo. "Se contarmos, vão desligar?"
5. **Fornecedor:** uma ferramenta por R\$ 280 mil, com "descoberta automática de 95% dos ativos".

::: exercicio 6. O parecer
Escreva a decisão, os números que a sustentam com a incerteza de cada um, o que você recusa e o que faria você mudar de ideia. Há mais de uma resposta defensável.
:::

::: solucao Leitura dos dados
**O catálogo não está pronto.** Onze erros em 30 linhas são 37%. Com uma amostra desse tamanho, o intervalo de 95% vai de 22% a 54%. Mesmo no melhor caso, uma em cada cinco linhas está errada em campo que importa durante um incidente.

**Faltam aplicações, e não se sabe quantas.** Só no catálogo, 116. Só nos contratos, 52. Nas duas, 96. A estimativa do que falta é $116 \times 52 / 96 \approx 63$, e o total ficaria perto de 327. Mas o casamento foi por nome. Se 15 pares iguais foram contados como diferentes, as exclusivas caem para 101 e 37, a interseção sobe para 111 e a estimativa cai para 34, com total perto de 283. O papel do financeiro não pode ser lido antes de alguém conferir os 52 nomes.

**As planilhas estão fora das duas listas.** A conta acima não as alcança, porque elas não tinham chance de aparecer. O risco maior da casa pode estar no quarto papel.

**"95% dos ativos" não responde a nada.** Ativos de que tipo, achados onde, contra que lista de referência? Uma ferramenta que varre a rede não encontra a planilha da dose.
:::

::: solucao Duas respostas defensáveis
**Resposta A: largo e raso primeiro.** Todas as aplicações e planilhas, com cinco campos: código, para que serve, quem sabe responder, dado de saúde (sim ou não), o que para se parar. Dois meses, sem ferramenta nova. Depois, aprofundar as que tratam dose e prontuário. Ganha cobertura, que é o que faltou no incidente. Perde a chance de resolver logo os casos graves.

**Resposta B: estreito e fundo primeiro.** Cada área indica seus cinco itens mais críticos, planilhas incluídas, como o tribunal de contas fez. Em um mês há uns 50 itens bem conhecidos, com plano de recuperação. Só então a cobertura. Ganha proteção rápida onde dói. Perde os itens que ninguém achou importantes, e a escolha fica com quem tem interesse nela.

As duas recusam a compra agora, recusam os 31 campos e prometem por escrito à enfermagem que nenhuma planilha será desligada sem substituta testada.
:::

::: solucao Critérios de correção
**Aprovação:** trata a taxa de erro com a incerteza da amostra; percebe que o casamento por nome contamina a estimativa; inclui as planilhas e responde à pergunta da enfermagem; corta campos ligando cada um a uma decisão; diz o que faria mudar de ideia.

**Distinção:** nota que os cinco papéis têm interesses; propõe um ato existente ao qual prender a atualização, como a renovação de contrato; escreve até onde o catálogo estará completo em cada data; protege a pessoa cujo nome vai na coluna de responsável.

**Reprovação:** "atualizar o catálogo" sem dizer quem, quando e para quê; tomar 327 como fato; comprar a ferramenta porque houve um incidente; tratar as planilhas como infração.
:::

## Dez artefatos e a decisão que cada um muda
Catálogo, matriz e diagrama são formas. No trabalho, elas chegam com outros nomes. A lista é da prática da autora, com exemplos da Jatobá, e nenhuma rede de escolas precisa dos dez.

| Artefato | Decisão que ele muda | Quem lê | O que obriga a rever |
|---|---|---|---|
| Registro de decisão | Manter ou reabrir a Matrícula como origem do aluno | Quem herda o sistema | Um fato do contexto mudar |
| Pedido de comentários | Ajustar a proposta antes de decidir | Quem será afetado | Acaba quando a decisão sai |
| Mapa de capacidades | Onde investir | Direção | Orçamento novo |
| Desenho da solução | Como ligar a Merenda à Matrícula | Quem constrói e quem opera | Mudança na ligação |
| Arquitetura de referência | Partir de um modelo ou do zero | Times que repetem o padrão | Exceções parecidas |
| Radar de tecnologia | Adotar, testar ou evitar uma ferramenta | Times e compras | Cada semestre |
| Roteiro | O que vem primeiro | Direção e times | Atraso ou verba nova |
| Registro de riscos | Tratar, vigiar ou aceitar | Quem responde pelo risco | Incidente |
| Painel de custo | Manter, renegociar ou desligar | Financeiro e responsáveis | Todo mês |
| Ata do fórum | Quem faz o quê, até quando | Quem pediu | A data combinada |

**O artefato certo na hora errada também custa.** Uma arquitetura de referência escrita depois do primeiro caso transforma um acidente em regra: espere o padrão aparecer em três times. Um desenho detalhado antes da escolha gasta semanas em uma opção que pode cair. E, no dia em que Marta perguntou de onde sai o cadastro, nem o melhor roteiro responderia.

Um papel fica fora da tabela: o mapa das pessoas envolvidas, com o que cada uma precisa. Ele é de uso interno e tem uma regra: escreva só o que você mostraria à própria pessoa. "Jonas precisa ver as alergias antes de largar a lista dele" passa. "Jonas resiste a tudo" não passa, e também não ajuda ninguém a decidir.

### Sete tipos de registro, e como um leva ao outro
A tabela diz para que serve cada papel. Falta dizer como um chama o outro. O modelo da autora separa os **registros**, os papéis que guardam uma escolha e a prova dela, em sete tipos. Cada um tem o seu fim:

| Tipo | O que guarda | Na Jatobá | Quando se fecha |
|---|---|---|---|
| Pedido de comentários | Uma proposta em aberto | "Matrícula seria a origem única. Quem perde com isso?" Jonas responde com as alergias | Quando a decisão sai |
| Evidência | Uma medida, um teste, um custo | A grade de 14 de março | No dia em que é feita; medida nova é outro registro |
| Decisão | A escolha, os motivos e as recusas | Matrícula cria, as outras leem | Quando outra a substitui |
| Implementação | O plano e o que foi feito | Ligar a Merenda, depois a Biblioteca | Quando a última cópia acaba |
| Visibilidade | O que observar depois | Redigitações por mês: eram 80 | Quando o número não muda mais nenhuma escolha |
| Governança | A regra que passa a valer | Nenhum contrato sem código de aplicação | Quando a regra é trocada |
| Incomum | O caso de borda | A criança matriculada em duas escolas da rede | Quando vira regra ou deixa de acontecer |

```svg alt="Sete caixas ligadas. Comentários vira decisão. Decisão cita evidência e dispara implementação. Implementação mostra resultado em visibilidade. O que se repete vira governança, e o que escapa dela vai para incomum" legenda="Siga o ponto amarelo. A evidência fica de lado porque a decisão aponta para ela, e não o contrário. Cada seta é uma ligação escrita no registro."
<svg viewBox="0 0 400 376" font-family="system-ui"><rect width="400" height="376" fill="#0f1419"/><rect x="8" y="12" width="152" height="54" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="84" y="35" font-size="16" font-weight="700" fill="#facc15" text-anchor="middle">Comentários</text><text x="84" y="55" font-size="15" fill="#e6edf3" text-anchor="middle">ainda em aberto</text><rect x="240" y="12" width="152" height="54" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="316" y="35" font-size="16" font-weight="700" fill="#6aaeff" text-anchor="middle">Decisão</text><text x="316" y="55" font-size="15" fill="#e6edf3" text-anchor="middle">escolha e motivo</text><rect x="8" y="112" width="152" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="84" y="135" font-size="16" font-weight="700" fill="#34d399" text-anchor="middle">Evidência</text><text x="84" y="155" font-size="15" fill="#e6edf3" text-anchor="middle">a grade de março</text><rect x="240" y="112" width="152" height="54" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="316" y="135" font-size="16" font-weight="700" fill="#c084fc" text-anchor="middle">Implementação</text><text x="316" y="155" font-size="15" fill="#e6edf3" text-anchor="middle">Merenda em 10 dias</text><rect x="8" y="212" width="152" height="54" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="84" y="235" font-size="16" font-weight="700" fill="#f472b6" text-anchor="middle">Governança</text><text x="84" y="255" font-size="15" fill="#e6edf3" text-anchor="middle">código no contrato</text><rect x="240" y="212" width="152" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="316" y="235" font-size="16" font-weight="700" fill="#34d399" text-anchor="middle">Visibilidade</text><text x="316" y="255" font-size="15" fill="#e6edf3" text-anchor="middle">redigitações</text><rect x="8" y="312" width="152" height="54" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="84" y="335" font-size="16" font-weight="700" fill="#fb8b8b" text-anchor="middle">Incomum</text><text x="84" y="355" font-size="15" fill="#e6edf3" text-anchor="middle">duas escolas</text><path d="M164 39L226 39" stroke="#a9b7c6" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(226 39) rotate(0)"/><text x="198" y="29" font-size="15" fill="#a9b7c6" text-anchor="middle">vira</text><path d="M262 68L166 106" stroke="#a9b7c6" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(166 106) rotate(158)"/><text x="204" y="80" font-size="15" fill="#a9b7c6" text-anchor="end">cita</text><path d="M316 68L316 98" stroke="#a9b7c6" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(316 98) rotate(90)"/><text x="328" y="94" font-size="15" fill="#a9b7c6" text-anchor="start">dispara</text><path d="M316 168L316 198" stroke="#a9b7c6" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(316 198) rotate(90)"/><text x="328" y="194" font-size="15" fill="#a9b7c6" text-anchor="start">mostra</text><path d="M236 239L174 239" stroke="#a9b7c6" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(174 239) rotate(180)"/><text x="200" y="229" font-size="15" fill="#a9b7c6" text-anchor="middle">se repete</text><path d="M84 268L84 298" stroke="#a9b7c6" stroke-width="2.5"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(84 298) rotate(90)"/><text x="96" y="294" font-size="15" fill="#a9b7c6" text-anchor="start">escapa</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4.5s" repeatCount="indefinite" path="M164 39H316V239H84V312"/></circle></svg>
```

Um ano depois, alguém pergunta por que a Biblioteca não cadastra mais ninguém. Caio abre a decisão. Dela, chega à grade, às respostas de cada time e à objeção de Jonas. Leva cinco minutos. Sem as ligações, ele teria sete papéis corretos e nenhum caminho. É a diferença entre catálogo e matriz, agora nos próprios registros, e é o que permite uma auditoria.

Ligar ajuda mesmo? O estudo mais próximo que achamos trata de outro par, requisito e código. Patrick Rempel e Patrick Mäder mediram 24 projetos abertos. Em três das quatro atividades que estudaram, ligações mais completas vieram com menos defeitos. O mesmo resumo avisa que a prática é pouco querida, porque o benefício não aparece para quem a mantém [@rempel2017]. Lemos o resumo. É observação, e não trata de registros de decisão.

Dois freios. Uma escolha de um time só pede um registro curto de decisão, e mais nada; o que cada um dos cinco níveis exige está em [aula:adr]. E não conte registros para mostrar trabalho, porque a conta premia volume. Conte quantos foram abertos por alguém depois de prontos. O projeto da autora, o [adr_hub](https://github.com/sophie-pyxis/adr_hub), guarda hoje três dos sete: decisão, pedido de comentários e evidência.

## A folha que acompanha cada artefato
Antes de criar um catálogo, uma matriz ou um diagrama, preencha esta folha. Se a primeira linha não sair, o artefato não começa.

| Pergunta | A resposta da Jatobá |
|---|---|
| Que decisão ele apoia? | Escolher a origem única do cadastro de aluno, até junho |
| Quem decide? | A direção pedagógica, com a secretaria |
| Que verbo está na célula? | "Cria": a aplicação gera um registro novo de aluno |
| Até onde está completo? | Quatro das cinco aplicações; o Portal não respondeu |
| Conferido quando, por quem? | 14 de março, Lia, por conversa com quem digita |
| Que ato obriga a rever? | Assinatura de contrato de programa |
| Quem pode ver? | Toda a rede; os nomes de contato, só a tecnologia |
| Quando ele acaba? | Dezembro, se ninguém o tiver aberto em uma reunião |

Três perguntas para a próxima segunda-feira, diante de um artefato que já existe. Qual foi a última decisão em que ele apareceu? O que a célula vazia quer dizer nele? O que aconteceria se eu o arquivasse hoje e esperasse alguém reclamar? A terceira é um teste barato, e só serve para o que não protege ninguém. Um plano de recuperação é raramente aberto e vale cada hora gasta.

Para um artefato novo, a medida é o uso. Leram? Perguntaram? Alguém o citou em uma reunião em que você não estava? Se não, a prática da autora é mudar primeiro o formato, e só depois o conteúdo. A grade que ninguém abriu talvez caiba em uma mensagem. Dê também um par a cada papel técnico, na língua de quem decide: custo, prazo e risco. Para a direção da Jatobá, a matriz inteira virou uma frase: "redigitamos 80 correções por mês, e metade acaba em dez dias de trabalho".

::: experimento Um projeto de pesquisa que cabe em um mestrado
**Pergunta.** Prender a atualização do catálogo a um ato administrativo mantém mais linhas certas do que uma campanha anual?

**Desenho.** Uma organização pública com muitas unidades. Metade, sorteada, passa a exigir um código de aplicação válido em todo pedido de contratação ou renovação. A outra metade segue com a campanha anual.

**Medida.** A cada dois meses, sortear 40 linhas por grupo e conferir quatro campos com quem opera, sem dizer à pessoa que confere de que grupo a linha veio.

**Conta do tamanho.** Para distinguir 60% de 75% de linhas certas, com 80% de chance de perceber a diferença e 5% de alarme falso, são precisas cerca de 150 linhas por grupo. Quatro rodadas chegam lá, se as linhas não se repetirem.

**Ameaças.** As unidades conversam entre si. A exigência pode levar as pessoas a inventar um código qualquer, e por isso a conferência é com quem opera. Linhas da mesma unidade se parecem, o que reduz a informação de cada uma e pede análise por unidade. E uma única organização não permite falar das outras.
:::

# lembrar
## O que está firme e o que está em discussão
**Provado.** Listas não determinam a matriz. Pares não recuperam elementos sem ligação. Três matrizes de dois lados não determinam uma relação de três. São resultados sobre conjuntos e não dependem de empresa nenhuma.

**Medido, com limites.** Matriz e desenho têm vantagens em tarefas diferentes, em experimentos com voluntários da internet. Inventários são menos comuns nas empresas do que os manuais sugerem, em uma amostra de 27, contada quase sempre por arquitetas e arquitetos. Entre 24 agências, a coleta era comum e a atualização com controle era rara.

**Documentado em caso, sem prova de causa.** A falta de um inventário confiável contribuiu para um vazamento enorme. A ideia de que ter a lista encurta a resposta de semanas para horas é repetida e plausível, e não encontramos medição dela.

**Opinião desta aula, com argumentos.** Começar pela decisão; usar três estados na célula; prender a atualização a um ato que já existe.

## A discussão de fundo: descrever ou combinar?
Por trás da escolha do artefato há duas ideias sobre para que serve descrever uma organização.

Na primeira, o catálogo é um **retrato**. Ele é bom se for fiel, e o ideal é um registro completo de onde se tiram todas as respostas. A auditoria pensa assim, e quem responde a incidentes também.

Na segunda, o artefato é um **acordo temporário** entre pessoas que precisam decidir juntas. Ele é bom se a conversa andar, e pode ser jogado fora depois. A pesquisa de Kotusev vai nessa direção quando descreve a arquitetura como uma coleção de documentos diferentes, para públicos diferentes, e não como uma descrição única [@kotusev2019, p. 112].

A matriz da Jatobá participa das duas. Ela retrata quem cria o cadastro. E, no dia em que a direção olhou a linha com três marcas, virou um acordo: Matrícula cria, as outras leem. Depois do acordo, a matriz antiga descreve um passado. Guardá-la como história é útil. Mostrá-la como presente engana.

## A mesma folha para dois públicos, ou uma folha para cada um
Há um segundo debate, menor e mais prático. Um artefato deve servir a vários grupos ao mesmo tempo?

Kotusev, Kurnia e Dilnutt estudaram essa questão em uma universidade e acharam dois mecanismos. Na **dualidade implícita**, todos olham a mesma figura, e ela é aberta o bastante para cada grupo entender o que precisa. O mapa de capacidades é o exemplo. Na **dualidade explícita**, o documento tem partes separadas, cada uma escrita para um público [@kotusev2023, p. 11-12]. Outros artefatos do mesmo lugar, como desenhos de uma página e padrões, circulavam quase só entre arquitetas e arquitetos [@kotusev2023, p. 7].

A matriz desta aula não pode contar com o primeiro mecanismo. A célula dela precisa ter um sentido só, porque alguém vai decidir por ela. A ambiguidade que ajuda um mapa de estratégia estraga uma grade de "cria e lê". O caminho que resta é o segundo: a grade inteira fica com quem cuida dela, e cada público recebe a sua linha, a sua coluna ou o seu desenho pequeno. É por isso que a Jatobá mostrou às famílias um caminho com quatro caixas e nunca mostrou a matriz.

O estudo é de uma única universidade australiana. Serve para pensar o mecanismo, e não para dizer quão comum ele é.

## Três perguntas abertas
::: aberto Quanto de completude vale a pena declarar?
Razniewski encontrou poucas declarações de completude em um grande mapa colaborativo: cerca de 5% das páginas examinadas em 2013 as traziam. Ele aponta que elas envelhecem, porque o mundo ganha coisas novas, e sugere datá-las [@razniewski2014, p. 108]. Para catálogos de arquitetura, a questão está em pé. **Como investigar:** comparar decisões tomadas com a mesma matriz, com e sem a declaração, em um experimento com profissionais. **Dado:** a escolha e a confiança declarada. **Ameaça:** participantes sabem que estão sendo observados e leem com mais cuidado que em uma reunião.
:::

::: aberto Quando a varredura automática piora o catálogo?
Entre os 26 especialistas ouvidos por Ehrensperger e colegas, sete já importavam dados automaticamente, e o setor planejava investir mais [@ehrensperger2020, p. 9]. Uma máquina atualiza o que muda depressa e enche a lista de itens sem propósito escrito. **Como investigar:** acompanhar, antes e depois da automação, a fração de linhas com responsável confirmado e o tempo para achar a pessoa certa em um chamado. **Ameaça:** quem automatiza costuma ser quem já cuidava melhor do catálogo.
:::

::: aberto Um modelo de linguagem sabe deixar a célula vazia?
O teste com ArchiMate sugere que o ponto fraco está em reconhecer o que não se aplica [@reitemeyer2025, p. 14]. Falta saber se isso vale para relações entre aplicações e dados, com documentos reais e modelos mais novos. **Como investigar:** montar uma matriz de referência com quem opera, pedir a mesma matriz ao modelo e contar em separado os "sim" inventados e os "não" inventados. **Ameaça:** a referência também erra, e o erro humano pode coincidir com o do modelo se os dois leram o mesmo documento velho.
:::

## O que faria esta aula mudar de conclusão
A aula recomenda poucos artefatos, presos a decisões. Ela mudaria de posição diante de um estudo que acompanhasse organizações por alguns anos e mostrasse que as de inventário amplo, mantido sem uso imediato, decidem melhor ou se recuperam mais rápido, descontado o fato de serem mais ricas ou mais organizadas. Não encontramos esse estudo nesta busca.

Mudaria também se manter um catálogo passasse a custar quase nada. Boa parte do argumento contra a lista completa é um argumento sobre trabalho humano. Sobraria a outra parte: uma lista enorme e certa ainda pede alguém que saiba o que perguntar a ela.

## O que levar para a próxima aula
Um artefato existe para que alguém decida. A forma vem da pergunta: lista para existência, grade para relação, desenho para explicação. A célula vazia precisa dizer por que está vazia. Toda linha tem data. E o que fica fora da lista também é uma escolha, com consequência para quem ficou.

A pergunta seguinte é como saber se esse trabalho todo mudou alguma coisa. É o assunto de [aula:medirea].
