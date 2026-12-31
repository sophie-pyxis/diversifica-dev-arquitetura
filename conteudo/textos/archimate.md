# ideia
## Uma linguagem de desenho é uma promessa entre quem desenha e quem lê
Uma caixa com o nome "agenda" não está errada. Ela só não promete nada. ArchiMate existe para que a caixa e a seta prometam alguma coisa, a mesma para todos.

Marc Lankhorst, Erik Proper e Henk Jonkers contam, no resumo do artigo que documenta o desenho da linguagem, de onde veio a necessidade: em muitas organizações, uma visão integrada do negócio e da tecnologia ainda estava longe de existir, e sem ela não se analisa o efeito de uma mudança que atravessa as duas. A linguagem nasceu com a intenção declarada de virar um padrão aberto, com uma estrutura que se pudesse estender sem perder a clareza [@lankhorst2010].

::: definicao Modelo, visão e notação, nesta aula
Um **modelo** é uma lista de elementos e de relações entre eles. Cada elemento tem um **tipo**, e cada relação tem um **tipo** e um **sentido**.

Uma **visão** é um recorte do modelo, escolhido para responder à pergunta de alguém.

A **notação** é o conjunto de formas, cores e pontas de seta que mostra o recorte.

A **gramática** diz que tipos de relação podem ligar que tipos de elemento, e em que sentido.
:::

A lista da primeira passada, com quem age, o que se faz e as frases, já é um modelo. Ela não tem um único desenho. Isso surpreende quem acha que ArchiMate são os símbolos. Os símbolos são a parte que se vê. A gramática é a parte que trabalha.

## A briga entre rigor e liberdade é mais velha que o computador
Zoe Zarwin e colegas contam a história dos modelos desde muito antes dos sistemas. Tabuletas de argila com marcas para cabras e quantidades já eram modelos com uma convenção. Conforme as marcas ficaram complicadas, apareceram divisórias na tabuleta, para dizer que tipo de coisa ia em cada parte [@zarwin2014, p. 10-11]. Milênios depois, o formulário de papel fez o mesmo: o espaço em branco é a gramática, e o que se escreve nele é o modelo [@zarwin2014, p. 15].

Duas observações deles servem para a clínica. A primeira: em todas as épocas aparece a tensão entre mais formalidade e mais flexibilidade [@zarwin2014, p. 14]. A discussão entre Iolanda e Téo não é sinal de equipe imatura. Ela vem com o ofício.

A segunda é sobre conferência. Antes das máquinas, quem garantia que o texto seguia a regra era o próprio escriba, e por isso o treinamento era longo [@zarwin2014, p. 13]. Hoje a ferramenta confere a forma, e muita gente concluiu que o treinamento perdeu a função. O que sobrou para ele é a parte que a ferramenta não faz: escolher bem o que dizer.

## Certo na gramática, falso no mundo
"A costureira ajusta o vestido" é uma frase bem formada. Também pode ser mentira: quem ajustou foi a irmã dela. A gramática não sabe disso, e nenhuma ferramenta de desenho saberá.

Cameron Spence, em tese de doutorado na Universidade de Reading, organizou essa diferença em três perguntas para um conjunto de modelos, partindo de trabalhos anteriores sobre qualidade de modelos:

1. **Sintaxe.** O desenho segue a linguagem combinada?
2. **Verdade.** O que ele afirma acontece mesmo?
3. **Completude.** Falta algum desenho que deveria existir?

As três têm respostas separadas [@spence2021, p. 177-178]. Um modelo pode ser impecável na primeira e errado na segunda. Foi o que aconteceu na clínica, na parte "Quebre de propósito": as regras passavam, e o sentido estava trocado.

Guarde a ordem de custo. A primeira pergunta um programa responde em segundos. A segunda exige alguém da recepção lendo em voz alta. A terceira exige saber para que servem os modelos. Quando uma equipe diz "o modelo está validado", pergunte qual das três foi respondida. Quase sempre foi a primeira, que é a mais barata.

## O que mudou na versão 4, e o que isso faz com o seu desenho
A versão 3 é de 2016. A 3.1 veio em 2019 e a 3.2, em 2022, com melhorias pequenas. A 4 saiu em abril de 2026 [@opengroup2026] e mexeu mais fundo. Quem conta é Lankhorst, que coordenou o desenvolvimento da linguagem desde o início [@lankhorst2026]. O texto da especificação exige registro e aceite de licença, e esta aula **não** o leu: trabalha com o que o autor publicou abertamente.

| Mudança | O que era | O que passa a ser | Efeito no desenho da clínica |
|---|---|---|---|
| Menos conceitos | 60 | 42 | menos para estudar em uma manhã |
| Comportamento comum | processo de negócio, de aplicação e de tecnologia, separados | um conceito só de processo | "Confirmar presença" não precisa mais nascer humano ou automático |
| Domínios no lugar de camadas | um bolo, com o negócio em cima | partes sem ordem de importância | ninguém mais "fica embaixo" |
| Elementos retirados | contrato, lacuna, restrição, representação e as interações | viram casos de outros elementos | contrato passa a ser um objeto de negócio |
| Quantidade nas pontas da relação | não havia | mínimo e máximo | dá para dizer "todo serviço tem ao menos um processo por trás" |

A frase da primeira passada, com sujeito, verbo e objeto, continua no centro. O autor diz isso com todas as letras: a ideia segue viva, e só deixou de aparecer no desenho do quadro geral [@lankhorst2026].

O motivo para trocar "camada" por "domínio" merece atenção. A palavra antiga sugeria uma hierarquia rígida, com o negócio servido pelas aplicações e estas pela infraestrutura. Lankhorst chama isso de leitura errada da linguagem [@lankhorst2026]. Uma palavra mal escolhida ensinou por anos uma ordem que ninguém queria ensinar. É um bom aviso para os nomes que você escolhe.

A segunda linha da tabela traz a vantagem que o autor mais destaca: poder adiar a decisão sobre quem executa um processo, pessoa ou máquina. É uma vantagem real. Ela também abre um lugar para esconder uma decisão que já foi tomada. A cena de "Agora você" acontece ali.

## "Serve" é a palavra que esconde uma conversa inteira
Na clínica, "Reservar horário serve a Agendar consulta". Troque os nomes por dois consultórios e duas pacientes, e a mesma relação fica ambígua.

Julio Nardi, Ricardo Falbo e João Paulo Almeida, no Espírito Santo, analisaram os serviços em ArchiMate com uma teoria sobre compromissos entre pessoas. O exemplo deles é um seguro de carro. Duas seguradoras fazem o papel de quem segura, e John e Mary, o de quem é segurado. O desenho diz que o seguro é usado pelos segurados. Pergunta: quem tem contrato com quem? Há quatro combinações possíveis, e o desenho não distingue nenhuma [@nardi2014, p. 5]. Nem dá para saber se John já é cliente ou se é apenas alguém para quem o seguro foi oferecido.

A crítica foi feita à versão 2 da linguagem. O fundo dela continua útil: "serve" descreve uma **função** oferecida, e não a **promessa** que alguém fez a alguém. Se a pergunta for "quem reclama com quem quando atrasar?", a seta não responde. Escreva a promessa ao lado: o que foi prometido, por quem, a quem, em que prazo.

## Quem ganha com uma linguagem comum, e quem paga por ela
Uma linguagem comum tem valor por um motivo diferente de uma boa ferramenta. O martelo serve a quem o segura. A linguagem serve quando a **outra** pessoa também a conhece. Isso cria uma situação curiosa: a primeira equipe a aprender paga o estudo e quase não ganha nada, e a décima ganha muito com o que as nove anteriores pagaram.

Na Aroeira, as cinco pessoas estudaram uma manhã. O ganho apareceu quando o fornecedor leu a visão sem perguntar. Se nenhum fornecedor lesse, a manhã teria comprado só uma conversa melhor entre as cinco. Já seria algo. Mas a justificativa do projeto teria de ser essa, e não "o mercado usa".

Há também quem ganha antes de todos. Um padrão movimenta cursos, provas, certificados e ferramentas. A melhor explicação aberta sobre a versão 4 que encontramos foi escrita por alguém que trabalha em um fornecedor de ferramentas, e está em uma página que termina com um convite para conhecer o produto. Isso não torna a explicação falsa. Pede uma leitura com duas perguntas: o que essa pessoa sabe melhor do que ninguém? E o que ela não teria motivo para contar? Lankhorst sabe por que cada conceito saiu. Quantas equipes compraram a ferramenta e pararam de usar é uma pergunta para outra fonte.

A consequência prática é decidir **com quem** a sua equipe precisa se entender. Se a resposta é "com o fornecedor e com a auditoria, que já leem ArchiMate", o padrão se paga. Se é "com a recepção e com a diretora", invista em frases e em uma boa legenda, e guarde a gramática para dentro.

## Vizinhas com que é confundida
| Se você quer | Use | Por quê |
|---|---|---|
| mostrar um sistema por dentro, em níveis | [aula:c4] | tem poucos tipos e níveis com nome |
| dizer o que a organização faz, sem dizer como | [aula:mapacap] | não depende de quem executa |
| escolher entre lista, matriz e desenho | [aula:catalogos] | a mesma relação cabe nos três |
| adaptar a folha a cada público | [aula:visoes] | trata de quem lê e do que decide |
| escolher forma e cor que não confundem | [aula:notacao] | trata do olho, e não da gramática |
| seguir uma promessa até a máquina | [aula:archirastreio] | usa as relações desta aula em cadeia |

