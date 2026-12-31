# ideia
## Um fórum existe quando uma escolha não cabe em um time só
Um time que decide e sofre as consequências não precisa de fórum. O problema aparece quando quem escolhe e quem paga são pessoas diferentes. Cinco áreas podem criar cinco cadastros de clientes, cada um razoável para quem o criou, e a conta cair no colo de quem atende a cliente que mudou de endereço. Economistas chamam esse efeito sobre terceiros de **externalidade**. O fórum é uma das formas de pôr na mesma sala quem escolhe e quem sente.

::: definicao Fórum de arquitetura
Um grupo com composição conhecida e com **autoridade** para decidir uma classe declarada de escolhas técnicas que ultrapassam um time. Ele fica descrito por sete campos: o que recebe, até onde vai a alçada, o que o pedido precisa trazer, quem participa, qual regra fecha a decisão, em que prazo responde e com que saídas. Um oitavo campo, o **recurso**, diz a quem se leva a discordância.
:::

Esta definição em campos é da aula. Ela junta o que a literatura costuma separar. Oliver e colegas, em uma revisão sobre trabalho de comitês, observam que "comitê" e "conselho" têm significados parecidos: pessoas designadas para uma função ou um assunto em particular [@oliver2018, p. 2]. Kotusev e colegas descrevem os corpos de governança de arquitetura como grupos de arquitetas e arquitetos que tomam decisões de planejamento importantes e concedem aprovações [@kotusev2023]. Reiter, em dissertação sobre quatro empresas alemãs, põe a ênfase em outro lugar: o conselho de arquitetura representa as partes interessadas e cuida da coerência entre as partes, do reuso, da conformidade e da transparência dos motivos [@reiter2019, p. 60].

As três descrições não se contradizem, e a diferença entre elas é prática. Se o fórum é feito de especialistas, ele tende a decidir bem sobre técnica e mal sobre quem perde. Se é feito de representantes, acontece o inverso. A composição já é uma decisão de arquitetura.

| Nome que se usa | O que o distingue | Pergunta que revela a confusão |
|---|---|---|
| Fórum de arquitetura | Decide uma classe de escolhas que cruza times | Quem pode dizer não, e com que efeito? |
| Comunidade de prática | Aprende e propõe, com participação voluntária | O que acontece se ninguém seguir a proposta? |
| Comitê de portfólio | Decide em que gastar e em que ordem | Ele discute o desenho ou o orçamento? |
| Comitê de mudanças | Libera entregas para produção | Ele vê a escolha ou só o pacote pronto? |
| Grupo consultivo | Dá parecer a quem decide | De quem é o nome na decisão? |

Nas quatro empresas estudadas por Reiter havia conselho de arquitetura e diretoria executiva; em três, comunidade de prática; em três, conselho de portfólio de produtos; em duas, centro de excelência [@reiter2019, p. 62]. Fóruns quase nunca vivem sozinhos. Boa parte da demora nasce do pedido que visita três deles sem que ninguém saiba qual encerra o assunto.

O TOGAF dedica um capítulo ao conselho de arquitetura, no volume sobre capacidade e governança. O texto oficial pede cadastro para leitura, e nesta pesquisa ele não abriu para nós. Por isso esta aula não atribui ao TOGAF nenhuma regra de composição ou de quórum. Os lugares do ciclo em que o fórum aparece estão em [aula:prelim], [aula:faseg] e [aula:faseh].

## A assinatura pode estar com o fórum e a escolha com outra pessoa
Em 1997, Philippe Aghion e Jean Tirole separaram duas coisas que o organograma mistura. **Autoridade formal** é o direito de decidir. **Autoridade real** é o controle efetivo sobre a decisão. A segunda depende de quem tem a informação [@aghion1997, p. 1-2].

O raciocínio cabe em uma cena. A presidente do fórum pode recusar qualquer proposta. Na véspera, porém, chegaram onze propostas de vinte páginas. Ela não leu nove. Diante de uma proposta que não entende, recusar por sorteio seria pior do que aceitar a sugestão de quem estudou o caso. Então ela aprova. Aghion e Tirole mostram que isso é racional: uma chefia mal informada carimba a proposta do subordinado por receio de escolher algo pior, e com excesso de atividades sob sua autoridade formal ela perde o controle e endossa, sem querer, muitos projetos ruins [@aghion1997, p. 3].

```svg alt="Duas situações com a mesma assinatura. Quando o fórum leu e entendeu, quem escolhe é o fórum. Quando não teve tempo de ler, o fórum assina e quem escolheu foi o time" legenda="Compare as caixas cheias. A assinatura é igual nas duas linhas, e a escolha mudou de lugar. Autoridade formal é assinar; autoridade real é escolher."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="10" y="16" width="380" height="100" rx="10" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="24" y="42" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">O fórum leu e entendeu</text><rect x="24" y="56" width="140" height="44" rx="8" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="94" y="83" font-size="15" fill="#e6edf3" text-anchor="middle">fórum assina</text><path d="M168 78L213.0 78.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#6aaeff" transform="translate(213.0 78.0) rotate(0)"/><rect x="226" y="56" width="150" height="44" rx="8" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="301" y="83" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">fórum escolhe</text><rect x="10" y="134" width="380" height="100" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="24" y="160" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">O fórum não teve tempo de ler</text><rect x="24" y="174" width="140" height="44" rx="8" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="94" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">fórum assina</text><path d="M168 196L213.0 196.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(213.0 196.0) rotate(0)"/><rect x="226" y="174" width="150" height="44" rx="8" fill="#facc15" stroke="none" stroke-width="2"/><text x="301" y="201" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">time escolhe</text></svg>
```

A consequência contraria o senso comum. Quem quer mais controle costuma ampliar a lista do que passa pelo fórum. No modelo, a lista maior divide a mesma atenção por mais itens, e o controle real **diminui**. O fórum que decide tudo é o que menos escolhe.

Os autores apontam outros fatores que passam autoridade real a quem propõe, mesmo quando a formal fica em cima: urgência, reputação de não interferir no que importa pouco, boa medição de desempenho e várias chefias que precisam concordar para intervir [@aghion1997, p. 3]. Cada um tem versão no dia a dia de um fórum. O pedido que chega com prazo para amanhã já foi decidido por quem o trouxe.

::: exemplo Um caso documentado fora das empresas
Sharma, Savarimuthu e Stanger estudaram vinte anos de mensagens da comunidade que decide as mudanças da linguagem de programação Python. O líder do projeto tinha a palavra final e podia contrariar todos. Na maioria das propostas, contam os autores, ele ratificou uma posição a que a comunidade já tinha chegado; em um único caso registrado, decidiu contra a maioria [@sharma2021]. A autoridade formal era de uma pessoa. A real, quase sempre, de quem discutia.
:::

Carimbar, portanto, tem duas leituras. Pode ser abandono: ninguém leu. Pode ser confiança: a discussão aconteceu antes, à vista de todos, e o fórum confirmou. Em uma das empresas estudadas por Reiter, o conselho de arquitetura não decidia nada na reunião, porque princípios e decisões vinham prontos das comunidades [@reiter2019, p. 64]. Uma taxa de aprovação alta não distingue as duas situações. O que distingue é a existência de discussão registrada antes.

## A alçada fica onde a informação e o interesse apontam para o mesmo lado
Alçada é a resposta à pergunta "quem decide o quê sem perguntar a ninguém". O modelo de Aghion e Tirole ajuda a escolher, porque mostra o que se ganha e o que se perde.

Delegar de verdade, sem poder de voltar atrás, aumenta a **iniciativa**: quem sabe que não será atropelado investe mais em estudar o problema. O custo é a **perda de controle**: a pessoa vai escolher o que prefere, e nem sempre é o que a organização preferiria [@aghion1997, p. 3]. O peso de cada lado depende da **congruência**, a chance de que a melhor opção para o time seja também boa para o todo.

| O pedido | Quem sabe mais | Interesses alinhados? | Onde pôr a alçada |
|---|---|---|---|
| Biblioteca interna de um serviço | O time | Sim | No time |
| Formato de uma mensagem que oito times leem | Repartido | Em parte | No fórum, com quem lê |
| Fornecedor com contrato de cinco anos | Repartido | Pouco: o custo de sair é de outra pessoa | No fórum, com finanças e jurídico |
| Mudança que toca dado pessoal | Quem conhece a norma | Conflito possível com o prazo | Fora do time e fora do fórum |

A última linha merece atenção. Há escolhas em que nem o fórum tem alçada: ele recebe o parecer de quem responde pelo risco e convive com ele. A divisão entre quem opera, quem questiona e quem audita está em [aula:tresLinhas], e a volta possível de cada escolha, em [aula:reversivel].

O critério do custo, tão comum, é um substituto grosseiro. O cadastro único da Tamborim custava 30 mil, menos que o limite de 50 mil, e mesmo assim precisava ir ao fórum, porque cruzava cinco áreas. Dinheiro mede o tamanho da despesa de quem pediu. O que interessa é o tamanho do efeito em quem não pediu. A parte "Linha a linha", mais abaixo, mostra como tirar um limite em dinheiro de uma conta explícita, e quanto ele muda quando o fórum demora.

## Uma reunião pode decidir muito e resolver pouco
Em 1972, Cohen, March e Olsen propuseram olhar algumas organizações como **anarquias organizadas**: preferências mal definidas, processos que nem os membros entendem e participação que muda de uma semana para outra. Eles usaram universidades como exemplo e disseram que a descrição serve a qualquer organização, em parte e em parte do tempo [@cohen1972, p. 1].

A imagem que ficou famosa é a da lata de lixo. Cada oportunidade de decidir é uma lata em que as pessoas jogam problemas e soluções conforme aparecem. Um problema procura uma reunião onde caiba; uma solução procura um problema que a justifique; uma pessoa procura uma decisão em que participar. O modelo descreve três formas de uma decisão sair [@cohen1972, p. 8]:

- **Por resolução:** o grupo trabalha no problema até ter energia bastante para resolvê-lo.
- **Por descuido** (*oversight*): a decisão sai depressa, sem que ninguém note os problemas ligados a ela.
- **Por fuga** (*flight*): os problemas abandonam aquela decisão e vão se prender a outra; agora dá para decidir, e nada foi resolvido.

Nas simulações do artigo, em média, 12,3 dos 20 problemas terminavam sem solução, embora quase todas as escolhas fossem feitas [@cohen1972, p. 9]. Das escolhas feitas, 40% resolviam problemas; com carga leve eram 55%, e com carga moderada, 30% [@cohen1972, p. 9]. Decidir e resolver são contas separadas.

::: debate O modelo resistiu ao tempo?
O programa de 1972 recebeu críticas duras. Bendor, Moe e Shotts notaram, entre outros pontos, que no código original problemas e pessoas se moviam em bloco, de modo que o texto descrevia um mecanismo e o programa executava outro. Fioretti e Lomi relatam essa crítica e refizeram o modelo com agentes independentes. Das oito conclusões originais, cinco se confirmaram, entre elas a de que a maioria das decisões sai por descuido; três não se sustentaram [@fioretti2008].

O que fica é um mecanismo plausível, reproduzido em outra implementação. O que falta é medida direta: os dois trabalhos são simulações, e nenhum deles observou um fórum de arquitetura.
:::

Traduza para a ata. "Vamos aprofundar" é uma fuga: o problema sai desta reunião e procura outra. "Aprovado", sem que ninguém tenha citado as quatro áreas afetadas, é um descuido. As três linhas da etiqueta, o quê, quem e quando, servem para impedir que as duas saídas pareçam uma resolução.

## Decidir e aconselhar são serviços diferentes
Um fórum pode ser **deliberativo**, quando a decisão é dele, ou **consultivo**, quando ele dá parecer e outra pessoa decide. Misturar os dois é a origem mais comum da pergunta "mas isso foi aprovado ou não?".

Há dado brasileiro sobre isso. Em dissertação de 2018 na Universidade Católica de Brasília, Adriana Salgueiro leu os atos de criação de 24 comitês de tecnologia de ministérios e órgãos da administração direta. Metade se declarava deliberativa. Outros 12,5% eram consultivos e 8,3% se diziam diretivos e consultivos ao mesmo tempo. Em 29,2% dos casos, sete comitês, o ato não dizia qual era a natureza [@salgueiro2018, p. 114].

A omissão tinha efeito jurídico. A mesma dissertação cita uma instrução normativa federal de 2014, sobre contratações de tecnologia, segundo a qual, se o comitê não fosse deliberativo, as aprovações caberiam à autoridade máxima do órgão [@salgueiro2018, p. 88]. Quem não escrevia a palavra ficava sem saber de quem era a assinatura. Não conferimos se aquela instrução segue em vigor; ela entra aqui como história.

Ser consultivo não é ser menor. Em um estudo com quinze arquitetas e arquitetos de uma empresa europeia de software, 53% dos times diziam decidir no estilo **consultivo**: uma pessoa decide depois de ouvir as outras. O motivo dado era evitar impasse e decidir a tempo, sem perder a opinião do time. No mesmo estudo, a maioria via com bons olhos os grupos de direção de arquitetura, e a consulta a eles era em geral voluntária [@dasanayake2017]. É uma empresa e são quinze entrevistas. A pista, mesmo assim, é boa: um fórum que ajuda a reduzir a complexidade do problema é procurado.

# imagine
## A oficina acerta na etiqueta e esconde quem não está no balcão
A comparação acerta no essencial: quem deixa a bicicleta quer sair com uma resposta que possa usar. Ela engana em três pontos.

**Na oficina, só há uma dona.** A bicicleta é de quem a levou, e o conserto não atrapalha a vizinha. No fórum, o pedido de um time mexe na vida de outros, e muitos deles nem sabem que a bicicleta entrou. Uma etiqueta completa teria uma quarta linha: quem perde com esta decisão, e se essa pessoa foi ouvida.

**A oficina conhece bicicletas.** Quem conserta sabe mais do que quem pede. No fórum é comum ser o contrário: o time estudou o caso por três semanas e o grupo tem vinte minutos. O papel do fórum é trazer o que o time não tinha como saber, como a mudança que outra área planeja para março.

**A oficina não disputa quem passa primeiro.** Na pauta, a ordem é poder. Veremos mais abaixo um caso em que a ordem das votações escolhe o vencedor, com as mesmas pessoas e as mesmas preferências.

# preveja
## A reunião tende a repetir o que todas as pessoas já sabem
Imagine que o fórum tem todas as informações de que precisa, só que espalhadas. Três fatos são conhecidos por todo mundo e favorecem a opção A. Outros três, que juntos mostram que B é melhor, estão cada um na cabeça de uma pessoa. Psicólogas sociais chamam essa situação de **perfil oculto**. O que você acha que acontece na conversa?

