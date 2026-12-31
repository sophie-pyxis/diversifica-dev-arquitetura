# ideia
## "Arquitetura corporativa" nomeia pelo menos cinco coisas
Quando duas pessoas discordam sobre o valor da arquitetura corporativa, é comum que estejam falando de objetos diferentes. Um estudo brasileiro que analisou os fóruns do governo federal sobre o tema encontrou essa mistura na prática: quem participava definia a mesma expressão de várias maneiras, e a pesquisa concluiu que faltava padronização do conceito [@vilelacury2023]. O problema não é só daqui. Uma revisão de 1.075 publicações internacionais também parte da queixa de que o campo não tem contorno claro [@kotusev2017, p. 1-3].

A tabela separa cinco definições encontradas em obras que estudaram o assunto. A última coluna é a mais útil: ela mostra o que cada definição deixa de enxergar. Essa coluna é leitura da aula.

| Quem define | O que a arquitetura corporativa é | Como se percebe que funciona | O que fica fora da vista |
|---|---|---|---|
| Ross e Weill [@rossweill2005, p. 1] | A lógica que organiza processos e tecnologia, com o nível desejado de integração e padronização | A empresa opera do jeito que escolheu operar | Quem perde liberdade com a escolha |
| Foorthuis e colegas [@foorthuis2016, p. 4] | O conjunto de visões e normas de alto nível que guia processos, estruturas, informação e tecnologia | Os projetos usam as normas corretamente | Se a norma era boa |
| Kotusev e colegas [@kotusev2023, p. 1] | Uma coleção de documentos que descrevem a organização pelo lado do negócio e da tecnologia | Pessoas de áreas diferentes se entendem com aquele documento | Decisões tomadas sem documento |
| Beese e colegas [@beese2022, p. 93] | Uma função de controle que aproxima projetos locais de objetivos da organização | O comportamento local muda | O conhecimento que só a área local tem |
| Auditoria do governo dos EUA [@gao2012, p. 3] | Uma planta do estado atual, do estado desejado e do caminho entre os dois | Há resultado medido e relatado | O que muda no meio do caminho |

As cinco convivem na mesma empresa. A pessoa que cuida do repositório defende a terceira, a diretoria financeira cobra a primeira, e a equipe de produto sente a quarta. Esta aula adota um recorte menor, que cabe dentro de todas elas.

::: definicao Decisão de arquitetura corporativa
É uma escolha que reúne três condições: **alcance**, porque suas consequências caem sobre mais de uma área; **custo de volta**, porque desfazê-la exige tempo, dinheiro ou perda de dados de que a organização sente falta; e **divergência**, porque a melhor opção para cada área, olhada sozinha, pode não ser a melhor para o conjunto. Arquitetura corporativa, nesta aula, é a prática de reconhecer essas escolhas, tomá-las com as áreas atingidas e acompanhar o que aconteceu depois.
:::

A primeira passada usou as duas primeiras condições. A terceira explica por que elas importam. Uma escolha que atinge todas as áreas, custa caro para desfazer e agrada a todas pelo mesmo motivo não precisa de mesa: ela acontece sozinha. A mesa existe para o caso em que cada área, agindo com razão, leva o conjunto a um lugar pior.

## A ideia é mais velha que o nome
Muita gente começa a história em 1987, com o quadro de John Zachman. Kotusev, que fez uma revisão histórica da literatura, começa antes, no método de planejamento Business Systems Planning, criado pela IBM nos anos 1960. Para ele, já estavam ali o planejamento de cima para baixo, as etapas formais e as matrizes que ligam processos a dados. Ele divide o percurso em três períodos: o anterior ao nome, até os anos 1980; o inicial, com os quadros PRISM, de 1986, e Zachman, de 1987; e o moderno, dos anos 1990 em diante, quando aparecem o quadro federal dos Estados Unidos e o TOGAF [@kotusev2016].

Dois fatos dessa história ajudam a entender o presente.

- **A lei entrou cedo.** Nos Estados Unidos, uma lei de 1996, a Clinger-Cohen, passou a exigir que a chefia de tecnologia de cada agência federal desenvolvesse e mantivesse uma arquitetura. A partir daí havia quem produzisse arquitetura para cumprir obrigação [@gao2012, p. 4]. A parte *Quebre de propósito* conta o que se mediu depois.
- **A receita chegou antes da prova.** Na revisão de 2017, 45,1% das publicações eram prescritivas, ou seja, diziam o que fazer. Entre essas, 70,1% não tinham base empírica [@kotusev2017, p. 12]. O mesmo autor não encontrou, nas 1.075 obras, nenhum relato de aplicação prática do quadro de Zachman em uma organização real [@kotusev2017, p. 13].

::: debate Moda de gestão ou disciplina em formação?
Kotusev defende a posição mais dura: os quadros famosos seriam modas de consultoria, porque três gerações de método repetiram o mesmo roteiro e sofreram dos mesmos problemas, como custo alto, documento que ninguém lê e plano engavetado [@kotusev2016]. Foorthuis e colegas chegam a outra conclusão com outro objeto. Eles não perguntam se o quadro funciona. Perguntam quais **práticas** se associam a benefício percebido, e encontram associação para algumas delas [@foorthuis2016, p. 17-19].

As duas posições cabem juntas. Um roteiro de etapas pode ser ruim e, ainda assim, revisar projetos e trocar conhecimento entre equipes pode ajudar. O erro está em usar a evidência sobre práticas para vender o roteiro, ou a crítica ao roteiro para descartar as práticas.
:::

## O objeto cresceu três vezes sem mudar de método
O nome mudou pouco, e o que ele pretende cobrir mudou muito. Vale acompanhar o tamanho da promessa em cada passo.

| Momento | O que se queria planejar | De onde veio a autoridade |
|---|---|---|
| Business Systems Planning, IBM, anos 1960 | Os sistemas de informação da empresa, a partir dos seus processos | A fornecedora do computador [@kotusev2016] |
| Zachman, 1987 | As descrições de um sistema, uma para cada pessoa envolvida em construí-lo | A analogia com outras disciplinas que constroem coisas complexas [@zachman1987] |
| Spewak, anos 1990 | Dados, aplicações e tecnologia da empresa inteira, em um plano por etapas | O próprio método da IBM, no qual ele declarou ter raízes [@kotusev2016] |
| Quadro federal dos Estados Unidos, 1999 | Todas as agências de um governo | A lei [@gao2012, p. 4] |

O artigo de Zachman merece um cuidado. Ele procurou em disciplinas alheias à computação um modo de organizar **descrições**. O resultado é um arranjo de pontos de vista: quem encomenda, quem projeta e quem constrói olham para a mesma obra e precisam de documentos diferentes. Lapalme observa que isso é uma classificação, e não um método nem uma escola [@lapalme2012, p. 6]. Boa parte da crítica ao quadro cobra dele uma receita que ele não traz. Boa parte do entusiasmo vende como receita o que é um índice. Lemos do artigo de 1987 só o resumo.

O segundo passo da tabela explica um problema que dura até hoje. Um método nascido para planejar sistemas passou a prometer a empresa inteira, e as pessoas que o aplicavam continuaram nas áreas de tecnologia. A promessa cresceu, e o mandato ficou onde estava.

## Três teorias rivais, e uma quarta que as olha de fora
As definições da primeira tabela descrevem o objeto. Por trás delas há teorias sobre **como as organizações funcionam**, e é aí que as pessoas discordam de verdade. James Lapalme separou a literatura em três escolas. São tipos ideais, e cada autor ou autora se aproxima mais de um deles [@lapalme2012, p. 1-5].

| Escola | O que a arquitetura faz | O papel de quem cuida dela | Onde costuma falhar |
|---|---|---|---|
| Engenharia da tecnologia | Alinha os sistemas à estratégia que recebeu pronta | Projetar com rigor | Desenhos corretos que ninguém aceita |
| Integração da empresa | Remove contradições entre estrutura, pagamento, trabalho e tecnologia | Facilitar a investigação em grupo | Coerência perfeita para uma estratégia ruim |
| Adaptação ao ambiente | Ajuda a organização a aprender e a mudar com o que a cerca | Cultivar conversa e sentido | Pede uma empresa disposta a rever a si mesma |

Lapalme coloca na primeira escola os livros de Spewak e de Ross, Weill e Robertson [@lapalme2012, p. 6-7]. Os autores do segundo livro recusariam o lugar: para eles, arquitetura corporativa é assunto do negócio, e não da tecnologia [@ross2006, p. viii]. As notas que sustentam o livro, porém, foram dadas por chefias de tecnologia [@ross2006, p. 102]. O estudo de documentos de Kotusev, citado acima, olha para outro ponto: a arquitetura como **linguagem** entre comunidades que não se entendem.

A quarta teoria não pergunta o que a arquitetura deveria fazer. Pergunta o que acontece quando ela chega. Kristian Hjort-Madsen, em tese de doutorado com casos na Dinamarca, nos Países Baixos e nos Estados Unidos, conclui que a adoção é uma produção social, moldada por cultura, normas e disputa por dinheiro e pessoal tanto quanto por razões técnicas. O resultado mais provável, segundo ele, é **reforçar** os arranjos administrativos que já existem [@hjortmadsen2009, p. 1]. Vista assim, a arquitetura é também um instrumento de poder: quem define o que é comum define quem precisa pedir licença.

As teorias fazem previsões diferentes para o mesmo fato. Imagine que as áreas do hospital assinem a decisão do identificador e, seis meses depois, duas continuem com o próprio.

- A escola de engenharia dirá que faltou especificação ou treinamento.
- A de integração procurará uma contradição, como uma meta que premia a velocidade no balcão.
- A de adaptação perguntará o que as duas áreas sabem que a mesa não sabia.
- A leitura institucional perguntará quem perderia orçamento ou autonomia se a decisão pegasse.

Nenhuma das quatro perguntas é tola, e quem só tem uma teoria só faz uma delas. Use as quatro como lista, antes de concluir que o problema é "resistência à mudança".

## O problema de fundo é um custo que cai na mesa de outra pessoa
A economia tem um nome para o que aconteceu com os identificadores do hospital: **externalidade**, a consequência de uma escolha que recai sobre quem não participou dela. A área que cria o próprio identificador paga 3 dias. Quem traduz o exame depois é outra área.

Dá para escrever isso com poucos símbolos. São $n$ áreas. Cada uma gasta $a$ dias se fizer o próprio, ou $b$ dias se adotar o comum, com $a < b$. Há $m$ pares de áreas que trocam dados, e cada par sem identificador comum custa $t$ dias de tradução. Os custos totais são:

$$ C_{\text{separado}} = n\,a + m\,t \qquad\qquad C_{\text{comum}} = n\,b $$

::: teorema Quando a soma das boas escolhas é uma má escolha
Se $a < b$ e $m\,t > n\,(b-a)$, toda área que olha só o próprio gasto prefere o separado, e a organização gasta menos com o comum.
:::

::: demonstracao
Cada área compara $a$ com $b$. Como $a < b$, escolhe o separado, qualquer que seja a escolha das outras, porque a tradução não entra na sua conta. Para a organização, o comum custa menos quando $n\,b < n\,a + m\,t$. Subtraindo $n\,a$ dos dois lados, a condição fica $n\,(b-a) < m\,t$, que é a hipótese. As duas afirmações valem ao mesmo tempo.
:::

Com os números do hospital, $n = 4$, $a = 3$, $b = 6$ e $t = 5$. O comum ganha quando $5m > 12$, isto é, a partir de 3 pares que trocam dados. Com 1 ou 2 pares, separar é a decisão certa. Esse é o ponto que mais se perde na prática: o modelo **não** diz que padronizar é bom. Ele diz qual fato precisa ser verificado antes, que é o número de pares que conversam de verdade.

```svg alt="Gráfico: o custo separado sobe de 12 a 42 dias conforme aumentam os pares; o custo comum fica em 24; as linhas se cruzam entre 2 e 3 pares" legenda="A linha tracejada é o custo de cada área ter o seu. A linha cheia é o custo de um só para todas. Elas se cruzam entre 2 e 3 pares: é ali que a decisão certa muda."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><rect x="52" y="28" width="124.80000000000001" height="184" fill="#1b2f4a"/><rect x="176.8" y="28" width="187.2" height="184" fill="#173a30"/><path d="M52 24V212H384" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M52 116H364" stroke="#34d399" stroke-width="4"/><path d="M52 164L364 44" stroke="#facc15" stroke-width="4" stroke-dasharray="9 5"/><text x="52" y="231" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><circle cx="52" cy="164" r="5" fill="#facc15"/><text x="104" y="231" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><circle cx="104" cy="144" r="5" fill="#facc15"/><text x="156" y="231" font-size="15" fill="#a9b7c6" text-anchor="middle">2</text><circle cx="156" cy="124" r="5" fill="#facc15"/><text x="208" y="231" font-size="15" fill="#a9b7c6" text-anchor="middle">3</text><circle cx="208" cy="104" r="5" fill="#facc15"/><text x="260" y="231" font-size="15" fill="#a9b7c6" text-anchor="middle">4</text><circle cx="260" cy="84" r="5" fill="#facc15"/><text x="312" y="231" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><circle cx="312" cy="64" r="5" fill="#facc15"/><text x="364" y="231" font-size="15" fill="#a9b7c6" text-anchor="middle">6</text><circle cx="364" cy="44" r="5" fill="#facc15"/><text x="44" y="169" font-size="15" fill="#a9b7c6" text-anchor="end">12</text><text x="44" y="121" font-size="15" fill="#a9b7c6" text-anchor="end">24</text><text x="44" y="49" font-size="15" fill="#a9b7c6" text-anchor="end">42</text><text x="20" y="18" font-size="15" fill="#a9b7c6" text-anchor="start">dias</text><text x="208" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">pares de áreas que trocam dados</text><text x="358.8" y="74" font-size="15" fill="#e6edf3" text-anchor="start"></text><text x="273.0" y="56" font-size="16" fill="#facc15" text-anchor="end" font-weight="700">separado</text><text x="361.40000000000003" y="138" font-size="16" fill="#34d399" text-anchor="end" font-weight="700">comum</text><text x="114.4" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">separar ganha</text><text x="270.4" y="203" font-size="15" fill="#e6edf3" text-anchor="middle">o comum ganha</text></svg>
```

