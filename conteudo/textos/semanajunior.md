# ideia
## Uma semana tem três tempos: o que anda, o que travou e o que espera
Quando alguém pergunta "o que você fez esta semana?", quase todo mundo conta só o que ficou pronto. A folha de Iraê conta outra coisa: para onde o tempo foi. Para ler uma folha assim, três palavras ajudam.

::: definicao Andar, travar, esperar
**Anda** o trabalho que muda alguma coisa: o código, o teste ou o seu entendimento. **Travou** quando nada muda e ninguém além de você sabe. **Espera** quando nada muda, alguém já sabe, e falta a resposta dessa pessoa. A diferença entre as duas últimas é uma mensagem.
:::

Ler código conta como andar. Muita gente que começa sente que "ainda não trabalhou" enquanto lê. Se às 9h você não sabia de onde vinha o número 24, e às 11h sabe, a manhã andou.

## O que os estudos mediram, e com que régua
Antes de comparar a sua semana com um número, olhe como o número foi feito. Quatro estudos, quatro réguas.

| Estudo | Quem | Como mediram | O que encontraram |
|---|---|---|---|
| Begel e Simon | 8 recém-formados em uma empresa enorme | uma pessoa sentada atrás, anotando | a maioria passa grande parte do tempo se comunicando |
| Xia e colegas | 78 profissionais, 7 projetos, duas empresas na China | um programa registrando o uso do computador | 58% do tempo para entender programas |
| Beller e colegas | 2.443 pessoas, por dois anos e meio | um registro dentro do editor de código | um quarto do tempo com testes, e não metade |
| Alaboudi e LaToza | 11 pessoas que programam ao vivo, em vídeo | assistir e marcar cada gesto | quase metade da sessão procurando e consertando defeitos |

Os números parecem brigar. Eles não medem a mesma coisa. O registro no computador não vê a conversa no corredor: Xia e colegas excluíram o tempo longe da máquina e as reuniões [@xia2018, seção 3.1]. A observadora sentada atrás vê a conversa e tem poucas horas de cada pessoa, entre 6,5 e 11,25 [@begelsimon2008, figura 1]. E quem programa ao vivo escolheu ser visto [@alaboudi2021, seções 3 e 4].

Fica a parte em que todos concordam: escrever linhas novas é uma fatia, e não o bolo.

## Quanto mais nova na profissão, mais tempo lendo
O estudo chinês separou as pessoas por anos de carreira. Quem tinha menos de três anos gastava, em média, 66,37% do tempo entendendo programas. Entre três e cinco anos, 55,97%. Acima de cinco, 44,43% [@xia2018, seção 4.4].

```svg alt="Barras do tempo gasto em entender programas: 66% com menos de três anos, 56% de três a cinco e 44% acima de cinco" legenda="A barra inteira seria o tempo todo no computador. Médias de Xia e colegas, 78 pessoas em duas empresas de tecnologia da China. O que sobra não é só escrever: inclui navegar e editar."
<svg viewBox="0 0 400 238" font-family="system-ui"><rect width="400" height="238" fill="#0f1419"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="600">parte do tempo gasta entendendo programas</text><text x="20" y="64" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">menos de 3 anos de profissão</text><rect x="20" y="72" width="360" height="24" rx="4" fill="#0f1419" stroke="#475569" stroke-width="1"/><rect x="20" y="72" width="238.932" height="24" rx="4" fill="#1b2f4a" stroke="#f472b6" stroke-width="2"/><text x="250.932" y="89" font-size="15" text-anchor="end" fill="#f472b6" font-weight="700">66%</text><text x="20" y="126" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">de 3 a 5 anos</text><rect x="20" y="134" width="360" height="24" rx="4" fill="#0f1419" stroke="#475569" stroke-width="1"/><rect x="20" y="134" width="201.492" height="24" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="213.492" y="151" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">56%</text><text x="20" y="188" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">mais de 5 anos</text><rect x="20" y="196" width="360" height="24" rx="4" fill="#0f1419" stroke="#475569" stroke-width="1"/><rect x="20" y="196" width="159.948" height="24" rx="4" fill="#1b2f4a" stroke="#34d399" stroke-width="2"/><text x="171.948" y="213" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">44%</text></svg>
```

Leia esse desenho com calma, porque ele alivia e pode enganar. Alivia: se você lê mais do que a colega ao lado, isso é o esperado. Engana quem conclui que é só esperar o tempo passar. As pessoas não foram seguidas por cinco anos. São três grupos diferentes, fotografados na mesma quinzena. Quem ficou na profissão mais de cinco anos pode já ser diferente de quem saiu dela. E quem tem mais tempo de casa pode receber tarefas em partes que já conhece.

## O que fica com as aulas vizinhas
Como proteger um bloco de concentração é assunto de [aula:tempofoco]. O que custa fazer duas coisas ao mesmo tempo está em [aula:multitarefa]. Investigar um defeito com método está em [aula:depurar]. O relato para a chefia, com cor e risco, está em [aula:status]. A semana dos degraus ao lado está em [aula:semanaestagio] e [aula:semanapleno].

