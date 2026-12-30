# ideia
## Um arquétipo descreve um trabalho, e não um tipo de gente
Na primeira passada, quatro palavras resolveram o caso de Dandara. Antes de confiar nelas para decidir cargo, avaliação ou contratação, vale saber de onde vieram e o que conseguem sustentar.

Will Larson, que publicou a lista, conta que ela nasceu de conversas. Quanto mais gente ele ouvia sobre o trabalho em nível staff, mais os relatos se agrupavam em quatro padrões [@larson2021]. A página não diz quantas pessoas foram ouvidas. O livro que saiu dela diz um pouco mais: mais de uma dúzia de entrevistas, somadas à experiência do autor como gestor que promove e contrata nesse nível [@larson2020, prefácio e "Overview"]. Catorze relatos foram impressos, de empresas de tecnologia. Nos capítulos lidos, não achamos como as pessoas foram escolhidas nem que critério separou um grupo do outro. Ele avisa que a classificação procura ser mais útil do que completa. Portanto, o que temos é uma síntese honesta de praticante. Não é o resultado de um estudo com método declarado, e esta aula vai tratá-la assim.

Os quatro padrões diferem em mais do que o nome.

| | Tech lead | Architect | Solver | Right hand |
|---|---|---|---|---|
| Pergunta que responde | Como este time entrega? | Para onde vai este domínio? | Como sair deste problema? | O que a diretoria não está conseguindo ver? |
| Com quem trabalha | As mesmas pessoas, por anos | As mesmas pessoas, por anos | Quem estiver perto do problema | Quem a diretoria indicar |
| De onde vem a prioridade | Do time e do produto | Do domínio | Da liderança, já decidida | Da pessoa que lidera |
| Quando termina | Quando o time troca de guia | Quando o domínio perde importância | Quando o problema está contido | No próximo incêndio |
| O que costuma doer | Programar cada vez menos | Ser esquecida quando tudo vai bem | Deixar para outros a manutenção | Nunca ver o fim |

As três primeiras perguntas da tabela são redação desta aula. As linhas sobre convivência, término e desconforto resumem o que Larson relata: tech lead e architect passam anos com as mesmas pessoas e os mesmos problemas; solver e right hand pulam de um incêndio a outro, com relações mais passageiras [@larson2021].

::: definicao Liderança técnica sem chefia, nesta aula
O trabalho de mudar o que outras pessoas decidem ou conseguem fazer, por meio de conhecimento técnico, sem o poder de contratar, avaliar ou demitir. O **nível** (staff, principal) diz até onde esse efeito precisa chegar. O **papel** (tech lead, architect, solver, right hand) diz por qual caminho ele chega. A **autoridade** diz quem aceita que seja você.
:::

São três coisas separadas, e a confusão entre elas explica boa parte das frustrações. Uma pessoa pode ter o nível sem papel definido, o papel sem o nível, ou os dois sem que ninguém reconheça a autoridade. O próprio Larson diz que se encontra gente fora do nível staff agindo conforme cada um dos arquétipos, e que o nível é o encontro de papel, comportamento, impacto e reconhecimento [@larson2021].

## A ideia já existia em 1980, com cinco papéis
Quarenta anos antes, em laboratórios de pesquisa e desenvolvimento, Edward Roberts e Alan Fusfeld fizeram uma pergunta parecida. Que trabalhos precisam acontecer para que uma ideia técnica vire produto? A resposta foi uma lista de cinco **funções críticas**, quase sempre informais e quase nunca escritas na descrição do cargo [@roberts1980, p. 8-10]:

1. **Gerar ideias**: juntar informação de mercado e de tecnologia e tirar dela uma solução nova.
2. **Empreender por dentro**, ou ser campeã de uma ideia: propor, insistir e demonstrar, mesmo que a ideia seja de outra pessoa.
3. **Conduzir o projeto**: planejar e coordenar gente e atividades diferentes.
4. **Vigiar a porta** (em inglês, *gatekeeping*): recolher o que acontece fora e fazer a notícia chegar a quem precisa.
5. **Patrocinar e orientar**: proteger o projeto, abrir acesso a quem decide e formar pessoas menos experientes.

O texto acrescenta três avisos que a versão de quatro arquétipos deixou pelo caminho. Um projeto pode precisar de várias pessoas na mesma função. Uma pessoa pode exercer mais de uma. E as funções de cada pessoa mudam ao longo da carreira [@roberts1980, p. 9].

::: limite De onde saem os números de 1980
Roberts e Fusfeld afirmam que entre 70% e 80% do esforço técnico é solução rotineira de problemas, e que os 20% a 30% restantes, onde moram as cinco funções, fazem a diferença [@roberts1980, p. 10]. A base são milhares de perfis reunidos em trabalhos com empresas. O texto não traz tabela que permita refazer a conta. Além disso, o questionário usado pertencia à consultoria de que Fusfeld era diretor [@roberts1980, p. 1 e 32]. Tome a proporção como estimativa de quem tinha interesse na ideia, e a lista de funções como a parte mais durável do texto.
:::

Comparar as duas listas mostra o que cada uma enxerga.

```svg alt="À esquerda, cinco funções de 1980; à direita, os quatro arquétipos de 2021. Setas ligam gerar ideias a solver, conduzir o projeto a tech lead, vigiar a porta a architect e patrocinar a right hand; defender a ideia fica sem par, em tracejado" legenda="Siga as setas da esquerda para a direita. A correspondência é uma leitura desta aula. Defender uma ideia nova até ela ser aceita não virou arquétipo: a lista de quatro não tem nome para isso."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><text x="87" y="24" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">1980</text><text x="313" y="24" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="700">2021</text><rect x="10" y="38" width="154" height="38" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="87" y="62" font-size="15" text-anchor="middle" fill="#e6edf3">Gerar ideias</text><rect x="10" y="88" width="154" height="38" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="7 5"/><text x="87" y="112" font-size="15" text-anchor="middle" fill="#e6edf3">Defender a ideia</text><rect x="10" y="138" width="154" height="38" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="87" y="162" font-size="15" text-anchor="middle" fill="#e6edf3">Conduzir o projeto</text><rect x="10" y="188" width="154" height="38" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="87" y="212" font-size="15" text-anchor="middle" fill="#e6edf3">Vigiar a porta</text><rect x="10" y="238" width="154" height="38" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="87" y="262" font-size="15" text-anchor="middle" fill="#e6edf3">Patrocinar</text><rect x="246" y="38" width="144" height="38" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="318" y="62" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Solver</text><path d="M166 57H234" stroke="#6aaeff" stroke-width="3" fill="none"/><path d="M232 51l12 6l-12 6z" fill="#6aaeff"/><rect x="246" y="138" width="144" height="38" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="318" y="162" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Tech lead</text><path d="M166 157H234" stroke="#facc15" stroke-width="3" fill="none"/><path d="M232 151l12 6l-12 6z" fill="#facc15"/><rect x="246" y="188" width="144" height="38" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="318" y="212" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Architect</text><path d="M166 207H234" stroke="#34d399" stroke-width="3" fill="none"/><path d="M232 201l12 6l-12 6z" fill="#34d399"/><rect x="246" y="238" width="144" height="38" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="318" y="262" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Right hand</text><path d="M166 257H234" stroke="#c084fc" stroke-width="3" fill="none"/><path d="M232 251l12 6l-12 6z" fill="#c084fc"/><text x="246" y="112" font-size="15" text-anchor="start" fill="#a9b7c6">sem par</text></svg>
```

A ligação não é perfeita, e o que sobra ensina. Em 1980, defender uma ideia até ela ser aceita tinha nome próprio. Em 2021, o trabalho ficou espalhado. Se ninguém na sua empresa defende propostas alheias, a lista de quatro não vai acusar a falta. A de cinco acusa.

Há ainda uma frase de Roberts e Fusfeld que antecipa a conversa atual sobre carreira. Para eles, a "escada dupla", uma para gestão e outra para técnica, simplifica demais; as cinco funções pedem várias escadas [@roberts1980, p. 26]. A história da escada dupla, com o que a pesquisa achou sobre ela, está em [aula:trilhas2].

## Quem traz notícia de fora, e quando isso atrapalha
A função de vigiar a porta foi a mais medida das cinco, e o resultado contraria a intuição de que ter uma pessoa assim é sempre bom.

Ralph Katz e Michael Tushman acompanharam o laboratório de uma grande empresa dos Estados Unidos. Durante quinze semanas, em dias sorteados, 345 profissionais anotaram com quem conversavam sobre trabalho; a taxa de resposta foi de 93% [@katz1979, p. 10]. Eram 61 projetos. Uma pessoa contava como porteira quando estava no quinto mais comunicativo por dentro **e** por fora ao mesmo tempo [@katz1979, p. 11].

No conjunto, projetos com e sem porteira tiveram desempenho parecido. Separando por tipo de trabalho, apareceram dois efeitos opostos. Nos projetos de **desenvolvimento**, a presença dela andou junto com desempenho melhor (correlação de 0,51). Nos de **pesquisa**, com desempenho pior (−0,47). Nos de serviço técnico, nada [@katz1979, p. 16-17].

A explicação proposta é a língua. Quem desenvolve um produto fala o dialeto da casa, com siglas, sistemas e atalhos próprios. Falta alguém que traduza. Quem pesquisa já fala a mesma língua que colegas de outras instituições, e um intermediário só alonga o caminho [@katz1979, p. 22-23].

Os dados trouxeram um detalhe precioso para quem ocupa esse lugar. Nos projetos de desenvolvimento e de serviço que tinham porteira, a comunicação externa das **outras** pessoas também passou a se associar a bom desempenho, mesmo descontando a parte dela [@katz1979, p. 18-19]. A leitura do estudo é que ela ensina o time a conversar com fora. Essa é a diferença entre ser ponte e ser pedágio.