O modelo também mostra uma terceira opção que a mesa costuma esquecer. Cada área pode manter o seu identificador e traduzir uma única vez, para um formato combinado. O custo passa a ser $n\,(a+t)$, ou 32 dias no hospital: pior que o comum, com 24, e melhor que o separado com os seis pares, com 42. A aula [aula:canonico] trata dessa saída e do preço dela.

::: limite O que esta conta deixa de fora
Ela supõe que os custos são conhecidos, iguais entre as áreas e pagos uma vez. Na vida real, a área grande pode gastar vinte vezes mais que a pequena para adotar o comum, e a tradução é paga todo mês. Quando os custos são desiguais, o conjunto pode ganhar enquanto uma área perde. Alguém precisa decidir se ela será compensada. Uma decisão que esconde essa perda costuma voltar como resistência.
:::

## O que deve ser comum depende de como a organização quer operar
A pergunta "isto deve ser igual em toda parte?" tem duas perguntas dentro. Uma é sobre **dados**: as unidades precisam enxergar a mesma pessoa, o mesmo produto, o mesmo pedido? A outra é sobre **modo de trabalhar**: elas precisam executar os passos do mesmo jeito? Weill e Ross chamam a primeira de integração e a segunda de padronização, e cruzam as duas para chegar a quatro modelos de operação. O levantamento deles, com mais de 1.500 empresas, encontrou os quatro em proporções parecidas [@weillross2008, p. 1].

| | Padronização baixa | Padronização alta |
|---|---|---|
| **Integração alta** | Coordenação: cada unidade trabalha a seu modo e compartilha os dados | Unificação: mesmos dados e mesmos passos |
| **Integração baixa** | Diversificação: unidades quase independentes | Replicação: mesmos passos, dados separados |

O hospital da aula precisa de coordenação. A farmácia e a internação não trabalham do mesmo jeito, e as duas precisam saber que a pessoa é a mesma. Uma rede de franquias de lavanderia tende à replicação: a loja de uma cidade segue o manual da outra e não precisa conhecer a clientela dela.

O quadro serve para evitar um erro frequente, o de padronizar passos quando o problema era de dados. A mesa que obriga a farmácia a usar a tela da internação, para resolver a falta de um identificador comum, cobra um preço alto por uma coisa que ninguém pediu. A aula [aula:capacidade] ajuda a separar o que a organização faz de como ela faz.

O livro que os dois escreveram com David Robertson acrescenta três cuidados que o relatório curto não traz.

- **Escolher um modelo é também recusar.** Ele facilita as iniciativas que combinam com suas premissas e atrapalha as outras [@ross2006, p. 26]. Uma transportadora dos Estados Unidos, muito padronizada, quis vender logística sob medida. A base que servia aos caminhões não servia ao negócio novo, e ela montou outra, com gestão e sistemas separados [@ross2006, p. 42-43].
- **O modelo tem um nível.** A empresa pode ter um no conjunto e outro em cada divisão [@ross2006, p. 30, 40]. O hospital pode coordenar farmácia e internação e, ao mesmo tempo, replicar os mesmos passos em seus postos de coleta. "Qual é o nosso modelo?" só tem resposta depois de "de que parte estamos falando?".
- **O nome fica reservado para o alto.** Os autores chamam de arquitetura corporativa a lógica geral, e põem abaixo dela as arquiteturas detalhadas de processo, dados, aplicações e tecnologia, que o livro deixa de fora [@ross2006, p. 48-49]. Quem o cita para defender um repositório de diagramas está usando o nome para outra coisa.

## Decidir junto não significa decidir no centro
Hayek descreveu em 1945 o outro lado do problema. Existe um conhecimento de circunstâncias particulares, de tempo e lugar, que só quem está no local possui, e que se perde quando é resumido para um planejador distante. Por isso a decisão deveria ficar com essa pessoa. No mesmo texto ele acrescenta que ela não pode decidir só com o que enxerga em volta, porque precisa ajustar a escolha ao resto do sistema [@hayek1945]. Hayek discutia economias inteiras, e não empresas. O dilema é o mesmo: a informação está espalhada e a consequência é compartilhada.

Vale separar três papéis que a frase "a arquitetura decide" costuma misturar:

1. **Quem informa.** As pessoas que conhecem a circunstância local.
2. **Quem decide.** Quem responde pela escolha e pode escolher contra a opinião de alguém.
3. **Quem verifica.** Quem olha, meses depois, se a decisão foi seguida e se o motivo continua de pé.

Weill e Ross deram nomes aos arranjos possíveis depois de estudar perto de 300 empresas. Vão do mais central, a monarquia de negócio, em que a alta direção decide, até a anarquia, em que cada pessoa ou grupo pequeno decide por si. No meio estão a monarquia de tecnologia, o arranjo federal, o duopólio entre tecnologia e uma área, e o feudal. A observação que interessa aqui é que uma mesma empresa usa arranjos diferentes para decisões diferentes, e que não apareceu uma fórmula única melhor [@weillross2004, p. 1, 4-5].

A mesa do hospital é um arranjo federal, usado para poucas decisões. O resto do hospital é feudal, de propósito.

## Com o que ela é confundida
- **Governança de tecnologia** define quem tem direito de decidir e quem presta contas. A arquitetura corporativa usa esses direitos e traz conteúdo para a decisão. A aula [aula:cobit] separa governança de gestão.
- **Arquitetura de solução** decide como um sistema atende ao que se pediu dele. Vira assunto corporativo quando a solução cria uma obrigação para outra área, como um formato, um identificador ou um prazo de guarda.
- **Estratégia** escolhe onde a organização quer estar. A arquitetura corporativa mostra o que essa escolha exige e o que ela impede.
- **Inventário de sistemas** responde "o que existe?". Só vira arquitetura quando alguém o usa para escolher algo. A aula [aula:catalogos] parte da decisão para o artefato.

A segunda confusão é a mais persistente, porque muitas vezes as duas funções são da mesma pessoa. Cinco perguntas as separam. O quadro é prática da autora, e não resultado de pesquisa, preenchido para o hospital.

| | De soluções | Corporativa |
|---|---|---|
| Pergunta | Como o sistema novo da farmácia dá certo? | O que faz todos os projetos darem menos trabalho? |
| De onde vem o escopo | Do projeto | Do risco que atravessa as áreas |
| O que entrega | O sistema em uso no balcão | O identificador que as quatro áreas usam |
| Prazo | Um ou dois trimestres | De um a três anos |
| De onde vem a autoridade | Do conhecimento técnico, naquele projeto | Do que ela escreve e do uso que os outros fazem |

Em uma organização menor, uma pessoa só faz as duas. Funciona se ela disser de qual está falando: "como soluções, quero a farmácia pronta em março; como corporativa, pergunto quem vai traduzir o número dela depois". O nome do cargo importa menos do que combinar o que a pessoa faz.

## Uma terça-feira das duas funções, hora por hora
O quadro diz a diferença. Um dia mostra. No Santa Aurora, Jussara cuida da arquitetura corporativa: prepara a mesa, guarda as decisões e escreve o que vale para as quatro áreas. Caetano faz a arquitetura de soluções do sistema novo da farmácia. A história é fictícia, e o desenho do dia vem da prática da autora.

| Hora | Jussara, corporativa | Caetano, de soluções |
|---|---|---|
| 8h30 | Lê os pedidos de compra da semana. Um leitor de etiquetas da farmácia vai gravar um número próprio de paciente, e ninguém levou isso à mesa | Fica meia hora no balcão da farmácia, olhando a fila |
| 9h30 | Liga para Noa: "quem mais vai ler esse número?". Noa não sabe. Jussara também não | Acerta com Noa o que "entregue" quer dizer: separado na prateleira ou na mão da pessoa |
| 10h30 | Tempo protegido. Termina a página que explica como usar o identificador comum, com um exemplo preenchido | Desenha três opções para o leitor, com custo e prazo |
| 13h30 | Ouve Lúcia, da internação, que redigita o número em toda alta | Fala com o fornecedor e com quem cuida da segurança. Uma das opções cai |
| 15h | Encontra Caetano por vinte minutos | Encontra Jussara por vinte minutos |
| 16h | Envia a pauta da próxima mesa, com uma semana de antecedência, e atualiza a lista de riscos | Escreve o registro da escolha e pede que o time leia |

Às 15h, as duas funções se tocam.

"O fornecedor cobra uma semana a mais para usar o identificador comum", diz Caetano. "Para o meu projeto, o número próprio é melhor."

"Para o seu projeto, é", responde Jussara. "E a Lúcia passa a digitar mais um número em cada alta. Quem conta isso para a Noa, você ou eu?"

Caetano leva as duas contas à farmácia. Jussara põe na pauta uma pergunta: o orçamento comum paga essa semana? Ela não mandou em ninguém. Tornou visível, antes da compra, um custo que apareceria depois em outra área. Que decisão sobe, e quem assina com ela, é assunto dos cinco níveis de [aula:adr].

O bom dia de cada um também é diferente. O de Caetano termina com o time sabendo o que construir e por quê. O de Jussara termina com uma mensagem do laboratório: usaram a página do identificador em um formulário novo, e ninguém tinha pedido.

Repare em quanto do dia foi ouvir, escrever e voltar a uma conversa. Os estudos que lemos encontram o mesmo tipo de trabalho. Em 18 entrevistas com pessoas que fazem ou dirigem arquitetura corporativa, Sherah Kurnia e colegas acharam oito áreas de atividade, do mapa de capacidades à revisão de projetos. Três não dependiam de nenhum documento em especial: coordenar pessoas, aconselhar e examinar uma empresa antes de comprá-la. A coordenação se apoiava mais na fala que no papel [@kurnia2020, p. 5587-5590]. No Brasil, Mayara Figueiredo e colegas entrevistaram 22 pessoas de nove empresas. Cada tipo de arquitetura fazia trabalho técnico e não técnico, e o segundo era sobretudo comunicar e coordenar [@figueiredo2014, p. 1244]. O que mudava era a outra ponta da conversa. Na descrição de uma das pessoas ouvidas, a corporativa fala com a presidência e a chefia de tecnologia, a de soluções com a direção e a arquitetura do cliente, e a técnica com quem desenvolve [@figueiredo2014, p. 1241].

::: limite Quantas horas vão para cada coisa?
Esses estudos perguntaram o que as pessoas fazem. Nenhum mediu horas. Procuramos um estudo de campo que acompanhasse a semana de quem faz arquitetura com relógio ou diário, e não encontramos nesta busca. O resumo de um trabalho sueco de 2015, com dez grandes organizações, já avisava que há poucos estudos dessa profissão no dia a dia [@besker2015]. Desconfie de quem trouxer uma porcentagem exata.
:::

### A semana tem um ritmo, e as emergências o quebram
A semana de Jussara segue um modelo da autora.

| Dia | O que ela protege | O que sai dali |
|---|---|---|
| Segunda | Os rascunhos parados, antes das reuniões | Um texto que volta a circular |
| Terça | Uma conversa com uma área | O rascunho que nasceu da conversa |
| Quarta | Mapa, roteiro e riscos; uma hora aberta para quem quiser aparecer | Uma dependência que ninguém tinha escrito |
| Quinta | A mesa, a cada quinze dias; na outra semana, um caminho pronto para as áreas usarem | Decisões com nome e data |
| Sexta | Três linhas para a diretora: observei, risco, próximo passo | A pauta da semana seguinte |

Custo e riscos voltam todo mês, o roteiro e o mapa a cada trimestre, os princípios uma vez por ano. Na sexta, ela se faz uma pergunta: "o que fiz por reação e poderia ter previsto?".

A meta da autora é perto de 60% do tempo em pauta própria e 40% em conversas e consultas. É regra de bolso, sem estudo. Serve como alarme: duas semanas seguidas com menos de 40% de pauta própria pedem uma conversa sobre prioridade. Uma queda de sistema derruba o quadro inteiro, e tudo bem. O que importa é voltar a ele na segunda-feira seguinte.

E Caetano? A semana dele obedece ao projeto. Perto da entrega, some o tempo protegido. Quando a farmácia estiver em uso, ele começa outro projeto, e Jussara continua com o mesmo identificador.

# imagine
## Onde o prédio ajuda e onde ele engana
A imagem do prédio acerta em três pontos. A parede que sustenta todos existe antes da discussão sobre ela. Quem mexe sozinho causa dano a quem não estava na conversa. E a maior parte das escolhas continua sendo de cada família.

Ela engana em três outros.

- **A parede de um prédio é visível.** Na organização, a parede comum costuma ser descoberta quando alguém a derruba. Quase ninguém desenhou o fato de que a farmácia depende do prazo de guarda do laboratório. Boa parte do trabalho é tornar visível uma dependência que já existe.
- **O prédio fica parado.** A empresa compra outra, vende uma unidade, muda de regra. Uma escolha local pode virar parede comum sem que ninguém mexa nela, no dia em que a segunda área começa a usar o dado.
- **As famílias têm voto igual.** Nas organizações, uma área traz a receita, outra tem a diretora que fala mais alto, e outra nem é convidada. A imagem da assembleia de moradores esconde o poder. Weill e Ross contam o caso de uma empresa de transporte em que a chefia de tecnologia foi mandada cortar gastos e passou a cobrar das áreas pelo serviço. As áreas contrataram técnicos por conta própria. O orçamento central caiu, o gasto total subiu, e os serviços locais prejudicaram a integridade dos dados e o atendimento a clientes comuns [@weillross2004, p. 2]. Ninguém ali ignorava onde estava a parede. Cada um respondeu ao incentivo que recebeu.

