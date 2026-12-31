# ideia
## Antes da sigla, a matriz era uma pesquisa sobre o que já acontecia
A tabela de responsabilidades costuma ser apresentada como um formulário a preencher. Ela nasceu como outra coisa. Em 1959, George Steiner e um colega de sobrenome Root contaram, em uma revista de administração da Universidade da Califórnia, como resolveram uma confusão de autoridade em um setor de planejamento de produtos. O primeiro passo foi **descobrir quem estava fazendo o quê**. Eles leram o manual de cargos e completaram a leitura com conversas pessoais, até enxergar as atividades como existiam de fato. Só depois listaram os deveres e montaram o quadro, que chamaram de *linear organization chart* [@steiner1959].

Nove anos depois, na mesma revista, Hamilton explicou para que servia a "matriz de responsabilidade". O organograma e a descrição de cargo não mostram as relações de coordenação, e a matriz ajuda a chegar a um entendimento rápido e completo sobre quem faz o quê [@hamilton1968]. Dos dois artigos lemos o resumo publicado pela revista, e não o texto inteiro.

O que se perdeu no caminho até a sigla foi o primeiro passo. Quem baixa um modelo de RACI começa pela resposta: escolhe letras e põe nomes. Os autores de 1959 começavam por uma pergunta sobre o presente. A diferença aparece no resultado. Uma tabela inventada na sala descreve o projeto que alguém gostaria de ter. Uma tabela investigada mostra onde duas pessoas já acham que a mesma decisão é delas.

::: definicao RACI de projeto, nesta aula
Uma tabela com uma linha para cada **decisão ou entrega** e uma coluna para cada **papel**, ligada a uma lista que diz **que pessoa ocupa cada papel hoje**. Em cada linha, exatamente um papel tem A, e esse papel tem uma pessoa só. A tabela vale por um período declarado e tem uma pessoa que cuida dela.
:::

A definição junta três exigências que costumam aparecer separadas: decisão na linha, papel na coluna e nome na lista ao lado. O motivo da terceira aparece adiante. A origem exata das quatro letras continua sem fonte primária conhecida, e a comparação com as outras siglas é assunto de [aula:quemdecide].

## O A não funciona sem alguém que pergunte
"Responder pelo resultado" é uma frase incompleta. Responder **a quem**? O cientista político Mark Bovens propôs uma definição que virou referência. Prestar contas é uma relação entre uma pessoa e um **fórum**. A pessoa tem a obrigação de explicar e justificar o que fez. O fórum pode fazer perguntas e julgar. E a pessoa pode sofrer consequências [@bovens2007].

Aplique a definição ao quadro da escola. Inês tem o A de "abrir matrículas no dia 10". Quem é o fórum dela? Se for a direção, quando ela será ouvida? Com que informação a direção vai julgar? O que acontece se o dia 10 passar? Se ninguém sabe responder, a letra está na tabela e a relação não existe. É por isso que muita tabela correta não muda nada: ela nomeia uma ponta e esquece a outra.

A definição também mostra por que o mercado usa a palavra de dois jeitos incompatíveis. O manual público da GitLab, empresa de software, trabalha com a figura da pessoa diretamente responsável, a DRI, e atribui a expressão à Apple. Ela tem a palavra final e deve ouvir as áreas envolvidas. Só que o manual acrescenta: ela **não deve explicações** pelas decisões, para que o projeto não paralise em debates nem passe a se esconder [@gitlabdri].

::: debate Quem decide precisa se justificar?
Para Bovens, sem explicação e pergunta não há prestação de contas [@bovens2007]. Para a GitLab, a obrigação de convencer todo mundo atrasa e empurra os projetos para a sombra [@gitlabdri].

Os dois respondem a perguntas diferentes. O manual fala de **pedir licença antes**, a cada colega. Bovens fala de **explicar depois**, a um fórum definido. Uma equipe pode dispensar a primeira e manter a segunda. O risco está em ler "não deve explicações" como dispensa das duas. O próprio manual traz limites: em mudanças que envolvem três ou mais áreas, muito dinheiro ou risco sério, outra pessoa pode ter a decisão final [@gitlabdri].
:::

Uma regra prática sai desse contraste. Ao lado de cada A, escreva **a quem** a pessoa presta contas e **em que data**. São duas informações curtas, e nenhuma das quatro letras as pede.

## Um projeto é uma organização que já nasce com data para acabar
Em uma padaria de bairro, cada pessoa aprende em anos quem cuida do quê. Um projeto junta gente que talvez nunca tenha trabalhado junta e se desfaz meses depois. Beth Bechky estudou um caso extremo, os sets de cinema. A visão comum dizia que organizações temporárias são instáveis. Ela encontrou o contrário: um sistema de papéis bem estruturado, conhecido por todo mundo do ofício antes de o filme começar, cujos detalhes são **negociados no lugar** [@bechky2006].

O que mais interessa é o modo da negociação. Os papéis eram ensinados e corrigidos em agradecimentos calorosos, broncas educadas e brincadeiras sobre a função de cada um [@bechky2006]. Ninguém consultava uma planilha para saber quem ajusta a luz.

Isso põe a tabela no lugar certo. Ela é mais necessária quando falta o que o cinema tem: profissões com fronteiras conhecidas, gente que se reencontra e trabalho que todas veem. Um projeto de software com jurídico, atendimento e um fornecedor novo não tem nenhuma das três coisas. Ali, escrever ajuda. E mesmo ali, a tabela é o começo da negociação, porque os casos que ninguém previu vão continuar sendo resolvidos em conversa.

Um estudo canadense chegou perto da mesma conclusão. Ly e colegas olharam a cooperação entre hospitais e serviços comunitários no cuidado de doença pulmonar. A definição de papéis passou por três fases: primeiro contato, familiarização e só então divisão. Em duas equipes, a dúvida sobre que papel o outro lado poderia ter interrompeu a parceria antes de ela começar [@ly2018, resultados]. A autora e os autores tratam a clareza como processo que se repete no dia a dia, e avisam que usaram dados colhidos para outro fim. Uma tabela preenchida antes da segunda fase divide um trabalho que ninguém entendeu ainda.

## Papel na coluna, pessoa na lista
Há uma briga antiga sobre o que escrever no alto das colunas. Cargos ou nomes?

**Papel** aguenta a troca de gente. Se Caio sai de férias, "quem cuida do site" continua existindo. **Nome** aguenta a noite de sexta-feira: a família ligou, e alguém precisa saber que número discar.

Melissa Valentine e Amy Edmondson descreveram com precisão a força e a fraqueza dos papéis. Em um pronto-socorro, enfermagem, residentes e chefes de plantão sabiam o que cabia a cada função. Qualquer pessoa podia ocupar o lugar de outra. Mesmo assim, antes da reforma que elas estudaram, as pessoas não sabiam com quem estavam dividindo cada paciente, não se conheciam pelo nome ou não conseguiam se encontrar [@valentine2015, p. 412]. O papel dizia **o que** fazer. Não dizia **quem, hoje, comigo**.

Por isso a definição desta aula pede os dois registros, em lugares separados:

| Registro | Exemplo | Muda quando |
|---|---|---|
| Quadro de decisões | "Adiar a abertura": A é a coordenação de matrículas | O projeto muda |
| Lista de quem ocupa | Coordenação de matrículas: Inês; substitui: Tomás | A escala muda |

Quem mistura os dois refaz o quadro a cada férias. Depois de duas ou três vezes, para de refazer.

## Por que uma pessoa só? Há três razões, e elas não valem sempre juntas
A regra do A único é repetida como dogma. Vale separar os motivos, porque cada um tem um limite próprio.

1. **Encontrar.** Quando algo dá errado, quem procura precisa de um nome. É a razão da parte curta, a do telefonema às oito da noite. Ela pede uma pessoa **localizável**, e aceita rodízio: o plantão de terça pode ser de uma e o de quarta, de outra.
2. **Dar motivo para se esforçar.** Quando o resultado é dividido por muita gente e ninguém vê o esforço de cada uma, sobra pouco motivo para cada pessoa se esforçar por inteiro. A economia tem um teorema sobre isso, demonstrado mais adiante.
3. **Desempatar.** Duas pessoas de boa-fé podem querer coisas opostas. Uma precisa ter a palavra final.

A terceira razão só pesa se houver desacordo possível. A segunda perde força quando o trabalho é visível e as pessoas se importam umas com as outras. A primeira pode ser atendida por uma equipe com um canal só. É assim que o Scrum convive com as duas formas: a ordem do backlog é de uma pessoa, e não de um comitê, enquanto **o time inteiro** responde por criar um incremento útil a cada sprint [@scrumguide2020].

A rival da regra, portanto, não é a bagunça. É a responsabilidade **coletiva com fronteira**: um grupo pequeno, com nome, que divide uma tarefa inteira. A parte sobre o que dá errado mostra um caso em que ela funcionou muito bem.

## Responsabilidade tem dois tempos, e a tabela mistura os dois
"Inês é responsável pela abertura" pode ser dito em janeiro e em março. Em janeiro, olha para a frente: Inês deve cuidar para que aconteça. Em março, olha para trás: Inês deve explicar o que aconteceu. A primeira é uma **tarefa**; a segunda, uma **conta a prestar**.

Os dois tempos costumam estar juntos, e as brigas começam quando se separam. Quem entrou em fevereiro recebe a conta de um prazo escolhido em janeiro. Quem escolheu o prazo já está em outro projeto. A tabela mostra o nome novo no A e não guarda o antigo. Uma saída barata é a data ao lado do nome: *Inês, desde 3 de fevereiro*. Com ela, a pergunta "quem decidiu isto?" volta a ter resposta, e o registro da decisão, em [aula:adr], guarda o motivo.

A distinção é desta aula, feita para o uso. Filosofia e direito têm versões mais finas, e nenhuma cabe em uma letra.

## O que a tabela não é
| Vizinho | O que responde | Onde está |
|---|---|---|
| Descrição de cargo | O que se espera da pessoa em geral | No contrato e no plano de carreira |
| Cronograma | Quando cada trabalho acontece | [aula:critico] |
| Comparação entre siglas | Que esquema serve a que tipo de decisão | [aula:quemdecide] |
| Divisão entre produto, projeto e técnica | Que decisões pertencem a cada função | [aula:papeis] |
| Permissão de sistema | O que a pessoa **consegue** fazer no computador | No controle de acesso |
| Registro da decisão | O que foi decidido e por quê | [aula:adr] |

A linha da permissão esconde uma falha frequente. A tabela diz que só Tomás decide apagar documentos, e o sistema deixa quatro pessoas apagarem. Quando os dois discordam, o sistema ganha. Quem monta um RACI sobre dados pessoais deve comparar a coluna do A com a lista de acessos, no mesmo dia.

# imagine
## O grito acerta no tempo e esconde quem desenhou a quadra
**Onde acerta.** "Minha!" é dito **antes** de a bola cair, em voz alta e por uma pessoa. As três coisas importam. Dito depois, vira desculpa. Dito baixo, duas pessoas se chocam. Dito por duas, a bola cai do mesmo jeito.

O laboratório tem um resultado parecido. Linda Babcock e colegas puseram grupos diante de uma tarefa que todo mundo queria ver feita e que ninguém queria fazer. Em uma das versões, alguém de fora podia pedir a uma pessoa do grupo que assumisse. Quem foi chamado assumiu em 65,5% das vezes. Quem não foi, em 14% [@babcock2017, p. 733]. Quem pedia escolhia a quem pedir, e por isso a diferença não mede com pureza o efeito do pedido. O tamanho dela, ainda assim, impressiona: apontar para alguém muda quem se mexe.

**Onde engana.** No vôlei, todas veem a mesma bola. Em um projeto, a bola que cai costuma ser invisível para as duas pessoas ao mesmo tempo. Aline acha que Caio avisou as famílias. Caio acha que Aline avisou. Nenhuma das duas sabe que há uma bola no ar, e nenhuma grita. A tabela tem de ser lida **antes**, justamente porque não haverá um momento em que todo mundo olhe para cima.

**O que esconde.** O grito resolve aquela bola. A **formação** decide quantas bolas caem entre duas pessoas, e ela foi desenhada por alguém que não está na quadra. Se a mesma falha se repete entre a secretaria e a informática, trocar quem grita não resolve. Falta alguém que responda pela formação, e essa pessoa quase nunca aparece no quadro.

# preveja
## Zero A e dois A nascem de motivos opostos
A parte curta tratou os dois erros como faltas de atenção. Muitas vezes são escolhas. Lisa Kwan estudou o assunto em sua tese de doutorado em Harvard. Ela ouviu 77 executivas e executivos sobre 117 episódios de conflito entre grupos que deveriam colaborar, em 53 organizações [@kwan2017, p. 95-96]. As pessoas se inscreveram em cursos de formação de executivos e contaram o episódio pelo seu lado. É um retrato rico de como as brigas acontecem, e não uma medida de quão comuns elas são.

A explicação dela usa a ideia de **território**: uma área de trabalho que um grupo sente como sua. O território sustenta três coisas de que o grupo precisa para se sentir seguro na organização, que são legitimidade, controle e identidade [@kwan2017, p. 46]. Quando um projeto novo mexe nas fronteiras, os grupos se protegem.

O achado mais original é o movimento contrário. Há disputas para **não** ser dono, que a autora chama de batata quente. Ser responsável por uma área dá trabalho e expõe a consequências. Um grupo que já se sente seguro, ou que tem outra área melhor para ocupar, tenta empurrar a tarefa para o vizinho [@kwan2017, p. 74].

```svg alt="Quadro com duas linhas. Linha com dois A: o assunto dá prestígio, dois grupos querem, a pergunta é o que cada um perde. Linha sem A: o assunto dá trabalho e risco, ninguém quer, a pergunta é o que faria alguém aceitar" legenda="Compare as duas faixas. A contagem de letras acha os dois erros do mesmo jeito. A conversa que conserta cada um é diferente."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="12" y="12" width="376" height="146" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><circle cx="52" cy="62" r="19" fill="#facc15"/><circle cx="84" cy="62" r="19" fill="#facc15"/><text x="52" y="68" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">A</text><text x="84" y="68" font-size="18" fill="#14181d" text-anchor="middle" font-weight="700">A</text><path d="M22 100H50M42 94l9 6l-9 6M114 100H86M94 94l-9 6l9 6" fill="none" stroke="#facc15" stroke-width="2.5"/><text x="134" y="44" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">Dois A: território</text><text x="134" y="70" font-size="15" fill="#e6edf3" text-anchor="start">O assunto traz prestígio.</text><text x="134" y="92" font-size="15" fill="#e6edf3" text-anchor="start">Dois grupos querem.</text><text x="134" y="122" font-size="15" fill="#a9b7c6" text-anchor="start">Pergunte: o que cada um</text><text x="134" y="143" font-size="15" fill="#a9b7c6" text-anchor="start">perde se ficar sem ele?</text><rect x="12" y="174" width="376" height="146" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><circle cx="68" cy="224" r="20" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 5"/><text x="68" y="230" font-size="18" fill="#fb8b8b" text-anchor="middle" font-weight="700">?</text><path d="M50 262H22M30 256l-9 6l9 6M86 262H114M106 256l9 6l-9 6" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="134" y="206" font-size="17" fill="#fb8b8b" text-anchor="start" font-weight="700">Nenhum A: batata quente</text><text x="134" y="232" font-size="15" fill="#e6edf3" text-anchor="start">O assunto traz trabalho.</text><text x="134" y="254" font-size="15" fill="#e6edf3" text-anchor="start">Ninguém quer.</text><text x="134" y="284" font-size="15" fill="#a9b7c6" text-anchor="start">Pergunte: o que faria</text><text x="134" y="305" font-size="15" fill="#a9b7c6" text-anchor="start">alguém aceitar?</text></svg>
```