ArchiMate também não é um método. Ela não diz por onde começar nem quando parar. [aula:togaf] trata de um método, e os dois podem ser usados separados.

# imagine
## A frase da costureira acerta na ordem e engana na riqueza
**Onde a imagem acerta.** Trocar a ordem das palavras muda quem faz e quem sofre. Nenhum dicionário evita o erro, porque cada palavra está certa sozinha. No desenho é igual: caixas corretas, seta ao contrário.

**Onde engana.** O português tem milhares de verbos. ArchiMate tem um punhado de relações. "A costureira ajusta, desmancha e abençoa o vestido" vira, no desenho, uma seta só. Quem lê precisa saber que a linguagem jogou fora a diferença de propósito. Ela foi feita para o que muitos precisam dizer, e não para tudo o que alguém gostaria de dizer.

**O que esconde.** Uma frase é dita por alguém, em uma sala, com um tom. O desenho viaja sem a autora. Seis meses depois, a seta continua ali, e ninguém lembra que Iolanda a desenhou com uma dúvida. Frases têm "acho que". O desenho não tem, a menos que você invente um jeito de escrever a dúvida nele. A folha de "Agora você" reserva um lugar para isso.

# preveja
## "Com o símbolo certo, todo mundo entende melhor"
É a aposta de quem compra a linguagem para "alinhar o negócio". Spence foi testá-la. Fez 68 entrevistas com pessoas de várias empresas, metade delas desconhecidas dele. Mostrou modelos do mesmo caso de duas maneiras: com a notação de ArchiMate ou com retângulos coloridos. Pediu que explicassem, com as próprias palavras, o que cada tipo de caixa queria dizer.

O resultado foi contra a aposta. Com a notação, a nota de compreensão ficou 0,10 **abaixo**, em uma escala de 0 a 1. No domínio do negócio, 11 dos 13 conceitos foram menos bem explicados com ela [@spence2021, p. 271, 283]. Alguém comentou que o ícone de cilindro atrapalhava [@spence2021, p. 265].

Curiosamente, as pessoas acharam os elementos um pouco **mais úteis** com a notação. Essa segunda diferença pode ser acaso, e o autor diz isso [@spence2021, p. 284]. A combinação é perigosa: um desenho que parece mais sério e se entende menos.

::: limite O que esse estudo permite dizer
Quase ninguém ali tinha estudado a linguagem. Ele mede leitores de primeira viagem, que são os do balcão da clínica, e não os de quem a usa toda semana. A diferença na compreensão passou raspando no teste estatístico, com 0,046 para um limite de 0,05 [@spence2021, p. 284]. A nota foi dada pelo próprio autor. E ele avisa que testou as **caixas**, e não as setas [@spence2021, p. 287]. Não encontramos, nesta busca, um estudo equivalente sobre as setas.
:::

Um segundo experimento aponta para o mesmo lado por outro caminho. Gregor Polančič e Katja Kous mostraram a 298 pessoas, a maioria estudantes, mapas de processos com o mesmo conteúdo em notações diferentes. Uma notação criada para esse tipo de mapa venceu ArchiMate em acerto, rapidez e eficiência. E as pessoas a acharam **menos fácil** de usar [@polancic2024]. Repare no padrão que se repete: o que as pessoas dizem sobre um desenho e o que elas acertam com ele andam separados. As duas autorias ajudaram a criar a notação vencedora, o que pede cautela com o tamanho da vitória. Não muda o conselho: para saber se um desenho funciona, faça uma pergunta sobre ele, e não "ficou claro?".

A previsão melhor é modesta. Para quem vai ler uma vez, use palavras na caixa e cor com legenda. Guarde o ícone para quem vai ler cinquenta vezes.

## "A seta fala por si"
Ela fala, sim, e fala alto. Julie Heiser e Barbara Tversky mostraram diagramas de máquinas com e sem setas. Sem setas, as pessoas descreviam **como a máquina é**. Com setas, descreviam **o que ela faz**, em ordem [@heiser2006].

Leve isso para o desenho da clínica. A pessoa da recepção vê uma seta de "Reservar horário" para "Agendar consulta" e lê: *primeiro reserva, depois agenda*. A linguagem quis dizer: *a reserva ajuda o agendamento*. As duas leituras são razoáveis, e só uma está na legenda. A ponte entre o estudo e o ArchiMate é nossa: eles testaram bombas e freios, e não empresas.

Téo, de sistemas, errou de outro jeito. Ele leu a seta como **quem chama quem**, que é como se desenha chamada de programa. Lankhorst conta que essa é a discussão mais frequente quando apresenta um desenho a gente técnica, e que não existe um sentido certo: existe uma escolha feita, que é apontar para onde o serviço é entregue [@lankhorst2025].

## "Quem conhece UML já sabe"
Talvez menos gente conheça do que você imagina. Kleinner Farias e colegas ouviram 222 profissionais de 140 empresas brasileiras de tecnologia. Cerca de 28% tinham usado UML no dia a dia de trabalho [@farias2018, p. 1]. O estudo é de 2018 e a amostra não foi sorteada. Ele é suficiente para derrubar a frase "todo mundo aqui lê diagrama". Antes de supor uma linguagem comum, pergunte.

## "Se a ferramenta aceitou, está certo"
A ferramenta confere tipos. A parte "Veja acontecer" mostra que existe um erro que nenhuma conferência de tipos pode achar, e prova por quê.

# rodar
## Das 27 frases que as peças permitem, só 3 estão certas
A clínica combinou três papéis: quem age, ação e objeto. E três relações: atribuição, serve e acesso. Quantas frases diferentes dá para montar, escolhendo um papel, uma relação e outro papel?

São $3 \times 3 \times 3 = 27$. As regras da clínica aceitam uma para cada relação: quem age **faz** ação, ação **serve** a ação, ação **acessa** objeto. Três em 27. Uma frase montada ao acaso tem uma chance em nove de passar.

É por isso que conferir tipos ajuda tanto. A frase 4, "Consulta, atribuição, Agenda Web", era uma das 24 recusadas. Um programa a acharia em um piscar de olhos, e ela passou uma semana na parede.

```svg alt="Três quadros de três por três, um por relação, com 27 casas; só três têm visto: atribuição de quem para ação, serve de ação para ação e acesso de ação para objeto" legenda="A linha diz de onde a seta sai; a coluna, aonde chega. Virar uma seta espelha a casa pela diagonal. Só o visto de “serve” está em cima dela."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="115" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">atribuição</text><text x="81.5" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">Q</text><text x="114.5" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">A</text><text x="147.5" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">O</text><rect x="67" y="56" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="81.5" y="77" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="100" y="56" width="29" height="30" rx="5" fill="#173a30" stroke="#34d399" stroke-width="3"/><text x="114.5" y="77" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">✓</text><rect x="133" y="56" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="147.5" y="77" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="67" y="92" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="81.5" y="113" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="100" y="92" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="114.5" y="113" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="133" y="92" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="147.5" y="113" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="67" y="128" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="81.5" y="149" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="100" y="128" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="114.5" y="149" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="133" y="128" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="147.5" y="149" font-size="17" text-anchor="middle" fill="#64748b">×</text><text x="228" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">serve</text><text x="194.5" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">Q</text><text x="227.5" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">A</text><text x="260.5" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">O</text><rect x="180" y="56" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="194.5" y="77" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="213" y="56" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="227.5" y="77" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="246" y="56" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="260.5" y="77" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="180" y="92" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="194.5" y="113" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="213" y="92" width="29" height="30" rx="5" fill="#173a30" stroke="#34d399" stroke-width="3"/><text x="227.5" y="113" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">✓</text><rect x="246" y="92" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="260.5" y="113" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="180" y="128" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="194.5" y="149" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="213" y="128" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="227.5" y="149" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="246" y="128" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="260.5" y="149" font-size="17" text-anchor="middle" fill="#64748b">×</text><text x="341" y="24" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">acesso</text><text x="307.5" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">Q</text><text x="340.5" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">A</text><text x="373.5" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">O</text><rect x="293" y="56" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="307.5" y="77" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="326" y="56" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="340.5" y="77" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="359" y="56" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="373.5" y="77" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="293" y="92" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="307.5" y="113" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="326" y="92" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="340.5" y="113" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="359" y="92" width="29" height="30" rx="5" fill="#173a30" stroke="#34d399" stroke-width="3"/><text x="373.5" y="113" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">✓</text><rect x="293" y="128" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="307.5" y="149" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="326" y="128" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="340.5" y="149" font-size="17" text-anchor="middle" fill="#64748b">×</text><rect x="359" y="128" width="29" height="30" rx="5" fill="#17202c" stroke="#475569" stroke-width="1.5"/><text x="373.5" y="149" font-size="17" text-anchor="middle" fill="#64748b">×</text><text x="5" y="77" font-size="15" text-anchor="start" fill="#a9b7c6">Q quem</text><text x="5" y="113" font-size="15" text-anchor="start" fill="#a9b7c6">A ação</text><text x="5" y="149" font-size="15" text-anchor="start" fill="#a9b7c6">O obj.</text><path d="M180 56L279 158" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="200" y="192" font-size="15" text-anchor="middle" fill="#facc15">na linha tracejada, virar a seta</text><text x="200" y="212" font-size="15" text-anchor="middle" fill="#facc15">devolve o mesmo quadrado</text></svg>
```