# imagine
## O que a bicicleta mostra e o que ela esconde
A tarde de entregas acerta ao pôr na conta o que não se vê. Ninguém agradece por achar o bloco B, e sem isso o pacote não chega.

Ela esconde uma diferença. Quem entrega sabe, a cada minuto, se está pedalando ou parado no portão. Em frente a uma tela, as duas coisas têm a mesma postura, o mesmo barulho de teclado e a mesma cara de concentração. Por isso a folha de horas faz mais falta aqui do que na rua.

# preveja
## Prevemos que testamos metade do tempo
Pergunte a alguém que programa quanto do tempo vai para testes. Pessoas acompanhadas por Beller e colegas achavam que era metade. O registro mostrou um quarto. E metade delas não testava nada durante o período [@beller2019, resumo].

Não é mentira. É memória. O teste que falha irrita e fica na lembrança. O teste que ninguém escreveu não deixa marca nenhuma. Se você quer saber quanto testa, não se pergunte. Conte.

## Prevemos que o defeito é um intervalo no trabalho
Quem começa costuma planejar assim: "escrevo na segunda e na terça, e se aparecer algum defeito eu vejo". Nas sessões de Alaboudi e LaToza, quem estava criando uma função nova parava para consertar algo que tinha acabado de quebrar, em média, depois de oito minutos escrevendo. Foram 40% do tempo dessas sessões [@alaboudi2021, seção 4.1].

A boa notícia vem junto. O defeito que você acabou de criar é barato. O que outra pessoa encontrou depois custa caro.

```svg alt="Barra curta de 6 minutos para o defeito que a pessoa acabou de criar e barra longa de 51 minutos para o defeito relatado por outra pessoa" legenda="O comprimento são os minutos médios. O espalhamento é grande: um defeito relatado pode levar dez minutos ou duas horas. Números de Alaboudi e LaToza."
<svg viewBox="0 0 400 222" font-family="system-ui"><rect width="400" height="222" fill="#0f1419"/><text x="20" y="28" font-size="16" text-anchor="start" fill="#a9b7c6" font-weight="600">minutos por defeito, em média</text><text x="20" y="64" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">que a própria pessoa acabou de criar</text><rect x="20" y="74" width="38.4" height="30" rx="4" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="68.4" y="95" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">6 min</text><text x="20" y="134" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">que outra pessoa relatou</text><rect x="20" y="144" width="326.4" height="30" rx="4" fill="#3d3517" stroke="#facc15" stroke-width="2"/><text x="336.4" y="165" font-size="17" text-anchor="end" fill="#facc15" font-weight="700">51 min</text><text x="20" y="206" font-size="15" text-anchor="start" fill="#a9b7c6" font-weight="400">15 sessões gravadas, 11 pessoas</text></svg>
```

Seis minutos contra 51 são médias muito espalhadas, e as pessoas eram experientes. Quem escolheu consertar um defeito relatado também escolheu, quase sempre, um caso difícil. Mesmo com essas ressalvas, a comparação apoia um hábito: rodar o teste a cada pedaço pequeno, e não no fim da tarde. Às 9h08, você ainda lembra o que mudou às 9h.

# rodar
## A folha inteira, com os números que somam
Aqui está a semana de Iraê, em horas. Os números são inventados e somam certo, para você poder conferir.

| Tipo de trabalho | Seg | Ter | Qua | Qui | Sex | Total |
|---|---|---|---|---|---|---|
| Ler e entender | 3,5 | 2 | 1 | 1,5 | 1 | **9** |
| Testar e achar defeitos | 1 | 1 | 2 | 2 | 1,5 | **7,5** |
| Escrever código | 1,5 | 1 | 2,5 | 1 | 1 | **7** |
| Conversar e visitar | 1,5 | 1 | 2 | 1 | 1,5 | **7** |
| Travada ou esperando | 0 | 3 | 0 | 0 | 1 | **4** |
| Revisão, dos dois lados | 0 | 0 | 0,5 | 2 | 1 | **3,5** |
| Anotar e aprender | 0,5 | 0 | 0 | 0,5 | 1 | **2** |
| **Dia** | **8** | **8** | **8** | **8** | **8** | **40** |

Três leituras saem dela, e nenhuma saía da frase "foi uma semana normal".

A primeira: ler, testar e escrever somam 23,5 horas, quase 59% da semana. É o trabalho que Iraê imaginava fazer o tempo todo. A segunda: das quatro horas paradas, três têm conserto na mão dela, e uma depende do time de acessos. A terceira: na quarta-feira, o dia em que ela mais escreveu, ela também saiu do prédio. As duas coisas convivem quando o resto do dia não está picado.