Por isso, depois de perguntar "de quem é a parede?", faça uma segunda pergunta: "o que acontece com quem respeita a parede e paga por isso?".

# preveja
## A previsão muda conforme quem prevê
O exercício do hospital pede uma previsão com números dados. Na prática, os números vêm da opinião de alguém, e a posição da pessoa muda a resposta.

Foorthuis e colegas perguntaram a mesma coisa a quem **cria** a arquitetura e a quem **usa** a arquitetura em projetos, em organizações dos Países Baixos. Excluíram as pessoas que faziam os dois papéis. Os grupos discordaram em várias perguntas, e sempre na mesma direção: quem cria avalia melhor [@foorthuis2010, p. 11-12].

| Afirmação | Quem cria | Quem usa | Valor-p |
|---|---|---|---|
| A arquitetura é, em geral, um bom instrumento | 71,0% | 53,3% | 0,009 |
| Dá uma imagem clara do futuro desejado | 81,0% | 66,3% | 0,017 |
| Serve de referência para as pessoas se comunicarem | 53,5% | 35,6% | 0,011 |
| Projetos que a seguem entregam a qualidade desejada com mais frequência | 75,4% | 42,3% | menor que 0,001 |
| As normas se prestam a várias interpretações, sempre ou com frequência | 20,8% | 39,8% | 0,004 |

```svg alt="Cinco linhas com dois pontos cada. Quem cria está à direita de quem usa em quatro delas; na norma ambígua a ordem se inverte" legenda="Cada linha é uma pergunta. O círculo é quem cria a arquitetura, e o quadrado, quem a usa. Quanto mais longa a barra entre os dois, maior a distância. Na última linha a ordem se inverte."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><circle cx="30" cy="18" r="7" fill="#6aaeff"/><text x="44" y="23" font-size="15" fill="#e6edf3" text-anchor="start">quem cria</text><rect x="203" y="11" width="14" height="14" fill="#facc15"/><text x="224" y="23" font-size="15" fill="#e6edf3" text-anchor="start">quem usa</text><text x="24" y="56" font-size="15" fill="#d3dde8" text-anchor="start">Bom instrumento</text><path d="M24 72H374" stroke="#2a3139" stroke-width="2"/><path d="M210.5 72H272.5" stroke="#a9b7c6" stroke-width="4"/><circle cx="272.5" cy="72" r="7" fill="#6aaeff"/><rect x="203.5" y="65" width="14" height="14" fill="#facc15"/><text x="198.5" y="78" font-size="15" fill="#facc15" text-anchor="end">53,3%</text><text x="284.5" y="78" font-size="15" fill="#6aaeff" text-anchor="start">71%</text><text x="24" y="104" font-size="15" fill="#d3dde8" text-anchor="start">Imagem do futuro</text><path d="M24 120H374" stroke="#2a3139" stroke-width="2"/><path d="M256.0 120H307.5" stroke="#a9b7c6" stroke-width="4"/><circle cx="307.5" cy="120" r="7" fill="#6aaeff"/><rect x="249.0" y="113" width="14" height="14" fill="#facc15"/><text x="244.0" y="126" font-size="15" fill="#facc15" text-anchor="end">66,3%</text><text x="319.5" y="126" font-size="15" fill="#6aaeff" text-anchor="start">81%</text><text x="24" y="152" font-size="15" fill="#d3dde8" text-anchor="start">Ajuda a conversar</text><path d="M24 168H374" stroke="#2a3139" stroke-width="2"/><path d="M148.6 168H211.2" stroke="#a9b7c6" stroke-width="4"/><circle cx="211.2" cy="168" r="7" fill="#6aaeff"/><rect x="141.6" y="161" width="14" height="14" fill="#facc15"/><text x="136.6" y="174" font-size="15" fill="#facc15" text-anchor="end">35,6%</text><text x="223.2" y="174" font-size="15" fill="#6aaeff" text-anchor="start">53,5%</text><text x="24" y="200" font-size="15" fill="#d3dde8" text-anchor="start">Projeto com qualidade</text><path d="M24 216H374" stroke="#2a3139" stroke-width="2"/><path d="M172.0 216H287.9" stroke="#a9b7c6" stroke-width="4"/><circle cx="287.9" cy="216" r="7" fill="#6aaeff"/><rect x="165.0" y="209" width="14" height="14" fill="#facc15"/><text x="160.0" y="222" font-size="15" fill="#facc15" text-anchor="end">42,3%</text><text x="299.9" y="222" font-size="15" fill="#6aaeff" text-anchor="start">75,4%</text><text x="24" y="248" font-size="15" fill="#d3dde8" text-anchor="start">Norma ambígua</text><path d="M24 264H374" stroke="#2a3139" stroke-width="2"/><path d="M96.8 264H163.3" stroke="#a9b7c6" stroke-width="4"/><circle cx="96.8" cy="264" r="7" fill="#6aaeff"/><rect x="156.3" y="257" width="14" height="14" fill="#facc15"/><text x="84.8" y="270" font-size="15" fill="#6aaeff" text-anchor="end">20,8%</text><text x="175.3" y="270" font-size="15" fill="#facc15" text-anchor="start">39,8%</text></svg>
```

A última linha merece atenção. Quem escreveu a norma acha que ela está clara. Quem precisa cumpri-la enxerga ambiguidade com quase o dobro da frequência. O estudo lembra que nenhum dos lados é neutro: quem cria está comprometido com a própria obra, e quem usa sente o esforço local sem ver o ganho do conjunto [@foorthuis2010, p. 12].

## Quatro previsões que costumam falhar
**"Se coordenar é importante, o melhor é centralizar."** Parece óbvio e não vale sempre. A parte *Veja acontecer* mostra um modelo em que deixar a decisão com as áreas ganha mesmo quando coordenar importa muito, desde que elas se preocupem um pouco umas com as outras.

**"Mais maturidade traz mais resultado."** O artigo sobre o Commerzbank resume um levantamento do MIT em que níveis altos de maturidade não se correlacionavam com o alcance dos objetivos de negócio [@beese2022, p. 93]. Um relatório anterior do mesmo centro descrevia notas de benefício subindo com o estágio [@rossweill2005, p. 2-3]. O livro de 2006 mostra que nem ali a subida é lisa: na passagem para o terceiro de quatro estágios, a rapidez da tecnologia quase não melhora e o ganho estratégico é menor [@ross2006, p. 96, 100]. A aula [aula:maturidadeea] retoma o conflito.

**"Quem fica perto da presidência consegue mais."** Uma dissertação do MIT com 18 agências do governo de Singapura cruzou a distância entre a chefia de arquitetura e a presidência com a maturidade declarada. Nenhum padrão claro apareceu [@wong2013, p. 35]. São poucos casos e respostas da própria agência, então isso não prova que a distância é irrelevante. Mostra que a crença não tem ali o apoio que se imagina.

**"Se a diretoria aprovar formalmente, os projetos vão seguir."** Na pesquisa holandesa com 293 pessoas, a aprovação formal teve associação negativa com a conformidade, depois de controladas as outras práticas [@foorthuis2016, p. 18]. O estudo oferece duas explicações, burocracia e acomodação, e não testa nenhuma.

::: exemplo Um teste de cinco minutos antes da reunião
Peça que cada área escreva, sem conversar, quantas áreas a escolha atinge e quantos dias levaria para desfazer. Compare os papéis. Se os números de alcance divergem, a reunião começa descobrindo dependências. Se os de volta divergem, alguém sabe de um custo que os outros desconhecem. A divergência é a informação mais valiosa da folha, e a média a esconderia. O procedimento é sugestão desta aula, sem estudo que meça seu efeito.
:::

# rodar
## A régua do hospital aguenta mudar o limite?
O limite de 20 dias foi inventado. Antes de usar um número assim, vale perguntar quanto a resposta depende dele. A tabela abaixo muda o limite, de 0 a 130 dias, e mostra quais escolhas vão para a mesa.

| Limite | O que vai para a mesa |
|---|---|
| 0 dia | Identificador, prazo dos exames e horário do aviso |
| De 1 a 89 dias | Identificador e prazo dos exames |
| De 90 a 119 dias | Identificador |
| 120 dias ou mais | Nada |

Para refazer a tabela no papel, separe primeiro as três escolhas que atingem mais de uma área: o identificador, com 120 dias, o prazo dos exames, com 90, e o aviso, com 1. Cada uma sai da mesa quando o limite alcança o seu número de dias, porque a regra pede **mais** dias que o limite.

Qualquer limite de 1 a 89 dias dá a mesma pauta. A equipe pode parar de discutir se o certo é 15, 20 ou 30. A conta muda aos 90 dias, porque o prazo de guarda dos exames sai da mesa. Esse é o ponto que merece conversa: a estimativa de 90 dias para refazer o prazo é boa? Se ela puder ser 120 ou 60, a posição dessa escolha depende de uma suposição, e não do limite.

A isso se dá o nome de **análise de sensibilidade**: mudar uma entrada por vez e ver se a decisão muda. Quando não muda, a discussão sobre aquele número pode acabar.

## Um modelo de quem deve decidir, com gente que defende o próprio lado
A pergunta "centralizar ou deixar com as áreas?" ganhou um tratamento formal de Alonso, Dessein e Matouschek. O modelo é pequeno e cabe na mesa do hospital [@alonso2008].

Há duas áreas. Cada uma conhece a própria necessidade local, $\theta_1$ ou $\theta_2$, e a outra não a conhece. Cada área tem uma decisão, $d_1$ ou $d_2$. A perda da área 1 soma dois termos: ficar longe do que ela precisa e ficar longe do que a outra escolheu.

$$ \text{perda}_1 = (d_1 - \theta_1)^2 + \delta\,(d_1 - d_2)^2 $$

O número $\delta$ mede quanto importa coordenar. O número $\lambda$, entre 1/2 e 1, mede o quanto cada responsável puxa para a própria área: 1/2 é quem se importa igualmente com as duas, e 1 é quem só vê a sua. As pessoas conversam antes da decisão, e ninguém é obrigado a dizer a verdade inteira.

Há dois arranjos. No **central**, uma direção que quer o melhor para o conjunto ouve as duas e decide tudo. No **distribuído**, as áreas conversam entre si e cada uma decide a sua parte.

O que o modelo mostra contraria o reflexo de centralizar:

- Quanto mais importa coordenar, **pior** fica a conversa com a direção. Cada área sabe que a direção vai impor um meio-termo e exagera para puxá-lo [@alonso2008].
- Quanto mais importa coordenar, **melhor** fica a conversa entre as áreas, porque um desencontro passa a custar caro para as duas.
- Se o viés é pequeno, com $\lambda$ abaixo de 17/28, perto de 0,61, o arranjo distribuído vence para qualquer necessidade de coordenar maior que zero.
- Se a necessidade de coordenar é pequena, o distribuído vence para qualquer viés.
- O central vence quando as duas coisas crescem juntas: áreas muito voltadas para si **e** necessidade alta de coordenar.

As contas usam as fórmulas da proposição 4 do artigo. Os valores são perdas, em uma escala em que a incerteza total vale 1. Menor é melhor. A coluna **Ideal** é o que se perderia com informação perfeita. Quem preferir pode pular as fórmulas e ir direto à tabela.

$$ e_c = \frac{(2\lambda-1)\,\delta}{\lambda+\delta} \qquad e_d = \frac{(2\lambda-1)(\lambda+\delta)}{\lambda(1-\lambda)+\delta} \qquad r = \frac{e}{3+4e} $$

A letra $e$ é quanto cada lado exagera ao falar, e $r$ é a informação que se perde na conversa por causa disso. O índice $c$ é do arranjo central, e $d$, do distribuído. Com esses números, a perda ideal é $I$, a do central é $C$ e a do distribuído é $D$:

$$ I = \frac{2\delta}{1+4\delta} \qquad C = I + (1-I)\,r_c \qquad D = \frac{2(\lambda^2+\delta)\,\delta}{(\lambda+2\delta)^2} + b\,r_d $$

$$ b = \frac{\delta^2\,(4\lambda^3+6\lambda^2\delta+2\delta^2-\lambda^2)}{(\lambda+\delta)^2(\lambda+2\delta)^2} $$

| Viés | $\delta$ | Ideal | Central | Distribuído | Perde menos |
|---|---|---|---|---|---|
| 0,55 | 0,1 | 0,143 | 0,1472 | 0,1443 | distribuído |
| 0,55 | 0,25 | 0,250 | 0,2575 | 0,2542 | distribuído |
| 0,55 | 1 | 0,400 | 0,4119 | 0,4101 | distribuído |
| 0,55 | 4 | 0,471 | 0,4845 | 0,4839 | distribuído |
| 0,8 | 0,1 | 0,143 | 0,1603 | 0,1521 | distribuído |
| 0,8 | 0,25 | 0,250 | 0,2800 | 0,2774 | distribuído |
| 0,8 | 1 | 0,400 | 0,4462 | 0,4579 | central |
| 0,8 | 4 | 0,471 | 0,5235 | 0,5318 | central |
| 1 | 0,1 | 0,143 | 0,1660 | 0,1576 | distribuído |
| 1 | 0,25 | 0,250 | 0,2895 | 0,2957 | central |
| 1 | 1 | 0,400 | 0,4600 | 0,5000 | central |
| 1 | 4 | 0,471 | 0,5389 | 0,5667 | central |