Isso muda a previsão e muda a conversa. Diante de dois A, a pergunta útil é: *o que cada grupo perde se o A ficar com o outro?* Talvez perca um aviso, uma verba ou o reconhecimento, e dá para oferecer isso sem dividir a decisão. Diante de nenhum A, a pergunta é: *o que faria alguém aceitar?* Às vezes a resposta é tempo. Às vezes é uma garantia de que um erro honesto não será punido.

No quadro da escola, o formulário tem dois A porque é a parte visível do projeto. O aviso às famílias não tem nenhum porque é a parte que gera reclamação. Essa leitura é da aula, e o caso é fictício. Vale conferir se o padrão se repete nos seus quadros.

## Quem está dentro acha que todo mundo sabe
A segunda previsão errada é a do consenso. Em uma reunião, alguém pergunta "todo mundo sabe quem decide isto?", e as cabeças concordam. Cada pessoa está certa de que sabe. Ninguém descobriu que as respostas são diferentes.

O caso mais bem documentado que encontramos é o do HealthCare.gov, o site em que os Estados Unidos passaram a vender planos de saúde em 2013. O órgão de auditoria do ministério entrevistou 86 pessoas. À pergunta "quem liderava o projeto?", várias deram o nome de **cargos que estavam vagos**. À pergunta sobre que divisão o liderava, as respostas apontaram **quatro divisões diferentes** [@oig2016, p. i, 10]. O caso volta inteiro mais adiante. Os documentos do projeto já traziam sinais: as divisões entendiam de modos diferentes o que era responsabilidade comum [@oig2016, p. 8]. Os sinais estavam espalhados, e o projeto seguiu. Por agora, guarde o método. A mesma pergunta, feita a pessoas diferentes, em separado, transformou sinais espalhados em uma lista curta e difícil de ignorar.

## Quando se pede um voluntário, dá para prever quem vai se oferecer
Diante de uma linha sem dono, o costume é perguntar "quem pode pegar?". Parece justo. O experimento de Babcock e colegas mostra um padrão. Em grupos mistos, as mulheres se ofereceram cerca de 48% mais vezes do que os homens para a tarefa que ninguém queria [@babcock2017, p. 722]. Quando os grupos eram formados por pessoas do mesmo sexo, a diferença sumiu [@babcock2017, p. 717].

O segundo resultado derruba a explicação de que mulheres "gostam mais de ajudar". O que muda é a expectativa: em um grupo misto, todo mundo aposta que uma mulher vai se oferecer. Quem distribui também aposta nisso. Uma mulher tinha 39% de chance de receber o pedido, e um homem, 27% [@babcock2017, p. 733]. As participantes e os participantes eram estudantes de uma universidade americana, em um jogo com pouco dinheiro. O tamanho do efeito na sua equipe é desconhecido. O mecanismo é plausível em qualquer lugar.

As autoras tiram uma recomendação que serve a quem preenche tabelas: para tarefas que ajudam a organização e não ajudam a carreira, **rodízio ou sorteio** em vez de voluntariado [@babcock2017, p. 744].

## A tabela pronta parece trabalho feito
A última previsão é sobre o efeito. Quem termina um RACI sente alívio e prevê que a confusão acabou. A pesquisa sobre intervenções curtas para esclarecer papéis pede modéstia. Uma revisão sistemática reuniu 19 estudos, com 6.338 participantes, sobre intervenções de menos de meio dia em equipes de saúde. O balanço foi de resultados promissores, com a ressalva de que muitos estudos eram frágeis: cada um cumpria entre dois e seis dos oito critérios de qualidade [@kilpatrick2020, resumo]. O que apareceu ligado à manutenção da melhora foi a **repetição**: sessões curtas ao longo de semanas e encontros mensais.

Nenhum desses estudos testou uma tabela RACI. O paralelo é da aula: o que se conhece sobre esclarecer papéis aponta para conversa repetida, e a tabela preenchida uma vez é o oposto disso.

# rodar
## Primeiro as respostas em separado, depois o quadro
A oficina a seguir cabe em duas horas para um projeto com até quinze decisões. Os tempos são sugestão da aula. A ideia de começar pelo que já acontece vem de Steiner e Root [@steiner1959]; a de colher as respostas em separado é a lição do HealthCare.gov [@oig2016, p. 10].

1. **Liste decisões, e não tarefas (20 min, uma pessoa).** Percorra o projeto do início ao fim e anote cada ponto em que alguém pode dizer sim, não ou agora não. "Configurar o servidor" é tarefa. "Aceitar que o servidor está pronto para receber famílias" é decisão.
2. **Corte (10 min).** Ficam as decisões que envolvem mais de uma pessoa, que custam caro para desfazer ou que já causaram discussão. O resto se resolve conversando.
3. **Pergunte em separado (10 min, por mensagem).** Mande a lista a cada pessoa envolvida e peça um nome por linha: *quem decide isto hoje?* Aceite "não sei" e "ninguém".
4. **Compare antes de reunir (10 min).** Ordene da linha com mais desacordo para a linha com menos. A próxima seção mostra como.
5. **Reúna só para o desacordo (45 min).** Comece pela pior linha. As linhas em que todo mundo respondeu igual não precisam de reunião.
6. **Teste com um caso passado (15 min).** Escolha um problema que já aconteceu e siga o quadro: quem teria decidido, em quanto tempo, com que informação?
7. **Pergunte a quem recebeu um A se aceita (10 min).** Com três coisas na mesa: tempo, poder e a quem ela presta contas.

O passo 5 traz a economia. Uma reunião que relê quinze linhas gasta a atenção com as onze em que ninguém discorda.

## O desacordo tem tamanho, e dá para ordenar por ele
Quatro pessoas da escola responderam em separado à pergunta "quem decide isto hoje?". Os dados são inventados. O índice é o mais simples possível: entre todos os pares de pessoas, em que fração as duas deram o mesmo nome.

| Decisão | As quatro respostas | Pares iguais | Acordo |
|---|---|---|---|
| Escrever às famílias | Aline, Caio, Inês, Tomás | 0 de 6 | 0% |
| Adiar se der erro | Inês, Caio, Tomás, Inês | 1 de 6 | 17% |
| Mudar o formulário | Caio, Caio, Aline, Aline | 2 de 6 | 33% |
| Apagar documentos | Tomás, Tomás, ninguém, Tomás | 3 de 6 | 50% |
| Abrir no dia 10 | Inês, Inês, Inês, Inês | 6 de 6 | 100% |

Com quatro pessoas há seis pares: a primeira com as outras três, a segunda com as duas seguintes e a terceira com a última, $3 + 2 + 1 = 6$. No formulário, só dois pares coincidem: os dois Caio e as duas Aline. São 2 de 6, ou 33%. A tabela já está na ordem da conversa, do menor acordo para o maior.

Leia de cima para baixo. "Escrever às famílias" tem acordo zero: quatro pessoas, quatro nomes. É a linha que na parte curta aparecia sem A. "Apagar documentos" mostra outra coisa, porque três dizem Tomás e uma diz que ninguém decide. Quem respondeu "ninguém" pode estar desinformada, ou pode ser a única que já tentou apagar e não conseguiu uma resposta. Vale ouvi-la antes de contar votos.

O índice tem dois limites. Com quatro pessoas há seis pares, e uma resposta diferente muda muito o número. E acordo não é acerto: todas podem concordar com um nome que já saiu da escola. Use para escolher a ordem da conversa.

## Existe um limite de A por pessoa, e ele pode tornar o quadro impossível
A parte curta avisou que uma pessoa com quase todos os A virou fila. Dá para dizer mais: é possível saber, **antes** de discutir nomes, se um quadro com limite por pessoa pode existir.

Para cada decisão, liste quem **poderia** ter o A, por conhecimento, cargo ou lei. Chame essa lista de $N(d)$. Fixe um limite $L$ de letras A por pessoa. Para um grupo $S$ de decisões, chame de $N(S)$ o conjunto de todas as pessoas que poderiam ficar com alguma delas.

::: teorema Quando o quadro cabe
Existe uma distribuição com exatamente um A por decisão e no máximo $L$ por pessoa se, e somente se, para todo grupo $S$ de decisões,
$$ |S| \le L \cdot |N(S)| $$
:::

::: demonstracao
**Se a distribuição existe, a condição vale.** Tome um grupo $S$. Cada decisão de $S$ tem seu A em alguém de $N(S)$. Cada pessoa de $N(S)$ tem no máximo $L$. Logo $S$ tem no máximo $L \cdot |N(S)|$ decisões.

**Se a condição vale, a distribuição existe.** Imagine $L$ crachás para cada pessoa, numerados de 1 a $L$. Uma decisão $d$ aceita qualquer crachá de alguém de $N(d)$. O grupo $S$ aceita, ao todo, $L \cdot |N(S)|$ crachás, e isso é pelo menos $|S|$ por hipótese. O teorema do casamento, de Hall, diz que, nessa situação, dá para escolher um crachá diferente para cada decisão [@schrijver, exercício 3.5, p. 43]. Cada decisão fica com um crachá, e portanto com uma pessoa. Como cada pessoa tem $L$ crachás, ninguém recebe mais de $L$ decisões.
:::

O valor do teorema está na metade negativa. Quando o quadro não cabe, existe um **grupo de decisões que prova isso**, e dá para encontrá-lo no papel.

| Decisão | Quem poderia ter o A |
|---|---|
| Abrir no dia 10 | Inês |
| Adiar se der erro | Inês |
| Aceitar o site | Inês |
| Escrever às famílias | Aline ou Inês |
| Guardar documentos | Tomás ou Inês |
| Mudar o formulário | Aline ou Caio |
| Tirar uma pergunta | Aline |
| Contratar suporte | Tomás |

No papel, comece pelas decisões com um nome só e conte quantas caem na mesma pessoa.

| Limite de A por pessoa | Cabe? | O grupo que prova |
|---|---|---|
| 1 | Não | Abrir no dia 10 e adiar: duas decisões, só Inês |
| 2 | Não | Abrir no dia 10, adiar e aceitar o site: três decisões, só Inês |
| 3 | Sim | Nenhum grupo aperta |

Para mostrar que cabe com três, uma distribuição é prova suficiente: Inês fica com as três dela, Aline com as famílias e a pergunta, Tomás com os documentos e o suporte, e Caio com o formulário.

```svg alt="Oito decisões ligadas às pessoas que poderiam responder por elas. Três delas, abrir dia 10, adiar e aceitar o site, só têm linha para Inês" legenda="Siga as linhas da esquerda para a direita. As três decisões em vermelho só chegam a uma pessoa. Com limite de duas por pessoa, uma sobra, qualquer que seja a divisão das outras."
<svg viewBox="0 0 400 340" font-family="system-ui"><rect width="400" height="340" fill="#0f1419"/><path d="M190 34L300 70" stroke="#fb8b8b" stroke-width="3"/><rect x="8" y="19" width="182" height="30" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="18" y="39" font-size="15" fill="#e6edf3" text-anchor="start">abrir dia 10</text><path d="M190 73L300 70" stroke="#fb8b8b" stroke-width="3"/><rect x="8" y="58" width="182" height="30" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="18" y="78" font-size="15" fill="#e6edf3" text-anchor="start">adiar se der erro</text><path d="M190 112L300 70" stroke="#fb8b8b" stroke-width="3"/><rect x="8" y="97" width="182" height="30" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="18" y="117" font-size="15" fill="#e6edf3" text-anchor="start">aceitar o site</text><path d="M190 151L300 70" stroke="#64748b" stroke-width="1.8"/><path d="M190 151L300 190" stroke="#64748b" stroke-width="1.8"/><rect x="8" y="136" width="182" height="30" rx="7" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><text x="18" y="156" font-size="15" fill="#e6edf3" text-anchor="start">escrever às famílias</text><path d="M190 190L300 130" stroke="#64748b" stroke-width="1.8"/><path d="M190 190L300 190" stroke="#64748b" stroke-width="1.8"/><rect x="8" y="175" width="182" height="30" rx="7" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><text x="18" y="195" font-size="15" fill="#e6edf3" text-anchor="start">mudar o formulário</text><path d="M190 229L300 70" stroke="#64748b" stroke-width="1.8"/><path d="M190 229L300 260" stroke="#64748b" stroke-width="1.8"/><rect x="8" y="214" width="182" height="30" rx="7" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><text x="18" y="234" font-size="15" fill="#e6edf3" text-anchor="start">guardar documentos</text><path d="M190 268L300 260" stroke="#64748b" stroke-width="1.8"/><rect x="8" y="253" width="182" height="30" rx="7" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><text x="18" y="273" font-size="15" fill="#e6edf3" text-anchor="start">contratar suporte</text><path d="M190 307L300 190" stroke="#64748b" stroke-width="1.8"/><rect x="8" y="292" width="182" height="30" rx="7" fill="#17202c" stroke="#64748b" stroke-width="1.5"/><text x="18" y="312" font-size="15" fill="#e6edf3" text-anchor="start">tirar uma pergunta</text><rect x="300" y="52" width="88" height="36" rx="18" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="344" y="76" font-size="16" fill="#fb8b8b" text-anchor="middle" font-weight="700">Inês</text><rect x="300" y="112" width="88" height="36" rx="18" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="344" y="136" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">Caio</text><rect x="300" y="172" width="88" height="36" rx="18" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="344" y="196" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">Aline</text><rect x="300" y="242" width="88" height="36" rx="18" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="344" y="266" font-size="16" fill="#34d399" text-anchor="middle" font-weight="700">Tomás</text><text x="344" y="300" font-size="15" fill="#a9b7c6" text-anchor="middle">quem</text><text x="344" y="320" font-size="15" fill="#a9b7c6" text-anchor="middle">poderia</text></svg>
```

Com limite de duas, o quadro não cabe, e a culpa não é de quem o preencheu. "Abrir no dia 10", "adiar se der erro" e "aceitar o site" só podem ficar com Inês. Reorganizar as outras cinco linhas não ajuda em nada. As saídas são três: aceitar que Inês tenha três letras e tirar outra coisa da agenda dela, preparar mais alguém para "aceitar o site", ou juntar duas das decisões em uma.

A legislação brasileira de contratos públicos conhece esse problema pelo lado prático. A norma manda que, ao designar quem vai cuidar de um contrato, sejam consideradas **a complexidade, a quantidade de contratos por agente e a capacidade** para o trabalho [@decreto11246, art. 8º, § 2º]. É o $L$ do teorema em linguagem de lei.

::: limite O que a conta não vê
Ela trata todas as decisões como iguais. Um A sobre abrir as matrículas pesa mais do que um A sobre a cor do cartaz. Também supõe que a lista de quem **poderia** é um fato, quando ela costuma ser um hábito. Antes de concluir que só Inês pode aceitar o site, pergunte por quê.
:::

## O C também pode sair de evidência, e não de cortesia
Quem precisa ser ouvido? A resposta comum é política: entra quem reclamaria se ficasse de fora. A pesquisa em engenharia de software oferece outra, tirada do trabalho real.

Marcelo Cataldo e James Herbsleb partem de duas tabelas. Uma diz que pessoa mexe em que arquivo, $T_A$. A outra diz que arquivos costumam **mudar juntos**, $T_D$. Multiplicando as duas, e depois pela primeira transposta, sai uma tabela de pessoa por pessoa, com o quanto o trabalho de uma depende do trabalho da outra [@cataldo2013, p. 347]:

$$ C_R = T_A \, T_D \, T_A^{\top} $$

Compare $C_R$ com quem conversa de fato. A **congruência** é a parte das necessidades de coordenação que têm alguma conversa correspondente [@cataldo2013, p. 347].

Em dois projetos grandes, de duas empresas, congruência maior veio junto com pedidos de mudança resolvidos em menos tempo e com menos falhas. O efeito de cada medida isolada sobre o tempo foi pequeno; somadas, as quatro medidas de um dos projetos ficaram em segundo lugar entre os fatores, atrás da experiência [@cataldo2013, p. 352]. São dados de observação, sem sorteio, e os autores avisam que as medidas dependem de como a equipe usa as ferramentas [@cataldo2013, p. 357].

Aplique a conta à escola, com dados inventados: quem mexe no formulário, no aviso, no cadastro e no contrato, e o que muda junto.

| Pessoa | Mexe em |
|---|---|
| Inês | Aviso e contrato |
| Caio | Formulário e cadastro |
| Aline | Aviso |
| Tomás | Cadastro e contrato |

Três pares de itens costumam mudar juntos: formulário com aviso, formulário com cadastro, e cadastro com contrato. Cada item também conta como par dele mesmo, porque duas pessoas podem mexer na mesma coisa.

O peso entre duas pessoas é o número de pares ligados, com um item de cada lado. Para Caio e Tomás há quatro combinações. Formulário com cadastro: liga. Formulário com contrato: não. Cadastro com cadastro: liga. Cadastro com contrato: liga. Peso 3.

| Par | Peso | Conversam? |
|---|---|---|
| Caio e Tomás | 3 | **Não** |
| Inês e Caio | 2 | Sim |
| Inês e Tomás | 2 | Sim |
| Inês e Aline | 1 | **Não** |
| Caio e Aline | 1 | **Não** |
| Aline e Tomás | 0 | Não precisam, por esta conta |

Cinco pares precisam conversar, e dois conversam. A congruência é de 2 em 5, ou 40%.

A maior dependência do projeto está entre Caio e Tomás, e os dois não conversam. No quadro da escola, Tomás responde pela guarda dos documentos e Caio executa. Se o quadro der a Tomás apenas um I nas mudanças de formulário, ele saberá depois que o cadastro passou a pedir um documento novo. A conta sugere um C.

Leia o resultado como lista de perguntas. Ela mostra pares que deveriam se falar e não se falam. Não mostra quem tem direito de ser ouvido por outro motivo: as famílias não mexem em arquivo nenhum, e não aparecem na conta.

## Três números para acompanhar o quadro
Contar letras não prova que um quadro é bom. Ajuda a ver quando ele adoeceu.

| Conta | Como fazer | O que perguntar |
|---|---|---|
| Letras por linha | Quantas pessoas têm C ou A em cada decisão | Se passar de quatro ou cinco: que informação cada C traz? |
| A por pessoa | Quantos A cada pessoa carrega, somando **todos** os projetos | Ela tem tempo para dizer não? |
| Idade | Dias desde a última mudança no quadro ou na lista | Alguém entrou ou saiu desde então? |

O segundo número costuma ser o mais revelador, porque cada projeto preenche o próprio quadro sem ver os outros. Uma pessoa com dois A em cada um de cinco projetos tem dez, e nenhuma das cinco tabelas mostra isso. Os limites da primeira linha são palpite da aula, sem estudo por trás. Escolha os seus e observe.

# linhas
## Dividir o resultado por igual tira o motivo de cada um
O segundo motivo do A único veio da economia. Bengt Holmström mostrou, em 1982, um limite do trabalho em equipe quando só se vê o resultado conjunto [@holmstrom1982]. A versão abaixo segue as notas de aula de K. C. Border, que refaz a demonstração em detalhe [@border2004, p. 1-4].

Há $n \ge 2$ pessoas. A pessoa $i$ escolhe quanto se esforçar, $a_i \ge 0$, e isso lhe custa $v_i(a_i)$. O esforço de todas produz um resultado $x(a_1, \dots, a_n)$, que cresce com cada esforço. Ninguém vê o esforço alheio; todas veem $x$. Uma **regra de divisão** diz quanto cada uma recebe, $s_i(x)$, e reparte exatamente o que foi produzido: $\sum_i s_i(x) = x$.

O melhor para o grupo é o esforço $a^*$ que maximiza $x(a) - \sum_i v_i(a_i)$.

::: teorema Nenhuma divisão exata produz o melhor esforço
Suponha que as funções sejam deriváveis, que $x$ cresça estritamente com cada esforço e que $a^*$ tenha todos os esforços positivos. Então $a^*$ não é um equilíbrio: sob qualquer regra de divisão exata e derivável, pelo menos uma pessoa ganha ao se esforçar de outro modo.
:::

::: demonstracao
No melhor ponto do grupo, a derivada em relação a cada esforço é zero. Logo, para toda pessoa $i$,
$$ \frac{\partial x}{\partial a_i}(a^*) = v_i'(a_i^*) $$

Suponha que $a^*$ também seja um equilíbrio. A pessoa $i$ maximiza $s_i(x(a)) - v_i(a_i)$ sozinha, e então
$$ s_i'(x^*)\,\frac{\partial x}{\partial a_i}(a^*) = v_i'(a_i^*) $$

Os lados direitos são iguais e a derivada de $x$ é positiva. Portanto $s_i'(x^*) = 1$ para **cada** pessoa, e a soma dessas derivadas é $n$.

Mas a divisão é exata: $\sum_i s_i(x) = x$ para todo $x$. Derivando, a soma das derivadas é 1. Então $n = 1$, o que contradiz $n \ge 2$.
:::

A demonstração supõe regras deriváveis. Border mostra que a conclusão vale mesmo sem isso, com um argumento que compara a queda do resultado com o que seria preciso tirar de cada pessoa para desanimá-la de se poupar [@border2004, p. 4].

A intuição cabe em uma frase. Para que cada pessoa sinta o peso inteiro do próprio esforço, cada uma teria de receber o resultado inteiro, e só existe um resultado para dividir.

::: exemplo O tamanho da perda
Suponha que o resultado seja a soma dos esforços, que o custo seja $a_i^2/2$ e que a divisão seja igual. O melhor é cada pessoa se esforçar 1. Recebendo $1/n$ do que produz, cada uma escolhe $1/n$. O ganho total cai para a fração $(2n-1)/n^2$ do máximo: 75% com duas pessoas, 44% com quatro, 23% com oito.
:::

O que isso diz sobre a letra A? Holmström não falava de tabelas de papéis. A leitura da aula é a seguinte. Quando uma entrega é "de todo mundo", cada pessoa carrega uma fração da consequência. Pôr um A em alguém que responde pelo resultado **inteiro** muda a conta dessa pessoa. E não muda a das outras. Por isso o A precisa poder ver, cobrar e ajudar quem tem o R; sem isso, a letra concentra a culpa e deixa o esforço como estava.

::: limite Onde o modelo deixa de valer
Ele supõe que ninguém vê o esforço das outras, que cada pessoa só pensa em si e que o jogo acontece uma vez. Em um time que trabalha junto, com o trabalho à vista e a semana seguinte pela frente, as três hipóteses falham em alguma medida. O teorema explica por que a responsabilidade difusa **pode** falhar. Não prova que falhará.
:::

## Um decreto brasileiro é um RACI escrito com cuidado
Quando um órgão federal contrata uma empresa, alguém precisa acompanhar o contrato. O Decreto 11.246, de 2022, com redação alterada em junho de 2026, reparte esse trabalho. Ele vale para a administração pública federal, e não para uma empresa privada. A leitura interessa porque o texto enfrenta quase tudo o que uma tabela de projeto deixa em branco. Os artigos foram lidos em 26 de dezembro de 2026.

| Pergunta que o RACI não faz | O que o decreto responde |
|---|---|
| A pessoa sabe que tem a letra? | Ela é avisada formalmente da indicação e das atribuições **antes** da designação [@decreto11246, art. 8º, § 1º] |
| Ela tem condição de cumprir? | Contam o cargo, a complexidade, a quantidade de contratos e a capacidade [@decreto11246, art. 8º, § 2º] |
| Pode ser um setor? | Só como exceção, com motivo; e então **a pessoa titular do setor** responde [@decreto11246, art. 8º, §§ 4º e 5º] |
| E se a cadeira ficar vazia? | As atribuições caem sobre **quem deveria ter designado**, salvo norma interna diferente [@decreto11246, art. 8º, § 6º] |
| E nas férias? | Cada função é descrita junto com a de quem substitui [@decreto11246, arts. 21 a 24] |
| E se a pessoa não souber fazer? | Ela comunica a limitação; a chefia oferece formação ou escolhe outra [@decreto11246, art. 11, §§ 1º e 2º] |
| Quem faz pode conferir? | Uma mesma pessoa não acumula funções mais expostas a risco, com ajuste pelo caso concreto [@decreto11246, art. 12] |

Três dessas regras merecem ser copiadas para qualquer projeto.

**A vaga sobe.** A quarta linha é a mais engenhosa. Se ninguém foi designado, a tarefa pertence a quem devia ter designado. A regra dá a essa pessoa um bom motivo para não deixar a linha vazia. No quadro da escola, ela caberia em uma frase no rodapé: *linha sem nome é da direção, até que ela escreva um*.

**O comitê tem rosto.** A terceira linha resolve o caso da parte curta em que o A era do comitê. O decreto admite o coletivo e, na mesma frase, diz que pessoa responde por ele.

**Conferir tem dois tempos.** O recebimento **provisório** cabe a quem fiscaliza; o **definitivo**, a quem gere o contrato ou a uma comissão [@decreto11246, art. 25]. Quem acompanha o dia a dia diz "chegou e parece certo". Outra pessoa diz "aceito". Em um projeto, são duas linhas do quadro, e costumam ser escritas como uma.

Há uma regra que **não** convém copiar. O encargo não pode ser recusado pelo agente público [@decreto11246, art. 11]. No serviço público, isso evita que contratos fiquem sem ninguém. Em um projeto comum, a possibilidade de dizer não é a sua melhor fonte de informação sobre o quadro. Quem recusa costuma saber algo.

## No direito, responder junto é exceção, e precisa estar escrito
Existe um campo em que dois A na mesma linha são legítimos e têm nome: **solidariedade**. A lei civil brasileira a descreve como a situação em que há mais de uma pessoa devedora da mesma obrigação, e cada uma está obrigada à dívida **toda** [@codigocivil, art. 264]. Quem sofreu o dano pode cobrar tudo de uma só. Depois, quem pagou cobra das outras a parte de cada uma [@codigocivil, art. 283].

O artigo seguinte é o que interessa a quem monta quadros. A solidariedade **não se presume**: vem da lei ou da vontade das partes [@codigocivil, art. 265]. O direito, portanto, faz com dois A o que esta aula recomenda. Admite, desde que alguém tenha escrito, e com uma consequência definida: cada uma responde por tudo, e não pela metade.

A lei de proteção de dados usa a mesma ideia. Ela chama de **controladora** a parte que toma as decisões sobre os dados e de **operadora** a que trata os dados em nome dela [@lgpd2018, art. 5º, VI e VII]. É um par muito próximo de A e R. A operadora responde junto, por inteiro, quando descumpre a lei ou não segue as instruções lícitas da controladora [@lgpd2018, art. 42, § 1º, I].

No caso da escola, isso muda a leitura de uma linha. Se uma empresa hospeda os documentos das crianças, ela tem um R no quadro. O quadro interno não muda o que ela deve por lei, nem o que a escola deve às famílias. **RACI organiza a casa; não distribui responsabilidade jurídica.** Quem precisar da segunda procura uma advogada e lê o contrato.

## O quadro da escola, preenchido até o fim
Este é o modelo completo, com dados inventados. Repare que ele tem colunas que o RACI de quatro letras não tem.

| Decisão | Papel com A | R | C, e o que sabe | I, e por onde | Presta contas a | Se der errado |
|---|---|---|---|---|---|---|
| Abrir no dia 10 | Coordenação | Site | Secretaria: filas do ano passado | Famílias, por mensagem | Direção, dia 11 | Vale o prazo reserva, dia 17 |
| Adiar se der erro | Coordenação | Site | Ninguém: não há tempo | Direção, por telefone | Direção, no mesmo dia | Na dúvida, adia |
| Mudar uma pergunta do formulário | Secretaria | Site | Documentos: o que se pode pedir | Coordenação, no quadro | Coordenação, às sextas | A pergunta antiga volta |
| Escrever às famílias | Secretaria | Secretaria | Duas famílias que leem o rascunho | Todas as turmas | Coordenação, dia 9 | Cartaz na porta e telefone |
| Guardar e apagar documentos | Documentos | Site | Jurídico: prazo de guarda | Direção, por escrito | Direção, todo mês | Nada é apagado sem esta linha |

E a lista que muda sem mexer no quadro:

| Papel | Pessoa | Substitui |
|---|---|---|
| Coordenação | Inês | Tomás |
| Secretaria | Aline | Inês |
| Site | Caio | Empresa contratada, pelo telefone de plantão |
| Documentos | Tomás | Direção |

Cinco escolhas do modelo pedem explicação.

- **"Ninguém: não há tempo."** Escrever que não há consulta é diferente de esquecer. A pessoa que ficou de fora sabe que foi de propósito e pode reclamar antes.
- **O C vem com o que a pessoa sabe.** Se a célula ficar só com o nome, ninguém percebe quando a consulta virou cortesia.
- **O I tem um canal.** "Informado" sem canal costuma querer dizer que alguém achou que outra pessoa avisaria.
- **"Na dúvida, adia."** É a regra para a noite em que faltam dez minutos e ninguém atende.
- **A substituta de Aline é Inês, que já tem dois A.** Se as duas faltarem na mesma semana, o quadro quebra. Uma lista de substituições precisa ser lida junto com a contagem de letras.

A linha dos documentos envolve dados pessoais de crianças. O prazo de guarda e o que se pode pedir são perguntas para a pessoa encarregada de proteção de dados ou para uma advogada, e o quadro só diz quem as faz.

## "Posso olhar" não é um A
Na sexta-feira, alguém pergunta quem cuida das famílias que não conseguem usar o site. Tomás diz: "posso olhar". Na segunda, o quadro circula com o nome dele em duas linhas novas. Uma delas tem um A.

Tomás escreve a Inês: "eu ia contar quantas são, e não responder por isso". Caio, que preencheu o quadro, fica sem jeito. Ele ouviu um sim e quis ajudar: linha vazia assusta a direção.

As duas leituras são honestas. Tomás ofereceu uma hora. Caio precisava de um nome. Inês tem de entregar o quadro na quarta. E a linha é séria: quem não consegue usar o site pode perder a vaga.

| Saída | O que ganha | O que custa |
|---|---|---|
| Deixar Tomás no A e "ajustar depois" | O quadro sai completo | O primeiro nome fica, e ele aprende a não se oferecer mais |
| Apagar o nome e deixar a célula em branco | Ninguém responde pelo que não aceitou | O branco parece esquecimento, e todos supõem que é de alguém |
| Escrever o vazio, com prazo e com quem vai preenchê-lo | O quadro diz a verdade | A direção vê uma falta, e Inês precisa explicá-la |

Inês escolheu a terceira. Na prática da autora, são dois passos, nesta ordem.

**Primeiro, o que cada pessoa disse.** Antes de dividir o trabalho, uma lista de conferência, com a frase e a data. Ela não divide nada.