```svg alt="Três pessoas na reunião. As três conhecem os fatos A, B e C. Cada uma conhece mais um fato que as outras não têm" legenda="Conte os azuis: são três fatos repetidos nove vezes. Os amarelos são três fatos, e cada um depende de uma pessoa falar."
<svg viewBox="0 0 400 228" font-family="system-ui"><rect width="400" height="228" fill="#0f1419"/><rect x="12" y="12" width="120" height="140" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="72" y="34" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Vendas</text><rect x="22" y="46" width="30" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="37" y="67" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">A</text><rect x="57" y="46" width="30" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="72" y="67" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">B</text><rect x="92" y="46" width="30" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="107" y="67" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">C</text><circle cx="72" cy="114" r="20" fill="#facc15"/><text x="72" y="120" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">1</text><rect x="140" y="12" width="120" height="140" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="34" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Dados</text><rect x="150" y="46" width="30" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="165" y="67" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">A</text><rect x="185" y="46" width="30" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="200" y="67" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">B</text><rect x="220" y="46" width="30" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="235" y="67" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">C</text><circle cx="200" cy="114" r="20" fill="#facc15"/><text x="200" y="120" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">2</text><rect x="268" y="12" width="120" height="140" rx="10" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="328" y="34" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Risco</text><rect x="278" y="46" width="30" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="293" y="67" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">A</text><rect x="313" y="46" width="30" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="328" y="67" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">B</text><rect x="348" y="46" width="30" height="30" rx="5" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="363" y="67" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">C</text><circle cx="328" cy="114" r="20" fill="#facc15"/><text x="328" y="120" font-size="17" fill="#0f1419" text-anchor="middle" font-weight="700">3</text><rect x="12" y="170" width="16" height="16" rx="3" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="36" y="184" font-size="15" fill="#e6edf3" text-anchor="start">o que as três pessoas já sabem</text><circle cx="20" cy="208" r="8" fill="#facc15"/><text x="36" y="213" font-size="15" fill="#e6edf3" text-anchor="start">o que só uma delas sabe</text></svg>
```

A previsão comum é que a discussão faça os fatos aparecerem. O resultado típico é outro. Grupos discutem mais o que já era compartilhado do que o que só uma pessoa sabe, e com isso confirmam a opção pior [@nicholson2021, p. 2]. Uma metanálise de Lu, Yuan e McLeod reuniu 65 estudos feitos em 25 anos. Segundo o relato de Nicholson e colegas, a parcela da informação exclusiva que chegou a ser posta em comum teve correlação de 0,56 com a qualidade da decisão [@nicholson2021, p. 2]. É uma correlação grande para a área. São, porém, tarefas de laboratório construídas para ter uma resposta certa, o que um fórum real raramente tem.

O mesmo artigo relata um experimento que muda uma regra pequena. Quando os participantes conheciam a preferência dos colegas antes de discutir, 28% achavam a melhor opção; sem essa informação, 61%. Em grupos presenciais, quem trocava primeiro os fatos e só depois as preferências acertava em 40% das vezes, contra 7% de quem fazia o inverso [@nicholson2021, p. 3-4].

::: exemplo Uma regra de pauta que nasce daí
Na página do pedido, a primeira parte tem só fatos, e cada área acrescenta por escrito um fato que as outras provavelmente não conhecem. A recomendação vem na última seção. Na reunião, a pessoa mais antiga fala por último. É uma aplicação da aula. Os estudos testaram a ordem entre fatos e preferências, e não este formulário.
:::

## Especialistas discordam mais do que elas mesmas esperam
Outra previsão otimista: duas revisoras experientes, com a mesma proposta e as mesmas instruções, chegarão a notas parecidas. Pier e colegas reproduziram o processo de avaliação de projetos dos institutos nacionais de saúde dos Estados Unidos. Foram 43 pessoas revisoras e 25 projetos reais. O coeficiente que mede a concordância entre as notas deu zero, com intervalo de 95% de 0 a 0,14 [@pier2018]. Duas notas do mesmo projeto eram tão parecidas quanto notas de projetos diferentes.

Cuidado ao transportar o número. A amostra só tinha projetos de boa qualidade, todos financiados cedo ou tarde, e os próprios autores dizem que a concordância poderia ser maior com projetos mais variados. Pesquisa em saúde também não é arquitetura. A lição que sobrevive é de método: se o seu fórum nunca pediu a duas pessoas que avaliassem o mesmo pedido em separado, ele não sabe se o resultado depende do pedido ou de quem estava na sala.

## "O fórum fica mais duro perto do almoço" é uma história que vale desconfiar
Um dos estudos mais contados sobre decisões em série analisou 1.112 julgamentos de pedidos ligados à liberdade condicional em Israel, feitos por oito juízes. A parcela de respostas favoráveis caía de cerca de 65% para quase zero ao longo de cada sessão e voltava a 65% depois do intervalo [@danziger2011]. Virou exemplo de palestra: decisões dependeriam da fome de quem decide.

Em 2016, Andreas Glöckner simulou um juiz perfeitamente racional, sem fome nem cansaço. Decisões favoráveis levavam mais tempo, 7,4 minutos contra 5,2. Um juiz que evita começar um caso longo pouco antes da pausa deixa os casos favoráveis para a sessão seguinte. Com cinco minutos restantes, 12% dos casos favoráveis ainda caberiam, contra 46% dos desfavoráveis. A simulação produziu uma queda de tamanho parecido com a observada [@glockner2016]. A conclusão do artigo é que o efeito foi superestimado, e não que ele é zero.

Para um fórum, a versão corrigida é mais útil do que a original. O fim da pauta é diferente do começo porque **os itens que sobram para o fim são diferentes**. Antes de culpar o cansaço, olhe quem monta a ordem e quais pedidos sempre ficam para a próxima.

## Mais aprovação parece mais segurança
A quarta previsão é a mais cara. Depois de um incidente, a reação comum é acrescentar uma aprovação. O relatório DORA de 2019 separou dois processos de liberação de mudanças: um leve e claro, outro pesado, com aprovação de um comitê ou de uma gerente sênior de fora do time. Quem trabalhava com o processo pesado tinha 2,6 vezes mais chance de estar no grupo de pior desempenho de entrega, e a pesquisa não encontrou indício de menos falhas [@dora2019, p. 50]. Quem entendia com clareza o caminho para aprovar uma mudança tinha 1,8 vez mais chance de estar no grupo de elite [@dora2019, p. 52].

O resultado é sobre liberar código, e não sobre escolher arquitetura. Os limites dele estão na parte "Quebre de propósito".

# rodar
## Exigir mais votos troca um erro por outro
Um fórum erra de dois jeitos: aprova uma proposta ruim ou recusa uma boa. Em 1984, Raaj Sah e Joseph Stiglitz propuseram que a forma como as pessoas são organizadas muda o modo como os erros individuais se somam, ainda que a capacidade de cada uma seja a mesma [@sah1984]. Em 1988, incluíram os comitês e perguntaram qual é o tamanho e o grau de consenso ideais [@sah1988].

Dá para refazer a ideia com uma conta. Suponha que cada pessoa, sozinha, aprove uma proposta boa com chance $p_b$ e uma ruim com chance $p_r$, e que todas julguem sem copiar as outras. Se o fórum tem $n$ pessoas e exige $k$ votos, a chance de aprovar é

$$ A(n,k,p) = \sum_{j=k}^{n} \binom{n}{j} p^{j} (1-p)^{n-j} $$

A soma percorre todas as formas de ter pelo menos $k$ votos favoráveis. A tabela usa cinco pessoas, $p_b = 0{,}8$ e $p_r = 0{,}3$. Os números são inventados.

| Votos exigidos | Aprova a boa | Aprova a ruim |
|---|---|---|
| 1 de 5 | 100,0% | 83,2% |
| 2 de 5 | 99,3% | 47,2% |
| 3 de 5 | 94,2% | 16,3% |
| 4 de 5 | 73,7% | 3,1% |
| 5 de 5 | 32,8% | 0,2% |

Refaça a linha do meio para a proposta boa. Três votos podem vir de 10 trios, quatro votos de 5 quartetos, e cinco de um grupo só: $10 \cdot 0{,}8^3 \cdot 0{,}2^2 + 5 \cdot 0{,}8^4 \cdot 0{,}2 + 0{,}8^5 = 0{,}205 + 0{,}410 + 0{,}328 = 0{,}942$.

Falta dar um preço a cada erro. Suponha que 60% das propostas sejam boas. No primeiro caso, recusar uma boa perde 20 e aprovar uma ruim perde 100. No segundo, os dois valores trocam de lugar. A perda esperada por proposta fica assim.

| Votos exigidos | Aprovar a ruim custa cinco vezes mais | Recusar a boa custa cinco vezes mais |
|---|---|---|
| 1 de 5 | 33,3 | 6,7 |
| 2 de 5 | 19,0 | **4,2** |
| 3 de 5 | 7,2 | 4,8 |
| 4 de 5 | **4,4** | 16,0 |
| 5 de 5 | 8,2 | 40,4 |

Para conferir um valor, tome 4 votos no primeiro caso: $0{,}6 \cdot 0{,}263 \cdot 20 + 0{,}4 \cdot 0{,}031 \cdot 100 = 3{,}2 + 1{,}2 = 4{,}4$. O negrito marca a menor perda de cada coluna.

```svg alt="Barras para cinco regras de votação. De 1 a 5 votos exigidos, a boa ideia recusada sobe de zero para 67 por cento e a má ideia aprovada cai de 83 para zero" legenda="Leia da esquerda para a direita. Exigir mais votos troca um erro pelo outro. Nenhuma regra zera os dois."
<svg viewBox="0 0 400 252" font-family="system-ui"><rect width="400" height="252" fill="#0f1419"/><text x="14" y="24" font-size="15" fill="#a9b7c6" text-anchor="start">erros em %</text><rect x="34" y="195.9535" width="24" height="0.0465" rx="2" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="62" y="67.03999999999999" width="24" height="128.96" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><text x="60" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">1/5</text><rect x="106" y="194.915" width="24" height="1.085" rx="2" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="134" y="122.83999999999999" width="24" height="73.16000000000001" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><text x="132" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">2/5</text><rect x="178" y="187.01" width="24" height="8.99" rx="2" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="206" y="170.735" width="24" height="25.265" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><text x="204" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">3/5</text><rect x="250" y="155.235" width="24" height="40.765" rx="2" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="278" y="191.195" width="24" height="4.805000000000001" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><text x="276" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">4/5</text><rect x="322" y="91.83999999999999" width="24" height="104.16000000000001" rx="2" fill="#6aaeff" stroke="none" stroke-width="0"/><rect x="350" y="195.69" width="24" height="0.31000000000000005" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><text x="348" y="216" font-size="15" fill="#e6edf3" text-anchor="middle">5/5</text><path d="M20 196H388" stroke="#a9b7c6" stroke-width="2"/><rect x="150" y="30" width="14" height="14" rx="2" fill="#6aaeff" stroke="none" stroke-width="0"/><text x="170" y="43" font-size="15" fill="#e6edf3" text-anchor="start">boa ideia recusada</text><rect x="150" y="54" width="14" height="14" rx="2" fill="#fb8b8b" stroke="none" stroke-width="0"/><text x="170" y="67" font-size="15" fill="#e6edf3" text-anchor="start">má ideia aprovada</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">votos exigidos para aprovar</text></svg>
```

Repare em três coisas. A maioria simples, 3 de 5, é melhor do que uma pessoa sozinha **nos dois erros**: aprova 94,2% das boas, contra 80%, e 16,3% das ruins, contra 30%. A unanimidade quase elimina a proposta ruim e recusa duas de cada três boas. E a melhor regra depende do que dói mais: com proposta ruim cinco vezes mais cara, 4 de 5; com proposta boa cinco vezes mais valiosa, 2 de 5.

A teoria tem apoio em campo, em outro ramo. Felipe Csaszar examinou mais de 150 mil decisões de compra de ações em 609 fundos. Elevar o consenso exigido para aprovar veio junto com mais oportunidades boas perdidas, menos escolhas ruins e menos projetos aprovados [@csaszar2012]. Em 2026, ele e John Eklund levaram a conta para o apetite por risco: um grupo que exige unanimidade se comporta como se fosse mais avesso ao risco do que os membros; um em que uma pessoa pode aprovar sozinha, como se gostasse mais de risco [@csaszar2026].

::: teorema A regra única desperdiça
Se um fórum recebe propostas de dois tipos, um em que o erro caro é aprovar e outro em que o erro caro é recusar, então uma regra de votação única não pode ser a melhor para os dois, exceto quando as regras ótimas coincidem.
:::

::: demonstracao Com os números da aula
Chame de $L_k$ a perda esperada com $k$ votos. No primeiro caso o menor valor é $L_4 = 4{,}4$; no segundo, $L_2 = 4{,}2$. Os mínimos são únicos nos dois casos. Se a regra for $k = 4$ para todos, o segundo tipo perde $16{,}0$ em vez de $4{,}2$. Se for $k = 2$, o primeiro perde $19{,}0$ em vez de $4{,}4$. Se for $k = 3$, os dois ficam acima do mínimo, com $7{,}2$ e $4{,}8$. Logo, nenhum $k$ único alcança o menor valor nos dois tipos. O enunciado geral segue do mesmo argumento: uma regra comum só alcança os dois mínimos se pertencer aos dois conjuntos de regras ótimas. $\blacksquare$
:::

O enunciado é da aula, inspirado na pergunta dos autores sobre o consenso ótimo. A aplicação é direta. Contratar um fornecedor por cinco anos pede mais gente convencida. Deixar um time testar uma ideia por três semanas pede uma pessoa disposta a dizer sim.

## A conta depende de as pessoas pensarem separadas
O ganho da maioria vem da **independência**. Marie-Jean de Condorcet já tinha visto isso em 1785: se cada pessoa acerta mais do que erra, e se os votos são independentes, a maioria acerta mais do que uma pessoa só, e o acerto cresce com o tamanho do grupo. A enciclopédia de filosofia de Stanford, ao explicar o teorema, avisa que essas condições são muito idealizadas [@list2022].

Suponha que, com chance $c$, todo o grupo siga a primeira voz, e que com chance $1-c$ cada pessoa pense por si. A chance de aprovar vira

$$ A_c = c\,p + (1-c)\,A(n,k,p) $$

Com $c = 0{,}5$, o fórum de cinco pessoas aprova 87,1% das boas, em vez de 94,2%, e 23,2% das ruins, em vez de 16,3%. Metade do ganho sumiu, e as cinco horas de trabalho continuam sendo pagas. Convidar mais gente não corrige: com $c = 1$, um auditório vale uma pessoa.

É por isso que voto ou parecer escrito **antes** da conversa não é burocracia. Ele compra independência. Na revisão de Oliver e colegas, métodos formais de consenso se saíram, em geral, melhor do que a conversa informal, e entre os motivos prováveis está o julgamento individual feito em sigilo [@oliver2018, p. 7]. As autoras avisam que o motivo exato não é conhecido.

## Um fórum sobrecarregado perde a escolha e pode até ganhar com isso
Agora o modelo de Aghion e Tirole, com formas simples de custo. O fórum se esforça $E$ para entender a proposta; o time se esforça $e$ para achar uma boa. O ganho do fórum com a sua opção preferida é $B$, e $\alpha$ é a congruência: a parte desse ganho que ele recebe quando vale a preferida do time. Com o fórum no comando, cada lado escolhe o esforço que equilibra o ganho e o custo [@aghion1997, p. 8-10]:

$$ (1-\alpha e)\,B = c_F\,E \qquad (1-E)\,b = e $$

A primeira equação diz que o fórum lê menos quando confia no time. A segunda diz que o time estuda menos quando espera ser atropelado. O símbolo $c_F$ é o custo de ler: sobe quando a pauta incha. O custo quadrático é escolha da aula, para que a conta caiba em poucas linhas.

Para ter números, faça $B = 1$ e $b = 0{,}8$, e suponha que o time receba 0,6 do seu ganho quando vale a preferida do fórum. São valores inventados. O **carimbo** é a chance de o fórum não ter entendido e o time ter achado uma opção: $(1-E)\,e$.