Faça uma linha à mão para ver de onde ela vem. Com viés 1 e $\delta = 1$, a perda ideal é $2/5 = 0{,}4$. No central, o exagero é $1/2$, e o ruído, $0{,}5/5 = 0{,}1$. A perda fica em $0{,}4 + 0{,}6 \times 0{,}1 = 0{,}46$. No distribuído, o exagero é $2/1 = 2$, e o ruído, $2/11 \approx 0{,}182$. O primeiro termo é $4/9 \approx 0{,}444$, e $b = 11/36 \approx 0{,}306$. A perda fica em $0{,}444 + 0{,}306 \times 0{,}182 \approx 0{,}5$. O central vence por 0,04.

Volte à tabela e leia as linhas em que o viés é 0,55. O distribuído ganha em todas, e a diferença quase some quando $\delta$ chega a 4. Agora as linhas do viés 1. Com $\delta = 0{,}1$ o distribuído ainda ganha. A partir de 0,25 o central assume. O que muda a resposta é a combinação.

```svg alt="Mapa com duas regiões. A de decidir no centro ocupa o alto à direita, com viés grande e coordenação importante. A de decidir nas áreas ocupa o resto" legenda="Para a direita, coordenar importa mais. Para cima, cada pessoa puxa mais para a própria área. O centro só vence no canto em que as duas coisas são grandes. Abaixo da linha tracejada, as áreas vencem sempre."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="62" y="36" width="310" height="170" fill="#173a30"/><path d="M112.1 36 L112.1 36.0 L114.3 47.1 L116.5 56.5 L118.7 64.7 L120.9 72.0 L123.1 78.4 L125.3 84.0 L127.5 89.1 L138.6 108.3 L151.8 123.1 L165.1 132.9 L178.3 140.0 L191.6 145.4 L204.8 149.6 L218.1 152.9 L231.3 155.7 L244.6 158.0 L257.8 160.0 L271.1 161.7 L284.3 163.1 L297.6 164.4 L310.8 165.6 L324.1 166.6 L337.3 167.5 L350.6 168.4 L363.8 169.1 L372 169.6L372 36z" fill="#322a46" stroke="#c084fc" stroke-width="3"/><path d="M62 36V206H372" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="62" y="22" font-size="15" fill="#a9b7c6" text-anchor="start">viés para a própria área</text><text x="217" y="250" font-size="15" fill="#a9b7c6" text-anchor="middle">quanto importa coordenar</text><text x="62" y="228" font-size="15" fill="#a9b7c6" text-anchor="start">pouco</text><text x="372" y="228" font-size="15" fill="#a9b7c6" text-anchor="end">muito</text><text x="54" y="44" font-size="15" fill="#a9b7c6" text-anchor="end">1</text><text x="54" y="210" font-size="15" fill="#a9b7c6" text-anchor="end">0,5</text><text x="54" y="174.57142857142858" font-size="15" fill="#a9b7c6" text-anchor="end">0,61</text><path d="M62 169.6H372" stroke="#a9b7c6" stroke-width="1.5" stroke-dasharray="4 5"/><text x="270" y="90" font-size="17" fill="#c084fc" text-anchor="middle" font-weight="700">decidir</text><text x="270" y="111" font-size="17" fill="#c084fc" text-anchor="middle" font-weight="700">no centro</text><text x="76" y="194" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">decidir nas áreas</text></svg>
```

::: limite Até onde levar esse resultado
São duas áreas do mesmo tamanho, uma conversa única, decisão simultânea e uma direção sem interesses próprios. Os autores estudam variações e mostram que áreas de tamanho muito diferente mudam a conclusão [@alonso2008]. O modelo também não tem custo de reunião, nem fila, nem legado. Use-o para fazer perguntas, e não para tirar um número da sua empresa: "as pessoas desta mesa ganham alguma coisa quando a outra área vai bem?".
:::

A consequência prática é incomum em textos de arquitetura. Diante de áreas que não coordenam, existem dois remédios. Um é tirar a decisão delas. O outro é mexer no viés: metas compartilhadas, orçamento comum para a parte comum, rodízio de pessoas. O segundo age sobre $\lambda$ e preserva o conhecimento local.

## A plataforma muda a conta sem precisar de ordem
Existe uma saída que não tira a decisão das áreas nem pede que elas pensem no conjunto. Uma equipe constrói a parte comum e a oferece pronta. Chame de $P$ o custo de construí-la, pago uma vez, e de $b'$ o que cada área gasta para usá-la.

$$ C_{\text{plataforma}} = P + n\,b' $$

A diferença importante está em $b'$. Se usar a plataforma custa à área **menos** do que fazer o próprio, isto é, se $b' < a$, cada uma a escolhe por interesse. A externalidade da parte *A ideia* desaparece da decisão, porque o que é bom para a área passou a ser bom para o conjunto.

| Situação, em dias | Cada área com o seu | Comum imposto | Plataforma com $P = 20$ e $b' = 1$ |
|---|---|---|---|
| Hospital: 4 áreas, 6 pares | 42 | 24 | 24 |
| Rede com 8 áreas e 10 pares | 74 | 48 | 28 |
| Duas áreas, 1 par | 11 | 12 | 22 |

As três linhas usam os mesmos $a = 3$, $b = 6$ e $t = 5$. A plataforma ganha com escala e perde feio quando é construída para duas áreas. Ela tem ainda um risco que a fórmula não mostra: $P$ é gasto **antes** de alguém usar. Se a equipe central errar o que as áreas precisam, $b'$ sobe, ninguém adota e o dinheiro já foi. Por isso a adoção voluntária é também uma medida: uma plataforma que só cresce por obrigação provavelmente tem $b' > a$.

## Quando as equipes são ágeis, o conflito aparece na agenda
Equipes que entregam a cada duas semanas e uma área que pensa em anos vivem em relógios diferentes. Uludağ, Kleehaus, Reiter e Matthes entrevistaram pessoas dos dois lados, e gestores, em cinco grandes empresas alemãs, em 20 entrevistas [@uludag2019].

A pergunta final foi se a pessoa recomendaria alguém da arquitetura corporativa a uma equipe ágil. O estudo usou um índice que subtrai quem não recomendaria de quem recomendaria com entusiasmo. Entre os 8 integrantes de equipes, o resultado foi −37,5. Entre as 13 pessoas da própria arquitetura, foi 76,9. Entre os 4 gestores, 100 [@uludag2019, p. 7]. São números minúsculos, que não representam empresas alemãs. O formato lembra o estudo holandês da parte *Preveja*: a satisfação cresce com a distância do problema.

O que as equipes pediram ajuda mais do que o índice. Elas queriam contato direto e mais frequente, participar da definição do alvo e receber ajuda prática, e não só princípios. Achavam os modelos abstratos demais. As pessoas da arquitetura concordavam com boa parte disso e diziam não ter tempo [@uludag2019, p. 5-7].

Um segundo estudo mudou a estrutura para ver o que acontecia. Em uma empresa de pagamentos com seis equipes, uma única pessoa de arquitetura decidia tudo e admitia que o acúmulo atrasava as decisões. Salameh e Bass deram a pessoas das equipes o papel de responsáveis por arquitetura, reuniram todas em um grupo e deixaram com quem decidia sozinho as questões da empresa inteira. Depois de nove semanas de observação e seis entrevistas, quem participou relatou decisões mais próximas das equipes e mais alinhamento [@salameh2020]. Foi uma equipe e dois grupos de especialidade, avaliados por quem viveu a mudança.

Os dois estudos apontam para o mesmo desenho, que a régua do hospital já sugeria. A decisão que só afeta a equipe fica na equipe. A que cruza equipes vai para um grupo formado **por elas**. E a arquitetura corporativa guarda o tempo escasso para o que é caro de desfazer.

## O que empresas de verdade fazem com essa escolha
Kristina McElheran testou a ideia onde ela nos interessa, na compra de sistemas. Juntou uma base comercial sobre tecnologia, coletada de 1996 a 1998, ao censo industrial dos Estados Unidos de 1997. Ficou com cerca de 6.700 fábricas de mais de 3.000 empresas e verificou, em cada uma, se a compra de sistemas era decidida ali ou na matriz [@mcelheran2010].

| O que muda na fábrica ou na empresa | O que acontece com a chance de a decisão ser local |
|---|---|
| A fábrica pesa mais nas vendas da empresa (um desvio-padrão a mais) | Sobe quase 22 pontos percentuais, sobre uma média de 62% |
| A fábrica faz algo fora do negócio principal da empresa | Sobe até 14%, conforme o modelo |
| A empresa está no quarto superior de troca de produtos entre as fábricas, entre as que trocam algo | Cai cerca de 7,7 pontos percentuais |
| A empresa inteira é maior em vendas (um desvio-padrão a mais) | Cai mais de 14 pontos percentuais |

Os números vêm das páginas 24 a 27 do trabalho [@mcelheran2010, p. 24-27]. Três detalhes dão peso ao estudo.

- **A mesma empresa faz as duas coisas.** Entre empresas com mais de 10 fábricas, 90% tinham entre 15% e 84% dos locais com decisão própria [@mcelheran2010, p. 20]. "Somos centralizados" quase nunca descreve uma empresa inteira.
- **Há um teste de contraste.** Computadores pessoais não precisam ser iguais para que duas fábricas trabalhem juntas. Se a troca de produtos centraliza a compra por necessidade de coordenar, ela não deveria afetar a compra de PCs. E não afetou de forma estatisticamente significativa [@mcelheran2010, p. 28].
- **Uma previsão do modelo anterior falhou.** O trabalho não encontrou a volta da decisão local quando a coordenação é importantíssima [@mcelheran2010, p. 28]. A teoria orienta, e esse pedaço dela não apareceu nesses dados.

São correlações, de fábricas americanas dos anos 1990. A autora mostra quem decide, e não quem decide **melhor**. Uma empresa pode ter centralizado por hábito.

## Uma década em um banco, com três respostas diferentes
O caso mais detalhado que encontramos acompanha a arquitetura corporativa do Commerzbank, na Alemanha, de 2008 a 2018. Ele se apoia em 218 conjuntos de notas e apresentações, documentos públicos e dez entrevistas de 2017 [@beese2022, p. 96].

**Antes de 2008.** A área era vista como torre de marfim. Um entrevistado resumiu seu alcance como definir a versão do Java [@beese2022, p. 97].

**De 2008 a 2011, crise e fusão.** O resultado operacional caiu de 2.513 milhões de euros positivos em 2007 para 2.270 milhões negativos em 2009, e o banco absorveu o Dresdner Bank. Havia pouco dinheiro e um alvo claro. O controle foi formal: recursos racionados, arquitetura-alvo definida de cima, pessoas de arquitetura dentro dos projetos da fusão. O banco terminou a integração e eliminou sistemas duplicados em prazo considerado curto [@beese2022, p. 97-98].

**De 2012 a 2016, reconstrução.** Com investimento e sem alvo pronto, a equipe concluiu que orientação não se impõe com um desenho. Passou a construir o alvo em comitês com negócio e tecnologia. Os projetos começaram a pedir ajuda por conta própria [@beese2022, p. 98-99].

**De 2016 a 2018, inovação.** A equipe cresceu e trabalhou mais por influência. A procura foi tanta que faltou tempo para as próprias arquitetas e arquitetos se alinharem, e parte dos processos formais voltou [@beese2022, p. 99].

A conclusão do estudo é que não existe um modo certo de fazer arquitetura corporativa. Existe uma combinação de controles que precisa mudar quando a situação muda. O controle formal age depressa e serve quando há alvo e escassez. O informal demora e serve quando ninguém sabe o alvo [@beese2022, p. 100-101].

::: limite Um caso contado também por quem participou dele
Um dos autores trabalha no banco e a colaboração começou em 2008. O próprio artigo diz que a análise se limita a uma organização. Não há um banco igual que tenha feito diferente para comparar, e a fusão pode ter dado certo por outros motivos. O caso ensina a pergunta "que controle serve agora?", e não a receita de cada fase.
:::

# linhas
## Por que as duas condições se multiplicam
A régua da primeira passada pede alcance **e** custo de volta. A palavra "e" tem uma razão que dá para derivar.

Suponha que uma escolha local tenha chance $q$ de se mostrar errada para o conjunto. Se der errado, $k$ outras áreas sofrem, cada uma, $s$ dias de prejuízo por mês. O erro leva $r$ meses para ser desfeito. O prejuízo esperado que a área que decidiu não vê é:

$$ E = q \cdot k \cdot s \cdot r $$

É um produto. Se $k = 0$, ninguém mais sofre, e $E$ é zero por maior que seja $r$: são os gráficos do laboratório. Se $r$ é quase zero, o erro some antes de machucar: é o horário do aviso. A soma dos dois critérios, "alcance mais custo de volta", colocaria os gráficos na mesa por serem caros. O produto não coloca.

A mesa comum custa tempo. Se ela consome $M$ dias de trabalho por decisão, vale levar a escolha quando $E > M$. No hospital, a mesa ocupa quatro pessoas por meio dia. Se tratar de uma só decisão, $M = 2$ dias, sem contar a espera. Com $q = 0{,}3$, $k = 3$, $s = 1$ e $r = 4$ meses, o identificador dá $E = 3{,}6$. Vai para a mesa. O aviso, com $k = 1$ e $r = 0{,}05$, dá 0,015. Fica com a equipe. Os valores de $q$ e $s$ são inventados, e a conta serve para mostrar quais perguntas a régua resume: qual a chance de dar errado, quem sente, quanto dói e por quanto tempo.

## Esperar também é uma decisão
Custo de volta alto traz uma segunda pergunta: decidir agora ou esperar para saber mais? Considere adotar o identificador comum. Ele custa $K$ dias que não voltam. Se der certo, com chance $p$, rende $v$ dias no primeiro período e $V$ dali em diante. Se der errado, não rende nada. Esperar um período mostra se dá certo, ao preço de perder $v$.

::: teorema Quando decidir já vale mais que esperar
Suponha que $V > K$. Decidir agora supera esperar um período exatamente quando $p\,v > (1-p)\,K$.
:::