## A mesma semana, vista por cinco pessoas
Peça a cinco pessoas que contem a semana de Iraê. As cinco vão dizer a verdade, e nenhuma vai contar a mesma semana.

| Quem | O que viu | O que não tinha como ver |
|---|---|---|
| Otoniel | uma pergunta na terça, um código razoável na quinta | as duas horas antes da pergunta |
| Lindalva | uma moça que perguntou e pediu licença | que o pedido dela entrou na lista do time |
| Guiomar | a tela pronta na sexta, menos um pedaço | por que faltou o pedaço |
| o estagiário | dois comentários gentis no código dele | que foram os primeiros da vida dela |
| Iraê | tudo, e com vergonha da terça | que Otoniel achou a pergunta boa |

O que não apareceu para ninguém foi o mapa de segunda-feira, a palavra *display* anotada e as duas horas de terça. Repare que a lista mistura coisas boas e ruins. Trabalho invisível não é só mérito escondido. É também problema escondido, e os dois somem do mesmo jeito.

A última linha da tabela pede atenção. Iraê passou o resto da terça achando que tinha se exposto. Otoniel, no mesmo dia, comentou com Guiomar que a pergunta veio "com o que ela já tinha tentado, e por isso levou dez minutos". Ele não disse isso a ela. Seria de graça. Quem revisa ou orienta alguém pode fazer hoje mesmo: dizer em voz alta que a pergunta foi boa.

## Sete jeitos de ficar travada
"Travei" parece uma coisa só. Um grupo de pesquisa pôs dez estudantes avançados para mudar um sistema que não conheciam, metade com ajuda de inteligência artificial e metade sem. Nove travaram ao menos uma vez. Olhando as gravações, os autores separaram sete situações [@anderson2026, seção 4.2]. Pusemos ao lado de cada uma um exemplo da semana de Iraê e a saída que costuma servir. Os exemplos e as saídas são desta aula.

| Situação | Na semana de Iraê | Saída |
|---|---|---|
| Não entendi quase nada | segunda, 9h | desenhar o caminho do dado antes de mexer |
| Entendi errado e não sei | terça: 24 unidades lidas como 24 caixas | contar a alguém o que você **acha** que é |
| O plano não cabe | o envio depende de um acesso que não veio | voltar a quem combinou o caminho |
| Sei o quê, não sei como | "preciso guardar a contagem, e não sei onde" | procurar no próprio sistema onde alguém já fez igual |
| Fiz certo com um erro bobo | um sinal trocado | ler a mensagem de erro inteira, em voz alta |
| Não parei para olhar | trocar, rodar, trocar de volta | o relógio combinado |
| Olhei tudo e não faz sentido | o teste passa, a tela não | reduzir até o menor caso que ainda falha |

A segunda linha é a mais traiçoeira. Quem entendeu errado não se sente perdida, e sim quase lá. Foi o que segurou Iraê por três horas. Ela procurava um defeito na conta, e a conta estava certa. Errada estava a palavra.

Nenhum teste dela acharia isso. Uma frase dita em voz alta acharia: "tenho 24 caixas aqui". Otoniel conhecia a palavra. É por isso que "o que eu acho que está acontecendo" é a parte mais importante de um pedido de ajuda. Ela deixa a outra pessoa ver o seu mapa.

## O papel de Lindalva
Na quarta-feira, Iraê descobriu uma coisa que ninguém tinha pedido para ela descobrir. Lindalva conta as caixas em um papel, porque a tela apaga tudo quando um cliente chama. O papel é o que faz a devolução funcionar. E a regra da rede diz que a contagem tem de ser feita na tela.

Contar ao time parece o certo a fazer. Só que há gente dentro dessa informação.

- **Lindalva** resolveu um problema real sem ajuda de ninguém. Se a história chegar torta, vira "a atendente que não segue a regra".
- **O gerente da loja** assina que a contagem é feita na tela. Ele pode não saber do papel, ou pode saber e ter preferido não dizer.
- **Otoniel** prometeu a tela para sexta. Uma novidade na quarta mexe na data.
- **Iraê** tem quatro meses de casa e foi lá "só para ver".

São pelo menos três caminhos, e cada um cobra alguma coisa. Ela pode calar e entregar o que foi pedido: a tela sai na sexta, e o papel continua. Pode escrever ao grupo inteiro que a loja usa papel: o problema aparece rápido, e Lindalva paga por ele. Ou pode contar o **problema** sem apontar a **pessoa**, depois de perguntar a ela.

Antes de sair, Iraê perguntou: "posso contar isso ao time? Digo que a tela perde a contagem, sem dizer o nome da loja". Lindalva pensou um pouco. "Pode dizer que fui eu. Já reclamei duas vezes, e ninguém ouviu." A resposta mudou o que Iraê levava. O papel não era um desvio escondido. Era um pedido antigo que se perdeu.

