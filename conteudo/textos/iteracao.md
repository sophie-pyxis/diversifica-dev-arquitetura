# ideia
## A cascata ganhou fama por um texto que a recusava
A frase "o ADM não é cascata" supõe que alguém defendeu a cascata. Vale procurar quem. O documento mais citado como origem dela é um artigo de 1970, de Winston Royce, sobre projetos grandes de software. O desenho em degraus está lá. Logo abaixo dele, o autor escreve que acredita no conceito e que a implantação descrita é arriscada e convida ao fracasso [@royce1970, p. 329].

O motivo é o mesmo da sua primeira passada. O teste chega no fim, e é nele que o sistema encontra o mundo pela primeira vez. Se algo essencial falha ali, o processo volta à origem, e o prazo ou o custo podem estourar em até 100% [@royce1970, p. 329]. Royce espera que as voltas fiquem entre degraus vizinhos. Dois desenhos adiante, reconhece que elas nunca ficam [@royce1970, p. 330].

A cura que ele propõe surpreende quem só viu a figura. O terceiro dos cinco passos se chama fazer duas vezes. Se o programa é novo, a versão entregue deve ser a segunda. A primeira é o processo inteiro em miniatura: em um trabalho de 30 meses, 10 meses de piloto; em um de 12, talvez 3 [@royce1970, p. 334]. É o ciclo pequeno de ponta a ponta que o Banco Alameda escolheu, com o tamanho sugerido.

Como um texto a favor da volta virou bandeira da passagem única? Craig Larman e Victor Basili seguiram a trilha. Eles mostram desenvolvimento iterativo desde os anos 1950 e apontam que muita gente lê Royce de modo errado, como modelo da passagem única [@larman2003, p. 48]. Contam também o caso de um padrão militar dos Estados Unidos que, nos anos 1980, exigia um processo guiado por documentos. O autor principal contou, anos depois, que consultou a literatura e colegas, não ouviu falar de alternativa, e que hoje recomendaria iterar [@larman2003, p. 53].

A volta curta, aliás, é mais velha que a figura. O mesmo levantamento encontra ciclos planejados no avião experimental X-15, nos anos 1950, e no programa espacial Mercury, com iterações de meio dia, prazo fixo e revisão técnica de cada mudança [@larman2003, p. 47]. Nos anos 1970, um sistema de helicóptero e navio da marinha dos Estados Unidos foi entregue em 45 ciclos com prazo, ao longo de quatro anos [@larman2003, p. 49]. Eram projetos caros, com vidas em jogo e contrato militar. A ideia de que iterar é coisa de empresa pequena e informal não resiste a esse registro.

Isso interessa a quem usa o TOGAF. Em 2022, a 10ª edição tirou as pontas das setas do círculo do ADM. Segundo quem comparou os textos, a intenção foi evitar que o método parecesse cascata, mas a lógica de passos continua nos volumes antigos [@kotusev2023, p. 1-2]. Tanto em 1970 quanto em 2022, a figura vence o parágrafo. **Quem quer que a equipe volte precisa desenhar a volta no plano, com semana e nome**. Explicar que "o método permite" não resolve.

::: limite O que não lemos
Os capítulos do TOGAF que tratam de iteração pedem cadastro, e esta aula não os leu. O que afirmamos sobre eles vem de autores que leram e citam. O próprio The Open Group publica um guia para aplicar o ADM com sprints, de que vimos a ficha pública [@g210].
:::

## Três palavras para três voltas diferentes
Nas reuniões, "iterar" cobre coisas que custam e valem de modo diferente. Separá-las resolve boa parte da briga.

::: definicao Iteração, incremento e retrabalho
**Iteração** é passar de novo pelas mesmas perguntas com informação nova. **Incremento** é acrescentar uma parte que ainda não existia, sem refazer a anterior. **Retrabalho** é refazer algo dado como pronto porque estava errado ou porque aquilo em que se apoiava mudou. As definições são desta aula, montadas a partir da literatura de projeto.
:::

Darian Unger e Steven Eppinger, que estudaram processos de desenvolvimento em empresas, põem o retrabalho dentro da iteração, como o tipo que responde a um erro evitável. Eles acrescentam uma ideia que muda a conversa: a iteração bem conduzida **evita** retrabalho [@unger2009, p. 389]. A volta planejada em abril compra a volta de emergência que não vai acontecer em outubro.

| O que acontece no Banco Alameda | Nome | O que perguntar |
|---|---|---|
| Uma volta de A a E com um canal, para testar duas suposições | Iteração planejada | O que esta volta precisa revelar? |
| Depois da conta individual, desenhar a conta conjunta | Incremento | A parte anterior aguenta a nova? |
| O dado da ativação não existe, e C e D são refeitas | Retrabalho | Quem depende, e quando daria para saber? |
| A diretoria muda a meta de um dia para uma hora | Nova promessa | Isto ainda é o mesmo trabalho? |

A segunda linha esconde uma armadilha. Uma equipe pode entregar incremento atrás de incremento durante um ano sem nunca voltar a uma decisão. O calendário parece iterativo, e nada foi aprendido. A quarta linha esconde outra: chamar mudança de escopo de iteração faz a equipe de desenho pagar por uma decisão da direção.

## Há três círculos, e cada um tem outra dona
O ADM se repete em mais de uma escala. Um estudo alemão, que analisou a versão 9.1, registra que o TOGAF fala em iterar para compor o panorama completo da arquitetura e para mudar a própria capacidade de fazer arquitetura [@hauder2014, p. 40]. Somados às voltas entre as fases de um mesmo trabalho, são três círculos.

| Círculo | O que se repete | Quem pode mandar repetir | Duração típica nesta aula |
|---|---|---|---|
| Dentro de um trabalho | Fases B, C e D, até as peças combinarem | A equipe | Dias a semanas |
| Entre trabalhos | Um ciclo de A a H por parte da empresa | Quem patrocina a carteira | Meses |
| Sobre a prática | A Preliminar: quem decide, com que método | A direção | Um ano ou mais |

As durações são exemplos nossos. O ponto está na terceira coluna. Quando a equipe volta de D a C, decide sozinha. Quando volta de D a A, precisa de quem prometeu. Quando descobre que ninguém tem autoridade para resolver o conflito, a volta é à fase Preliminar, tema de [aula:prelim], e nenhuma quantidade de desenho a substitui.

```svg alt="Cinco caixas em fila, da Preliminar à D. Uma seta curta volta de D a C, uma longa volta de D a A, e outra, por baixo, volta de D à Preliminar" legenda="Verde: corrige a execução. Amarelo: corrige a promessa. Roxo: corrige quem decide e com que regra. P é a fase Preliminar."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="8" y="120" width="64" height="52" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="40" y="142" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">P</text><text x="40" y="163" font-size="15" text-anchor="middle" fill="#a9b7c6">quem</text><rect x="88" y="120" width="64" height="52" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="120" y="142" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">A</text><text x="120" y="163" font-size="15" text-anchor="middle" fill="#a9b7c6">visão</text><rect x="168" y="120" width="64" height="52" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="142" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">B</text><text x="200" y="163" font-size="15" text-anchor="middle" fill="#a9b7c6">trabalho</text><rect x="248" y="120" width="64" height="52" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="280" y="142" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">C</text><text x="280" y="163" font-size="15" text-anchor="middle" fill="#a9b7c6">dados</text><rect x="328" y="120" width="64" height="52" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="360" y="142" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">D</text><text x="360" y="163" font-size="15" text-anchor="middle" fill="#a9b7c6">técnica</text><path d="M344 120V92H280V108" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M280 119l-6-12h12z" fill="#34d399"/><text x="318" y="84" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">ajuste</text><path d="M374 120V52H120V108" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M120 119l-6-12h12z" fill="#facc15"/><text x="235" y="44" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">a promessa muda</text><path d="M360 172V214H40V184" fill="none" stroke="#c084fc" stroke-width="2.5"/><path d="M40 173l-6 12h12z" fill="#c084fc"/><text x="200" y="236" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">muda quem decide</text><text x="200" y="266" font-size="15" text-anchor="middle" fill="#e6edf3">Quanto mais longe a volta,</text><text x="200" y="286" font-size="15" text-anchor="middle" fill="#a9b7c6">mais gente precisa estar na sala</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M374 120V52H120V112"/></circle></svg>
```

## Corrigir a execução ou corrigir a pergunta
Chris Argyris, que estudou por que organizações repetem erros, deu nome a essa diferença. Um termostato que liga o aquecedor abaixo de certa temperatura corrige erros sem discutir a temperatura escolhida: é o **aprendizado de circuito simples**. Se ele perguntasse por que aquela temperatura, faria **circuito duplo** [@argyris1982]. Argyris observou que quase tudo o que as organizações aprendem é do primeiro tipo e que elas montam, sem perceber, sistemas que calam o segundo.

No ADM, voltar à fase C costuma ser circuito simples: a promessa continua, muda o meio. Voltar à fase A é circuito duplo: a promessa está em causa, e com ela o nome de quem a assinou. Isso explica uma assimetria que qualquer equipe reconhece. A volta a C aparece na ata com orgulho. A volta a A aparece como "ajuste de escopo", meses depois, em voz baixa.

Uma consequência prática, que é inferência desta aula: conte as duas separadamente. Se em um ano todas as voltas foram a C e D, ou a promessa era perfeita, ou ninguém se sentiu autorizado a dizer que não era.

## Iterar é uma resposta à ignorância, e há outras três
Voltar parece sempre virtuoso, e não é. Arnoud De Meyer, Christoph Loch e Michael Pich distinguem o tipo de desconhecimento de um projeto antes de escolher o jeito de conduzi-lo [@demeyer2006, p. 4-9]. O argumento formal está em um artigo anterior dos mesmos autores [@pich2002].

- **Variação.** Tudo é conhecido, e os prazos oscilam um pouco. Resposta: plano com folga.
- **Risco previsível.** Sabemos o que pode dar errado, e não se dará. Resposta: plano com alternativas prontas.
- **Influência imprevisível.** Há coisas que nem sabemos perguntar. Resposta: **aprender**, isto é, iterar e rever o plano com o que apareceu.
- **Imprevisível, e testar é barato.** Resposta: **selecionar**, isto é, tocar várias alternativas em paralelo e ficar com a melhor.

O exemplo deles vale a leitura. Uma mineradora e uma empresa de engenharia construíram a primeira fábrica de um processo novo para transformar minério de ferro. A lista de riscos foi feita com cuidado. Na partida, os problemas listados quase não ocorreram, e os que ocorreram quase não estavam na lista. Cada volta exigia dias para esfriar e reaquecer a instalação. A fábrica funcionou em 2001. Antes disso, a liderança foi trocada, e gente competente teve a carreira prejudicada, porque a direção lia cada volta como promessa quebrada [@demeyer2006, p. 3-4].

Repare no que faltou. A equipe iterava. A direção acreditava estar diante de um plano. **Uma iteração que só um dos lados reconhece é lida pelo outro como fracasso.** Dizer em voz alta "esta parte é terreno desconhecido, e vamos voltar" é parte do trabalho da fase A.

| O que sabemos sobre a conta em um dia útil | Tipo | Jeito de conduzir |
|---|---|---|
| Cada assinatura demora de 1 a 3 dias | Variação | Folga no prazo |
| O fornecedor de verificação pode sair do ar | Risco previsível | Alternativa contratada |
| Ninguém sabe por que a fila cresce à tarde | Imprevisível | Volta curta com medida |
| Três desenhos de tela disputam, e testar custa um dia | Seleção | Os três em paralelo |