::: demonstracao
Decidindo agora, o valor esperado é $p\,(v + V) - K$, porque o custo é pago de qualquer jeito. Esperando, a organização só paga $K$ se souber que dá certo, e o faz porque $V > K$. O valor esperado é $p\,(V - K)$. A diferença entre agora e depois é $p\,v + p\,V - K - p\,V + p\,K = p\,v - (1-p)\,K$. Ela é positiva exatamente na condição do enunciado.
:::

O lado esquerdo é o que se perde esperando. O lado direito é o arrependimento esperado de ter decidido cedo. Com $K = 60$ e $v = 20$, a chance de acerto precisa passar de $60/80 = 0{,}75$. Uma equipe que diz "estou 70% segura" deveria esperar, ou então baratear o erro.

Baratear o erro é o trabalho mais produtivo da arquitetura. Se um piloto em duas áreas reduz a parte perdida de 60 para 15 dias, a chance exigida cai para $15/35$, perto de 0,43. A decisão é a mesma, e a porta de saída ficou mais larga. A aula [aula:relogiodecisao] trata do prazo de cada tipo de decisão.

::: limite Duas hipóteses que costumam falhar
O modelo supõe que esperar traz informação. Muitas vezes o comitê espera e nada é aprendido, e então a espera só custa. Ele também supõe que o mundo fica parado: enquanto a mesa pensa, cada área cria o próprio identificador, e $K$ cresce. Antes de adiar, escreva o que vai ser descoberto até a nova data e por quem.
:::

## Como a arquitetura corporativa chegaria ao resultado
Muitos textos ligam arquitetura a economia ou agilidade com uma seta só. O estudo com 293 pessoas de 116 organizações dos Países Baixos, coletado de outubro de 2009 a maio de 2010, tentou abrir essa seta [@foorthuis2016, p. 10-11]. O método estima vários caminhos ao mesmo tempo. Cada coeficiente, chamado $\beta$, diz quantos desvios-padrão o segundo fator varia, em média, quando o primeiro sobe um, mantidos os outros.

```svg alt="Diagrama de seis caixas. As práticas apontam para projetos seguem e entendem a organização; daí para capacidades; daí para os resultados do projeto e da organização. Cada seta tem um número" legenda="Siga as setas de cima para baixo. O número é o coeficiente de cada caminho. Não há seta direta das práticas até os resultados. Falta aqui a seta de entendimento para o projeto, de 0,21, tirada para não cruzar as outras."
<svg viewBox="0 0 400 346" font-family="system-ui"><rect width="400" height="346" fill="#0f1419"/><rect x="130" y="10" width="140" height="48" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200.0" y="30.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">práticas de</text><text x="200.0" y="48.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">arquitetura</text><rect x="12" y="104" width="126" height="48" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="75.0" y="124.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">projetos</text><text x="75.0" y="142.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">seguem</text><rect x="252" y="104" width="136" height="48" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="320.0" y="124.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">entendem a</text><text x="320.0" y="142.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">organização</text><rect x="130" y="196" width="140" height="40" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="200.0" y="221.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">capacidades</text><rect x="8" y="286" width="130" height="48" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="73.0" y="306.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">resultado do</text><text x="73.0" y="324.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">projeto</text><rect x="250" y="286" width="140" height="48" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2.5"/><text x="320.0" y="306.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">resultado da</text><text x="320.0" y="324.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">organização</text><path d="M160 58L99.5 98.0" stroke="#a9bdd3" stroke-width="2.5"/><path d="M92 103L104.5 101.9L97.9 91.9z" fill="#a9bdd3"/><path d="M240 58L300.5 98.0" stroke="#a9bdd3" stroke-width="2.5"/><path d="M308 103L302.1 91.9L295.5 101.9z" fill="#a9bdd3"/><path d="M138 128L242.0 128.0" stroke="#a9bdd3" stroke-width="2.5"/><path d="M251 128L240.0 122.0L240.0 134.0z" fill="#a9bdd3"/><path d="M90 152L144.6 189.9" stroke="#a9bdd3" stroke-width="2.5"/><path d="M152 195L146.4 183.8L139.5 193.7z" fill="#a9bdd3"/><path d="M306 152L255.2 189.6" stroke="#a9bdd3" stroke-width="2.5"/><path d="M248 195L260.4 193.3L253.3 183.6z" fill="#a9bdd3"/><path d="M166 236L103.4 279.8" stroke="#a9bdd3" stroke-width="2.5"/><path d="M96 285L108.5 283.6L101.6 273.8z" fill="#a9bdd3"/><path d="M234 236L292.8 279.6" stroke="#a9bdd3" stroke-width="2.5"/><path d="M300 285L294.7 273.6L287.6 283.3z" fill="#a9bdd3"/><path d="M362 152L362.0 276.0" stroke="#a9bdd3" stroke-width="2.5"/><path d="M362 285L368.0 274.0L356.0 274.0z" fill="#a9bdd3"/><path d="M138 316L240.0 316.0" stroke="#a9bdd3" stroke-width="2.5"/><path d="M249 316L238.0 310.0L238.0 322.0z" fill="#a9bdd3"/><rect x="88" y="70" width="40" height="19" fill="#0f1419"/><text x="108" y="84" font-size="15" fill="#facc15" text-anchor="middle">0,46</text><rect x="272" y="70" width="40" height="19" fill="#0f1419"/><text x="292" y="84" font-size="15" fill="#facc15" text-anchor="middle">0,34</text><rect x="174" y="108" width="40" height="19" fill="#0f1419"/><text x="194" y="122" font-size="15" fill="#facc15" text-anchor="middle">0,23</text><rect x="84" y="168" width="40" height="19" fill="#0f1419"/><text x="104" y="182" font-size="15" fill="#facc15" text-anchor="middle">0,15</text><rect x="276" y="168" width="40" height="19" fill="#0f1419"/><text x="296" y="182" font-size="15" fill="#facc15" text-anchor="middle">0,62</text><rect x="92" y="248" width="40" height="19" fill="#0f1419"/><text x="112" y="262" font-size="15" fill="#facc15" text-anchor="middle">0,21</text><rect x="264" y="248" width="40" height="19" fill="#0f1419"/><text x="284" y="262" font-size="15" fill="#facc15" text-anchor="middle">0,49</text><rect x="342" y="208" width="40" height="19" fill="#0f1419"/><text x="362" y="222" font-size="15" fill="#facc15" text-anchor="middle">0,28</text><rect x="174" y="296" width="40" height="19" fill="#0f1419"/><text x="194" y="310" font-size="15" fill="#facc15" text-anchor="middle">0,15</text></svg>
```

A leitura importante está no que falta. As práticas de arquitetura **não** tiveram seta direta relevante para o resultado. Elas passam por dois meios: os projetos seguirem as normas e as pessoas entenderem melhor a organização. Dá para somar os caminhos indiretos multiplicando os coeficientes de cada trajeto. A soma é conta da aula, a partir dos coeficientes publicados na figura 2 do estudo, e supõe relações lineares.

| Das práticas até | Conta | Soma |
|---|---|---|
| Conformidade | seta direta | 0,46 |
| Entendimento | 0,34 + 0,46 × 0,23 | 0,45 |
| Capacidades | 0,46 × 0,15 + 0,446 × 0,62 | 0,35 |
| Projetos | 0,446 × 0,21 + 0,345 × 0,21 | 0,17 |
| Organização | 0,446 × 0,28 + 0,345 × 0,49 + 0,166 × 0,15 | 0,32 |

Leia de cima para baixo: cada linha usa os resultados das anteriores, com três casas para o arredondamento não se acumular.

Um desvio-padrão a mais nas práticas acompanha cerca de 0,32 no resultado da organização e 0,17 no dos projetos. O próprio estudo destaca essa diferença: o modelo explica 59,8% da variação do resultado organizacional percebido e 14,0% do resultado dos projetos [@foorthuis2016, p. 17].

Isso tem uma consequência política. O projeto paga o esforço de seguir a norma, e a maior parte do ganho aparece em outro lugar. É a externalidade da parte *A ideia*, agora do lado bom. Dizer ao projeto que "a arquitetura vai ajudar você" é uma promessa fraca. Uma promessa honesta seria: "o ganho é da organização, e por isso vamos pagar parte do seu esforço".

## Quais práticas se associaram a quê
O mesmo estudo testou dez práticas, uma controlando as outras [@foorthuis2016, p. 17-18].

| Prática | Com o que se associou | $\beta$ |
|---|---|---|
| Avaliar se o projeto segue a arquitetura | Mais conformidade | 0,28 |
| A gestão falar da arquitetura e cobrá-la | Mais conformidade | 0,26 |
| Conversas organizadas entre arquitetura e projeto | Mais conformidade | 0,19 |
| Aprovação formal da arquitetura | **Menos** conformidade | −0,11 |
| Modelos de documento e documento inicial de arquitetura do projeto | Nenhum efeito notável | |
| Conversas entre arquitetas e arquitetos | Mais entendimento da organização | ver o texto |
| Ligar cada escolha a um objetivo do negócio | Mais entendimento da organização | ver o texto |

As duas últimas têm coeficientes positivos e significativos na figura 3 do estudo. Não os repetimos porque a versão que lemos não deixa claro qual número pertence a qual seta.

Há um cuidado que os próprios autores fazem: conformidade não é boa em si. O efeito dela depende da qualidade da arquitetura [@foorthuis2016, p. 16]. Uma norma ruim, bem fiscalizada, espalha o erro com eficiência.

Outras duas obras olham o mesmo mecanismo por outro ângulo. Tamm e colegas, em revisão da literatura, resumem quatro meios: alinhamento, informação disponível, portfólio de recursos e complementaridade entre recursos [@tamm2011]. Lange, Mendling e Recker, com 133 praticantes, concluem que o **enraizamento** da prática na organização é o meio pelo qual os outros fatores agem [@lange2016]. Os nomes mudam, e a nossa leitura dos três é a mesma: um documento parado não produz efeito.

## Por que quadros tão parecidos aparecem em organizações tão diferentes
A sociologia das organizações tem uma explicação para listas, comitês e diagramas quase idênticos em empresas que não se parecem. As organizações adotam uma prática também para serem vistas como sérias. A pressão vem de três lados: da **obrigação**, como uma lei; da **imitação** de quem parece saber o que faz; e das **normas da profissão**, aprendidas em cursos e certificações.

Hjort-Madsen usou essa lente em 12 agências federais dos Estados Unidos, todas sujeitas à mesma exigência, e achou três respostas [@hjortmadsen2009].

| Resposta | Quantas | O que a obrigação produziu |
|---|---|---|
| Aceitar | 3 | O mínimo para receber verba; o planejamento continuou como era |
| Melhorar | 7 | Uso da exigência para ganhar atenção da direção e cortar tecnologia repetida |
| Transformar | 2 | Mudança no modo de trabalhar, porque já havia uma reforma em andamento |

Uma chefia de tecnologia do primeiro grupo resumiu o motivo: era preciso fazer arquitetura para conseguir dinheiro para os projetos. A mesma regra, a mesma verba, três destinos. A diferença estava no que cada agência já queria e podia fazer. Nas duas que se transformaram, a arquitetura acompanhou a mudança, e não a iniciou.

A pesquisa teve apoio financeiro da agência dinamarquesa de tecnologia e de duas empresas do setor, o que a própria tese informa. A conclusão, pouco favorável às promessas da área, sugere que o apoio não a dobrou.

Olhar assim muda uma decisão prática. Antes de copiar o comitê de outra empresa, pergunte de que tipo de pressão ele nasceu. Um rito criado para satisfazer uma auditoria funciona bem para satisfazer uma auditoria.

## Cumprir, calar ou fazer por fora
A imposição também produz respostas dentro dos projetos. Hylving e Bygstad acompanharam três projetos em um grande órgão público e identificaram três delas: cumprir ativamente a estratégia de arquitetura, ser leal e passivo, e criar soluções rebeldes [@hylving2019]. Lemos o resumo. A tradução para o hospital é da aula.

- **Quem cumpre** adota o identificador e avisa quando ele não funciona. É a resposta que a mesa imagina que todos terão.
- **Quem cala** concorda na reunião, não adota e não conta. É a mais perigosa, porque o relatório mostra adesão.
- **Quem faz por fora** cria a planilha paralela. Costuma ser visto como indisciplina, e muitas vezes a planilha é o único protótipo do que a decisão deveria ter previsto.

Uma mesa saudável recebe mais reclamação do que descobre planilha. Se ninguém reclama, procure as planilhas.

## Quem paga a parte comum
A conta do conjunto pode fechar e a decisão ainda assim fracassar, porque o custo foi dividido de um jeito que alguém não aceita. O problema tem estudo próprio na teoria dos jogos cooperativos. Um método conhecido, o **valor de Shapley**, cobra de cada participante a média do que ele acrescenta ao custo, considerando todas as ordens em que o grupo poderia ter se formado. Ele é a única divisão que satisfaz quatro propriedades ao mesmo tempo: soma o custo total, trata iguais como iguais, não cobra de quem não acrescenta custo e pode ser somada entre projetos [@levinger2019, p. 1].

No exemplo, três áreas podem criar cadastros sozinhas ou juntas. Os valores são fictícios, em mil reais.

| Quem faz o cadastro | Custo |
|---|---|
| Só a recepção | 60 |
| Só o laboratório | 40 |
| Só a farmácia | 20 |
| Recepção e laboratório | 75 |
| Recepção e farmácia | 65 |
| Laboratório e farmácia | 50 |
| As três juntas | 90 |

Agora imagine as áreas entrando na sala uma de cada vez. Quem entra paga o que o custo subiu com a sua chegada. Há seis ordens possíveis.