::: limite Um laboratório, uma nota dada pela chefia
O desempenho veio da avaliação de nove gerentes, o estudo ocorreu em uma só empresa nos anos 1970 e a relação é uma correlação [@katz1979, p. 10 e 14]. Times bons podem atrair gente bem relacionada. O valor do estudo está em mostrar que o mesmo papel pode ajudar ou atrapalhar conforme a tarefa.
:::

## Três jeitos de sair do próprio time
Deborah Ancona e David Caldwell estudaram a mesma fronteira com outra lente: em vez de quanto se conversa com fora, para quê. Foram 409 pessoas de 45 times de produto, em cinco empresas de tecnologia [@ancona1991, p. 9-11]. Da análise saíram três atividades externas:

- **embaixada**: proteger o time, buscar apoio e recursos com quem está acima;
- **coordenação da tarefa**: combinar desenho, prazo e retorno com outros times;
- **exploração**: varrer o ambiente atrás de ideias, em geral.

A embaixada se associou a cumprir prazo e orçamento no começo. A coordenação da tarefa se associou a inovação na avaliação feita ao final, cerca de dois anos depois. A exploração geral se associou a notas **piores** em quase tudo [@ancona1991, p. 13 e 16-17]. E a frequência das conversas explicou menos do que o tipo delas [@ancona1991, p. 21-22].

Traduzindo para os arquétipos, em leitura desta aula: a right hand faz embaixada, a tech lead e a architect coordenam a tarefa, e muita gente em nível staff passa meses explorando. Explorar é agradável, rende boas conversas e, nesse estudo, não apareceu ligado a resultado. O estudo não prova que explorar prejudica. Um time perdido pode explorar mais justamente por estar perdido.

## A arquiteta que decide e a que ensina
O segundo arquétipo carrega uma briga antiga. Em 2003, Martin Fowler descreveu dois animais com o mesmo nome. Um toma todas as decisões importantes, porque acredita que o sistema precisa de uma só cabeça ou que o time não está pronto. O outro programa junto, percebe os problemas cedo e aumenta a capacidade do time de decidir. Daí a regra que Fowler propõe: o valor de quem faz arquitetura diminui com o número de decisões que toma sozinha [@fowler2003].

A frase é boa e é opinião. Ela vale enquanto o time pode aprender a tempo. Quando a decisão é cara de desfazer, precisa sair esta semana e ninguém no time viu algo parecido, uma pessoa experiente decidir pode ser o mais responsável. Fowler abre essa porta ao dizer que uma das tarefas da arquitetura é eliminar o que é irreversível: quanto mais barato voltar atrás, menos decisões precisam subir [@fowler2003].

A dissertação de Manoela Oliveira, na Universidade Federal de Sergipe, mostra como isso aparece no Brasil. Foram 536 respostas, em agosto e setembro de 2018, de pessoas que declaravam ter atuado como arquitetas de software [@oliveira2019, p. 39-41]. Alguns resultados, somando "sempre" e "muitas vezes" [@oliveira2019, p. 45-46]:

| Afirmação | Concordância |
|---|---|
| Penso no impacto das minhas decisões sobre a arquitetura atual | 95,7% |
| Resolvo problemas técnicos | 84,7% |
| Estabeleço decisões arquiteturais | 84,2% |
| Convenço as pessoas interessadas do valor da minha solução | 63,6% |
| Crio documentos que descrevem a arquitetura | 54,8% |
| Gerencio pessoas e equipes | 48,2% |

O trabalho técnico está quase no teto. O que passa por outras pessoas, como convencer e registrar, cai de trinta a quarenta pontos. A autora levanta a hipótese do isolamento [@oliveira2019, p. 49-50]. Repare também no último número: quase metade gerencia pessoas com frequência. No Brasil dessa amostra, liderar "sem chefia" era, muitas vezes, chefiar sem que o cargo dissesse.

::: limite Quem respondeu
Foram 3.232 convites para 536 respostas, a partir de perfis em rede profissional. Nenhuma pessoa trabalhava na região Norte, e 61,6% estavam no Sudeste [@oliveira2019, p. 39 e 44]. São autodeclarações: as pessoas dizem o que fazem, e ninguém conferiu.
:::

## Staff e principal: três empregadores, três escadas
A palavra "principal" não tem definição comum. Três descrições públicas, lidas no mesmo dia, mostram o tamanho da diferença.

| | Página de Larson | GitLab | Governo britânico |
|---|---|---|---|
| O que vem depois de sênior | "Staff-plus", um conjunto de níveis | Staff, depois principal e outros | *Lead*, depois *principal* |
| Papel e nível | A pessoa se encaixa em um dos quatro | Espera-se comportamento dos quatro | Um cargo com lista de habilidades |
| Tech lead | O arquétipo mais comum | Também é um papel dado por projeto | Não aparece com esse nome |
| O que faz o topo | Depende do arquétipo | Amplia o alcance técnico em sua área | Responde pela governança e por fazer a estratégia ser combinada e seguida |
| Fonte | [@larson2021] | [@gitlab2026] | [@ddat2026] |

O contraste entre as duas primeiras colunas é o mais útil. Larson diz que conseguiu encaixar cada pessoa ouvida em uma categoria. O GitLab leu a mesma lista e escreveu outra regra: os arquétipos são padrões de comportamento, e espera-se que toda pessoa nesses níveis mostre algo de todos, com um ou mais em destaque [@gitlab2026]. Uma lista feita para descrever virou, na mesma forma, uma lista de exigências. Quem se candidata precisa saber qual das duas leituras a empresa faz.

O caso britânico mostra outra coisa. Lá, o topo da escada técnica responde por governança, e o cargo costuma ficar no grau 6 do serviço público [@ddat2026]. Liderança técnica com lugar formal na hierarquia existe. A ideia de que ela é sempre informal é um retrato de certas empresas de tecnologia, e não uma lei.

::: exemplo O que perguntar no lugar de "o que é principal aqui?"
Peça três histórias: a última pessoa promovida a esse nível, o que ela tinha feito nos dois anos anteriores e que decisão passou a ser dela depois. A página de carreira diz o que a empresa gostaria. As histórias dizem o que ela reconhece.
:::

## A enfermagem já viveu esta confusão de nomes
Outra profissão passou pelo mesmo caminho, com consequências mais sérias. Em muitos países, a reorganização dos serviços de saúde multiplicou os cargos de enfermagem de prática avançada, que levam a profissional além do cuidado habitual da profissão. Denise Bryant-Lukosius e colegas, no Canadá, listaram seis problemas que atrapalhavam a chegada desses cargos [@bryant2004]. Lidos com os olhos de tecnologia, soam conhecidos:

| Problema na enfermagem | O parente em tecnologia (leitura desta aula) |
|---|---|
| Confusão entre os termos | Staff, principal, especialista e architect usados como sinônimos |
| Papéis e metas mal definidos | "Ela ajuda os times" |
| Cargo pensado para substituir ou apoiar outra profissão | Tech lead como gerente sem salário de gerente |
| Uso de só uma parte do que o cargo permite | Chamar a architect só para aprovar |
| Ambiente que mina o papel | Alcance de três times, meta de um |
| Pouca evidência guiando criação e avaliação | Criar o nível porque a concorrente tem |

A recomendação delas inverte a ordem habitual: começar pela **necessidade de quem é atendido**, definir metas, e só então desenhar o cargo, com avaliação contra as metas combinadas. A maioria das empresas de tecnologia faz o contrário. Cria o título, promove alguém e depois procura o que essa pessoa deveria fazer. Lemos o resumo do artigo, que é de discussão, e não um experimento. O que ele oferece é a experiência de uma área que precisou responder, com pacientes, à pergunta "para que serve este cargo?".

## Vizinhos que se confundem com este assunto
- **Escolher entre gestão e técnica** é uma decisão de carreira: [aula:trilhas2].
- **Conseguir adesão sem mandar** é a mecânica de todos os quatro papéis: [aula:influencia].
- **Mostrar o resultado sem exagero** tem aula própria: [aula:impacto].
- **Começar em um papel novo** também: [aula:noventastaff].
- **Descrever o que se espera em cada nível** é trabalho de matriz: [aula:competencias].

Aqui ficamos com uma pergunta: que forma de liderar o problema de agora pede, e como saber se a escolha está certa.

# imagine
## A caixa acerta na escolha e esconde quem segura a ferramenta
**Onde acerta.** Nenhuma ferramenta é superior, e o problema decide qual sai da caixa. É o ponto central da aula, e ele contraria o hábito de tratar architect como degrau acima de tech lead.

**Onde engana.** A chave não aprende a ser lupa. Pessoas aprendem. Roberts e Fusfeld descrevem carreiras inteiras em que a mesma pessoa começa resolvendo problemas, passa a trazer notícia de fora, depois conduz projetos e termina patrocinando os de outras [@roberts1980, p. 21-24]. Quem se define como "sou solver" pode estar descrevendo a última tarefa, e não a si.

**O que esconde.** Alguém abre a caixa e escolhe. Na maioria das empresas, essa mão é a de uma diretoria, e o papel de Dandara depende tanto do cano quanto de quem percebeu o vazamento. Um cano que vaza na casa de quem reclama pouco fica sem chave por muito tempo.

# preveja
## Cinco previsões que costumam falhar
A conta das 10 semanas se confere em um minuto. As previsões sobre **pessoas** nesses papéis erram com mais frequência, e quatro das cinco abaixo têm estudo por trás.

### "O cargo mostra quem decide"
Klara Borowa e colegas, da Universidade de Tecnologia de Varsóvia, perguntaram a 54 profissionais quem toma as decisões de arquitetura no time. Dezesseis tinham arquiteta ou arquiteto formal. Vinte e um disseram que uma pessoa arquiteta participa das decisões com frequência ou sempre [@borowa2026, p. 7-8]. A diferença são pessoas que todo mundo trata como arquitetas e que não têm o cargo.