| Congruência $\alpha$ | Custo de ler $c_F$ | O fórum lê ($E$) | O time propõe ($e$) | Carimbo | Ganho do fórum se guarda | Ganho do fórum se delega |
|---|---|---|---|---|---|---|
| 0,2 | 1,5 | 0,63 | 0,30 | 0,11 | **0,35** | 0,17 |
| 0,2 | 3 | 0,30 | 0,56 | 0,40 | **0,24** | 0,16 |
| 0,2 | 9 | 0,10 | 0,72 | 0,66 | **0,19** | 0,16 |
| 0,6 | 1,5 | 0,51 | 0,39 | 0,19 | 0,43 | **0,45** |
| 0,6 | 3 | 0,21 | 0,63 | 0,50 | 0,44 | **0,47** |
| 0,6 | 9 | 0,06 | 0,75 | 0,71 | 0,47 | **0,48** |

Confira a primeira linha nas duas equações. Com $E = 0{,}63$, o time se esforça $(1 - 0{,}63) \cdot 0{,}8 = 0{,}30$. Com $e = 0{,}30$, o fórum se esforça $(1 - 0{,}2 \cdot 0{,}30)/1{,}5 = 0{,}63$. Os dois valores se sustentam. O carimbo é $0{,}37 \cdot 0{,}30 = 0{,}11$. O ganho é o que o fórum recebe com a opção que vale, menos o custo de ler, $c_F E^2/2$. O negrito marca a melhor escolha de cada linha.

Olhe a coluna do carimbo: o time achou uma opção e o fórum assinou sem entender. Quando ler fica seis vezes mais caro, ela sai de 0,11 para 0,66 nas três primeiras linhas. As duas últimas colunas mostram o que isso significa. Com pouca congruência, 0,2, guardar a palavra final rende mais, mesmo com o fórum cheio. Com congruência de 0,6, delegar rende mais nas três linhas, e a diferença é pequena.

Há um detalhe que o senso comum não prevê. Nas três últimas linhas, o fórum que guarda a decisão fica **melhor** quando ler encarece: de 0,43 para 0,47. A sobrecarga o impede de interferir, e o time passa a estudar mais. É o que Aghion e Tirole chamam de efeito ambíguo da sobrecarga [@aghion1997, p. 11]. Quem melhora "por estar sem tempo" está recebendo um recado: aquela alçada deveria ser do time, por escrito.

::: limite O que o modelo deixa de fora
Uma proposta por vez, uma chefia, um time, ganhos conhecidos e ninguém de fora prejudicado. Se a escolha do time causa dano a uma terceira área, o termo $\alpha$ do fórum precisa incluir esse dano, e isso só acontece se a área estiver representada. O modelo ajuda a fazer a pergunta. Ele não calcula a alçada da sua organização.
:::

## O calendário cobra antes de a reunião começar
Muito fórum demora sem estar ocupado. Se ele se reúne a cada $T$ dias úteis e os pedidos chegam em qualquer dia com a mesma chance, a espera média até a próxima reunião é $T/2$. Se uma fração $q$ dos pedidos é devolvida na reunião por falta de informação e volta na seguinte, cada devolução custa mais $T$. O número médio de devoluções é $q/(1-q)$, então

$$ W = \frac{T}{2} + \frac{q}{1-q}\,T $$

Com reunião quinzenal, $T = 10$ dias úteis, e 40% de devoluções, a espera média é $5 + 6{,}7 = 11{,}7$ dias. Reunir-se toda semana baixa para 5,8. Manter a quinzena e fazer a triagem no mesmo dia, de modo que ninguém seja devolvido na reunião, baixa para 5,0. A triagem diária ganha da reunião semanal e custa menos horas do grupo inteiro. A conta supõe que a triagem elimina as devoluções e que a pauta comporta todos os pedidos. Quando não comporta, forma-se fila, e o assunto passa a ser o de [aula:little]. O prazo por tipo de decisão está em [aula:relogiodecisao].

# linhas
## Um decreto brasileiro já escreveu o que uma carta de fórum precisa ter
Quem monta um fórum costuma começar pelos convites. A administração pública federal foi obrigada a começar por outro lugar. O Decreto nº 12.002, de 22 de abril de 2024, tem um capítulo inteiro sobre **colegiados**, o nome jurídico para comitês, comissões e conselhos. Ele vale para o governo federal, e não para empresas. Lido como lista de verificação, serve a qualquer fórum, porque cada item nasceu de um defeito conhecido.

**Antes de criar.** O processo precisa indicar por que a questão pede um colegiado, e não uma autoridade singular; por que ele deve ser permanente, se não tiver data para acabar; e quais colegiados já tratam de matéria parecida (art. 37, I a III). O texto ainda recusa um motivo muito comum: a mera necessidade de reuniões eventuais para debate ou articulação não justifica criar um colegiado (art. 38, § 1º) [@decreto12002].

**Ao criar.** O ato indica competências; composição e quem preside; **quórum de reunião e quórum de aprovação**; periodicidade e forma de convocar reunião extraordinária; possibilidade de participar por vídeo; quem faz a secretaria; regimento, quando for o caso; relatórios; e a data de encerramento, se for temporário (art. 38) [@decreto12002].

**Enquanto espera.** Pedida a anuência de um órgão que vai participar ou ser afetado, o silêncio por quinze dias úteis conta como concordância (art. 36, § 6º) [@decreto12002]. É uma **opção padrão** com prazo, prevista em norma.

**Quando para.** Um colegiado permanente sem registro de reunião por um ano deve ser extinto ou retomado, com as medidas necessárias, se for essencial (art. 44) [@decreto12002]. A norma prevê a própria inutilidade.

O decreto separa finalidades: assessorar, articular, monitorar, formular propostas, normatizar assuntos internos e deliberar (art. 34). E esclarece que, se o colegiado foi criado para propor, o resultado é recebido como sugestão (art. 38, § 2º) [@decreto12002]. É a distinção entre conselho e decisão que faltava em sete dos 24 comitês de Salgueiro.

## O regulador de bancos pede registro e independência
Para o comitê de riscos de instituições financeiras, a Resolução CMN nº 4.557, de 2017, traz exigências de outro tipo. O comitê precisa manter registros de suas deliberações e decisões (art. 45, § 1º, VI), ter pelo menos três integrantes (§ 2º), e o regimento deve dizer o número máximo de integrantes, as regras de funcionamento, a periodicidade mínima, a forma de prestar contas e o prazo de mandato, quando houver (§ 3º). A maioria não pode ter sido empregada da instituição nos últimos seis meses nem participar das decisões executivas (§ 5º) [@cmn4557].

Um fórum de arquitetura não é um comitê de riscos, e essas regras não se aplicam a ele. O contraste ensina duas coisas. O regulador fixa um **máximo** a ser declarado, coisa que quase nenhum fórum faz. E ele se preocupa com quem não tem interesse direto no resultado, o que um fórum formado só por quem lidera times nunca terá.

## Sete campos, uma página
Com as duas normas e a evidência das seções anteriores, a carta da Tamborim fica assim. Os valores são inventados.

| Campo | O que a Tamborim escreveu | De onde vem a exigência |
|---|---|---|
| Finalidade | Decidir escolhas que atingem mais de uma área ou prendem a empresa por mais de um ano. Não discute prioridade nem orçamento | Decreto, arts. 34 e 38, I |
| Alçada | Até uma área e 50 mil reais, o time decide e registra. Dado pessoal ou norma do setor: parecer de quem responde pelo risco, antes | Autoridade real; três linhas |
| Entrada | Uma página: fatos, duas opções comparadas, quem é afetado, custo da espera. Recomendação por último | Perfil oculto |
| Composição | Seis cadeiras: três times, dados, operação e atendimento. Teto de oito. Mandato de um ano, com metade trocada a cada semestre | Revisão de comitês; decreto; resolução |
| Regra de decisão | Consenso por objeção. Sem ele, quem preside decide e escreve por quê. Contrato acima de um ano: 5 de 6 | Votos e erros |
| Prazo | Triagem em 1 dia útil. Decisão em até 5. Vencido o prazo, vale a proposta do time, salvo se tocar norma | Opção padrão |
| Saída | Aprovado, aprovado com condição, recusado com alternativa ou devolvido com pedido claro. Sempre com responsável e data de revisão | Ata que se cumpre |
| Recurso e fim | Discordância vai à diretoria de tecnologia, uma vez, por escrito. Sem reunião por seis meses, o fórum acaba | Decreto, art. 44 |

```svg alt="O pedido de uma página entra na triagem, que responde em até um dia útil. Da triagem ele volta com o que falta, fica no time ou segue para decisão em até cinco dias úteis, de onde sai com o quê, quem e quando" legenda="Siga o ponto amarelo. Há três saídas, e cada uma tem prazo. Não existe uma caixa chamada em análise."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><rect x="10" y="14" width="170" height="56" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="95" y="38" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Pedido</text><text x="95" y="59" font-size="15" fill="#a9b7c6" text-anchor="middle">uma página</text><rect x="10" y="104" width="170" height="56" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="95" y="128" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Triagem</text><text x="95" y="149" font-size="15" fill="#a9b7c6" text-anchor="middle">até 1 dia útil</text><rect x="10" y="194" width="170" height="56" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="95" y="218" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Decisão</text><text x="95" y="239" font-size="15" fill="#a9b7c6" text-anchor="middle">até 5 dias úteis</text><path d="M95 72L95.0 93.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(95.0 93.0) rotate(90)"/><path d="M95 162L95.0 183.0" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#a9b7c6" transform="translate(95.0 183.0) rotate(90)"/><rect x="236" y="14" width="154" height="56" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="313" y="38" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Volta</text><text x="313" y="59" font-size="15" fill="#a9b7c6" text-anchor="middle">diz o que falta</text><rect x="236" y="104" width="154" height="56" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="313" y="128" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Fica no time</text><text x="313" y="149" font-size="15" fill="#a9b7c6" text-anchor="middle">e é registrado</text><rect x="236" y="194" width="154" height="56" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="313" y="218" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Sai com 3 linhas</text><text x="313" y="239" font-size="15" fill="#a9b7c6" text-anchor="middle">o quê, quem, quando</text><path d="M182 122L228.1 68.8" stroke="#fb8b8b" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#fb8b8b" transform="translate(228.1 68.8) rotate(-49)"/><path d="M182 136L225.0 136.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#34d399" transform="translate(225.0 136.0) rotate(0)"/><path d="M182 222L225.0 222.0" stroke="#c084fc" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#c084fc" transform="translate(225.0 222.0) rotate(0)"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M95 72V222H234"/></circle></svg>
```

**Seis cadeiras, e não vinte.** A revisão de Oliver e colegas indica que grupos de seis a doze pessoas tendem a se sair melhor do que os menores ou maiores. Abaixo de seis, a confiabilidade cai depressa; acima de dez ou doze, o ganho de cada pessoa a mais diminui [@oliver2018, p. 6]. A mesma revisão recomenda escolher quem preside pela habilidade de facilitar e pela visão geral, mais do que pelo conhecimento especializado [@oliver2018, p. 1], e reconhece que há pouca evidência rigorosa sobre as competências de quem preside [@oliver2018, p. 7]. A evidência vem de saúde, empresas e psicologia. Não encontramos, nesta busca, estudo que teste o tamanho ideal de um fórum de arquitetura.

**Prazo vencido vale a proposta do time.** Esta linha é a mais discutida. Ela transfere autoridade real, de propósito, para quem está pronto. A exceção para norma existe porque o silêncio não pode aprovar o que a lei exige avaliar.

## Quatorze caminhos, seis lidos: um pedido do começo ao fim
A carta diz que o pedido sai aprovado, aprovado com condição, recusado ou devolvido. Falta o texto que explica a resposta: o **parecer**. O caso abaixo é fictício, com números inventados, e as práticas que ele mostra são da autora. São experiência de trabalho, e não pesquisa. Onde há estudo, ele aparece citado.

**O pedido.** Em agosto de 2027, Rui traz a Troca Livre: a cliente compra em uma loja da Tamborim e troca em qualquer outra, ou pela internet. O desenho tem 11 decisões e 14 caminhos de troca, da troca com nota na mesma cidade à devolução de um presente. Noor escreve o parecer até quinta-feira. Estela, a diretora de tecnologia, quer anunciar na segunda, no encontro com as lojas.

**O que aconteceu na leitura.** Noor abriu seis caminhos. Os outros oito estavam em uma pasta sem acesso para ela. Ela percebeu na terça e pensou que alguém liberaria. Na quinta, ninguém tinha liberado.

| Saída | O que melhora | O que piora |
|---|---|---|
| Aprovar com ressalvas | O anúncio sai na segunda | Os oito caminhos não lidos passam a valer como lidos |
| Recusar e pedir tudo de novo | Ninguém poderá dizer que Noor deixou passar | Um desenho bom volta para a fila, e Rui ouve que errou |
| Dizer "ainda não", com o que falta e o que já pode andar | O sim fica do tamanho da leitura | O anúncio espera, e Estela precisa explicar por quê |

**Na sala.** Noor escolheu a terceira e começou pelo que estava bom: "A direção está certa. Trocar em qualquer loja é o que queremos, e o jeito de identificar a compra resolve a maior dúvida do atendimento". Só depois veio o resto: "Li seis dos quatorze caminhos. Não testei nada. Quatro pontos seguram o sim".

Estela perguntou o que todo mundo pensava: "Se os seis estão bons, os outros não devem estar também?". Noor respondeu: "Talvez. Eu não sei, e o parecer diz isso". Rui estava calado. Ele tinha ouvido "ainda não" e parado ali.

**O que ficou por escrito.** Quatro pontos, cada um com quem fecha e até quando; a lista dos oito caminhos por nome; e a autorização para Rui começar o ensaio dos seis lidos.

**O que ninguém previu.** Noor leu os oito na semana seguinte. Sete estavam bem. O oitavo, a troca de presente sem nota, registrava cada troca como venda nova. Em uma loja de ensaio, 171 vendas e 41 trocas viraram 212 vendas. O defeito mexeria na comissão de quem vende e no estoque. O anúncio saiu nove dias depois do previsto.

**Quem ganhou e quem perdeu.** Ganharam as vendedoras, que teriam a comissão corrigida para baixo no mês seguinte, e o atendimento. Estela perdeu o palco do encontro. Rui perdeu uma semana, e recuperou algo que a aprovação apressada não daria: o desenho passou a ter dois nomes embaixo. Noor também teve uma parte no atraso. Soube na terça que faltava acesso e avisou na quinta. Ela disse isso na reunião, antes que alguém perguntasse.

**Sinal de que é hora de mudar.** Se os quatro pontos virarem doze na segunda rodada, o problema está no que foi combinado para a revisão, e não no desenho.