| Ordem de chegada | Recepção | Laboratório | Farmácia |
|---|---|---|---|
| Recepção, laboratório, farmácia | 60 | 15 | 15 |
| Recepção, farmácia, laboratório | 60 | 25 | 5 |
| Laboratório, recepção, farmácia | 35 | 40 | 15 |
| Laboratório, farmácia, recepção | 40 | 40 | 10 |
| Farmácia, recepção, laboratório | 45 | 25 | 20 |
| Farmácia, laboratório, recepção | 40 | 30 | 20 |
| **Soma** | 280 | 175 | 85 |
| **Média, dividindo por 6** | 46,7 | 29,2 | 14,2 |

A média é o valor de Shapley. Compare com as outras duas formas de pagar:

| Área | Sozinha | Divisão igual | Shapley |
|---|---|---|---|
| Recepção | 60 | 30 | 46,7 |
| Laboratório | 40 | 30 | 29,2 |
| Farmácia | 20 | 30 | 14,2 |

A divisão igual parece justa e quebra o acordo: a farmácia pagaria 30 por algo que faria sozinha com 20. Se puder, ela sai. Com o valor de Shapley, as três pagam menos do que pagariam sozinhas, e a economia de 30 fica dividida entre elas.

O número não resolve a política. Alguém precisa estimar quanto custaria cada combinação, e as áreas têm interesse em inflar ou esconder valores, como no modelo de Alonso. O ganho está na pergunta que o método obriga a fazer: "quanto esta área pagaria se fizesse sozinha?". Se a resposta é menos do que ela vai pagar no comum, a resistência dela não é teimosia.

## Cinco formas de influenciar, e quando cada uma serve
O artigo sobre o Commerzbank traz da sociologia da administração uma lista que organiza o trabalho de quem cuida da arquitetura [@beese2022, p. 94, 100-101]. A coluna do hospital é da aula.

| Forma de controle | No que ela mexe | No hospital | Quando costuma servir |
|---|---|---|---|
| Entrada | Dinheiro, pessoas, equipamentos | O orçamento comum só paga cadastros ligados ao identificador | Há escassez e um objetivo claro |
| Comportamento | Regras, processos, revisões | O projeto mostra o desenho à mesa antes de contratar | Sabe-se qual é o bom jeito e dá para observá-lo |
| Resultado | Metas medidas | Exames ligados à pessoa errada, por mês | A medida existe e representa o objetivo |
| Grupo | Normas e valores compartilhados | As quatro áreas estudam juntas um incidente | O objetivo é incerto e há tempo |
| Própria pessoa | Autonomia e motivação | A farmácia propõe o piloto e o conduz | A equipe conhece mais que a mesa |

Os três primeiros são formais, e os dois últimos, informais. O estudo observou que os formais agem mais depressa e que os informais demoram. Observou também que mesmo na crise os informais contaram, e que mesmo na inovação alguém continuou acompanhando recursos.

Um uso prático da tabela: escreva quais controles a sua organização usa hoje. Se todos estão na mesma linha, em geral "comportamento", falta alternativa para quando ela falhar. Um comitê que só aprova e reprova tem um instrumento só.

## A diretora abre uma exceção na própria mesa
A mensagem chega a Jussara em uma sexta-feira, às 18h10: "Liberei o centro de imagem para entrar com o número próprio de paciente. Só desta vez. Conversamos na segunda." Quem assina é Norma, a diretora. Foi ela quem criou a mesa das quatro áreas e quem assinou, três semanas antes, o identificador único.

O centro de imagem abre na segunda, com um convênio que promete quarenta exames por dia. Otávio, que o dirige, descobriu na quinta que ligar o equipamento ao identificador comum levaria mais uma semana. Ele não foi à mesa. Foi à sala de Norma.

### Ninguém ali quer estragar a decisão
**Otávio** contratou onze pessoas para aquela segunda-feira, e o convênio pode desistir. **Norma** responde pelo dinheiro que entra, e quarenta exames por dia pagam o salário de muita gente. Uma mesa que atrasa a abertura também lhe custaria apoio. **Noa**, da farmácia, aceitou gastar mais dias pelo número comum porque ouviu que valia para todos. **Jussara** depende de Norma para que a mesa exista, e é justamente Norma quem acaba de passar por cima dela.

A conta do conjunto cabe em duas linhas, com os custos que esta aula já usou. O número próprio poupa 3 dias ao centro de imagem. Ele troca dados com três áreas, e cada par sem número comum custa 5 dias de tradução: 15 dias, que cairão sobre quem não estava na sala.

### O que Jussara responde no domingo
Calar é tentador. A abertura acontece, e a mesa perde força sem que ninguém anuncie: na próxima decisão difícil, cada área saberá qual porta procurar. Levar o caso à reunião de quinta, diante de todos, também tem defesa, porque a regra é comum. Só que ela obrigaria Norma a escolher entre recuar em público e desautorizar a mesa de vez.

Jussara escolhe escrever antes da segunda, só para Norma:

"A abertura pode acontecer amanhã. Proponho registrar como exceção, assinada por você: o centro usa o número próprio até o dia 30, Otávio responde pela ligação, e o orçamento da abertura paga os 15 dias de tradução. Você conta à mesa na quinta, ou prefere que eu conte com você ao lado?"

**O preço.** A exceção continua sendo uma vitória de quem foi pela porta lateral, e Noa vai notar. Se o dia 30 passar, a segunda exceção sairá mais barata que a primeira. E Jussara gastou parte do crédito que tinha com a pessoa que a sustenta.

### Decisão emprestada
George Baker, Robert Gibbons e Kevin Murphy partem de uma afirmação incômoda: dentro de uma organização, quem está no alto sempre pode desfazer a decisão de quem está abaixo. A autoridade delegada, então, não se garante por contrato. Ela vive de uma promessa repetida, que se sustenta enquanto cumpri-la valer mais do que a vantagem de quebrá-la naquele dia [@baker1999].

É um modelo teórico, sem dados de empresas, e lemos só o resumo. Ele não diz que Norma errou: às vezes quem está no alto sabe algo que a mesa não sabe. Diz onde olhar. A pergunta útil não é "a mesa tem poder?". É "o que custa a Norma desfazer uma decisão dela?". Hoje custa uma mensagem de duas linhas. O registro com nome, data e conta aumenta esse preço, e serve também para o dia em que a exceção for justa.

::: exercicio A exceção veio de cima
A diretora que patrocina o seu fórum liberou, por telefone, uma compra que o fórum tinha recusado. O motivo dela é bom, e ninguém avisou as outras áreas. Escreva a mensagem que você mandaria a ela, em até seis frases. Depois diga, em uma frase, o que faria se ela não respondesse.
:::

::: solucao
Um exemplo: "Entendi o motivo e não quero parar a compra. As outras três áreas ouviram um não na semana passada e vão saber deste sim. Proponho registrar como exceção sua, com prazo de noventa dias e quem paga a adaptação. Posso levar o texto pronto. Você prefere contar na reunião ou quer que eu conte?" Sem resposta: "registro o que aconteceu, com a data e o motivo que ouvi, mando o texto a ela antes da reunião e pergunto se há algo errado nele".

**Correção, de 0 a 5.** Reconhece um motivo legítimo (1). Diz quem paga pela exceção (1). Propõe data de fim e responsável (1). Deixa a ela a escolha de como contar (1). Tem um passo para o silêncio que não seja nem calar nem expor (1).
:::

**Um degrau acima.** Quem é principal combina isso antes da primeira crise: "quando você precisar passar por cima da mesa, e um dia vai precisar, como fazemos?". A conversa é mais leve quando ainda não há um caso. Uma diretora na cadeira de Norma pode notar o que ela mesma criou. Marcou a abertura com o convênio sem perguntar à mesa que ligações ela exigia. Depois premiou quem trouxe o problema em particular, na véspera. Otávio aprendeu o caminho com ela. O conserto que está ao alcance dela é pequeno e caro: na quinta, dizer "fui eu", com a data de fim na mesma frase.

## O registro da decisão, campo por campo
A decisão do hospital pode caber em uma página. Cada campo existe porque uma das seções anteriores mostrou o que acontece sem ele.

| Campo | Exemplo preenchido (fictício) | Que falha ele evita |
|---|---|---|
| Decisão | Um identificador único para cada paciente, criado na recepção | A frase que cada área entende de um jeito |
| Quem é atingido | Recepção, laboratório, farmácia, internação | A dependência descoberta depois |
| O fato que sustenta | 5 dos 6 pares de áreas trocam dados toda semana | Padronizar por gosto |
| Opções recusadas | Identificador por área; tradução para um formato comum | Rediscutir do zero |
| Quem perde e como será compensado | Laboratório gasta 11 dias a mais; o orçamento comum paga | A resistência silenciosa |
| Custo de volta | 120 dias; piloto de 3 semanas em duas áreas reduz para 25 | Aposta sem saída |
| Quem responde | Iara, até junho de 2027 | Decisão órfã |
| Como saberemos | Exames ligados ao paciente errado por mês, contados antes e depois | Sensação de sucesso |
| O que faz rever | Menos de 3 pares trocando dados, ou fusão com outro hospital | A regra que sobrevive ao motivo |

O campo "quem perde" é o menos comum nos modelos de documento e o que mais explica o destino da decisão. O terceiro campo vem direto do modelo da parte *A ideia*: abaixo de 3 pares, a decisão certa muda. A aula [aula:repositorio] mostra onde guardar esse registro para que alguém o encontre.

# quebre
## O que a evidência não permite afirmar
A pergunta "arquitetura corporativa funciona?" ainda não tem resposta causal. Vale olhar o tipo de prova disponível, porque os números circulam sem os seus limites.

| Afirmação que circula | De onde vem | Por que não prova causa |
|---|---|---|
| Benefícios crescem com a maturidade | Notas de 0 a 5 dadas por chefias de tecnologia em 100 empresas [@rossweill2005, p. 1-3] | Quem dá a nota responde pela área avaliada |
| Boa governança de tecnologia traz lucros 20% maiores | Comparação entre empresas com estratégia parecida [@weillross2004, p. 1] | Empresa lucrativa pode ter mais tempo e dinheiro para se organizar |
| Práticas de arquitetura levam ao resultado | Questionário único, com percepções [@foorthuis2016, p. 10-12] | Tudo medido no mesmo dia, pela mesma pessoa |
| Ter acesso a arquitetas e arquitetos aumenta o valor percebido | 47 respostas na Finlândia, em 2023 [@tiitinen2024, p. 6-8] | Amostra pequena e muitas combinações testadas |

Quatro ameaças aparecem em quase todos.

1. **Quem responde.** No estudo holandês, os convites saíram por empresas de tecnologia e por conferências de arquitetura, e 293 das 2.500 pessoas convidadas deram respostas válidas [@foorthuis2016, p. 11]. Quem abandonou a prática dificilmente estava nesses grupos.
2. **Causa invertida.** A organização que já funciona bem consegue manter uma equipe de arquitetura.
3. **O mesmo questionário mede causa e efeito.** Uma pessoa otimista marca notas altas nos dois lados e cria uma correlação.
4. **Atribuição.** As agências dos Estados Unidos disseram não saber separar o efeito da arquitetura do efeito do planejamento, do orçamento e da gestão de projetos, que aconteceram juntos [@gao2012, p. 20].

As quatro valem para o livro de Ross, Weill e Robertson. São estudos de caso e questionários feitos entre 1995 e 2005 [@ross2006, p. ix-xi]. O ganho estratégico é uma medida de percepção, tirada de 103 empresas [@ross2006, p. 211]. Há um ponto a favor: o lucro que as pessoas declararam foi conferido e acompanha o resultado financeiro de três anos [@ross2006, p. 209]. Há um contra: a lista de patrocinadoras do centro de pesquisa inclui ING, MetLife e TD Banknorth, que o livro apresenta como exemplos [@ross2006, p. ix, xii]. E a regra de não pular estágios vem de casos observados, sem teste [@ross2006, p. 81-82].

Mesmo assim, uma comparação do livro conversa com a pesquisa holandesa. Nas 25 empresas de maior ganho declarado, 81% dos projetos tinham alguém de arquitetura no time. Nas outras 78, eram 49% [@ross2006, p. 110]. Os dois estudos apontam para o contato com o projeto. A diferença aparece na direção: o livro pergunta se ela define, acompanha e sabe descrever a arquitetura, e o estudo holandês mediu também a **aprovação formal**, que veio com menos conformidade. Presença e carimbo são coisas diferentes. Essa ponte entre os dois é da aula.

A insatisfação também é dado. Na pesquisa finlandesa, cerca de 70% discordaram de que estavam satisfeitos com as práticas atuais, enquanto 72,3% concordavam totalmente que a arquitetura é uma possibilidade para a organização [@tiitinen2024, p. 7]. As pessoas acreditam na ideia e não gostam do que têm.

## Estados Unidos: arquitetura por obrigação, resultado sem medida
A lei americana de 1996 e as orientações que vieram depois obrigaram as agências a ter arquitetura. Em 2012, a auditoria do Congresso examinou 27 delas. Todas tinham definido, no todo ou em parte, para que servia a sua. Onze tinham algum método ou medida de resultado. Cinco tinham medido e relatado algum resultado [@gao2012]. As outras 22 não tinham apresentado resultado à direção [@gao2012, p. 19].

```svg alt="Quatro barras: 27 agências examinadas, 27 definiram para que serve, 11 têm método ou medida, 5 mediram e relataram" legenda="Conte de cima para baixo. A primeira queda acontece entre dizer para que serve e escolher uma medida. Definir, medir e relatar contam no todo ou em parte."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><rect x="16" y="36" width="310.5" height="20" rx="4" fill="#a9b7c6"/><text x="16" y="29" font-size="15" fill="#d3dde8" text-anchor="start">examinadas</text><text x="336.5" y="52" font-size="17" fill="#a9b7c6" text-anchor="start" font-weight="700">27</text><rect x="16" y="90" width="310.5" height="20" rx="4" fill="#6aaeff"/><text x="16" y="83" font-size="15" fill="#d3dde8" text-anchor="start">definiram para que serve</text><text x="336.5" y="106" font-size="17" fill="#6aaeff" text-anchor="start" font-weight="700">27</text><rect x="16" y="144" width="126.5" height="20" rx="4" fill="#facc15"/><text x="16" y="137" font-size="15" fill="#d3dde8" text-anchor="start">têm método ou medida</text><text x="152.5" y="160" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">11</text><rect x="16" y="198" width="57.5" height="20" rx="4" fill="#fb8b8b"/><text x="16" y="191" font-size="15" fill="#d3dde8" text-anchor="start">mediram e relataram</text><text x="83.5" y="214" font-size="17" fill="#fb8b8b" text-anchor="start" font-weight="700">5</text></svg>
```