## O que fica com as aulas vizinhas
A aula [aula:togaf] mostrou o que é o ciclo, de onde veio, quando o retrabalho converge, com que certeza vale pular fases e quando parar. Aqui a pergunta é outra: como **planejar** as voltas e o que fazer com o resto do desenho quando uma delas acontece. Quem decide os empates está em [aula:board]. O desenho que nasce em times ágeis fica em [aula:arqagil], e a gestão de mudança depois da obra, em [aula:faseh].

# imagine
## O ensaio acerta na dependência
O ensaio de teatro acerta no principal: a carta liga a cena 2 às cenas 3 e 4, e não à cena 1. Quem dirige não recomeça a peça nem conserta só o ponto em que o problema apareceu. Segue o objeto. Guarde a pergunta "por onde passa a carta?", porque ela vira método na parte "Veja acontecer".

Também acerta na data. O ensaio tem fim: a estreia está vendida. Isso obriga a escolher que defeito fica. Trabalho de arquitetura sem estreia marcada tende a ensaiar a mesma cena para sempre.

## O que ele esconde
**Repassar é barato no palco.** Refazer três cenas custa uma tarde. Refazer três fases, depois de contratar fornecedor e treinar agência, custa um trimestre. A imagem deixa a volta com cara de coisa leve.

**O elenco é o mesmo.** Quem fez a cena 2 está ali quando ela muda. Em uma empresa, quem desenhou os dados pode ter ido para outro projeto, e a volta começa por descobrir por que a carta estava na gaveta. O registro da decisão faz o papel da memória do elenco.

**Quem repete não escolheu repetir.** O ator que já acertou a cena 3 passa por ela de novo por causa de uma gaveta. No teatro isso é parte do ofício. No trabalho, a pessoa que refaz pela terceira vez um mapa por mudanças que ninguém lhe explicou aprende uma coisa: entregar cedo é perigoso. Voltamos a ela em "Quebre de propósito".

**A plateia não participa.** No ensaio, a surpresa aparece para quem dirige. No banco, quem percebe que a carta não está à mão é a cliente. O ensaio mais fiel é o que põe uma cliente de verdade, com um pedido de verdade, para atravessar as cenas.

# preveja
## Quem planeja já sabe que vai voltar, e planeja como se não fosse
O programa de 9 semanas era bem feito. Faltava nele a linha das voltas. Esse esquecimento é um dos mais estudados da psicologia do julgamento.

Roger Buehler, Dale Griffin e Michael Ross pediram a estudantes, já perto do fim da monografia, a melhor estimativa de prazo. A média foi de 33,9 dias. Levaram 55,5. Só 29,7% terminaram no prazo que tinham dito ser o mais provável. Mesmo a estimativa pessimista, "se tudo der errado", ficou curta: 48,6 dias, e menos da metade a cumpriu [@buehler1994, p. 369]. A amostra é pequena, 33 pessoas com monografia entregue, e o efeito reapareceu em outros estudos do artigo com tarefas escolares e domésticas.

O interessante é o porquê. As pessoas **lembram** que atrasaram antes. Só não ligam a lembrança ao caso presente: explicam o atraso anterior por um motivo passageiro e específico. Em um dos experimentos, pedir que recordassem prazos passados não ajudou. O otimismo sumiu quando tiveram de escrever como a experiência passada poderia se repetir **nesta** tarefa [@buehler1994, p. 376].

Há um porém honesto. Nessa condição, a previsão deixou de errar sempre para o mesmo lado, e não ficou mais precisa: o tamanho médio do erro continuou igual [@buehler1994, p. 376]. Serve para reservar tempo. Não serve para prometer data.

::: exemplo A pergunta que muda a estimativa
Antes de fechar um plano, troque "quantas semanas?" por três perguntas, nesta ordem. Quantas semanas levou o último desenho parecido, da primeira reunião à decisão? Que motivos fizeram a equipe voltar? Qual deles pode acontecer aqui, e em que fase? A resposta da terceira vira linha no plano. O roteiro adapta o experimento de Buehler e não foi testado em arquitetura.
:::

No mesmo artigo, quem estimava a tarefa de **outra** pessoa errava para o lado contrário e citava problemas futuros cerca de quatro vezes mais [@buehler1994, p. 379-380]. Uma colega de fora é uma consultora barata. Mostre a ela o plano e pergunte onde ele volta.

## O ponto em que todo mundo se engana é o "quase pronto"
Os projetos que emperram perto do fim têm nome na literatura: **síndrome dos 90%**. David Ford e John Sterman estudaram dois projetos de circuitos integrados. O primeiro, planejado para 39 semanas, estava 73% pronto na data final e terminou na semana 69. O segundo, planejado para 34, mostrava 79% na data e terminou na 81 [@ford2003a, p. 178 e 182]. Nenhum dos dois previa voltas no cronograma. Quem tinha experiência esperava voltas, e o plano as omitia porque a direção achava que metas apertadas motivam.

O número "90%" engana por um motivo que serve ao ADM: ele conta o que foi **feito**, e não o que foi **conferido**. Uma fase C concluída e nunca confrontada com o sistema central não está 100% pronta. Está em um estado que ninguém mede.

| Relato na reunião | O que perguntar em seguida |
|---|---|
| "A fase C terminou" | Quem de fora da fase já usou o resultado? |
| "Estamos em 80%" | 80% do plano ou 80% do que foi conferido? |
| "Só faltam ajustes" | O último trabalho parecido também só tinha ajustes? |

## Quem está antes e quem está depois discordam sobre quando começar
Os mesmos autores fizeram uma pergunta a quatro pessoas de um daqueles projetos: com tal parte da definição do produto liberada, quanto do desenho já dá para fazer? As duas que estavam rio acima, de marketing e de arquitetura do produto, achavam que o desenho podia começar cedo. As duas que desenhavam achavam que só com a maior parte das especificações [@ford2003a, p. 181-182]. Ninguém mentia. A divergência já tinha causado atrito em projetos anteriores, e escrevê-la abriu a conversa.

São quatro pessoas de uma empresa, e por isso não há lei geral aqui. Há um exercício ótimo para a sua equipe. Peça a quem faz a fase B e a quem faz a D que desenhem a mesma curva, em segredo. A distância entre as duas é o retrabalho que ainda não tem nome.

## "Descobrir tarde custa cem vezes mais": confira antes de repetir
Quase toda defesa da iteração se apoia na ideia de que corrigir tarde é muito mais caro. Em 2016, Tim Menzies e colegas testaram essa crença em 171 projetos de software de 2006 a 2014. Não acharam o efeito: resolver um defeito em fase posterior não custava, de modo consistente, muito mais do que resolver logo [@menzies2016, p. 1]. Eles mesmos avisam que os projetos usavam todos o mesmo processo disciplinado, criado na instituição de dois dos autores [@menzies2016, p. 3].

O achado não autoriza deixar para depois. Ele troca a pergunta. Um defeito isolado, em equipe que confere cedo, pode custar o mesmo em qualquer fase. O que encarece uma surpresa em arquitetura é **o que foi construído em cima dela**. No caso do Banco Alameda, a volta que alcança duas fases custa 5 semanas, e a que alcança quatro custa 8. O relógio pesa pouco nessa conta. O número de andares pesa muito.

# rodar
## O que refazer: siga a carta, e não o calendário
O caso da primeira passada refez da fase corrigida até a fase da descoberta. É uma regra prudente e grosseira: refaz também o que não usava a decisão corrigida. Com o registro de **quem usa o quê**, dá para fazer melhor.

O problema é velho conhecido de quem constrói programas grandes. Quando um arquivo muda, a ferramenta de montagem precisa saber quais resultados ficaram velhos. Andrey Mokhov, Neil Mitchell e Simon Peyton Jones definem a boa montagem como a que executa uma tarefa no máximo uma vez, e só se ela depende, direta ou indiretamente, de algo que mudou [@mokhov2018, p. 79:3]. Descrevem ainda um refinamento, o **corte antecipado**: se a tarefa refeita dá o mesmo resultado de antes, quem depende dela não precisa ser refeito [@mokhov2018, p. 79:5].

A tabela descreve oito peças do desenho da conta. Semanas e ligações são inventadas. Nela dá para aplicar as três regras com um lápis.

| Peça | Semanas | Usa |
|---|---|---|
| promessa | 1 | nada |
| fluxo | 2 | promessa |
| prazo legal | 1 | promessa |
| dados | 3 | fluxo |
| telas | 2 | fluxo |
| integração | 2 | dados |
| rede | 2 | prazo legal |
| pacotes | 1 | telas, integração e rede |

Suponha que os dados mudaram. Marque a peça com o lápis, desça pela tabela e marque toda peça que usa alguma já marcada. Depois some as semanas.

| Situação | O que refazer | Conta | Semanas |
|---|---|---|---|
| Calendário: tudo desde os dados | dados, telas, integração, rede, pacotes | 3 + 2 + 2 + 2 + 1 | 10 |
| Dependência: só quem depende | dados, integração, pacotes | 3 + 2 + 1 | 6 |
| Corte antecipado: os dados voltam iguais no que os outros usam | dados | 3 | 3 |
| Dependência, quando muda a promessa | as oito peças | 1 + 2 + 1 + 3 + 2 + 2 + 2 + 1 | 14 |

A regra do calendário manda refazer 10 semanas. A regra da dependência, 6: telas e rede não usam os dados e ficam de pé. A terceira linha, a do corte antecipado, é a mais valiosa. A equipe refaz os dados, compara e descobre que o que os outros usavam continuou igual. Para ali, com 3 semanas. A última linha mostra o oposto: mudar a promessa derruba tudo.

```svg alt="Oito peças ligadas por dependência. Dados mudou; integração e pacotes, que dependem dele, estão em vermelho; telas, rede e as demais continuam em cinza" legenda="Siga as linhas grossas a partir de dados. Só o que está no caminho delas precisa de revisão. Telas e rede vêm depois no calendário e não dependem de dados."
<svg viewBox="0 0 400 362" font-family="system-ui"><rect width="400" height="362" fill="#0f1419"/><path d="M198 56L86 82" stroke="#5b6b7d" stroke-width="2" fill="none"/><circle cx="86" cy="82" r="4.5" fill="#5b6b7d"/><path d="M198 56L322 82" stroke="#5b6b7d" stroke-width="2" fill="none"/><circle cx="322" cy="82" r="4.5" fill="#5b6b7d"/><path d="M86 126L74 152" stroke="#5b6b7d" stroke-width="2" fill="none"/><circle cx="74" cy="152" r="4.5" fill="#5b6b7d"/><path d="M86 126L220 152" stroke="#5b6b7d" stroke-width="2" fill="none"/><circle cx="220" cy="152" r="4.5" fill="#5b6b7d"/><path d="M74 196L74 222" stroke="#fb8b8b" stroke-width="3" fill="none"/><circle cx="74" cy="222" r="4.5" fill="#fb8b8b"/><path d="M322 126L322 222" stroke="#5b6b7d" stroke-width="2" fill="none"/><circle cx="322" cy="222" r="4.5" fill="#5b6b7d"/><path d="M220 196L198 292" stroke="#5b6b7d" stroke-width="2" fill="none"/><circle cx="198" cy="292" r="4.5" fill="#5b6b7d"/><path d="M74 266L198 292" stroke="#fb8b8b" stroke-width="3" fill="none"/><circle cx="198" cy="292" r="4.5" fill="#fb8b8b"/><path d="M322 266L198 292" stroke="#5b6b7d" stroke-width="2" fill="none"/><circle cx="198" cy="292" r="4.5" fill="#5b6b7d"/><rect x="132" y="12" width="132" height="44" rx="8" fill="#17202c" stroke="#5b6b7d" stroke-width="2.5"/><text x="198" y="39" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">promessa</text><rect x="20" y="82" width="132" height="44" rx="8" fill="#17202c" stroke="#5b6b7d" stroke-width="2.5"/><text x="86" y="109" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">fluxo</text><rect x="256" y="82" width="132" height="44" rx="8" fill="#17202c" stroke="#5b6b7d" stroke-width="2.5"/><text x="322" y="109" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">prazo legal</text><rect x="8" y="152" width="132" height="44" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="74" y="179" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">dados</text><rect x="154" y="152" width="132" height="44" rx="8" fill="#17202c" stroke="#5b6b7d" stroke-width="2.5"/><text x="220" y="179" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">telas</text><rect x="8" y="222" width="132" height="44" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><text x="74" y="249" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">integração</text><rect x="256" y="222" width="132" height="44" rx="8" fill="#17202c" stroke="#5b6b7d" stroke-width="2.5"/><text x="322" y="249" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">rede</text><rect x="132" y="292" width="132" height="44" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><text x="198" y="319" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">pacotes</text><text x="12" y="356" font-size="15" text-anchor="start" fill="#fb8b8b">amarelo mudou; vermelho precisa ser revisto</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M74 196V222M74 266L198 292"/></circle></svg>
```