```svg alt="Quatorze quadros. Seis têm um olho aberto e estão em verde; oito têm um olho riscado e contorno tracejado" legenda="Cada quadro é um caminho de troca. O ponto percorre só o que foi lido. Sem a parte de baixo, a ata mostraria seis e a sala lembraria quatorze."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Quatorze caminhos, seis lidos</text><g transform="translate(24 42)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="56" y="60" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">6 · lido por Noor</text><rect x="24" y="72" width="50" height="44" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(37 82)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><rect x="83" y="72" width="50" height="44" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(96 82)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><rect x="142" y="72" width="50" height="44" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(155 82)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><rect x="201" y="72" width="50" height="44" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(214 82)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><rect x="260" y="72" width="50" height="44" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(273 82)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><rect x="319" y="72" width="50" height="44" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(332 82)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><text x="24" y="138" font-size="15" fill="#a9b7c6" text-anchor="start">o sim vale até aqui</text><g transform="translate(24 158)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="56" y="176" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">8 · ninguém leu</text><rect x="24" y="188" width="38" height="44" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(31 198)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><rect x="68" y="188" width="38" height="44" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(75 198)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><rect x="112" y="188" width="38" height="44" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(119 198)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><rect x="156" y="188" width="38" height="44" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(163 198)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><rect x="200" y="188" width="38" height="44" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(207 198)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><rect x="244" y="188" width="38" height="44" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(251 198)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><rect x="288" y="188" width="38" height="44" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(295 198)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><rect x="332" y="188" width="38" height="44" rx="8" fill="#0f1419" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(339 198)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="24" y="254" font-size="15" fill="#a9b7c6" text-anchor="start">aqui o parecer diz: não li</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M24 122H378"/></circle></svg>
```

## O parecer diz o que está bom, o que segura, o que anda e o que ninguém leu
Na prática da autora, um parecer tem quatro partes, nesta ordem.

1. **A direção.** Está certa ou não, e por quê. Quem fez o trabalho precisa ouvir isso antes do resto.
2. **O que segura o sim.** Lista curta. Cada item diz quem fecha e até quando.
3. **O que já pode andar.** O trabalho que não depende dos itens da parte 2.
4. **O que não foi lido nem testado.** Por nome, e não por porcentagem.

Correção de texto, gosto e sugestão vão para um rodapé, separados. Eles não seguram nada.

**Por que a quarta parte existe.** Quem lê um parecer quase nunca pergunta pelo que falta nele. Fischhoff, Slovic e Lichtenstein mostraram a pessoas listas de causas de um problema das quais ramos inteiros tinham sido retirados. Elas quase não notaram a ausência [@fischhoff1978]. Lemos o resumo, e o estudo tratava de causas de falha, e não de pareceres. O mecanismo vale para a ata do fórum: seis meses depois, ninguém se lembra de que oito caminhos ficaram de fora, porque a ata não os cita.

A leitura parcial também é o comum, e não o deslize de alguém. Nasif Imtiaz e Laurie Williams mediram quanto das mudanças em pacotes de código aberto muito usados tinha passado pela revisão de outra pessoa. Em 24.610 atualizações, 52,5% tinham sido revistas só em parte, e apenas 11% por inteiro [@imtiaz2023, p. 8 e 9 do manuscrito]. São pacotes, e não desenhos de arquitetura. Os autores avisam que a medida pode estar abaixo do real em uma das quatro coleções. A pergunta que ela deixa serve ao fórum: **de tudo o que aprovamos, quanto alguém leu?**

**A auditoria já tem palavras para isso.** A norma brasileira NBC TA 705 trata de quem não conseguiu obter evidência suficiente. Se o que ficou sem ver pode ser importante, mas é localizado, a opinião sai **com ressalva**. Se pode ser importante e atingir o conjunto, a pessoa **se abstém** de opinar [@nbcta705, itens 7 e 9]. A norma também proíbe pôr, no mesmo relatório, uma abstenção sobre o todo e uma opinião limpa sobre um pedaço da mesma coisa [@nbcta705, item 15]. A preocupação é a do nosso caso: o elogio ao pedaço seria lido como elogio ao todo. A comparação é nossa. Um parecer de arquitetura não é auditoria, e nele o sim por partes é permitido, desde que cada parte tenha nome.

**O preço.** Escrever assim leva mais tempo do que "aprovado com ressalvas". E expõe quem escreve: dizer "não li" custa um pouco de orgulho no dia.

**Quando não usar.** Em uma escolha pequena, que se desfaz em uma tarde, uma linha é suficiente. E, quando a direção está errada, não procure um elogio para abrir. Diga que está errada e mostre o fato.

::: exemplo O parecer de Noor, preenchido
**Pedido:** Troca Livre, versão 3, de 12 de agosto de 2027. **Resposta:** ainda não.

**A direção.** Certa. Identificar a compra pelo número do pedido evita guardar o documento da cliente.

**O que segura o sim.**
- O caminho da troca não diz quem paga o frete entre lojas. Fecha: Lia, até 20 de agosto.
- Falta o limite de dias para a troca pela internet. Fecha: jurídico, até 20 de agosto.
- A loja não sabe o que fazer se o sistema cair no meio. Fecha: Rui, até 23 de agosto.
- Oito caminhos não foram lidos. Fecha: Noor, até 25 de agosto; o acesso é liberado por Rui hoje.

**O que já pode andar.** O ensaio dos seis caminhos lidos, em duas lojas, sem cliente de verdade.

**O que não foi lido nem testado.** Presente sem nota; compra em duas lojas; pagamento dividido; produto com defeito; troca fora do prazo; compra de empresa; pedido feito por telefone; devolução do valor. Nenhum caminho foi testado.

**Rodapé.** Dois nomes de tela diferentes para a mesma coisa. Não segura nada.
:::

::: exemplo O parecer em branco, para copiar
**Pedido, versão e data:** ____ **Resposta:** sim, sim com condição, ainda não ou não.

**A direção** (certa ou errada, e o fato que mostra isso): ____

**O que segura o sim** (item, quem fecha, até quando): ____

**O que já pode andar:** ____

**O que não foi lido nem testado, por nome:** ____

**Rodapé** (texto, gosto, sugestão; não segura nada): ____
:::

**Em uma frase:** o sim vale para o que foi lido, e o parecer diz onde a leitura parou.

## Onze decisões pedem onze respostas, e não uma só
A Troca Livre chegou como um pacote. Um pacote convida a sala a dizer sim ou não para tudo, e o ponto mais polêmico passa a mandar nos outros dez. A prática da autora é dar **uma posição para cada decisão numerada**.

| Posição | O que quer dizer | Quantas, na Troca Livre |
|---|---|---|
| Aceita | Pode construir | 5 |
| Aceita com condição | Pode construir quando a condição for cumprida, por alguém e até um dia | 3 |
| É direção | Todos concordam com o rumo; volta quando o trabalho começar | 2 |
| É regra geral | Vale para outros projetos; quem decide é outra mesa | 1 |

As duas últimas linhas são as que mais mudam uma reunião. "Atender por aplicativo no futuro" era direção. Sem essa palavra, alguém teria começado a construir em setembro. E a decisão 9, "todo comprovante passa a ser digital", valia para a empresa inteira. Ela saiu do pedido de Rui e ganhou desenho e discussão próprios. **Um projeto local não muda uma regra de todos pela porta dos fundos.**

```svg alt="Quatro bandejas com blocos: cinco aceitas, três com condição, duas que são direção e uma que é regra geral" legenda="Cada bloco é uma decisão numerada. Só as duas primeiras bandejas autorizam alguém a construir: oito de onze."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Onze decisões, quatro bandejas</text><rect x="14" y="44" width="372" height="54" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(24 59)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="58" y="67" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">aceita</text><text x="58" y="87" font-size="15" fill="#e6edf3" text-anchor="start">pode construir</text><rect x="226" y="49" width="26" height="23" rx="5" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="239" y="66" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">1</text><rect x="256" y="49" width="26" height="23" rx="5" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="269" y="66" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">2</text><rect x="286" y="49" width="26" height="23" rx="5" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="299" y="66" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">4</text><rect x="316" y="49" width="26" height="23" rx="5" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="329" y="66" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">6</text><rect x="346" y="49" width="26" height="23" rx="5" fill="#0f1419" stroke="#34d399" stroke-width="2"/><text x="359" y="66" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">10</text><rect x="14" y="106" width="372" height="54" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><g transform="translate(24 121)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="58" y="129" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">com condição</text><text x="58" y="149" font-size="15" fill="#e6edf3" text-anchor="start">alguém confere, até um dia</text><rect x="286" y="111" width="26" height="23" rx="5" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="299" y="128" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">3</text><rect x="316" y="111" width="26" height="23" rx="5" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="329" y="128" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">5</text><rect x="346" y="111" width="26" height="23" rx="5" fill="#0f1419" stroke="#facc15" stroke-width="2"/><text x="359" y="128" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">8</text><rect x="14" y="168" width="372" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(24 183)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 19a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M19 7a2 2 0 1 0 0 -4a2 2 0 0 0 0 4" /><path d="M11 19h5.5a3.5 3.5 0 0 0 0 -7h-8a3.5 3.5 0 0 1 0 -7h4.5" /></g><text x="58" y="191" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">é direção</text><text x="58" y="211" font-size="15" fill="#e6edf3" text-anchor="start">volta quando começar</text><rect x="316" y="173" width="26" height="23" rx="5" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="329" y="190" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">7</text><rect x="346" y="173" width="26" height="23" rx="5" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="359" y="190" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">11</text><rect x="14" y="230" width="372" height="54" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(24 245)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 21l18 0" /><path d="M9 8l1 0" /><path d="M9 12l1 0" /><path d="M9 16l1 0" /><path d="M14 8l1 0" /><path d="M14 12l1 0" /><path d="M14 16l1 0" /><path d="M5 21v-16a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v16" /></g><text x="58" y="253" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">é regra geral</text><text x="58" y="273" font-size="15" fill="#e6edf3" text-anchor="start">vai para outra mesa</text><rect x="346" y="235" width="26" height="23" rx="5" fill="#0f1419" stroke="#c084fc" stroke-width="2"/><text x="359" y="252" font-size="15" fill="#c084fc" text-anchor="middle" font-weight="700">9</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M14 50V284"/></circle></svg>
```

As respostas a uma mudança de versão, que são parecidas, estão em [aula:versaodesign]. Lá a pergunta é se o acordo continua valendo. Aqui é o que, dentro do pacote, foi mesmo decidido.

**O preço.** Onze posições tomam mais tempo de quem escreve o parecer, e a sala precisa receber as decisões já numeradas. **Quando não usar:** se o pedido tem uma escolha só, a tabela vira enfeite.

## "Ainda não" é uma resposta quando traz o fato que a acorda
No mesmo mês, Davi levou outro pedido: um programa que monta sozinho a vitrine virtual de cada loja. O desenho era bom. A necessidade era incerta, porque as lojas pediam a troca por mensagem e alguém da equipe fazia à mão. Lia leu e disse: "O que temos dá conta. Mostre quando deixar de dar".

Davi podia insistir, e gastar a confiança da sala. Podia arquivar em silêncio, e em um ano alguém recomeçaria do zero. A terceira saída é a prática da autora: **em espera**, escrito na primeira linha do desenho, com quatro coisas.

- **A data e o motivo.** 26 de agosto de 2027; o trabalho à mão ainda dá conta.
- **O fato que o acorda.** Trinta pedidos em um mês, ou uma promoção que saia errada por atraso da vitrine.
- **O que se conta enquanto isso.** Cada pedido: qual loja, quanto demorou, o que deu errado.
- **Quem olha a conta, e quando.** Davi, na primeira terça do mês.

```svg alt="Estados de uma ideia: proposta, em espera, volta à mesa quando o fato acontece, ou arquivada quando a conta mostra que não faz falta" legenda="Siga o ponto: a ideia fica na caixa do meio enquanto alguém conta. O sino é o fato combinado. Sem contagem, só sobraria o caminho de baixo."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Como vive uma ideia em espera</text><rect x="14" y="60" width="116" height="52" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(22 74)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="50" y="91" font-size="15" fill="#e6edf3" text-anchor="start">proposta</text><rect x="214" y="60" width="172" height="76" rx="8" fill="#3a3214" stroke="#facc15" stroke-width="2"/><g transform="translate(224 70)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="254" y="88" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">em espera</text><text x="224" y="111" font-size="15" fill="#e6edf3" text-anchor="start">conta os pedidos</text><text x="224" y="129" font-size="15" fill="#a9b7c6" text-anchor="start">todo mês</text><path d="M130 86H204" fill="none" stroke="#a9b7c6" stroke-width="2.5"/><path d="M-9 -5L0 0L-9 5z" fill="#a9b7c6" transform="translate(213 86) rotate(0)"/><text x="170" y="76" font-size="15" fill="#a9b7c6" text-anchor="middle">ainda não</text><path d="M340 136V196" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M-9 -5L0 0L-9 5z" fill="#34d399" transform="translate(340 205) rotate(90)"/><g transform="translate(306 156)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="298" y="174" font-size="15" fill="#34d399" text-anchor="end">30 em um mês</text><rect x="224" y="206" width="162" height="46" rx="8" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="305" y="235" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">volta à mesa</text><path d="M224 136V152H72V196" fill="none" stroke="#a9b7c6" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M-9 -5L0 0L-9 5z" fill="#a9b7c6" transform="translate(72 205) rotate(90)"/><rect x="14" y="206" width="130" height="46" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><text x="79" y="235" font-size="15" fill="#a9b7c6" text-anchor="middle">arquivada</text><text x="14" y="274" font-size="15" fill="#a9b7c6" text-anchor="start">a conta diz: não faz falta</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M130 86H208"/></circle><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3s" repeatCount="indefinite" path="M340 136V200"/></circle></svg>
```

Em cinco meses chegaram 37 pedidos. O mês mais cheio teve 11, e quatro demoraram mais de um dia. O desenho continuou em espera. Uma parte dele, o calendário de promoções, foi usada pela equipe de campanhas. Davi escreveu na página: "Eu esperava ter razão, e por enquanto não tenho". A frase valeu mais para o pedido seguinte dele do que a aprovação teria valido.

| Fato que acorda alguém | Fato que ninguém vai notar |
|---|---|
| Trinta pedidos em um mês | "Se o volume crescer" |
| Uma promoção que sai errada | "Quando houver maturidade" |
| O fornecedor avisa o fim do suporte | "Mais para a frente" |

**O que a pesquisa diz a favor.** Henning Piezunka e Linus Dahlander estudaram 70.159 organizações que receberam ideias de 1.336.154 pessoas novas ali. A recusa podia **aumentar** a vontade de propor de novo, sobretudo quando vinha com explicação [@piezunka2019]. Lemos o resumo. Eram desconhecidos escrevendo pela internet, e não colegas em uma sala. A leitura possível é modesta: o silêncio e o "vamos ver" ensinam pouco, e o motivo escrito mantém a conversa.

**Quando não usar.** Se a resposta é não, diga não. O teste é uma pergunta: se o fato acontecer amanhã, o fórum aprova? Quando ninguém consegue dizer que sim, "em espera" é um não com medo. E um risco que machuca gente não espera contagem.

**O preço.** Alguém conta, todo mês, algo que talvez nunca sirva. Se ninguém aceitar contar, a espera já virou gaveta. O registro de ideias que ficaram de lado está em [aula:repositorio].

## Consenso é ausência de objeção sem resposta
"Decidimos por consenso" pode significar três regras diferentes: todas as pessoas preferem a opção; ninguém tem objeção grave; ninguém aguentou continuar discutindo. O grupo que define os padrões da internet, a IETF, escreveu um documento só para separar isso, a RFC 7282.

O texto propõe trocar a pergunta. Em vez de "todo mundo concorda com A?", que colhe preferências, quem preside pergunta quem **não consegue conviver** com A, e por quê. Uma objeção precisa ser examinada pelo mérito. Ela não precisa ser atendida: o grupo pode entender o problema e concluir que o custo vale a pena. É o **consenso aproximado** [@rfc7282]. Contar cabeças, avisa o texto, pode fazer sumir um ponto minoritário importante.