| Quem | O que disse, e quando | O que isto parece ser |
|---|---|---|
| Tomás | "Posso olhar quantas famílias são", sexta | Um levantamento, uma vez |
| Aline | "O texto às famílias é comigo", sexta | Um compromisso |
| Caio | "Se ninguém pegar, eu vejo", quinta | Uma oferta com condição |

A lista vai às três pessoas com uma pergunta: "entendi certo?". Tomás corrige: "conto até terça e digo o que achei. Quem decide o que fazer é outra pessoa". Só depois disso alguém escolhe. É a diferença entre **citar** uma pessoa e **escalar** uma pessoa.

**Depois, o vazio de propósito.** A linha ficou assim: "Famílias sem internet. A: *sem responsável até quinta, dia 14. Inês pede à direção que escolha, com a contagem de Tomás na mão*. Até lá, a secretaria matricula por telefone." São quatro informações: que está vazio, até quando, quem vai resolver e o que vale enquanto isso. Sem a segunda, "sem dono" vira um dono.

Por que o branco sozinho é perigoso? A psicologia estuda há décadas o que acontece quando várias pessoas veem o mesmo problema. Peter Fischer e colegas reuniram 105 medidas, com mais de 7.700 participantes: a presença de outras pessoas reduz a chance de alguém ajudar, com um efeito médio de $g = -0{,}35$ [@fischer2011]. O mesmo trabalho mostra o limite. O efeito é menor quando o perigo é claro. Uma linha em branco em um quadro não parece perigo nenhum, e aí mora o problema. Lemos o resumo. São situações de socorro, em geral entre desconhecidos, e não quadros de projeto. A ponte é nossa.

**O preço da escolha.** O quadro chegou à direção com um buraco à vista, e a diretora perguntou se Inês "não tinha conseguido fechar". Um quadro completo e falso teria poupado essa pergunta até o dia em que a primeira família ficasse sem vaga.

::: exercicio Três frases ditas na reunião
Classifique cada fala como compromisso, oferta com condição ou interesse, e escreva a mensagem de conferência: "deixa comigo, sai na quarta"; "acho que o pessoal da secretaria poderia ver isso"; "eu até conheço alguém que já fez". Depois escreva a linha do quadro para o que sobrou sem dona.
:::
::: solucao
A primeira é compromisso. A segunda não é nenhuma das três: fala de quem não está na sala, e pede uma pergunta à secretaria. A terceira é interesse, e o que ela oferece é um contato. Mensagem: "Anotei que você entrega na quarta e que você pode nos passar um contato. Entendi certo? Nada disso é divisão de tarefas ainda". Linha: "Sem responsável até dia 22. Aline leva à secretaria na segunda. Até lá, vale o formulário antigo".

**Correção, de 0 a 5.** Separa o que foi dito do que foi suposto (2). Pergunta antes de escrever o nome (1). O vazio tem data e alguém encarregado de resolvê-lo (1). Diz o que vale enquanto isso (1).
:::

**Um degrau acima.** Quem é principal lê os vazios antes dos nomes: vazio com data é gestão, e vazio sem data é risco. Uma diretora cuida do que acontece com quem mostra um buraco. Se a pergunta dela for "por que não fechou?", o próximo quadro chegará cheio de "posso olhar" com um A ao lado.

## No fim do projeto, cada A precisa de um destino
O quadro de projeto tem uma falha embutida: ele descreve um grupo que vai acabar. No dia seguinte à entrega, alguém ainda precisa decidir se o formulário muda, se o documento é apagado, se o site sai do ar para manutenção. Se o quadro não disser quem, a resposta será "o pessoal do projeto", que já não existe.

O caso americano mostra o custo de uma passagem mal feita, no começo e não no fim. O programa nasceu em um escritório do ministério e foi transferido para a agência depois de dez meses. A mudança trouxe estrutura e atrasou o trabalho: papéis e prazos tiveram de ser refeitos, e o planejamento técnico ainda não tinha sido olhado [@oig2016, p. 20].

Para cada A do projeto, escreva um de quatro destinos:

| Destino | Quando usar | Exemplo na escola |
|---|---|---|
| Passa para a rotina | A decisão vai se repetir | Mudar pergunta do formulário: secretaria |
| Acaba | A decisão foi única | Abrir no dia 10 |
| Volta para cima | Ninguém da rotina pode assumir | Trocar de fornecedor: direção |
| Fica por prazo certo | Falta alguém aprender | Aceitar correções: Caio, por 60 dias, com Aline ao lado |

A passagem só está completa quando a pessoa que recebe diz, com as próprias palavras, o que passou a ser dela. Enviar a planilha é avisar. Ouvir a pessoa repetir é conferir.

## A tradução das letras já decide metade do quadro
Luis Finatto testou uma matriz RACI em um estudo clínico do Hospital Universitário de Santa Maria, em uma dissertação da Universidade Federal do Rio Grande do Sul. Ele traduziu R como **responsável** e A como **autoridade** [@finatto2018, resumo]. É uma boa solução para um problema real: em português, *responsible* e *accountable* tendem a virar a mesma palavra.

Mas a tradução escolhe um significado. "Autoridade" destaca o poder de dizer sim. "Responde pelo resultado" destaca a consequência. Em uma equipe onde as duas coisas estão na mesma pessoa, tanto faz. Onde estão separadas, a tradução esconde a separação: a diretora tem a autoridade, a coordenadora leva a bronca, e a tabela escreve um A.

Um teste resolve a ambiguidade. Leia cada linha em voz alta com duas frases, usando o nome que está no A:

1. *Fulana pode dizer sim ou não a isto sem pedir licença.*
2. *Se isto falhar, é a fulana que vai explicar.*

As duas verdadeiras: a linha está boa. Só a primeira: falta fórum. Só a segunda: você achou alguém pronto para levar a culpa por uma decisão alheia.

## O C tem um custo que não aparece na linha
Na parte curta, quatro consultas em série levaram 14 dias, e em paralelo, 5. Há um segundo custo, menos visível, que recai sobre quem é consultado. Um C pede que alguém pare, entenda e escreva. Quem é procurada por conhecer muito aparece em muitas linhas, de muitos projetos, e ninguém soma.

Três perguntas ajudam a decidir se uma pessoa entra como C:

- **O que ela sabe que ninguém na linha sabe?** Se a resposta é "nada, mas ela gosta de participar", é I.
- **O que faríamos de diferente se ela discordasse?** Se a resposta é "nada", a consulta já terminou antes de começar.
- **Até que data?** Consulta sem prazo é veto disfarçado.

A exceção é quem sofre o efeito. As famílias talvez não saibam nada que a secretaria não saiba, e mesmo assim têm direito a ser ouvidas sobre o que se pede dos filhos. Esse C não se justifica por informação. Justifica-se por legitimidade, e [aula:stake] trata dele.

## Quatro palavras cabem onde quatro letras confundem
Na prática da autora, o quadro que vai para a sala não tem letra nenhuma. A célula traz um verbo: **responde**, **faz**, **é ouvida** ou **é avisada**. Quando uma pessoa acumula, ela diz **responde e faz**. Célula vazia quer dizer "não participa", e isso também foi combinado.

O motivo é pequeno e aparece toda vez. Diante de um R e um A, metade da sala pergunta qual é qual. A outra metade não pergunta, e erra. Diante de "responde", ninguém pede legenda.

```svg alt="Quatro cartões de cima para baixo, com ícones: é ouvida, antes; responde, diz sim ou não; faz, depois do sim; é avisada, no fim" legenda="Leia de cima para baixo, na ordem do tempo. O verbo já diz em que momento a pessoa entra, coisa que a letra não diz."
<svg viewBox="0 0 400 404" font-family="system-ui"><rect width="400" height="404" fill="#0f1419"/><rect x="12" y="12" width="376" height="72" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2"/><g transform="translate(28 30) scale(1.5)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="82" y="43" font-size="19" fill="#f472b6" text-anchor="start" font-weight="700">é ouvida</text><text x="82" y="68" font-size="15" fill="#e6edf3" text-anchor="start">antes: o que ela sabe muda a escolha</text><path d="M46 84V100" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M46 109l-6 -10h12z" fill="#94a3b8"/><rect x="12" y="110" width="376" height="72" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(28 128) scale(1.5)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="82" y="141" font-size="19" fill="#34d399" text-anchor="start" font-weight="700">responde</text><text x="82" y="166" font-size="15" fill="#e6edf3" text-anchor="start">diz sim ou não, e explica depois</text><path d="M46 182V198" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M46 207l-6 -10h12z" fill="#94a3b8"/><rect x="12" y="208" width="376" height="72" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(28 226) scale(1.5)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="82" y="239" font-size="19" fill="#6aaeff" text-anchor="start" font-weight="700">faz</text><text x="82" y="264" font-size="15" fill="#e6edf3" text-anchor="start">depois do sim, com prazo combinado</text><path d="M46 280V296" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M46 305l-6 -10h12z" fill="#94a3b8"/><rect x="12" y="306" width="376" height="72" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><g transform="translate(28 324) scale(1.5)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="82" y="337" font-size="19" fill="#94a3b8" text-anchor="start" font-weight="700">é avisada</text><text x="82" y="362" font-size="15" fill="#e6edf3" text-anchor="start">no fim, por um canal com nome</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="0s" repeatCount="indefinite" path="M46 84V110"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.6s" repeatCount="indefinite" path="M46 182V208"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-1.2s" repeatCount="indefinite" path="M46 280V306"/></circle></svg>
```

A ordem do desenho é a outra vantagem. Quem é ouvida entra **antes** do sim. Se foi chamada depois, ela foi avisada, e a palavra certa deixa isso à vista.

**O preço.** A tabela fica mais larga, e contar letras com um filtro deixa de funcionar: conta-se a palavra "responde". Em um quadro com mais de sete papéis, os verbos não cabem no celular. A saída é dividir o quadro por assunto, e não voltar às letras.

**Quando não usar.** Se a casa inteira já lê RACI sem perguntar, trocar o vocabulário custa mais do que rende. Um contrato com fornecedor que cita as letras também fica como está, com a legenda ao lado. Não encontramos estudo que compare as duas formas. É prática, e não prova.

## Quem desenha, quem constrói e quem dá o sim
Muita briga de projeto cabe em uma confusão entre três papéis:

- **quem desenha** compara os caminhos, recomenda um e escreve o que ele piora;
- **quem dá o sim** aceita o desenho com o seu preço, ou recusa, ou aceita com uma condição escrita;
- **quem constrói** transforma o desenho aceito em algo que funciona, e avisa quando ele não se sustenta.

A mesma pessoa pode ter dois desses papéis em um assunto pequeno. Quando o desenho obriga outras equipes, a prática da autora é separar o primeiro do segundo: quem passou duas semanas em uma ideia é a pior pessoa para notar que ela não serve. A confusão mais comum é outra, porém. Alguém constrói primeiro, e o que ficou pronto passa a valer como desenho aprovado.

Com um assistente de inteligência artificial, isso acontece em três noites. O caso a seguir mostra como.

## A lista de espera, do pedido ao resultado
O caso é fictício, com datas e números inventados. Um ano depois das matrículas, a escola entrou em uma rede com outras três. Inês passou a gerenciar as matrículas das quatro. Violeta é a arquiteta principal da rede. Leopoldo conduz a equipe de integração. Hortênsia dirige a rede.

**O pedido.** Em 4 de maio, Hortênsia encontra Caio na porta: "as famílias precisam ver em que lugar da fila estão. Dá para ver isso?". Na mesma tarde, escreve a Violeta pedindo um desenho "para as quatro escolas". As duas frases saíram da mesma pessoa, no mesmo dia, e nenhuma cita a outra.

**O que aconteceu.** Caio entendeu "faça". Com um assistente, tinha uma tela funcionando em três noites. Violeta entendeu "desenhe". Tinha duas páginas no dia 12. No dia 15, as duas coisas apareceram na mesma reunião.

```svg alt="Um aviso no alto, duas equipes fizeram a mesma tela, e três cartões: a principal pergunta que desenho serve às quatro escolas; a gerente, quem perde horas; a diretora, por que o pedido entrou por duas portas" legenda="A mesma notícia, três perguntas. Repare que nenhuma das três pergunta de quem é a culpa."
<svg viewBox="0 0 400 376" font-family="system-ui"><rect width="400" height="376" fill="#0f1419"/><rect x="12" y="12" width="376" height="46" rx="9" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="200" y="41" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Duas equipes fizeram a mesma tela</text><path d="M30 58V313" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M30 116H48" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M57 116l-10 -6v12z" fill="#94a3b8"/><rect x="58" y="76" width="330" height="82" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(70 98) scale(1.5)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 17a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2l0 -2" /><path d="M15 17a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2l0 -2" /><path d="M9 5a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2l0 -2" /><path d="M6 15v-1a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v1" /><path d="M12 9l0 3" /></g><text x="122" y="100" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">principal</text><text x="122" y="123" font-size="15" fill="#e6edf3" text-anchor="start">Que desenho serve às quatro</text><text x="122" y="144" font-size="15" fill="#e6edf3" text-anchor="start">escolas, e por quê?</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-0.0s" repeatCount="indefinite" path="M30 58V116H57"/></circle><path d="M30 214H48" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M57 214l-10 -6v12z" fill="#94a3b8"/><rect x="58" y="174" width="330" height="82" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(70 196) scale(1.5)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="122" y="198" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">gerente</text><text x="122" y="221" font-size="15" fill="#e6edf3" text-anchor="start">Quem perde horas com isto,</text><text x="122" y="242" font-size="15" fill="#e6edf3" text-anchor="start">e o que sai da semana?</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-0.6s" repeatCount="indefinite" path="M30 58V214H57"/></circle><path d="M30 312H48" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M57 312l-10 -6v12z" fill="#94a3b8"/><rect x="58" y="272" width="330" height="82" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(70 294) scale(1.5)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M3 10l18 0" /><path d="M5 6l7 -3l7 3" /><path d="M4 10l0 11" /><path d="M20 10l0 11" /><path d="M8 14l0 3" /><path d="M12 14l0 3" /><path d="M16 14l0 3" /></g><text x="122" y="296" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">diretora</text><text x="122" y="319" font-size="15" fill="#e6edf3" text-anchor="start">Por que o pedido entrou</text><text x="122" y="340" font-size="15" fill="#e6edf3" text-anchor="start">por duas portas?</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="-1.2s" repeatCount="indefinite" path="M30 58V312H57"/></circle></svg>
```

**O que foi dito na sala.**

"A minha está pronta", diz Caio. "Dá para ligar na segunda."

Violeta olha a tela. "Está boa. Ela conta a fila por ordem de chegada. Em duas escolas, irmão de aluno passa na frente."

"Ninguém me contou isso."

"Ninguém contou a mim que você estava fazendo."

Hortênsia olha para o relógio. "Então ligamos a do Caio e depois ajustamos?"

Inês pergunta: "Se uma família vê o lugar cinco e na semana seguinte o lugar nove, quem atende o telefone?". Ninguém responde. "Então ainda não é uma escolha entre duas telas. Falta dizer quem escolhe."

**As opções.**

| Saída | O que ganha | O que piora |
|---|---|---|
| Ligar a tela de Caio e ajustar depois | Fica pronta na segunda | Duas escolas mostram a ordem errada a famílias ansiosas |
| Seguir o desenho e descartar a tela | O papel de cada um fica claro | Perde-se o que Caio aprendeu, e ele não se oferece outra vez |
| Parar dois dias, corrigir o desenho com o que a tela ensinou e entregar a construção à integração | Um desenho só, que serve às quatro | Três semanas a mais; a integração larga outra tarefa; Caio vê a tela dele virar rascunho |