O corte antecipado tem uma condição que as equipes esquecem: só funciona se alguém **compara** a versão nova com a antiga, naquilo que as outras peças usam. Sem a comparação, "mudou o documento" vira "mudou tudo", e a arquitetura inteira é reaberta por causa de uma vírgula. Peça a quem corrige uma frase com este formato: "mudou X; quem usa só Y não precisa olhar".

::: limite O que o registro não garante
A tabela só mostra as ligações escritas. Um estudo que veremos em "Quebre de propósito" acompanhou milhares de mudanças em um sistema grande e encontrou mudança se espalhando entre partes sem ligação documentada. Trate a lista calculada como o mínimo a rever, e deixe uma pergunta aberta para as vizinhas: "isso toca alguma coisa sua que não está aqui?".
:::

## O piloto só compensa se revelar metade do estrago
No desafio da primeira passada, um recorte de 30% do trabalho poupava 6,4 semanas. A conta supunha que o recorte revela tudo. Royce, com seu piloto de um terço do prazo, supunha algo parecido. E se revelar só uma parte?

Chame de $c$ o custo do piloto, de $R$ o retrabalho que virá se nada for feito, de $q$ a chance de a surpresa existir e de $d$ a parte dela que o piloto revela a tempo. O piloto se paga quando o que ele poupa passa do que ele custa:

$$ q\,d\,R > c \qquad\Longleftrightarrow\qquad d > \frac{c}{q\,R} $$

O piloto custa 30% de 22 semanas, ou seja, 6,6. O retrabalho que ele tenta evitar é de 13 semanas, que é 22 menos o plano de 9. A divisão 6,6 ÷ 13 dá 51%, e esse é o mínimo que ele precisa revelar.

| O piloto revela | Conta: piloto + plano + o que escapou | Total em semanas | Comparado a 22 |
|---|---|---|---|
| 100% | 6,6 + 9 + 0 | 15,6 | poupa 6,4 |
| 80% | 6,6 + 9 + 2,6 | 18,2 | poupa 3,8 |
| 50% | 6,6 + 9 + 6,5 | 22,1 | perde 0,1 |
| 30% | 6,6 + 9 + 9,1 | 24,7 | perde 2,7 |

E se a surpresa talvez nem exista? O mínimo sobe, porque parte dos pilotos não terá o que revelar.

| Chance de haver surpresa | Conta | Mínimo que o piloto precisa revelar |
|---|---|---|
| 100% | 6,6 ÷ 13 | 51% |
| 70% | 6,6 ÷ 9,1 | 73% |
| 40% | 6,6 ÷ 5,2 | impossível: passa de 100% |

Com os números do banco, o piloto precisa revelar mais de 51% do retrabalho. Se revelar metade, a equipe empata. Se revelar 30%, teria sido melhor seguir direto. E se a chance de surpresa for de 40%, nenhum piloto desse preço se paga, por mais fiel que seja.

```svg alt="Gráfico do prazo total em semanas. Sem piloto, 22 fixas. Com piloto, a linha desce de 28,6 para 15,6 e cruza 22 quando ele revela 51% do retrabalho" legenda="Eixo vertical: semanas. À esquerda do ponto amarelo, o piloto só acrescenta trabalho. A faixa verde é onde ele se paga."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><path d="M64 202H364" stroke="#2b3a4d"/><text x="54" y="207.5" font-size="15" text-anchor="end" fill="#a9b7c6">15</text><path d="M64 135H364" stroke="#2b3a4d"/><text x="54" y="140.0" font-size="15" text-anchor="end" fill="#a9b7c6">20</text><path d="M64 68H364" stroke="#2b3a4d"/><text x="54" y="72.5" font-size="15" text-anchor="end" fill="#a9b7c6">25</text><text x="64" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="214.0" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text><text x="364" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">100%</text><rect x="216" y="19" width="148" height="197" fill="#34d399" fill-opacity=".14"/><path d="M64 108H364" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><path d="M64 19L364 194" stroke="#34d399" stroke-width="3"/><circle cx="216" cy="108" r="7" fill="#facc15"/><text x="216.3076923076923" y="94.0" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">51%</text><text x="70" y="128.0" font-size="15" text-anchor="start" fill="#fb8b8b">sem piloto: 22</text><text x="356" y="143.39999999999998" font-size="15" text-anchor="end" fill="#34d399">com piloto</text><text x="214" y="266" font-size="15" text-anchor="middle" fill="#a9b7c6">parte do retrabalho que o piloto revela</text></svg>
```

Três decisões saem daí.

- **O recorte deve ser difícil, e não fácil.** Escolha o canal com a regra mais estranha, a agência com a fila maior, o tipo de cliente que mais trava. Um piloto que dá certo de primeira talvez não tenha revelado nada.
- **Escreva as suposições antes.** Sem lista, ninguém sabe se o piloto revelou 80% ou 20%.
- **Mudança conhecida dispensa piloto.** Se $q$ é baixo porque a equipe já fez aquilo três vezes, a volta de teste é um ritual caro.

O modelo é desta aula. Ele conta semanas e ignora que o piloto também treina pessoas e convence quem duvida. Esses ganhos existem. Só não os use para esconder que o piloto nada revelou.

## Marcar a volta ou ficar de vigia
Há dois jeitos de planejar uma volta. No primeiro, ela tem data e acontece mesmo que tudo pareça bem. No segundo, a equipe vigia sinais combinados e só volta se um deles acender. O instinto diz que marcar é mais seguro. Uma conta pequena mostra quando.

Seja $c$ o custo de uma volta, $q$ a chance de ela ser necessária, $v$ o custo de vigiar e $a$ o que se perde por descobrir pelo sinal, e não na data. Marcar custa sempre $c$. Vigiar custa $v + q(c+a)$. Marcar sai mais barato quando

$$ c\,(1-q) < v + q\,a $$

Com $c = 5$ semanas, $q = 0{,}3$, $v = 0{,}5$ e $a = 4$, o lado esquerdo dá 3,5 e o direito, 1,7. Vigiar é melhor. Se a descoberta tardia custar 12 semanas, o direito sobe para 4,1, e marcar vence. Se a chance de precisar for de 70%, o esquerdo cai para 1,5 e o direito, com $a = 4$, vai a 3,3: marcar vence de novo.

Em palavras: **marque a primeira volta, quando quase nada foi conferido; passe a vigiar quando as suposições maiores já caíram ou se firmaram**. Vigiar só conta como plano se o sinal, o limite e a pessoa que olha estiverem escritos. Sem isso, $a$ cresce em silêncio. A medicina testou essa mesma escolha em gente, e o resultado está em "Quebre de propósito".

## Medir várias vezes e parar quando der certo é um jeito de se enganar
Uma equipe itera. Ao fim de cada volta mede 100 pedidos e compara com a meta de 90%. Na quinta volta, a medida dá 91, e todos comemoram. Pode ser aprendizado. Pode ser sorte com paciência.

Suponha o pior: nada melhorou, e a taxa verdadeira é 85% o tempo todo. Qual é a chance de ao menos uma das medidas bater a meta?

A distribuição binomial dá a chance de 90 ou mais acertos em 100 quando cada pedido tem 85% de chance: 9,94%. Uma planilha tem essa conta pronta. O resto se faz com multiplicação. Falhar em uma medida tem chance de 90,06%; falhar em cinco seguidas, 0,9006 multiplicado por si mesmo cinco vezes, ou 59,2%. Sobram 40,8% para ao menos um acerto.

| O que a equipe faz | Chance de aprovar sem ter melhorado |
|---|---|
| Mede uma vez | 9,9% |
| Mede até 2 vezes e para no acerto | 18,9% |
| Mede até 5 vezes e para no acerto | 40,8% |
| Mede até 10 vezes e para no acerto | 64,9% |
| Passa uma vez e confirma com outros 400 pedidos | 0,02% |
| Faz cinco voltas com essa confirmação | 0,11% |

A chance de passar também na confirmação, com 360 ou mais em 400, é de 0,21%. Multiplicada por 9,94%, dá os 0,02% da tabela.

Medindo uma vez, a chance de aprovação por sorte é de cerca de 10%. Medindo cinco vezes e parando no acerto, passa de 40%. **Quem itera até a medida passar está, em parte, sorteando.** A pesquisa clínica conhece isso como análise repetida de dados que se acumulam. John Ludbrook lembra que o ensaio clínico ajusta a régua quando espia os dados no meio do caminho, e que em laboratório muita gente espia em segredo e não ajusta [@ludbrook2003]. A conta acima é mais severa que a dele em um ponto: cada volta colhe pedidos novos, de modo que as medidas são independentes.

A defesa é barata e está nas duas últimas linhas da tabela. Quando uma volta passar, meça de novo com mais pedidos antes de declarar. Com uma confirmação de 400, a chance de aprovar por sorte cai para 0,02% por volta. O preço é uma semana a mais. A discussão sobre a margem da medida está em [aula:togaf]. O ponto novo é que **repetir a volta aumenta o risco de se enganar, e o plano precisa prever a confirmação**.

## Onde a volta passa o tempo
Uma mudança aprovada em 12 horas de trabalho pode levar semanas. Christian Terwiesch e Christoph Loch acompanharam pedidos de mudança no projeto do ar-condicionado de um carro. As tarefas, somadas, não passavam de 10 dias. O pedido às vezes levava meses, ou um ano, e até 90% desse tempo era espera [@terwiesch1999, p. 8]. No exemplo numérico que montaram, uma passagem pelo processo leva 64,2 horas de expediente para 5,5 horas de trabalho [@terwiesch1999, p. 12].

O vilão é a ocupação de cada mesa. Quando uma pessoa trabalha a uma fração $\rho$ da capacidade, o tempo parado antes dela é, para pedidos que chegam sem hora certa e tarefas cuja duração varia bastante,

$$ \text{espera} = \frac{\rho}{1-\rho}\times \text{tempo da tarefa} $$

Com metade da agenda ocupada, a espera é igual à tarefa. Com 90%, é nove vezes a tarefa. A tabela aplica a fórmula a um percurso inventado pelo banco.