O documento nomeia dois falsos consensos. Na **capitulação**, a pessoa com uma objeção técnica real desiste por cansaço. Na **troca de favores**, duas pessoas retiram objeções uma à outra e saem com dois problemas em vez de um [@rfc7282]. Os dois aparecem na ata como unanimidade.

::: exemplo A objeção bem registrada
*Pedido 27, trocar o fornecedor de mensagens.* Objeção de Noor, operação: a nova opção não guarda as mensagens por mais de sete dias, e a investigação de fraude já precisou de trinta. Resposta: procede. Condição da aprovação: cópia diária em armazenamento próprio antes da troca, responsável Davi, até 30/04/2027. Noor concorda que a condição resolve. Caso fictício.
:::

## Quem monta a ordem pode escolher o resultado
Quando há três ou mais opções e o fórum vota duas a duas, a ordem deixa de ser detalhe. Três pessoas avaliam três desenhos para o cadastro:

| Pessoa | 1ª escolha | 2ª | 3ª |
|---|---|---|---|
| Lia | A | B | C |
| Davi | B | C | A |
| Noor | C | A | B |

A vence B por 2 a 1, com Lia e Noor. B vence C, com Lia e Davi. C vence A, com Davi e Noor. A maioria anda em círculo, embora cada pessoa seja perfeitamente coerente. É o **paradoxo de Condorcet** [@list2022].

```svg alt="Três opções em triângulo. A vence B, B vence C e C vence A, cada vez por dois votos a um" legenda="Siga as setas: elas voltam ao começo. Não existe a opção preferida do grupo, e quem monta a ordem da pauta escolhe onde o círculo para."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><path d="M224 72L292.4 157.0" stroke="#6aaeff" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#6aaeff" transform="translate(292.4 157.0) rotate(51)"/><path d="M286 200L127.0 200.0" stroke="#facc15" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#facc15" transform="translate(127.0 200.0) rotate(180)"/><path d="M102 164L170.4 79.0" stroke="#34d399" stroke-width="2.5" fill="none"/><path d="M0 -6L10 0L0 6z" fill="#34d399" transform="translate(170.4 79.0) rotate(-51)"/><circle cx="200" cy="46" r="30" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="200" y="53" font-size="22" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><circle cx="318" cy="190" r="30" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="318" y="197" font-size="22" fill="#e6edf3" text-anchor="middle" font-weight="700">B</text><circle cx="82" cy="190" r="30" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="82" y="197" font-size="22" fill="#e6edf3" text-anchor="middle" font-weight="700">C</text><text x="278" y="112" font-size="15" fill="#6aaeff" text-anchor="start">vence</text><text x="204" y="226" font-size="15" fill="#facc15" text-anchor="middle">vence</text><text x="122" y="112" font-size="15" fill="#34d399" text-anchor="end">vence</text><text x="200" y="140" font-size="15" fill="#a9b7c6" text-anchor="middle">sempre por 2 a 1</text></svg>
```

::: teorema No círculo, ganha quem entra por último
Sejam três opções em ciclo pela maioria. Se duas são votadas primeiro e a vencedora enfrenta a terceira, então a terceira opção sempre vence.
:::

::: demonstracao Em três passos
Chame de $X$ e $Y$ as duas opções da primeira votação e de $Z$ a terceira. Como há ciclo, uma das duas vence a outra; dê o nome $X$ à vencedora, de modo que $X$ vence $Y$. Em um ciclo de três, cada opção vence exatamente uma das outras e perde para exatamente uma. $X$ já venceu $Y$, logo perde para $Z$. A segunda votação é entre $X$ e $Z$, e $Z$ vence. Como a escolha de $Z$ foi livre, quem define a ordem pode fazer vencer qualquer uma das três. $\blacksquare$
:::

A prova é da aula, e o fenômeno é antigo. Ela não diz que ciclos são frequentes, e nem que toda votação é manipulada. Diz que, se um fórum vota três opções aos pares, quem preside tem um poder que a carta não menciona. Duas defesas custam pouco: publicar a ordem antes, com o motivo, e pedir que cada pessoa escreva a lista completa de preferências. Com as listas na mão, o ciclo aparece, e o grupo descobre que precisa de um critério a mais em vez de mais uma votação.

## O limite em dinheiro sai de uma conta que muda com a demora
De onde veio o número 50 mil da Tamborim? Quase sempre, do costume. Dá para estimar um valor e, principalmente, ver o que o move.

Levar um pedido ao fórum custa espera e horas de reunião. Em troca, evita parte dos erros. Seja $S$ o tamanho da decisão em reais, $C$ o custo da semana de espera, $w$ as semanas, $H$ o custo da reunião e $g$ a fração do valor que o fórum salva por errar menos. O fórum compensa quando

$$ g\,S > C\,w + H \quad\Longrightarrow\quad S^{*} = \frac{C\,w + H}{g} $$

Use a maioria de 3 em 5 da parte "Veja acontecer": as boas passam de 80% para 94,2% de aprovação, e as ruins caem de 30% para 16,3%. Suponha que aprovar uma ruim perde o valor inteiro, que recusar uma boa perde metade, que 60% das propostas são boas, que a semana de espera custa 1.500 reais e a reunião, 600.

Comece por $g$. Das propostas ruins, 40% do total, o fórum evita $30\% - 16{,}3\% = 13{,}7\%$, e cada uma perderia o valor inteiro: $0{,}4 \cdot 0{,}137 = 0{,}055$. Das boas, 60% do total, ele salva $94{,}2\% - 80\% = 14{,}2\%$, e cada uma perderia metade: $0{,}6 \cdot 0{,}142 \cdot 0{,}5 = 0{,}043$. Somando, $g$ fica perto de 0,097. As contas abaixo usam os valores sem arredondar.

| Fórum | Custo de consultar | Fração salva | Corte |
|---|---|---|---|
| Quinzenal | $2 \cdot 1{.}500 + 600 = 3{.}600$ reais | 0,0974 | 36.964 reais |
| Resposta em 1 semana | $1{.}500 + 600 = 2{.}100$ reais | 0,0974 | 21.562 reais |
| Quinzenal, e metade das vezes o grupo copia a primeira voz | 3.600 reais | 0,0487 | 73.928 reais |

A primeira linha diz que, com esses números, só vale levar ao fórum quinzenal o que passa de 37 mil reais. A segunda traz a parte menos esperada: **quanto mais rápido o fórum, mais baixo pode ser o limite**, porque a consulta custa menos. O fórum lento deveria receber menos coisas, e na prática costuma receber mais. A terceira mostra o preço de um grupo que copia a primeira voz: o corte dobra.

Leia a fórmula como uma régua para comparar regras. Os valores de $g$ e de $C$ são estimativas frágeis, a conta ignora o dano em outras áreas e trata como igual uma decisão que se desfaz em um dia e outra que dura cinco anos. O alcance e a reversibilidade continuam vindo antes do dinheiro.

## Quem recebe um não aceita melhor a decisão quando pôde falar
A carta tem campos para resultado, responsável e data. Falta explicar por que "recusado com alternativa" vale mais do que "recusado". A pesquisa sobre **justiça nas organizações** separa a justiça do resultado, chamada distributiva, da justiça do processo, chamada procedimental. Nos estudos pioneiros sobre disputas, as pessoas aceitavam abrir mão de decidir desde que mantivessem controle sobre a apresentação do próprio caso, com tempo para isso. É o **efeito da voz**, um dos resultados mais repetidos da área [@colquitt2001, p. 426].

Colquitt e colegas reuniram 183 estudos. A justiça do processo teve correlação de 0,40 com a satisfação com o resultado, 0,48 com o compromisso com a organização e 0,56 com a avaliação de quem decidiu. A justiça do resultado se ligou mais à satisfação com o próprio resultado: 0,52 [@colquitt2001, p. 434]. Em outras palavras, quem perde continua insatisfeito com o que perdeu, e ainda assim pode confiar em quem decidiu.

São correlações entre percepções, quase sempre medidas por questionário. Elas não provam que ouvir faz obedecer. Há também um risco ético: fingir que se ouve para que o "não" doa menos. A voz só é honesta quando podia mudar a decisão. Por isso a carta pede que a ata registre a objeção e a resposta, e não apenas que "todas as pessoas foram ouvidas".

## A alternativa sem voto: quem decide é quem pediu, depois de consultar
Existe uma proposta mais radical do que baixar a alçada. No **processo de aconselhamento**, descrito por Andrew Harmel-Law em 2021, qualquer pessoa pode tomar uma decisão de arquitetura, com uma condição: antes, precisa consultar quem será afetado de modo relevante e quem entende do assunto. O conselho não obriga, e precisa ser registrado, inclusive o que foi recusado e por quê. O fórum continua existindo, semanal e aberto, só que nele ninguém vota: as pessoas aconselham e lembram quem mais deveria ser ouvido [@harmellaw2021].

Lido com os modelos desta aula, o desenho faz três apostas. Entrega a autoridade formal a quem já tinha a real. Troca a votação, que exige independência, pela busca de informação exclusiva, que é onde os grupos falham. E mantém a voz de quem é afetado sem lhe dar poder de veto.

O próprio autor lista como isso falha. O caso mais traiçoeiro é o do sucesso aparente, em que um grupo pequeno e de sempre decide e aconselha, enquanto o resto assiste. Outro é a decisão que nunca passou por conselho nem por registro [@harmellaw2021]. O texto é relato de experiência profissional: ele afirma ter visto decisões melhores e mais rápidas, e não apresenta medida nem grupo de comparação. A Tamborim poderia usar aconselhamento para tudo o que é reversível e manter decisão do fórum para contrato longo e exceção. As duas formas cabem na mesma carta, desde que ela diga qual vale para quê.

# quebre
## Quatro doenças de fórum, com o sinal de cada uma
| Doença | O que se vê | O que está por baixo | Primeiro teste |
|---|---|---|---|
| Gargalo | Espera longa, times que contornam | Alçada baixa demais ou calendário espaçado | Quantos pedidos atingiam uma área só? |
| Carimbo | Quase tudo aprovado sem mudança | Falta de leitura, ou discussão que já aconteceu antes | Peça a uma pessoa que explique o pedido sem olhar a página |
| Cartório de exceções | Dispensas que nunca vencem | Aprovar é mais barato do que rever | Idade da exceção mais antiga |
| Fórum distante | Decisões corretas que ninguém consegue cumprir | Quem decide não convive com o resultado | Quem da reunião vai operar isto? |

A tabela é uma organização da aula. Os casos a seguir mostram as doenças em lugares com registro público.

## Três mil exceções, e um terço sem revisão em dez anos
Em fevereiro de 2003, o ônibus espacial Columbia se desintegrou na reentrada, e morreram as sete pessoas a bordo. A comissão que investigou o acidente dedicou um capítulo às causas organizacionais. Boa parte dele fala de governança técnica em termos que qualquer fórum reconhece.

A NASA mantinha uma lista de itens críticos. Dos 4.222 componentes na categoria mais grave, cuja falha poderia custar a nave e a tripulação, 3.233 voavam com **dispensa**, uma autorização para seguir apesar de não cumprir o requisito. Mais de 36% dessas dispensas não eram revistas havia dez anos [@caib2003, p. 189]. Um relatório de 1988, citado pela comissão, já chamava o processo de subjetivo, com poucos critérios formais e consistentes para aprovar ou recusar [@caib2003, p. 188].

Cada dispensa, no dia em que foi dada, pode ter sido razoável. O conjunto não era visto por ninguém. É o que acontece com exceções de arquitetura sem data: elas deixam de ser exceção e viram o padrão verdadeiro, que ninguém escreveu.

A comissão apontou a causa estrutural. O mesmo programa respondia por prazo, custo, segurança, requisitos técnicos e dispensas desses requisitos [@caib2003, p. 192]. A área de segurança, sem capacidade própria de análise, ficava entre carimbar as análises da engenharia ou tentar vencer uma reunião em que o outro lado quase sempre tinha mais informação [@caib2003, p. 187]. É a autoridade real de Aghion e Tirole, descrita por quem investigou um desastre. A recomendação foi criar uma autoridade técnica independente, a única com poder de conceder dispensas [@caib2003, p. 193].

::: limite O que não se pode concluir do Columbia
O caso mostra que exceções sem revisão coexistiram com um acidente grave, e a comissão as descreveu como sintoma de um processo fraco. Ele não prova que as dispensas causaram a perda da nave, cuja causa física foi o impacto de um pedaço de espuma isolante na asa. Também não prova que toda organização precise de um órgão central. Quase nenhum sistema de informação tem a combinação de perigo, custo e impossibilidade de testar antes que justifica aquele desenho.
:::

## O estudo brasileiro que achou efeito, e a repetição que não era independente
O que se sabe de medida sobre comitês de tecnologia? No Brasil, dois trabalhos respondem com o mesmo desenho.

Gelson Heindrickson e Carlos Denner Santos Jr. ouviram 189 pessoas de 57 organizações federais e mediram a percepção sobre a atuação do comitê de TI, dos gestores da solução e do processo de portfólio. O efeito **direto** do comitê sobre a efetividade da governança foi pequeno, 0,07, e não significativo. O efeito que passa pelo processo de portfólio foi 0,08, e o total, 0,15 [@heindrickson2014, p. 312]. A leitura dos autores: melhorar o comitê só rende quando existe um processo que transforma a decisão em investimento.

Dois anos depois, a dissertação de Leonel Santos, na UnB, chegou a um retrato parecido com 137 servidores. Efeito direto do comitê sobre a efetividade: −0,03, com valor-p de 0,98. Do comitê para o portfólio: 0,26. Do portfólio para a efetividade: 0,39. O caminho indireto dá $0{,}256 \times 0{,}393 \approx 0{,}10$ [@santos2016, p. 48-49].

Parece uma confirmação, e em parte é. Só que o orientador da dissertação é coautor do primeiro artigo, o questionário mede percepção nos dois casos, e tudo foi perguntado às mesmas pessoas no mesmo momento. Quem gosta da governança tende a dar nota alta ao comitê, ao portfólio e ao resultado, e isso sozinho cria correlação. Heindrickson e Santos Jr. escrevem que os resultados não devem ser lidos como causa [@heindrickson2014, p. 316]. A amostra concentrou muita gente de um único órgão, o Tribunal de Contas da União; eles refizeram a análise sem esse grupo e obtiveram resultados semelhantes [@heindrickson2014, p. 313].

O que sobra é uma hipótese boa e barata de testar na sua empresa: **o fórum vale pelo que acontece depois dele**. Se a decisão não altera prioridade, orçamento ou código, a qualidade da reunião não aparece em lugar nenhum. O registro vivo das decisões é o assunto de [aula:archops].

## O número mais citado contra comitês fala de outra coisa
O resultado do relatório DORA de 2019 aparece em muitas apresentações como "comitês de arquitetura pioram a entrega". O relatório não diz isso. Ele mede processos de **aprovação de mudanças** em software pronto para ir ao ar [@dora2019, p. 48-52].

| Pergunta de método | Resposta do próprio relatório |
|---|---|
| Quem respondeu? | Quase 1.000 pessoas, recrutadas por listas, redes e indicação, em bola de neve |
| A amostra representa o setor? | Provavelmente só organizações já familiarizadas com DevOps, dizem os autores |
| É causal? | Desenho transversal: tudo foi medido no mesmo momento |
| Como se mediu? | Escalas de concordância respondidas pela própria pessoa |
| Quão firme é a relação? | A relação entre aprovação e desempenho de entrega está entre as de $p < 0{,}05$; a maioria das outras tem $p < 0{,}001$ |