**A decisão.** Inês escolheu a terceira, com uma condição: antes do ar, dez famílias leem a tela e dizem o que entenderam. A lista entrou no ar em 8 de junho, três semanas depois do que Hortênsia queria.

**Quem ganhou e quem perdeu.** As famílias com irmãos ganharam uma ordem certa. As que esperavam em maio passaram mais três semanas ligando para a secretaria. Leopoldo adiou um trabalho já prometido e teve de avisar quem o esperava. Caio perdeu a autoria do que a rede viu. No registro, ficou escrito que a regra da busca pelo nome do responsável veio da tela dele. Ele notou. Não é a mesma coisa que ver a própria tela no ar.

**O que ninguém previu.** Na primeira semana, três famílias ligaram para Caio, à noite, porque o número dele estava na versão de teste. O projeto tinha dito quem desenha, quem constrói e quem dá o sim. Tinha esquecido quem atende **depois**. A seção seguinte conta o conserto.

**O que ficou por escrito.** Uma página, com o quadro em palavras.

| Decisão ou entrega | Direção da rede | Gerência de matrículas | Arquitetura | Integração | Site da escola |
|---|---|---|---|---|---|
| Escolher o desenho | é avisada | **responde** | faz | é ouvida | é ouvida |
| Construir a lista | | é avisada | é ouvida | **responde** e faz | é ouvida |
| Aceitar que pode ir ao ar | é avisada | **responde** | é ouvida | faz a prova | é ouvida |
| Mudar a ordem da fila | **responde** | faz a proposta | é ouvida | é avisada | é avisada |
| Atender falha depois do ar | é avisada | é avisada | | é ouvida, por duas semanas | **responde** e faz |

E três linhas embaixo: "Vale até 30 de setembro. Pedido novo entra pela gerência de matrículas, por escrito. A direção pode pedir a qualquer pessoa, e a pessoa traz o pedido para cá."

A última frase custou uma conversa. Hortênsia ouviu nela uma bronca. Inês explicou que era uma proteção: um pedido no corredor tinha gasto três noites de uma pessoa e duas semanas de outra.

```svg alt="Quatro colunas: pede, desenha, dá o sim, constrói. Seis setas: pedido escrito, duas opções, sim com condição, pronto em teste, pode ir ao ar, no ar com data" legenda="O tempo desce. Há dois sins, e não um: o que aceita o desenho e o que deixa ir ao ar. Entre eles está a construção."
<svg viewBox="0 0 400 420" font-family="system-ui"><rect width="400" height="420" fill="#0f1419"/><path d="M50 78V406" fill="none" stroke="#f472b6" stroke-width="1.5" stroke-dasharray="3 5"/><rect x="6" y="10" width="88" height="66" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2"/><g transform="translate(37 16) scale(1.08)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="50" y="64" font-size="15" fill="#f472b6" text-anchor="middle" font-weight="700">pede</text><path d="M150 78V406" fill="none" stroke="#c084fc" stroke-width="1.5" stroke-dasharray="3 5"/><rect x="106" y="10" width="88" height="66" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(137 16) scale(1.08)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 17a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2l0 -2" /><path d="M15 17a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2l0 -2" /><path d="M9 5a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2l0 -2" /><path d="M6 15v-1a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v1" /><path d="M12 9l0 3" /></g><text x="150" y="64" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">desenha</text><path d="M250 78V406" fill="none" stroke="#34d399" stroke-width="1.5" stroke-dasharray="3 5"/><rect x="206" y="10" width="88" height="66" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(237 16) scale(1.08)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="250" y="64" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">dá o sim</text><path d="M350 78V406" fill="none" stroke="#6aaeff" stroke-width="1.5" stroke-dasharray="3 5"/><rect x="306" y="10" width="88" height="66" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(337 16) scale(1.08)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="350" y="64" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">constrói</text><rect x="39" y="101" width="122" height="20" fill="#0f1419"/><text x="100" y="116" font-size="15" fill="#e6edf3" text-anchor="middle">1. pedido escrito</text><path d="M50 128H140" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M150 128l-10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0.0s" repeatCount="indefinite" path="M50 128H150"/></circle><rect x="143" y="153" width="113" height="20" fill="#0f1419"/><text x="200" y="168" font-size="15" fill="#e6edf3" text-anchor="middle">2. duas opções</text><path d="M150 180H240" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M250 180l-10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0.4s" repeatCount="indefinite" path="M150 180H250"/></circle><rect x="224" y="205" width="152" height="20" fill="#0f1419"/><text x="300" y="220" font-size="15" fill="#e6edf3" text-anchor="middle">3. sim, com condição</text><path d="M250 232H340" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M350 232l-10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-0.8s" repeatCount="indefinite" path="M250 232H350"/></circle><rect x="234" y="257" width="133" height="20" fill="#0f1419"/><text x="300" y="272" font-size="15" fill="#e6edf3" text-anchor="middle">4. pronto em teste</text><path d="M350 284H260" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M250 284l10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-1.2000000000000002s" repeatCount="indefinite" path="M350 284H250"/></circle><rect x="244" y="309" width="112" height="20" fill="#0f1419"/><text x="300" y="324" font-size="15" fill="#e6edf3" text-anchor="middle">5. pode ir ao ar</text><path d="M250 336H340" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M350 336l-10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-1.6s" repeatCount="indefinite" path="M250 336H350"/></circle><rect x="84" y="361" width="133" height="20" fill="#0f1419"/><text x="150" y="376" font-size="15" fill="#e6edf3" text-anchor="middle">6. no ar, com data</text><path d="M250 388H60" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M50 388l10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" begin="-2.0s" repeatCount="indefinite" path="M250 388H50"/></circle></svg>
```

**O sinal de que é hora de mudar.** Se dois pedidos seguidos entrarem de novo por outra porta, o quadro não está errado: a porta combinada é lenta demais. Vale medir quantos dias um pedido escrito espera por resposta.

::: exemplo O sim tem três formas
**Sim.** "Aceito o desenho 2, com o preço que está escrito."

**Sim, com condição.** "Aceito, se dez famílias lerem antes. Quem confere é a Aline, até o dia 5." A condição tem dono e data; sem os dois, é um talvez.

**Não.** "Não aceito: a ordem muda quando há irmãos. Volto a olhar quando o desenho disser como." O não diz o que o faria virar sim.

"Vamos avançando" não é nenhuma das três. Quem ouve isso deve perguntar qual delas é.
:::

### O sim que ninguém usa volta para onde estava
Há uma prática da autora que incomoda quem é discreta. Quando alguém recebe em público o poder de decidir, precisa **exercê-lo** logo: aprovar algo, recusar algo, registrar, manter o quadro vivo. Inês recebeu o sim do desenho em uma sala com cinco pessoas. Se deixasse passar três semanas sem usar, a próxima dúvida iria direto a Hortênsia, e ninguém teria tirado nada de Inês.

O preço é aparecer. A pessoa que decide pouco e avisa menos pode estar fazendo tudo certo, e a sala não tem como saber.

## A passagem entre equipes termina em quem recebe
O pedido de Hortênsia terminou com uma tela no ar. O trabalho, não. A equipe de Leopoldo construiu, e a de Caio ia cuidar dali em diante. O que faltava era a passagem.

[aula:interacao] mostra o roteiro em cinco partes que os hospitais usam na troca de plantão, e [aula:arqpapeis], o teste dele em um hospital brasileiro. Em software, Christoph Stettina e Egbert Kroon ouviram pessoas de 30 equipes sobre a entrega de projetos a quem vai mantê-los. As maiores faltas percebidas estavam na utilidade dos documentos de desenho e de requisitos. O que mais ajudou, segundo elas, foi pôr gente da manutenção dentro da construção, antes da entrega [@stettina2013]. Lemos o resumo. É percepção de quem participou, sem medida do que veio depois.

O achado cabe em uma frase de gerência: **convide quem vai receber quando ainda dá para mudar algo.** Foi o que faltou com Caio. No quadro ele aparece como "é ouvida"; na obra, ninguém o chamou.

```svg alt="Quatro estados de uma passagem: preparada, aceita, acompanhada e passada. Uma linha vermelha volta de aceita para preparada" legenda="Siga de cima para baixo. A volta em vermelho é um direito de quem recebe, e não uma falha de quem entrega."
<svg viewBox="0 0 400 392" font-family="system-ui"><rect width="400" height="392" fill="#0f1419"/><rect x="70" y="12" width="318" height="54" rx="9" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><g transform="translate(82 25) scale(1.17)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="122" y="35" font-size="16" fill="#94a3b8" text-anchor="start" font-weight="700">preparada</text><text x="122" y="56" font-size="15" fill="#e6edf3" text-anchor="start">a folha está escrita</text><path d="M229 66V80" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M229 89l-6 -10h12z" fill="#94a3b8"/><rect x="70" y="90" width="318" height="54" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(82 103) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="122" y="113" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">aceita</text><text x="122" y="134" font-size="15" fill="#e6edf3" text-anchor="start">quem recebe disse sim</text><path d="M229 144V158" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M229 167l-6 -10h12z" fill="#94a3b8"/><rect x="70" y="168" width="318" height="54" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><g transform="translate(82 181) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="122" y="191" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">acompanhada</text><text x="122" y="212" font-size="15" fill="#e6edf3" text-anchor="start">as duas equipes, duas semanas</text><path d="M229 222V236" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M229 245l-6 -10h12z" fill="#94a3b8"/><rect x="70" y="246" width="318" height="54" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(82 259) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="122" y="269" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">passada</text><text x="122" y="290" font-size="15" fill="#e6edf3" text-anchor="start">resolvem um caso sem ajuda</text><path d="M70 117H36V49" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><path d="M36 39H60" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 4"/><path d="M69 39l-10 -6v12z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.0s" repeatCount="indefinite" path="M229 66V87"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.6s" repeatCount="indefinite" path="M229 144V165"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-1.2s" repeatCount="indefinite" path="M229 222V243"/></circle><text x="12" y="350" font-size="15" fill="#fb8b8b" text-anchor="start">Linha vermelha: falta algo, e a folha</text><text x="12" y="372" font-size="15" fill="#fb8b8b" text-anchor="start">volta com o motivo escrito.</text></svg>
```

A folha que Leopoldo e Caio preencheram tem sete linhas. À direita, a mesma folha em branco.

| Pergunta | Lista de espera | A sua |
|---|---|---|
| O que passa, e o que não passa | A tela e o aviso às famílias passam; a regra da ordem fica com a direção | |
| Quem entrega e quem recebe, e quem substitui | Integração entrega; site recebe; Tomás substitui em férias | |
| O que está pendente | Letra pequena no celular; uma escola sem lista de irmãos | |
| O que pode dar errado, e o que fazer | Ordem trocada: desligar a tela e publicar o telefone | |
| O que já foi prometido, a quem | A resposta às famílias em um dia útil | |
| Que caso prova que quem recebe consegue | Uma mudança de ordem, do pedido ao ar, sem a integração | |
| Até quando a equipe antiga atende | 22 de junho, por mensagem; depois, só por pedido escrito | |

Quem recebe tem três respostas, como quem dá o sim: aceito, aceito com condição, devolvo. Caio devolveu a primeira versão. Faltava a linha do que pode dar errado. Leopoldo ficou contrariado por uma tarde. Na semana seguinte, foi essa linha que Tomás usou.

**O preço.** Duas semanas com as duas equipes no mesmo assunto, e a pressa de quem já tem outra tarefa. **Quando encolher.** Se a mudança é pequena e a mesma equipe segue cuidando dela, um parágrafo resolve.

::: limite Gerente nenhuma passa trabalho sozinha
Quem constrói e quem recebe conhecem o trabalho; a gerente conhece as semanas. O papel dela é outro: garantir que as duas semanas existam no plano das duas equipes. Passagem marcada para depois do expediente é uma passagem que não vai acontecer.
:::

## O mesmo quadro, visto de três cadeiras
A cena da reunião do dia 15 tem três trabalhos diferentes, e a confusão começa quando uma cadeira faz o da outra.

| | Principal: Violeta | Gerente: Inês | Diretora: Hortênsia |
|---|---|---|---|
| **O que faz** | Compara os dois caminhos pelo que cada um piora; diz o que serve às quatro escolas | Escolhe com base nisso; põe as horas no plano; cuida da conversa com Caio | Diz por onde os pedidos entram; decide a ordem da fila, que mexe com famílias |
| **O que assina** | "Este desenho aguenta o que está escrito aqui" | "Aceito o desenho e o seu custo" | "Esta é a regra da rede" |
| **O que não faz pela outra** | Não distribui as horas da equipe de Leopoldo | Não redesenha a tela na reunião | Não escolhe entre as duas telas para acabar logo |
| **O que pergunta** | "O que faria este desenho deixar de servir?" | "O que sai para isto entrar?" | "Por que duas pessoas ouviram duas coisas?" |

A linha do meio é a que mais se quebra, e quase sempre por gentileza. Violeta poderia redesenhar a semana de Leopoldo, porque enxerga o caminho todo. Hortênsia poderia encerrar a discussão com uma frase. Nas duas vezes a reunião acabaria mais cedo, e na seguinte ninguém traria a decisão a Inês.

## O assistente preenche a grade; a pessoa aceita a palavra
Montar um quadro é uma boa tarefa para dividir com inteligência artificial, com a fronteira no lugar certo.

**O que a máquina faz bem.** Lê a ata e as mensagens que você tem permissão de usar, acha as frases em que alguém se compromete e propõe uma linha para cada uma. Compara o quadro com a lista de acessos do sistema. Aponta linha sem ninguém que responda, ou com duas pessoas.

**O que ela não pode fazer.** Dizer que alguém aceitou. Aceitar é um ato da pessoa. [aula:resumoreuniao] mostra o que acontece quando um resumo automático transforma "alguém podia ver isso" em tarefa com nome e prazo.

O pedido que Inês escreveu ao assistente, para copiar:

::: exemplo Um pedido com fronteira
"Leia a ata em anexo. Para cada decisão ou entrega, proponha uma linha com quem responde, quem faz, quem é ouvida e quem é avisada. Ao lado de cada nome, copie a **frase exata** que o sustenta. Sem frase, escreva *sem dono*. Não deduza pelo cargo. No fim, liste o que ficou sem dono e as frases que você não soube classificar."
:::