Nas entrevistas, o papel aparece como algo que se veste e se tira: a pessoa mais experiente no projeto assume a arquitetura na fase de desenho e depois volta a desenvolver [@borowa2026, p. 10-11]. A amostra é pequena e quase toda europeia, e o próprio texto reconhece isso [@borowa2026, p. 14]. Serve como alerta: ao procurar quem lidera a técnica, pergunte a três pessoas quem elas consultam. O organograma responde outra coisa.

### "Se eu compartilho a liderança, o time percebe"
A tese de Narallynne Araújo, na Universidade Federal de Campina Grande, comparou o que dizem líderes e não líderes. No estudo de caso, com dois times, quem liderava via a liderança como propriedade do grupo. Quem não liderava a via como individual e hierárquica [@araujo2025, p. 33-37]. A segunda etapa foi um questionário com 111 respostas válidas no Brasil, 35 de líderes e 76 de não líderes; entre os líderes, 24 se declaravam tech leads [@araujo2025, p. 53 e 56].

Leve isso a sério se você ocupa o papel. A frase "aqui todo mundo decide" pode ser sincera e, ao mesmo tempo, falsa para quem ouve. O teste não é perguntar se o time concorda. É contar, nas últimas dez decisões, quantas ficaram diferentes do que você propôs.

### "A melhor é a que mais produz"
Alexander Oettl estudou 149 cientistas da imunologia que morreram e olhou o que aconteceu com as pessoas que escreviam com eles. Dividiu os mortos por dois critérios: produtividade própria e ajuda dada a outras pessoas, medida pelos agradecimentos em artigos [@oettl2012, p. 1126-1127].

```svg alt="Barras: a morte de quem produzia e ajudava reduz a produção dos coautores em 16 por cento; de quem ajudava muito, em 14 por cento; de quem produzia sem ajudar, sem efeito distinguível de zero" legenda="O comprimento é a queda na produção dos coautores, ponderada pelo impacto da revista, em comparação com a morte de quem não se destacava em nada. A barra tracejada não se distingue de zero."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="16" y="26" font-size="15" text-anchor="start" fill="#a9b7c6">Queda na produção de quem ficou</text><text x="16" y="56" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Produzia e ajudava</text><rect x="16" y="64" width="288" height="22" rx="4" fill="#34d399"/><text x="314" y="81" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">16%</text><text x="16" y="118" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Ajudava muito</text><rect x="16" y="126" width="252" height="22" rx="4" fill="#facc15"/><text x="278" y="143" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">14%</text><text x="16" y="180" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Produzia, quase não ajudava</text><rect x="16" y="188" width="40" height="22" rx="4" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="5 4"/><text x="68" y="205" font-size="15" text-anchor="start" fill="#e6edf3">não se distingue de zero</text></svg>
```

Quando morria alguém produtivo e prestativo, a produção de quem ficava caía 16% em relação ao grupo de comparação. Quando morria alguém prestativo e menos produtivo, 14%. Quando morria alguém muito produtivo que quase não ajudava, o efeito não se distinguia de zero [@oettl2012, p. 1132]. A queda foi de qualidade, e não de quantidade. E a ajuda que mais pesou foi a crítica e o conselho, acima do acesso a material ou do trabalho técnico [@oettl2012, p. 1122].

::: limite Da imunologia ao software há uma distância
São coautorias acadêmicas, e agradecimento mede ajuda e também prestígio, como o autor admite [@oettl2012, p. 1126]. O desenho é forte para causalidade, porque quase ninguém escolhe a data de morrer. A ponte para times de software é inferência desta aula.
:::

Para quem avalia pessoas em nível staff, a consequência é direta: duas com a mesma lista de entregas podem deixar buracos muito diferentes ao sair.

### "Quem faz o trabalho de ligação será reconhecida"
Há um conjunto de tarefas que salva projetos e raramente promove: receber quem chega, perceber que dois times entenderam coisas diferentes, escrever a ata. A parte sobre o que dá errado volta a isso com dados. Por enquanto, guarde a previsão errada: supor que, por ser importante, o trabalho será visto.

### "O papel de hoje serve para o próximo trimestre"
Esta não tem estudo que conheçamos. Ela sai do próprio caso. Dandara foi solver porque a integração caía. No dia em que ela para de cair, o papel acaba, e a pessoa continua se apresentando do mesmo jeito porque foi assim que ganhou respeito. O hábito é compreensível. O remédio é escrever a data de fim no começo, como mostra a próxima parte.

# rodar
## E se a causa for a falta de padrão?
A primeira passada supôs que a urgência estava clara. Faltou uma dúvida que qualquer solver conhece. A integração pode cair por um defeito local, que se conserta em 8 semanas. Ou pode cair porque cada time manda o evento em um formato, e então o conserto segura por um tempo e a queda volta.

Dá para pôr a dúvida na conta. Os números são inventados:

- o conserto local leva 8 semanas; o padrão leva 6, mais 8 até os times adotarem;
- olhamos 26 semanas para a frente;
- se a causa é o padrão e só se fez o conserto local, a queda volta em 60% das semanas restantes;
- se a causa é local e só se escreveu o padrão, a integração continua caindo.

Chame de $p$ a chance de a causa ser a falta de padrão. A perda esperada, em semanas com queda, é:

$$ S(p) = 8 + 0{,}6 \cdot 18\,p = 8 + 10{,}8\,p \qquad A(p) = 14p + 26(1-p) = 26 - 12p $$

$S$ é a perda de quem vai de solver, e $A$, a de quem vai de architect. Existe uma terceira opção, a de gastar uma semana olhando a causa antes de escolher:

$$ O(p) = 1 + 14p + 8(1-p) = 9 + 6p $$

Refaça uma linha no papel. Se a chance é de 50%, solver perde $8 + 5{,}4 = 13{,}4$ semanas; architect, $26 - 6 = 20$; olhar antes, $9 + 3 = 12$. A tabela traz as outras, em semanas com queda dentro de 26:

| chance de ser o padrão | ir de solver | ir de architect | olhar antes | menor perda |
|---|---|---|---|---|
| 10% | 9,1 | 24,8 | 9,6 | solver |
| 20% | 10,2 | 23,6 | 10,2 | solver, por pouco |
| 30% | 11,2 | 22,4 | 10,8 | olhar antes |
| 50% | 13,4 | 20,0 | 12,0 | olhar antes |
| 70% | 15,6 | 17,6 | 13,2 | olhar antes |
| 90% | 17,7 | 15,2 | 14,4 | olhar antes |
| 100% | 18,8 | 14,0 | 15,0 | architect |

::: teorema Quando vale olhar antes
Com estes números, solver ganha se $p < 0{,}21$, architect ganha se $p > 0{,}94$, e olhar a causa por uma semana ganha em todo o meio.
:::

::: demonstracao
As três funções são retas em $p$. Olhar ganha de solver quando $9 + 6p < 8 + 10{,}8p$, isto é, $p > 1/4{,}8 \approx 0{,}21$. Olhar ganha de architect quando $9 + 6p < 26 - 12p$, isto é, $p < 17/18 \approx 0{,}94$. Entre os dois pontos, olhar perde menos do que ambas. Abaixo de 0,21, falta comparar solver com architect: $8 + 10{,}8p < 26 - 12p$ enquanto $p < 18/22{,}8 \approx 0{,}79$, e 0,21 está dentro. Acima de 0,94, architect ganha de solver pela mesma conta.
:::

```svg alt="Três retas sobre a chance de a causa ser a falta de padrão: solver sobe de 8 a 18,8, architect desce de 26 a 14 e olhar antes sobe de 9 a 15, sendo a mais baixa entre 21 e 94 por cento" legenda="Quanto mais baixa a linha, menor a perda. A faixa destacada é onde uma semana de diagnóstico ganha dos dois papéis. Ela cobre quase todo o gráfico."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="16" y="24" font-size="15" text-anchor="start" fill="#a9b7c6">Semanas com queda, em 26</text><rect x="117" y="40" width="236" height="190" fill="#34d399" opacity="0.14"/><path d="M50 40V230H372" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M50 212L370 115" stroke="#fb8b8b" stroke-width="4" fill="none"/><path d="M50 50L370 158" stroke="#6aaeff" stroke-width="4" fill="none"/><path d="M50 203L370 149" stroke="#34d399" stroke-width="4" fill="none"/><text x="178" y="64" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">ir de architect</text><text x="366" y="106" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">ir de solver</text><text x="200" y="206" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">olhar a causa antes</text><text x="50" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">0%</text><text x="116.56" y="250" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">21%</text><text x="344.08" y="250" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">94%</text><text x="210" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">chance de a causa ser a falta de padrão</text></svg>
```

A leitura principal é larga e resiste a mexer nos números: **escolher o papel antes de saber a causa só compensa para quem tem quase certeza**. Se Dandara fosse obrigada a escolher sem olhar, precisaria de quase 80% de confiança na falta de padrão para começar por ele. O pedido chegou com o nome "integração que cai", e o nome já sugere um papel. Vale desconfiar dele.

A conta também tem o que perde. Ela trata uma semana de queda como igual a outra, ignora o que o padrão economiza em outros times e supõe que uma semana é suficiente para descobrir a causa. Troque também a premissa dos 60%. Se a queda voltasse em todas as semanas restantes, a perda de solver seria $8 + 18p$, e a confiança exigida cairia de 79% para 60%, porque $18/30 = 0{,}60$.

## Por que existe alguém para o problema difícil, e o que aumenta o alcance dela
A economia tem uma resposta para a existência do solver. No modelo de Luis Garicano, trabalhar é resolver problemas, uns comuns e outros raros. Ensinar tudo a todo mundo custa caro. Sai mais barato que a maioria aprenda o que é frequente e que poucas pessoas aprendam o raro, atendendo quem travar [@garicano2014, p. 4 e 13-14].

Dá para tirar daí uma conta de alcance, montada para esta aula. Um time de $n$ pessoas encontra um problema por pessoa por semana. Uma fração $q$ elas resolvem sozinhas. O resto sobe, e cada pedido de ajuda toma $h$ da semana da especialista. Ela fica cheia quando $n(1-q)h = 1$, ou seja:

$$ n = \frac{1}{h\,(1-q)} $$

| O time resolve sozinho | Pedido custa meio dia ($h = 0{,}1$) | Pedido custa uma hora ($h = 0{,}025$) |
|---|---|---|
| 50% | 20 pessoas | 80 pessoas |
| 80% | 50 pessoas | 200 pessoas |
| 90% | 100 pessoas | 400 pessoas |

Leia a primeira coluna de cima para baixo. Passar de 80% para 90% de problemas resolvidos pelo time dobra o alcance da especialista, sem que ela trabalhe mais. A última dezena vale mais do que a primeira. É a versão numérica de um conselho que aparece em toda parte: o tempo gasto ensinando rende mais do que o gasto resolvendo, **desde que** os problemas se repitam. Se cada um é inédito, ensinar o último não ajuda no próximo, e o solver clássico volta a fazer sentido.

A conta também mostra um incentivo torto. Quem é reconhecida por resolver tem motivo para manter $q$ baixo. Ninguém precisa agir de má-fé para isso acontecer. O painel que conta problemas resolvidos, e não os que deixaram de subir, já faz o serviço.

## Quantos projetos cabem em uma pessoa
Na pesquisa brasileira, 44,2% das pessoas arquitetas estavam em 3 a 5 projetos ao mesmo tempo, e 24,3% em mais de 5 [@oliveira2019, p. 43]. O que isso faz com o trabalho?

Suponha que cada projeto cobre um custo fixo por semana só para acompanhar: reunião, leitura, retomar o fio. Chame-o de $c$ horas. Com $n$ projetos em uma semana de 40 horas, sobra para cada um:

$$ h(n) = \frac{40}{n} - c $$

| Projetos | Horas úteis por projeto | Horas úteis no total | Só para acompanhar |
|---|---|---|---|
| 2 | 16,0 | 32 | 8 |
| 4 | 6,0 | 24 | 16 |
| 6 | 2,7 | 16 | 24 |
| 8 | 1,0 | 8 | 32 |
| 10 | 0 | 0 | 40 |

O custo de 4 horas é inventado para a aula. A forma da queda não depende dele: o total útil perde $c$ horas a cada projeto novo, e a parte de cada projeto cai ainda mais depressa. Em 6 projetos, a pessoa trabalha mais tempo se informando do que contribuindo. Ela vira plateia com direito a opinião.

Por outro lado, circular tem ganho. Em um estudo na área de pesquisa e desenvolvimento de uma empresa italiana, Fabiola Bertolotti e colegas acharam uma curva em U invertido: times cujas pessoas participavam de poucos ou de muitos times ao mesmo tempo iam pior do que os do meio [@bertolotti2015]. É uma empresa, e a relação é observada. Mas a forma faz sentido com a conta: um projeto só isola; dez dissolvem. O estudo não autoriza dizer qual é o número certo. A pergunta que você pode responder é quanto custa acompanhar cada um dos seus.

::: exemplo Uma medida que cabe em uma semana
Durante cinco dias, marque cada hora com um de dois sinais: **A**, acompanhei; **C**, contribuí com algo que não existiria sem mim. Projeto com três horas de A e nenhuma de C pede uma decisão: sair, delegar ou aumentar a dose.
:::

## O dia de sair também se calcula
Solver que não sai vira muleta. Solver que sai cedo demais deixa um problema para quem não o entende; o próprio Larson fala da irritação dos times que ficam com o "resolvido" [@larson2021].

Uma conta pequena ajuda a combinar a saída. Se ficar de prontidão custa $h$ horas por semana, sem data para acabar, e transferir o conhecimento custa $T$ horas uma única vez, a transferência se paga em $T/h$ semanas. Com 3 horas semanais de dúvidas e 40 horas para documentar, treinar duas pessoas e assistir a um conserto feito por elas, são 13 semanas, um trimestre. A partir daí, cada semana é ganho.

O argumento esquece o principal, e a favor de transferir: enquanto só uma pessoa sabe, as férias dela são um risco. Quanto a esse risco, [aula:pessoachave] mostra como medir.

# linhas
## O papel escrito em uma página, linha por linha
As seis linhas do caso cabem em uma folha que Dandara pode mandar para as três pessoas que pediram. Chamamos de **carta de papel**. O formato é proposta desta aula; o que cada linha protege vem do que foi lido até aqui.

| Linha | O que Dandara escreveu | O que ela evita |
|---|---|---|
| Papel | Solver da integração de pedidos | Que esperem dela o padrão e o time |
| Pergunta | Por que a integração cai, e o que a faz parar? | Que o papel vire "ajudar com integração" |
| Prazo | De 3 de agosto a 25 de setembro; primeira semana é só diagnóstico | Que ninguém saiba quando acaba |
| Decide sozinha | Mudar código e alertas da integração | Pedir licença para cada ajuste |
| Decide com outra pessoa | Formato do evento, com Caio e os três times | Criar um padrão escondido no conserto |
| Não decide | Prazo do time de cadastro e contratação | Emprestar autoridade que ninguém deu |
| Sinal de fim | Quatro semanas sem queda **ou** causa fora da integração | Ficar por hábito |
| Quem fica depois | Rosa e Tiago, que fazem o último conserto com ela olhando | Virar a única que sabe |
| Fica de fora | Padrão de eventos (Caio, com revisão dela) e liderança do cadastro (diretoria) | Que o "não" vire silêncio |

Três escolhas merecem comentário.

**O sinal de fim tem duas saídas.** A primeira é o sucesso. A segunda é descobrir que o problema era outro. Sem a segunda, admitir que a causa é a falta de padrão parece fracasso, e a pessoa fica consertando sintomas.

**"Não decide" está escrito.** Boa parte do atrito com quem lidera sem chefia nasce de alguém descobrir tarde que a pessoa opinava sobre o que não era dela. Dizer antes custa uma linha.

**Quem fica depois aparece no primeiro dia.** Katz e Tushman viram que a pessoa-ponte mais útil era a que tornava as outras capazes de conversar com fora [@katz1979, p. 18-19]. O equivalente aqui é escolher logo quem vai aprender, e pôr essa pessoa no conserto, e não na apresentação final.

A carta avisa, e os pedidos de fora continuam chegando: consertar o erro de um time, revisar código linha a linha, cobrir um plantão, montar a apresentação da diretoria. A prática da autora responde em três passos. É experiência, e não pesquisa.

1. **Há um padrão por trás?** A loja pede a Dandara, pela terceira vez, que corrija um cupom com preço errado. Três vezes é um sinal.
2. **Se há, o pedido vira registro ou caminho pronto.** Ela escreve meia página sobre qual sistema manda no preço, e o próximo time parte dali.
3. **Se é operação pura, ela leva a pessoa ao time certo.** Levar é apresentar as duas pessoas e perguntar, no dia seguinte, se resolveu.

A frase dela cabe em uma mensagem: "Neste trimestre cuido da integração. Se o erro vier de uma falta de padrão, escrevo um registro para os outros times não passarem por isso. Se não vier, apresento você a quem cuida disso". O limite é a emergência. Com a loja parada, ajude primeiro e fale de papel depois.

Às vezes o pedido chega disfarçado de apelido. Em setembro, as lojas começam a dizer "manda para a aprovação" quando falam de Dandara. Ninguém combinou isso, e três mudanças esperam por ela. Na prática da autora, apelido que pega é papel mudando sem conversa, e a hora de falar é cedo.

"Ivo, queria alinhar como você vê o que eu faço", diz ela. "Eu conserto a integração. Quem publica continua decidindo."

"É que ninguém aqui quer derrubar a loja de novo", responde Ivo.

O apelido escondia um medo, e o medo tinha remédio. Os dois escrevem cinco conferências para fazer antes de publicar. Na semana seguinte, as lojas publicam sem ela.

Dandara também herdou um sistema. Dizer "quem fez isto não pensou" fecharia a porta de quem ainda sabe como ele funciona. Ela escolhe outra frase: "Esta integração foi feita antes de eu chegar. Posso mostrar o risco de hoje e o caminho para melhorar". A frase assume o futuro e não procura culpado no passado. Quem construiu tinha outro prazo e outras lojas.

## O que se sabe sobre deixar o papel no ar
A carta parece burocracia até se olhar o que a falta dela custa. A psicologia do trabalho estuda isso há décadas com o nome de **ambiguidade de papel**: não saber o que se espera de você. Ela é diferente de **conflito de papel**, em que você sabe, e as expectativas brigam.

Travis Tubre e Judith Collins juntaram os estudos disponíveis até 2000. A ambiguidade se associa a desempenho pior, com correlação de −0,21. O conflito quase não se associa, com −0,07 [@tubre2000]. Simona Gilboa e colegas, com 169 amostras e 35.265 pessoas, compararam sete fontes de pressão no trabalho, entre elas sobrecarga e insegurança no emprego. A ambiguidade e a falta de meios para trabalhar foram as mais ligadas a desempenho baixo [@gilboa2008].

O contraste entre os dois conceitos tem uso imediato. Receber três pedidos que competem incomoda, e as pessoas costumam dar conta. Não saber qual deles é seu atrapalha mais. Dandara com três pedidos claros está em situação melhor do que uma colega com um só pedido vago.

Uma correlação de −0,21 é modesta, e correlação não diz a direção: quem vai mal também pode receber menos clareza. As autorias mostram ainda que o tamanho do efeito muda com o tipo de trabalho e com quem dá a nota. Use o resultado como razão para gastar meia hora escrevendo, e não como promessa.

## De onde vem a autoridade de quem não chefia
Frederick Morgeson, Scott DeRue e Elizabeth Karam revisaram a pesquisa sobre liderança em times e propuseram olhar para as **necessidades** do time em vez de olhar para a pessoa. Listaram 15 funções de liderança e quatro fontes de onde ela pode vir, dentro ou fora do time [@morgeson2009]. Cruzando dentro e fora com formal e informal, dá para situar os quatro arquétipos, em leitura desta aula:

| | Com posição formal | Sem posição formal |
|---|---|---|
| **De dentro do time** | Tech lead nomeada para o projeto | A pessoa que todos consultam |
| **De fora do time** | Right hand, com mandato da diretoria | Architect ou solver chamada pela reputação |

Cada quadrante quebra de um modo. A nomeada por dentro perde força quando o projeto acaba. A consultada informalmente não tem tempo reservado, porque ninguém contou aquelas horas. A que vem com mandato é obedecida pelo que representa, e pode nunca descobrir que o time discorda. A que vem pela reputação depende de o time ter pedido, e chega como intrusa quando foi a diretoria que chamou.

A right hand merece uma palavra a mais. Larson fala em autoridade emprestada, que traz a obrigação de permanecer alinhada com quem emprestou [@larson2021]. No livro, ele vai além: a autoridade que vem com qualquer título é emprestada por alguém acima, e pode ser retomada [@larson2020, cap. "Stay aligned with authority"]. A right hand sente isso primeiro. O preço aparece no dia da discordância. Uma tech lead que discorda da diretoria representa o time. Uma right hand que discorda em público devolve o empréstimo. Por isso o combinado sobre **como discordar** precisa existir antes: em que conversa, com que antecedência, e o que acontece se a decisão ferir a ética ou a lei. O limite de acompanhar uma decisão com a qual não se concorda está em [aula:limitesdiscordar].

## Um papel que mudou de forma: dois projetos da Ericsson
Nils Brede Moe, Darja Šmite, Maria Paasivaara e Casper Lassenius compararam dois projetos grandes da mesma empresa de telecomunicações e perguntaram quem decidia o quê [@moe2021]. A história de um papel, em cada um deles, vale por um curso.

**No primeiro projeto**, com cerca de 30 times na Suécia, na China e na Rússia, havia especialistas responsáveis por uma área técnica. Elas revisavam propostas de desenho, código e solução final. Com o tempo, os times passaram a contar com a revisão: a responsabilidade pela qualidade estava com outra pessoa. A organização trocou o papel. A especialista que revisava no fim virou uma arquiteta de desenho, que participa no **começo**, quando a mudança mexe na arquitetura e o time pede [@moe2021, p. 11-12 e 19-20].

**No segundo**, a maior parte das especialistas entrou nos times. Ficaram de fora só uma pessoa arquiteta e uma especialista em tecnologias futuras. As decisões que cruzavam times foram para uma comunidade aberta, em que qualquer pessoa podia marcar uma conversa. A pessoa arquiteta deixou de decidir e passou a ajudar a comunidade a respeitar as regras da empresa. Uma pessoa de produto contou que, se a arquiteta decide sozinha, ninguém leva a sério [@moe2021, p. 13 e 21-22].

Três lições, com o limite de sempre. A posição no tempo importa tanto quanto o poder: rever no fim cria dependência, e entrar no começo cria capacidade. O papel certo mudou quando os times amadureceram, e mantê-lo teria sido um erro. E a comunidade tem custo: o segundo projeto tinha dez times, começou com incerteza técnica igual para todo mundo, e essa largada comum ajudou a conversa a funcionar [@moe2021, p. 26].

São dois casos, na mesma empresa, contados por quem participou. No primeiro, as mudanças de papel foram decididas pela direção, quase sem ouvir os times [@moe2021, p. 19]. Até a autonomia chegou de cima.

## O inventário de funções: quem faz o quê, de verdade
Roberts e Fusfeld avisam que organizações trocam pessoas pela especialidade que está no cargo e só depois percebem que a função informal saiu junto [@roberts1980, p. 13]. Sai a "engenheira de dados", entra outra engenheira de dados, e de repente ninguém mais sabe o que o time de crédito está planejando. A função perdida não constava em lugar nenhum.

O inventário evita isso. Liste as funções nas linhas, os nomes nas colunas, e marque quem **fez** aquilo no último trimestre, com um exemplo. Este é o da rede de supermercados fictícia:

| Função | Dandara | Caio | Rosa | Gestora do cadastro |
|---|---|---|---|---|
| Dar direção técnica a um time | | | | faz, sem tempo |
| Cuidar de um domínio | eventos, por gosto | eventos | | |
| Resolver o problema difícil | integração | | integração, à noite | |
| Trazer notícia de fora | | | fornecedor de pagamento | |
| Defender ideia de outra pessoa | | | | |
| Ligar times e acolher quem chega | | | faz tudo isso | |

Quatro leituras saem da tabela em cinco minutos. Dois nomes disputam o domínio de eventos. Ninguém defende ideia alheia, e o time reclama que propostas morrem. A direção do cadastro está com quem não tem horas para ela. E Rosa sustenta três funções, uma delas de madrugada, sem que nenhuma esteja na descrição do cargo.

A quarta é a que costuma mudar a conversa. Dandara tem o título de staff. Rosa exerce mais funções de liderança. O inventário não diz que uma deva perder o título. Diz que o reconhecimento da outra está atrasado, e que, se ela pedir demissão, três linhas ficam vazias.

::: limite Como o inventário pode fazer mal
Ele vira lista de culpa se for preenchido por uma só pessoa ou usado na avaliação do mês seguinte. Preencha com o time, sobre um período que já passou, e pergunte antes o que cada pessoa quer que conste. Roberts e Fusfeld relatam que, em parte das empresas, os resultados individuais voltavam só para a própria pessoa [@roberts1980, p. 36].
:::

## Liderança repartida ajuda? Duas metanálises concordam e brigam
Se há várias formas de liderar, faz sentido que várias pessoas liderem ao mesmo tempo. Existe medida disso.

Danni Wang, David Waldman e Zhen Zhang reuniram 42 amostras independentes sobre liderança compartilhada e acharam uma relação positiva com a eficácia do time. Ela era mais forte quando o trabalho era mais complexo [@wang2014]. Lauren D'Innocenzo, John Mathieu e Michael Kukenberger reuniram 50 efeitos, de 3.198 times, publicados e não publicados. Também acharam relação positiva. Sobre a complexidade, encontraram o **contrário**: efeitos menores em tarefas mais complexas [@dinnocenzo2016].

Duas metanálises, feitas com dois anos de diferença, discordam justamente sobre o tipo de trabalho que mais nos interessa. O que fazer com isso?

Primeiro, separar o que resiste: nas duas, times em que a liderança circula tendem a ir melhor. Segundo, notar o que muda entre elas. A de 2016 mostra que o jeito de medir pesa: estudos que mapeiam **quem é visto como líder por quem** acham efeitos maiores do que os que perguntam ao time, em média, se a liderança é repartida [@dinnocenzo2016]. Isso combina com a tese de Araújo, em que líderes e não líderes descrevem o mesmo time de modos diferentes [@araujo2025, p. 33-37]. Terceiro, lembrar que correlação permite a ordem inversa: um time que vai bem relaxa e reparte.

Lemos só os resumos dessas duas metanálises, o que impede avaliar como cada uma classificou a complexidade. Fica como dúvida registrada. A conclusão que dá para usar é modesta: **não defenda a repartição da liderança dizendo que o trabalho é complexo**. Defenda pelo que você consegue observar, por exemplo, decisões que esperam uma única pessoa.

## Como ler uma descrição de vaga em nível staff
Vagas misturam os quatro papéis em um parágrafo. Sete marcas separam o que será cobrado do que é enfeite.

1. **Verbos.** "Conduzir, coordenar, destravar" fala de tech lead. "Definir, padronizar, evoluir" fala de architect. "Investigar, resolver, estabilizar" fala de solver. "Apoiar a diretoria, conectar iniciativas" fala de right hand.
2. **Plural.** "O time" ou "os times"? O alcance está no número.
3. **Duração.** Projeto com data ou domínio sem data?
4. **A primeira tarefa.** Pergunte o que se espera nos primeiros três meses. A resposta costuma trazer o papel real.
5. **Tudo junto.** Se os quatro aparecem com o mesmo peso, a empresa ainda não escolheu. Pode ser uma oportunidade de desenhar o papel, ou o aviso de que cada diretoria vai cobrar um.
6. **A quem a vaga responde.** No relato de Larson, tech lead costuma responder à gerência de um time, architect a uma gerência mais alta e right hand à direção; com solver, varia [@larson2020, parte "Resources"]. Se a vaga pede alcance de dez times e responde à gerência de um, pergunte como isso funciona.
7. **O sobrenome de "arquiteta".** "De soluções" costuma pedir que um projeto dê certo. "Corporativa", que todos os projetos deem menos trabalho. Em empresa menor, uma pessoa faz as duas. A comparação está em [aula:ea]; na entrevista, combine o que a pessoa faz antes de discutir o nome.

Um lembrete sobre o que as pessoas esperam de quem lidera. Um estudo de pesquisadoras e pesquisadores do Ceará, com uma coautoria na Itália, leu 116 artigos escritos por praticantes em uma comunidade de desenvolvimento. As práticas mais citadas foram habilidades interpessoais, em 47,4% dos textos, e delegar, em 39,6%. O controle de cada detalhe, conhecido como micromanagement, foi o mais condenado [@coelho2026, p. 1 e 4]. Os autores concluem que a liderança em software aparece ligada mais a gente do que a técnica. A amostra é de quem escreve em público e recebeu reação, então pode refletir o que rende aplauso. Ainda assim, uma vaga que só fala de tecnologia está descrevendo metade do trabalho.

# quebre
## Quando ninguém sabia quem liderava: o portal de saúde dos Estados Unidos
Em 1º de outubro de 2013, o governo dos Estados Unidos abriu o portal HealthCare.gov, por onde milhões de pessoas deveriam contratar seguro de saúde. O site falhou no primeiro dia. A inspetoria do próprio departamento de saúde investigou o caso, com entrevistas de 86 pessoas e análise de documentos, e publicou o relatório em 2016 [@oig2016, p. 2].