Agora a pergunta que interessa: se alguém desenha uma seta **certa** ao contrário, a conferência percebe?

- Atribuição virada: ação faz quem age. Recusada.
- Acesso virado: objeto acessa ação. Recusada.
- Serve virado: ação serve a ação. **Aceita.**

::: teorema A seta virada que nenhuma conferência de tipos acha
Considere uma relação $r$ e o conjunto $P_r$ de pares de tipos que ela aceita, na ordem em que saem e chegam. Uma conferência que olha só os tipos percebe a troca de sentido de uma seta entre os tipos $a$ e $b$ se, e só se, o par $(b, a)$ **não** está em $P_r$.
:::
::: demonstracao
A conferência recebe a seta virada como o par $(b, a)$ e responde olhando apenas se ele pertence a $P_r$. Se não pertence, recusa, e a troca é percebida. Se pertence, aceita, exatamente como aceitaria uma seta que tivesse sido desenhada nesse sentido de propósito. As duas situações chegam a ela como a mesma entrada; ela não pode responder diferente.
:::

O caso mais importante é $a = b$, uma relação entre dois elementos do **mesmo** tipo. Aí o par virado é igual ao original, e a troca nunca é percebida. "Serve" liga ação com ação. É justamente a relação que a primeira passada chamou de "a que mais se inverte". O erro mais comum mora no único lugar que a máquina não vê.

Há um exemplo recente que confirma a fronteira sem querer. Vahid Tavakkoli e colegas construíram uma ferramenta que guarda o modelo em arquivos e confere as relações contra a tabela da versão 3.2. Nos testes, ela achou todos os defeitos plantados, 240 em 240 [@tavakkoli2026, p. 1]. Os oito tipos de defeito plantado incluem ponta solta, relação inválida, código repetido e dona ausente. Uma relação válida com o sentido trocado não está entre eles. A nota perfeita é verdadeira, e responde só à primeira das três perguntas.

O que pega a seta virada é ler em voz alta com quem trabalha ali. "Agendar consulta ajuda a reservar horário" soa estranho para Lia em dois segundos.

## Pular uma caixa sem mentir
Lia pergunta: "a Agenda Web ajuda o agendamento?". No modelo não há seta entre as duas. Há duas setas em sequência: a Agenda Web **faz** Reservar horário, que **serve** a Agendar consulta. Todo mundo concluiria que sim. Dá para concluir isso sempre?

Só três das relações da clínica se encaixam em sequência de um jeito que permite concluir. Esta tabela é da aula, para o recorte da clínica. A especificação tem a sua própria, maior, que não foi lida nem copiada aqui.

| Primeiro | Depois | Posso concluir | Por quê |
|---|---|---|---|
| A **faz** x | x **serve** a y | A serve a y | quem executa a ajuda, ajuda |
| A **faz** x | x **acessa** o | A acessa o | quem executa o acesso, acessa |
| x **serve** a y | y **serve** a z | x serve a z, de longe | a ajuda passa adiante, e enfraquece |
| x **serve** a y | y **acessa** o | **nada** | ajudar quem lê a ficha não é ler a ficha |

A última linha é a armadilha. Reservar horário serve a Agendar consulta, e Agendar consulta acessa a Consulta. Um leitor apressado conclui que a reserva mexe na ficha da consulta. Pode ser que sim e pode ser que não. O desenho não disse. Se a Consulta tem dado de saúde, essa conclusão errada vira uma permissão de acesso que ninguém pediu.

::: teorema Quando a cadeia permite concluir
Siga setas de $x$ até $y$, no recorte da clínica. Existe uma conclusão válida pela tabela se, e só se, nenhum "serve" vem antes de um "acessa". Quando ela existe, não depende da ordem em que você junta os pares.
:::
::: demonstracao
Uma "faz" só pode ser a primeira seta, porque sai de quem age, e nenhuma seta chega a quem age. Uma "acessa" só pode ser a última, porque chega a um objeto, e nada sai dele. No meio, só há "serve".

As cadeias possíveis são, portanto: um "faz" opcional, alguns "serve", um "acessa" opcional. Se há "serve" e depois "acessa", em algum momento os dois precisam ser juntados, e a quarta linha não conclui nada, seja qual for a ordem da junção. Se não há essa vizinhança, sobram três formas. "Faz" seguido de "acessa" dá "acessa", com uma junção só. "Faz" seguido de "serves" dá "serve": juntar primeiro os "serve" entre si, ou primeiro o "faz" com o seguinte, leva ao mesmo resultado. Só "serves" dá "serve". Em nenhum caso a ordem muda a resposta.
:::

```svg alt="Em cima, a Agenda Web faz a reserva, que serve ao agendamento, e uma seta tracejada verde liga as pontas; embaixo, a reserva serve ao agendamento, que acessa a consulta, e a ligação entre as pontas está cortada" legenda="Siga as setas cheias e pergunte se a tracejada é verdade. Em cima, sempre. Embaixo, o desenho não diz."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><rect x="8" y="18" width="116" height="46" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="66.0" y="46.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Agenda Web</text><rect x="142" y="18" width="116" height="46" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200.0" y="46.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Reservar</text><rect x="276" y="18" width="116" height="46" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="334.0" y="46.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Agendar</text><path d="M124 41L133.0 41.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M142 41L133.0 46.0L133.0 36.0z" fill="#a9bdd3"/><path d="M258 41L267.0 41.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M276 41L267.0 46.0L267.0 36.0z" fill="#a9bdd3"/><text x="133" y="84" font-size="15" text-anchor="middle" fill="#a9b7c6">faz</text><text x="267" y="84" font-size="15" text-anchor="middle" fill="#a9b7c6">serve a</text><path d="M66 64V112H334V74" fill="none" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M334 64l-6 11h12z" fill="#34d399"/><text x="200" y="106" font-size="15" text-anchor="middle" fill="#34d399">serve a: posso concluir</text><rect x="8" y="140" width="116" height="46" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="66.0" y="168.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Reservar</text><rect x="142" y="140" width="116" height="46" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200.0" y="168.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Agendar</text><rect x="276" y="140" width="116" height="46" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2"/><text x="334.0" y="168.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Consulta</text><path d="M124 163L133.0 163.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M142 163L133.0 168.0L133.0 158.0z" fill="#a9bdd3"/><path d="M258 163L267.0 163.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M276 163L267.0 168.0L267.0 158.0z" fill="#a9bdd3"/><text x="133" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">serve a</text><text x="267" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">acessa</text><path d="M66 186V234H334V196" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="3 6"/><text x="200" y="228" font-size="15" text-anchor="middle" fill="#fb8b8b">nada a concluir</text><path d="M192 240l16 16M208 240l-16 16" stroke="#fb8b8b" stroke-width="3"/></svg>
```

Pular uma caixa é uma boa maneira de fazer uma folha para a diretoria. A seta derivada precisa de uma marca, para ninguém pensar que alguém a confirmou. E ela carrega uma perda: "serve, de longe" não diz se a ajuda é indispensável. [aula:archirastreio] começa nesse ponto.

## Duas pessoas modelam o mesmo fato. Quanto elas concordam?
Uma linguagem comum só cumpre a promessa se duas pessoas, olhando a mesma clínica, escreverem as mesmas frases. Isso dá para medir em uma tarde. Dê a Nara e a Téo os mesmos 40 fatos em português comum e peça que cada um escolha a relação. Depois cruze as respostas. Os números são inventados.

| linha: Nara; coluna: Téo | faz | ajuda | usa | total |
|---|---|---|---|---|
| **faz** | 9 | 1 | 0 | 10 |
| **ajuda** | 3 | 14 | 3 | 20 |
| **usa** | 0 | 4 | 6 | 10 |
| **total** | 12 | 19 | 9 | 40 |

Eles concordam na diagonal: $9 + 14 + 6 = 29$ em 40, ou 72,5%. Parece bom. Só que parte da concordância é sorte. Se cada um respondesse ao acaso, mantendo as próprias proporções, concordariam em

$$ \frac{10 \times 12 + 20 \times 19 + 10 \times 9}{40^2} = \frac{590}{1600} \approx 36{,}9\% $$

dos casos. O que importa é quanto eles passaram disso, dividido pelo máximo que poderiam passar:

$$ \frac{0{,}725 - 0{,}369}{1 - 0{,}369} \approx 0{,}56 $$

Pouco mais da metade do caminho entre a sorte e o acordo perfeito. Essa medida é conhecida como *kappa*. O valor dela sozinho não manda fazer nada. O que manda é olhar **onde** está o desacordo. Aqui, 7 dos 11 estão entre "ajuda" e "usa". Os dois não discordam da linguagem inteira. Discordam de uma fronteira.