No canal do time, ela escreveu: "Visitei a loja do Heliópolis. Se um cliente chama no meio da contagem, a tela perde tudo, e por isso contam no papel. Lindalva já avisou duas vezes e autorizou dizer o nome dela. Isso não estava na tarefa. Entra agora, e a data muda, ou fica para a próxima?".

Repare na última frase. Iraê não decidiu por conta própria aumentar a tarefa, que é o engano clássico de quem começa. Também não engoliu o achado. Ela pôs o preço ao lado e entregou a escolha a quem prometeu a data.

## Como visitar quem usa o que você faz
Duas horas em uma loja mudaram mais a tela do que as duas horas de revisão. Nem todo time deixa um júnior sair da mesa, e pedir já é um bom gesto. Se der, prepare a visita assim.

1. **Avise quem manda na loja, e diga o motivo verdadeiro.** "Quero ver como a devolução é feita antes de mudar a tela." Quem recebe uma visita sem motivo pensa em fiscalização.
2. **Peça para ver, e não para ouvir.** "Como você faz?" traz a versão oficial. "Pode fazer uma agora, comigo aqui?" traz o papel.
3. **Fique calada nos primeiros dez minutos.** A vontade de explicar a tela nova é grande. Se você explica, a pessoa passa a concordar.
4. **Anote o que a pessoa faz antes e depois da tela.** Quase todo o trabalho mora ali: separar, contar em voz alta, atender alguém, voltar.
5. **Pergunte o que ela já pediu.** Muitas vezes o defeito que você "descobriu" tem dois anos.
6. **Antes de sair, combine o que pode ser contado.** Com nome ou sem nome. A pessoa mostrou como trabalha de verdade, e isso pode custar caro a ela.
7. **Volte.** Uma mensagem uma semana depois, "entrou na lista, ainda sem data", vale mais do que parece. Lindalva tinha ouvido silêncio duas vezes.

E cuidado com o tamanho da descoberta. Você viu uma loja, uma pessoa e uma manhã. Escreva ao time "na loja do Heliópolis, com Lindalva", e não "as atendentes não usam a tela". Outras 37 lojas podem fazer de outro jeito.

## A primeira revisão que você faz
Na sexta, esperando o acesso, Iraê leu o código do estagiário e deixou dois comentários. Quase não deixou. "Quem sou eu para revisar alguém?"

Um estudo feito em duas universidades da Paraíba, com 225 estudantes da primeira disciplina de programação, ajuda a responder. Em um dos cursos, 68% dos estudantes tiveram dicas consideradas úteis pelos professores. Acertavam sobretudo quando apontavam código mais complicado do que precisava [@andrade2018, p. 5 a 7]. Os professores reclamaram de outra coisa: dicas mal explicadas ou com a palavra técnica errada [@andrade2018, p. 35].

Saiba o tamanho disso. São estudantes, comentando exercícios de sala, e "útil" foi a opinião dos professores. A melhora do código depois das dicas apareceu, sem dados suficientes para garantir que não foi acaso [@andrade2018, resumo].

Mesmo assim, há um caminho aí para quem é júnior. Você não precisa saber mais do que a outra pessoa para dizer "li três vezes e não entendi esta linha". Isso é um fato, só você pode dar, e costuma apontar um lugar em que a próxima pessoa também vai tropeçar. O que a pesquisa pede é que você diga onde e por quê.

# linhas
## Quinta-feira por dentro: sete comentários, um a um
Duas horas para responder a uma revisão parecem muito. Veja no que elas foram.

| Comentário de Otoniel | O que Iraê fez | Minutos |
|---|---|---|
| "Falta o caso da lista vazia" | escreveu o teste, que falhou, e consertou | 30 |
| "`qtd` de quê?" | trocou o nome para `unidades` | 5 |
| "Esta conta já existe em outro lugar" | procurou, achou e usou a que existia | 25 |
| "Quebre esta função em duas" | quebrou | 15 |
| "Mensagem de erro para quem lê no balcão, por favor" | reescreveu com a frase que Lindalva usaria | 10 |
| "Cuidado com o fuso aqui" | não entendeu, e perguntou | 10 |
| "Eu tiraria este passo de confirmação" | discordou | 25 |

O sétimo merece a história inteira. Otoniel achava que confirmar antes de fechar a nota era um clique a mais. Iraê tinha visto, na véspera, Lindalva ser chamada três vezes durante uma contagem. Ela escreveu: "Na loja, a pessoa é interrompida no meio. Sem a confirmação, um toque sem querer fecha a nota com a contagem pela metade, e a distribuidora já recebeu. Você vê outro jeito de evitar isso?". Ele respondeu: "Não tinha pensado na loja. Deixa".

Discordar de quem sabe mais dá medo, e às vezes está certo ter medo de estar errada. O que sustentou a resposta não foi coragem. Foi um fato que só ela tinha, dito com a consequência, e uma pergunta aberta no fim. Se Otoniel respondesse "dá para desfazer em um toque, veja aqui", ela teria mudado de ideia sem perder nada. Quando você não tem um fato novo, faça o que a revisão pede e pergunte o motivo depois.