As respostas estão nas páginas 7, 77 e 78 do relatório [@dora2019]. Há ainda a direção inversa. Empresas que sofrem com falhas criam comitês, e então o comitê seria consequência do mau desempenho. Os dados não separam as duas histórias.

Os autores também não pedem o fim do comitê. Escrevem que ele continua útil para coordenar times, ajudar a melhorar o processo e pesar escolhas de negócio que pedem decisão em nível mais alto [@dora2019, p. 51]. É quase a definição de um bom fórum de arquitetura.

## Quase metade do tempo para um centésimo do resultado
O governo britânico tem o caso mais bem medido que encontramos de um limite em dinheiro. A partir de 2010, os ministérios passaram a pedir autorização central para gastar com tecnologia, e a análise ficou com o serviço digital do governo, o GDS. Gastos digitais acima de 100 mil libras entravam no controle. O serviço informou ter evitado 1,3 bilhão de libras em cinco anos [@nao2017, p. 10].

O tribunal de contas do país, o National Audit Office, abriu a conta. Os pedidos de até 1 milhão de libras consumiam 47% do tempo da equipe que analisava e respondiam por 1% da economia declarada em 2015-16. Em uma avaliação anterior, menos da metade das economias, 41%, parecia sustentável no longo prazo. E 40% dos programas que chegavam na etapa do plano completo nunca tinham sido vistos antes pelo GDS: o pedido vinha quando a decisão já estava tomada [@nao2017, p. 36].

Os três números contam as três doenças de uma vez. O limite baixo criou o **gargalo**. O pedido tardio fez da análise um **carimbo**, ou uma briga. E a economia declarada mediu o que o fórum queria mostrar, e não o que durou.

Há também o outro lado, que o mesmo relatório registra. Os controles ajudaram a tornar o gasto mais visível e a dar mais flexibilidade a contratos longos com poucos fornecedores. A saída testada em 2017 foi mudar a unidade de análise: olhar o plano de 18 meses de cada ministério, em vez de cada compra, e usar mais a revisão entre os próprios ministérios [@nao2017, p. 36]. Repare que a proposta não foi acabar com o fórum. Foi fazê-lo olhar menos coisas, mais cedo.

::: limite O que o número de 1% não prova
Ele mede economia declarada, e um controle também serve para evitar risco, o que não aparece em libras. Parte do valor pode estar no pedido que ninguém fez porque sabia que seria recusado. O auditor não teve como medir isso. Mesmo assim, a conta que ele fez está ao alcance de qualquer fórum: minutos gastos e efeito obtido, por faixa de tamanho.
:::

## A medicina avaliou o próprio fórum, e o resultado foi modesto
Hospitais têm um primo do fórum de arquitetura. No **comitê de tumores**, especialistas de várias áreas discutem casos de câncer e recomendam o tratamento. A prática é tão aceita que a acreditação de programas de câncer nos Estados Unidos a exige. Nancy Keating e colegas perguntaram o que quase ninguém pergunta: o paciente fica melhor onde existe um?

Eles ouviram 138 centros médicos do sistema de veteranos de guerra e cruzaram a existência do comitê com 27 medidas de cuidado, uso e sobrevivência. Três em cada quatro centros tinham pelo menos um. A presença do comitê se associou a sete das 27 medidas, algumas na direção contrária da esperada. Depois da correção estatística para tantas comparações, sobrou **uma** [@keating2012].

A leitura dos autores é cuidadosa: pode não haver efeito, ou o efeito pode depender de como o comitê funciona e de quem participa. O estudo mediu a existência, e não a qualidade; e os centros com comitê podem diferir dos outros em coisas que ninguém registrou. Para nós, a lição é de humildade. Se um fórum com décadas de tradição, em uma área acostumada a medir, mostra tão pouco pela simples existência, a frase "temos um fórum de arquitetura" não descreve um resultado. O que se faz nele é que precisa de prova.

## O pedido começa a ser decidido no corredor
Paul Milgrom e John Roberts, economistas, estudaram um custo que nenhuma ata registra. Onde existe uma autoridade que pode decidir a favor de alguém, as pessoas gastam tempo e engenho tentando influenciá-la. São os **custos de influência**. Eles aparecem de três formas: o esforço de convencer; as decisões piores, tomadas com informação escondida ou distorcida; e as regras rígidas que a organização cria para se proteger, que seriam desnecessárias se ninguém tentasse influenciar [@milgrom1990, p. 80-83].

Isso muda a leitura de várias cenas. O slide com uma opção boa e duas ridículas é influência. A conversa com a presidente do fórum na véspera pode ser consulta ou influência, e quem está de fora não sabe qual foi. A saída "vamos exigir um formulário de doze páginas" é o terceiro custo: a defesa que cobra de todos o abuso de alguns.

Os autores observam que limitar a comunicação com quem decide reduz a influência, e que o preço é perder informação útil [@milgrom1990, p. 82-83]. Não há ponto sem custo. O que a carta da Tamborim tenta é barato: a consulta prévia é permitida e **registrada na página do pedido**, com nome e data. Conversar antes deixa de ser suspeito, e deixa de ser secreto.

No Brasil, Yves Netto acompanhou por quatro meses as reuniões de um comitê estratégico de tecnologia em uma organização pública do Rio Grande do Sul. A conclusão dele é que o poder das áreas dentro da organização pode moderar a relação entre o que a política de TI estabelece e o alinhamento que o comitê consegue produzir [@netto2017]. Do trabalho lemos o resumo. É um caso só, e o autor propõe hipóteses a testar. Ele ajuda a lembrar que a carta distribui votos, enquanto o orçamento, a informação e a urgência distribuem outra coisa.

## Quatro maneiras de estragar um bom parecer
**O elogio de abertura que ninguém acredita.** "Parabéns pelo excelente trabalho, porém" avisa que a parte importante vem depois. A direção precisa ser um fato: o que está certo, e qual problema aquilo resolve.

**A lista que cresce a cada rodada.** Quatro pontos em agosto, sete em setembro, doze em outubro. Quem recebe conclui que o fórum procura motivos. Na prática da autora, a segunda rodada confere os pontos da primeira e olha o que mudou. Um ponto novo sobre algo que não mudou exige que o fórum admita: "isto já estava aí, e nós não vimos".

**O "não li" que vira escudo.** Quem declara, em todos os pareceres, que leu metade está dizendo outra coisa: a alçada, o prazo ou o tamanho dos pedidos está errado. Se a mesma frase aparece três vezes seguidas, leve o assunto à carta.

**O "ainda não" usado contra quem tem menos poder.** Compare os pedidos em espera com os aprovados. Se os que esperam são sempre das mesmas equipes, o fato que acorda deixou de ser critério.

## Descentralizar também tem conta a pagar
O caso mais citado a favor da descentralização é o de uma empresa financeira que adotou o modelo de times do Spotify. Salameh e Bass encontraram uma pessoa arquiteta atendendo todos os times. Ela mesma contou que o excesso de responsabilidades atrasava as decisões. A mudança distribuiu o papel entre líderes técnicos e criou um pequeno grupo virtual para os casos que cruzavam times. As pessoas relataram mais autonomia e mais troca de conhecimento [@salameh2020].

O estudo é honesto sobre o próprio tamanho: um time, dois grupos técnicos, nove semanas de observação e seis entrevistas, com quem pesquisava participando da mudança. Ele também registra o custo. As prioridades passaram a ser definidas antes de alguém olhar o efeito na arquitetura, porque a triagem dos pedidos não fazia parte do novo processo [@salameh2020]. A descentralização resolveu a fila e abriu um ponto cego.

Repare no que os dois casos têm em comum. No Columbia faltava alguém com poder independente. Na empresa financeira sobrava dependência de uma pessoa. "Centralizar ou descentralizar" é uma pergunta incompleta; falta dizer **qual decisão**, com **que dano possível** e com **que chance de voltar atrás**.

## Quem perde com um fórum
Fóruns distribuem poder, e isso raramente aparece na carta.

**Quem fala menos.** Em grupos pequenos, membros com mais status influenciam mais, e a participação é desigual, relata a revisão de Oliver e colegas [@oliver2018, p. 8]. No estudo de Dasanayake e colegas, há quem compareça às reuniões de arquitetura e nunca dê opinião, e há quem tente impor o seu jeito [@dasanayake2017]. Uma pauta que só aceita voz ao vivo favorece quem improvisa bem no idioma da reunião. Parecer por escrito, com tempo, é um ajuste que ajuda o grupo inteiro.

**Quem trabalha sem o título.** Em pesquisa com 54 profissionais, publicada em 2026, 38 dos times não tinham uma pessoa arquiteta formal, e 21 respondentes disseram que uma arquiteta ou um arquiteto participava das decisões com frequência, embora só 16 tivessem alguém com o cargo [@borowa2026]. Existem arquitetas informais. Um fórum que só convida cargos deixa de fora quem conhece o sistema, e às vezes usa o trabalho dessa pessoa sem dizer o nome.

**Quem recebe o veredito de longe.** Reiter perguntou a três grupos se recomendariam o trabalho de arquitetura corporativa. O índice, que vai de −100 a 100, foi 100 entre gestores, 91 entre as próprias arquitetas e arquitetos corporativos e −29 entre os times [@reiter2019, p. 141]. São 21 pessoas ao todo, em quatro empresas, então o número exato vale pouco. A direção vale uma pergunta: se você avalia o seu fórum perguntando a quem senta nele, já sabe a resposta.

**Quem gasta horas em papel.** Um grupo de pesquisa australiano pediu autorização para o mesmo estudo, com amostras já arquivadas, a comitês de ética e escritórios de pesquisa de vários hospitais. O número de documentos exigidos variou de 5 a 22, e a resposta demorou de 9 a 136 dias [@desmit2016]. O risco para as pessoas estudadas era o mesmo. O que variava era o comitê. Quando dois fóruns da mesma empresa pedem formulários diferentes, a diferença está medindo a empresa, e não o pedido.

# agora
## Na segunda-feira: o fórum visto por dez pedidos
Antes de escrever uma carta nova, olhe os últimos dez pedidos do fórum que você tem. Uma pessoa faz isto em uma tarde.

1. Para cada pedido, anote quantas áreas ele atingia, quando entrou, quando saiu e com que resultado.
2. Marque os que tinham responsável e data de revisão. Divida pelo total. É a **taxa de decisões cumpríveis**.
3. Marque os que atingiam uma área só. São candidatos a sair da pauta.
4. Separe a espera em duas partes: antes da primeira resposta e depois dela. A primeira é triagem; a segunda, decisão.
5. Liste as exceções concedidas e a data de validade de cada uma. A que não tem data entra na próxima pauta.
6. Pergunte a duas pessoas que tiveram pedidos recusados o que elas fizeram depois.

O passo 6 costuma ser o mais revelador. Se a resposta for "fizemos assim mesmo", a autoridade do fórum é formal e só.

### Um encontro de 75 minutos
Este roteiro vem da prática da autora, adaptado à Tamborim. É experiência, sem estudo que compare durações. Ela envia a pauta uma semana antes. A Tamborim promete decidir em 5 dias úteis, então envia dois dias úteis antes. Ninguém deveria ler um pedido pela primeira vez na sala.

| Minutos | O que acontece | Com o que se sai |
|---|---|---|
| 10 | O que foi decidido da última vez, e o que aconteceu depois | Decisões que não andaram, com nome |
| 40 | Dois pedidos, 20 minutos cada: 5 de fatos, 10 de opções e objeções, 5 para escrever a decisão | Resultado, responsável e data |
| 15 | Riscos, exceções perto de vencer e custo do que já foi aprovado | O que rever, e quem revê |
| 10 | Leitura em voz alta: aprovado, parado e por quê, próximo | A ata, enviada em 24 horas |

Se os 20 minutos acabam sem acordo, vale a regra da carta: quem preside decide e escreve por quê, salvo em contrato acima de um ano, que pede 5 votos de 6. Se falta um fato, o item sai com o critério de desempate e uma data. O primeiro bloco é o mais fácil de cortar, e é o único que mostra se o fórum muda alguma coisa.

::: exemplo O item de Lia, por dentro
**Minuto 0.** Lia costuma conduzir. O pedido do meio de pagamento é dela, então ela passa a condução a Noor: "neste, eu sou parte".

**Minuto 5.** Noor encerra os fatos e começa por quem sente o efeito: "quem não consegue conviver com a opção 2?". O atendimento já tinha escrito a resposta: não enxergaria um estorno.

**Minuto 14.** Lia tenta voltar à opção 1. "Há fato novo?", pergunta Noor. Não há.

**Minuto 15.** Noor dita, e Davi escreve: aprovado, com uma tela de estorno para o atendimento antes da virada. Responsável: Lia. Revisão: 1º de junho de 2027. O atendimento confirma em voz alta que a condição resolve.
:::

### Quem convidar, e quem conduz
As seis cadeiras são fixas. O resto muda com a pauta, e o convite diz que pergunta a pessoa vem responder. Quem é convidada fica para o item dela e sai depois.

| Se a pauta traz | Convide | Para responder |
|---|---|---|
| Dado pessoal ou contrato | Jurídico | A lei permite? Com que condição? |
| Mudança que o cliente vai notar | Produto | O que se perde esperando um mês? |
| Custo que cresce com o uso | Finanças | Quem paga quando dobrar? |
| Exceção para renovar | Quem convive com ela | O que mudou desde a última vez? |

Quem conduz não defende a própria proposta. A pesquisa ajuda a dizer por quê, e põe um freio na regra. Randall Peterson separou duas coisas que cabem na palavra "conduzir": defender a solução preferida e cuidar do caminho até a decisão. Cuidar do caminho previu bem a qualidade do processo e do resultado. Defender a solução se ligou a bem menos resultados, e de modo menos coerente. O autor acha que se exagera o mal que isso pode fazer [@peterson1997]. Lemos o resumo. A regra da Tamborim se apoia, então, mais em um conflito do que em um dano medido. Quem conduz controla o tempo e a ordem, e a parte "Linha a linha" mostrou que a ordem pode escolher o resultado.

### Quando quem criou o fórum pede uma exceção
Ata do fórum da Tamborim, 9 de junho, item incluído na hora. O texto é fictício.

*Pedido:* contrato de três anos com um assistente de atendimento por IA. *Quem traz:* Estela, diretora de tecnologia. *Página do pedido:* não há. *Observação:* anunciado ontem em um evento do fornecedor.

Foi Estela quem criou o fórum. Ela defendeu a carta quando ninguém queria mais uma reunião, e cedeu a própria sala. Agora está em pé, com pressa: "Gente, só desta vez. O desconto vence na sexta. Vocês sabem que eu não peço".

É verdade, ela nunca pediu. As seis cadeiras olham para Lia, que preside. Pela carta, contrato acima de um ano pede a página, os pareceres e cinco votos de seis. Pela carta também, quem discorda do fórum recorre à diretoria de tecnologia. **O recurso contra Estela é Estela.** Ninguém tinha notado esse buraco, porque ninguém imaginou essa cena.

**Por que o sim está na ponta da língua.** Dominic Abrams, Georgina Randsley de Moura e Giovanni Travaglino chamaram de **crédito de transgressão** um padrão visto em cinco experimentos com 623 pessoas: o grupo perdoa mais uma falta grave da própria liderança do que a mesma falta de outro membro ou da liderança rival. O crédito só aparece quando a pessoa parece agir pelo interesse do grupo [@abrams2013]. Um estudo seguinte achou um limite: ele some quando a falta traz conotação racista [@abrams2014]. São times esportivos, grupos de laboratório e estudantes, e lemos o primeiro só no resumo.