A conversa que resolve isso leva dez minutos, com três exemplos reais na mesa, e termina em uma frase na legenda: *"se o que chega é informação, a relação é usa; se é trabalho feito, é ajuda"*. Refaça com 20 fatos novos. Se o desacordo continuar na mesma fronteira, as duas relações talvez devam virar uma só no recorte. Uma distinção que dois colegas cuidadosos não conseguem repetir não está informando ninguém.

## Quantas traduções uma linguagem comum evita
Dá para dar um tamanho ao argumento. Suponha $n$ equipes, cada uma com o seu jeito de desenhar, e que todas precisem ler os desenhos de todas. Cada par precisa de uma tradução. São $n(n-1)/2$ pares.

| Equipes | Pares a traduzir | Equipes a treinar em uma linguagem comum |
|---|---|---|
| 2 | 1 | 2 |
| 3 | 3 | 3 |
| 5 | 10 | 5 |
| 10 | 45 | 10 |

Com duas equipes, traduzir sai mais barato: uma conversa contra dois treinamentos. Com três, empata. Com dez, a diferença é grande. É o melhor argumento a favor do padrão, e está certo dentro das suposições dele.

As suposições são fortes. A conta supõe que todas as equipes trocam desenhos com todas. Na vida, cada uma troca com duas ou três. Dez equipes que conversam em fila, cada uma com a vizinha, têm nove pares, e não 45. A conta também supõe que treinar elimina a tradução. A seção anterior mostrou que duas pessoas treinadas ainda discordam na fronteira de duas relações.

Antes de propor a linguagem para "a empresa toda", desenhe quem troca desenho com quem. É um mapa pequeno, de uma folha. As equipes no meio dele são as que se beneficiam primeiro. As da ponta vão receber um treinamento para resolver um problema que não têm, e vão dizer isso. Terão razão.

## Melhorar um acervo exige mais do que desenhar certo daqui para a frente
Spence mediu um caso de verdade. Em uma empresa, de 2.738 páginas de arquitetura, 328 seguiam a sintaxe combinada: 12% [@spence2021, p. 200, 202]. Suponha que a equipe decida: "a partir de hoje, só entra desenho certo". Quantos novos são precisos para chegar à metade?

Se há $c$ páginas certas em $n$, e entram $m$ novas, todas certas, a parte certa vira $(c+m)/(n+m)$. Para chegar a 50%:

$$ \frac{328 + m}{2738 + m} = \frac{1}{2} \quad\Rightarrow\quad m = 2082 $$

São 2.082 páginas novas e perfeitas. Corrigir as antigas daria o mesmo resultado com 1.041. E apagar as que ninguém usa costuma ser mais rápido do que as duas coisas. A conta é da aula, com os números dele.

A tese traz a regra geral. A qualidade do conjunto só sobe quando a parte certa **entre os novos** é maior que a parte certa do acervo [@spence2021, p. 191-192]. No começo isso é quase automático: com 12%, qualquer cuidado melhora a média. Com 80%, um mês de pressa derruba o que levou um ano. É por isso que o programa de limpeza anda depressa no primeiro trimestre e emperra no quarto.

# linhas
## Linha 1: quem age é um papel, uma pessoa ou um departamento?
"Quem age: Recepção e Agenda Web." A linguagem distingue o **papel**, uma responsabilidade por fazer algo, do **ator**, alguém ou alguma organização capaz de agir. Na clínica, Lia é a atriz, e Recepção é o papel. Uma pessoa pode ter três papéis. Um papel pode passar a tarde sem ninguém.

A distinção parece escolar. Ela é a mais trocada de todas. No estudo de Spence, o ator do negócio estava entre os conceitos menos compreendidos: várias pessoas o descreviam como um departamento, porque os exemplos eram departamentos, e deixavam de fora a parte principal, a capacidade de agir [@spence2021, p. 270].

Trocar um pelo outro tem consequência. Wilco Engelsman e colegas pediram a profissionais que traduzissem um modelo de negócio para ArchiMate. Alguns começaram com a empresa como ator e a transformaram, do outro lado, nos departamentos dela. Os autores observam que isso pode destruir a ligação entre os dois modelos [@engelsman2020, p. 5]. Foram sete trabalhos de um curso noturno, corrigidos pelo primeiro autor. É pouco para uma taxa e suficiente para um aviso: **quando a caixa muda de tamanho no meio do caminho, a seta deixa de ligar a mesma coisa**.

Diorbert Pereira dedicou uma dissertação, no Espírito Santo, a arrumar esse pedaço do vocabulário. Ele propõe uma referência para divisão do trabalho, relações entre pessoas e tipos de unidade, e registra que as abordagens de arquitetura existentes têm escopo limitado e, em alguns casos, sem significado bem definido [@pereira2015]. Para a segunda-feira, uma regra curta serve: escreva o papel na caixa. Se a pergunta for "quem cobre as férias da Lia?", acrescente a pessoa, com a data.

## Linha 2: o verbo decide se é uma ação ou uma gaveta
"Agendar consulta" começa por verbo. "Agenda" não. A regra do verbo pega a maioria dos enganos. Restam três casos.

**Processo ou função?** O processo tem começo, fim e resultado: *agendar consulta* termina com uma consulta marcada. A função é um agrupamento do que se faz sempre: *atendimento*. Na versão 4, os dois são comuns a todos os domínios, o que elimina a pergunta "é do negócio ou da aplicação?" e deixa essa.

**Ação ou capacidade?** "Conseguir remarcar no mesmo dia" é o que a clínica é capaz de fazer. Continua existindo às três da manhã. [aula:capacidade] trata disso, inclusive da crítica ao lugar que a linguagem deu à capacidade.

**Serviço ou ação?** O serviço é o que se promete para fora; a ação é como se cumpre por dentro. "Marcar consulta em até dois minutos" é serviço. "Procurar horário livre, conferir convênio, gravar" é o que há por trás. Quem desenha para a recepção costuma precisar só do primeiro.

A confusão entre palavras vizinhas não é coisa de iniciante. Wilco Engelsman e Roel Wieringa acompanharam arquitetos experientes de uma organização de 3.000 pessoas usando uma linguagem de metas ligada a ArchiMate. Eles usaram bem as ideias de interessado e de meta, e escreveram como **requisito** o que era meta [@engelsman2012, p. 314]. A resposta das autorias foi simplificar a linguagem. É uma boa ordem: quando gente competente erra sempre no mesmo ponto, desconfie primeiro do ponto.

## Linha 3: o objeto não é a folha de papel
"O que sofre a ação: Consulta." O objeto é a **informação**, e não o lugar em que ela está. A consulta pode estar no sistema, em um bilhete e na memória de Lia. Três lugares, um objeto. A versão antiga tinha um elemento para o papel em si, e a 4 o retirou [@lankhorst2026].

A diferença resolve uma briga comum. "Onde está a consulta?" pergunta por um lugar. "Quem pode mudar a consulta?" pergunta pelo objeto. Misturar as duas leva a desenhar uma caixa por tela.

## Linhas 4 a 6: três relações, três perguntas, e o que falta entre elas
Cada seta responde a uma pergunta. Vale decorar a pergunta, e não o traço.

| Relação | Pergunta | Se ela sumir amanhã |
|---|---|---|
| atribuição | quem faz isto? | alguém precisa assumir |
| serve | de que ajuda isto precisa? | o trabalho piora, ou para |
| acesso | que informação isto lê ou grava? | o trabalho fica cego, ou mudo |

Na coluna da direita, repare no "piora, ou para". A linguagem não separa as duas coisas. Uma ajuda que acelera e uma ajuda sem a qual nada anda são a mesma seta. Quem lê o desenho para decidir uma parada de sistema precisa dessa informação e não a tem. A solução é barata: uma palavra ao lado da seta, *acelera* ou *obriga*. A legenda explica.

No acesso, a linguagem permite dizer se é leitura, escrita ou as duas. Diga sempre. Uma seta de acesso sem isso esconde a diferença entre quem consulta o horário e quem pode apagá-lo.

## Linhas 7 a 9: a mesma história em duas notações
A clínica tem gente que desenha em C4 e gente que desenha em ArchiMate. Os dois desenhos do mesmo fato têm setas opostas, e os dois estão certos.

| O fato | C4 | ArchiMate |
|---|---|---|
| a recepção usa a Agenda Web | seta da recepção para a Agenda Web, "marca consultas em" | seta da Agenda Web para a recepção, "serve" |
| a Agenda Web guarda no banco | seta da Agenda Web para o banco, "grava em" | o banco serve à Agenda Web |
| o lembrete avisa a paciente | seta do lembrete para a paciente, "avisa" | o lembrete serve à paciente |

Na terceira linha, as setas coincidem, e é por isso que a confusão dura: em alguns casos a leitura errada dá certo. Uma equipe que mistura as duas notações na mesma parede precisa de uma frase em cada folha: **"a seta aponta para quem é usado"** ou **"a seta aponta para quem recebe a ajuda"**. São nove palavras. Elas evitam a reunião de sábado da parte "Quebre de propósito".

## Linha 10: a frase recusada também informa
A equipe riu da frase 4 e a corrigiu. Antes de corrigir, vale perguntar o que a pessoa **quis** dizer. "Consulta, atribuição, Agenda Web" foi escrita por alguém que via a consulta "dentro" da Agenda Web. O que ela sabia era verdadeiro: a consulta mora lá. A gramática não tinha, no recorte da clínica, uma relação para "mora em".