## Como anotar uma semana sem virar outro trabalho
A folha de Iraê levou menos de dez minutos por dia. O jeito dela:

1. **Um papel ao lado do teclado.** Cada vez que muda de atividade, a hora e uma palavra: "9h ler", "10h15 reunião".
2. **Sete palavras fixas.** Ler, testar, escrever, conversar, parada, revisão, anotar. Com vinte categorias, ninguém continua até quarta.
3. **Uma marca para a última ideia nova.** Um risquinho sempre que ela tenta algo que ainda não tentou. Quando o relógio passa de 40 minutos sem risquinho, é hora de escrever a alguém.
4. **Soma só na sexta.** Somar todo dia dá vontade de arrumar os números.
5. **Uma pergunta no fim:** o que eu faria diferente na terça?

Faça isso por uma ou duas semanas, e pare. O objetivo é enxergar, e não viver com um cronômetro. Se uma semana for muito estranha, com feriado, mudança de casa ou sistema fora do ar, anote mesmo assim e escreva ao lado o que houve. Semana estranha também acontece todo mês.

## O que uma folha diz quando se repete
Uma semana é um retrato. Três semanas parecidas são um aviso. Estes são desenhos que aparecem em folhas de quem começa, e com quem vale conversar. É experiência reunida pela aula, e não resultado de pesquisa.

| O que se repete | O que pode ser | Primeira conversa |
|---|---|---|
| ler ocupa quase tudo, por mais de um mês | as tarefas não têm começo claro, ou ninguém mostrou o mapa | com quem revisa: "por onde você começaria?" |
| travada passa de cinco horas por semana | as perguntas saem tarde, ou faltam palavras do negócio | com você mesma, e depois com quem conhece o negócio |
| esperando passa de cinco horas | acessos e revisões demoram | com quem chefia, levando datas |
| conversar passa da metade | convidam você para tudo, ou você é a ponte de um conflito alheio | com quem convida: "preciso estar nesta?" |
| revisão é zero | ninguém lê o que você faz | com quem chefia, nesta semana |
| anotar e aprender é zero | não sobra nada para o mês que vem | com quem define o tamanho das tarefas |

A linha da revisão é a mais séria, e é a que menos incomoda, porque não dói. Um júnior sem revisão entrega depressa e aprende devagar. Se duas semanas passam sem um comentário, peça: "pode olhar com mais rigor desta vez? Quero saber o que você mudaria".

Os limites de cinco horas são um ponto de partida para a conversa, escolhido por nós. Troque pelo que fizer sentido na sua equipe.

## Ler código dos outros tem uma ordem
Quem entrevistou pessoas no começo da carreira ouviu, de quase todas, que lidar com programas antigos foi penoso, e que a faculdade preparava pouco para isso [@craig2018, p. 142 a 144]. Ajuda ter uma ordem. Esta é uma proposta da aula, e não o resultado de um experimento.

1. **Comece pelo que se vê.** Abra a tela, aperte o botão, anote o que entrou e o que saiu.
2. **Siga um dado só.** Escolha um lote e vá atrás dele. Não tente entender o programa: tente entender o caminho daquele lote.
3. **Procure os testes.** Se existirem, eles contam o que alguém esperava. Muitas vezes são a melhor documentação que há.
4. **Anote as palavras, e não só as funções.** "Display", "lote", "nota". O nome estranho no código é, quase sempre, um nome comum em alguma loja.
5. **Escreva três linhas para a próxima pessoa.** O mapa de segunda-feira vai para onde o time guarda documentos. Foi o único produto daquele dia, e o estagiário novo usou na semana seguinte.

A quarta dica teria poupado a manhã de terça. "Display" estava na lista de palavras desconhecidas desde segunda. Iraê anotou, e não perguntou.

## Quanto custa a sua pergunta para quem responde
Quem começa costuma imaginar esse custo no escuro, e imagina alto. Vale fazer a conta com calma, dos dois lados.

Uma pergunta como a de terça custou a Otoniel dez minutos, mais o tempo de voltar ao que ele fazia. O silêncio custou a Iraê duas horas. Uma das pessoas observadas por Begel e Simon disse algo parecido: em cinco minutos de conversa se descobre o que levaria um dia lendo código e documentos [@begelsimon2008, seção 5.1].

Isso não faz de toda pergunta uma boa pergunta. Cinco mensagens soltas em uma manhã quebram cinco vezes a atenção de alguém. Três cuidados mudam a conta:

- **Juntar o que pode esperar.** Dúvidas que não travam nada vão para uma lista e saem juntas, na hora combinada.
- **Mandar a que trava na hora em que trava.** Essa não entra na lista.
- **Escrever de modo que a resposta caiba em uma linha.** "24 é caixa ou unidade?" se responde andando. "Não entendi a devolução" pede uma reunião.