Estela se encaixa no caso perdoável. Não ganha nada com o contrato, e acredita que ele alivia o atendimento. É por isso que a sala quer ajudar. E é por isso que o precedente pesa mais: a próxima pessoa vai lembrar que a regra cedeu, e não que o motivo era bom.

**O que Lia poderia fazer às 10h12.** Votar já agrada, e troca cinco pareceres por uma impressão. Recusar por falta de página é correto, e a transforma em porteira diante de quem sustenta o fórum. Fingir que não era assunto do fórum seria a pior: a carta passaria a valer só para quem tem menos cargo.

Lia passou a condução a Noor e falou como quem preside a regra:

"Estela, este é o tipo de pedido para o qual você nos pediu esta sala. Consigo o prazo mais curto que a carta permite. Se a página chegar hoje até as 17h, jurídico, dados e atendimento respondem até quinta ao meio-dia, e votamos às 14h. Isso cabe antes de sexta. O que não consigo é votar sem ler. E proponho uma linha nova: quando o pedido for da diretoria de tecnologia, o recurso vai para a de finanças."

Estela não gostou da segunda parte. Pensou, e disse que a linha era justa.

Na quinta, o parecer do atendimento trouxe algo que o evento não mostrou: o assistente não sabia passar uma conversa para uma pessoa. O fórum aprovou por cinco a um, por **um** ano, com essa passagem como condição.

**O preço.** O desconto era para três anos, e metade dele se perdeu. Estela teve de corrigir em público o anúncio. O voto contrário foi de Davi, que achou o prazo de dois dias curto demais para dado de cliente, e tinha razão em parte. E Lia passou duas semanas sem saber se ainda contava com o apoio da pessoa que mais a protegia.

::: exercicio O pedido que vem de cima
Quem patrocina o seu fórum pede, em plena reunião, para pular uma regra. Escreva o que você diz ali, em até cinco frases. Depois escreva a linha que acrescentaria à carta para que a cena não dependa da coragem de quem preside.
:::
::: solucao
Na hora: "Entendo a urgência e quero que isso ande. A regra que você está pedindo para pular é a que ouve quem vai operar. O prazo mais curto que temos é de 48 horas, e começo hoje. Se em 48 horas não der, você pode decidir fora do fórum, com o seu nome, e nós registramos que não avaliamos. Qual dos dois você prefere?". Na carta: "Pedido urgente: resposta em dois dias úteis, com os mesmos pareceres. Vale para qualquer cargo. Quem trouxe o pedido não julga o recurso dele".

**Correção, de 0 a 5.** Trata a urgência como real (1). Diz para que a regra existe, e não só que ela existe (1). Oferece um caminho rápido que mantém a proteção (1). Se houver decisão por fora, ela fica com nome e registro (1). A linha da carta vale igual para todos e resolve o recurso (1).
:::

**Um degrau acima.** Quem é principal escreve o caminho urgente em um mês calmo, e testa a carta com a pergunta "e se for a pessoa que nos criou?". Uma diretora presta atenção no próprio "só desta vez". Estela tinha montado o fórum para as decisões dos outros, e a escolha que a levou ao palco foi tomada em um jantar, sem que ela a chamasse de decisão. O apoio que mais ajuda um fórum é ser vista perdendo uma votação nele.