Zoe Zarwin e colegas defendem algo parecido em um artigo sobre modelagem natural: linguagens evoluem com o uso, e as pessoas precisam de um meio-termo entre flexibilidade e forma [@zarwin2014, p. 1]. Uma frase recusada tem três destinos. Está errada, e se corrige. Falta uma relação no recorte, e se acrescenta com um motivo escrito. Ou não precisa estar no desenho, e vira uma nota. Só não vale o quarto destino, que é o mais comum: forçar a frase em uma relação que a ferramenta aceite.

## Pergunte à lista o que falta nela
Até aqui, lemos o que o modelo diz. Um modelo em forma de lista responde também a perguntas sobre **ausência**, e elas costumam render mais. Quatro delas valem para quase toda casa.

| Pergunta à lista | O que pode significar | Na Aroeira |
|---|---|---|
| Que ação não tem quem faça? | esquecimento, dúvida ou trabalho invisível | Confirmar presença |
| Que objeto ninguém usa? | informação guardada sem motivo | cópia antiga do convênio |
| Que objeto é gravado por duas ações de áreas diferentes? | duas verdades em disputa | telefone da paciente |
| Que ação não ajuda nenhuma outra nem é prometida a ninguém? | relatório que ninguém lê, ou falta de seta | Emitir recibo |

Cada resposta tem duas leituras: falta **no mundo**, ou falta **no desenho**. A lista não sabe qual. Ninguém faz a confirmação, ou ninguém anotou quem faz? Por isso o resultado da consulta é uma pauta de conversa, e nunca uma conclusão. "O modelo mostra que ninguém usa esta tabela" é uma frase perigosa. "O modelo não registra quem usa esta tabela; vocês sabem?" é a mesma informação com o tamanho certo.

A novidade da versão 4 entra aqui. Com mínimo e máximo nas pontas de uma relação, a casa pode escrever a regra: todo serviço precisa de ao menos um processo que o realize [@lankhorst2026]. A primeira pergunta da tabela vira uma conferência automática. É uma boa troca, com um cuidado. Uma regra que exige preenchimento produz preenchimento. Se a ferramenta não deixa salvar sem dizer quem faz, alguém escreverá "a definir" ou o nome da chefe. Prefira a regra que **avisa** à que **impede**, enquanto a pergunta ainda tiver uma resposta honesta que não cabe no campo.

## Uma visão é uma pergunta com moldura
Falta a última peça. A visão da Lia responde "do que o agendamento depende?". Três decisões a produziram, e nenhuma está escrita no desenho:

1. **Que tipos entram.** Papel, ação, objeto. Servidores ficaram de fora.
2. **Até onde andar.** Um passo a partir de "Agendar consulta".
3. **O que se faz com o que ficou de fora.** A Agenda Web sumiu. Quem lê pode concluir que não há sistema.

Escreva as três no rodapé, em uma linha: *"Mostra um passo a partir de Agendar consulta. Há sistemas por trás que não aparecem."* A segunda frase protege quem lê da conclusão que o próprio recorte convida a tirar.

# quebre
## O que 51 estudos reclamaram, e o que a versão nova respondeu
Em 2026, Martin Rod e Magdaléna Šteklová reuniram uma década de críticas à linguagem. Partiram de 360 registros, ficaram com 51 estudos lidos por inteiro e compararam cada queixa com o que a versão 4 mudou [@rod2026]. Os números vêm do resumo; o texto completo não abriu para nós.

| Queixa | Estudos, de 51 |
|---|---|
| faltam meios para expressar coisas do domínio | 31 |
| o significado de um elemento é ambíguo | 16 |
| é complexa e tem conceitos demais | 13 |
| é difícil alinhar as camadas | 12 |

A versão 4 atende a 25 dos 51, principalmente nas duas últimas linhas. Mais da metade das extensões propostas, 13 em 22, não encontra correspondente nela. A conclusão das autorias é que a expressividade e o significado de valor, risco e segurança foram deixados para quem usa [@rod2026].

Leia a tabela com o manifesto dos criadores ao lado. Entre os princípios que eles declaram estão simplicidade em vez de abrangência, e a necessidade de muitos à frente do desejo de poucos [@lankhorst2026]. A queixa mais frequente é o preço de um princípio. Não é um defeito que alguém esqueceu de consertar. Quem precisa modelar risco com precisão vai estender a linguagem ou usar outra, e deve saber disso antes de começar.

Uma ressalva sobre os 51. Artigo que propõe uma extensão precisa achar uma falta. A lista mede o que pesquisadores acharam insuficiente, e não com que frequência isso atrapalha uma clínica.

## Quando a linguagem tem buracos, quem usa sente
Um buraco na linguagem muda alguma coisa para quem desenha? Jan Recker e colegas perguntaram a 528 pessoas que modelavam processos em outra notação, a BPMN. Quem percebia mais deficiências na linguagem a achava menos útil e mais difícil de usar [@recker2011]. É associação, medida por opinião, e lemos o resumo. Ela combina com o que se vê: quando a caixa certa não existe, a pessoa usa a caixa errada, e deixa de confiar no resultado.

Daí uma regra para o seu recorte. **Conte as gambiarras.** Se em um mês três pessoas usaram "serve" para dizer "manda em", falta uma relação. Acrescente-a com nome e definição, ou decida, por escrito, que essa informação não vai para o desenho.

## Dois modelos corretos que não se juntam
A Aroeira compra a clínica Jacarandá, também fictícia, que tem os próprios desenhos em ArchiMate. Alguém promete juntar os dois em uma semana. Mesma linguagem, mesma ferramenta.

Birger Lantow examinou esse problema entre ArchiMate e a linguagem de uma ferramenta comercial. O resumo separa dois tipos de diferença: as que vêm das **construções da linguagem** e as que vêm dos **próprios modelos** [@lantow2014]. Entre as duas clínicas, o primeiro tipo não existe. O segundo aparece na primeira hora.

| A diferença | Aroeira | Jacarandá | Juntar sem conversar produz |
|---|---|---|---|
| tamanho da caixa | "Agendar consulta" | "Procurar horário", "Conferir convênio", "Gravar" | três ações novas ao lado de uma que já as contém |
| a mesma palavra | "Agenda" foi proibida | "Agenda" é o sistema | uma caixa com dois sentidos |
| outra palavra | Consulta | Atendimento | dois objetos para a mesma coisa |
| o que ficou de fora | servidores não entram | servidores entram | parece que só a Jacarandá tem servidores |
| quando foi verdade | março deste ano | há dois anos | um desenho de duas datas |

Nenhuma linha é erro de alguém. São decisões que cada equipe tomou para a própria pergunta. A linguagem comum garantiu que as **setas** se entendem. Ela não garante que as caixas falem do mesmo tamanho de mundo.

Uma saída que cabe no prazo é não juntar os modelos. Escolha uma pergunta das duas clínicas, por exemplo "quem consegue marcar consulta na outra unidade?", e faça uma visão nova, com uma pessoa de cada recepção na sala. As caixas que ela pedir são as que valem a pena alinhar. O resto pode continuar em duas gavetas, com a data escrita na frente.

Há poder nessa mesa também. A pergunta "qual palavra fica, Consulta ou Atendimento?" parece de dicionário. Para a equipe comprada, ela informa de quem é a casa agora. Escolher uma palavra **deles**, quando ela for tão boa quanto a sua, custa pouco e se nota.

## Trocar o desenho pela máquina que lê
Um caminho em estudo é pedir a um modelo de linguagem que ache problemas de arquitetura em textos comuns. Christin Pagels e colegas compararam dois programas nessa tarefa, com documentos inventados. Um deles acertava 88% das vezes em que apontava um problema, e achava só de 22% a 25% dos que existiam [@pagels2026, p. 6]. Quem lê a lista curta e limpa pode concluir que o resto está bem. É o mesmo engano do painel verde: a ausência de aviso não é aviso de ausência.

## Quando a gramática vira polícia
Existe um jeito de estragar tudo com boa intenção. A arquitetura passa a devolver desenhos por causa da notação. "A seta está errada", "falta o tipo", "use o elemento correto". Cada observação é verdadeira. Em três meses, chegam menos desenhos. A leitura otimista é que as equipes aprenderam. A outra é que pararam de mostrar.

Repare no que a devolução ensina. Quem trouxe um rascunho com uma ideia importante e ouviu falar de setas conclui que ali se discute forma. Da próxima vez, traz algo impecável e tarde, quando já não dá para mudar nada. A revisão passa a receber só o que está pronto.

Uma ordem diferente custa pouco. Primeiro, repita a ideia com as suas palavras e pergunte se é isso. Segundo, discuta a ideia. Terceiro, ofereça-se para passar o desenho para a notação, ou faça isso junto em dez minutos. A correção de forma vira um serviço, e não um pedágio. E, quando a seta errada **muda** o sentido, como na parada de sábado, fale dela primeiro, porque aí ela é a ideia.

Há um sinal para acompanhar: a parte dos comentários de revisão que tratam de notação. Se passa da metade, a gramática tomou o lugar da conversa. É uma medida da aula, e o limite é um palpite. O que importa é olhar para ela de vez em quando.