E existe o outro lado, que não é seu. Se a única pessoa que sabe as respostas está sempre em reunião, o problema é de quem organiza o time. Diga isso como fato: "esta semana, três dúvidas esperaram mais de um dia. Existe outra pessoa a quem eu possa perguntar?".

## Reunião do time: o que levar em trinta segundos
Em um estudo com pessoas que mudaram de equipe em uma empresa grande, 78% de quem respondeu ao questionário concordou que reuniões curtas do time ajudam a ver o quadro inteiro [@ju2021, tabela III]. Alguns entrevistados usavam esse momento para fazer perguntas. Outros achavam a quantidade de informação demais.

Para quem é júnior, três frases dão conta: o que mudou desde ontem, o que está parado, de quem preciso. A segunda é a que todo mundo pula. Se dá vergonha dizer "travei", tente a forma neutra: "a contagem está parada desde as 11h, e perguntei ao Otoniel". Sujeito da frase: a contagem. Não é você que está quebrada.

E há uma quarta frase, para usar uma vez por mês: "uma coisa que eu não entendo é por que fazemos assim". Quem chegou há pouco ainda estranha. Depois de um ano, ninguém mais vê o papel de Lindalva.

## Esperar bem
Naquele mesmo estudo, uma pessoa contou que trabalhava com outros times e não recebia a revisão deles a tempo. Os autores notaram que a espera derrubava a vontade e a confiança de quem tinha acabado de chegar [@ju2021, seção III.A.3]. Não é só o tempo perdido. É ficar pensando se a culpa é sua.

Dá para fazer três coisas. **Pedir antes:** o acesso de sexta podia ter sido pedido na segunda, quando a tarefa foi combinada, com uma pergunta: "do que esta tarefa vai depender que não é nosso?". **Pedir com data:** "preciso até quinta ao meio-dia para testar na sexta; se não der, quem mais posso procurar?". **Ter uma fila curta de coisas pequenas:** um teste que falta, um texto de ajuda, um código para ler. Não comece outra tarefa grande para encher uma hora.

# quebre
## O que esta semana inventada não mostra
Uma semana escolhida para uma aula fica arrumada. A sua vai ter coisas que não couberam aqui: a manhã em que o sistema das lojas cai e todo mundo larga o que está fazendo, a semana inteira de treinamento, o dia sem tarefa nenhuma. Begel e Simon viram pessoas com semanas quase opostas na mesma empresa: uma passava o tempo lendo documentos, outra fechava defeitos em série [@begelsimon2008, seção 4.1].

Por isso, não use a tabela de Iraê como nota. "Escrevi só cinco horas" não quer dizer que você está pior do que ela. Quer dizer que você tem uma pergunta para fazer: o que ocupou o resto?

## A semana seguinte foi outra
Para você não guardar uma semana só, aqui está a próxima, também inventada. Na segunda, o sistema das lojas ficou lento, e o time inteiro parou para ajudar. Na quarta e na quinta houve treinamento.

| Tipo de trabalho | Primeira semana | Semana seguinte |
|---|---|---|
| Ler e entender | 9 | 5 |
| Testar e achar defeitos | 7,5 | 8 |
| Escrever código | 7 | 2,5 |
| Conversar e visitar | 7 | 7,5 |
| Travada ou esperando | 4 | 2 |
| Revisão, dos dois lados | 3,5 | 2 |
| Anotar e aprender | 2 | 13 |
| **Total** | **40** | **40** |

Se alguém medisse Iraê pelo código, diria que ela caiu para um terço. Na mesma semana ela ajudou a achar o motivo da lentidão, lendo registros em voz alta enquanto Otoniel testava, e aprendeu uma ferramenta que usaria o ano inteiro.

Se a sua equipe trabalha à distância, espere outra diferença. A visita à loja vira uma chamada, a pergunta no corredor vira mensagem escrita, e ninguém vê a sua cara de quem travou há duas horas. O aviso precisa ser mais cedo e mais claro, porque ele é o único sinal. A aula [aula:remoto] trata disso.

## A folha de horas nas mãos erradas
Iraê fez a folha para ela. Na segunda-feira seguinte, Guiomar, que chefia o time, viu o papel e gostou. "E se todo mundo fizesse, e me mandasse na sexta?"

A ideia parece boa e muda tudo. Uma anotação para si mesma aceita a verdade: "terça, três horas parada". Uma anotação que vai para a chefia pede defesa. Na primeira semana, "parada" vira "investigação". Na terceira, a coluna some. A folha continua sendo preenchida e deixa de medir.

Guiomar não quer vigiar ninguém. Ela quer saber por que a devolução atrasou, e tem esse direito. O que Iraê propôs foi separar as duas coisas: "a folha é minha, porque se for para mandar eu vou arrumar. Mas posso contar ao time, toda sexta, uma coisa que me travou e o que ajudaria". Guiomar aceitou, e Iraê pediu que a chefe começasse. Na primeira sexta, Guiomar contou que tinha passado dois dias travada em uma planilha de orçamento.