```svg alt="Três faixas que se estreitam: 14 falas marcadas pelo assistente, 9 viraram proposta de linha, 6 confirmadas pela pessoa. Embaixo, 2 mudaram de verbo e 1 foi recusada" legenda="Olhe a última passagem. As nove propostas estavam bem escritas, e três não diziam o que a pessoa quis dizer. Números inventados."
<svg viewBox="0 0 400 372" font-family="system-ui"><rect width="400" height="372" fill="#0f1419"/><path d="M20.0 12H380.0L350.0 74H50.0Z" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(146 18) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2l0 -4" /><path d="M12 2v2" /><path d="M9 12v9" /><path d="M15 12v9" /><path d="M5 16l4 -2" /><path d="M15 14l4 2" /><path d="M9 18h6" /><path d="M10 8v.01" /><path d="M14 8v.01" /></g><text x="196" y="41" font-size="24" fill="#6aaeff" text-anchor="start" font-weight="700">14</text><text x="200" y="64" font-size="15" fill="#e6edf3" text-anchor="middle">falas marcadas pelo assistente</text><path d="M200 74V93" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 103l-6 -10h12z" fill="#94a3b8"/><path d="M50.0 104H350.0L320.0 166H80.0Z" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(146 110) scale(1.17)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="196" y="133" font-size="24" fill="#c084fc" text-anchor="start" font-weight="700">9</text><text x="200" y="156" font-size="15" fill="#e6edf3" text-anchor="middle">viraram proposta de linha</text><path d="M200 166V185" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M200 195l-6 -10h12z" fill="#94a3b8"/><path d="M69.0 196H331.0L301.0 258H99.0Z" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(146 202) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="196" y="225" font-size="24" fill="#34d399" text-anchor="start" font-weight="700">6</text><text x="200" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">a pessoa confirmou</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="0s" repeatCount="indefinite" path="M200 74V104"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.8s" begin="-0.8s" repeatCount="indefinite" path="M200 166V196"/></circle><rect x="12" y="290" width="376" height="70" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(24 308) scale(1.42)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="72" y="319" font-size="15" fill="#e6edf3" text-anchor="start">2 mudaram de verbo e 1 foi recusada:</text><text x="72" y="342" font-size="15" fill="#a9b7c6" text-anchor="start">“eu só disse que alguém podia ver”</text></svg>
```

**Como se confere,** em três passos e nesta ordem:

1. **Abra a frase** das linhas que mais pesam. Se ela não diz o que a linha diz, a linha sai.
2. **Pergunte à pessoa**, por escrito: "entendi que você responde por isto até o dia 8. É isso?". Sem resposta, a linha continua sem dono.
3. **Deixe um programa contar.** Um só "responde" por linha tem resposta certa, e é trabalho para uma conferência automática. Ela mostra coerência; que a pessoa indicada é a certa, não mostra [@huwyler2026, p. 5].

**O preço.** Três perguntas a mais do que mandar o quadro pronto. **Quando não usar.** Se a conversa tratou da vida ou do desempenho de alguém, ela não entra em ferramenta nenhuma. Quadro de cinco linhas se faz à mão, mais depressa.

# quebre
## O que se sabe sobre o efeito de um RACI é pouco
Comece pela evidência direta, que é curta. As buscas desta aula, em bases de teses e de artigos, encontraram três tipos de trabalho.

**Relatos de construção.** Natalia Michalek desenhou, aplicou e ajustou uma matriz em três carteiras de projetos de uma organização internacional, entre 2023 e 2024 [@michalek2026, resumo]. Finatto fez algo parecido em um estudo clínico e relatou que a matriz ajudou a dimensionar a equipe e mostrou a necessidade de treinar quem chegava [@finatto2018, resumo]. Nos dois, quem criou a tabela também a avaliou, e não houve grupo de comparação.

**Propostas para áreas novas.** Hernan Huwyler reuniu as matrizes publicadas para sistemas de inteligência artificial e concluiu que elas são um jeito prático de explicitar quem responde, sem evidência forte, em várias organizações, de que melhorem o resultado por si sós [@huwyler2026, p. 4-5]. O texto é um manuscrito sem revisão por pares.

**Regras que uma máquina confere.** O mesmo autor verificou 158 atividades com regras do tipo "um A por linha". Ele faz a ressalva que interessa: passar nas regras mostra coerência, e não que a pessoa indicada é a certa [@huwyler2026, p. 5].

Não encontramos nesta busca um estudo que comparasse projetos com e sem RACI, escolhidos por sorteio. Isso não prova que ele não exista. Prova que quem promete "projetos com RACI têm mais sucesso" precisa mostrar de onde tirou.

O argumento indireto é um pouco mais firme. Uma metanálise de 2000 refez, com mais dados, a conta sobre papéis confusos e desempenho, e achou uma correlação de -0,21 [@tubre2000, resumo]. A versão de 1985, discutida em [aula:quemdecide], encontrava valores menores quando outra pessoa media o desempenho. Uma correlação de -0,21 corresponde a cerca de 4% da variação. É pouco para prometer milagre, e bastante para não desprezar. O mesmo estudo achou que a ligação muda com o tipo de trabalho e com quem avalia.

Outra metanálise avaliou programas de desenvolvimento de equipes, um dos quais é esclarecer papéis. O efeito médio foi moderado, e apareceu mais em como as pessoas se sentem e trabalham juntas [@klein2009, resumo]. Dos dois trabalhos lemos o resumo.

## HealthCare.gov: dezoito avisos e nenhum dono
Em 1º de outubro de 2013, o governo dos Estados Unidos abriu o site em que moradores de 36 estados contratariam plano de saúde. Ele caiu. O relatório do órgão de auditoria do ministério, publicado em 2016, ouviu 86 pessoas e leu milhares de documentos. A falha que ele considera **mais crítica** não foi técnica: foi a ausência de uma liderança clara, que atrasou decisões e confundiu tarefas [@oig2016, p. i].

A história tem a forma de uma linha sem A que ninguém quis encarar:

- **No começo**, nenhuma autoridade abaixo da chefia máxima da agência respondia pelo programa. A direção nunca declarou quem era a "dona de negócio" [@oig2016, p. 10].
- **No fim de 2011**, o diretor de informática da Casa Branca avisou que a liderança estava fragmentada e recomendou uma pessoa à frente do projeto. Em dezembro do mesmo ano, um técnico da agência reclamou da falta de alguém que assinasse os requisitos [@oig2016, p. 10, 15].
- **Entre julho de 2011 e julho de 2013**, a agência recebeu **18 avisos documentados** sobre os problemas. O conselho mais frequente era pôr uma liderança única e parar de mudar as regras [@oig2016, p. 21].
- **No início de 2013**, a agência atendeu ao conselho, no papel. Deu o projeto ao diretor de operações. A nomeação não foi anunciada formalmente, não veio com responsabilidades claras, e a pessoa já tinha um cargo enorme, com a vaga de adjunto em aberto [@oig2016, p. 22].

```svg alt="Uma pergunta, quem lidera o projeto, com quatro respostas: divisão 1, divisão 2, divisão 3 e divisão 4, e uma quinta, cargo vago. Abaixo, os 18 avisos entre 2011 e 2013" legenda="As respostas vieram de pessoas do próprio projeto, em entrevistas separadas. Os documentos traziam sinais espalhados; a mesma pergunta, feita a várias pessoas, deixou a divergência à vista."
<svg viewBox="0 0 400 318" font-family="system-ui"><rect width="400" height="318" fill="#0f1419"/><rect x="50" y="12" width="300" height="46" rx="10" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="200" y="41" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Quem lidera o projeto?</text><path d="M200 58V74H44V88" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="8" y="90" width="72" height="62" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="44" y="116" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">divisão</text><text x="44" y="138" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">1</text><path d="M200 58V74H122V88" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="86" y="90" width="72" height="62" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="122" y="116" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">divisão</text><text x="122" y="138" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">2</text><path d="M200 58V74H200V88" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="164" y="90" width="72" height="62" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="200" y="116" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">divisão</text><text x="200" y="138" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">3</text><path d="M200 58V74H278V88" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="242" y="90" width="72" height="62" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="278" y="116" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">divisão</text><text x="278" y="138" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">4</text><path d="M200 58V74H356V88" fill="none" stroke="#94a3b8" stroke-width="2"/><rect x="320" y="90" width="72" height="62" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="356" y="116" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">cargo</text><text x="356" y="138" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">vago</text><text x="14" y="188" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">18 avisos por escrito</text><path d="M20 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M41 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M62 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M83 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M104 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M125 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M146 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M167 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M188 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M209 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M230 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M251 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M272 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M293 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M314 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M335 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M356 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M377 232v-22" stroke="#fb8b8b" stroke-width="5" stroke-linecap="round"/><path d="M12 242H388" stroke="#94a3b8" stroke-width="2"/><text x="14" y="264" font-size="15" fill="#a9b7c6" text-anchor="start">jul. 2011</text><text x="386" y="264" font-size="15" fill="#a9b7c6" text-anchor="end">jul. 2013</text><text x="14" y="298" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Uma pergunta só mostrou a divergência.</text></svg>
```

O último item é o mais instrutivo para quem monta quadros. Uma conferência automática teria aprovado: havia um A, e era uma pessoa. Faltaram três coisas que a letra não registra. **Ninguém foi avisado**; a equipe "meio que sabia", na frase de uma das pessoas ouvidas [@oig2016, p. 22]. **O poder não foi definido.** E **não havia tempo**. Compare com o decreto brasileiro da seção anterior, que cobra exatamente essas três.

Houve outra linha vazia. Um consultor recomendou contratar quem integrasse as partes do sistema. A liderança técnica da agência entendia que a própria agência já fazia esse papel. A empresa contratada achava que ninguém o fazia, e relatou ter feito trabalho extra por causa disso [@oig2016, p. 22]. É o erro invisível do vôlei: de um lado, "é nosso"; do outro, "não é de ninguém". As duas frases conviveram durante o projeto.

E houve um A que funcionou, na pior hora. A regra federal exige que uma autoridade assine a autorização de operação e **aceite o risco**. Dias antes da abertura, a chefia de segurança levantou dúvidas sobre os testes. A direção concluiu que aquela assinatura deveria subir de nível. Quem assinou foi a autoridade máxima da agência, com validade de seis meses e um plano de correção [@oig2016, p. 29]. A decisão pode ser criticada. Mas o dono do risco ficou conhecido, com nome, prazo e condição.

A recuperação confirma parte da lição e complica outra. A chefia da agência assumiu pessoalmente, e em agosto de 2014 foi contratada uma pessoa só para dirigir o programa [@oig2016, p. 62]. Ao mesmo tempo, a agência adotou o que chamou de cultura **sem crachá e sem título**, em que qualquer pessoa podia apontar um problema, fosse de que empresa fosse [@oig2016, p. 45]. O conserto juntou um A mais forte com fronteiras mais fracas entre os R.

::: limite O que o caso permite concluir
O relatório olha para trás, sabendo o desfecho, e lista vários outros fatores: prazo fixo, dinheiro incerto, regras que mudavam, contrato mal gerido. Ele diz que uma liderança clara **poderia** ter corrigido muitas das deficiências [@oig2016, p. 20]. Não há como repetir o projeto com um A e comparar.
:::

## A Matriz de Responsabilidades da Copa: quando o sinal verde é declaração
O Brasil tem um caso em que a tabela era o próprio instrumento de governo. Depois das dificuldades dos Jogos Pan-Americanos de 2007, o Tribunal de Contas da União determinou que os preparativos da Copa de 2014 tivessem uma **Matriz de Responsabilidades**, com o que cabia à União, aos estados e aos municípios. Estar na matriz passou a ser condição para obter financiamento federal, para usar um regime mais rápido de contratação e para ficar fora de um limite de endividamento [@tcu2012, relatório, itens 11 e 12].

A primeira versão reunia 94 projetos e 23,8 bilhões de reais [@tcu2012, relatório, item 13]. Em novembro de 2011, das 49 obras de mobilidade urbana na matriz, **oito** tinham contrato assinado e quatro haviam recebido o primeiro pagamento [@tcu2012, relatório, item 55].

O trecho mais útil do acórdão está no voto. O Ministério das Cidades acompanhava as obras com um semáforo: 26 verdes, 19 amarelas e cinco vermelhas. O relator notou como a cor era escolhida. Ela saía da **data informada por quem executava a obra**. Quem declarava terminar até o fim de 2013 ficava verde. Quem declarava depois de maio de 2014 ficava vermelho. Não havia exame crítico suficiente dos prazos, e era essa informação que subsidiava a decisão de manter ou tirar uma obra [@tcu2012, voto].

```svg alt="Fluxo de cima para baixo: a prefeitura declara a data, o ministério pinta a cor conforme a data, o grupo gestor decide manter a obra. Ao lado, a pergunta que faltou: quem conferiu?" legenda="Siga as setas. A mesma informação passa por três instâncias e parece mais confiável a cada uma, sem que alguém a tenha verificado."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="12" y="12" width="232" height="60" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="24" y="37" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Quem executa declara</text><text x="24" y="59" font-size="15" fill="#e6edf3" text-anchor="start">termino até dezembro</text><path d="M128 72V92" stroke="#94a3b8" stroke-width="2.5"/><path d="M128 100l-6 -10h12z" fill="#94a3b8"/><rect x="12" y="100" width="232" height="60" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="24" y="125" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">O ministério pinta</text><text x="24" y="147" font-size="15" fill="#e6edf3" text-anchor="start">verde, conforme a data</text><path d="M128 160V180" stroke="#94a3b8" stroke-width="2.5"/><path d="M128 188l-6 -10h12z" fill="#94a3b8"/><rect x="12" y="188" width="232" height="60" rx="10" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="24" y="213" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">O grupo gestor decide</text><text x="24" y="235" font-size="15" fill="#e6edf3" text-anchor="start">manter a obra na matriz</text><circle cx="224" cy="118" r="8" fill="#34d399"/><rect x="262" y="60" width="126" height="116" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><text x="325" y="88" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">Faltou</text><text x="325" y="112" font-size="15" fill="#e6edf3" text-anchor="middle">alguém que</text><text x="325" y="136" font-size="15" fill="#e6edf3" text-anchor="middle">examinasse</text><text x="325" y="160" font-size="15" fill="#e6edf3" text-anchor="middle">a data</text><path d="M262 130H252" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="4 3"/><text x="14" y="280" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">A mesma frase, três vezes</text><text x="14" y="304" font-size="15" fill="#a9b7c6" text-anchor="start">A cor não acrescentou informação.</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M128 72V188"/></circle></svg>
```

A frase do voto que resume a lição fala em relação de **corresponsabilidade, e não de submissão**, entre os governos [@tcu2012, voto]. Em linguagem de quadro: quem recebe a informação e não a examina transformou o A em carimbo.

O desfecho mostra outra propriedade das tabelas ligadas a dinheiro. Com o tempo, metas foram ajustadas e obras que não ficariam prontas foram **excluídas da matriz** [@senado2016, p. 3]. Anderson Ferreira da Silva comparou as versões cidade por cidade, em sua tese na Universidade de Brasília. O caso de Brasília é o do veículo leve sobre trilhos: a obra saiu dos planos, barrada por decisão judicial e por questões de patrimônio histórico, e restou a estrutura abandonada de uma estação [@silva2019, p. 136].

Tirar da tabela o que não vai acontecer é honesto, e era o que o tribunal pedia. O perigo está em ler a última versão como se fosse a primeira. Uma matriz em que tudo está verde pode ser um projeto que deu certo ou um quadro de onde saiu o que deu errado. **Guarde as versões**, com a data e o motivo de cada linha retirada. A forma é modesta: linha cortada continua visível, riscada, com quem decidiu cortar.

## Quando o coletivo com fronteira ganhou do papel individual
O caso contra a regra do A único é bom e merece ser contado inteiro. O pronto-socorro estudado por Valentine e Edmondson tinha papéis claríssimos. Cada pessoa sabia o que lhe cabia. Mesmo assim, os pacientes esperavam muito, porque ninguém respondia, junto com ninguém, por um grupo de pacientes.

A reforma dividiu o setor em núcleos fixos de seis lugares: três enfermeiras, dois residentes e uma chefia médica. As pessoas mudavam a cada plantão. O **núcleo** era permanente e respondia, inteiro, por um conjunto de pacientes [@valentine2015, p. 406]. O tempo médio de permanência caiu cerca de três horas, em uma média anterior de oito, o que dá quase 40%, já descontadas outras mudanças do período [@valentine2015, p. 418].