## O desenho vira muro
Uma linguagem comum aproxima quem a fala e afasta quem não a fala. Os dois efeitos vêm juntos.

Ralf Abraham estudou o que faz um artefato de arquitetura servir de ponte entre comunidades diferentes. Reuniu onze propriedades na literatura, discutiu-as com nove arquitetos e chegou a doze. As fronteiras que elas ajudam a cruzar são de três tipos: a das **palavras**, a dos **significados** e a dos **interesses** [@abraham2013]. Uma notação formal ajuda na primeira. Pode ajudar na segunda, com conversa. Na terceira, não ajuda em nada. Duas áreas podem concordar sobre cada seta e discordar sobre quem perde a verba.

Natalia Levina e Emmanuelle Vaast viram algo a mais em dois estudos de campo. Nem todo objeto nomeado para fazer ponte faz ponte. Ele passa a funcionar quando algumas pessoas mudam um pouco a própria prática para acomodar a outra parte, e usam o objeto **juntas** [@levina2005]. Lemos o resumo. Traduzido para a clínica: a visão da Lia ficou útil quando Iolanda aceitou tirar a palavra "atribuição" dela, e não quando Lia aprendeu a palavra.

Há um sinal que denuncia o muro. Na reunião, alguém pergunta "o que é essa bolinha?", recebe uma aula de notação e não pergunta mais nada. O silêncio seguinte costuma ser lido como concordância.

::: debate Uma linguagem para todos, ou cada um na sua?
**De um lado**, quem defende a linguagem única lembra o custo da tradução. Cada desenho livre precisa de quem o explique, e a pessoa vai embora. A clínica viveu isso com a palavra "agenda".

**Do outro**, a experiência de quem modela. Spence descreve como comum desenhar tudo ao menos duas vezes: uma para colegas de arquitetura e outra para quem decide [@spence2021, p. 209]. Zoe Zarwin e colegas argumentam que o meio-termo entre rigor e liberdade é o normal na história dos modelos, e não um desvio [@zarwin2014, p. 1].

As duas posições cabem na mesma equipe, se cada uma ficar no seu lugar: **rigor no modelo, liberdade na folha**. O que não funciona é o contrário, uma folha cheia de símbolos feita a partir de um modelo que não existe.
:::

## No Brasil, a linguagem aparece mais na universidade do que na pesquisa sobre uso
Procurando pelo nome da linguagem na biblioteca nacional de teses, achamos três trabalhos, todos da Universidade Federal do Espírito Santo, e todos sobre o **significado** dos conceitos. Entre eles, a dissertação de Rômulo Arpini, sobre como ligar quem faz ao que é feito em várias linguagens [@arpini2012]. É a linha 4 da folha da clínica, estudada por inteiro.

Sobre uso, Silvano da Luz Júnior revisou estudos de arquitetura corporativa em saúde. ArchiMate foi a ferramenta mais citada, em nove trabalhos, 17% do que ele contou, à frente das outras [@luzjunior2021, p. 41]. Ele também a usou para desenhar os sistemas de um hospital universitário de Recife. Não encontramos, nesta busca, um levantamento de quantas organizações brasileiras a adotam nem com que resultado. Se alguém disser um número, peça a fonte.

## Quando deixar a linguagem na gaveta
- **O desenho vai viver uma hora.** Em um quadro branco, com as pessoas presentes, caixas livres são melhores.
- **A pergunta é sobre ordem e exceção.** "O que acontece se a paciente não atende?" pede um desenho de processo, com caminhos.
- **Ninguém vai manter.** Um modelo formal desatualizado engana mais do que um rascunho, porque parece cuidado.
- **A discussão é sobre dinheiro ou poder.** O desenho pode virar um jeito educado de não discutir.

A cena da próxima parte é desse último tipo.

# agora
## A caixa sem ninguém
O fornecedor novo da Agenda Web mandou uma proposta com uma novidade: lembretes por mensagem, com confirmação automática. Iolanda prepara a visão para a reunião de quinta. "Confirmar presença" aparece como um processo, ligado à reserva e à consulta. Na versão 4 da linguagem, ela pode deixar em aberto se quem executa é gente ou máquina. Ela deixa.

Na quarta, Lia passa pela sala, olha a parede e faz a pergunta que a linguagem ensinou a fazer:

- "Cadê quem faz 'Confirmar presença'? Todas as outras têm."
- "Essa ainda está em aberto", responde Iolanda.
- "Em aberto para quem?"

São duas pessoas na recepção que passam a manhã ao telefone confirmando consultas. O contrato de uma delas, Edneia, vence em março.

Iolanda sabe mais do que o desenho diz. Na segunda, Graciano, o diretor, pediu: "não põe a recepção ali ainda, que eu não decidi, e não quero corredor". Ele não estava mentindo. Fez as contas com o fornecedor, e nenhuma fecha sem saber quantas pacientes respondem mensagem. A clínica atende muita gente idosa.

**O que está em jogo para cada um.** Graciano quer tempo para decidir sem medo espalhado, e teme perder Lia, que conhece todo mundo pelo nome. Lia quer saber se deve avisar Edneia para procurar trabalho, e percebeu que foi a última a saber em outras duas mudanças. O fornecedor precisa que a confirmação entre no pacote, porque é ela que paga o desconto. Iolanda prometeu, no primeiro dia, que "agora a recepção se acha no desenho". A caixa vazia é a primeira vez em que essa promessa custa alguma coisa.

A linguagem permite o vazio, e o vazio diz algo. Lucy Suchman perguntou, em 1993, se categorias têm política. A resposta que se lê no resumo dela é que definir as categorias em que os outros serão encaixados é um exercício de poder [@suchman1993]. A caixa sem dona é uma categoria assim. Para quem desenhou, quer dizer "a decidir". Para quem trabalha ali, quer dizer "decidiram sem mim".

### O que dá para fazer até quinta
**Deixar como está.** O desenho segue correto pela gramática. Graciano ganha uma semana. Lia já viu, e contará a Edneia no almoço uma versão pior do que a verdadeira. A próxima visão que Iolanda levar ao balcão será lida procurando o que falta.

**Desenhar a recepção, como é hoje.** É verdade hoje, e responde a Lia. A reunião com o fornecedor passa a parecer uma decisão contra a proposta. Graciano, que pediu para esperar, descobre na sala que não foi atendido.

**Escrever a dúvida na caixa.** "Quem faz: a decidir. Decide: Graciano, até 14 de março. Hoje: recepção." A linguagem não tem símbolo para isso; é uma nota da clínica, e a legenda explica. Antes de pendurar, Iolanda conta a Graciano que vai fazer isso e por quê, e Graciano, ou ela com autorização dele, fala com Lia e Edneia.

```svg alt="À esquerda, o processo Confirmar presença com uma caixa vazia e tracejada no lugar de quem faz; à direita, a caixa diz hoje recepção, depois a decidir, e embaixo Graciano até 14 de março" legenda="Os dois desenhos passam na gramática. Compare o que cada um conta a quem trabalha ali."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="100" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">na quarta</text><text x="296" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">na quinta</text><rect x="40" y="44" width="120" height="50" rx="9" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 6"/><text x="100" y="76" font-size="24" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><path d="M100 94L100.0 121.0" stroke="#64748b" stroke-width="2.5" fill="none" stroke-dasharray="6 5"/><path d="M100 130L95.0 121.0L105.0 121.0z" fill="#64748b"/><rect x="26" y="132" width="148" height="56" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="100.0" y="156.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Confirmar</text><text x="100.0" y="176.0" font-size="15" text-anchor="middle" fill="#b9c5d2">presença</text><path d="M200 36V220" stroke="#475569" stroke-width="2"/><rect x="222" y="40" width="148" height="58" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="296.0" y="65.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">hoje: recepção</text><text x="296.0" y="85.0" font-size="15" text-anchor="middle" fill="#b9c5d2">depois: a decidir</text><path d="M296 98L296.0 121.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M296 130L291.0 121.0L301.0 121.0z" fill="#a9bdd3"/><rect x="222" y="132" width="148" height="56" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="296.0" y="156.0" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Confirmar</text><text x="296.0" y="176.0" font-size="15" text-anchor="middle" fill="#b9c5d2">presença</text><text x="296" y="212" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Graciano, até 14/3</text><text x="100" y="212" font-size="15" text-anchor="middle" fill="#fb8b8b">quem faz?</text></svg>
```

A aula fica com a terceira. O preço cai sobre Graciano, que perde o silêncio que pediu, e sobre Iolanda, que gasta crédito com ele. Há também o que a nota **não** resolve: se o emprego acaba ou não. Essa conversa é de quem dirige, com o que a lei e o contrato mandam, e não cabe em caixa nenhuma. Se houver dúvida sobre direitos de Edneia, o caminho é a área de pessoal ou uma orientação trabalhista, e não a legenda.

E se Graciano disser não? Aí Iolanda tira o processo inteiro da visão de quinta e escreve no rodapé: "Confirmar presença não está nesta folha". É pior do que a terceira, e é honesto. O que ela não deve fazer é responder a Lia "é só uma questão de notação".