| Mesa | Ocupação | Horas de trabalho | Conta da espera | Horas paradas |
|---|---|---|---|---|
| Dona do processo | 50% | 2 | 0,5 ÷ 0,5 × 2 | 2 |
| Equipe de dados | 70% | 6 | 0,7 ÷ 0,3 × 6 | 14 |
| Risco | 80% | 2 | 0,8 ÷ 0,2 × 2 | 8 |
| Arquitetura | 90% | 1 | 0,9 ÷ 0,1 × 1 | 9 |
| Financeiro | 60% | 1 | 0,6 ÷ 0,4 × 1 | 1,5 |
| Total |  | 12 |  | 34,5 |

Agora compare duas mudanças. Na primeira, a equipe de dados decide pela arquitetura: a mesa de arquitetura sai do percurso, e a de dados passa a 7 horas de trabalho e 75% de ocupação, o que dá 21 horas paradas. Na segunda, nenhuma mesa passa de 70%: a espera do risco cai para 4,7 horas e a da arquitetura, para 2,3.

| Percurso | Trabalho | Parado | Parte do tempo com alguém trabalhando |
|---|---|---|---|
| Como está | 12 h | 34,5 h | 26% |
| Dados decide pela arquitetura | 12 h | 32,5 h | 27% |
| Nenhuma mesa acima de 70% | 12 h | 24,5 h | 33% |

A fórmula é o caso da relação de Pollaczek e Khinchine em que o desvio padrão da duração das tarefas é igual à média. Com tarefas de duração sempre igual, a espera cairia pela metade.

```svg alt="Barras por mesa: processo com 2 horas de trabalho e 2 paradas, dados com 6 e 14, risco com 2 e 8, arquitetura com 1 e 9, financeiro com 1 e 1,5" legenda="O trecho verde é trabalho; o vermelho, espera, com as horas ao lado. A arquitetura gasta 1 hora no pedido e o segura por 9."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="130" y="53" font-size="15" text-anchor="end" fill="#e6edf3">processo</text><rect x="140" y="34" width="22" height="26" fill="#34d399"/><rect x="162" y="34" width="22" height="26" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5" stroke-dasharray="5 4"/><text x="190" y="53" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">2</text><text x="130" y="93" font-size="15" text-anchor="end" fill="#e6edf3">dados</text><rect x="140" y="74" width="66" height="26" fill="#34d399"/><rect x="206" y="74" width="154" height="26" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5" stroke-dasharray="5 4"/><text x="366" y="93" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">14</text><text x="130" y="133" font-size="15" text-anchor="end" fill="#e6edf3">risco</text><rect x="140" y="114" width="22" height="26" fill="#34d399"/><rect x="162" y="114" width="88" height="26" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5" stroke-dasharray="5 4"/><text x="256" y="133" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">8</text><text x="130" y="173" font-size="15" text-anchor="end" fill="#e6edf3">arquitetura</text><rect x="140" y="154" width="11" height="26" fill="#34d399"/><rect x="151" y="154" width="99" height="26" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5" stroke-dasharray="5 4"/><text x="256" y="173" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">9</text><text x="130" y="213" font-size="15" text-anchor="end" fill="#e6edf3">financeiro</text><rect x="140" y="194" width="11" height="26" fill="#34d399"/><rect x="151" y="194" width="16.5" height="26" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5" stroke-dasharray="5 4"/><text x="173.5" y="213" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">1,5</text><rect x="20" y="244" width="16" height="16" fill="#34d399"/><text x="44" y="257" font-size="15" text-anchor="start" fill="#a9b7c6">horas de trabalho</text><rect x="200" y="244" width="16" height="16" fill="#3f2529" stroke="#fb8b8b" stroke-width="1.5"/><text x="224" y="257" font-size="15" text-anchor="start" fill="#a9b7c6">horas paradas</text></svg>
```

São 12 horas de trabalho e 34,5 paradas. A mesa de arquitetura gasta 1 hora e segura o pedido por 9. Dar à equipe de dados a decisão que era da arquitetura, mesmo deixando-a mais ocupada, corta 2 horas. Dar folga às duas mesas mais cheias corta 10. No caso real, os autores calcularam que um gestor capaz de aprovar na hora, sem esperar a reunião semanal, reduziria o percurso em 28% [@terwiesch1999, p. 13].

Volte ao plano de 9 semanas. Se cada volta passa por cinco mesas, ela não custa só o retrabalho: custa a fila. Uma empresa que quer iterar e mantém a arquitetura a 90% de ocupação pediu uma coisa e comprou outra. O estudo é de um projeto de automóvel, e os números de lá não valem para cá. O mecanismo vale para qualquer mesa cheia.

# linhas
## A regra do calendário nunca esquece, e quase sempre exagera
A tabela das oito peças comparou duas regras de volta. Vale provar o que cada uma garante, porque a prova diz quando usar qual.

Seja um desenho com peças $1, 2, \dots, n$, numeradas na ordem em que foram feitas. Escreva $i \to j$ quando a peça $j$ usa a peça $i$, e suponha que toda peça só usa peças anteriores: $i \to j$ implica $i < j$. Se a peça $k$ muda, uma peça está **em risco** quando existe um caminho de $k$ até ela.

::: teorema Quem está em risco
(a) Toda peça em risco vem depois de $k$ na ordem. (b) O conjunto em risco é o menor que uma equipe pode rever sem deixar de fora uma peça apoiada na decisão antiga, quando só conhece as ligações. (c) Percorra as peças em risco na ordem. Refaça a peça $j$ só se alguma das que ela usa ficou de fato diferente naquilo que $j$ usa. Ao fim, toda peça dispensada continua válida.
:::
::: demonstracao
(a) Um caminho de $k$ até $j$ é uma sequência $k \to i_1 \to \dots \to j$. Cada seta aumenta o número, logo $k < j$.

(b) Fora do conjunto não há caminho a partir de $k$: a peça não usa $k$ nem nada que se apoie em $k$, e continua válida. Dentro dele, tire uma peça $j$ qualquer. Existe um caminho de $k$ até $j$, e nada do que se sabe exclui que cada passo do caminho tenha mudado. Quem deixa $j$ de fora assume um risco que não pode descartar. Logo nenhum conjunto menor é seguro.

(c) Por indução na ordem. Quando chega a vez de $j$, todas as peças que ela usa já foram decididas, porque têm número menor. Se nenhuma ficou diferente no que $j$ usa, as entradas de $j$ são as mesmas de antes, e o desenho antigo de $j$ foi feito exatamente para essas entradas. Logo ele continua válido, e quem usa $j$ recebe o mesmo que recebia.
:::

A parte (a) justifica a regra do calendário: refazer tudo o que veio depois inclui todo mundo que está em risco. A parte (b) diz que ela costuma incluir gente demais. A (c) é o corte antecipado, com a condição escrita. A hipótese que mais falha é a primeira. Quando duas fases se usam uma à outra, não há ordem que sirva, e o par precisa ser tratado como uma peça só, ou como a matriz de retrabalho de [aula:togaf].

| Situação | Regra recomendada |
|---|---|
| Ninguém registrou quem usa o quê | Calendário: refaça da causa em diante |
| Há registro, e ele é confiável | Dependência: reveja só quem está em risco |
| Há registro e uma forma de comparar o antes e o depois | Dependência com corte antecipado |
| As fases se alimentam em círculo | Trate o círculo como uma peça só, com prazo |

## Quando cinco equipes se apoiam na mesma decisão
Até aqui havia uma equipe. Em uma empresa, a definição de "cliente" serve a cinco iniciativas ao mesmo tempo, e qualquer uma pode descobrir um motivo para reabri-la. A volta de uma vira a surpresa das outras.

Suponha que cada iniciativa tenha, por mês, uma chance $p$ de reabrir a decisão comum, sem relação com as outras. Com $n$ iniciativas, a chance de a decisão ficar parada por $t$ meses é $(1-p)^{nt}$. Se $p$ é 5% e uma equipe sozinha precisa de quatro meses de chão firme, ela os consegue em $0{,}95^4 = 81\%$ das vezes. Com cinco iniciativas, a chance cai para $0{,}95^{20} = 36\%$. Ninguém ficou menos cuidadoso. A decisão é que passou a ter mais motivos para se mover.

Há três respostas, e cada uma cobra seu preço.

- **Janela.** A decisão comum só muda em datas marcadas, por exemplo no começo de cada trimestre. Os achados do intervalo se acumulam e entram juntos. As equipes ganham chão, e um erro grave espera.
- **Versão.** A nova definição nasce ao lado da antiga, com data para a antiga sair. Ninguém para, e por um tempo existem duas verdades para conciliar.
- **Fatia estável.** A parte da definição que todos usam é separada e congelada. O resto fica livre. É a solução mais barata depois de pronta e a mais cara de descobrir.

A janela costuma vencer quando o erro é incômodo, e a versão, quando é grave. Seja qual for a escolha, ela pertence ao círculo de quem patrocina a carteira, e não a uma das equipes. Este é o assunto que falta em muitos planos de iteração: eles desenham a volta de um trabalho, e o estrago está entre os trabalhos.

### A equipe que refaz é sempre a mesma
As três respostas acima cuidam da decisão. Falta cuidar de quem está embaixo dela.

No transporte de uma região metropolitana fictícia, cinco equipes usam a mesma definição de **viagem**: o que conta como um deslocamento só, com um pagamento só. Em nove meses, ela foi reaberta quatro vezes. Duas pela equipe dos ônibus, uma pela do aplicativo, uma pela da tarifa social. Todas com motivo. Leocádia, a arquiteta principal, foi ver as semanas.

| Equipe | Reaberturas que pediu | Semanas por reabertura | Total |
|---|---|---|---|
| Catracas do metrô | 0 | 3 | 12 |
| Ônibus | 2 | 1 | 4 |
| Aplicativo | 1 | 0,5 | 2 |

A tarifa social pediu uma e não refez nada, porque a regra dela mora em um cadastro alheio. A quinta equipe, a dos relatórios, também não refez. Foram 18 semanas, e as catracas pagaram dois terços sem ter pedido nenhuma. O motivo não é lentidão: alguém precisa ir de madrugada a cada estação.

A quinta reabertura chega em março, com Adriel, da tarifa social. O elevador de uma estação quebra, quem usa cadeira de rodas dá a volta por outra linha, passa das duas horas de integração e paga de novo. São perto de 300 cobranças por semana. Josefa, chefe das catracas, responde em uma linha: "Não. Chega".

É o pedido mais justo dos cinco, e recebeu o único não. Josefa não está recusando a pessoa que paga duas vezes. Está recusando mais três semanas de madrugada para a mesma equipe, e ninguém lhe perguntou nada nas quatro vezes anteriores. Adriel vê uma cobrança errada, com vítima e valor, e uma colega dizendo que não.

**O que a janela resolve, e o que ela deixa doer.** Leocádia propõe duas datas por ano, janeiro e julho. As mudanças do intervalo entram juntas. Uma mudança conjunta custa 4 semanas às catracas, e não 3. Nas quatro reaberturas passadas, seriam 8 semanas em vez de 12. Só que julho está a 17 semanas. A R\$ 4,40 por cobrança, são 300 × 17 × 4,40, ou R\$ 22.440 tirados de quem já teve o elevador quebrado.

Por isso o combinado separou duas coisas que a palavra "reabrir" misturava. O **dano** não espera: a cobrança é devolvida em dois dias, por uma rotina que não toca nas catracas. A **definição** espera a janela. E entrou uma linha que ninguém tinha pedido: quem refaz recebe da reserva do programa, e não do próprio orçamento. Josefa ganhou duas pessoas emprestadas em julho.

Por que não cobrar de quem reabre? Parece justo, e ensina a calar. É o clube que esconde a volta, que você verá em "Quebre de propósito".