A explicação das autoras não é "tiraram o chefe". É que a fronteira criou três coisas: gente que se cobrava, uma visão comum do que estava em andamento e sensação de pertencer [@valentine2015, p. 405]. O melhor resumo é este: antes, a responsabilidade estava dividida por **função**; depois, passou a estar dividida por **paciente**.

::: debate Uma pessoa ou um grupo?
**A favor de uma pessoa.** Holmström mostra por que o resultado dividido enfraquece o esforço [@holmstrom1982]. A auditoria do HealthCare.gov mostra um projeto em que quatro divisões achavam que mandavam [@oig2016, p. 10].

**A favor do grupo.** O pronto-socorro melhorou com responsabilidade coletiva [@valentine2015, p. 418]. O Scrum dá ao time inteiro a responsabilidade pelo incremento [@scrumguide2020].

**O que separa os casos**, na leitura da aula, são quatro condições. O grupo é pequeno. O trabalho de cada uma é visível para as outras. A tarefa é inteira, do começo ao fim. E o retorno vem em horas. No projeto americano, nenhuma das quatro existia.
:::

As autoras avisam que é um hospital só, com desempenho anterior especialmente ruim, e que conclusões fortes sobre desempenho não saem de um caso [@valentine2015, p. 420]. Serve para derrubar a palavra "sempre". Não serve para pôr outra no lugar.

## Duas assinaturas quase nunca são duas conferências
Quem defende dois A costuma pensar em segurança: se uma pessoa não vir o erro, a outra vê. A enfermagem testa essa ideia todos os dias. Em muitos hospitais, duas profissionais precisam conferir certos remédios antes de aplicar.

Amanda Koyama e colegas revisaram 13 estudos sobre a prática e concluíram que falta evidência de que conferir em dupla reduza os erros em comparação com conferir uma vez. Só três estudos diziam se a segunda conferência era de fato **independente** [@koyama2019, resultados e discussão].

Depois, parte da mesma equipe foi olhar de perto. Acompanhou 298 enfermeiras e enfermeiros de um hospital infantil, em 5.140 doses. Em 3.563 delas, a dupla era obrigatória. A regra foi cumprida em 93,5% das vezes, e só **36 conferências**, 1%, foram independentes. Em 92,5%, a primeira pessoa contava à segunda o que devia ser conferido, e a segunda já olhava com a resposta na cabeça. Onde a dupla era obrigatória, a ligação com menos erros não foi significativa: razão de chances de 0,89, com intervalo de 0,65 a 1,21 [@westbrook2020, resultados].

```svg alt="Três barras sobre 3.563 doses com dupla obrigatória: 1% de conferências independentes, 92,5% em que a primeira pessoa deu pistas à segunda, 6,5% incompletas ou ausentes" legenda="Compare os tamanhos. A regra das duas assinaturas foi cumprida em quase todas as doses, e quase nenhuma teve dois olhares separados."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="14" y="28" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">3.563 doses com dupla obrigatória</text><text x="14" y="60" font-size="15" fill="#e6edf3" text-anchor="start">Conferência independente</text><rect x="14" y="68" width="290" height="20" rx="4" fill="#24303d"/><rect x="14" y="68" width="3" height="20" rx="4" fill="#34d399"/><text x="316" y="84" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">1%</text><text x="14" y="118" font-size="15" fill="#e6edf3" text-anchor="start">Com pistas da primeira pessoa</text><rect x="14" y="126" width="290" height="20" rx="4" fill="#24303d"/><rect x="14" y="126" width="268" height="20" rx="4" fill="#facc15"/><text x="316" y="142" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">92,5%</text><text x="14" y="176" font-size="15" fill="#e6edf3" text-anchor="start">Incompleta ou ausente</text><rect x="14" y="184" width="290" height="20" rx="4" fill="#24303d"/><rect x="14" y="184" width="19" height="20" rx="4" fill="#fb8b8b"/><text x="316" y="200" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">6,5%</text></svg>
```

O detalhe mais interessante vem do outro grupo. Onde a regra **não** obrigava, e as profissionais escolheram conferir em dupla, houve menos erros: 0,71, com intervalo de 0,54 a 0,95 [@westbrook2020, resultados]. É observação, e não sorteio. Quem escolhe conferir pode ser mais cuidadosa, ou ter percebido algo estranho naquela dose. Uma explicação possível é que a conferência escolhida tenha sido feita com mais atenção.

E havia um custo medido: 6,4 minutos por dupla, em média [@westbrook2020, resultados].

Há um resultado do outro lado, e convém citá-lo. Em uma simulação com 43 duplas sorteadas e erros plantados de propósito, 33% das que conferiam em dupla acharam um dos erros, contra 9% de quem conferia uma vez [@westbrook2020, introdução]. No laboratório, quando se sabe que o par vai conferir de verdade, o segundo olhar ajuda. No plantão, ele virou concordância.

A tradução para um quadro de projeto pede cuidado, porque remédio não é cronograma. Três usos parecem seguros. Se quer dois pares de olhos, dê a cada par uma pergunta **diferente**. Peça a segunda opinião **antes** de mostrar a primeira. E não chame de A quem só confere: a segunda pessoa tem um C obrigatório, com prazo, ou tem uma linha própria.