::: exercicio Duas conversas de um minuto
Escreva o que Iolanda diz a Graciano na quarta à tarde e o que diz a Lia depois. Até 90 palavras cada. As duas precisam ser compatíveis: se Graciano ouvisse a de Lia, não se sentiria traído, e o contrário também vale.
:::
::: solucao
**A Graciano:** "A Lia viu a caixa vazia e perguntou quem faz. Se eu disser que é notação, ela não acredita, e com razão. Quero escrever: hoje é a recepção; a decisão é sua, até 14 de março. Não muda o que você decidiu, que é não ter decidido. Muda quem conta. Prefere falar com ela e com a Edneia hoje, ou me autoriza a dizer isso e só isso? Sem um dos dois, tiro o processo da folha."

**A Lia:** "Você tinha razão: faltava dizer. Hoje quem confirma é a recepção. O fornecedor ofereceu fazer por mensagem. Não está decidido; quem decide é o Graciano, até 14 de março. Não sei o que acontece com o contrato da Edneia, e não vou adivinhar. Ele vai falar com vocês duas na sexta. Quantas pacientes nem usam mensagem? Isso precisa entrar na conta, e quem sabe é você."

**Correção, um ponto cada.** Diz quem decide e até quando, nas duas? Separa o que se sabe do que não se sabe? Evita prometer emprego ou demissão? Dá a Lia algo que muda a decisão, e não só uma notícia? As duas falas resistiriam a ser lidas lado a lado?
:::

**Um degrau acima.** Quem é principal percebe que "ainda não decidimos" tem prazo de validade: vale enquanto as pessoas afetadas souberem que existe uma decisão. Quem dirige pode ver o próprio papel no enredo. Graciano pediu silêncio para evitar o corredor, e o silêncio foi o que criou o corredor. Nas duas mudanças anteriores, a recepção soube pelo desenho pendurado. A clínica ensinou Lia a procurar caixas vazias. Da próxima vez, custa menos uma frase na segunda-feira: "estou estudando isto, decido em tal dia, e quero ouvir vocês antes".

## Quarenta minutos para a primeira visão
1. **5 min.** Escreva a pergunta e o nome de quem vai ler. Sem os dois, pare.
2. **10 min.** Três colunas: quem age, o que se faz, o que é usado. Só palavras que as pessoas da sala usam.
3. **10 min.** As frases, uma por linha. Alguém que trabalha ali lê cada uma em voz alta.
4. **5 min.** Riscar o que a pergunta não precisa. Até oito caixas.
5. **5 min.** Desenhar, com a relação escrita na seta.
6. **5 min.** Preencher a legenda e o rodapé. Entregar a caneta a quem mais discordou.

O último passo não é gentileza. Quem segura a caneta corrige; quem assiste concorda com a cabeça.

## A folha da visão, preenchida
| Campo | Clínica Aroeira |
|---|---|
| Pergunta | Do que o agendamento depende? |
| Quem vai ler, e o que decide depois | Lia; se dá para parar o sistema no sábado |
| A seta aponta para | quem recebe a ajuda |
| Palavras usadas | faz, ajuda a, usa |
| Até onde vai | um passo a partir de Agendar consulta |
| O que existe e não aparece | a Agenda Web, que faz a reserva |
| Setas derivadas | nenhuma |
| Dúvidas escritas na folha | quem confirma presença: a decidir, Graciano, 14/3 |
| Lida em voz alta por | Lia e Téo, em 3 de março |
| Vale até | a troca do fornecedor |

"O que existe e não aparece" e "dúvidas" são as duas linhas que quase nenhuma folha tem. São também as que evitam os dois mal-entendidos desta aula.

## A mesma lista responde a uma pergunta sobre dado pessoal
Uma lista de frases mostra o seu valor quando alguém aparece com uma pergunta que ninguém previu. Em abril, a encarregada de dados da Aroeira pergunta: **"quem chega ao telefone das pacientes?"**. Não há desenho sobre isso. Há a lista, com as relações que tocam o objeto Telefone:

1. Agendar consulta **acessa** Telefone, leitura e escrita.
2. Confirmar presença **acessa** Telefone, leitura.
3. Enviar lembrete **acessa** Telefone, leitura.
4. Recepção **faz** 1 e 2. Agenda Web **faz** 3.
5. Conferir convênio **serve** a Agendar consulta.

Pela tabela de junção, "faz" seguido de "acessa" permite concluir. Então Recepção e Agenda Web chegam ao telefone. A quinta frase é a armadilha: Conferir convênio ajuda a agendar, e **não** se pode concluir que a pessoa do convênio vê o telefone. Quem pular essa regra vai acusar um acesso que não existe, ou pedir uma permissão que ninguém precisa.

A resposta cabe em três linhas, com uma ressalva: *"Pelo que está registrado, chegam ao telefone a recepção, que lê e grava, e a Agenda Web, que lê para o lembrete. Não registramos quem mais tem acesso por fora do processo, como suporte do fornecedor e cópias de segurança. Vou perguntar ao Téo até quinta."*

A ressalva é metade do valor. O modelo descreve o trabalho combinado, e o acesso indevido mora justamente fora dele. As regras sobre dado pessoal estão em [aula:lgpd]; quem decide o que é permitido é a encarregada, e não a seta.

## Quatro perguntas para o fornecedor que pediu "o ArchiMate de vocês"
1. **Em que versão?** Um arquivo da 4 pode não abrir em uma ferramenta da 3.2. Combine também o formato.
2. **Para responder a quê?** Peça a pergunta. Ela evita mandar o modelo inteiro.
3. **O que vocês farão com ele?** Um desenho com todos os sistemas e donos é informação sobre as fraquezas da casa. Mande o recorte.
4. **Vocês devolvem?** Se eles corrigirem algo e a correção ficar com eles, em um mês haverá dois modelos.

## Exercícios
::: exercicio 1. Papel, ação, objeto ou serviço?
Classifique: (a) Triagem; (b) Enfermeira de plantão; (c) Resultado do exame; (d) "Resultado em até 48 horas"; (e) Liberar resultado; (f) Marta, enfermeira.
:::
::: solucao
(a) Depende, e essa é a resposta certa: pode ser uma ação sem verbo ou uma sala. Pergunte e escreva "Fazer triagem" ou "Sala de triagem". (b) Papel. (c) Objeto. (d) Serviço: uma promessa para fora, com prazo. (e) Ação. (f) Pessoa, ou ator. No desenho da rotina, use (b); no da escala de férias, (f).
:::

::: exercicio 2. Vire as setas
O recorte de uma biblioteca tem: papel, ação e objeto, com as três relações da clínica, e mais uma: "Registrar empréstimo **vem antes de** Avisar atraso", que liga ação com ação. Quais relações uma conferência de tipos percebe quando viradas? O que você faria com as outras?
:::
::: solucao
Percebe atribuição e acesso. Não percebe "serve" nem "vem antes de", porque as duas ligam o mesmo tipo dos dois lados. Para "vem antes de", existe uma ajuda extra: procure círculos. Se A vem antes de B e B vem antes de A, alguma seta está virada. Isso pega parte dos erros, e não todos: uma única seta virada pode não fechar círculo nenhum. Para o resto, leitura em voz alta por quem trabalha ali.
:::

::: exercicio 3. Dá para concluir?
Na Aroeira: Téo **faz** Atualizar tabela de convênios. Atualizar tabela **serve** a Conferir convênio. Conferir convênio **serve** a Agendar consulta. Agendar consulta **acessa** Consulta. Diga o que se pode concluir sobre (a) Téo e Agendar consulta; (b) Téo e Consulta; (c) Atualizar tabela e Agendar consulta.
:::
::: solucao
(a) Téo serve a Agendar consulta, de longe: há um "faz" seguido de dois "serve". (b) Nada: um "serve" vem antes do "acessa". Para saber se Téo vê consultas, pergunte e desenhe a seta direta, se existir. (c) Atualizar tabela serve a Agendar consulta, de longe. Se alguém usar (a) para dizer que a clínica para quando Téo tira férias, falta uma informação: a ajuda acelera ou obriga?
:::

::: exercicio 4. O acervo que não melhora
Uma equipe tem 400 desenhos, 60 dentro da regra. Em um trimestre, entraram 40 novos, 10 dentro da regra. A chefia pergunta por que "a qualidade não anda". Calcule antes e depois. Que parte dos novos precisaria estar certa para a média não cair, quando o acervo estiver em 70%?
:::
::: solucao
Antes: $60/400 = 15\%$. Depois: $70/440 = 15{,}9\%$. Subiu, porque 25% dos novos estavam certos, mais do que os 15% do acervo. Em 70%, os novos precisam passar de 70% de acerto. Com os mesmos 25%, o acervo pioraria a cada mês. A resposta à chefia é que o indicador anda devagar porque o estoque é grande, e que retirar de circulação os 200 que ninguém abriu em um ano rende mais do que exigir perfeição dos novos.
:::