Um detalhe explica parte do funil. Em 2009, para reduzir a carga de relatórios, o órgão central deixou de exigir que as agências enviassem a autoavaliação sobre conclusão, uso e resultado da arquitetura [@gao2012, p. 5]. A obrigação de produzir ficou. A obrigação de mostrar para que serviu saiu.

O Departamento de Defesa é o caso mais citado. A auditoria relatou que, entre 2001 e 2005, o programa de modernização dos sistemas de gestão gastou centenas de milhões de dólares em uma arquitetura e em estruturas de controle de investimento que tiveram valor limitado [@gao2011]. O relatório de 2011 reconhece avanços e lista problemas que continuavam.

O que não se sabe: quanto as agências teriam gastado sem arquitetura. A auditoria mostra ausência de medida, e ausência de medida não é medida de fracasso.

## Brasil: um quadro que acabou sem que se soubesse por quê
O governo federal brasileiro também tentou. A discussão sobre um quadro de arquitetura corporativa para apoiar a interoperabilidade, o FACIN, começou em 2011 no grupo de governança dos padrões de interoperabilidade. Houve cinco fóruns entre 2014 e 2017, consulta pública e um modelo de referência. As últimas atualizações são de 2018. Depois as páginas saíram do ar, e o estudo que reconstruiu a história trata o caso como descontinuidade [@vilelacury2023].

O artigo analisou documentos e transcrições dos fóruns. Dois achados servem para qualquer organização.

- **Os benefícios foram muito discutidos, e as barreiras, pouco.** O artigo sugere que a falta dessa análise crítica pode ajudar a explicar o fim da agenda. É uma hipótese, dita como hipótese.
- **O apoio da alta administração aparece como dificuldade na adoção do quadro, e não entre os problemas que justificavam adotá-lo.** Quem defendia a arquitetura via os problemas que ela resolveria. O problema que a derrubaria só aparecia quando se falava em implantar.

Compare com a parte *Linha a linha*. Um quadro completo, com quatro componentes e consulta pública, é um documento. Os estudos dizem que o efeito passa por projetos que seguem e por pessoas que entendem. O texto disponível não mostra decisões tomadas por causa do FACIN, e nós não encontramos outra avaliação nesta busca.

Pesquisas brasileiras menores contam histórias parecidas. Uma dissertação da PUC-Rio ligou um processo de arquitetura ao plano de tecnologia e avaliou as sugestões em entrevistas; o próprio autor diz que faltou acompanhar a execução em um caso real [@chequer2013, p. 95]. Outra, em uma cooperativa agroindustrial do Paraná, encontrou processos críticos já mapeados que poucas pessoas conheciam ou usavam [@rodrigues2018, p. 127].

## Brasil: um identificador por pessoa, decidido tarde
O hospital desta aula é inventado. O problema dele aconteceu, em escala nacional, no Sistema Único de Saúde.

Em setembro de 2025, dois ministérios anunciaram a unificação do cadastro do SUS com o CPF. O comunicado informou 54 milhões de registros já inativados. A meta era inativar 111 milhões de duplicados ou inconsistentes até abril de 2026 e ficar com 229 milhões, alinhados ao número de CPFs [@agenciagov2025]. Somando as duas parcelas, o ponto de partida era de cerca de 340 milhões de registros. Em dezembro de 2026, não encontramos nesta busca um balanço oficial que mostre se a meta foi cumprida.

```svg alt="Três barras: cerca de 340 milhões no ponto de partida, 286 em setembro de 2025 e meta de 229 milhões" legenda="As barras são registros, e não pessoas. O 340 e o 286 são contas da aula com os números do comunicado: 229 mais 111, e 340 menos 54."
<svg viewBox="0 0 400 218" font-family="system-ui"><rect width="400" height="218" fill="#0f1419"/><rect x="16" y="34" width="313" height="24" rx="4" fill="#fb8b8b"/><text x="16" y="27" font-size="15" fill="#d3dde8" text-anchor="start">ponto de partida</text><text x="336.8" y="52" font-size="17" fill="#fb8b8b" text-anchor="start" font-weight="700">340</text><rect x="16" y="92" width="263" height="24" rx="4" fill="#facc15"/><text x="16" y="85" font-size="15" fill="#d3dde8" text-anchor="start">setembro de 2025</text><text x="287.12" y="110" font-size="17" fill="#facc15" text-anchor="start" font-weight="700">286</text><rect x="16" y="150" width="211" height="24" rx="4" fill="#34d399"/><text x="16" y="143" font-size="15" fill="#d3dde8" text-anchor="start">meta para abril de 2026</text><text x="234.68" y="168" font-size="17" fill="#34d399" text-anchor="start" font-weight="700">229</text><text x="16" y="206" font-size="15" fill="#a9b7c6" text-anchor="start">milhões de registros</text></svg>
```

A escolha tem base em lei. A Lei 14.534, de 2023, estabelece o CPF como número único e suficiente para identificar a pessoa nos bancos de dados de serviços públicos, e cita o Cartão Nacional de Saúde entre os documentos em que ele deve constar [@lei14534, art. 1º]. É uma decisão de arquitetura corporativa tomada pelo Congresso: alcance nacional, volta caríssima e interesses locais divergentes.

O caso ensina quatro coisas.

1. **Adiar tem preço.** Cada ano com registros paralelos aumentou o trabalho de juntá-los. É o $K$ que cresce enquanto se espera.
2. **Identificar é diferente de atender.** O anúncio lista situações em que o CPF não pode ser usado, como parte do atendimento a pessoas em situação de rua, indígenas, ribeirinhas, estrangeiras ou desacordadas, e prevê um cadastro temporário [@agenciagov2025]. A opção comum nunca deveria virar porta fechada.
3. **O comum concentra risco.** Um número que liga tudo facilita cuidar e facilita vigiar. O tema da finalidade está em [aula:lgpd].
4. **Um cadastro menor não prova um cuidado melhor.** O anúncio informa registros, e não erros evitados. A fonte é o próprio governo, que tem interesse em mostrar avanço.

## Brasil e Colômbia: o padrão existe, a adesão é outra conversa
A parte técnica do problema recebeu resposta cedo no governo brasileiro. O país tem um sistema que coordena as áreas de tecnologia do Executivo federal, o SISP, e um conjunto de padrões de interoperabilidade, a e-PING. Em 2012, o órgão central perguntou aos órgãos setoriais se sites, sistemas e infraestrutura estavam aderentes a esses padrões. Dos 28 órgãos, 21 responderam. Só 1 concordou totalmente e 5 concordaram em parte. Onze não concordaram nem discordaram, e 4 discordaram em parte [@egti2012, p. 46, 50].

A resposta mais frequente é a que mais ensina. Onze órgãos escolheram o meio da escala para falar do próprio ambiente. Pode ser prudência, já que o questionário era do órgão que os coordena, embora fosse possível não se identificar. Pode ser que ninguém soubesse. Nos dois casos, a mesa central tomaria decisões sem conhecer o terreno. O documento traz ainda porcentagens trocadas entre duas linhas dessa pergunta, e por isso citamos as contagens.

Na Colômbia, Cruz Bueno e Briceño Pineda revisaram a literatura internacional para orientar órgãos que começavam a adotar arquitetura empresarial. Encontraram três famílias de fatores: sociais, como cultura, comunicação e percepção de objetivos; administrativos, como apoio da direção, orçamento e visão política; e técnicos, como interoperabilidade e vocabulário comum. A conclusão pede que os dois primeiros recebam o mesmo peso que o terceiro [@cruzbueno2014, p. 73-74]. É uma revisão de textos, sem dado de campo colombiano.

Procuramos, e não encontramos nesta busca, decisão do Tribunal de Contas da União que avalie a arquitetura corporativa como prática, nem estudo latino-americano que meça o efeito dela antes e depois. O que existe descreve adoção, fatores e intenções.

## Estados Unidos, de novo: o dano de não ter
Até aqui os fracassos foram de arquitetura feita sem uso. O caso inverso também está documentado. Em meados de 2001, a polícia federal americana, o FBI, começou um programa para modernizar computadores, redes e o sistema de casos investigados. O orçamento foi de 379,8 para 581,1 milhões de dólares. O novo sistema de casos consumiria 170 milhões, e em fevereiro de 2005 a auditoria interna do Departamento de Justiça não via prazo nem perspectiva clara de conclusão [@oig2005].

A auditoria listou as causas: requisitos mal definidos e que mudavam devagar, falhas nos contratos, gestão fraca dos investimentos, **falta de uma arquitetura corporativa**, troca constante de liderança, prazos irreais, pouca integração entre as partes e alertas anteriores sem resposta [@oig2005].

A arquitetura aparece como uma causa entre oito. Quem vende arquitetura cita a quarta e esquece as outras sete. Uma leitura mais útil observa que várias delas são a mesma doença: ninguém respondia pelo conjunto. Requisito, contrato, prazo e integração eram decididos em mesas diferentes. Um documento de arquitetura, sozinho, não teria juntado essas mesas. O relatório não diz quanto do prejuízo caberia a cada causa.

Junte os dois casos americanos. O Departamento de Defesa gastou muito em uma arquitetura que orientou pouco. O FBI gastou muito sem uma. O que faltou nos dois foi alguém com autoridade para usar uma visão do conjunto em decisões de verdade.

## A mesa também pode causar dano
Os textos sobre arquitetura costumam contar o que acontece sem ela. Há perdas que ela mesma cria.

- **A fila.** Toda decisão que sobe espera. O custo da espera cai sobre quem usa o serviço, que não está na sala.
- **A captura.** Quem prepara as opções escolhe o resultado. Uma área forte pode transformar o seu sistema no "padrão comum" e passar para as outras o custo de adaptação.
- **O apagamento do local.** A farmácia que atende uma comunidade distante tem necessidades que somem na média. No modelo de Alonso e colegas, é o termo $(d - \theta)^2$, e a direção tende a pesá-lo menos quando coordenar importa muito.
- **A norma para os outros.** No estudo de Kotusev, Kurnia e Dilnutt, princípios, padrões e modelos de referência técnicos circulavam entre profissionais de arquitetura e não faziam ponte com o negócio [@kotusev2023, p. 7]. Quem é obrigado a cumprir pode nem saber que existem.

Uma pergunta protege contra os quatro: "quem paga por esta decisão e não está aqui?". Se a resposta tem um nome, convide a pessoa ou registre a ausência.

::: debate Débito de arquitetura corporativa
Hacks e colegas propõem chamar de débito de arquitetura corporativa a distância entre o estado atual e um estado ideal hipotético [@hacks2019]. A metáfora ajuda a falar de custo futuro com a diretoria. A dificuldade está na palavra "ideal": na lógica de Hayek e do modelo de Alonso, ninguém conhece o ideal por inteiro, e cada área descreveria um. Um uso mais defensável compara o estado atual com **uma decisão já tomada e registrada**. Aí existe algo concreto para medir. Essa ressalva é da aula. O débito dentro do software é assunto de [aula:divida].
:::

# agora
## O roteiro de segunda-feira
Este roteiro junta o que as partes anteriores sustentam. Ele cabe em uma manhã e não exige ferramenta.

1. **Junte as escolhas da semana**, com as palavras de quem as trouxe. Uma linha por escolha.
2. **Peça alcance e custo de volta** a cada área, em papéis separados. Guarde as divergências.
3. **Verifique o fato que decide.** Para algo comum, conte quantos pares de áreas trocam aquilo de verdade.
4. **Separe.** Alcance maior que uma área e volta cara vão para a mesa. O resto fica com a equipe, e isso é dito em voz alta.
5. **Na mesa, escreva três opções**, incluindo "não fazer nada" ou "traduzir para um formato comum".
6. **Pergunte quem perde** e decida se haverá compensação.
7. **Procure um jeito de baratear a volta** antes de pedir mais certeza.
8. **Registre** com responsável, medida e condição de revisão.

Quando não usar: em uma organização com uma equipe só, em uma emergência ou quando as áreas não trocam nada. Nesses casos a mesa é custo puro.

::: exercicio Classifique e justifique
Uma rede de quatro bibliotecas tem cinco escolhas: (a) o horário da contação de histórias de cada unidade; (b) o número da carteirinha de quem empresta; (c) o sistema de climatização da unidade com obras raras; (d) por quantos anos guardar o histórico de empréstimos; (e) a cor da etiqueta de lombada, que os quatro prédios usam para devolver livros uns dos outros. Diga o que vai para a mesa, com alcance e custo de volta.
:::

::: solucao
**(a)** fica com a unidade. Alcance de um, volta barata.

**(b)** vai para a mesa. As quatro unidades gravam o número, e trocar depois exige refazer carteirinhas e histórico.

**(c)** fica com a unidade, embora seja caro. O custo e o benefício moram no mesmo lugar. Vai ao orçamento, e não à mesa de arquitetura.

**(d)** vai para a mesa. Apagar não tem volta, e o histórico revela hábitos de leitura, o que traz a lei de proteção de dados para a conversa.

**(e)** é o caso que divide opiniões. O alcance é de quatro unidades. A volta depende do acervo: reetiquetar 2 mil livros é uma tarde, e 200 mil é um projeto. A resposta boa diz qual número falta. Perde ponto quem decide sem pedi-lo.
:::