Se no seu trabalho a anotação de horas é obrigatória, por contrato ou para cobrar de um cliente, preencha com honestidade e guarde a sua, à parte. São dois documentos com dois usos. Sobre medir o trabalho de uma pessoa por números, veja [aula:prodindividual].

## A ajudante que responde a qualquer hora
Muita gente nova pergunta primeiro a uma inteligência artificial. Há bons motivos: ela não se cansa, não está em reunião e não faz cara feia. Em um estudo com dez juniores, um deles contou ter ouvido de quem o orientava, com outras palavras, que havia resposta para tudo na internet, e entendeu aquilo como "por que você me pergunta tanto?" [@feng2026, seção 4.3.1].

Ela ajudaria Iraê na terça? Provavelmente não. Se você escreve "tenho 24 caixas e devia ter 2", a resposta vai procurar um defeito na conta, porque foi isso que você contou. O grupo que estudou as sete formas de travar viu isso acontecer: uma pessoa com o entendimento errado passou o entendimento errado à ferramenta, que o devolveu reforçado. Outra ficou uma hora presa por causa de uma suposição que a própria ferramenta tinha feito [@anderson2026, seção 4.2]. Também houve o contrário, com a ferramenta insistindo no certo até a pessoa perceber.

Uma regra que cabe em uma linha: **pergunta sobre a linguagem, a máquina costuma saber. Pergunta sobre a farmácia, só a farmácia sabe.** "O que significa este erro?" vai para a ferramenta. "O que é um *display* aqui?" vai para uma pessoa. E, antes de colar código ou dados em uma ferramenta, confira se a empresa permite. Dado de cliente e de receita médica não sai de casa para tirar dúvida.

## As horas que não entraram na folha
A folha soma 40. Na quinta à noite, Iraê ficou até as dez relendo os comentários de Otoniel. Ela não anotou.

Entre quem respondeu ao questionário de Zhao e Tsuboi, há pessoas que preferiam gastar muito tempo fora do expediente a incomodar os colegas com perguntas [@zhao2024, seção 7.1]. O custo dessa escolha fica invisível para todos. A chefia vê a tarefa pronta e conclui que cabia na semana. A próxima vem do mesmo tamanho.

Uma noite de vez em quando, por vontade, é da vida de quem gosta do que faz. Todas as quintas, em silêncio, é uma informação falsa entregue ao time. Diga: "terminei, e precisei de quatro horas além do horário. Na próxima, ou a tarefa é menor, ou começo com ajuda". As regras de jornada e o que fazer quando elas não são cumpridas estão em [aula:sustentavel].

## Até onde lemos
Das dez obras desta aula, três foram lidas inteiras, seis em parte e uma só no resumo. As duas medidas mais fortes, a de Xia e a de Beller, viram o computador, e não a conversa. Os dois estudos com vídeo têm dez e onze pessoas. Nenhum acompanhou alguém no primeiro emprego por meses, no Brasil. O que se pode levar com segurança: escrever é uma fatia menor do que parece, ler pesa mais no começo, e quem trava costuma demorar a dizer.

# agora
## Exercícios
::: exercicio 1. Travada ou esperando?
Classifique: (a) você pediu um acesso há dois dias e ninguém respondeu; (b) você está há uma hora no mesmo erro e ainda não contou a ninguém; (c) a revisão do seu código está com Otoniel desde ontem; (d) você leu o mesmo arquivo três vezes. Diga o próximo gesto de cada uma.
:::

::: solucao
(a) Esperando. Pergunte de novo, com a data em que faz falta e quem mais poderia resolver. (b) Travada. Escreva a mensagem agora. (c) Esperando. Diga a ele o que a demora segura e ofereça uma leitura em conjunto de dez minutos. (d) Depende, e essa é a resposta certa: se na terceira leitura você ainda descobre algo, anda. Se não, travou. O risquinho da última ideia nova decide.
:::

::: exercicio 2. Refaça a conta
Na semana seguinte, Iraê passa a perguntar depois de 40 minutos sem ideia nova. Suponha que ela trave duas vezes, 20 minutos de tentativa útil antes dos 40, e que a resposta demore 30 minutos, em que ela faz outra coisa. Quantas horas ficam na linha "travada"? Compare com a terça-feira.
:::

::: solucao
A linha "travada" recebe só os 40 minutos sem ideia nova, porque os 20 anteriores andavam e os 30 da espera foram usados. São $2 \times 40 = 80$ minutos, ou 1h20. Na terça, uma única parada levou 3 horas: cerca de uma hora de tentativa e duas de repetição. A conta supõe que há quem responda em meia hora. Se no seu time a resposta demora um dia, a mudança que falta não é sua, e vale mostrar esta conta a quem chefia.
:::