A falha mais grave apontada foi a falta de liderança clara. Quando a inspetoria perguntou quem conduzia o projeto, várias pessoas citaram cargos que estavam vagos. Quando perguntou qual divisão conduzia, ouviu quatro nomes diferentes [@oig2016, p. 10]. A direção nunca declarou uma pessoa responsável pelo conjunto. No fim de 2011, quase dois anos antes, um alerta de dentro da Casa Branca já dizia que a liderança estava fragmentada e recomendava nomear alguém [@oig2016, p. 10].

A recuperação é a parte que interessa aos arquétipos. Em cerca de dois meses o site passou a funcionar para a grande maioria. O relatório descreve quatro movimentos, e cada um lembra um papel, na leitura desta aula:

| O que aconteceu | Papel que lembra |
|---|---|
| Uma equipe técnica de fora achou defeitos e organizou as tarefas do dia | Solver |
| Uma pessoa foi nomeada líder do projeto, com contato diário com a Casa Branca | Right hand |
| Uma empresa assumiu a integração entre fornecedores | Architect |
| O trabalho foi dividido por habilidade, sem olhar crachá nem cargo | Liderança repartida |

Os dados estão nas páginas 35 a 37 do relatório [@oig2016, p. 35-37].

Agora as ressalvas, que ensinam tanto quanto o caso.

**A história heroica é incompleta.** A versão popular fala de um punhado de gente brilhante que salvou o site. O relatório registra também a disposição de quem já estava lá para abrir o trabalho e a decisão de corrigir o que já existia em vez de recomeçar [@oig2016, p. 35-36]. No ciclo seguinte, uma pessoa da agência resumiu a mudança dizendo que tentaram se afastar dos atos heroicos [@oig2016, p. 47].

**Havia dinheiro, urgência e atenção presidencial.** Quase nenhum projeto tem as três. O que funcionou ali não prova que chamar solvers de fora funcione em uma terça-feira comum.

**Muitos líderes poderiam ter atrapalhado.** O relatório estranha que não tenham. A estrutura tinha várias camadas de gestores e conselheiros, e as pessoas entrevistadas disseram que quase não houve problema de delegação [@oig2016, p. 35]. Foram ouvidas depois do sucesso, e o sucesso adoça a memória.

**A fonte tem lugar.** A inspetoria é independente da agência que falhou, mas pertence ao mesmo departamento. O texto aponta falhas com clareza e, ao mesmo tempo, encerra elogiando a melhora.

A lição que se sustenta é estreita: antes da abertura, havia muita gente competente e nenhum papel declarado. A pergunta "quem conduz isto?" recebia quatro respostas. É uma pergunta que você pode fazer amanhã.

## Pessoas heroínas: dois estudos que parecem se contradizer
Muita gente em nível staff concentra código e conhecimento. Isso é bom ou ruim?

Amritanshu Agrawal e colegas analisaram 661 projetos abertos e 171 de uma empresa. Chamaram de projeto com heroínas aquele em que 20% das pessoas fazem 80% das contribuições. Esses projetos eram a regra, sobretudo os maiores. O tempo para fechar defeitos não mudava com a presença delas, e, nos projetos da empresa, melhorias saíam mais depressa [@agrawal2018, p. 1]. O artigo sugere valorizar e reter essas pessoas. Um dos autores trabalhava na empresa cujo repositório foi estudado.

Guilherme Avelino e colegas, da UFPI, da UFMG e de duas universidades europeias, olharam o outro lado: o que acontece quando elas saem. Em 1.932 projetos populares, 57% dependiam de uma única pessoa. Em 315 deles, 16%, quem sustentava o projeto foi embora. Só 41% desses sobreviveram, quase sempre porque **uma** nova pessoa assumiu [@avelino2019, p. 1 e 4-5].

Os dois resultados cabem juntos, porque medem coisas diferentes. O primeiro mede o ritmo **enquanto** a pessoa está. O segundo mede o que resta **depois** que ela sai. Concentração é um empréstimo: rende todo mês e cobra tudo de uma vez.

Uma ressalva protege contra a pressa. Projeto aberto abandonado nem sempre é tragédia: alguns podem ter ficado prontos, e o artigo levanta essa possibilidade [@avelino2019, p. 6]. Em uma empresa, com contrato e salário, a sobrevivência depende de outras coisas.

A pergunta para quem tem o título é pessoal: nos últimos três meses, o que você fez que diminuiu o número de coisas que só você sabe?

A pergunta assusta quem pensa: "se tudo anda sem mim, por que me manteriam?". A prática da autora responde pelo outro lado. Prender o conhecimento torna a empresa refém e a pessoa também, porque ela não consegue sair de férias nem mudar de assunto. O objetivo é deixar valor que dura. Um ano depois do conserto, Dandara confere o que ficou.

| O que dura | O que ela encontra na rede de supermercados | O que confirma |
|---|---|---|
| Decisão escrita com o motivo | A meia página sobre qual sistema manda no preço | Um time novo a usou sem perguntar a ela |
| Padrão que os times escolhem | As cinco conferências antes de publicar | As lojas acrescentaram uma sexta |
| Gente que aprendeu | Rosa e Tiago fizeram os três últimos consertos | Dandara soube depois |
| Relação com várias áreas | Ivo, Nair e o fornecedor ligam para ela | Continuaram ligando quando Wanda mudou de diretoria |
| Resultado com número | De uma queda por semana para uma no trimestre | A conta é das lojas, e não dela |

Os números são inventados. A quarta linha protege de um risco comum: quem contratou você muda de cargo, e isso é vida de empresa, e não traição. A última pede cuidado, porque outras pessoas também trabalharam naquela queda. Diga o nome delas.

Um teste cabe nas férias. Fique três semanas fora e, na volta, pergunte o que parou. O que parou é a lista do próximo trimestre. O que andou é o seu trabalho mais durável, e pode ser que ninguém o mencione. Reconhecer isso também é tarefa da organização, e a seção sobre o trabalho que não promove mostra como ela falha.

## Tipos de gente: o que aconteceu com uma lista parecida
Quando uma lista de papéis faz sucesso, alguém cria um questionário para dizer qual é o seu. O destino da lista mais famosa, a dos papéis de equipe de Meredith Belbin, serve de aviso.

Shaun Fisher, Terence Hunter e Keith Macrosson avaliaram 338 pessoas de 55 times por três métodos: dois questionários de personalidade e a observação em vídeo de uma simulação. Se os papéis fossem tipos distintos, os três métodos deveriam concordar sobre cada um e separá-los entre si. Não foi o que apareceu: faltaram as duas coisas, e os papéis couberam bem em cinco traços gerais de personalidade [@fisher2001].

Aitor Aritzeta, Stephen Swailes e Barbara Senior revisaram 43 estudos e foram mais generosos: a concordância entre medidas seria adequada, no conjunto. Mas também viram papéis fortemente associados entre si, sinal de que a lista separa mais do que a realidade separa [@aritzeta2007].

Os arquétipos de staff nem chegaram a esse exame. Nesta busca, não encontramos estudo que tenha testado se duas pessoas classificam o mesmo trabalho no mesmo arquétipo. Doty e Glick dão o critério para levar uma tipologia a sério: ela precisa ser especificada a ponto de poder ser testada e refutada, com tipos ideais ligados a um resultado; sem isso, é só uma maneira de arrumar gavetas [@doty1994].

::: exemplo Um teste caseiro da lista
Peça a três pessoas que descrevam, em dez linhas, o trabalho do último mês de uma quarta. Tire os nomes. Dê as descrições a duas outras e peça que marquem o arquétipo principal. Se elas discordarem com frequência, use a lista para abrir conversa e **não** para avaliar, contratar ou pagar.
:::

Enquanto ninguém testa, o uso seguro é o da primeira passada: nomear o papel deste trimestre. O uso perigoso é transformar o nome em identidade ("ela é uma architect nata") ou em filtro de contratação.

## O trabalho que segura tudo e não promove
Tanya Reilly, engenheira em nível principal, deu nome a um padrão que muitas pessoas reconheceram: o **trabalho de cola**. É acolher quem chega, notar que dois times divergem, revisar o desenho, destravar colegas. Ela o considera liderança técnica. E conta a história, composta de vários relatos, de uma engenheira que segura um projeto por dois anos e ouve, na promoção, que faltou contribuição técnica [@reilly2019].

O aviso dela para quem começa é incômodo: feita cedo demais, a cola pode limitar a carreira [@reilly2019]. O mesmo ato que, em nível staff, é chamado de alcance, em nível pleno é chamado de distração.

Quem acaba com a cola na mão? Linda Babcock, Maria Recalde, Lise Vesterlund e Laurie Weingart estudaram tarefas que todo mundo quer ver feitas, de preferência por outra pessoa. Em laboratório, com 150 estudantes em grupos mistos, mulheres se ofereceram 48% mais vezes do que homens [@babcock2017, p. 720 e 722]. Quando os grupos eram só de homens ou só de mulheres, a diferença sumiu: os dois se ofereceram igualmente [@babcock2017, p. 725-726]. Em outro experimento, com fotos visíveis, mulheres receberam mais pedidos para se oferecer [@babcock2017, p. 714].

O detalhe dos grupos separados derruba a explicação de que mulheres gostam mais dessas tarefas. O que muda é a **expectativa**: em grupo misto, todo mundo espera que elas digam sim. Logo, pedir que mulheres "aprendam a dizer não" ataca o lado errado. O que muda a expectativa é tirar a tarefa do voluntariado e pôr em rodízio. As participantes eram estudantes dos Estados Unidos, com 19 anos em média, em um jogo com prêmios pequenos; o estudo mostra o mecanismo, e não o tamanho dele em um time de engenharia.

O problema não é só de gênero nem só de empresa. John Meluso e colegas perguntaram a 142 pessoas de projetos abertos sobre as próprias tarefas. Elas consideravam invisíveis duas em cada três, e metade não era compensada de forma alguma [@meluso2024, p. 1].