Nancy Staudenmayer, Marcie Tyre e Leslie Perlow estudaram três organizações de tecnologia em que os problemas eram conhecidos e ninguém os resolvia. A mudança só veio depois de algum acontecimento que alterou o ritmo habitual do trabalho. Uma pausa assim, dizem elas, serve de gatilho, libera recursos, coordena as pessoas e mostra que o assunto é sério [@staudenmayer2002]. É um argumento a favor da janela: ela é uma pausa que se marca. Lemos o resumo. São três casos, e as pausas de lá nem sempre foram planejadas. Que uma data no calendário tenha o mesmo efeito é aposta nossa.

**O preço.** Até julho, quem usa a cadeira de rodas adianta o dinheiro e confere se voltou. A solução é pior do que não cobrar, e Adriel fez questão de que a ata dissesse isso com essas palavras.

::: exercicio Quem pagou as voltas?
Uma definição foi reaberta três vezes. A equipe A pediu duas e gasta 1 semana por vez. A equipe B pediu uma e gasta 2. A equipe C não pediu nenhuma e gasta 5. Calcule a parte de cada uma e escreva o que diria a C antes da quarta reabertura.
:::
::: solucao
A gastou 3 semanas, B gastou 6 e C, 15. O total é 24, e C pagou 62,5% sem ter pedido nada. Uma mensagem possível: "Contei as semanas: das 24, quinze foram suas, e nenhuma das três voltas foi pedida por você. A quarta tem motivo. Antes de decidir a data, quero saber de você o que dá para juntar e de que ajuda precisa. A ajuda sai do programa".

**Correção, de 0 a 5.** Conta certa (1). Mostra o número a C antes de pedir (1). Não trata a resistência de C como má vontade (1). Separa o que é urgente do que pode esperar (1). Diz de onde sai o recurso (1).
:::

**Um degrau acima.** Quem é principal acompanha, além do número de voltas, **sobre quem elas caem**. A diretora do programa tem outra conta a fazer. Ela aprovou as quatro reaberturas, uma de cada vez, e em cada folha o custo era "pequeno". Nenhuma folha dizia que a equipe era a mesma. Ela também deu a cada equipe uma meta de entregas, e nenhuma pelo que causa nas outras. Josefa aprendeu a dizer não porque era a única forma de aparecer.

## Congelar aos pedaços
Entre fixar tudo e deixar tudo aberto existe um caminho usado em engenharia. Uma das empresas que Unger e Eppinger visitaram, do setor de defesa, fazia **congelamento progressivo**: fixava por partes o que já estava bem definido e dificilmente mudaria, e deixava o trabalho seguinte começar por ali [@unger2009, p. 394].

Para escolher o que congelar primeiro, cruze duas perguntas. Que chance esta decisão tem de mudar? Quantas peças se apoiam nela? A tabela é da aula.

| | Poucas peças dependem | Muitas peças dependem |
|---|---|---|
| **Chance baixa de mudar** | Decida e siga | Congele cedo e avise a todos |
| **Chance alta de mudar** | Deixe aberta, sem pressa | Teste **antes** de qualquer outra coisa |

O canto de baixo à direita é o lugar da primeira volta. No Banco Alameda, é a hora da ativação: ninguém conferiu se ela existe, e o prazo prometido se apoia nela. O canto de cima à direita é o presente que se dá às outras equipes. Uma decisão congelada com data e nome vale mais para elas do que um documento bonito ainda em discussão.

## O processo civil resolveu isso por escrito
Um juiz descobre, no meio de um processo, que um ato anterior é inválido. O que cai junto? A lei brasileira, no Código de Processo Civil, responde em três artigos, e eles são a regra de volta mais bem escrita que encontramos [@cpc2015].

O artigo 281 diz que, anulado o ato, perdem efeito os que dependem dele, e que a nulidade de uma parte não prejudica as que são independentes. É o conjunto em risco. O artigo 282 obriga o juiz a **declarar quais atos são atingidos** e o que fazer para repeti-los ou corrigi-los, e proíbe repetir o ato quando a falha não prejudicou a parte. É a lista de impacto e o corte antecipado. O artigo 283 manda anular só o que não puder ser aproveitado.

| Regra da lei | Regra para o ADM |
|---|---|
| Caem os atos que dependem do anulado | Reveja quem usa a decisão corrigida |
| Não caem os independentes | Diga o que continua valendo, por escrito |
| O juiz declara os atos atingidos | Quem reabre assina a lista de impacto |
| Sem prejuízo, não se repete | Se a mudança não altera o que os outros usam, pare |
| Aproveita-se o que for possível | Refaça a peça, e não a fase inteira |

A comparação é desta aula, e tem limite: no processo há um juiz, prazos e partes com direito de defesa. Mas ela mostra que o problema não é "de TI". Toda atividade que constrói em cima de decisões precisou inventar uma regra para quando uma delas cai. O direito aprendeu a mais importante: **quem declara a volta é obrigado a declarar o alcance dela**.

## Cinco botões para desenhar um processo de voltas
"Mais iterativo" não é instrução. Unger e Eppinger propõem medir um processo por cinco escalas [@unger2009, p. 389-391]. Três falam das voltas: **amplitude**, quantas fases cada volta atravessa; **número** de voltas entre fases; e **grau de planejamento**, do inesperado ao marcado em calendário. Duas falam das revisões: **rigidez**, se é possível passar com pendência, e **frequência**.

Eles aplicaram as escalas a dez empresas, de turbinas a software. Nenhum par teve a mesma assinatura. As de software tendiam a voltas largas e revisões flexíveis, e as de manufatura, ao contrário, com exceções dos dois lados. O que melhor separou os grupos foi outra coisa: **a facilidade de integrar e testar** [@unger2009, p. 397-399]. Quem monta um protótipo em um dia itera. Quem precisa fundir uma peça, não. São dez casos escolhidos, sem medida de sucesso, e os autores dizem que não pretendem provar causa [@unger2009, p. 392].

| Botão | Plano de 9 semanas | Ciclo pequeno primeiro |
|---|---|---|
| Amplitude | Voltas dentro de cada fase | De A a E |
| Número entre fases | Zero | Uma planejada, mais uma de reserva |
| Planejamento | Inesperado | Data marcada |
| Rigidez da revisão | Só passa completo | Passa com pendência escrita |
| Frequência | Ao fim de cada fase | Ao fim de cada ciclo |

A lição para o ADM vem da facilidade de testar. Pedir voltas a uma equipe que não consegue pôr um pedido real para atravessar o desenho é pedir reuniões. Antes de aumentar o número de voltas, barateie o teste: uma cópia do sistema central com dados fictícios, uma agência disposta a simular, uma planilha que faça o papel do serviço que ainda não existe.

Há também o descompasso que eles notaram: empresas de ciclo longo, que mais precisariam de sinal do mercado no caminho, são as que menos colhem esse sinal, porque o protótipo é caro [@unger2009, p. 400]. É a situação de muita arquitetura corporativa.

## Um contrato brasileiro que já nasce com data de fim
Limitar a volta parece questão de disciplina. Também pode ser cláusula. A Lei Complementar 182, de 2021, criou o Contrato Público para Solução Inovadora, em que o governo contrata um teste antes de contratar o fornecimento [@lc182, art. 14 e 15]. Leia as regras como um projeto de iteração:

- O contrato dura até 12 meses e só pode ser prorrogado uma vez, por mais 12.
- Ele precisa trazer as **metas** que validam a solução e o **método de medir**, antes de começar.
- Há teto de pagamento, de R\$ 1,6 milhão por contrato no texto da lei. Confira se houve atualização antes de usar o número.
- O trabalho executado é pago mesmo que o resultado não venha por causa do risco tecnológico.
- Se ficar comprovado que a solução é inviável, o contrato pode acabar antes.
- Só depois vem o contrato de fornecimento, outro documento, com outro limite.

Cada item responde a uma doença da iteração. A prorrogação única impede o piloto eterno. A meta com método impede escolher a régua depois. Pagar pelo teste que falhou permite que alguém diga que falhou. E a separação entre testar e fornecer impede que o protótipo vire produção sem decisão. Um acordo interno entre a área de negócio e a de arquitetura pode copiar os seis. Isto é leitura de aula, e não orientação jurídica: para contratar, procure quem responde por licitações.

## Decidir com pressa cria a obrigação de voltar
O decreto brasileiro que regula a análise de impacto das normas trata de outro caso frequente: decidir sem tempo de estudar. A regra editada com urgência pode dispensar a análise prévia. Em troca, precisa passar por uma avaliação de resultado em até **três anos** [@decreto10411, art. 12]. Quem pula o estudo contrata a volta na mesma hora.

Compare com a prática comum em arquitetura: a exceção urgente é aprovada "provisoriamente", sem data, e faz aniversário. A versão corporativa do decreto cabe em uma linha da ata: *decidido sem conferir a suposição tal; volta marcada para tal dia; responsável, fulana*. Três anos é prazo de lei. Para uma suposição sobre um dado, três semanas costumam bastar.

## Em série ou em paralelo
A volta em série melhora uma ideia. O paralelo compara várias. A escolha foi testada de dois jeitos.

Steven Dow e colegas sortearam 33 pessoas para criar anúncios de uma revista. Todas fizeram cinco esboços com crítica e um anúncio final, no mesmo tempo total. Um grupo recebia a crítica depois de cada esboço. O outro fazia três esboços, ouvia, fazia mais dois, ouvia e fechava. Os anúncios do segundo grupo tiveram mais cliques e notas melhores e eram mais variados entre si. No primeiro grupo, 8 de 17 pessoas descreveram a crítica como negativa; no segundo, nenhuma. Em uma segunda tarefa, de construir um protetor de ovos, os dois jeitos empataram [@dow2009par, p. 3-7].

Alceu Salles Camargo Júnior comparou as duas estratégias com modelos matemáticos, em um doutorado na USP. O paralelo rende mais quando há muita incerteza ou complexidade. Rende mais também com pouca incerteza, se o desenvolvimento é caro e a janela para vender é curta [@camargo2003, p. xxi].

::: experimento Uma tarde para decidir entre série e paralelo
Escolha uma decisão com duas ou mais saídas defensáveis, como onde validar a renda. Peça a três pessoas um desenho de uma página cada, sem conversa entre elas, em 40 minutos. Ponha os três lado a lado e faça uma crítica só, comparando. Se os três forem quase iguais, siga em série com um deles. Se forem muito diferentes, a equipe acaba de descobrir uma pergunta que ninguém tinha feito. O roteiro é da aula e se inspira no estudo de Dow.
:::

O paralelo tem um efeito humano que a conta não mostra. Quando há três desenhos na mesa, criticar um deles não é criticar uma pessoa. Quando há um só, a segunda volta começa com alguém na defensiva.

# quebre
## O Open Banking brasileiro trocou de data no meio do caminho, em público
Quase nenhuma empresa publica o histórico de suas voltas. O Banco Central publica. O texto consolidado da norma do Open Banking, hoje Open Finance, guarda cada redação abandonada ao lado da que a substituiu. É um laboratório raro: dá para ler um plano em fases, com milhares de peças de outras empresas penduradas nele, sendo refeito.

A norma nasceu em maio de 2020, com quatro entregas marcadas entre novembro de 2020 e outubro de 2021. Em novembro de 2020, três das quatro datas mudaram [@resconj1, art. 55]. Em junho de 2021, o cronograma saiu da resolução conjunta e passou para uma norma do próprio Banco Central, que dividiu o que restava em oito entregas, até setembro de 2022 [@resbcb109, art. 2º]. Três semanas depois, uma data mudou. Em agosto, mudou outra [@resbcb109, art. 2º].