### Assinar junto não é dividir o A
Em uma decisão de alcance grande, mais de uma pessoa assina de propósito. É o que pedem os níveis 4, estratégico, e 5, princípio, da escada de cinco níveis de decisão, **modelo original de Sophie Pyxis**, autora do curso, publicado no projeto [adr_hub](https://github.com/sophie-pyxis/adr_hub) e explicado em [aula:adr]. Isso combina com o A único quando cada assinatura responde a uma pergunta só dela. Na escola, "por quanto tempo guardar os documentos das famílias" vale para todas as turmas:

| Quem assina | O que a assinatura diz | Se disser não |
|---|---|---|
| Tomás, com o A | "Este prazo funciona, e respondo por ele" | Não há decisão |
| Jurídico | "A lei permite este prazo" | O prazo muda; ninguém da casa decide por cima |
| Direção | "Aceitamos o custo de guardar e de apagar" | Muda o prazo ou o custo |

Tomás continua sendo o nome que se procura. Os outros dois têm mais do que um C: sem a assinatura deles, a linha não vale. Por isso a data da resposta fica escrita ao lado. Sem ela, a assinatura vira uma espera sem fim.

A frase do corredor muda. "O jurídico não deixou" vira "a decisão foi esta, estas pessoas a assinaram, cada uma por este motivo". Antes de pedir mais uma assinatura, pergunte o que só ela responde. Se repetir a pergunta de outra pessoa, é a segunda conferência das doses, com a resposta já na cabeça.

## No código, o dono ajuda em uma empresa e quase some em outra comunidade
Programas permitem medir a posse de um modo que projetos comuns não permitem: dá para contar quem mudou cada arquivo. Christian Bird e colegas fizeram isso no Windows Vista e no Windows 7. Chamaram de colaboradora menor quem tinha menos de 5% das mudanças de um componente [@bird2011, p. 3]. Componentes com muitas colaboradoras menores falhavam mais, mesmo depois de descontar tamanho, complexidade e quantidade de mudanças. Ter uma dona principal forte também ajudava, com efeito mais fraco [@bird2011, p. 7].

A história poderia parar aí, e muita palestra para. Em 2014, Foucault, Falleri e Blanc repetiram o estudo em sete projetos de software livre. A relação foi fraca: no melhor caso, menos da metade dos projetos mostrou correlação significativa, e o **tamanho** do módulo explicava bem mais [@foucault2014, resumo]. No ano seguinte, uma equipe da Microsoft refez a análise em quatro produtos da empresa e voltou a encontrar a ligação [@greiler2015, p. 1].

| Estudo | Onde | A posse importa? |
|---|---|---|
| Bird e outros, 2011 | Dois sistemas da Microsoft | Sim, sobretudo o número de colaboradoras menores |
| Foucault e outros, 2014 | Sete projetos livres em Java | Pouco; o tamanho pesa mais |
| Greiler e outros, 2015 | Quatro produtos da Microsoft | Sim |

O padrão sugere que a posse depende do ambiente. Dentro de uma empresa, com prazos e equipes fixas, a pessoa que passa por um componente sem conhecê-lo deixa defeitos. Em projetos livres, poucas pessoas fazem quase tudo, e há pouca variação para comparar. É o que a segunda equipe propõe [@foucault2014, resumo].

Para o seu quadro, a lição é de método. Todos os três são estudos de observação, e medem **quem mexeu**, que é o R, e não quem respondia. Quem cita essa pesquisa para defender um A por componente está dando um passo a mais do que os dados.

## Quando o A serve de para-choque
Madeleine Clare Elish estudou acidentes em que uma pessoa levou a culpa por um sistema que ela mal controlava. Ela deu ao padrão o nome de **zona de deformação moral**. Em um carro, a zona de deformação absorve o impacto para proteger quem está dentro. Em um sistema automatizado, a pessoa mais próxima absorve a responsabilidade, e o que fica protegido é o sistema [@elish2019, p. 40-41]. Um dos casos é o acidente nuclear de Three Mile Island, em que as primeiras notícias falaram em erro dos operadores, e só depois os defeitos do painel entraram na conta [@elish2019, p. 43-45].

Uma linha de RACI pode fabricar uma zona dessas em dez segundos. Os sinais são três: a pessoa com o A não escolheu o prazo, não pode parar o trabalho e só foi avisada no fim.

O assunto ficou mais urgente com os agentes de inteligência artificial. É tentador escrever "R: agente; A: Marta" e considerar o risco resolvido. Um levantamento com 885 gerentes de produto da Microsoft, feito em parte por gente da própria empresa, trouxe no próprio título a frase de uma das pessoas ouvidas: a responsabilidade não deve ser delegada a quem não é humano [@ulloa2025, p. 1]. O princípio é bom, e incompleto. Se o agente faz duzentas mudanças por dia, Marta não consegue examinar nenhuma. O A existe, tem nome de gente, e é um para-choque.

A pergunta que corrige a linha é a mesma do primeiro teste desta aula, com uma conta ao lado: *quantas ações por dia Marta consegue examinar de verdade?* Se a resposta for vinte, o agente faz vinte, ou alguém desenha uma verificação que não dependa de Marta. O orçamento do que uma pessoa consegue revisar é o que limita o R, e não o contrário.

## Quem perde com o quadro
- **Quem organiza sem letra.** Alguém marca a oficina, cobra as respostas, atualiza a lista de substituições. Esse trabalho raramente tem linha. Se tiver, faça a conta de quem o recebe, com a pesquisa de Babcock e colegas em mente [@babcock2017, p. 733].
- **Quem tem o R e discorda.** O quadro diz que ela executa. Não diz o que ela faz quando acha que a decisão está errada. Escreva a saída: a quem recorre, e se o trabalho para enquanto isso.
- **Quem recebe a consequência.** Pacientes, estudantes, famílias e clientes costumam aparecer como I, quando aparecem.
- **Quem chegou depois.** O quadro foi negociado por gente que já saiu. A pessoa nova recebe as letras como se fossem lei da natureza. Uma data de validade na folha dá a ela o direito de perguntar.
- **Quem ficou com a batata quente.** Se a mesma área recebe toda linha difícil, há uma relação de força, e uma planilha neutra ajuda a escondê-la.

## Quando não fazer um RACI
Cinco pessoas na mesma sala não precisam de tabela. Uma emergência não espera por ela; ali vale o papel combinado antes, como em [aula:incidente]. Um projeto de exploração, em que ninguém sabe ainda que decisões virão, muda depressa demais para um quadro fixo, e uma lista de três decisões da semana serve melhor.

E há um caso em que ele faz mal: quando o problema é de confiança. Se duas diretoras não se falam, um quadro dá a cada uma um documento para usar contra a outra. A conversa vem primeiro. Se ela não acontecer, a pergunta sobe, como mostra [aula:discordar].

# agora
## Para usar na segunda-feira: consertar um quadro que já existe
A maioria das equipes não parte do zero. Há um quadro em alguma pasta, feito no início do projeto. Estes quarenta e cinco minutos dizem se ele ainda serve.

1. **Escolha as cinco linhas que mais importam (5 min).** As que têm prazo público, dinheiro ou dados pessoais.
2. **Pergunte a três pessoas, em separado, quem decide cada uma (10 min).** Compare com o quadro. Duas comparações interessam: as pessoas entre si, e as pessoas com o papel.
3. **Leia as duas frases (5 min).** "Pode dizer sim ou não sem pedir licença." "Se falhar, é quem vai explicar." Marque as linhas em que só uma é verdadeira.
4. **Procure o nome que falta (5 min).** Quem substitui? A pessoa ainda trabalha aqui? Ela sabe que tem a letra?
5. **Some os A por pessoa, contando os outros projetos (5 min).**
6. **Conserte uma linha só (10 min).** A que tem mais desacordo. Leve às pessoas certas uma pergunta escrita, com data para responder.
7. **Escreva a validade (5 min).** Uma data e um nome: até quando o quadro vale e quem o relê.

O passo 6 pede disciplina. A vontade é refazer o quadro inteiro. Uma linha consertada nesta semana ensina mais do que quinze revisadas em uma reunião no mês que vem.

::: exemplo A mensagem que abre a conversa
"Oi, Aline e Caio. Perguntei a quatro pessoas quem decide mudanças no formulário, e as respostas se dividiram entre vocês dois. Ninguém errou: a gente nunca combinou. Proposta: a Aline decide as perguntas, porque responde às famílias; o Caio decide o prazo da mudança, porque sabe o que quebra. Se até quinta ninguém propuser outra coisa, escrevo assim no quadro, e a gente relê em 30 dias."
:::

A mensagem faz quatro coisas: mostra o fato sem acusar, divide a decisão em duas, propõe em vez de perguntar no vazio e diz o que vale o silêncio. O caso é fictício.

## A semana seguinte, em minutos
O conserto de 45 minutos é a segunda-feira. O resto da semana troca as letras por palavras, acha a porta por onde os pedidos entram e prepara uma passagem.

| Dia | O que fazer | Minutos | O que fica |
|---|---|---|---|
| Segunda | O conserto acima, com cinco linhas | 45 | Uma linha resolvida |
| Terça | Reescrever as cinco linhas com verbos; ler em voz alta para alguém de fora | 25 | O quadro em palavras |
| Quarta | Listar os últimos dez pedidos e por onde cada um entrou | 20 | A porta combinada, em uma frase |
| Quinta | Preencher a folha de passagem de um trabalho que vai mudar de mãos, junto com quem recebe | 40 | Sete linhas, e o que foi devolvido |
| Sexta | Pedir a cada pessoa com "responde" que confirme, por escrito | 15 | As confirmações, com data |

São 145 minutos. Se só houver uma hora, faça a segunda e a sexta: sem o sim de cada pessoa, o resto é redação.

## O contrato de papéis, em branco
Copie. Uma linha por decisão, até dez linhas, com papéis no alto e nomes na lista ao lado.

| Decisão ou entrega | Quem pede | Quem desenha | Quem dá o sim | Quem constrói | Quem atende depois | Quem é avisada, e por onde |
|---|---|---|---|---|---|---|
| | | | | | | |
| | | | | | | |

E as quatro linhas de baixo, que valem tanto quanto a tabela:

- **Pedido novo entra por:** ____
- **Vale até:** ____ **Quem relê:** ____
- **Sem dono, de propósito:** ____ **até o dia** ____ **, e quem resolve é** ____
- **Se não houver resposta em** ____ **dias úteis, a dúvida sobe para:** ____

A última linha se combina antes de haver um caso. Com a regra escrita, levar a dúvida para cima deixa de soar como queixa, e [aula:escalar2] mostra como dizer isso.

## Exercícios, do primeiro ao que caberia em uma qualificação
::: exercicio 1. Decisão ou tarefa?
Separe: (a) migrar os cadastros antigos; (b) aceitar que os cadastros migrados estão corretos; (c) escrever o manual; (d) desligar o sistema antigo; (e) avisar as escolas vizinhas. Quais merecem linha própria com A?
:::

::: solucao
Decisões claras: (b) e (d). As duas dizem sim ou não a algo que custa caro desfazer. A tarefa (a) alimenta (b), e quem migra não deveria ser a única pessoa a aceitar.

(c) é tarefa; vira decisão se o manual precisar de aprovação. (e) parece tarefa e esconde uma decisão: **o que** dizer e **quando**. Se a resposta for polêmica, dê uma linha a ela.
:::

::: exercicio 2. Território ou batata quente?
Em um projeto de prontuário eletrônico, três áreas disputam o A de "definir a tela inicial" e nenhuma aceita o A de "conferir alergias importadas do sistema antigo". Que conversa você abre em cada caso?
:::

::: solucao
A primeira é disputa por território. Pergunte o que cada área perde se a tela ficar com outra. Se a resposta for "nossos avisos somem", garanta os avisos e deixe um A só.

A segunda é batata quente: muito trabalho e um erro que pode ferir alguém. Pergunte o que faria alguém aceitar. Provavelmente tempo, acesso aos dois sistemas e uma segunda pessoa para conferir por amostra. Enquanto ninguém aceita, a linha pertence a quem está acima, e a importação não entra no ar.

As duas linhas têm pesos muito diferentes. Se a reunião gastar quarenta minutos na tela e cinco nas alergias, diga isso em voz alta.
:::

::: exercicio 3. O quadro cabe?
Há seis decisões. $d_1$ e $d_2$ só podem ficar com Ana. $d_3$ pode ficar com Ana ou Bento. $d_4$, só com Bento. $d_5$ pode ficar com Bento ou Clara. $d_6$ pode ficar com qualquer uma das três pessoas. Com limite de dois A por pessoa, o quadro cabe? E se Bento sair de licença?
:::

::: solucao
Cabe. Ana fica com $d_1$ e $d_2$. Bento, com $d_3$ e $d_4$. Clara, com $d_5$ e $d_6$.

Sem Bento, não cabe, por dois motivos. $d_4$ fica sem ninguém: o grupo $\{d_4\}$ tem uma decisão e zero pessoas. E o grupo $\{d_1, d_2, d_3\}$ depende só de Ana, com três decisões para um limite de duas.

As saídas saem dos próprios grupos. É preciso preparar alguém para $d_4$ **e** alguém além de Ana para uma das outras três. Contratar uma pessoa que só saiba fazer $d_5$ não resolve nada.
:::

::: exercicio 4. A conta da equipe
No exemplo do resultado dividido por igual, com custo $a_i^2/2$, quanto cada pessoa se esforça em um grupo de cinco? Que fração do ganho máximo o grupo alcança? O que muda se uma pessoa receber o resultado inteiro e as outras quatro, nada?
:::

::: solucao
Cada uma recebe um quinto do que produz e escolhe esforço $1/5$. A fração é $(2 \cdot 5 - 1)/25 = 9/25 = 36\%$.

Se uma pessoa recebe tudo, ela se esforça 1 e as outras, 0. O resultado é 1, o custo é $1/2$, e o ganho é $1/2$. O máximo do grupo é $5/2$. A fração cai para **20%**.

Pôr toda a consequência em uma pessoa, sem mudar mais nada, ficou **pior** do que dividir. O A só ajuda quando vem com meios de mobilizar as outras: ver o trabalho, cobrar, remover obstáculos, reconhecer. O modelo não tem nada disso, e é por isso que ele condena a letra sozinha.
:::

::: exercicio 5. Congruência
Num projeto, $C_R$ mostra que sete pares de pessoas dependem uns dos outros. As conversas registradas cobrem três deles e mais quatro pares sem dependência. Qual a congruência? Que decisões você tomaria?
:::

::: solucao
A congruência é $3/7 \approx 43\%$. Os quatro pares extras não entram na conta: a medida pergunta que parte da necessidade foi atendida, e não quanta conversa existe.

Há dois movimentos. Nos quatro pares que faltam, comece pelos de maior peso e crie um C ou um canal direto. Nos quatro pares que conversam sem dependência aparente, **não** corte logo. A dependência pode ser de um tipo que os arquivos não mostram, como ensinar alguém. Pergunte.
:::

::: exercicio 6. Duas portas para um pedido
Uma cooperativa de catadores quer um aviso quando o caminhão atrasa. O presidente pediu à técnica Luana, no corredor, e também abriu um pedido à equipe de sistemas. Luana fez uma versão em uma noite, com um assistente, e doze pessoas já usam. A equipe de sistemas marcou o início para daqui a três semanas. Escreva o contrato de papéis em palavras, com três linhas, a mensagem que você, gerente, manda a Luana e a pergunta que faz ao presidente.
:::

::: solucao
Um quadro possível. **Escolher o desenho:** gerência responde, sistemas faz, Luana é ouvida, porque sabe o que doze pessoas usam. **Construir:** sistemas responde e faz, Luana é ouvida. **Manter a versão atual até a troca:** Luana responde e faz, por três semanas, com horas no plano dela.

A Luana: "A sua versão já ajuda doze pessoas, e ela fica no ar até a nova chegar. Preciso que você mostre à equipe de sistemas o que aprendeu, na quinta. O que sai da sua semana para isso caber?". Ao presidente: "Quando você pede algo a duas pessoas, qual das duas respostas vale?".

**Correção, de 0 a 5.** Há um só "responde" por linha (1). Luana é ouvida antes da escolha, e não avisada depois (1). Alguém responde pela versão que já está em uso (1). A mensagem reconhece o que foi feito e trata das horas (1). A pergunta ao presidente aponta a porta, e não a culpa (1). Tire dois pontos de quem desliga a versão de Luana sem perguntar às doze pessoas.
:::

::: exercicio 6. Questão de qualificação
Uma rede pública fictícia de 40 clínicas vai trocar o sistema de agendamento. São três organizações: a secretaria de saúde, uma empresa contratada e a associação das clínicas. O quadro tem 22 decisões. Estes são os fatos:

- 14 dos 22 A estão com a diretora de tecnologia da secretaria. Ela tem A em mais dois projetos.
- "Declarar uma clínica pronta para migrar" tem A na empresa contratada. O contrato paga por clínica migrada.
- Em entrevistas separadas, 9 de 12 pessoas acertaram quem aprova o cronograma. Sobre quem pode **parar** uma migração em andamento, houve cinco respostas diferentes.
- As recepcionistas, que vão usar o sistema, aparecem como I em todas as linhas.
- As três clínicas-piloto migraram sem incidente. As três foram escolhidas por serem as mais organizadas.
- A associação propõe que cada clínica responda, inteira, pela própria migração, como no caso do pronto-socorro.

Diga se o quadro deve ser aprovado, o que muda antes da quarta clínica e como você responderia à associação.
:::

::: solucao
**O quadro não deve ser aprovado como está.** Cinco observações sustentam a resposta, e a ordem importa.

*Primeira: o conflito de interesse.* Quem recebe por clínica migrada não pode ser quem declara a clínica pronta. Não é suspeita sobre a empresa; é o mesmo problema do semáforo da Copa, em que a cor vinha de quem executava. A empresa pode ter o R e apresentar a prova. O A fica com alguém da secretaria ou da clínica, que confere por amostra. A regra federal de separar quem faz de quem aceita aponta na mesma direção [@decreto11246, arts. 12 e 25].

*Segunda: parar é a decisão mais urgente e a menos conhecida.* Cinco respostas em doze entrevistas, em uma decisão que se toma em minutos. Ela precisa de um nome por turno, na própria clínica, e de uma regra para a dúvida.

*Terceira: 14 letras em uma pessoa.* O teorema da capacidade ajuda a perguntar **por que** só ela pode. Se for por lei, falta gente. Se for por costume, delegue as locais e deixe com ela as que afetam as 40 clínicas.

*Quarta: as recepcionistas.* Elas sabem o que acontece às sete da manhã com vinte pessoas na fila. Isso muda decisões, e portanto é C, com tempo pago para participar.

*Quinta: o piloto prova pouco.* Três sucessos nas clínicas mais organizadas dizem quase nada sobre as outras 37. A quarta clínica deveria ser uma das difíceis.

**À associação**, uma resposta honesta reconhece o mérito. As condições do pronto-socorro existem dentro de cada clínica: grupo pequeno, trabalho visível, tarefa inteira. Faltam em um ponto: o retorno não vem em horas, e a falha de uma clínica pode corromper dados de todas. Uma combinação defensável é a clínica responder pela **própria** migração, inclusive com poder de parar, e a secretaria responder pelo que é comum: formato dos dados, ordem das clínicas, contrato.

**Outra resposta defensável** aprova o quadro por 30 dias, com três mudanças imediatas (quem declara pronta, quem para, prazo de revisão), porque o atraso também custa, por exemplo se o sistema antigo ficar sem suporte. Perde pontos quem aprovar sem tocar no conflito de interesse.

**Critérios de correção** (10 pontos): conflito de interesse identificado e resolvido, 3; decisão de parar, com nome e regra, 2; concentração tratada como pergunta, e não como defeito, 1; recepcionistas, 1; crítica à amostra do piloto, 1; resposta à associação que use as condições do estudo, e não só a conclusão, 2.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Perguntar "quem decide?" em separado, antes de montar o quadro, reduz o desacordo mais do que montar o quadro direto em reunião?

**Método.** Reúna de 16 a 24 equipes de projeto, em uma universidade ou em empresas parceiras. Sorteie metade para cada jeito. Todas recebem o mesmo tempo total e o mesmo modelo.

**Dado.** Meça o acordo com o índice desta aula, em dez decisões por equipe, em três momentos: antes, uma semana depois e oito semanas depois. Na oitava semana, peça também o caso mais recente em que uma decisão atrasou, e peça a alguém de fora que classifique a causa sem saber o grupo.

**Análise.** Compare a mudança média entre os grupos, com intervalo de confiança, tratando a **equipe** como unidade, e não a pessoa. Com vinte equipes, só um efeito grande vai aparecer com clareza. Diga isso antes de começar.

**Ameaças.** Perguntar já é intervir: medir o acordo antes ensina o outro grupo a conversar. Uma saída é medir "antes" em só metade das equipes de cada lado. As equipes que aceitam participar podem ser as mais organizadas. E acordo maior não é projeto melhor; para isso, o estudo precisaria ser muito maior.

**Ética.** As respostas mostram quem não sabe quem manda. Devolva às equipes o desacordo por decisão, nunca por pessoa.

# lembrar
## O que está provado, o que é medido e o que é opinião
| Afirmação | Que tipo de apoio tem |
|---|---|
| Se há mais decisões do que vagas em um grupo de pessoas, o quadro não cabe | Provado, com limite e lista de quem pode |
| Dividir o resultado exatamente enfraquece o esforço | Provado sob hipóteses fortes [@holmstrom1982] |
| Papel confuso anda junto com desempenho um pouco pior | Medido; correlação de -0,21 [@tubre2000] |
| Pedir a alguém pelo nome aumenta a chance de a pessoa agir | Medido em laboratório, com quem pede escolhendo a quem pedir [@babcock2017, p. 733] |
| Quando a responsabilidade é dividida por paciente, e não por função, a fila anda mais depressa | Um hospital, com antes e depois [@valentine2015, p. 418] |
| Posse clara do código reduz falhas | Confirmado em uma empresa, fraco em projetos livres [@greiler2015; @foucault2014] |
| Grupos disputam áreas para se sentir seguros e evitam as que só dão trabalho | Teoria e entrevistas [@kwan2017, p. 46, 74] |
| Um RACI melhora o resultado do projeto | Sem estudo comparativo encontrado |
| Uma linha deve ter no máximo quatro ou cinco nomes | Palpite desta aula |

Os verbos no lugar das letras, a folha de sete linhas, o sim em três formas e a porta única dos pedidos são prática da autora. Funcionaram em mais de um lugar, e nenhum estudo que achamos os testou.

## Quatro perguntas em aberto
::: aberto O quadro faz diferença, ou a conversa que o produz?
Huwyler registra que falta evidência, em várias organizações, sobre o efeito das matrizes [@huwyler2026, p. 4-5]. **Pergunta:** equipes que recebem um quadro pronto e equipes que o constroem têm o mesmo ganho? **Método:** sorteio entre as duas formas, com o mesmo conteúdo final. **Dado:** acordo entre as pessoas e atraso em decisões reais. **Ameaça:** o quadro construído pela equipe sai diferente, e fica difícil separar forma e conteúdo.
:::

::: aberto Quando a responsabilidade coletiva supera a individual?
Valentine e Edmondson pedem estudos com outros desenhos e lugares [@valentine2015, p. 420]. **Pergunta:** o ganho depende do tamanho do grupo, da visibilidade do trabalho ou da rapidez do retorno? **Método:** comparar unidades de uma mesma rede que mudaram em datas diferentes. **Dado:** tempo e erro por caso, antes e depois. **Ameaça:** as unidades que mudam primeiro costumam ser as que estavam piores, e a melhora pode ser um retorno à média.
:::

::: aberto O que é responder por um agente que faz mais do que se consegue ler?
O levantamento com gerentes de produto mostra o princípio, e não a prática [@ulloa2025, p. 1]. **Pergunta:** a partir de quantas ações por dia a revisão humana deixa de achar erros? **Método:** plantar erros conhecidos em uma fila de mudanças e variar o volume. **Dado:** fração de erros encontrados por volume. **Ameaça:** quem sabe que há erros plantados procura mais do que no trabalho real.
:::

::: aberto Quem fica com as letras sem prestígio?
O experimento de Babcock e colegas foi feito com estudantes [@babcock2017, p. 717]. **Pergunta:** em quadros reais, os R de tarefas de apoio se concentram em algum grupo? **Método:** analisar quadros arquivados, com autorização, e classificar as linhas por visibilidade para a carreira. **Dado:** letras por pessoa e características autodeclaradas. **Ameaça:** o quadro registra o que foi combinado, e o trabalho invisível, por definição, não está nele. **Cuidado:** os dados são pessoais e sensíveis; sem anonimato e consentimento, não se faz.
:::

## O que faria esta aula mudar de conselho
A aula recomenda perguntar em separado, pôr um A por linha e dizer a quem a pessoa presta contas. Três achados fariam rever isso.

- Um estudo com sorteio em que o quadro montado direto em reunião funcionasse tão bem quanto o que começa pela pergunta. O passo mais trabalhoso perderia o motivo.
- Mais casos como o do pronto-socorro, em trabalho de projeto. A regra passaria de "uma pessoa" para "um grupo pequeno com fronteira, e uma pessoa que atende o telefone".
- Evidência de que nomear uma pessoa faz as outras se retraírem. O experimento citado mostra que quem é chamado age mais e quem não é chamado age pouco [@babcock2017, p. 733]. Se em projetos o segundo efeito pesar mais do que o primeiro, o A estará custando caro.

## Uma frase para levar
Um quadro de responsabilidades é uma fotografia de um acordo. Se o acordo não existe, a foto sai nítida e mostra uma sala vazia. Comece pela pergunta que os autores de 1959 fizeram, e que os auditores de 2016 precisaram repetir: *quem está fazendo o quê, hoje?*