::: exemplo Três consertos, do mais barato ao mais caro
**Rodízio.** Ata, plantão de dúvidas e acolhida passam de mão em mão, com lista pública.
**Registro.** A cola entra no quadro como tarefa, com nome e horas.
**Critério.** A descrição do nível diz que cola conta, com exemplo do que conta. Sem isso, os dois primeiros só deixam a injustiça bem documentada.
:::

## Poder sem nome é poder sem conta a prestar
Quem lidera sem chefia gosta de dizer "eu não mando em ninguém". Às vezes a frase descreve. Às vezes esconde.

Jo Freeman escreveu, no começo dos anos 1970, sobre grupos do movimento de mulheres nos Estados Unidos que se diziam sem estrutura. O argumento atravessou décadas: todo grupo que dura cria uma estrutura; quando ela não é declarada, as regras de decisão ficam conhecidas por poucas pessoas, e quem não as conhece fica de fora sem entender por quê [@freeman1972]. Ela chama a falta declarada de estrutura de um modo de **mascarar o poder**.

A transposição para times de software é desta aula, e incomoda. A pessoa em nível staff que "só opina", cuja opinião encerra a conversa, exerce poder. Se não está no registro, ninguém pode contestá-lo, e a responsabilidade pelo erro cai em quem executou. Freeman também observa que o acesso ao grupo informal depende de amizade, de história e de semelhança, e não de competência [@freeman1972]. O time que diz "todo mundo pode influenciar" deveria olhar quem almoça junto.

O antídoto é barato: escrever o que a pessoa decide, o que recomenda e o que não é dela. É a carta de papel de novo, agora em defesa dos outros.

### Sete perguntas para quem influencia sem cargo
Freeman não propôs acabar com a influência. Propôs regras para que ela responda ao grupo [@freeman1972]. Adaptadas por esta aula ao trabalho técnico, viram uma conferência de cinco minutos:

1. **Delegação.** O grupo escolheu você para isto, ou aconteceu?
2. **Responsabilidade.** A quem você presta contas se a decisão der errado?
3. **Distribuição.** Quantas pessoas decidem algo importante, além de você?
4. **Rodízio.** Há quanto tempo é você? Muito tempo cria dono. Pouco tempo impede de aprender.
5. **Critério.** Você foi escolhida por capacidade e interesse, ou por afinidade?
6. **Informação.** O que você sabe por estar nas reuniões que o time ainda não sabe?
7. **Acesso.** Quem quer aprender consegue chegar aos documentos, aos sistemas e a você?

A quarta pergunta traz uma tensão que a autora reconhece e que os arquétipos escondem. Papel que ninguém tira de você vira propriedade. Papel que troca toda hora nunca é bem feito. A data de reler, na carta, é o meio-termo.

## Título sem mudança, mudança sem título
Dois desencontros aparecem em quase toda empresa que adota esses níveis.

**Título sem alcance.** A pessoa vira staff para não sair, ou porque o salário já não cabia na faixa anterior. O trabalho continua igual. Um ano depois, ela é cobrada por um alcance que ninguém combinou.

**Alcance sem título.** Alguém coordena três times há um ano, com o cargo de sempre.

No Brasil, o segundo caso encosta na lei. A Consolidação das Leis do Trabalho manda pagar salário igual para trabalho de igual valor, na mesma função, para o mesmo empregador e no mesmo estabelecimento. Exige igual produtividade e perfeição técnica, com diferença de até quatro anos de casa e dois anos na função [@clt1943, art. 461]. A regra não vale quando a empresa tem quadro de carreira ou plano de cargos e salários, e desde 2017 esse plano dispensa homologação pública [@clt1943, art. 461, § 2º].

Duas consequências práticas, sem pretensão de parecer jurídico. A primeira: o documento que descreve os níveis pode ter efeito além da conversa de carreira. Escreva-o com o RH e o jurídico. A segunda: quem acredita estar em situação assim precisa de orientação de advocacia trabalhista ou do sindicato, porque cada requisito do artigo é discutido caso a caso.

## O que os estudos daqui não autorizam
- Nenhum compara empresas **com** e **sem** os quatro arquétipos. Dizer que adotá-los melhora resultado não tem apoio no que lemos.
- Os estudos de laboratório de pesquisa são de homens engenheiros, em sua grande maioria, e de décadas atrás. No de Ancona e Caldwell, 88% eram homens [@ancona1991, p. 11].
- Há pouca pesquisa que siga pessoas em nível staff ao longo do tempo. Quase tudo é foto, e as fotos são tiradas por quem chegou lá.

# agora
## Um roteiro para segunda-feira
Reserve noventa minutos. Cada passo diz em que se apoia, para você saber o quanto confiar nele.

1. **Liste os pedidos vivos** (15 min). Uma linha por pedido: quem pediu, semanas, o que acontece se esperar. *Apoio: a conta do caso.*
2. **Escreva a chance de o pedido estar com o nome errado** (10 min). Para o primeiro da lista, qual é a sua aposta de que a causa é outra? Se ficar entre 20% e 90%, a primeira semana é de diagnóstico. *Apoio: o modelo desta aula, com números inventados; a faixa muda com os seus.*
3. **Faça o inventário de funções com duas pessoas do time** (25 min). Marque quem fez, com exemplo. Procure linhas vazias e colunas cheias. *Apoio: Roberts e Fusfeld, de prática de consultoria.*
4. **Escreva a carta de papel** (25 min). Papel, pergunta, prazo, decide, não decide, sinal de fim, quem fica depois. *Apoio: inferência a partir de estudos sobre dependência e sobre estrutura informal.*
5. **Mande para quem pediu** (5 min). Inclusive para quem recebeu "não", com o nome sugerido.
6. **Marque a data de reler** (10 min). No dia do sinal de fim ou em seis semanas, o que vier antes.

Quem não tem o título pode fazer os mesmos passos. Nesse caso, leve a carta à sua gestora antes de mandar aos outros: o passo 5 anuncia um papel, e anúncio sem acordo cria atrito.

## Quando não usar os arquétipos
- **Time pequeno, um só produto.** Com cinco pessoas, os papéis mudam por dia. Dar nome a eles ocupa mais tempo do que ajuda. Larson situa architect por volta de cem pessoas na engenharia e right hand por volta de mil, em empresas de tecnologia de crescimento rápido [@larson2021].
- **Para decidir salário ou promoção.** A lista não foi feita nem testada para isso. Use a matriz de competências, com exemplos.
- **Para explicar um conflito.** "Ela é solver, ele é architect, por isso brigam" encerra a investigação cedo demais.
- **Quando falta gestão.** Se ninguém cuida de férias, carreira e carga do time, nomear uma tech lead empurra esse trabalho para quem não tem o mandato. O caso do time de cadastro é esse.

## Exercícios
::: exercicio 1. Reconhecer
Que papel cada frase descreve? (a) "Passei seis semanas com o time de pagamentos até o estorno parar de duplicar e saí." (b) "Há três anos cuido de como guardamos dado de cliente." (c) "Fui às reuniões da diretoria e tirei quatro problemas da mesa dela." (d) "Distribuo as partes difíceis entre as oito pessoas e programo menos."
:::

::: solucao
(a) Solver: problema dado, prazo, saída. (b) Architect: domínio e duração. (c) Right hand: a prioridade e a autoridade vêm da diretoria. (d) Tech lead: um time, delegação e menos código próprio. Se você hesitou em (a) por causa das seis semanas com o mesmo time, boa hesitação. O que decide é a saída combinada, e não o tempo passado junto.
:::

::: exercicio 2. Refazer a conta
No modelo da integração, suponha que os times adotem o padrão em 4 semanas, e não em 8, e que a queda volte sempre (100%) quando a causa é o padrão. Entre que valores de $p$ vale gastar uma semana de diagnóstico?
:::

::: solucao
O padrão passa a ficar pronto em $6 + 4 = 10$ semanas. Então $S(p) = 8 + 18p$, $A(p) = 10p + 26(1-p) = 26 - 16p$ e $O(p) = 1 + 10p + 8(1-p) = 9 + 2p$. Olhar ganha de solver quando $9 + 2p < 8 + 18p$, isto é, $p > 1/16 \approx 0{,}06$. Ganha de architect quando $9 + 2p < 26 - 16p$, isto é, $p < 17/18 \approx 0{,}94$. A faixa cresceu. Quando errar o papel custa mais, o diagnóstico vale mais.
:::

::: exercicio 3. Desenhar a saída
Um solver gasta 5 horas por semana respondendo dúvidas de um sistema que consertou há um ano. Documentar e treinar duas pessoas custaria 60 horas. Ele diz que não tem 60 horas. O que você responde?
:::

::: solucao
As 60 horas se pagam em $60/5 = 12$ semanas. No último ano ele já gastou cerca de 260 horas, mais de quatro vezes o custo da transferência. A resposta, porém, não pode ser só a conta: ele tem razão ao dizer que as 60 horas não existem na agenda desta semana. Proponha 5 horas de transferência por semana durante doze semanas, com a pessoa que vai herdar resolvendo a dúvida enquanto ele olha, e combine com a gestora o que sai da lista dele. Um sinal de que funcionou: a primeira dúvida resolvida sem ele saber.
:::

::: exercicio 4. Ler um estudo contra você
Uma diretora quer nomear uma "porteira de tecnologia" em cada time, inclusive no de pesquisa em aprendizado de máquina, citando Katz e Tushman. O que o estudo diz e o que você recomenda?
:::

::: solucao
O estudo associa a porteira a desempenho melhor em projetos de desenvolvimento e **pior** em projetos de pesquisa [@katz1979, p. 16-17]. Para o time de pesquisa, ele aponta na direção oposta à do pedido: contato direto de cada pessoa com colegas de fora. Para os outros, há apoio, com dois cuidados: é correlação em uma empresa, e lá as porteiras surgiram, em vez de serem nomeadas. Recomendação defensável: nos times de produto, descobrir quem já faz isso e dar tempo reservado; no de pesquisa, dar a todas as pessoas verba e tempo para conversar com fora. Reavaliar em dois trimestres.
:::