```svg alt="Linha do tempo de cinco entregas do Open Banking brasileiro. Todas têm ao menos uma data abandonada e uma data final posterior" legenda="Cada linha é uma entrega. Círculo vazio: data que constou da norma e foi trocada. Quadrado: a data que ficou. Fonte: textos do Banco Central."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><path d="M158 34V252" stroke="#2b3a4d" stroke-width="2"/><text x="157.62" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">2021</text><path d="M311 34V252" stroke="#2b3a4d" stroke-width="2"/><text x="310.91999999999996" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">2022</text><text x="120" y="61" font-size="15" text-anchor="end" fill="#e6edf3">produtos</text><path d="M144 56H171" stroke="#facc15" stroke-width="3"/><circle cx="144" cy="56" r="7" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><rect x="163" y="48" width="16" height="16" fill="#34d399"/><text x="120" y="105" font-size="15" text-anchor="end" fill="#e6edf3">clientes</text><path d="M221 100H252" stroke="#facc15" stroke-width="3"/><circle cx="221" cy="100" r="7" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><circle cx="240" cy="100" r="7" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><rect x="244" y="92" width="16" height="16" fill="#34d399"/><text x="120" y="149" font-size="15" text-anchor="end" fill="#e6edf3">iniciar Pix</text><path d="M259 144H284" stroke="#facc15" stroke-width="3"/><circle cx="259" cy="144" r="7" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><rect x="276" y="136" width="16" height="16" fill="#34d399"/><text x="120" y="193" font-size="15" text-anchor="end" fill="#e6edf3">mais produtos</text><path d="M282 188H304" stroke="#facc15" stroke-width="3"/><circle cx="282" cy="188" r="7" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><rect x="296" y="180" width="16" height="16" fill="#34d399"/><text x="120" y="237" font-size="15" text-anchor="end" fill="#e6edf3">transações</text><path d="M282 232H374" stroke="#facc15" stroke-width="3"/><circle cx="282" cy="232" r="7" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><circle cx="304" cy="232" r="7" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><rect x="366" y="224" width="16" height="16" fill="#34d399"/><circle cx="24" cy="276" r="7" fill="#0f1419" stroke="#facc15" stroke-width="2.5"/><text x="40" y="281" font-size="15" text-anchor="start" fill="#a9b7c6">data abandonada</text><rect x="216" y="268" width="16" height="16" fill="#34d399"/><text x="240" y="281" font-size="15" text-anchor="start" fill="#a9b7c6">data final</text></svg>
```

| Entrega | Primeira data | Data final | Trocas | Dias de diferença |
|---|---|---|---|---|
| Dados de canais e produtos | 30/11/2020 | 01/02/2021 | 1 | 63 |
| Dados de clientes | 31/05/2021 | 13/08/2021 | 2 | 74 |
| Iniciar pagamento por Pix | 30/08/2021 | 29/10/2021 | 1 | 60 |
| Dados de outros produtos | 25/10/2021 | 15/12/2021 | 1 | 51 |
| Transações desses produtos | 25/10/2021 | 31/05/2022 | 2 | 218 |

As contagens são nossas, feitas sobre os textos das normas. A leitura fácil seria "atrasou". Uma leitura mais útil observa três movimentos.

**A entrega grande foi partida.** Em 2020, todos os serviços vinham juntos em agosto de 2021. Em junho de 2021, viraram Pix primeiro, depois transferências, proposta de crédito, boletos e débito em conta, com meses entre um e outro. É amplitude menor por volta, e mais voltas.

**A autoridade sobre a data desceu.** Mudar a resolução conjunta exigia acordo entre o Conselho Monetário Nacional e o Banco Central. Com o cronograma em norma própria, o Banco Central mudou datas em julho e agosto sozinho. Volta frequente pede que a decisão de voltar fique perto de quem vê o problema.

**A data se moveu, e o objeto não.** O que cada fase entrega continuou reconhecível do começo ao fim. Quem construía sabia o que construir.

O que os textos **não** contam é o motivo de cada troca, nem o custo para as instituições que tinham se preparado para a data antiga. Também não sabemos se a versão sem trocas teria sido melhor. O caso mostra uma forma de planejar a volta em público. Não mostra que ela foi a ideal.

## O clube em que todo mundo esconde a volta
Por que uma equipe que descobriu um erro na fase D não avisa? Ford e Sterman recolheram depoimentos em empresas de eletrônica, defesa e automóveis. Em uma delas, a reunião semanal dos líderes tinha apelido: **clube dos mentirosos**. Cada um sabia que seu pedaço estava atrasado, sabia que os outros também estavam e esperava que alguém confessasse primeiro. O prazo escorregaria, e todos ganhariam tempo sem culpa [@ford2003b, p. 213].

Ninguém ali era desonesto por gosto. Os autores listam o que se ganha escondendo: o avanço aparente continua, a chefia não intervém, a fase seguinte não reclama, e talvez outro atraso cubra o seu [@ford2003b, p. 213]. Para a pessoa, calar é racional. Para o conjunto, é desastre. No modelo que construíram para um dos projetos, esconder todo o retrabalho nas primeiras fases empurra o fim em 15 semanas a mais do que mostrar tudo, e leva o esforço de 134% para 200% do escopo [@ford2003b, p. 214]. São números de simulação, calibrada em um projeto real, e não medição de muitos.

Eles acrescentam um detalhe que toda pessoa que dirige deveria ouvir. Quem cresceu nesse clube e virou chefe nem sempre o fecha. Alguns apertam ainda mais o prazo, o que aumenta o motivo para esconder [@ford2003b, p. 216].

| Sinal do clube | Troca que o enfraquece |
|---|---|
| Voltas só aparecem perto da entrega | Toda reunião começa por "o que reabrimos desde a última?" |
| Quem reabre fica com o atraso no nome | O atraso vai para a causa, e não para quem avisou |
| O plano não tem linha de volta | Reserva de semanas com dona, visível desde o primeiro dia |
| Avisar custa um formulário longo | Uma linha serve, no mesmo dia |

A última linha tem fonte: uma engenheira ou engenheiro contou aos autores que a equipe adiava o aviso para fugir da papelada do processo de mudança [@ford2003b, p. 213]. Um controle pesado sobre as voltas produz menos voltas **registradas**.

## Sobrepor fases poupa tempo e cobra em erro escondido
Uma resposta comum ao prazo é começar a fase D antes de a C terminar. No modelo de Ford e Sterman, aumentar a sobreposição em 50% corta 22% da duração. Outros 50% cortam só mais 6%. Os erros que chegam ao cliente sobem de 5% para 6,7% do escopo, porque mais trabalho se apoia em informação provisória e há menos tempo de conferir [@ford2003a, p. 183-184]. O autor de um mestrado da UFMG, Daniel Drumond, chegou a conclusão parente por outro modelo: passar informação cedo demais, sob incerteza, pode **alongar** o projeto, e existe um momento melhor para passá-la [@silva2010].

Sobrepor vale quando a parte liberada é estável. A pergunta certa para a equipe da fase C é "que pedaço disto você apostaria que não muda?", e não "já dá para adiantar?".

## A volta marcada perdeu para a volta vigiada, em um ensaio com pacientes
Quem opera uma infecção grave no abdome sabe que talvez precise operar de novo. Durante anos, houve duas escolas. Uma marcava a segunda cirurgia para dali a poucos dias, qualquer que fosse o estado da pessoa. A outra observava e só reabria se houvesse piora ou falta de melhora. É a escolha entre marcar e vigiar, com o que há de mais sério na mesa.

Um ensaio em sete hospitais dos Países Baixos sorteou a conduta. Entre as pessoas acompanhadas por um ano, morreram 29% no grupo da vigilância e 36% no da volta marcada. Entre as que sobreviveram, 40% e 44% tiveram complicação grave. Essas diferenças são compatíveis com o acaso, e o próprio estudo conclui que os resultados foram comparáveis [@opmeer2010]. O que mudou foi o preço. Houve 113 reoperações no grupo da vigilância e 233 no outro, e o custo médio foi de 65.768 euros contra 83.450, com diferença entre 5 mil e 29 mil no intervalo de 95% [@opmeer2010]. O artigo principal do ensaio é de 2007 [@vanruler2007].

Dois cuidados antes de transportar. Reoperar fere, e reler um desenho não. E a vigilância ali era de terapia intensiva: gente treinada, sinais definidos, dia e noite. O resultado não diz "não planeje voltas". Diz que **voltar por calendário, quando existe vigilância de verdade, pode custar mais sem proteger mais**.

Para a arquitetura, a pergunta que fica é incômoda. Sua equipe tem vigilância de verdade? Se ninguém olha a suposição toda semana, a volta marcada ainda é a escolha prudente. Se olha, reuniões trimestrais de reabertura geral podem ser a cirurgia de que ninguém precisava.

## Obra pública: o projeto descobre o terreno com a máquina na rua
O Brasil tem uma fotografia do que acontece quando a surpresa chega tarde e o plano não prevê volta. Em 2018, o Tribunal de Contas da União levantou 38.412 obras com dinheiro federal. Estavam paradas ou inacabadas 14.403, ou 37,5% [@tcu2019]. O tribunal apontou três causas principais, e a primeira é contratar com **projeto básico deficiente**. Nos dados do programa de aceleração do crescimento, o motivo "técnico" respondeu por 47% das paralisações [@tcu2019].

O projeto básico é a fase que deveria descobrir o solo, o rio e o cano. Quando ela é feita às pressas, a descoberta acontece com o canteiro montado. E então aparece o pior de dois mundos: o contrato foi escrito para uma passagem única, de modo que voltar exige aditivo, disputa e, às vezes, abandono. "Abandono pela empresa" é o segundo motivo da lista, com 23%.

Obra não é sistema, e esses números não medem arquitetura corporativa. O paralelo está na sequência: suposição não conferida, contrato rígido, volta sem dono. O remédio também se parece. Gastar antes, em um recorte difícil, para que a surpresa apareça quando ainda cabe no orçamento.

## Iterar por decreto produz relatórios sobre iteração
O governo federal dos Estados Unidos fez o experimento em escala. Desde 2012, a regra do órgão central de orçamento pede que projetos de software entreguem algo útil ao menos a cada seis meses, e uma lei de 2014 passou a exigir que a pessoa responsável pela tecnologia de cada órgão certifique isso [@gao18148, p. 7-8].

O órgão de auditoria foi olhar. Para 2017, 62% dos 166 grandes investimentos estavam certificados. O total esconde a variação: 10 de 10 em um departamento, 10 de 33 na Defesa. Só 4 dos 24 órgãos tinham regra clara sobre o que certificar [@gao18148, p. 14-15 e resumo]. Em uma auditoria anterior, ao conferir projetos de 7 departamentos, cerca de metade relatava entrega a cada seis meses, e os números dados aos auditores divergiam dos publicados no painel [@gao16469].

Quando perguntados sobre o que atrapalhava, 14 dos 24 órgãos falaram de falta de pessoas ou de preparo, 9 de dinheiro atrasado ou insuficiente, 6 de governança lenta e 6 disseram que a natureza do projeto tornava o ritmo inviável [@gao18148, p. 20]. O último ponto não é só desculpa: um sistema que controla tráfego aéreo não libera pedaços a cada semestre.

A lição para quem governa arquitetura é antiga e dura. **Exigir a volta sem dar gente, dinheiro e decisão rápida muda o formulário.** E medir a frequência das entregas, sem perguntar o que cada uma ensinou, premia quem fatia o que já sabia fazer.