### O que nunca chega à sala
A carta diz o que entra. Para dizer o que fica fora, o curso usa os cinco níveis de decisão, **modelo original de Sophie Pyxis**, autora do curso, publicado no projeto [adr_hub](https://github.com/sophie-pyxis/adr_hub). O alcance dá o nível, e um desfazer caro o sobe um degrau. A tabela inteira está em [aula:adr]. Vista da porta da sala, ela fica assim:

| Nível | Exemplo na Tamborim | O que o fórum faz |
|---|---|---|
| 1 operacional | A cor do botão; a fila de avisos | Nada: o time decide e registra |
| 2 componente | O formato da mensagem entre o carrinho e a vitrine da loja virtual | Nada: decide a liderança técnica do sistema |
| 3 plataforma | O cadastro único, usado por cinco áreas | Decide |
| 4 estratégico | Trocar o sistema de caixa de todas as lojas | Prepara as opções; assina com a gerência do negócio |
| 5 princípio | Por quanto tempo guardar dados de clientes | Prepara; assina com o negócio e o jurídico |

Rui levou o formato da mensagem à triagem, por cautela. "Quem mais muda junto?", perguntou Noor. Só o sistema dele. O item saiu em um minuto, e a liderança técnica decidiu naquela tarde. Subir por cautela parece prudência, e gasta os 20 minutos que faltariam ao cadastro. O caminho contrário também existe. No dia em que a contabilidade passar a ler aquela mensagem, a mesma escolha vira nível 3 e entra.

Anote o nível de cada pedido na triagem. Se os de nível 1 e 2 aparecem toda semana, ou a regra não foi entendida, ou os times têm medo de decidir. São problemas diferentes. Pergunte antes de reescrever a carta.

**Quando não ter um fórum.** Com um ou dois times que se falam todo dia, uma conversa registrada decide melhor. Se ninguém puder fazer valer as decisões, comece por conseguir esse apoio; um fórum sem ele vira teatro. Se quase todos os pedidos repetem a mesma pergunta, escreva a regra e teste-a de forma automática, como em [aula:fitness]. E se o assunto é ouvir opiniões, uma consulta por escrito resolve: veja [aula:assincrono].

### A mesma quinta-feira, vista de três cadeiras
Oito caminhos sem leitura, um anúncio marcado e uma pessoa que trabalhou bem. Cada cargo tem uma parte, e o estrago costuma vir de quem faz a parte da outra.

| | O que faz | O que pergunta | O que não faz pela outra |
|---|---|---|---|
| **Principal** (Noor) | Lê, diz onde parou, dá uma posição a cada decisão, assina o parecer | "O que eu não vi e poderia mudar a resposta?" | Não negocia a data do anúncio nem promete as horas da equipe de Rui |
| **Gerente** (Ondina, que lidera a equipe de Rui) | Libera o acesso no mesmo dia, abre dois dias na agenda de Rui, conversa com ele a sós antes da reunião | "O que precisa sair da fila para isto caber?" | Não reescreve o parecer nem pede que a lista encolha |
| **Diretora** (Estela) | Decide se anuncia, com quais palavras e com o próprio nome no risco | "O que ninguém leu?" | Não transforma o "ainda não" em "sim com ressalvas" no corredor |

```svg alt="Três faixas. A principal assina o parecer, a gerente assina a agenda e a diretora assina o anúncio" legenda="Leia a frase de cada faixa em voz alta. Se uma pessoa disser a frase da faixa vizinha, uma das três assinaturas sumiu."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">Três cadeiras, três assinaturas</text><text x="200" y="50" font-size="15" fill="#a9b7c6" text-anchor="middle">a mesma quinta-feira</text><rect x="14" y="64" width="372" height="60" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(26 78) scale(1.33)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 20l10 0" /><path d="M6 6l6 -1l6 1" /><path d="M12 3l0 17" /><path d="M9 12l-3 -6l-3 6a3 3 0 0 0 6 0" /><path d="M21 12l-3 -6l-3 6a3 3 0 0 0 6 0" /></g><text x="72" y="89" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">Principal</text><text x="376" y="89" font-size="15" fill="#e6edf3" text-anchor="end">assina o parecer</text><text x="72" y="111" font-size="15" fill="#a9b7c6" text-anchor="start">ainda não; li 6 de 14</text><rect x="14" y="134" width="372" height="60" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(26 148) scale(1.33)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2v-12" /><path d="M16 3v4" /><path d="M8 3v4" /><path d="M4 11h16" /></g><text x="72" y="159" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Gerente</text><text x="376" y="159" font-size="15" fill="#e6edf3" text-anchor="end">assina a agenda</text><text x="72" y="181" font-size="15" fill="#a9b7c6" text-anchor="start">dois dias livres, acesso hoje</text><rect x="14" y="204" width="372" height="60" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(26 218) scale(1.33)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="72" y="229" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">Diretora</text><text x="376" y="229" font-size="15" fill="#e6edf3" text-anchor="end">assina o anúncio</text><text x="72" y="251" font-size="15" fill="#a9b7c6" text-anchor="start">anuncio, ou espero, em meu nome</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M20 64V264"/></circle></svg>
```

Repare na linha da diretora. Ela pode anunciar mesmo com o "ainda não". Nesse caso, a decisão é dela, e fica escrita: "anunciado sem a leitura de oito caminhos". O que não pode é o anúncio sair com a assinatura de Noor. Quando a principal cede a data e a diretora cede o texto, ninguém sabe mais quem decidiu.

A parte de Ondina quase nunca aparece na ata. Foi ela quem disse a Rui, na quarta-feira: "Amanhã você vai ouvir 'ainda não'. A primeira frase vai dizer que a direção está certa. Espere por ela".

### O que a IA prepara e o que uma pessoa assina
Ler quatorze caminhos é trabalho longo, e um assistente de IA ajuda. Ele também piora o problema desta aula, porque escreve "o desenho está completo" com a mesma fluência com que leria um terço dele.

| Etapa | O assistente | A pessoa | Como se confere |
|---|---|---|---|
| Antes de ler | Lista tudo o que existe para ler: caminhos, decisões, anexos | Confirma a lista com quem desenhou | A contagem bate com a pasta: 14 de 14 |
| Leitura | Compara cada caminho com as 11 decisões e aponta contradições, com o lugar de cada uma | Abre o lugar apontado e decide se é contradição | Dois achados ao acaso, abertos na fonte |
| Segunda opinião | Recebe o problema e os limites, **sem o desenho**, e propõe o seu | Olha só onde os dois divergem | A divergência vira pergunta para Rui, e não correção |
| Parecer | Rascunha as partes 2 e 4 | Escreve a parte 1 e a resposta, e assina | Cada item tem alguém que o entende sem reler o rascunho |

A quarta parte do parecer ganha uma terceira coluna: **lido por pessoa, só por máquina, por ninguém**. No caso de Noor, os oito caminhos poderiam ter ficado na segunda coluna já na quarta-feira. Seria melhor que nada, e continuaria sendo "ainda não". Quem responde por um erro na comissão é uma pessoa, e ela precisa ter olhado.

Nenhum dado de cliente entra na conversa com o assistente. Para achar o defeito do presente, o desenho do caminho e um exemplo inventado são suficientes.

### A semana que vem, em 130 minutos
```svg alt="Cinco barras: segunda 20 minutos, terça 30, quarta 25, quinta 40 e sexta 15" legenda="O comprimento é o tempo. A quinta é a mais longa, porque é a única com outras pessoas na sala."
<svg viewBox="0 0 400 276" font-family="system-ui"><rect width="400" height="276" fill="#0f1419"/><text x="200" y="28" font-size="17" fill="#e6edf3" text-anchor="middle" font-weight="700">130 minutos, do que já existe ao que muda</text><text x="14" y="67" font-size="15" fill="#a9b7c6" text-anchor="start">seg</text><g transform="translate(50 50)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><rect x="82" y="46" width="64.0" height="32" rx="5" fill="#6aaeff" stroke="#6aaeff" stroke-width="2"/><text x="114.0" y="67" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">20</text><text x="154.0" y="67" font-size="15" fill="#e6edf3" text-anchor="start">ler cinco pareceres</text><text x="14" y="111" font-size="15" fill="#a9b7c6" text-anchor="start">ter</text><g transform="translate(50 94)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><rect x="82" y="90" width="96.0" height="32" rx="5" fill="#f472b6" stroke="#f472b6" stroke-width="2"/><text x="130.0" y="111" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">30</text><text x="186.0" y="111" font-size="15" fill="#e6edf3" text-anchor="start">reescrever um</text><text x="14" y="155" font-size="15" fill="#a9b7c6" text-anchor="start">qua</text><g transform="translate(50 138)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><rect x="82" y="134" width="80.0" height="32" rx="5" fill="#facc15" stroke="#facc15" stroke-width="2"/><text x="122.0" y="155" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">25</text><text x="170.0" y="155" font-size="15" fill="#e6edf3" text-anchor="start">ideias paradas</text><text x="14" y="199" font-size="15" fill="#a9b7c6" text-anchor="start">qui</text><g transform="translate(50 182)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><rect x="82" y="178" width="128.0" height="32" rx="5" fill="#34d399" stroke="#34d399" stroke-width="2"/><text x="146.0" y="199" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">40</text><text x="218.0" y="199" font-size="15" fill="#e6edf3" text-anchor="start">um pedido numerado</text><text x="14" y="243" font-size="15" fill="#a9b7c6" text-anchor="start">sex</text><g transform="translate(50 226)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 13a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -6" /><path d="M15 9a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v10a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -10" /><path d="M9 5a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v14a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1l0 -14" /><path d="M4 20h14" /></g><rect x="82" y="222" width="48.0" height="32" rx="5" fill="#c084fc" stroke="#c084fc" stroke-width="2"/><text x="106.0" y="243" font-size="16" fill="#0f1419" text-anchor="middle" font-weight="700">15</text><text x="138.0" y="243" font-size="15" fill="#e6edf3" text-anchor="start">contar direções</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M80 46V254"/></circle></svg>
```

1. **Segunda, 20 minutos.** Abra os últimos cinco pareceres ou aprovações do fórum. Em cada um, procure o que não foi lido. Anote quantos dizem.
2. **Terça, 30 minutos.** Escolha um e reescreva no modelo em branco. Mostre a quem fez o pedido e pergunte: "isto teria ajudado?".
3. **Quarta, 25 minutos.** Liste as ideias paradas. Em cada uma, escreva o fato que a acorda, ou escreva "não".
4. **Quinta, 40 minutos.** Leve um pedido com as decisões numeradas e dê uma posição a cada uma.
5. **Sexta, 15 minutos.** Conte: quantas posições foram "direção"? Avise quem achou que já podia construir.

::: exercicio Escreva o "ainda não"
O arquivo de uma rádio, fictício, quer publicar entrevistas antigas na internet. O desenho de Zoraide tem nove telas e cinco decisões. Você leu quatro telas e gostou da busca por assunto. A decisão 3 diz que qualquer pessoa pode baixar o áudio, e ninguém verificou a autorização de quem foi entrevistado. A decisão 5 diz que toda página da rádio passará a usar o mesmo endereço curto. A direção quer inaugurar na sexta. Escreva o parecer em até doze linhas. Depois, em duas frases, diga o que a gerente e a diretora fazem com ele.
:::
::: solucao
**Resposta: ainda não.** *Direção:* certa; a busca por assunto acha uma entrevista sem saber o nome de quem falou. *Segura o sim:* a autorização para baixar o áudio, com o jurídico, até quarta; as cinco telas não lidas, comigo, até quinta. *Já pode andar:* a busca, com três entrevistas de teste já autorizadas. *Não lido nem testado:* as cinco telas, por nome. *Posições:* 1, 2 e 4 aceitas; 3 aceita com condição, que é a autorização; 5 é regra geral e vai para quem cuida do site inteiro.

A gerente abre tempo para o jurídico e conversa com Zoraide antes. A diretora decide se inaugura na sexta só com o que está autorizado, e assina essa escolha.

**Correção, de 0 a 5.** Começa por um fato bom, e não por um elogio (1). Cada item que segura tem quem fecha e uma data (1). Diz por nome o que não leu (1). Tira a decisão 5 do pacote (1). Não deixa a gerente nem a diretora fazer o papel de quem assina o parecer (1).
:::

## Exercícios

::: exercicio 1. De quem é a decisão?
Use a carta da Tamborim. Diga o caminho de cada pedido: (a) trocar a biblioteca de testes de um serviço, custo zero; (b) contratar por três anos um serviço de mapas usado por um time, 40 mil reais; (c) mudar o formato de uma mensagem lida por seis times, custo de 5 mil; (d) guardar a localização exata de clientes por dois anos, custo de 2 mil.
:::

::: solucao
(a) Fica no time, que registra. (b) Vai ao fórum: cabe no dinheiro e em uma área, mas prende a empresa por mais de um ano, que é a finalidade escrita na carta. (c) Vai ao fórum: seis times sentem o efeito, e o preço baixo não muda isso. (d) Antes do fórum, recebe parecer de quem responde por dados pessoais; o fórum não tem alçada para dispensar a lei. Se o parecer for negativo, não há o que votar.
:::

::: exercicio 2. A conta do calendário
Um fórum se reúne a cada 20 dias úteis e devolve metade dos pedidos por falta de informação. Calcule a espera média antes da decisão. Compare duas mudanças: reunir-se a cada 10 dias, ou manter os 20 e fazer triagem diária que elimine as devoluções.
:::

::: solucao
Hoje: $W = 20/2 + \frac{0{,}5}{0{,}5} \times 20 = 10 + 20 = 30$ dias úteis. Com reunião a cada 10 dias: $5 + 10 = 15$. Com triagem diária e reunião a cada 20: $10 + 0 = 10$. A triagem ganha, e usa uma pessoa por alguns minutos ao dia em vez de dobrar as reuniões do grupo. A ressalva: a triagem só elimina as devoluções se quem faz souber dizer o que falta, e se houver critério publicado.
:::

::: exercicio 3. A regra certa para cada tipo
Com a tabela da parte "Veja acontecer", quantos votos de cinco você pediria para (a) um experimento de três semanas, reversível, em que perder uma boa ideia custa 100 e aprovar uma ruim custa 20; (b) um contrato de cinco anos, com os custos trocados? Depois, calcule a perda se as duas usarem 3 de 5.
:::

::: solucao
(a) 2 de 5, com perda esperada de 4,2. (b) 4 de 5, com 4,4. Com 3 de 5 para tudo, as perdas são 4,8 e 7,2. O experimento quase não sofre: 0,6 a mais. O contrato sofre mais: 2,8 a mais. Se o fórum quiser uma regra só, por simplicidade, 3 de 5 é um meio-termo aceitável, e a exceção que mais vale a pena escrever é a dos contratos longos.
:::

::: exercicio 4. O poder de quem monta a pauta
Quatro opções, votadas duas a duas em sequência, com a vencedora enfrentando a próxima. Pela maioria, A vence B, B vence C, C vence A, e D perde para todas. Quem preside pode fazer D vencer? E B?
:::

::: solucao
D não vence: em algum momento enfrenta uma opção, e perde para qualquer uma. B vence se nunca enfrentar A, ou seja, se A já tiver saído. A só perde para C. Uma ordem possível: A contra C (C vence), C contra B (B vence), B contra D (B vence). A ordem não faz milagre, porque uma opção que perde de todas continua perdendo. Ela escolhe **entre as que estão no círculo**. Uma saída honesta: retirar D, que ninguém defende contra as outras, mostrar o ciclo ao grupo e pedir um critério para decidir entre A, B e C.
:::

::: exercicio 5. O limite em dinheiro
Repita a conta do limite supondo que o fórum responde em meia semana, que a semana de espera custa 4.000 e que a reunião custa 600. Depois suponha que metade das vezes o grupo segue a primeira voz.
:::

::: solucao
A fração salva é $g = 0{,}4 \times 0{,}13692 + 0{,}5 \times 0{,}6 \times 0{,}14208 = 0{,}0974$. O custo de levar é $4.000 \times 0{,}5 + 600 = 2.600$. Então $S^{*} \approx 26.700$ reais. Com metade de cópia, $g$ cai pela metade e o corte dobra: cerca de 53.400. O mesmo fórum deveria decidir metade das coisas se não conseguir que as pessoas pensem antes de ouvir a primeira opinião.
:::

::: exercicio 6. O limite do governo britânico
Use os números do National Audit Office: gastos digitais acima de 100 mil libras são analisados; pedidos de até 1 milhão tomam 47% do tempo e dão 1% da economia. Uma colega propõe subir o limite para 1 milhão. Quanto tempo a equipe ganha? O que você perguntaria antes de aceitar? Que mudança faria se não pudesse mexer no limite?
:::

::: solucao
A equipe libera 47% do tempo e abre mão de 1% da economia declarada. Por hora de análise, os pedidos grandes rendem $\frac{99/53}{1/47} \approx 88$ vezes mais. A conta favorece a mudança com folga. Perguntas antes de aceitar: algum pedido pequeno criou dependência de longo prazo ou tocou dado pessoal? Quantos deixaram de existir porque o controle existia? Haverá quem divida um projeto de 3 milhões em quatro de 750 mil? Essa última pede uma regra de soma: contam juntos os pedidos com o mesmo objetivo em doze meses. Sem mexer no limite, dá para trocar a análise prévia dos pequenos por registro e sorteio: todos registram, e 5% são examinados depois.
:::

::: exercicio 7. Os efeitos que o time não viu
O time da loja virtual da Tamborim decidiu pôr um assistente de IA para tirar dúvidas de clientes, com acesso ao histórico de pedidos. Uma área, 12 mil reais por ano, e dá para desligar em um dia. O time registrou a escolha e seguiu. Aponte três efeitos, em assuntos diferentes, que a página não menciona. O caminho do pedido muda?
:::

::: solucao
**Dado pessoal.** O histórico traz nome, endereço e compras, e passa a circular por um fornecedor. **Custo por uso.** Os 12 mil supõem o movimento do teste; o gasto cresce a cada conversa, e uma promoção pode multiplicá-lo. Falta um teto, com alguém que o vigie. **Superfície de ataque.** Qualquer pessoa pode escrever ao assistente e tentar fazê-lo mostrar o pedido de outra. Falta limitar o que ele consegue ler.

O caminho muda. A carta manda pedir, antes, o parecer de quem responde pelo risco quando há dado pessoal. E o histórico serve a outras áreas, então o alcance não é de uma só.

A nota cheia vai para quem percebe que o time não foi descuidado. Integração, dados, nuvem, IA, segurança e custo costumam ter gente própria, e cada grupo vê a sua parte. O fórum rende no que fica **entre** elas. Na prática da autora, este exercício, feito com uma decisão real, mostra depressa que olhar falta à mesa.
:::

::: exercicio 8. Questão de qualificação
A cooperativa de crédito Aroeira do Vale, fictícia, tem 14 times e um fórum quinzenal de onze pessoas. Dados de um semestre, inventados: 60 pedidos; 52 aprovados, dos quais 45 sem mudança; mediana de espera de 9 dias úteis e nono decil de 41; 31 pedidos atingiam uma área só. Uma pesquisa interna diz que 8 em cada 10 membros do fórum o consideram "essencial"; entre os times, 3 em cada 10. Houve dois incidentes graves no semestre. Um veio de uma decisão local que não passou pelo fórum. O outro, de uma exceção aprovada há três anos e nunca revista. A diretora de tecnologia quer extinguir o fórum. A diretora de riscos quer que tudo passe por ele. Escreva uma recomendação de até duas páginas, com o que você sabe, o que não sabe e como saberia.
:::

::: solucao
**Não há resposta única.** Uma resposta forte separa os fatos das leituras.

*O que os dados mostram.* 31 de 60 pedidos, 52%, não precisavam estar ali. A aprovação sem mudança é de 45 em 60, ou 75%, e isso cabe em duas histórias: ninguém leu, ou a discussão aconteceu antes. A cauda, 41 dias, é um problema diferente da mediana. As duas pesquisas medem satisfação de públicos com interesses opostos.

*O que os incidentes não mostram.* Um caso de cada lado não prova nada sobre qual regra é mais segura. O primeiro incidente sugere que o critério de "uma área só" falhou naquele pedido ou não existia. O segundo é sobre exceções sem data, e nem extinguir nem ampliar o fórum o teria evitado.

*Recomendação defensável A.* Manter o fórum com carta nova: alçada por alcance e reversibilidade, triagem em um dia, seis a oito cadeiras, exceções com validade e revisão das antigas em 90 dias. Critério de parada: se em seis meses menos de um quarto dos pedidos sair diferente de como entrou, o fórum passa a consultivo.

*Recomendação defensável B.* Trocar o fórum por decisão do time com consulta obrigatória a quem é afetado, mais uma instância pequena só para contratos longos e exceções. Exige que os 14 times saibam descobrir quem é afetado, e o primeiro incidente mostra que talvez não saibam.

*Para saber mais.* Sortear 15 pedidos aprovados sem mudança e perguntar a quem participou o que foi discutido antes. Reclassificar os 60 com duas pessoas em separado e medir a concordância. Listar todas as exceções vivas, com idade.

*Critérios de correção (10 pontos).* Distinguir dado de interpretação (2). Explicar as duas leituras da aprovação alta (2). Tratar os incidentes sem generalizar (2). Propor regra por tipo de decisão, com motivo (2). Dizer o que faria mudar de ideia e em que prazo (1). Nomear quem perde com a proposta (1). Perde pontos quem usa o relatório DORA como prova de que o fórum deve acabar.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Pedir os fatos e a avaliação individual por escrito, antes da reunião, muda o que o fórum decide?

**Método.** Em uma organização com pelo menos 40 pedidos por semestre, sorteie cada pedido para um de dois ritos: o atual, ou o novo, em que cada pessoa registra dois fatos e uma nota antes de ver as notas das outras. O sorteio é por pedido, para que o mesmo grupo passe pelos dois.

**Dados.** Quantos fatos citados na ata não estavam no pedido; dispersão das notas individuais; se o pedido saiu diferente de como entrou; tempo total gasto; e, seis meses depois, se a decisão foi mantida.

**Ameaças à validade.** O grupo aprende e leva o hábito novo para os pedidos do rito antigo, o que esconde o efeito. Quarenta pedidos só detectam diferenças grandes. "Saiu diferente" não quer dizer "saiu melhor". E há a questão ética: as pessoas precisam saber que participam de um estudo, e a nota individual não pode virar avaliação de desempenho.

# lembrar
## O que está firme, o que é razoável e o que falta saber
| Afirmação | Apoio | Quanto confiar |
|---|---|---|
| Regras de votação trocam um tipo de erro por outro | Dedução matemática e teste com 609 fundos | Alto, se os votos forem independentes |
| Grupos discutem demais o que já sabem | 65 experimentos reunidos em metanálise | Alto em laboratório, provável em reuniões |
| Fórum sobrecarregado vira carimbo | Modelo econômico e relatos de caso | Médio: o mecanismo é claro, a medida é rara |
| Aprovação externa pesada piora a entrega de software | Pesquisa por questionário, transversal | Médio como associação, baixo como causa |
| Comitê de TI melhora a governança | Dois estudos brasileiros de percepção, com um autor em comum | Baixo a médio, e só com o portfólio no meio |
| Fórum de arquitetura melhora a arquitetura | Não encontramos estudo que meça isso; o primo médico dele, medido, mostrou pouco | Em aberto |

A última linha incomoda, e é a mais importante. A prática de manter um fórum se apoia em analogias boas, com comissões, conselhos e equipes, e em relatos. Diga isso quando propuser um.

::: debate Uma autoridade central ou a decisão perto do trabalho?
**A favor do centro**, a comissão do Columbia pediu uma autoridade técnica única para requisitos e dispensas, independente de prazo e custo [@caib2003, p. 193]. O argumento vale quando o erro é irreversível, atinge quem não escolheu e se acumula sem ninguém ver.

**A favor da borda**, Salameh e Bass relatam que a dependência de uma pessoa arquiteta virou gargalo e reduziu a autonomia dos times [@salameh2020]. Reiter descreve arquitetas corporativas passando de dirigir e controlar para apoiar e habilitar, e um limite que nenhuma reorganização resolveu sozinha: falta de gente para atender a todos os times [@reiter2019, p. 140].

**Onde os dois lados concordam.** Ambos criticam a mesma figura, uma instância que responde por tudo e não tem tempo nem informação para nada. O Columbia tinha autoridade misturada. A empresa financeira tinha autoridade concentrada. A posição desta aula: centralize a **regra** e o registro das exceções; distribua a **decisão** até onde alcance e reversibilidade permitirem. É uma síntese nossa, e ela pode falhar onde os times não têm como enxergar quem é afetado.
:::

## Problemas em aberto
::: aberto Que estrutura de fórum funciona, e onde?
Kotusev e colegas construíram, com 96 entrevistas em 47 organizações da Austrália e da Nova Zelândia, uma teoria sobre como as áreas de arquitetura corporativa se organizam. Os corpos de governança ficaram, por escolha declarada, fora do escopo [@kotusev2023]. O caminho sugerido aqui é usar a mesma coleta para ligar propriedades da empresa ao tipo de fórum. **Dado:** cartas, pautas e atas, e não a lembrança de quem participa. **Ameaça:** empresas que aceitam mostrar atas são as que se orgulham delas. **O que mudaria a conclusão da aula:** se o desempenho dependesse do tipo de fórum, e pouco de alçada, prazo e saída.
:::

::: aberto Treinar quem decide funciona melhor do que redesenhar a reunião?
Borowa, Almeida e Wiese fizeram um experimento com 16 estudantes e 20 profissionais discutindo sistemas próprios. Uma oficina de redução de vieses diminuiu de forma significativa a ancoragem, que é prender-se à primeira ideia, e o otimismo. Profissionais mostraram mais vieses do que estudantes, e ganharam mais com a oficina [@borowa2025]. Os autores supõem que o apego ao próprio sistema explique parte disso. Falta saber quanto dura o efeito e se ele resiste a um fórum de verdade, com hierarquia e prazo. **Método:** sortear fóruns para receber a oficina, a pauta com fatos primeiro ou as duas coisas, e comparar por dois trimestres.
:::

::: aberto Um assistente de IA na mesa é mais um voto?
Csaszar e Eklund propõem estudar o papel que se dá à IA na estrutura de decisão: porteira, quando o não dela barra a proposta, ou olheira, quando o sim dela a leva adiante [@csaszar2026]. A conta desta aula já avisa do risco principal. Se cinco pessoas consultam o mesmo assistente antes de votar, a independência cai, e o quinto voto passa a valer pouco. **Pergunta que cabe em um mestrado:** a dispersão das notas individuais diminui quando todas consultam a mesma ferramenta, e o acerto acompanha? **Ameaça:** escolher casos com resposta conhecida, que talvez já estejam nos dados em que o modelo foi treinado.
:::

## Três perguntas para levar ao próximo fórum
**Quem leu?** Se ninguém além de quem escreveu souber explicar o pedido, a decisão real já foi tomada em outro lugar.

**Quem não está aqui e vai sentir?** O fórum existe por causa dessa pessoa. Se ela não falou, a razão de ser dele não foi cumprida.

**Que decisão nossa do ano passado já mudou alguma coisa?** Os dois estudos brasileiros, com todos os limites que têm, apontam para o mesmo ponto: o comitê vale pelo caminho que vem depois dele. Uma decisão que não chegou ao orçamento, ao plano ou ao sistema foi uma boa conversa.