::: exercicio 5. O reconhecimento atrasado
No inventário da rede de supermercados, Rosa acolhe quem chega, liga os times, traz notícia do fornecedor e conserta a integração à noite. Ela é pleno. Escreva o que você diria à gestora dela em cinco frases, com fatos, sem comparar Rosa a Dandara.
:::

::: solucao
Um texto possível: "No último trimestre, Rosa recebeu as três pessoas que entraram, e as três publicaram código na primeira semana. Ela descobriu em maio que o fornecedor mudaria o formato do estorno, e isso evitou uma parada. Ela atendeu nove quedas, seis fora do horário. Nada disso está na descrição do cargo nem no quadro. Quero combinar duas coisas: o que passa a rodízio já neste mês e que evidência falta para a mudança de nível dela." O texto traz números, separa o que é alívio imediato do que é reconhecimento e termina com um pedido. A comparação ficou de fora porque transforma um atraso da empresa em disputa entre colegas. As horas noturnas pedem conversa com o RH por outro motivo, o da jornada.
:::

## Exercício de qualificação
::: exercicio O terceiro cargo de principal
A Cooperativa Serra Clara, fictícia, tem 140 pessoas em tecnologia, 16 times e duas pessoas em nível principal. A diretoria aprovou uma terceira vaga. Você tem quatro semanas para recomendar que papel ela deve ter. Os dados, todos inventados:

- **Quedas.** Oito nos últimos seis meses; cinco nasceram em pontos onde dois sistemas trocam dados.
- **Espera.** Decisões que envolvem mais de um time levam 31 dias em mediana; as de um só time, 4.
- **Principal A** cuida da plataforma de dados, está em 9 projetos e aparece como aprovadora em 70% das decisões entre times.
- **Principal B** resolveu as quatro piores quedas. Em três delas, o problema voltou em menos de dois meses.
- **Pesquisa interna** (82 respostas): 71% das lideranças dizem que decisões técnicas são compartilhadas; entre as demais pessoas, 34%.
- **Rosa**, sênior, é citada por 11 dos 16 times como a pessoa que consultam. Não se candidatou. Disse a uma colega que "não tem perfil".
- **Diretoria**: quer uma right hand, porque "perde o fio" dos projetos.
- **Orçamento**: uma vaga. Contratar fora leva cerca de cinco meses.

Recomende um papel. Diga o que mudaria sua recomendação, que dado falta e o que você faria com Rosa, com A e com B.
:::

::: solucao Uma resposta defensável, e onde ela pode ser atacada
**O diagnóstico.** Três sinais apontam para o mesmo lugar: quedas nas fronteiras, espera de 31 dias entre times e problemas que voltam. A empresa tem uma architect sobrecarregada, um solver que apaga incêndio e ninguém cuidando da junção entre os sistemas.

**A recomendação.** Uma architect de integração, com mandato para reduzir a espera, e não para aprovar tudo. Sinal de sucesso em seis meses: mediana entre times abaixo de 15 dias, **com menos** decisões passando por qualquer principal. Sem a segunda metade, a vaga só cria mais uma fila.

**Antes da vaga, três movimentos.** Tirar A de pelo menos quatro projetos e da aprovação de rotina: com 9 projetos, sobra a ela pouco além de acompanhar. Combinar com B que o conserto só termina quando o time dono faz o próximo sozinho. E conversar com Rosa.

**Rosa.** Onze times já a escolheram. A frase "não tenho perfil" pode ser preferência ou leitura da cultura da casa: a diferença entre 71% e 34% sugere que o acesso às decisões não parece aberto a quem está fora delas. Mostre a descrição do papel e os fatos, pergunte o que a afasta e aceite um não. Se ela disser sim, a vaga é interna, e os cinco meses somem. Anuncie a vaga a todas as pessoas assim mesmo: convite direto a uma só repete o mecanismo que Freeman descreve.

**Outras respostas aceitáveis.** *Right hand*, se a investigação mostrar que os 31 dias são de decisões paradas na diretoria. *Nenhuma vaga nova por um trimestre*, se tirar A do caminho já reduzir a espera. *Solver*, com defesa fraca: o dado das quedas que voltam pesa contra.

**O que falta.** Onde as decisões esperam: em A, na diretoria ou entre os times? Uma amostra de vinte decisões, com data de cada etapa, responde em três dias. É o dado que mais pode mudar a recomendação. Falta também saber quem respondeu à pesquisa, já que 82 de 140 deixa 58 em silêncio.

**Critérios de correção (10 pontos).** Liga o papel a pelo menos dois dados (2). Trata a pesquisa como percepção, com a não resposta (1). Não usa os arquétipos como tipos de pessoa (1). Percebe que uma nova principal pode aumentar a fila (2). Diz que dado faria mudar de ideia (2). Cuida de Rosa sem decidir por ela e sem pular o anúncio aberto (1). Resiste ao pedido da diretoria com uma alternativa para a necessidade real (1).
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Duas pessoas que leem a mesma descrição de trabalho chegam ao mesmo arquétipo?

**Por que importa.** Nesta busca, não encontramos teste de concordância para a lista. Sem isso, qualquer estudo que compare arquétipos começa sobre areia.

**Método.** Reúna 40 descrições de um mês de trabalho, de 150 a 250 palavras, escritas por pessoas em nível staff ou equivalente de pelo menos oito empresas. Retire nomes. Seis avaliadoras independentes, três delas de fora da área, marcam o arquétipo principal, o segundo e a opção "nenhum". Calcule a concordância corrigida pelo acaso, como o kappa de Fleiss, com intervalo. Repita com as cinco funções de Roberts e Fusfeld.

**Hipótese.** A concordância será maior para tech lead do que para os outros três, porque o time é visível e o domínio, nem sempre.

**Ameaças.** Quem descreve o próprio trabalho já leu a lista e escreve no vocabulário dela: pergunte isso e analise separado. Empresas brasileiras de um só setor limitam o alcance. Avaliadoras da mesma empresa concordam por cultura.

**Ética.** As descrições podem revelar projetos e pessoas. Peça consentimento por escrito, guarde a versão original separada e passe pelo comitê de ética da instituição.

**O que cada resultado significa.** Concordância alta autoriza o próximo estudo, que ligaria papel a resultado. Concordância baixa não torna a lista inútil para conversar. Torna-a imprópria para classificar gente.

# lembrar
## O que está firme, o que se discute e o que ninguém sabe
| Afirmação | Situação |
|---|---|
| Há mais de uma forma de liderar sem chefiar, e elas pedem habilidades diferentes | Firme como descrição, desde pelo menos 1980 |
| O mesmo papel pode ajudar em um tipo de projeto e atrapalhar em outro | Medido em um laboratório, por correlação |
| Quem ajuda os outros deixa mais falta do que quem só produz | Medido com desenho forte, entre cientistas |
| Liderança repartida acompanha times melhores | Duas metanálises, por correlação |
| Ela ajuda mais quando o trabalho é complexo | Em disputa: uma metanálise diz que sim, outra diz que não |
| Os quatro arquétipos cobrem o trabalho em nível staff | Experiência de um autor; sem teste que tenhamos encontrado |
| Adotar arquétipos melhora o resultado da empresa | Sem estudo que tenhamos encontrado |

## Três perguntas em aberto
::: aberto Quando a liderança informal precisa virar formal?
O estudo polonês mostra que times grandes sentem falta de uma pessoa arquiteta com cargo e que times pequenos a dispensam [@borowa2026, p. 9]. É percepção, medida uma vez. Falta seguir times que cresceram e ver o que acontece com decisões e quedas antes e depois de criar o cargo. O dado existe em registros de decisão e de incidentes. A ameaça principal é a escolha: empresas criam o cargo quando já estão com problemas, e a comparação simples culparia o cargo pela crise que o motivou.
:::

::: aberto A liderança compartilhada depende de quem pergunta?
Se líderes veem partilha e não líderes veem hierarquia [@araujo2025, p. 33-37], uma parte dos estudos mede a opinião de um lado. Um desenho possível: nos mesmos times, comparar o questionário, a rede de quem consulta quem e a contagem de propostas alteradas depois da discussão. Se as três medidas discordarem, a pergunta "o time tem liderança repartida?" precisa ser trocada por outra mais precisa.
:::

::: aberto O que as ferramentas de IA fazem com esses papéis?
Se parte da solução de problemas ficar mais barata, o solver perde espaço ou passa a receber problemas piores? E quem forma a próxima geração de architects, se as pessoas menos experientes praticarem menos? São perguntas legítimas sobre as quais não lemos evidência nesta pesquisa. Desconfie de quem responder com segurança, inclusive desta aula.
:::

## O que faria esta aula mudar de conselho
- **Um teste de concordância alto** para os quatro arquétipos permitiria usá-los em algo além da conversa.
- **Um estudo com pessoas sorteadas** entre "diagnosticar antes" e "começar já" poderia mostrar que uma semana de análise raramente revela a causa. Aí o modelo da aula perderia a força, porque ele supõe que olhar funciona.
- **Dados brasileiros recentes.** O levantamento que usamos é de 2018. Se o trabalho mudou, a tabela dele é história.

## Para guardar
O nome do papel serve para combinar expectativa por um trimestre. Ele não descreve quem a pessoa é.

Antes de escolher o papel, gaste uma semana com a causa, a menos que você já tenha quase certeza.

Escreva o que decide, o que não decide e quando sai. Quem recebe a influência de alguém sem cargo de chefia tem direito a essa página.

Olhe quem segura o trabalho que ninguém pediu. É provável que a próxima liderança técnica do seu time já esteja trabalhando nisso, sem título e sem hora contada.