::: exercicio 5. Reescreva sem notação
Transforme em três frases para a direção, sem usar "atribuição", "serve", "acesso", "processo" nem "camada": Reservar horário serve a Agendar consulta e a Confirmar presença; Agenda Web é atribuída a Reservar horário; o servidor do fornecedor serve à Agenda Web.
:::
::: solucao
Uma versão: "Para marcar ou confirmar uma consulta, a recepção precisa que o sistema mostre os horários livres. Quem mostra é a Agenda Web. Ela roda nos computadores do fornecedor, então, se eles pararem, a recepção não marca nem confirma." Três frases, uma consequência. Se a sua versão começou pelo servidor, inverta: quem dirige começa pelo que a paciente percebe.
:::

## Um caso de qualificação: três desenhos da mesma escola
Uma escola técnica, fictícia, vai trocar o sistema de matrícula. Você recebe três desenhos do mesmo assunto e duas horas para dizer em qual confiar.

- **Desenho A**, feito por uma consultoria em ArchiMate 3.1, há dois anos. 64 caixas, sem legenda. A ferramenta acusa zero erros. Nele, "Emitir boleto serve a Matricular aluno".
- **Desenho B**, em C4, feito no mês passado pela equipe do sistema. 9 caixas, com título e legenda. Mostra uma seta da matrícula para "Sistema de boletos", com o texto "pede boleto em".
- **Desenho C**, uma foto de quadro branco da secretaria. 7 caixas com nomes de pessoas. Uma seta sai de "Ivani" para "planilha verde", e outra, da "planilha verde" para "matrícula ok".

Fatos que você apurou por telefone: a "planilha verde" lista alunos com bolsa, e a matrícula deles não gera boleto. O desenho A tem uma caixa "Módulo de bolsas", que foi desligado no ano passado. A diretoria quer apresentar o desenho A ao fornecedor novo "porque é o oficial".

Escreva até uma página: o que cada desenho sabe que os outros não sabem, que contradições são reais e quais são de notação, o que você leva ao fornecedor e o que diz à diretoria.

::: solucao
**Contradição de notação.** A diz que emitir boleto serve à matrícula; B mostra a seta saindo da matrícula. É o mesmo fato: a matrícula usa o boleto. As setas são opostas porque uma aponta para quem recebe a ajuda e a outra, para quem é chamado.

**Contradição real.** O módulo de bolsas existe em A e não existe no mundo. "Zero erros" responde só à sintaxe. A planilha verde existe no mundo e só aparece em C. Quem seguir A ou B vai planejar uma matrícula em que todo mundo gera boleto, e os bolsistas receberão cobrança.

**O que cada um sabe.** A mostra a ligação com o resto da escola, com data vencida. B é o mais confiável sobre o sistema atual. C é o único que conhece a exceção, e mostra que ela depende de Ivani. Uma foto de quadro branco vale mais aqui do que o desenho oficial, por ser recente e feita por quem trabalha ali.

**Ao fornecedor.** Um recorte novo, de umas dez caixas, com legenda: a matrícula, o boleto, a bolsa como regra e a planilha como o lugar em que ela mora hoje. O nome de Ivani vira o papel, "Conferência de bolsas". Junto, a pergunta que mais importa: "como o seu produto trata matrícula sem cobrança?".

**À diretoria.** "O desenho oficial tem um módulo que desligamos. Se o fornecedor orçar por ele, vamos pagar por uma ligação que não existe e descobrir a bolsa em fevereiro, com cobrança errada na casa de aluno. Levo uma folha nova até sexta. Preciso de uma hora com a Ivani."

**Correção, de 0 a 10.** Reconhece a falsa contradição das setas (2). Acha a caixa morta e diz por que a ferramenta não a acusou (2). Trata a foto como fonte séria (2). Troca o nome da pessoa pelo papel na folha que sai da escola, sem esquecer que só ela sabe a regra (2). Fala com a diretoria por consequência e data (2). Quem preferir corrigir A em vez de fazer um recorte novo não perde pontos, se disser quem confere as outras 60 caixas e quanto custa.
:::

## Uma pesquisa que falta e cabe em um semestre
**Pergunta.** Quem nunca estudou ArchiMate lê a seta de "serve" no sentido certo? Uma frase na legenda muda isso?

**Método.** 60 pessoas de áreas de atendimento, sorteadas em três grupos: seta sem texto; seta com a palavra "serve"; seta com "ajuda a" e a legenda "a seta aponta para quem recebe a ajuda". Cada uma vê quatro visões e responde a oito perguntas do tipo "se isto parar, quem sente?". A medida é a fração de respostas certas.

**Ameaças à validade.** O assunto pode ajudar a adivinhar: use metade das visões com nomes inventados. Quem se oferece pode ler diagramas melhor que a média. Oito perguntas medem a leitura de uma tarde, e não o uso no trabalho.

**Por que vale.** O estudo de Spence deixou as relações de fora e as sugere como passo seguinte [@spence2021, p. 287-288]. O resultado cabe em uma linha de guia, para qualquer notação.

# lembrar
## O que está provado, o que foi medido e o que é escolha
**Provado, no recorte da clínica.** Das 27 frases possíveis, três passam. Uma conferência de tipos não percebe a seta virada quando ela liga dois elementos do mesmo tipo. Uma cadeia permite concluir quando nenhum "serve" vem antes de um "acessa". São provas sobre três relações, e não sobre a tabela oficial.

**Medido, com limite.** Em 68 entrevistas, a notação baixou um pouco a compreensão de quem não a estudou. Em uma empresa, 12% das páginas seguiam a sintaxe combinada. Setas fazem as pessoas lerem um desenho como sequência. Em 51 estudos, a queixa mais comum é a falta de meios para dizer coisas do domínio.

**Dito por quem fez a linguagem.** Os números da versão 4, os motivos das mudanças e o sentido das setas vêm de textos do coordenador, que trabalha em um fornecedor de ferramentas. Ele é a melhor fonte sobre a intenção, e não é fonte independente sobre o resultado.

**Escolha desta aula.** O recorte de três relações, a tabela de junção, a folha da visão, a nota "a decidir" e a palavra *acelera* ou *obriga* ao lado da seta.

**Até onde lemos.** Das 23 obras, 10 foram lidas só no resumo: Lankhorst, Proper e Jonkers; Heiser e Tversky; Rod e Šteklová; Recker e colegas; Abraham; Levina e Vaast; Lantow; Pereira; Arpini; Suchman. Da página do The Open Group, vimos só o anúncio da versão. A especificação não foi lida, porque exige registro.

## O debate de fundo: para que serve uma gramática que o leitor não conhece?
Se a notação atrapalha quem não a estudou, por que manter a gramática? Porque as duas têm leitores diferentes. A notação fala com pessoas. A gramática fala com quem mantém o modelo, e com o programa que confere, deriva e compara.

A posição desta aula: **invista na gramática, economize na notação**. Uma lista de frases bem formadas pode virar uma folha para Lia, um arquivo para o fornecedor e uma consulta para Téo. Um desenho bonito sem lista por trás não vira nada.

Quem discorda tem um bom argumento. Manter gramática custa disciplina, e quase toda equipe já tem desenhos livres que "funcionam". Se ninguém deriva, compara nem reaproveita, a lista é trabalho sem uso. A resposta honesta é um teste: nos últimos seis meses, quantas vezes alguém precisou responder "o que mais usa isto?" e teve de perguntar por aí? Se foram duas, desenhe livre. Se foram vinte, comece a lista.

## Perguntas em aberto
::: aberto As setas atrapalham mais do que os ícones?
O experimento que mediu a compreensão conceito a conceito olhou caixas [@spence2021, p. 287]. A pesquisa da parte anterior é um começo. **O que mudaria a aula:** se a legenda não ajudar em nada, o conselho passa a ser escrever frases e abandonar a seta para quem lê uma vez só.
:::
::: aberto Adiar a decisão ajuda o projeto ou esconde o conflito?
A versão 4 permite não dizer se um processo é de gente ou de máquina, e o autor apresenta isso como ganho [@lankhorst2026]. Não encontramos estudo sobre o efeito nas pessoas afetadas. **Como investigar:** em projetos de automação, comparar visões com e sem a anotação "quem decide e quando", e medir em que momento as áreas souberam. **Ameaça:** quem aceita escrever a dúvida talvez já converse mais.
:::
::: aberto Quem deveria cuidar das extensões que o padrão não acolheu?
Treze das 22 extensões estudadas ficaram sem correspondente na versão 4 [@rod2026]. Cada organização pode criar a sua, e dois desenhos com extensões diferentes deixam de se entender. **Como investigar:** comparar as extensões de um mesmo setor, como saúde, e ver quanto coincide. **Ameaça:** extensões publicadas são as de pesquisadores, e não as de quem opera.
:::

## O que faria esta aula mudar de conselho
- Se os seus leitores já conhecem a notação, use-a sem culpa. A diferença medida é de quem não a estudou.
- Se a pergunta for sempre sobre um sistema só, C4 resolve com menos estudo.
- Se a ferramenta passar a perguntar, a cada "serve", *"quem para se isto parar?"*, a leitura em voz alta perde metade da função. A outra metade é a conversa.

## Quatro frases para levar
1. A gramática confere a frase; só gente confere a verdade.
2. A seta de "serve" aponta para quem recebe a ajuda, e a máquina não percebe quando ela está virada.
3. Escreva no rodapé o que existe e não aparece.
4. Uma caixa sem dona é uma mensagem para alguém. Escreva quem decide, e quando.