::: exercicio 3. Reescreva a sexta
Iraê disse "foi uma semana normal". Escreva o que ela poderia dizer em até quatro frases, sem dramatizar e sem esconder. Depois troque com alguém e deem nota.
:::

::: solucao
**Uma resposta possível.** "A devolução está pronta e testada, menos o envio, que depende de um acesso. Fiquei três horas parada na terça porque li 24 unidades como 24 caixas: a palavra *display* não está explicada em lugar nenhum, e já escrevi três linhas sobre ela. Descobrimos na loja que a tela perde a contagem, e isso entra na próxima. Para a próxima tarefa, eu gostaria de pedir os acessos logo no primeiro dia." **Correção, de 0 a 5.** Um ponto para o que ficou pronto; um para o que falta, com motivo; um para a parada com causa, e não com desculpa; um para algo que o time ganha com a história; um para caber em quatro frases. Perde um ponto quem culpa a pessoa que escreveu o código antigo.
:::

::: exercicio 4. Um pedido que não está na tarefa
Você visita uma loja e o gerente diz: "aproveita que está aqui e tira o desconto de aniversário da tela? Ninguém usa". O que você responde, e o que faz depois? Escreva as falas.
:::

::: solucao
**Uma resposta possível.** Ao gerente: "Eu não posso decidir isso sozinha, porque as outras 37 lojas usam a mesma tela. O que acontece aqui quando ele aparece?". Depois de ouvir: "vou levar o que o senhor me contou, com a sua autorização, e digo até sexta quem está vendo". Ao time: o pedido, o motivo que ele deu, a loja, e a pergunta sobre quem decide descontos. **Correção, de 0 a 5.** Um ponto por não prometer; um por não recusar com "não é comigo" e virar as costas; um por perguntar o motivo, que pode ser outro problema; um por combinar um retorno com data; um por levar o assunto à pessoa certa. "Ninguém usa" é a opinião de uma loja. Alguém precisa conferir nas outras.
:::

## Um estudo pequeno que cabe em dois meses
**Pergunta.** Quem está no primeiro ano de profissão acerta quanto tempo passa escrevendo código? **Método.** Trinta pessoas dizem, na segunda-feira, que parte da semana acham que será de escrita. Depois anotam as horas por cinco dias, com as sete palavras desta aula. **Medida.** A diferença entre o previsto e o anotado. **Ameaças.** Anotar muda o comportamento; quem aceita participar pode ser mais organizado; e a palavra "ler" pode querer dizer coisas diferentes, por isso duas pessoas devem classificar os mesmos exemplos antes de começar. **Ética.** Nenhuma chefia vê folha com nome, e isso é dito por escrito antes.

# lembrar
## Um degrau acima
**Quem é pleno** olharia a folha de Iraê e veria a dependência: o acesso à distribuidora era previsível na segunda. Nesse degrau, descobrir do que a tarefa depende passa a ser parte da tarefa.

**Quem dirige** lê a mesma folha e deveria se incomodar com duas linhas. Uma palavra do negócio, *display*, custou três horas a quem chegou há pouco, e vai custar de novo à próxima pessoa, porque nunca foi escrita. E Lindalva reclamou duas vezes sem que nada voltasse para ela. Nenhuma das duas falhas é de Iraê, nem de Otoniel. São caminhos que a empresa não construiu: um lugar para as palavras da casa e um jeito de o pedido da loja chegar a quem faz a tela. A pergunta para a diretoria é de dinheiro e de gente: quantas horas por mês pagamos para que pessoas novas descubram sozinhas o que alguém aqui já sabe?

## O que ainda está em aberto
::: aberto Quanto tempo sozinha é bom para aprender?
Perguntar cedo poupa horas. Tentar sozinha também ensina, e ninguém sabe dizer onde está a troca certa para quem começa em software. Na busca que fizemos, não encontramos um experimento em empresa. **Como investigar:** sortear o limite (20, 40 ou 90 minutos) por tarefa, e medir, três semanas depois, quem resolve uma tarefa parecida sem ajuda. **Ameaça:** a tarefa parecida pode ser mais fácil do que a primeira.
:::

::: aberto O registro no computador vê o trabalho?
Os estudos grandes contam o que passa pela tela. A visita de quarta-feira não apareceria em nenhum deles, e foi a hora que mais mudou o produto. **Como investigar:** juntar, para as mesmas pessoas, o registro automático e um diário curto. **O que mudaria esta aula:** descobrir que as horas fora da tela não preveem nada sobre a qualidade do que sai.
:::

## Para a segunda-feira
- Um papel, sete palavras, cinco dias. Some na sexta.
- Faça um risquinho a cada ideia nova. Quarenta minutos sem nenhum: escreva a alguém.
- No primeiro dia da tarefa, pergunte do que ela depende que não é do seu time, e peça já.
- Pergunte o significado de uma palavra que você anotou e deixou passar.
- Na sexta, conte ao time uma coisa que travou você e o que teria ajudado.