## A mudança viaja por onde o desenho não mostra
A lista de impacto depende de saber quem usa o quê. Quanto se pode confiar nela? Monica Giffin, em um mestrado no MIT, analisou os pedidos de mudança de um grande sistema técnico, dominado por software, desenvolvido ao longo de quase uma década: 41.551 pedidos, em 46 áreas [@giffin2007, p. 30].

Quatro achados servem à fase E:

- **Quase sempre a mudança fica em casa.** A chance de se espalhar de uma área para outra raramente passou de 5%, e passou de 10% em pouco mais de 2% dos pares possíveis [@giffin2007, p. 44].
- **Quando corre, corre longe.** A maior cadeia ligou 2.579 pedidos. A maioria das cadeias analisadas tinha de 15 a 60 [@giffin2007, p. 45-46].
- **Ela aparece onde não era esperada.** Houve propagação entre áreas sem ligação documentada, e esses casos cresceram conforme o programa avançava e as folgas do desenho se esgotavam [@giffin2007, p. 44-45].
- **As ligações mais conhecidas deram menos trabalho.** Áreas documentadas como muito conectadas tiveram menos espalhamento do que se previa. A autora supõe que o cuidado chegou antes [@giffin2007, p. 45].

O terceiro achado limita o teorema da parte "Linha a linha": a lista calculada é o piso. O quarto traz a boa notícia: escrever a ligação parece mudar o comportamento de quem trabalha nela. É hipótese da autora, em um sistema só, cuja identidade foi protegida.

Ela também classificou as áreas. Umas **absorvem** mudança, recebem mais do que passam adiante. Outras **multiplicam**. Vale fazer essa conta com as decisões do seu desenho. A peça que mais multiplica merece a volta de teste mais cedo.

## O que se sabe sobre iterar em arquitetura corporativa
Matheus Hauder e colegas perguntaram a 105 profissionais de arquitetura quais princípios ágeis usavam. Disseram ter abordagem iterativa 79%, e incremental, 87%. A mesma pesquisa traz números que não combinam com esses. Só 42% preferem entregar no prazo a entregar completo. Só 38% se preocupam de fato em saber se alguém usa o que produzem. E 38% sofrem com resultado que envelhece antes de ficar pronto [@hauder2014, p. 43-45].

Quem itera de verdade entrega incompleto de propósito e confere o uso. A distância entre 79% e 42% sugere que, para parte dos respondentes, "iterativo" descreve o calendário. A leitura é nossa, porque a pesquisa só permitia confirmar ou negar cada princípio, como os autores reconhecem [@hauder2014, p. 45]. A amostra foi de convite, com 58% de pessoas na Europa e um quarto em consultorias de TI, e nada ali liga iteração a resultado.

Hakunavanhu Ndoro, em um mestrado na Universidade da Cidade do Cabo, foi atrás do como, com seis entrevistas e onze documentos em duas empresas globais de tecnologia financeira. As pessoas ligam o trabalho em ciclos curtos a menos ambiguidade. As mesmas pessoas apontam a arquitetura, às vezes, como gargalo dos ciclos, e a relação entre o roteiro da empresa e os itens de trabalho ficou obscura [@ndoro2023, p. 104-106]. São percepções de seis pessoas. Não encontramos, nesta busca, estudo que compare iniciativas de arquitetura com e sem voltas planejadas.

## Quando a sequência ganha
Um trabalho de mestrado do MIT, de Eduardo Málaga Chocano, simulou projetos pequenos de software nos dois modos. O iterativo terminou antes quando o entendimento crescia rápido, porque cortava o tempo ocioso. O sequencial teve prazo e qualidade **mais estáveis**: mudar a experiência da equipe ou a produtividade mexia menos com o resultado. O autor conclui que, com condições iniciais incertas e pouca folga na data e na qualidade, a sequência pode ser a opção de menor risco [@malaga2004, p. 68-69].

A conclusão contraria o que costuma ser ensinado, que é iterar justamente quando há incerteza. As duas ideias falam de incertezas diferentes. Iterar ajuda quando não se sabe **o que** construir. Custa caro quando não se sabe se **a equipe** consegue aprender no ritmo que o ciclo exige. Uma equipe nova, com prazo legal e problema conhecido, talvez precise de uma sequência bem conferida. É uma simulação sem dados de projetos reais para calibrar, como o autor avisa [@malaga2004, p. 68-69], e por isso vale como hipótese.

## Quem paga pela volta dos outros
**Quem implanta.** Uma dissertação da Unisinos ouviu gerentes e consultoras de pequenas e médias empresas brasileiras que instalam sistemas de gestão. As causas citadas se espalham pelos dois lados: área comercial com poder demais, especificação desligada do que o cliente precisa, equipe mal treinada, gestores do cliente que resistem, conflito interno [@souza2019]. Lemos o resumo. Repare que quase nenhuma dessas causas está nas mãos de quem refaz a instalação no sábado.

**Quem fornece com preço fechado.** Uma volta que a contratante chama de aprendizado pode ser prejuízo para a contratada. Se o plano prevê voltas, o contrato precisa dizer quem paga a segunda.

**Quem atende.** Cada ciclo novo no banco muda a tela da agência. A quarta mudança em um ano consome a paciência de quem está de frente para a fila. O custo de reaprender não aparece em nenhuma das nossas contas.

Há também usos ruins da palavra. "Vamos iterar" pode querer dizer "não decidimos, e você descobre construindo". Pode adiar para sempre a conversa sobre segurança. Pode transformar cliente em cobaia sem aviso. Um teste honesto: a volta tem suposição escrita, data de fim e alguém que perde algo se ela falhar? Se não tem as três, é indecisão com bom nome.

**Quando não planejar voltas.** Quando o desenho é repetição conhecida. Quando a decisão se desfaz em uma tarde. Quando o erro não tem volta, como apagar dado de cliente ou desligar um controle obrigatório: ali se confere antes, e não se aprende com o erro.

# agora
## Um plano de voltas em uma página
O modelo está preenchido para o Banco Alameda, com números fictícios. Copie, troque os dados e leve para quem patrocina **antes** do primeiro desenho.

| Campo | Preenchido |
|---|---|
| Recorte da primeira volta | Conta individual, pelo aplicativo, clientes que já têm cartão |
| Por que este recorte é difícil | Passa pelo sistema central e pela fila de exceções |
| Suposições que ele testa | 1. O sistema central envia a hora da ativação. 2. A equipe da tarde cobre as exceções |
| Quanto revela, no nosso palpite | 70% do retrabalho possível |
| Custo e fim | 6 semanas e meia, até 14 de agosto |
| Reserva para voltas | 4 semanas, com a dona do processo, visíveis no cronograma |
| Quem pode mandar voltar a B, C ou D | A equipe, com aviso no mesmo dia |
| Quem pode mandar voltar a A | A diretora de operações |
| O que não volta | A regra de verificação de identidade |
| Como confirmamos a medida | Segunda amostra de 400 pedidos |

De onde vem cada campo. O recorte difícil e a parte revelada saem da conta do piloto. A reserva visível enfraquece o clube dos mentirosos. As duas linhas de autoridade seguem os círculos da parte "A ideia". A confirmação evita a medida que passa por sorte. **Quando não usar:** se cabe em uma equipe e em uma semana, converse e faça.

## Quatro semanas, dia a dia
Uma primeira volta de ponta a ponta assusta quem nunca fez. O calendário abaixo é um exemplo para um recorte pequeno. Ajuste os dias e mantenha a ordem das perguntas.

| Quando | O que a equipe faz | O que precisa existir no fim |
|---|---|---|
| Semana 1, começo | Escreve a promessa e as cinco suposições que mais derrubam peças | Uma página, com a dona de cada suposição |
| Semana 1, fim | Segue três pedidos reais com quem opera | O fluxo de hoje, com horas de espera |
| Semana 2 | Desenha dados e sistemas só do recorte e anota quem usa o quê | O registro de dependências, com até 15 linhas |
| Semana 3, começo | Testa a suposição mais perigosa com o sistema de verdade, ou uma cópia | Um sim ou um não, com a prova |
| Semana 3, fim | Corrige e escreve a ata de reabertura, se algo caiu | A lista do que continua valendo |
| Semana 4, começo | Faz uma pessoa de fora atravessar o desenho com um caso difícil | A lista de onde ela travou |
| Semana 4, fim | Decide com quem patrocina: ampliar, voltar ou parar | Uma decisão assinada e a próxima data |

O teste da suposição mais perigosa fica na semana 3, e não na 4, por um motivo simples: precisa sobrar tempo para a volta que ele provoca. Uma equipe que marca o teste para a última semana planejou uma surpresa, e não um ciclo.

## A conversa que evita o "vocês erraram"
O caso da fábrica de ferro mostrou o preço de a direção não saber que está em terreno desconhecido. A conversa abaixo é fictícia e acontece **antes** do primeiro desenho.

- **Diretora:** Quanto tempo leva?
- **Arquiteta:** Nove semanas se tudo o que supomos estiver certo. Não aposto nisso. Há duas suposições que ninguém conferiu.
- **Diretora:** Então quanto?
- **Arquiteta:** Seis semanas e meia para um recorte difícil, e aí digo quanto falta. Se as suposições caírem, você saberá em agosto, e não em novembro.
- **Diretora:** E se caírem, vocês erraram?
- **Arquiteta:** Se caírem, o recorte fez o trabalho dele. O erro seria não ter testado. Combino uma coisa: toda vez que algo cair, você recebe no mesmo dia o que caiu, o que é atingido e o que continua de pé.
- **Diretora:** E o que eu faço?
- **Arquiteta:** Duas coisas. Não perguntar quem errou nas primeiras 24 horas. E decidir rápido quando a volta for à promessa, porque essa só você pode mudar.

Repare no que a arquiteta não disse: que iterar é moderno, que o método manda, que vai dar certo. Ela deu um prazo para o recorte, uma forma de avisar e um pedido.

## A ata de reabertura
Esta é a menor ata que cumpre as regras do Código de Processo Civil, traduzidas. Cinco linhas, escritas no dia.

| Linha | Exemplo |
|---|---|
| O que caiu | "Dados, versão 1: supunha que o sistema central envia a hora da ativação" |
| Como soubemos | "Teste de 12 de julho, com um pedido real" |
| O que é atingido | "Integração e pacotes. Rever até 26 de julho. Responsável: Iara" |
| O que continua valendo | "Promessa, fluxo, telas e rede" |
| O que perguntamos às vizinhas | "Alguém usa a hora da ativação para outra coisa?" |

A quarta linha é a que mais falta nas atas reais e a que mais acalma. Sem ela, cada equipe imagina o pior e para.

## Três perguntas para a reunião de segunda-feira
1. O que reabrimos desde a última reunião, e quem está revendo o que dependia daquilo?
2. Que suposição, se cair, derruba mais peças? Quando ela será testada?
3. Quanto da reserva já foi usado? Se nada foi usado na metade do prazo, ou a sorte foi grande, ou alguém está calado.

## Exercícios
::: exercicio 1. Qual das três palavras?
Classifique em iteração, incremento ou retrabalho. (a) A equipe refaz o mapa de sistemas porque a lista usada era do ano passado. (b) Depois da conta individual, desenha a conta para menores de idade. (c) No dia marcado, a equipe repassa de A a E com o que aprendeu em uma agência. (d) A diretoria troca a meta, e a equipe chama de "volta 2".
:::
::: solucao
(a) **Retrabalho.** Algo dado como pronto se apoiava em informação errada. (b) **Incremento**, com uma pergunta pendente: a parte pronta aguenta a nova? A conta de menor exige representante legal, e isso pode transformar o incremento em volta. (c) **Iteração** planejada. (d) Nenhuma das três. É promessa nova, e precisa de quem a assina. Chamá-la de volta 2 esconde a decisão da direção.
:::