::: exercicio Ache o ponto de virada
Seis áreas gastam 4 dias cada para criar um cadastro próprio, ou 7 dias cada para usar um comum. Cada par que troca dados custa 3 dias de tradução. (1) A partir de quantos pares o comum ganha? (2) Hoje há 5 pares, e o plano prevê 9 em um ano. O que você faz? (3) E se a opção de traduzir para um formato combinado custar 2 dias por área?
:::

::: solucao
**(1)** O comum ganha quando $m \cdot 3 > 6 \cdot (7 - 4) = 18$, isto é, com mais de 6 pares. A partir de 7.

**(2)** Hoje, separado custa $24 + 15 = 39$, e o comum, $42$. Com 9 pares, separado custa $24 + 27 = 51$, contra 42. A resposta depende de quão certo é o plano. Se a chance de chegar a 9 pares for alta, escolher o comum agora evita converter depois. Se for baixa, fique separado e escreva a condição: "quando o sétimo par aparecer, a decisão volta à mesa".

**(3)** Traduzir para um formato combinado custa $6 \cdot (4 + 2) = 36$ dias, com qualquer número de pares. É menos que os 42 do comum e menos que os 39 de hoje. O exercício mostra que a disputa entre "cada um com o seu" e "um só para todos" pode ter as duas respostas erradas. Falta contar a manutenção do formato, que alguém precisa assumir.
:::

::: exercicio Decidir agora ou esperar
Trocar a guarda de documentos custa 90 dias que não voltam. Se funcionar, evita 30 dias de retrabalho no primeiro ano. A equipe estima 60% de chance. Um piloto de um trimestre custa 10 dias e deixa a parte perdida, em caso de fracasso, em 20 dias. (1) Pela regra da parte *Linha a linha*, decide agora ou espera? (2) O piloto muda a resposta? (3) Que hipótese da regra o piloto quebra?
:::

::: solucao
**(1)** Chance exigida: $K/(K+v) = 90/120 = 0{,}75$. Com 0,60, espere.

**(2)** Com a perda reduzida a 20 dias, a chance exigida cai para $20/50 = 0{,}40$. A estimativa de 0,60 passa. Os 10 dias do piloto entram na conta: em caso de fracasso a perda é de 30 dias, a exigência vai a $30/60 = 0{,}50$, e a decisão se mantém. Se alguém corrigisse a estimativa para 0,45, não passaria.

**(3)** A regra supõe que se paga tudo de uma vez. O piloto divide o pagamento e compra informação no meio. O cálculo acima é uma aproximação: um modelo completo teria duas etapas, com a chance atualizada depois do piloto.
:::

::: exercicio Imponha, ofereça ou deixe em paz
Uma rede de escolas tem 10 unidades. Fazer o próprio cadastro de estudantes custa 4 dias por unidade. Adotar um comum, por ordem da direção, custa 9 dias por unidade. Há 8 pares de unidades que trocam estudantes, e cada par custa 6 dias de tradução. Uma plataforma custaria 35 dias para construir e 2 dias por unidade para usar. (1) Qual opção é mais barata para a rede? (2) Qual cada unidade escolheria sozinha? (3) O que acontece se a estimativa de 2 dias estiver errada e o real for 5?
:::

::: solucao
**(1)** Separado: $10 \times 4 + 8 \times 6 = 88$. Comum imposto: $90$. Plataforma: $35 + 20 = 55$. A plataforma ganha com folga. Repare que impor o comum é a **pior** opção, por pouco.

**(2)** Uma unidade compara 4, 9 e 2, e escolhe a plataforma, porque 2 é menor que 4. Se a plataforma não existir, ela escolhe o próprio, e desta vez acerta também para a rede.

**(3)** Com 5 dias, a rede ainda ganharia se todas adotassem: $35 + 50 = 85$, contra 88. Mas cada unidade compara 5 com 4 e prefere o próprio. A plataforma ficaria vazia, com 35 dias já gastos. A direção teria de impor ou pagar a diferença, 1 dia por unidade. Por isso vale testar os 2 dias em uma unidade antes de gastar os 35.
:::

::: exercicio Leia o estudo como uma parecerista
Uma consultoria mostra uma pesquisa com 60 clientes seus: empresas com "escritório de arquitetura" relatam 25% mais projetos no prazo. Ela propõe criar o seu escritório. Escreva quatro objeções e, para cada uma, o dado que a resolveria.
:::

::: solucao
**Seleção.** São clientes dela, e quem ficou insatisfeito pode ter saído. Dado: resultados de quem encerrou o contrato.

**Causa invertida.** Empresas organizadas entregam no prazo e também criam escritórios. Dado: prazos das mesmas empresas antes e depois.

**Medida.** "Relatam" é percepção de quem criou o escritório. Na Holanda, quem criava a arquitetura avaliava melhor do que quem a usava [@foorthuis2010, p. 11]. Dado: registros de projeto, com a mesma definição de prazo.

**O que é o tratamento.** "Escritório" pode ser revisar projetos, desenhar mapas ou aprovar compras. Os estudos associam benefício a práticas específicas [@foorthuis2016, p. 17-18]. Dado: o que cada escritório faz por semana.

Uma quinta objeção vale crédito extra: 25% de quê? De 40% para 50% dos projetos, ou de 40% para 65%?
:::

::: exercicio Questão de qualificação: a rede que comprou duas clínicas
O Grupo Mirante é fictício. É uma rede de três hospitais, com cadastro de pacientes comum há seis anos, que comprou duas clínicas de imagem. Os dados disponíveis são estes, e eles não concordam entre si.

- A diretoria financeira diz que manter três cadastros custa R\$ 1,2 milhão por ano. O número veio do fornecedor do cadastro único.
- As clínicas dizem que migrar pararia a agenda por três semanas. Uma migração parecida, em outra rede, parou por quatro dias.
- Dos pacientes das clínicas, 22% já passaram por um dos hospitais, em uma amostra de 400 nomes comparada à mão.
- A equipe de segurança do paciente registrou, em um ano, 9 exames ligados à pessoa errada nos hospitais e 4 nas clínicas. Ninguém sabe se as clínicas registram tudo.
- As duas gerentes das clínicas têm bônus por número de exames no ano.
- Um dos três hospitais usa uma versão antiga do cadastro e quer sair dele.

Em até duas páginas: recomende uma decisão, diga que evidência pesa mais e o que ela não prova, trate dos incentivos e escreva a condição que faria você mudar de ideia.
:::

::: solucao
Há mais de uma resposta defensável. Três são comuns.

**A. Migrar as clínicas para o cadastro comum.** Fica forte se o argumento for a segurança e os 22% de sobreposição, e não o custo. Precisa de um piloto em uma clínica, de uma data fora do pico e de uma mudança no bônus do período.

**B. Manter os cadastros e ligar os pacientes por um índice comum.** É a opção do formato combinado. Resolve os 22% que passam pelos dois lados e preserva a agenda. O preço é manter o índice e aceitar erros de ligação. Precisa dizer quem revisa as dúvidas.

**C. Adiar seis meses com um plano de descoberta.** Só é defensável com perguntas e datas: medir a sobreposição com amostra maior, visitar a rede que parou quatro dias, auditar o registro de incidentes. "Esperar para ver" sem isso não passa.

**Como ler os dados.** Os R\$ 1,2 milhão vêm de quem vende a solução. As três semanas vêm de quem não quer migrar. Os 22% são a evidência mais limpa. Com 88 casos em 400, um intervalo aproximado de 95% vai de 18% a 26%, se a amostra foi sorteada, o que o enunciado não diz. Os 9 e 4 incidentes não se comparam, porque faltam o número de exames e a disciplina de registro. Um número baixo pode ser sinal de que ninguém anota.

**O que diferencia uma resposta excelente.** Ela percebe que o cadastro "comum" já não é comum, porque um hospital quer sair, e pergunta o motivo antes de crescer em cima dele. Ela trata o bônus como parte da arquitetura: enquanto a gerente perder dinheiro ao migrar, a decisão tomada na mesa será desfeita na agenda. E ela nomeia quem paga pela espera, que são as pessoas atendidas.

| Critério | Peso |
|---|---|
| Recomendação clara, com opções recusadas e motivo | 25% |
| Avaliação da origem e do limite de cada dado | 30% |
| Incentivos e compensação | 20% |
| Redução do custo de volta | 15% |
| Condição de revisão que pode ser observada | 10% |
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em uma organização, as decisões que passaram pela mesa comum foram menos desfeitas do que decisões parecidas que não passaram?

**Dado.** Os registros de decisão dos últimos três anos, com data, áreas atingidas e se a decisão foi revertida ou contornada em 12 meses. Se não houver registro, atas e pedidos de mudança servem, com perda.

**Método.** Duas pessoas classificam alcance e custo de volta sem saber o que aconteceu depois. Mede-se a concordância entre elas. Depois comparam-se decisões de alcance e custo semelhantes, com e sem mesa.

**Ameaças à validade.** A mesa recebe os casos mais difíceis, o que faria a prática parecer pior do que é. Decisões contornadas em silêncio não aparecem no registro. Uma organização não representa as outras.

**O que torna viável.** Não depende de pesquisa de opinião nem de acesso a dinheiro. Peça autorização, retire nomes de pessoas e combine antes quem poderá ler os resultados.

# lembrar
## O que está bem apoiado e o que não está
| Afirmação | Apoio hoje |
|---|---|
| Escolhas locais corretas podem somar um resultado pior para o conjunto | Demonstrado, dadas as hipóteses do modelo |
| Coordenar muito não obriga a centralizar | Demonstrado em um modelo de duas áreas [@alonso2008] |
| Empresas deixam a compra de sistemas com quem pesa mais e centralizam quando as unidades dependem umas das outras | Medido, como correlação, em milhares de fábricas [@mcelheran2010] |
| Avaliar projetos, apoio da gestão e conversa se associam a seguir a arquitetura | Medido por percepção, em um país [@foorthuis2016] |
| A mesma obrigação produz desde cumprimento de fachada até reforma, conforme o que a organização já queria | Observado em 12 agências de um país [@hjortmadsen2009] |
| Seguir a arquitetura causa resultado melhor | Em aberto |
| Um método famoso é melhor que outro | Não encontramos comparação empírica nesta busca |

## Perguntas em aberto e como investigá-las
::: aberto O efeito causal
Falta um estudo que mostre o que teria acontecido sem a prática. **Pergunta:** revisar projetos sob a ótica do conjunto reduz retrabalho entre áreas? **Método:** introduzir a revisão em unidades diferentes, em datas sorteadas, e comparar cada uma com ela mesma e com as que ainda esperam. **Dado:** retrabalho e incidentes entre áreas, contados do mesmo jeito em todas. **Ameaça:** unidades que esperam aprendem com as primeiras. **O que mudaria a conclusão:** um efeito próximo de zero, com intervalo estreito, derrubaria boa parte do discurso da área. Tiitinen e colegas pedem, em 2024, justamente a combinação de percepção com medidas objetivas, como trilhas de decisão [@tiitinen2024, p. 1].
:::

::: aberto O valor do que não aconteceu
A arquitetura costuma evitar coisas: a segunda compra, a integração que não precisou existir. A tese de Martin Meyer, na Dublin City University, construiu um método para avaliar o valor de negócio da arquitetura com uma empresa parceira e parte da dificuldade de medir algo em grande parte intangível [@meyer2015, p. 1-2]. **Pergunta:** dá para estimar o custo evitado sem inventá-lo? **Método:** registrar, no dia da decisão, a previsão das opções recusadas e comparar com organizações que as escolheram. **Ameaça:** a tentação de escolher a pior alternativa como comparação.
:::

::: aberto Pressão, norma e imitação
Haki, Beese, Aier e Winter simularam como a arquitetura de sistemas evolui quando atores locais, com metas próprias, reagem a imposição, a normas e à imitação dos vizinhos [@haki2020]. **Pergunta:** em que tipo de organização a imposição sai mais cara do que a imitação? **Método:** calibrar uma simulação com o histórico real de adoção de um padrão interno. **Dado:** datas de adoção por equipe. **Ameaça:** vários mecanismos produzem a mesma curva de adoção.
:::

::: aberto Modelos de linguagem lendo a arquitetura
Em 2026, Pagels, Hacks e Bemthuis testaram modelos de linguagem para achar sinais de débito de arquitetura em documentos soltos. Os documentos eram sintéticos. Quando não havia problema, o modelo ajustado para rodar dentro da empresa quase sempre apontou um: taxa de falsos positivos de 0,95 na primeira rodada e 1,00 na segunda, com precisão de 0,26 e 0,19. O modelo comercial de comparação foi mais preciso [@pagels2026, p. 6]. **Pergunta:** a ferramenta melhora a decisão das pessoas ou só aumenta a lista de alertas? **Método:** sortear reuniões com e sem o apoio da ferramenta e comparar dependências descobertas a tempo. **Ameaça:** documentos sintéticos são mais limpos que os reais.
:::

## O que carregar para a próxima aula
A arquitetura corporativa existe por causa de um desencontro entre quem decide e quem sente. A régua de alcance e volta mostra onde ele pode acontecer. O número de ligações reais mostra se ele acontece. O registro mostra se a organização aprendeu.

Falta uma peça. Se cada decisão exigisse uma reunião, a mesa pararia o hospital. A aula [aula:principios] mostra como uma decisão tomada uma vez pode orientar cem outras, e o que acontece quando ela vira frase de parede.

Se alguém perguntar o que você faz ao cuidar disso, uma resposta defensável é: "eu ajudo as áreas a enxergar o custo que uma cria para a outra, antes que ele fique caro". Repare no que a frase não promete. Ela não diz que você sabe mais que as áreas, nem que a economia já foi provada.