::: exercicio 2. Lista de impacto
Cinco peças: 1 promessa, 2 processo (usa 1), 3 dados (usa 2), 4 regra de crédito (usa 1 e 3), 5 pacotes (usa 2 e 4). A peça 3 muda. (a) Quem está em risco? (b) A equipe refaz 4 e ela sai igual. E a 5? (c) O que a regra do calendário mandaria refazer?
:::
::: solucao
(a) 4, que usa 3, e 5, que usa 4. (b) A 5 usa 2 e 4. A 2 não está em risco, e a 4 saiu igual. Pela parte (c) do teorema, a 5 está dispensada. (c) Tudo de 3 em diante: 3, 4 e 5. Aqui as duas regras coincidem no alcance, e o ganho vem todo da comparação.
:::

::: exercicio 3. Vale o piloto?
O plano custa 20 semanas. A equipe estima 60% de chance de uma surpresa que custaria 15 semanas. O piloto custa 5 e revelaria 80% dela. Vale? Qual é o preço máximo do piloto?
:::
::: solucao
O ganho esperado é $0{,}6 \times 0{,}8 \times 15 = 7{,}2$ semanas. O piloto custa 5. Vale, com saldo esperado de 2,2 semanas. O preço máximo é 7,2.

A resposta madura olha a dispersão. Em 40% dos casos não há surpresa, e o piloto custou 5 semanas por nada. Quem patrocina precisa ouvir isso antes, senão lerá o bom resultado como desperdício. E a chance de 60% é um palpite: se fosse 40%, o ganho cairia para 4,8, abaixo do custo.
:::

::: exercicio 4. A reunião que segura a volta
Uma mesa trabalha a 80% da capacidade, e cada pedido exige 3 horas dela. Pela fórmula da aula, quanto o pedido espera? E se a ocupação cair para 60%? O que muda se, além disso, a mesa só decide na reunião de quinta-feira?
:::
::: solucao
A 80%: $0{,}8/0{,}2 \times 3 = 12$ horas. A 60%: $0{,}6/0{,}4 \times 3 = 4{,}5$ horas.

A reunião semanal acrescenta outra espera, que a fórmula não inclui. Um pedido que chega em um dia qualquer aguarda, em média, meia semana. Reduzir a ocupação e manter a reunião corta a fila errada. Esse é o caso em que decidir na hora, com critério escrito, rende mais que contratar.
:::

::: exercicio 5. A medida que passou
Uma equipe mediu ao fim de quatro voltas: 84, 88, 86 e 91, em amostras de 100, com meta de 90%. Anunciou o fim. Escreva a pergunta que você faria e a decisão que recomendaria.
:::
::: solucao
Pergunta: "se a taxa verdadeira estivesse parada em 87%, qual a chance de alguma das quatro amostras dar 90 ou mais?". É bem maior que a de uma só. As quatro medidas somam 349 em 400, ou 87,25%, e não mostram subida clara.

Recomendação: não reabrir o desenho e não encerrar. Medir 400 pedidos da versão atual. Se der 90% ou mais, encerrar. Se der perto de 87%, a volta 4 não melhorou nada, e a causa ainda está por achar. O erro grave seria somar as quatro medidas como se fossem da mesma versão: se cada volta mudou algo, elas medem coisas diferentes. A soma serve só para mostrar que a hipótese "nada mudou" sobrevive.
:::

## Uma questão de qualificação: a volta que ninguém quer assinar
O Banco Alameda, fictício, está na fase E da abertura de contas. Os dados abaixo são inventados e se contradizem.

- A equipe de tecnologia descobriu que a verificação de renda depende de um serviço que será desligado em 14 meses. Quem escolheu esse serviço, na fase C, foi a pessoa que hoje coordena a fase E.
- A equipe de dados diz que trocar o serviço atinge **três** peças. A equipe de integração, que não foi consultada, diz ter visto "umas dez".
- O piloto, feito com clientes que já tinham cartão, passou com 92 em 100. Esses clientes não usam a verificação de renda.
- Já foram gastas 11 das 9 semanas planejadas. A reserva era de 2. A diretora prometeu ao conselho uma data, daqui a 5 semanas.
- O fornecedor propõe entregar assim e "trocar o serviço na próxima iteração".

**Pergunta.** Você volta? Até onde, com que lista de impacto, e o que diz ao conselho? Compare sua escolha com a proposta do fornecedor.

::: solucao Comentário e critérios
Não há gabarito único. Uma resposta defensável:

**Primeiro, três dias para a lista.** Três peças ou dez é a diferença entre duas saídas, e ninguém a mediu. Reunir dados e integração, abrir as ligações uma a uma, e usar a lista maior enquanto houver dúvida.

**Depois, uma volta curta a C, com corte.** Trocar o serviço por uma **interface** que esconda qual fornecedor responde, e manter o serviço antigo atrás dela. Se as peças que usam a renda continuarem recebendo o mesmo dado, o corte antecipado dispensa rever o resto. A troca do fornecedor vira trabalho de 14 meses, com dona e data, e não de 5 semanas.

**Refazer a leitura do piloto.** Os 92 em 100 não dizem nada sobre renda, porque aqueles clientes não passam por ela. O recorte era fácil. É preciso um teste pequeno com clientes que passem.

**Ao conselho:** a data vale para clientes com cartão; os demais entram em outra data; a causa é uma suposição da fase C que não foi conferida; e a revisão das peças dependentes já tem responsável.

**A proposta do fornecedor** ganha se "próxima iteração" vier com contrato, preço, data e multa. Sem isso, é incremento sem volta: o banco lança sobre um serviço condenado e perde força para negociar. **Voltar a A** ganha se a lista de dez se confirmar e a promessa de um dia não couber sem esse serviço.

| Critério | Insuficiente | Bom | Excelente |
|---|---|---|---|
| Alcance da volta | Aceita um dos números | Manda conferir antes de decidir | Diz como conferir, em quanto tempo e o que fazer enquanto não sabe |
| Piloto | Usa os 92% como prova | Nota que a amostra não passa pela renda | Desenha o teste que faltou e estima o que ele revela |
| Pessoas | Procura culpa | Percebe o conflito de quem coordena | Tira a pessoa da posição de julgar a própria escolha, sem expô-la |
| Conselho | Pede mais prazo | Explica causa e nova data | Separa o que vale já, o que fica para depois e o que ainda não se sabe |
| Alternativa | Ignora o fornecedor | Recusa com motivo | Diz sob que cláusulas aceitaria |
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quando uma decisão de arquitetura é reaberta, a lista de peças atingidas que a equipe escreve no dia acerta quanto do que será de fato alterado?

**Método.** Acompanhar de 20 a 30 reaberturas em duas ou três organizações. No dia da reabertura, guardar a lista escrita. Sessenta dias depois, levantar nas versões de documentos e no código o que mudou por causa dela. Calcular quantas peças listadas mudaram e quantas mudadas não estavam na lista.

**Dado.** Registro de decisões, histórico de versões e entrevista curta com quem alterou cada peça.

**Ameaças.** Escrever a lista pode mudar o comportamento, como sugere o estudo de Giffin. Mudanças têm mais de uma causa, e atribuí-las exige duas pessoas julgando em separado. Organizações que registram bem são as que menos precisam do estudo.

**O que já seria contribuição.** A segunda proporção, a do que escapou, não apareceu medida para arquitetura corporativa em nossa busca.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Força | Base |
|---|---|---|
| O texto citado como origem da cascata pedia para fazer duas vezes | Alta | O próprio documento [@royce1970; @larman2003] |
| Planos feitos por quem executa tendem a omitir atrasos | Alta | Experimentos repetidos no mesmo artigo [@buehler1994] e estudo de caso [@ford2003a] |
| Rever quem depende é suficiente, se as ligações forem conhecidas | Provada | O teorema da aula, com a condição escrita |
| As ligações conhecidas não são todas | Média | Um sistema, 41 mil pedidos [@giffin2007] |
| Esconder retrabalho piora prazo e qualidade | Média | Depoimentos e simulação calibrada em um projeto [@ford2003b] |
| Corrigir tarde custa muito mais | Contestada | 171 projetos sem o efeito, todos disciplinados [@menzies2016] |
| Planejar voltas melhora o resultado de uma arquitetura corporativa | Baixa | Percepções; nenhuma comparação encontrada [@hauder2014; @ndoro2023] |

A última linha é a que sustenta esta aula, e é a mais fraca da tabela. O que temos é um argumento: o mecanismo aparece em outras áreas, e nada em arquitetura corporativa parece desligá-lo. Quem apresentar isto como fato comprovado vai além do que se sabe.

## Três discussões abertas
**A volta é parte do trabalho ou falha do planejamento?** Unger e Eppinger veem as duas coisas e separam pela evitabilidade [@unger2009, p. 389]. A dificuldade é que ninguém sabe, na hora, se a surpresa era evitável. Depois que ela aparece, sempre parece óbvia. Quem julga a volta depois de conhecer o resultado tende a chamar de erro o que era descoberta.

**Rascunho barato muda o número ideal de voltas?** Ferramentas de inteligência artificial geram desenhos, modelos e textos em minutos. Uma revisão de 2025, com 33 estudos sobre arquitetura em ambientes ágeis, relata apoio à geração de ideias e à criação de artefatos, e relata também saídas erradas para o contexto que viram retrabalho [@kooy2025, p. 1]. Pela conta do piloto, baratear o rascunho reduz $c$. Se o que limita a volta é a mesa de quem decide, ela não anda mais depressa, e a fila cresce. Isto é inferência nossa, e dá para testar.

**Quanto congelar?** Uma das empresas do estudo de Unger usava congelamento progressivo: fixava as partes estáveis e deixava as outras em aberto [@unger2009, p. 394]. É um meio-termo entre a cascata e a volta livre. Falta saber como reconhecer, cedo, o que é estável.

::: aberto Três perguntas e um caminho para cada uma
**1. Reserva declarada muda o que as pessoas contam?** Método: sortear, entre equipes parecidas, quais planos trazem uma linha de reserva para voltas. Medir em que semana cada problema foi relatado e quando foi percebido, por entrevista posterior. Ameaça: a equipe sabe que está sendo observada. **Mudaria a aula:** se a data do relato não se mexer, o conselho da reserva visível perde a base.

**2. O piloto difícil revela mais que o representativo?** Método: em um conjunto de iniciativas encerradas, classificar às cegas a dificuldade do recorte inicial e contar as surpresas que só apareceram depois. Ameaça: equipes experientes escolhem recortes difíceis **e** têm menos surpresas.

**3. Que voltas são de circuito duplo?** Método: codificar atas de um ano, separando voltas ao meio e voltas à promessa, e perguntar às pessoas que voltas à promessa elas acharam necessárias e não propuseram. Ameaça: poucas falarão. A diferença entre as duas contagens é o próprio resultado.
:::

## O que levar daqui
O ADM não vira cascata por causa do desenho. Vira quando o plano não tem linha para a volta, quando avisar custa caro e quando ninguém escreve o que continua valendo. As três coisas se consertam com uma página, uma reserva e uma ata de cinco linhas.

Fica uma pergunta para carregar, a mesma do ensaio: **por onde passa a carta?** Quem sabe responder volta pouco, volta cedo e volta só até onde precisa. A próxima aula, [aula:prelim], cuida do que vem antes de qualquer volta: quem pode mandar voltar.
