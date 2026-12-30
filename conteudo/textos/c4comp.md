# ideia
## A mesma palavra nomeia três coisas, e a equipe precisa escolher uma
Antes de perguntar se vale desenhar componentes, é preciso saber o que se vai desenhar. A palavra tem pelo menos três donos, e cada um pensa em uma caixa diferente.

No **C4**, componente é um agrupamento de funcionalidade relacionada, escondido atrás de uma interface bem definida. O texto do autor acrescenta uma restrição que muita gente pula: componentes não são publicados sozinhos. Quem se publica é o contêiner, e todos os componentes dele rodam no mesmo processo [@c4component]. A forma de empacotar os arquivos é outra conversa.

Na **UML**, a linguagem de modelagem mantida pelo Object Management Group, componente é uma parte modular do sistema que encapsula o próprio conteúdo e que pode ser **substituída** no lugar onde está. Ele declara os serviços que oferece e os que exige [@uml251, p. 209]. A ênfase está na troca: tira-se um, põe-se outro com o mesmo contrato.

Na **empresa**, o significado costuma ser local. A fabricante dinamarquesa Grundfos, que faz produtos com software embarcado, adotou o C4 em 2021 e descobriu que cada equipe chamava de componente uma coisa. Teve de escrever a sua definição antes de desenhar: componente é a unidade de reúso, cabe inteiro em um executável e realiza uma única função do produto [@jongeling2025, p. 4]. Dois anos depois, os autores do relato puseram essa definição como a primeira lição aprendida [@jongeling2025, p. 14-15].

| Pergunta | C4 | UML | Grundfos |
|---|---|---|---|
| O que junta as partes? | Funcionalidade relacionada | Um contrato de serviços | Uma função do produto |
| Publica-se sozinho? | Não | Pode ser trocado no lugar | Não, vai no executável |
| Quem decide o tamanho? | A equipe | Quem modela | A equipe de arquitetura |
| O que o desenho explica? | Quem faz o quê dentro do contêiner | O que se pode trocar | O que entra em cada produto |

::: definicao Componente, nesta aula
Uma parte de um contêiner com um nome, uma responsabilidade que cabe em uma frase e uma fronteira que as outras partes respeitam. Ele não é publicado sozinho. Se ninguém consegue dizer a frase, a caixa ainda não é um componente: é um pedaço de código com borda.
:::

A definição segue o C4. A exigência da frase é desta aula, e serve de primeiro filtro: um diagrama de componentes feito de partes sem frase não responde a dúvida nenhuma, por mais certo que esteja.

## O autor do C4 não recomenda este nível como regra
Quem aprende C4 costuma sair com a ideia de que os quatro níveis são quatro tarefas. A documentação diz outra coisa. Na ficha de cada diagrama há uma linha de recomendação, e a do diagrama de componentes é **não**: crie quando achar que traz valor e, se ele for durar, pense em gerá-lo por ferramenta [@c4componentdiagram]. A do nível de código também é não, com ainda mais ênfase para documentação de vida longa [@c4code].

A mesma documentação explica por quê. Cada diagrama envelhece em um ritmo. O de contexto muda muito devagar. O de contêineres muda relativamente devagar, a não ser em sistemas com muitos microsserviços ou funções. O de componentes pode mudar com frequência em qualquer sistema em desenvolvimento, porque a equipe acrescenta, tira e reorganiza partes. O de código envelhece muito rápido [@c4diagramfaq].

Vale separar o que essa recomendação é. Ela é **conselho de um profissional experiente**, que ensinou o método a mais de dez mil pessoas em cerca de 40 países, segundo o próprio site [@c4faq]. Ela não cita experimento. Isso não a torna errada: esta aula vai mostrar que boa parte dela combina com o que foi medido por outras pessoas. Quem a repete em uma reunião, porém, deve dizer "o autor recomenda", e não "está provado".

::: debate Quatro níveis ou só os que servem?
Na Grundfos, a visão de componentes virou obrigatória para cada produto, e a empresa ganhou com isso: como a definição era rígida, parte dela pôde ser gerada sozinha [@jongeling2025, p. 6-7]. O autor do C4 diz que o nível é opcional. Os dois têm razão em condições diferentes. A regra obrigatória funciona onde existe uma definição estrita, muitos produtos parecidos e uma ferramenta que gera a figura. Sem essas três coisas, obrigar a desenhar é obrigar a manter à mão.
:::

## Quatro arquiteturas cabem no mesmo contêiner
O desenho de componentes é comparado com "o sistema", como se houvesse um só. Há quatro, e a confusão entre elas estraga quase toda discussão sobre desenho velho.

- A **pretendida**: o que a equipe decidiu que deveria existir.
- A **implementada**: o que existe no código hoje.
- A **interpretada**: o que cada pessoa tem na cabeça.
- A **desenhada**: o que está na figura.

David Benjaminsson e Edvin Bengtsson, na Universidade Chalmers, estudaram duas delas no sistema de uma fabricante sueca de interfaces para redes de veículos. Eles reconstruíram a arquitetura implementada lendo o código, pediram a quatro pessoas da equipe que desenhassem a sua em diagramas C4 e compararam. Três dos quatro desenhos puderam ser comparados. Todos tinham diferenças: partes esquecidas, comunicação que faltava, responsabilidade trocada [@benjaminsson2021, p. 29, 34-36].

A **erosão arquitetural** é outra distância: a que separa a pretendida da implementada. O mapeamento sistemático de Ruiyin Li e colegas, com 73 estudos, a define como o desvio entre essas duas [@li2022, p. 1]. Repare que um desenho pode estar em dia com o código erodido e errado em relação à intenção, ou o contrário.

```svg alt="Quatro caixas: arquitetura pretendida, implementada, interpretada e desenhada. A linha 1 liga a pretendida à implementada, a 2 liga a implementada à desenhada e a 3 liga a implementada à interpretada" legenda="Cada linha vermelha é uma distância diferente, com conserto diferente. Antes de dizer que o desenho está errado, diga qual delas você mediu."
<svg viewBox="0 0 400 324" font-family="system-ui"><rect width="400" height="324" fill="#0f1419"/><rect x="14" y="14" width="162" height="62" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="95" y="40" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">pretendida</text><text x="95" y="62" font-size="15" text-anchor="middle" fill="#e6edf3">o combinado</text><rect x="224" y="14" width="162" height="62" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="305" y="40" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">implementada</text><text x="305" y="62" font-size="15" text-anchor="middle" fill="#e6edf3">o código de hoje</text><rect x="14" y="170" width="162" height="62" rx="9" fill="#17202c" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="7 5"/><text x="95" y="196" font-size="16" text-anchor="middle" fill="#f472b6" font-weight="700">interpretada</text><text x="95" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">na cabeça da equipe</text><rect x="224" y="170" width="162" height="62" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="305" y="196" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">desenhada</text><text x="305" y="218" font-size="15" text-anchor="middle" fill="#e6edf3">na figura</text><path d="M176 45H224" stroke="#fb8b8b" stroke-width="3"/><text x="200" y="34" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">1</text><path d="M305 76V170" stroke="#fb8b8b" stroke-width="3"/><text x="320" y="128" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">2</text><path d="M160 170L240 76" stroke="#fb8b8b" stroke-width="3"/><text x="188" y="122" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">3</text><text x="24" y="262" font-size="15" text-anchor="start" fill="#fb8b8b">1  erosão</text><text x="24" y="286" font-size="15" text-anchor="start" fill="#e6edf3">2  desenho velho</text><text x="24" y="310" font-size="15" text-anchor="start" fill="#e6edf3">3  engano de quem trabalha ali</text></svg>
```

Por isso "o diagrama está desatualizado" é uma frase incompleta. Falta dizer em relação a qual das outras três. Se a figura mostra a intenção e o código a descumpriu, o conserto pode ser no código. Se a figura mostra o código do ano passado, o conserto é na figura. A decisão de qual das duas mudar é de gente, e a parte "Quebre de propósito" volta a ela.

## Um componente bom esconde uma decisão, e isso explica o que desenhar
Em 1972, David Parnas comparou duas maneiras de dividir o mesmo programa e defendeu que cada módulo deveria esconder uma decisão difícil ou com chance de mudar [@parnas1972]. A ideia tem aula própria, [aula:ocultar]. Aqui interessa uma consequência: se cada componente esconde uma decisão, o diagrama de componentes é um **índice de decisões escondidas**. Ele diz onde mora cada uma, e não como ela funciona.

Na API de Revisão, a decisão "o que conta como pedido repetido" mora na Repetição. A pessoa do atendimento não precisa do algoritmo. Precisa saber que existe um lugar só para essa regra e qual é o nome dele. Um desenho que mostra cinco caixas com nomes técnicos e nenhuma decisão escondida não serve de índice.

Isso também resolve uma dúvida comum: o que fazer com funções auxiliares, classes de apoio e código compartilhado. O exemplo da documentação do C4 mostra o caminho. Começa com todas as classes de uma aplicação de clínica veterinária, tira as que não ajudam a conversar sobre a estrutura e agrupa as que sobram [@c4component]. O que sai do desenho continua no código. Sai porque não esconde decisão que alguém venha procurar.

## Quatro vizinhos que não são este diagrama
- **Diagrama de contêineres.** Mostra o que executa e o que guarda. É assunto de [aula:c4cont], e uma dúvida que ele responde não justifica descer.
- **Módulos e camadas.** São modos de organizar o código. [aula:modular] e [aula:camadas] tratam de como criar e proteger as fronteiras; o diagrama só as mostra.
- **Regra de arquitetura testada.** "Regras não fala direto com o Banco" é uma afirmação que uma máquina confere. O lugar dela é [aula:fitness]. O desenho ajuda a explicar a regra a quem chega.
- **Registro de decisão.** O motivo de a Repetição existir separada fica no ADR, como em [aula:adr]. O desenho aponta para ele.

## Se o contêiner pede dez caixas, a dúvida pode ser sobre o tamanho dele
Existe um caso em que a vontade de descer é um sintoma. Quando o contêiner é grande demais, qualquer pergunta sobre ele parece exigir um desenho interno. A documentação do C4 mostra o outro extremo: em uma arquitetura de microsserviços, cada serviço vira um ou mais contêineres, e boa parte do que seria componente passa a aparecer no nível de cima [@c4microservices].

A troca não é de graça. Dividir um contêiner para simplificar o desenho cria rede, publicação e falha onde havia uma chamada comum. Esse preço é assunto de [aula:micro]. O contrário também acontece: em um contêiner pequeno, com três partes de nome claro, o diagrama de componentes repete a lista de pastas. A regra desta aula é modesta. Se o recorte da dúvida passa de sete ou oito caixas, pare e pergunte se a dúvida é uma só. Quase sempre são duas, e duas figuras pequenas respondem melhor. O número é costume de quem desenha, e não resultado de experimento.

# imagine
## O esquema da geladeira acerta no recorte e engana no prazo
**Onde acerta.** A técnica abre o esquema da parte com defeito e deixa o resto fechado. É a escolha desta aula: um contêiner, e dentro dele um caminho.

**Onde engana.** A geladeira que saiu da fábrica continua igual por quinze anos. O esquema impresso no primeiro dia ainda vale no último. Software em desenvolvimento muda toda semana. Se a fábrica trocasse o motor à distância, de madrugada, sem avisar, a técnica pararia de confiar no papel, e teria razão.

**O que esconde.** O esquema da geladeira foi pago por quem fabrica e é usado por milhares de técnicas. O diagrama da API é pago por Otávio e usado por meia dúzia de pessoas. A mesma folha, com o custo dividido por seis em vez de por seis mil, precisa de um motivo bem mais forte.

# preveja
## Quem mantém software põe o diagrama de componentes perto do fim da fila
A previsão natural de quem gosta de arquitetura é que a equipe sente falta do diagrama de componentes. Uma pesquisa brasileira perguntou a quem mantém sistemas, e a resposta foi fria.

Sergio Cozzetti de Souza, Nicolas Anquetil e Káthia de Oliveira, da Universidade Católica de Brasília, ouviram 76 profissionais de manutenção no segundo semestre de 2004, quase todos do Brasil. Cada pessoa deu nota à importância de cada documento para entender um sistema [@souza2006, p. 36]. Entre as que conheciam o Processo Unificado, o resultado foi este:

| Documento | Nenhuma ou pouca importância | Alguma | Muita | Respostas |
|---|---|---|---|---|
| Código-fonte | 0 | 3 | 50 | 53 |
| Comentários no código | 4 | 9 | 41 | 54 |
| Modelo lógico de dados | 3 | 12 | 38 | 53 |
| Diagrama de classes | 2 | 18 | 33 | 53 |
| Diagrama de sequência | 5 | 30 | 18 | 53 |
| Diagrama de componentes | 14 | 28 | 8 | 50 |

Só 8 de 50 deram nota máxima ao diagrama de componentes, contra 50 de 53 para o código [@souza2006, p. 39]. O modelo de arquitetura também ficou no grupo de baixo, e os próprios autores se disseram surpresos [@souza2006, p. 40].

::: limite O que essa pesquisa não diz
Ela mede opinião, e não efeito. As pessoas avaliaram documentos que conheciam, muitos provavelmente ruins ou velhos. A pergunta era sobre entender um sistema para mantê-lo, e quem mantém é quem já lê código. A amostra tem 20 anos e não inclui atendimento, produto ou gente nova. Ela derruba a frase "todo mundo quer este diagrama". Não prova que ele seja inútil.
:::

## Na mesma empresa, uns querem mais níveis e outros acham que nove em dez partes dispensam desenho
Vinte anos depois, com o C4 já conhecido, a resposta ficou dividida em vez de fria. Na Grundfos, 48 pessoas responderam ao questionário, cerca de 30% da equipe de software embarcado [@jongeling2025, p. 8]. Elas usavam mais os diagramas dos níveis de baixo que os de cima, e um terço nunca abria os de contexto e de contêineres [@jongeling2025, p. 10]. Entre as respostas livres, uma pessoa estimou que só um décimo dos componentes merecia documentação, porque o resto era simples demais. Outra queria cinco, seis, oito níveis para explicar tudo [@jongeling2025, p. 14].

Os dois retratos parecem se contradizer. A leitura desta aula é que medem públicos e perguntas diferentes. A pesquisa de Brasília pediu nota para um tipo de documento em geral. A da Grundfos olhou o uso real, em uma empresa com definição rígida de componente e software embarcado em C. Nenhuma das duas perguntou o que esta aula pergunta: **qual** contêiner, **qual** caminho, para **qual** dúvida.

## A promessa de atualizar é a previsão que mais falha
"A gente mantém em dia" é dito em toda reunião em que um diagrama nasce. Andrew Forward, na Universidade de Ottawa, perguntou a 48 profissionais em quanto tempo a documentação acompanha uma mudança no sistema. Para requisitos, especificação, desenho detalhado e arquitetura, a resposta mais comum foi a mesma: raramente [@forward2002, p. 34, 66]. No caso da arquitetura, 40% escolheram essa opção. O único documento atualizado em dias era o de testes.

O dado que falta para o argumento está na linha de baixo da tabela dele. Perguntadas se um documento pode ser útil mesmo desatualizado, 37 de 46 pessoas concordaram [@forward2002, p. 47]. É um resultado que incomoda os dois lados. Quem defende documentação perfeita ouve que ela não existe. Quem acha que desenho velho é lixo ouve que quase todos ainda tiram proveito dele.

As duas coisas cabem juntas quando se pergunta **que parte** envelheceu. Um desenho de componentes de dois anos atrás ainda ensina o vocabulário e a divisão geral. Ele falha em perguntas de detalhe, como "quem envia o aviso?". O mesmo papel é bom para uma pergunta e perigoso para outra. A próxima parte põe isso em conta.

## A maioria dos desenhos nasce para durar pouco, e isso é saudável
Sebastian Baltes e Stephan Diehl estudaram três empresas e ouviram 394 pessoas sobre o último desenho que tinham feito. Um terço durou no máximo um dia, um terço até um mês e um terço mais que isso [@baltes2014, p. 7]. Vários participantes contaram que descartaram o desenho porque o código passou a dizer a mesma coisa, ou porque sabiam que o software iria se afastar dele [@baltes2014, p. 7].

Então há dois objetos com o mesmo nome. Um é o **rascunho**, que serve para pensar e morre com a conversa. O outro é o **diagrama mantido**, que faz uma promessa a quem vai ler no futuro. A conta da primeira passada só se aplica ao segundo. Fotografar o quadro branco e guardar na pasta de documentação transforma um rascunho em promessa sem que ninguém tenha decidido isso.

## Quem trabalha no sistema também erra o desenho dele
Otávio acha que o problema é ele ser novo. O estudo sueco sugere que não. Havia no sistema um componente chamado roteador. A maior parte das pessoas o esqueceu. A única que o desenhou entendeu errado o que ele fazia. A maioria acreditava que as mensagens passavam por ele, quando ele só entrega um endereço na primeira vez, e depois as partes conversam direto [@benjaminsson2021, p. 34, 39-40].

Uma das pessoas explicou o engano pelo nome: um roteador encaminha coisas, então ela imaginou um cruzamento onde tudo se encontra [@benjaminsson2021, p. 40]. O nome tinha ficado parado enquanto a função mudava. A dúvida que se repete, portanto, nem sempre pede um desenho. Às vezes pede um nome novo, que custa menos e chega a quem nunca abre a documentação.

::: exemplo Três dúvidas repetidas, três remédios
**"O que acontece quando um pedido chega repetido?"** A regra passa por três partes. Um desenho ajuda, porque a resposta é um caminho.

**"O que o Validador2 faz?"** O problema é o nome. Um desenho com a caixa "Validador2" repete a dúvida em outro lugar.

**"Por que o prazo é de 40 dias?"** É pergunta de motivo. A resposta mora em um registro de decisão, e nenhuma seta a mostra.
:::

## Meia hora de conversa não é só prejuízo
A conta da primeira passada trata cada dúvida como meia hora perdida. Quem estuda equipes de software descreve um quadro menos simples. Thomas LaToza, Gina Venolia e Robert DeLine fizeram duas pesquisas por questionário e onze entrevistas com quem desenvolve. As pessoas gastavam muito esforço para recuperar conhecimento que não estava escrito, lendo código e interrompendo colegas, e esse conhecimento voltava a ficar só na memória. Os documentos de projeto não davam conta de explicar os motivos. Ao mesmo tempo, a conversa cara a cara tinha muitas vantagens, contra o que os autores esperavam [@latoza2006].

As duas observações mudam a conta em sentidos opostos. A interrupção custa mais que o relógio mostra, porque quem responde precisa retomar o que fazia. E a conversa entrega mais que a resposta: quem pergunta descobre a quem recorrer, ouve o contexto e corrige o que nem sabia que tinha entendido errado.

Uma saída que respeita as duas é deixar o desenho responder à dúvida **que se repete** e deixar a conversa para a dúvida nova. A nona pessoa a perguntar sobre o pedido repetido não ganha um laço humano. Ganha a mesma explicação cansada. A primeira a perguntar por que o prazo é de 40 dias talvez descubra um problema.

## O desenho ajuda menos quem mais precisa dele?
Otávio quer o diagrama porque é novo. Há um resultado que complica essa esperança. Neil Ernst e Martin Robillard deram documentação de arquitetura a 65 pessoas, em dois formatos sorteados, e pediram que respondessem a perguntas sobre o sistema. O formato não fez diferença clara. O que mais pesou foi já ter tido contato com o código [@ernst2023, p. 1, 16].

Para perguntas que exigiam aplicar ou criar alguma coisa, usar o código na resposta também se associou a respostas melhores [@ernst2023, p. 1]. Os autores comentam que um documento de arquitetura pode ser abstrato demais para quem precisa começar a implementar [@ernst2023, p. 18].

O estudo não comparou documentação com nenhuma documentação, e por isso não diz que ela é inútil. Ele sugere uma ordem para receber gente nova: primeiro uma tarefa pequena no código, com alguém ao lado; depois a figura do recorte, que agora tem onde se prender. Entregar o diagrama no primeiro dia e a tarefa no trigésimo é fazer o contrário. Esta ordem é leitura da aula, e a aula vizinha [aula:visoesconjunto] trata de escolher figuras para cada público.

# rodar
## Entre a proposta e a conta, a equipe mudou de pergunta
Releia a conversa. Otávio propôs uma **entrega**: três desenhos até sexta. Vera respondeu com uma **lembrança**. A discussão só andou quando alguém abriu as mensagens do mês e trocou a pergunta "devemos documentar?" por "o que as pessoas perguntam?".

Essa troca tem nome em outra área. Em 1966, Ronald Howard defendeu que o valor de uma informação não vem dela, e sim das decisões que ela muda, juntando as probabilidades com o efeito econômico [@howard1966]. Um diagrama de componentes é informação comprada com antecedência. Se nenhuma decisão ou conversa muda por causa dele, ele vale zero, mesmo que esteja certo e bonito.

A conta da equipe usou isso sem saber. As 9 dúvidas são as conversas que o desenho muda. O portal, com uma dúvida, tinha pouco a mudar.

## A conta da equipe supõe um desenho que nunca erra
Escreva a conta da primeira passada com letras. Sejam $q$ as dúvidas por mês, $s$ as horas poupadas em cada uma, $\lambda$ as mudanças por mês e $c$ as horas para refazer o desenho em cada mudança. O saldo mensal é

$$ V = q\,s - \lambda\,c $$

Com os números da API, $V = 9 \times 0{,}5 - 3 \times 1 = 1{,}5$ hora. A fórmula esconde uma premissa: alguém atualiza a figura **no mesmo instante** de cada mudança. Vera já contou que não foi assim. No ano passado, o pior foi confiar no desenho.

Falta pôr na conta o que acontece quando a figura está errada e alguém acredita nela. Chame de $w$ as horas perdidas em cada consulta a um desenho errado: a pessoa procura no lugar trocado, conclui bobagem, volta, pergunta de novo. Chame de $p$ a chance de o desenho estar certo na hora da consulta. Cada consulta rende, em média, $p\,s - (1-p)\,w$.

::: teorema A exatidão mínima
Consultar o desenho só compensa quando
$$ p > \frac{w}{s + w} $$
:::

::: demonstracao
O ganho médio de uma consulta é $p\,s - (1-p)\,w = p\,(s + w) - w$. Como $s + w > 0$, essa quantidade é positiva exatamente quando $p\,(s+w) > w$, ou seja, quando $p > w/(s+w)$.
:::

O resultado não depende de quantas dúvidas existem. Mais consultas a um desenho ruim só aumentam o prejuízo. Veja o que ele pede, com meia hora poupada em cada acerto:

| Um erro custa | Exatidão mínima | Leitura |
|---|---|---|
| meia hora | 50% | Erra-se barato; um desenho mediano ainda ajuda |
| 1 hora | 67% | Dois acertos para cada erro |
| 2 horas | 80% | Quatro acertos para cada erro |
| 4 horas | 89% | Oito acertos para cada erro |

```svg alt="Quatro barras. O limite entre atrapalhar e ajudar fica em 50%, 67%, 80% e 89% conforme o erro custa meia hora, 1, 2 ou 4 horas" legenda="Cada barra vai de 0 a 100% de exatidão. O traço amarelo é o mínimo. Quanto mais caro é acreditar em um erro, mais certo o desenho precisa estar."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">exatidão mínima para valer a consulta</text><text x="20" y="58" font-size="15" text-anchor="start" fill="#e6edf3">erro de meia hora</text><rect x="20" y="66" width="360" height="16" rx="3" fill="#12302a" stroke="#34d399" stroke-width="1"/><rect x="20" y="66" width="180" height="16" rx="3" fill="#4a2529" stroke="#fb8b8b" stroke-width="1"/><path d="M200 61V87" stroke="#facc15" stroke-width="4"/><text x="380" y="58" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">50%</text><text x="20" y="108" font-size="15" text-anchor="start" fill="#e6edf3">erro de 1 hora</text><rect x="20" y="116" width="360" height="16" rx="3" fill="#12302a" stroke="#34d399" stroke-width="1"/><rect x="20" y="116" width="240" height="16" rx="3" fill="#4a2529" stroke="#fb8b8b" stroke-width="1"/><path d="M260 111V137" stroke="#facc15" stroke-width="4"/><text x="380" y="108" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">67%</text><text x="20" y="158" font-size="15" text-anchor="start" fill="#e6edf3">erro de 2 horas</text><rect x="20" y="166" width="360" height="16" rx="3" fill="#12302a" stroke="#34d399" stroke-width="1"/><rect x="20" y="166" width="288" height="16" rx="3" fill="#4a2529" stroke="#fb8b8b" stroke-width="1"/><path d="M308 161V187" stroke="#facc15" stroke-width="4"/><text x="380" y="158" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">80%</text><text x="20" y="208" font-size="15" text-anchor="start" fill="#e6edf3">erro de 4 horas</text><rect x="20" y="216" width="360" height="16" rx="3" fill="#12302a" stroke="#34d399" stroke-width="1"/><rect x="20" y="216" width="320" height="16" rx="3" fill="#4a2529" stroke="#fb8b8b" stroke-width="1"/><path d="M340 211V237" stroke="#facc15" stroke-width="4"/><text x="380" y="208" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">89%</text><text x="20" y="264" font-size="15" text-anchor="start" fill="#fb8b8b">vermelho: o desenho atrapalha</text><text x="20" y="286" font-size="15" text-anchor="start" fill="#34d399">verde: o desenho ajuda</text></svg>
```

Aí está a diferença entre os dois usos do papel velho que a parte anterior deixou em aberto. Para quem quer aprender o vocabulário, um erro custa pouco, e metade certa já serve. Para quem investiga um aviso repetido às duas da manhã, um erro custa a noite, e o mesmo papel atrapalha. O estado do desenho é o mesmo. O que muda é o preço de acreditar nele.

## Com que rapidez a exatidão cai?
Falta saber quanto vale $p$. Um modelo vindo de outro problema ajuda. Junghoo Cho e Hector Garcia-Molina estudaram quanto uma cópia de uma página da internet continua fresca quando a original muda sem avisar. Eles trataram as mudanças como um processo de Poisson, em que elas chegam ao acaso com uma taxa média constante, e mostraram que o modelo descreve bem as páginas que mediram [@cho2003]. Um diagrama é uma cópia do sistema que ninguém avisa quando muda. A aplicação ao desenho é desta aula.

::: teorema Exatidão média entre duas conferências
Se as mudanças que afetam o desenho seguem um processo de Poisson de taxa $\mu$ por mês, e alguém confere e corrige a figura a cada $\tau$ meses, a chance média de encontrá-la certa em uma consulta feita em um instante qualquer é
$$ \bar p = \frac{1 - e^{-\mu\tau}}{\mu\tau} $$
:::

::: demonstracao
Logo depois da conferência, a figura está certa. Ela continua certa $t$ meses depois se nenhuma mudança chegou nesse intervalo, e em um processo de Poisson isso tem probabilidade $e^{-\mu t}$. A consulta cai em um instante qualquer entre $0$ e $\tau$, com a mesma chance em todos. A média é
$$ \frac{1}{\tau} \int_0^{\tau} e^{-\mu t}\,dt = \frac{1}{\tau} \cdot \frac{1 - e^{-\mu\tau}}{\mu} = \frac{1 - e^{-\mu\tau}}{\mu\tau} $$
:::

A API muda 3 vezes por mês. Se toda mudança afetasse o desenho e alguém o conferisse uma vez por mês, a exatidão média seria 32%. Bem longe dos 80% pedidos quando um erro custa duas horas. Dois meses de abandono, como no caso que Vera contou, e quase nada sobra.

## O recorte envelhece mais devagar que o contêiner inteiro
A decisão de Otávio, "quero só o caminho do pedido repetido", foi apresentada como economia de trabalho. Ela faz uma coisa mais importante. Das três mudanças do mês, só algumas tocam aquele caminho. Se uma fração $r$ das mudanças toca o recorte, a taxa que o afeta cai para $\mu = r\lambda$. Em um processo de Poisson, separar as chegadas por sorteio independente dá outro processo de Poisson, com a taxa reduzida na mesma proporção.

O programa abaixo junta tudo: 9 dúvidas, meia hora poupada, duas horas perdidas em cada erro, uma hora para refazer a figura e quinze minutos para conferi-la. Os números são do caso inventado, e o prejuízo de duas horas é uma suposição desta aula. Mude-os.

```python rodar
from math import exp

PRAZOS = (("semana", 0.25), ("mês", 1), ("trimestre", 3))


def saldo(toca, intervalo):
    m = 3 * toca * intervalo
    certo = (1 - exp(-m)) / m
    ganho = 9 * (certo * 0.5 - (1 - certo) * 2)
    refazer = (1 - exp(-m)) / intervalo
    conferir = 0.25 / intervalo
    return certo, ganho - refazer - conferir


for toca in (1, 1 / 3, 0.1):
    print(f"mudanças que tocam o desenho: {toca:.0%}")
    for nome, meses in PRAZOS:
        certo, resto = saldo(toca, meses)
        print(f"  confere por {nome:9} certo {certo:4.0%}  saldo {resto:6.1f} h")
```

Leia primeiro a última coluna. Com o contêiner inteiro desenhado, nenhum ritmo de conferência salva a figura. Com um recorte tocado por um terço das mudanças, a conferência semanal empata. Com um recorte tocado por uma em cada dez, a figura se paga por semana e por mês, e volta a dar prejuízo se ficar um trimestre sozinha.

```svg alt="Três curvas que caem com o intervalo entre conferências. A do contêiner inteiro despenca abaixo de 80% em poucos dias; a de um terço das mudanças passa em torno de duas semanas; a de uma em dez, em cerca de um mês e meio" legenda="Leia onde cada curva cruza a linha amarela: é o maior intervalo de conferência que ainda compensa quando um erro custa duas horas."
<svg viewBox="0 0 400 346" font-family="system-ui"><rect width="400" height="346" fill="#0f1419"/><path d="M52 216H376" stroke="#334155" stroke-width="1"/><text x="46" y="221" font-size="15" text-anchor="end" fill="#a9b7c6">0%</text><path d="M52 126.0H376" stroke="#334155" stroke-width="1"/><text x="46" y="131.0" font-size="15" text-anchor="end" fill="#a9b7c6">50%</text><path d="M52 36H376" stroke="#334155" stroke-width="1"/><text x="46" y="41" font-size="15" text-anchor="end" fill="#a9b7c6">100%</text><path d="M52 72.0H376" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="374" y="65.0" font-size="15" text-anchor="end" fill="#facc15">mínimo 80%</text><polyline points="52,36 57.3,48.8 62.6,60.5 67.9,71.1 73.2,80.6 78.5,89.4 83.8,97.3 89.1,104.6 94.4,111.2 99.7,117.2 105.0,122.8 110.3,127.9 115.6,132.5 120.9,136.8 126.2,140.8 131.5,144.4 136.8,147.8 142.1,150.9 147.4,153.8 152.7,156.5 158.0,159.0 163.3,161.3 168.6,163.5 173.9,165.5 179.2,167.4 184.5,169.1 189.8,170.8 195.1,172.3 200.4,173.8 205.7,175.2 211.0,176.4 216.3,177.7 221.6,178.8 226.9,179.9 232.2,180.9 237.5,181.9 242.8,182.8 248.1,183.7 253.4,184.5 258.7,185.3 264.0,186.1 269.3,186.8 274.6,187.5 279.9,188.1 285.2,188.8 290.5,189.4 295.8,189.9 301.1,190.5 306.4,191.0 311.7,191.5 317.0,192.0 322.3,192.5 327.6,192.9 332.9,193.4 338.2,193.8 343.5,194.2 348.8,194.6 354.1,195.0 359.4,195.3 364.7,195.7 370.0,196.0" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><polyline points="52,36 57.3,40.4 62.6,44.7 67.9,48.8 73.2,52.9 78.5,56.7 83.8,60.5 89.1,64.1 94.4,67.6 99.7,71.1 105.0,74.4 110.3,77.5 115.6,80.6 120.9,83.6 126.2,86.6 131.5,89.4 136.8,92.1 142.1,94.7 147.4,97.3 152.7,99.8 158.0,102.2 163.3,104.6 168.6,106.8 173.9,109.0 179.2,111.2 184.5,113.3 189.8,115.3 195.1,117.2 200.4,119.1 205.7,121.0 211.0,122.8 216.3,124.5 221.6,126.2 226.9,127.9 232.2,129.5 237.5,131.0 242.8,132.5 248.1,134.0 253.4,135.4 258.7,136.8 264.0,138.2 269.3,139.5 274.6,140.8 279.9,142.0 285.2,143.2 290.5,144.4 295.8,145.6 301.1,146.7 306.4,147.8 311.7,148.9 317.0,149.9 322.3,150.9 327.6,151.9 332.9,152.9 338.2,153.8 343.5,154.7 348.8,155.6 354.1,156.5 359.4,157.3 364.7,158.2 370.0,159.0" fill="none" stroke="#6aaeff" stroke-width="3.5" stroke-dasharray="9 4"/><polyline points="52,36 57.3,37.3 62.6,38.7 67.9,40.0 73.2,41.3 78.5,42.6 83.8,43.9 89.1,45.1 94.4,46.4 99.7,47.6 105.0,48.8 110.3,50.1 115.6,51.3 120.9,52.5 126.2,53.6 131.5,54.8 136.8,56.0 142.1,57.1 147.4,58.3 152.7,59.4 158.0,60.5 163.3,61.6 168.6,62.7 173.9,63.8 179.2,64.8 184.5,65.9 189.8,66.9 195.1,68.0 200.4,69.0 205.7,70.0 211.0,71.1 216.3,72.1 221.6,73.0 226.9,74.0 232.2,75.0 237.5,76.0 242.8,76.9 248.1,77.9 253.4,78.8 258.7,79.7 264.0,80.6 269.3,81.6 274.6,82.5 279.9,83.3 285.2,84.2 290.5,85.1 295.8,86.0 301.1,86.8 306.4,87.7 311.7,88.5 317.0,89.4 322.3,90.2 327.6,91.0 332.9,91.8 338.2,92.6 343.5,93.4 348.8,94.2 354.1,95.0 359.4,95.8 364.7,96.6 370.0,97.3" fill="none" stroke="#34d399" stroke-width="3.5" stroke-dasharray="2 4" stroke-linecap="round"/><text x="52" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="158" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="264" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="370" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="214" y="262" font-size="15" text-anchor="middle" fill="#a9b7c6">meses entre uma conferência e outra</text><path d="M60 284H100" stroke="#fb8b8b" stroke-width="3.5"/><text x="110" y="289" font-size="15" text-anchor="start" fill="#fb8b8b">contêiner inteiro</text><path d="M60 306H100" stroke="#6aaeff" stroke-width="3.5" stroke-dasharray="9 4"/><text x="110" y="311" font-size="15" text-anchor="start" fill="#6aaeff">um terço das mudanças</text><path d="M60 328H100" stroke="#34d399" stroke-width="3.5" stroke-dasharray="2 4" stroke-linecap="round"/><text x="110" y="333" font-size="15" text-anchor="start" fill="#34d399">uma em dez</text></svg>
```

::: exemplo O que a primeira conta tinha de certo
Faça o intervalo de conferência tender a zero e a conferência custar nada. A exatidão vai a 100%, e o saldo vira $q\,s - r\lambda\,c$. Com $r = 1$, é a conta de Vera. Ela descreve o melhor caso possível: a figura corrigida junto com a mudança. É por isso que tanta gente recomenda guardar o desenho ao lado do código e alterá-lo na mesma revisão. Na Grundfos, 13 de 32 respostas citaram essa proximidade como benefício. Ainda assim, nada conferia o alinhamento sozinho, e a equipe dependia de alguém notar na revisão [@jongeling2025, p. 7, 11].
:::

## O que o modelo deixa de fora
Todo modelo é um desenho, e este também precisa de legenda.

- **Mudanças não chegam ao acaso.** Elas vêm em rajadas, perto de entregas. Depois de uma semana de reorganização, a exatidão despenca de uma vez. Conferir por evento, "ao fim de cada reorganização", é melhor que conferir por calendário.
- **Errado não é tudo ou nada.** O modelo trata a figura como certa ou errada. Na vida, uma seta está errada e outras cinco estão certas. O prejuízo depende de a dúvida cair na seta errada.
- **As pessoas aprendem.** Depois de dois enganos, ninguém mais consulta. O prejuízo para, e o ganho também. A pasta fica cheia de desenhos que não fazem mal nem bem.
- **As dúvidas mudam por causa do desenho.** Se a figura funciona, as 9 perguntas viram 3, e a conta do mês seguinte parece dizer que ela não se paga. Quem mede precisa perguntar quantas consultas ela respondeu, e não só quantas dúvidas sobraram.

O último item merece atenção. Uma equipe que apaga o desenho porque "ninguém mais pergunta" pode estar apagando o motivo de ninguém perguntar. A saída barata é tirar a figura do lugar por um mês e ver se as perguntas voltam.

::: experimento Meça com as mensagens da sua equipe
Pegue as mensagens de trabalho do último mês. Marque as que perguntam onde algo acontece, quem faz ou o que vem depois. Agrupe por contêiner. Depois abra o histórico de mudanças e conte, para o contêiner com mais dúvidas, quantas mexeram em quais partes conversam com quais. Você terá $q$, $\lambda$ e um palpite honesto de $r$ em menos de duas horas. Se duas pessoas classificarem as mensagens em separado, compare: a diferença entre elas diz quanto confiar no número.
:::

# linhas
## Cada número da folha é um palpite com nome de fato
As cinco linhas do caso parecem medidas. Cada uma esconde uma escolha de quem contou, e a decisão depende de quais escolhas são frágeis.

- **"9 dúvidas."** Quem conta só o que foi escrito perde as perguntas feitas no corredor e as que ninguém fez por vergonha. Gente nova costuma parar de perguntar antes de parar de ter dúvida.
- **"3 mudanças."** Mudança no código não é mudança no desenho. O número certo é o de alterações em partes e ligações, e ele sai do histórico, não da memória.
- **"Meia hora de conversa."** São duas pessoas, então é uma hora de trabalho pago. A folha contou o relógio, e não as pessoas. Se a equipe contar as pessoas, a economia dobra.
- **"1 hora para atualizar."** Vale para quem conhece a ferramenta e o componente. Na primeira vez, some o tempo de descobrir como a parte funciona.
- **"O banco não gera dúvida."** Pode ser que ninguém saiba que pode perguntar.

Para saber quais dessas incertezas importam, mude uma de cada vez e veja se a decisão vira.

```svg alt="Quatro barras horizontais que atravessam o zero: mudanças de −1,5 a 3,5; economia de −0,75 a 3,75; atualização de −1,5 a 3; dúvidas de −0,5 a 3" legenda="Cada barra muda um número e mantém os outros. O pedaço vermelho é onde desenhar deixa de valer. Todas têm um."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">saldo do desenho da API, em horas por mês</text><text x="140" y="66" font-size="15" text-anchor="end" fill="#e6edf3">mudanças</text><rect x="169" y="46" width="57" height="28" fill="#fb8b8b"/><rect x="226" y="46" width="133" height="28" fill="#34d399"/><text x="140" y="110" font-size="15" text-anchor="end" fill="#e6edf3">economia</text><rect x="198" y="90" width="28" height="28" fill="#fb8b8b"/><rect x="226" y="90" width="142" height="28" fill="#34d399"/><text x="140" y="154" font-size="15" text-anchor="end" fill="#e6edf3">atualização</text><rect x="169" y="134" width="57" height="28" fill="#fb8b8b"/><rect x="226" y="134" width="114" height="28" fill="#34d399"/><text x="140" y="198" font-size="15" text-anchor="end" fill="#e6edf3">dúvidas</text><rect x="207" y="178" width="19" height="28" fill="#fb8b8b"/><rect x="226" y="178" width="114" height="28" fill="#34d399"/><path d="M226 38V220" stroke="#e6edf3" stroke-width="2.5"/><path d="M283 38V220" stroke="#facc15" stroke-width="2.5" stroke-dasharray="6 5"/><text x="188" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">−1</text><text x="226" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="264" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="302" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="340" y="240" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="200" y="268" font-size="15" text-anchor="middle" fill="#facc15">amarelo: a estimativa da equipe, 1,5</text></svg>
```

| O que muda | De | Até | Saldo no pior caso | Saldo no melhor caso |
|---|---|---|---|---|
| Dúvidas por mês | 12 | 5 | −0,5 h | +3 h |
| Horas poupadas por dúvida | 0,75 | 0,25 | −0,75 h | +3,75 h |
| Mudanças por mês | 1 | 6 | −1,5 h | +3,5 h |
| Horas por atualização | 0,5 | 2 | −1,5 h | +3 h |

As quatro barras cruzam o zero. A escolha da equipe estava certa com os números dela, e não era robusta. O que a sustenta de verdade é a comparação com os outros contêineres: para o portal compensar, a economia por dúvida teria de passar de 6 horas. Essa conclusão nenhuma incerteza razoável derruba. Uma boa apresentação da conta diz as duas coisas: "com certeza não o portal; provavelmente sim a API; reveja em três meses".

## Comparar desenho e código é uma conta de conjuntos
A primeira passada mostrou que contar caixas engana e que comparar nomes resolve. O método tem história e formalização. Gail Murphy, David Notkin e Kevin Sullivan propuseram em 1995 o **modelo de reflexão**. A pessoa escreve o que acredita que existe, com caixas e setas, e escreve também um mapa que diz a qual caixa pertence cada arquivo. A ferramenta extrai as ligações reais do código e devolve três grupos [@murphy1995, p. 2-3]:

- **convergência**: a ligação está no desenho e no código;
- **divergência**: está no código e não no desenho;
- **ausência**: está no desenho e não no código.

Com $D$ para o conjunto de setas desenhadas e $S$ para o das setas do sistema, os três são $D \cap S$, $S \setminus D$ e $D \setminus S$.

::: teorema Contagens iguais não provam nada; diferenças vazias provam tudo
Seja $|D| = |S|$, com conjuntos finitos. Então $|S \setminus D| = |D \setminus S|$, e $D = S$ se e somente se essa quantidade é zero.
:::

::: demonstracao
Vale $|D| = |D \cap S| + |D \setminus S|$ e $|S| = |D \cap S| + |S \setminus D|$. Como $|D| = |S|$, subtraindo, $|D \setminus S| = |S \setminus D|$. Chame esse valor de $k$. Se $D = S$, as diferenças são vazias e $k = 0$. Se $k = 0$, as duas diferenças são vazias, o que diz $D \subseteq S$ e $S \subseteq D$, e portanto $D = S$.
:::

A consequência prática é incômoda. Quando a contagem bate, cada caixa ou seta que sobra vem acompanhada de uma que falta. O número igual é compatível com um desenho todo certo e com um desenho todo errado. O programa abaixo confere setas, e não só caixas:

```python rodar
desenho = {
    ("Entrada", "Regras"),
    ("Entrada", "Repetição"),
    ("Entrada", "Leitor de CSV"),
    ("Regras", "Banco"),
    ("Repetição", "Banco"),
}
sistema = {
    ("Entrada", "Regras"),
    ("Entrada", "Repetição"),
    ("Regras", "Avisos"),
    ("Regras", "Banco"),
    ("Repetição", "Banco"),
}

grupos = {
    "nos dois": desenho & sistema,
    "falta no desenho": sistema - desenho,
    "sobra no desenho": desenho - sistema,
}

print("setas:", len(desenho), "e", len(sistema))
for nome, setas in grupos.items():
    print(nome)
    for de, para in sorted(setas):
        print("  ", de, "->", para)
comum = len(desenho & sistema)
print("acordo:", f"{comum}/{len(desenho | sistema)}")
```

Cinco setas de cada lado, e um aviso que ninguém vê no desenho. O **acordo**, quatro em seis, é a razão entre o que está nos dois e o que está em pelo menos um. Ele serve para acompanhar a tendência de um mês para o outro. Não serve para decidir se o desenho presta, porque uma seta errada no caminho do dinheiro pesa mais que três no caminho do relatório.

```svg alt="Entrada liga-se a Repetição, Regras e, em pontilhado vermelho, ao Leitor CSV. Regras liga-se ao Banco e, em tracejado amarelo, a Avisos. Repetição liga-se ao Banco" legenda="Verde é o que o desenho acertou. Amarelo é o que falta desenhar. Vermelho é o que sobrou de um sistema antigo. São cinco setas de cada lado, e a contagem não avisa."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><path d="M200 56L200.0 95.0" stroke="#34d399" stroke-width="2.5"/><path d="M200 104L204.8 94.1L195.2 94.1z" fill="#34d399"/><path d="M152 56L89.4 98.9" stroke="#34d399" stroke-width="2.5"/><path d="M82 104L92.9 102.3L87.5 94.5z" fill="#34d399"/><path d="M248 56L308.6 98.8" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="3 5"/><path d="M316 104L310.7 94.4L305.1 102.2z" fill="#fb8b8b"/><path d="M200 146L200.0 187.0" stroke="#34d399" stroke-width="2.5"/><path d="M200 196L204.8 186.1L195.2 186.1z" fill="#34d399"/><path d="M82 146L142.7 190.7" stroke="#34d399" stroke-width="2.5"/><path d="M150 196L144.9 186.3L139.2 194.0z" fill="#34d399"/><path d="M248 140L295.8 189.5" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M302 196L298.6 185.5L291.7 192.2z" fill="#facc15"/><rect x="144" y="14" width="112" height="42" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="41" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Entrada</text><rect x="20" y="104" width="112" height="42" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="76" y="131" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Repetição</text><rect x="144" y="104" width="112" height="42" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="200" y="131" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Regras</text><rect x="274" y="104" width="112" height="42" rx="9" fill="#17202c" stroke="#64748b" stroke-width="2.5"/><text x="330" y="131" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Leitor CSV</text><rect x="120" y="196" width="112" height="42" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="176" y="223" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Banco</text><rect x="274" y="196" width="112" height="42" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="330" y="223" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Avisos</text><path d="M24 264H64" stroke="#34d399" stroke-width="3"/><text x="76" y="269" font-size="15" text-anchor="start" fill="#34d399">nos dois</text><path d="M24 288H64" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><text x="76" y="293" font-size="15" text-anchor="start" fill="#facc15">só no sistema: ninguém avisou</text><path d="M24 312H64" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="3 5"/><text x="76" y="317" font-size="15" text-anchor="start" fill="#fb8b8b">só no desenho: já não existe</text></svg>
```

A parte mais subestimada do método é o mapa. Dizer que todo arquivo cujo nome contém certa palavra pertence a certa caixa obriga a equipe a declarar a fronteira de cada componente. No artigo de 1995, uma pessoa experiente em sistemas Unix mapeou assim um trecho de um sistema com cerca de 250 mil linhas e, em uma sessão de uma hora, já corrigia a própria ideia de como ele funcionava [@murphy1995, p. 2-3]. O mapa é também o que falta à maioria dos diagramas de componentes: a figura mostra "Regras", e ninguém sabe quais arquivos são Regras.

## Da lista de arquivos ao recorte, em cinco passos
Falta mostrar como se chega às caixas. A pasta da API de Revisão, inventada, tem 31 arquivos. O caminho até uma figura de quatro componentes é este.

1. **Liste os pontos de entrada da dúvida.** O pedido repetido chega por um só lugar, `receber_pedido`. Todo arquivo que não pode ser alcançado a partir dali está fora. Sobram 17.
2. **Tire o que só transporta ou formata.** Conversão de data, leitura de configuração, estruturas de dados sem regra. Sobram 9.
3. **Agrupe pelo motivo de mudar.** Três arquivos mudam quando a distribuidora altera o que conta como repetição. Dois mudam quando muda o texto do aviso. O motivo comum é a borda do componente.
4. **Escreva a frase de cada grupo.** "Reconhece um pedido que já veio, pela chave do medidor e do mês." Se a frase precisa de "e também", o grupo é dois.
5. **Ponha as setas com verbo e meio.** "Pergunta se já veio, chamada direta". A documentação do C4 pede que todo elemento tenha tipo e descrição curta, que a tecnologia de cada componente apareça e que o rótulo da seta diga mais que "usa" [@c4notation].

| Componente | Frase | Arquivos | Muda quando |
|---|---|---|---|
| Entrada | Recebe o pedido e decide se ele segue | 2 | Muda o formato do pedido |
| Repetição | Reconhece um pedido que já veio | 3 | Muda o que conta como repetido |
| Regras | Decide se a leitura será revista | 2 | A agência muda o critério |
| Avisos | Conta à cliente o que foi decidido | 2 | Muda o texto ou o canal |

A última coluna é a que mais gente esquece, e é a que permite prever o envelhecimento. Se três dos quatro componentes mudam por motivos raros e um muda toda semana, desenhe o interior de tudo menos dele, ou o deixe como caixa fechada com um aviso. O passo 3 também mostra por que duas pessoas chegam a figuras diferentes: agrupar por motivo de mudança pede conhecer a história do código, e não só o texto.

Compare esse trabalho com o de uma ferramenta. Os passos 1 e 2 podem ser automáticos. O 3 pode ser sugerido, olhando quais arquivos mudam juntos no histórico. O 4 pede entender o negócio. É ali que a geração automática costuma falhar.

## A figura de dentro precisa bater com a de fora
Descer um nível cria uma obrigação nova. O diagrama de contêineres mostra a API com certas setas entrando e saindo. O de componentes abre a API. As setas que cruzam a borda têm de ser **as mesmas** nos dois.

Escreva isso com conjuntos. Seja $F$ o conjunto de vizinhos externos que o desenho de contêineres liga à API. Seja $G$ o conjunto de vizinhos externos ligados a algum componente dela. As duas figuras estão em equilíbrio quando $F = G$, no caso em que o desenho de dentro mostra o contêiner inteiro. Quando ele mostra só um recorte, a exigência é mais fraca: $G \subseteq F$. O recorte pode deixar vizinhos de fora, e nunca pode inventar um.

Teste com o caso. O Portal chama a Entrada, e o Banco guarda chaves e decisões. Isso está nos dois níveis. Agora pergunte dos Avisos: eles contam à cliente o que foi decidido. Por onde? Se é por um serviço de mensagens de outra empresa, então $G$ tem um vizinho que o desenho de contêineres não tem. O recorte revelou um erro no nível de cima, e era um erro importante: um fornecedor externo que recebe dados de clientes não aparecia em lugar nenhum.

Essa é uma razão para descer que a conta de horas não captura. Desenhar por dentro audita o desenho de fora. Também é uma razão para não descer em ferramentas que só guardam caixas soltas. A documentação do C4 sugere perguntar se a ferramenta **desenha** ou **modela** [@c4tooling]. Quem desenha tem duas figuras, e o nome do Banco pode mudar em uma e ficar velho na outra. Quem modela guarda cada elemento uma vez e tira dele várias vistas, e a regra do equilíbrio passa a ser conferida pela máquina. Para uma figura só, um desenho em texto ao lado do código já atende. A partir de três ou quatro figuras que repetem os mesmos nomes, o modelo começa a compensar. O número é estimativa desta aula.

## Usinas nucleares resolvem o mesmo problema com três cantos, e não dois
A comparação entre figura e código tem dois lados. Áreas em que um desenho errado pode matar usam três.

O guia da Agência Internacional de Energia Atômica sobre gestão de configuração em usinas liga três coisas: os requisitos do projeto, a instalação física e a informação sobre a instalação, que inclui os desenhos de como ficou construído. A instalação deve estar de acordo com a informação, a informação deve refletir as outras duas, e toda mudança em um canto precisa chegar aos outros [@iaea2003, p. 4]. O mesmo guia relata que um número significativo de ocorrências registradas veio de erros em manter essa correspondência, incluindo diferenças na documentação, e que consertar esses erros dá mais trabalho que manter o controle desde o começo [@iaea2003, p. 1].

O terceiro canto muda a pergunta. Quando a figura e o código discordam, há três consertos possíveis:

1. A figura está atrasada: corrija a figura.
2. O código saiu do combinado: corrija o código.
3. O combinado mudou e ninguém registrou: corrija a decisão, e depois os outros dois.

Ferramentas que geram o desenho a partir do código só enxergam o primeiro caso. Elas apagam a diferença, e com ela a pista de que algo saiu do combinado. Uma usina não aceitaria um sistema que redesenha a planta toda noite conforme os canos que encontrar.

::: limite Quanto dessa disciplina cabe em uma API
Um programa de gestão de configuração nuclear tem gente dedicada, auditoria e procedimento escrito. Copiar isso para a API de Revisão seria absurdo: o próprio guia fala de um setor entre os mais regulados do mundo. O que se aproveita é a pergunta de três cantos, que cabe em uma linha da revisão: "o desenho está atrasado, o código saiu do combinado ou o combinado mudou?".
:::

## O que os experimentos dizem sobre lucrar com o desenho
A conta da equipe supõe que o desenho poupa tempo. Os melhores experimentos sobre o assunto encontraram outra coisa.

Erik Arisholm, Lionel Briand, Siw Hove e Yvan Labiche fizeram dois experimentos controlados, em Oslo e em Ottawa, com estudantes treinados. Metade recebeu código comentado e uma descrição do sistema. A outra metade recebeu também diagramas UML, e tinha de atualizá-los [@arisholm2006, p. 8, 11]. Três resultados importam aqui.

- **Tempo.** Contando as horas gastas para atualizar os diagramas, não houve economia. Nas tarefas mais fáceis de Ottawa, quem tinha diagramas demorou significativamente mais [@arisholm2006, p. 26, 30].
- **Acerto.** Na tarefa mais difícil de cada experimento, quem tinha diagramas acertou mais. Em Ottawa, cerca de 41% das soluções sem diagrama mexeram em algo que não deviam, e nenhuma das soluções com diagrama fez isso [@arisholm2006, p. 30].
- **Quem usa.** Onze estudantes de Ottawa não devolveram os diagramas atualizados. Entrevistados, contaram que tinham voltado ao velho hábito de ler só o código [@arisholm2006, p. 27]. Eles foram retirados da análise da tarefa difícil, o que pode ter favorecido o resultado dos diagramas.

Dzidek, Arisholm e Briand repetiram a ideia com profissionais, um sistema real e mais tempo. O grupo com UML teve 54% mais correção funcional nas mudanças, com $p = 0{,}03$. Gastou 14% mais tempo por causa da atualização, diferença que não foi estatisticamente significativa [@dzidek2008].

| Pergunta | Estudantes, 2006 | Profissionais, 2008 |
|---|---|---|
| Poupa tempo, contando a atualização? | Não | Não foi mostrado; a média foi 14% maior |
| Melhora o acerto? | Sim, na tarefa mais difícil | Sim, 54% em média |
| Ajuda em tarefa fácil? | Não, e custa | O resumo não separa |

Isso muda o argumento de Vera. Ela justificou o desenho pelas horas poupadas. A evidência apoia melhor outra frase: **ele evita erro em mudança difícil**. São moedas diferentes. Uma mudança errada na regra do pedido repetido gera leitura duplicada e conta de luz errada na casa de alguém, e isso não aparece na coluna de horas.

::: limite Até onde esses experimentos chegam
Os diagramas eram de casos de uso, de sequência e de classes, e não de componentes do C4. Eles estavam certos no início, porque os pesquisadores os prepararam. Os sistemas de 2006 eram pequenos: um caixa eletrônico e uma máquina de vendas. Do estudo de 2008, esta aula leu o resumo. Nenhum dos dois mediu o que acontece quando o diagrama já chega desatualizado, que é o caso comum.
:::

# quebre
## O desenho detalhado de 43 páginas que ninguém conseguiu ler
A pesquisa sueca sobre o sistema de redes para veículos começou com outro plano. A dupla queria comparar a arquitetura documentada com a implementada, e a empresa entregou um documento de 43 páginas. Boa parte não se aplicava ao produto em questão. O texto era tão detalhado que não dava visão geral, e a comparação foi abandonada [@benjaminsson2021, p. 48].

As quatro pessoas entrevistadas contaram o que fizeram com o documento. Uma não leu. Outra trabalhava ali desde antes de ele existir. Outra tentou ler ao chegar e achou muito difícil. A quarta aprendeu mexendo no sistema e perguntando a quem sabia [@benjaminsson2021, p. 49].

Uma delas fez o diagnóstico que esta aula tenta quantificar. Documentação em dia ajudaria, mas mantê-la assim daria trabalho demais. Melhor seria um resumo bem abstrato, porque envelhece menos. E um documento detalhado e velho é pior que nenhum, porque dá falsa segurança: as pessoas o consultam em vez de olhar o código [@benjaminsson2021, p. 49]. É o teorema da exatidão mínima, dito por quem o viveu.

O caso mostra ainda um custo que a conta não tem. A empresa pagou para escrever 43 páginas, e o conhecimento continuou na cabeça de poucas pessoas. Quando uma delas saiu, sobraram trechos que a equipe tratava como caixa fechada: funcionavam, e ninguém mais sabia como [@benjaminsson2021, p. 42].

## Quando dois níveis de zoom discordam, a diferença é o aviso
Em janeiro de 2013, um navio de varredura de minas da Marinha dos Estados Unidos encalhou no recife de Tubbataha, nas Filipinas, uma área protegida. O navio se perdeu. O caso interessa aqui porque a equipe tinha **dois mapas do mesmo lugar, em níveis de detalhe diferentes**, e eles discordavam.

A carta geral, de área grande, mostrava a rota passando sobre o recife. A carta costeira, mais detalhada, mostrava folga de algumas milhas. O comando sabia da diferença, seguiu a detalhada e explicou depois que cartas gerais são imprecisas, como todos sabem. Era a detalhada que estava errada. O navio encalhou quase no ponto exato que a carta geral indicava. O relatório da Marinha aponta que comparar as duas era obrigatório e não foi feito [@militarytimes2013].

O erro da carta tinha vindo de uma imagem de satélite defeituosa, e deslocava o recife em cerca de oito milhas. A tripulação também não deu atenção aos faróis do recife [@nextgov2013].

O paralelo com o C4 é desta aula, e tem três partes.

- **Mais detalhe parece mais verdade.** O diagrama de componentes tem mais caixas e nomes reais, e por isso convence mais que o de contêineres. Detalhe e exatidão são qualidades separadas.
- **A discordância é a informação mais valiosa que os dois mapas têm.** Se o desenho de contêineres diz que só a API escreve no banco, e o de componentes mostra outra escrita, alguém precisa olhar o código antes de escolher um lado.
- **O farol existe.** No sistema, ele é o código em execução: os registros, as ligações abertas, o que os testes mostram.

O caso não prova nada sobre software. Um navio e um diagrama têm custos de erro muito diferentes. Ele mostra, com consequência real, o formato do engano: ninguém ali estava sem mapa.

## Um erro na documentação não faz barulho, e por isso dura anos
Código errado quebra um teste ou derruba um serviço. Desenho errado não faz nada. Wen Siang Tan, Markus Wagner e Christoph Treude mediram esse silêncio em projetos abertos. Eles procuraram, em arquivos de apresentação e páginas de wiki, nomes de elementos do código que já não existiam no código.

Entre os projetos mais populares, 28,9% tinham pelo menos um documento com referência morta no dia da medida. Na história inteira, 82,3% passaram por isso em algum momento. As referências mortas estavam lá havia 4,7 anos, em média [@tan2023, p. 12-13].

Esse número é um **piso**. O método só pega o caso mais grosseiro, o de um nome que sumiu. Uma seta invertida, uma responsabilidade que mudou de lugar ou um componente novo que ninguém desenhou passam sem ser vistos. Um diagrama tem todos esses modos de errar.

Há um detalhe animador. Dos projetos abertos que receberam o aviso, alguns corrigiram a documentação [@tan2023, p. 1]. O problema, em parte, era ninguém saber. Isso combina com a sugestão da primeira passada: comparar nomes a cada publicação custa minutos e transforma silêncio em aviso.

## O modelo que nasce no começo e para no começo
Um padrão aparece quando se olham muitos projetos ao longo do tempo. Regina Hebig, Michel Chaudron e colegas examinaram um décimo dos projetos do GitHub, 1,24 milhão, e acharam 21.316 diagramas UML em 3.295 deles. Criar e atualizar os modelos acontecia, na maior parte das vezes, em uma fase muito curta no começo do projeto [@hebig2016].

O achado tem duas leituras, e as duas são úteis. A pessimista: a equipe desenhou, começou a programar e nunca mais voltou. A generosa: o modelo serviu para pensar, cumpriu o papel e foi abandonado de propósito. O que faz mal é a terceira situação, em que ele cumpriu o papel e continuou na pasta principal, sem data, parecendo atual.

O remédio é barato e pouco usado. Quando o desenho termina o trabalho, mude o título para "Como imaginávamos em março de 2024" e tire-o do índice. Ele vira história, e história não precisa ser atualizada.

## Às vezes o desenho está certo, e quem está errado é o sistema
Quando figura e código divergem, o reflexo é atualizar a figura. João Brunet, em tese na Universidade Federal de Campina Grande, acompanhou mais de 3 mil violações de arquitetura em quatro sistemas abertos e viu por que esse reflexo é arriscado.

As equipes sabiam das violações e consertavam muitas. Mesmo assim, o total crescia com o tempo. Poucas partes concentravam a maioria dos problemas. E uma parcela dos consertos se desfazia: a violação voltava em uma versão posterior [@brunet2014, p. 5]. Essa parcela variou muito, de 11% no ArgoUML a 94% no Ant [@brunet2014, p. 43]. Ele sugere, entre as causas possíveis, a perda da consciência da arquitetura e modelos mentais diferentes entre as pessoas [@brunet2014, p. 45].

Se o desenho for refeito a partir do código toda noite, a violação de terça aparece na quarta como arquitetura oficial. A pista some. Para que um desenho gerado ajude, ele precisa ser comparado com a intenção, e a intenção precisa estar escrita em algum lugar. A tese de Ricardo Terra, na Universidade Federal de Minas Gerais, dá um passo a mais: recomenda como consertar cada violação. Em um sistema de atendimento de 728 mil linhas de uma operadora de telefonia, o arquiteto considerou corretas as recomendações para 632 de 787 violações, cerca de 80% [@terra2013]. Uma em cinco ainda pediu julgamento humano.

::: debate Tolerar ou zerar a diferença?
Uma escola quer diferença zero, com a publicação barrada se o código sair do desenho. Outra lembra que algumas violações são exceções aceitas. No Eclipse, Brunet encontrou uma versão em que 226 de 229 violações registradas não foram tratadas ou eram exceções [@brunet2014, p. 64]. Barrar tudo teria parado o projeto por coisas que a equipe já tinha aceitado. A posição desta aula: diferença zero só no recorte que responde a uma dúvida cara, e lista de exceções com dono e prazo no resto, como em [aula:dividaregistro].
:::

## Gerar o desenho do código devolve as caixas e perde o assunto
O autor do C4 aponta a geração automática como resposta ao envelhecimento, e para o nível de componentes sugere análise estática do código [@c4diagramfaq]. A dificuldade é decidir o que é um componente quando o código não diz.

A pesquisa sobre recuperação de arquitetura tenta isso há décadas. Joshua Garcia, Igor Ivkovic e Nenad Medvidovic compararam seis técnicas com oito arquiteturas verificadas por especialistas. Duas se saíram melhor que as outras, e mesmo a melhor teve exatidão que os autores chamam de surpreendentemente baixa [@garcia2013]. Thibaud Lutellier e colegas refizeram a comparação com nove técnicas e dependências mais precisas. A qualidade da entrada fez grande diferença, e a conclusão continuou a mesma: são necessárias técnicas mais exatas. Um dado diz tudo sobre a dificuldade: para saber qual era a arquitetura correta do navegador Chromium, foram dois anos de trabalho com quem o desenvolve [@lutellier2018].

Os modelos de linguagem mudaram a aparência do resultado mais que a substância. Miryala Sathvika e colegas geraram 4.137 visões de arquitetura a partir de 340 repositórios. Os diagramas saíram válidos. O defeito constante foi de **granularidade**: os modelos descreveram o código em vez de subir ao nível da arquitetura. A melhor abordagem acertou o nível de detalhe na metade dos casos [@sathvika2026, p. 1]. Ahmad Hatahet, Christoph Knieke e Andreas Rausch usaram um modelo para escolher as classes que importam e montar o diagrama de componentes; nos comportamentos mais complexos, o resultado teve falhas de lógica, e exemplos do próprio domínio ajudaram bastante [@hatahet2025, p. 7-9].

O estudo de Marco De Luca e colegas mostra como isso chega a quem usa. Vinte e duas pessoas avaliaram a documentação gerada para repositórios em que elas mesmas tinham trabalhado. Acharam o conjunto útil e em geral correto. O defeito mais citado, com 32 menções, foram erros nos diagramas [@deluca2026, p. 1, 9]. Essas pessoas podiam perceber o erro, porque conheciam o código. Otávio, na primeira semana, não poderia.

O próprio site do C4 é cauteloso com a moda. Diz que a maioria dos diagramas gerados por inteligência artificial repete os defeitos dos feitos à mão e recomenda que a máquina escreva em um modelo com regras, em vez de desenhar caixas soltas [@c4ai].

::: exemplo O que a máquina sabe e o que ela não sabe, na API de Revisão
**Sabe:** que `Entrada` chama `Repetição`; que `Leitor de CSV` não existe mais; que `Avisos` nasceu em março.

**Não sabe:** que a Repetição existe por causa de uma semana ruim em que clientes receberam duas contas; que Avisos é provisório; que a pergunta de Ana é sobre prazo, e não sobre código.

**Pode inventar:** uma frase bem escrita e errada sobre qualquer um dos três.
:::

## Uma figura gerada ganha crédito que ninguém conferiu
O risco final é humano. **Viés de automação** é a tendência de confiar demais no que uma máquina propõe. A revisão sistemática de Kate Goddard, Abdul Roudsari e Jeremy Wyatt selecionou 74 estudos, com foco em saúde. Carga de trabalho, complexidade e pressa aumentam a dependência. Treinar, lembrar que a responsabilidade é da pessoa e mostrar o grau de confiança do sistema a reduzem [@goddard2012].

Um diagrama gerado às três da manhã, com data de hoje no rodapé, reúne as piores condições: quem lê está cansado, o assunto é complexo e a data promete exatidão. A defesa cabe em duas linhas no rodapé. A primeira diz de onde a figura veio e o que ela não vê: "gerada das dependências em 29/12; não mostra chamadas por fila nem o motivo de cada parte". A segunda diz quem conferiu o significado, e quando.

## Quem perde quando a conta decide
A conta da primeira passada é útil e tem um viés. Ela mede dúvidas **registradas**. Quem escreve pergunta em canal público costuma ter segurança para isso. Gente nova, terceirizada, quem trabalha em outro fuso ou quem já foi ridicularizado por perguntar aparece menos na contagem. Um contêiner "sem dúvidas" pode ser um contêiner sobre o qual as pessoas desistiram de perguntar.

Ela também decide sem dizer quem paga. Ficou com Otávio, o mais novo, cuidar da figura três horas por mês. Pode ser um ótimo jeito de aprender. Pode ser o trabalho invisível que ninguém mais quis, e que não vai aparecer na avaliação dele. O combinado precisa ter prazo e reconhecimento.

Por fim, o desenho de componentes pode virar instrumento de controle. Quando a figura é exigida para aprovar uma entrega, as pessoas aprendem a produzir figuras que passam. Na Grundfos, houve quem chamasse o método de elefante branco e quem dissesse que fazia os dois níveis de cima só porque era exigido [@jongeling2025, p. 14]. Medalhas de ouro, prata e bronze foram usadas ali para incentivar a cobertura [@jongeling2025, p. 6]. Incentivo assim aumenta a quantidade. Se ele aumenta o uso, o relato não diz.

## "Está tudo no código" pode ser uma resposta técnica, ou um pedido de garantia
Desenhar o interior de um contêiner exige alguém que o conheça. Às vezes é uma pessoa só, e o pedido chega a ela em má hora. A cena é composta e fictícia.

Uma seguradora de barcos calcula preços em um programa chamado Cotação. Fabiano, novo na liderança técnica, abre o histórico: nos últimos dois anos, 7 dos 9 componentes só foram mudados por Leocádia, que está ali há onze. Ele escreve a ela, com cópia para o time:

*"Preciso do diagrama de componentes da Cotação até sexta."*

*"Está tudo no código"*, responde ela.

Na sexta, nada. Na outra semana ela manda uma figura com três caixas: Entrada, Cálculo, Saída. Está certa, e não ajuda ninguém.

### O que Fabiano não sabia
Quinze dias antes, a empresa assinara com uma consultoria um projeto chamado "nova Cotação". A notícia saiu no boletim interno. Ninguém falou com Leocádia. O pedido do novo líder foi a primeira vez que alguém quis saber como a Cotação funciona. Ela somou as duas coisas.

Há pelo menos três leituras da resposta dela, e as três cabem nos fatos.

- **Ela tem razão técnica.** O próprio autor do C4 não recomenda manter este nível. Nove caixas que mudam toda semana dão um desenho morto em um mês.
- **Ela está sem tempo.** É a única pessoa que conserta o que quebra.
- **Ela está se protegendo.** Entregar o mapa do que só você sabe, na semana em que contrataram gente para refazer o seu trabalho, parece assinar o próprio aviso.

Catherine Connelly e colegas deram nome à terceira, **esconder conhecimento**: negar ou contornar o que alguém pediu. Encontraram três formas. Dar uma resposta evasiva, justificar por que não pode contar e fingir que não sabe. A desconfiança anunciava as três [@connelly2011]. A figura de três caixas pode ser a primeira forma. Pode ser só pressa. **O estudo dá nome ao comportamento, e não autoriza ninguém a carimbar uma colega.**

Uma metanálise de 2025 reuniu 248 estudos. Esconder conhecimento andou junto com liderança destrutiva (0,41) e, no sentido oposto, com liderança que inspira mudança (−0,34). Com a liderança focada em tarefa e prazo, o resultado ficou inconclusivo [@shen2025, p. 11]. São correlações: não dizem o que causou o quê. Para Fabiano, a pista é que cobrar a sexta-feira com mais força ataca o ponto errado.

### Três maneiras de conseguir a figura
Extrair o desenho do código com uma ferramenta dá as nove caixas em uma tarde e não toca em ninguém. Vem sem os motivos, e Leocádia entende que foi contornada. Pedir à diretoria que mande dá um diagrama completo, escrito por quem quer entregar o mínimo. A terceira é lenta: descobrir o que a consultoria significa, contar a ela e só depois falar em desenho.

Fabiano pergunta ao diretor. A resposta é honesta e ruim: "não decidimos o que acontece com a equipe da Cotação". Ele procura Leocádia, desta vez sem cópia para ninguém.

"Errei no pedido e no momento. Eu não sabia do contrato quando escrevi. Perguntei o que acontece com você, e a resposta é que não está decidido. Pedi uma data, e ele me deu o dia 30. Não posso garantir o resultado. O que eu queria com o diagrama é que o plantão não dependa de você em feriado. Não quero as nove caixas. Quero o caminho que mais acorda gente. Topa me contar, e eu desenho?"

Ela topa uma parte. Conta o caminho do desconto por temporada, em quarenta minutos, e Fabiano desenha quatro caixas. No fim, ela diz: "o resto, depois do dia 30". **Ele aceita.** O custo é real: por três semanas, a empresa continua dependendo de uma pessoa, agora sabendo disso. No registro, os motivos levam o nome dela, e ela confere cada frase.

Será que ele devia ter insistido? Se a Cotação guardasse um risco grave, como um cálculo que cobra errado, sim: isso não espera o dia 30, e o argumento é o cliente, e não o diagrama. O que se deve a quem concentra conhecimento, e o que a organização deve a si mesma, está em [aula:pessoachave].

::: exercicio Reescreva o pedido
Um colega é o único que entende o módulo de comissões. Há boatos de que a área será vendida. Você precisa que outra pessoa consiga atender uma falha nele. Escreva a primeira mensagem, em até seis frases.
:::
::: solucao
Uma versão: "Nando, posso te tomar meia hora nesta semana? O motivo: se a comissão falhar quando você estiver de folga, hoje ninguém consegue atender. Sei dos boatos sobre a venda e não tenho informação que você não tenha; perguntei à Cíntia e te conto o que ela responder, mesmo que seja 'não sei'. Não estou pedindo o módulo inteiro, só o que fazer nas duas falhas mais comuns. Eu escrevo e você corrige. Se preferir esperar a resposta da Cíntia, me diz o que não pode esperar."

**Correção, de 0 a 5.** Dá o motivo verdadeiro (1). Fala do boato sem negar nem confirmar o que não sabe (1). Pede um recorte, ligado a uma falha (1). Põe em você o trabalho de escrever (1). Deixa espaço para recusar ou adiar, com o risco à vista (1). Elogiar para amolecer, ou insinuar que colaborar protege o emprego, zera a questão.
:::

**Um degrau acima.** Quem é principal não mede o risco pela resposta de Leocádia. Mede pelo histórico, que já mostrava 7 em 9 havia dois anos, sem que ninguém pedisse nada. O diretor assinou um contrato com prazo, preço e multa, e nenhuma linha sobre quem conhece o que será refeito. A consultoria vai precisar dela na primeira semana. Ele criou o silêncio que atrasará o projeto dele, e é provável que o relatório chame isso de resistência.

# agora
## Antes de desenhar, tente três remédios mais baratos
Um diagrama é o remédio mais caro da prateleira, porque cobra todo mês. Quando uma dúvida se repete, passe por esta ordem e pare no primeiro que resolver.

1. **Mude o nome.** Se a dúvida é "o que isto faz?", o nome falhou. O caso do roteador mostra que um nome vencido engana até quem trabalha ali. A mudança chega a todos que leem o código, e não envelhece.
2. **Escreva uma frase no lugar onde se procura.** "Pedidos repetidos são reconhecidos em `Repeticao`, pela chave do medidor e do mês", no começo do arquivo que as pessoas abrem. Serve quando a resposta é um endereço.
3. **Conte a ordem uma vez.** Se a dúvida é "o que vem depois?", o que falta é uma sequência de passos. É um diagrama dinâmico, em [aula:c4din], e ele pode ser do nível de contêineres.
4. **Desenhe os componentes do recorte.** Serve quando a resposta é **como três ou mais partes dividem uma responsabilidade**, e a pergunta volta.

A ordem é desta aula. Ela segue o custo de manter: o nome não custa nada por mês, a frase quase nada, a sequência um pouco e o desenho estrutural mais.

## Meia hora na segunda-feira
1. **Dez minutos.** Abra as mensagens do último mês e marque as dúvidas sobre o interior de cada contêiner. Se nenhuma se repete, pare aqui. Você acabou de economizar um diagrama.
2. **Cinco minutos.** Escreva a dúvida mais repetida como pergunta, com ponto de interrogação. Ela será o título de trabalho da figura.
3. **Cinco minutos.** Liste as partes que participam da resposta, com uma frase cada. Se não souber a frase, você achou com quem precisa conversar.
4. **Cinco minutos.** Diga quanto custa a alguém acreditar em uma resposta errada: minutos, uma noite, dinheiro de cliente, segurança de alguém. Isso define a exatidão que a figura precisa ter.
5. **Cinco minutos.** Escolha quem confere, o que dispara a conferência e a condição para apagar a figura.

Só então abra a ferramenta de desenho.

## A ficha que acompanha a figura, preenchida
A ficha vale mais que o capricho das caixas. É ela que permite a um desconhecido decidir quanto confiar.

| Campo | API de Revisão, caminho do pedido repetido |
|---|---|
| Pergunta | O que acontece quando um pedido de revisão chega repetido? |
| Quem pergunta | Atendimento e quem entra na equipe |
| Mostra | Entrada, Regras, Repetição, Avisos e o Banco de Leituras |
| Não mostra | Autenticação, relatórios, chamadas de administração |
| Origem | Setas tiradas do código; frases escritas por Otávio e lidas por Ana |
| Um erro custa | Até uma noite de investigação e um aviso duplicado ao cliente |
| Confere | Otávio, até junho; depois, rodízio |
| Dispara a conferência | Toda mudança nas pastas `entrada`, `regras`, `repeticao` e `avisos` |
| Conferida em | 29 de dezembro de 2026, com a versão 4.12 |
| Apagar quando | Passar dois meses sem ninguém citar a figura |
| Decisão relacionada | O registro que explica por que a Repetição é separada |

O campo "Dispara a conferência" é o mais importante. Ele troca a memória de Otávio por um evento. Muitas equipes fazem isso com uma linha automática na revisão de código: se um arquivo dessas pastas mudou e a figura não, aparece a pergunta "a figura continua certa?". A resposta pode ser sim. O que importa é alguém ter respondido. O dono e a data de cada documento são assunto de [aula:docviva].

## Exercícios
::: exercicio Aquecimento: rascunho ou promessa?
Classifique e justifique: (a) foto do quadro branco enviada no grupo depois da reunião; (b) a mesma foto na página "Arquitetura" da empresa; (c) diagrama gerado toda noite, sem dono; (d) desenho anexado a um registro de decisão de 2024.
:::

::: solucao
(a) Rascunho: serve à conversa e morre com ela. (b) Virou promessa sem ninguém decidir. Ou ganha dono e data, ou sai da página. (c) Promessa parcial: a estrutura está em dia e o significado não tem responsável. O rodapé deve dizer isso. (d) Retrato datado. Ele descreve o que se sabia em 2024 e **não** deve ser atualizado, porque perderia o valor de registro. O critério é o que o leitor tem direito de supor.
:::

::: exercicio Conta: quando o portal compensaria?
O portal tem 1 dúvida e 6 mudanças por mês, com 1 hora por atualização. (a) Quantas horas cada dúvida precisaria poupar para o desenho empatar, sem erros? (b) Se a dúvida pouparia meia hora, que fração das mudanças poderia tocar o recorte?
:::

::: solucao
(a) $1 \times s = 6 \times 1$, logo $s = 6$ horas por dúvida. (b) $1 \times 0{,}5 \ge r \times 6 \times 1$, logo $r \le 1/12$, cerca de 8%. Uma em cada doze mudanças. Um recorte assim no portal existe, por exemplo o fluxo de acesso, que quase não muda. A resposta "o portal não merece" vale para o portal inteiro.
:::

::: exercicio Exatidão mínima com três resultados
Suponha que a figura possa estar certa (probabilidade $p$, poupa $s$), errada e percebida (probabilidade $d$, custa $u$, com $u < w$) ou errada e não percebida (custa $w$). Encontre a condição para compensar e explique o papel da data no rodapé.
:::

::: solucao
O ganho médio é $p\,s - d\,u - (1-p-d)\,w$. Ele é positivo quando $p\,s + d\,(w-u) > (1-p)\,w$. Dividindo o caso: aumentar $d$ com $p$ fixo melhora o ganho em $w-u$ por unidade. A data, a origem e o que a figura não mostra não a tornam mais certa. Eles aumentam $d$, a chance de o leitor **perceber** que não deve confiar. Por isso o rodapé tem valor mesmo em um desenho que ninguém atualiza.
:::

::: exercicio Prova: retirar uma caixa nunca encurta a vida do desenho
Uma figura tem $n$ elementos. O elemento $i$ fica errado depois de um tempo exponencial de taxa $\mu_i$, de modo independente. Mostre que o tempo médio até o primeiro erro é $1/\sum_i \mu_i$ e que retirar um elemento nunca diminui esse tempo. Quando a independência falha, o que muda?
:::

::: solucao
A figura está toda certa em $t$ quando nenhum elemento errou, o que tem probabilidade $\prod_i e^{-\mu_i t} = e^{-t\sum_i \mu_i}$. Essa é a cauda de uma exponencial de taxa $M = \sum_i \mu_i$, cuja média é $\int_0^\infty e^{-Mt}\,dt = 1/M$. Retirar o elemento $j$ troca $M$ por $M - \mu_j \le M$, e a média não diminui.

Sem independência, elementos que mudam juntos contam como um só. Se três caixas são sempre alteradas na mesma reorganização, tirar duas quase não alonga a vida. O ganho vem de tirar o que muda **por outro motivo**. É o critério de Parnas aplicado ao desenho: ponha na mesma figura o que muda junto.

Com taxa de 2% ao mês por elemento, uma figura de 12 elementos dura em média 4,2 meses até o primeiro erro. Uma de 4 elementos dura 12,5 meses.
:::

::: exercicio Crítica: leia o experimento
Uma colega apresenta: "está provado que diagrama aumenta a correção em 54%, então vamos exigir diagrama de componentes de todos os contêineres". Aponte quatro passos que faltam entre o estudo e a conclusão.
:::

::: solucao
(1) O estudo usou diagramas UML mantidos durante a tarefa, e não diagramas de componentes do C4. (2) O efeito é uma média em tarefas de manutenção; os experimentos anteriores acharam ganho na tarefa difícil e custo nas fáceis, então "todos os contêineres" não segue. (3) Os participantes receberam diagramas certos; a exigência vai produzir diagramas que envelhecem. (4) Um experimento com profissionais dá uma estimativa com incerteza larga, e o valor $p = 0{,}03$ não diz que o efeito é de 54% na empresa dela. Uma conclusão que cabe nos dados: "vale testar diagramas mantidos nas partes em que erramos mudanças difíceis".
:::

## Um caso de qualificação: o motor de tarifas
Tudo inventado. A Luz do Cerrado tem um contêiner chamado Tarifas. Ele calcula a conta de 800 mil casas. Você recebe quatro informações.

1. Em três meses, houve **2 dúvidas** registradas sobre o interior dele. As duas vieram da mesma pessoa.
2. Só **uma pessoa**, Célia, faz mudanças ali. Ela se aposenta em oito meses.
3. Houve **5 mudanças** em um ano, todas por alteração de regra da agência reguladora. Uma saiu errada e gerou 11 mil contas refeitas.
4. Existe um diagrama de componentes de 2022, com 23 caixas. Célia diz que "está quase certo". Uma comparação automática acha 19 nomes em comum, 4 sobrando no desenho e 6 faltando.

A diretoria pede uma recomendação de uma página: atualizar o diagrama, gerar outro, apagar ou não fazer nada?

::: solucao Uma resposta defensável, com o que ela arrisca
**A conta de dúvidas diz "não desenhe", e ela está errada aqui.** Duas perguntas em três meses poupariam uma hora. A contagem é baixa porque ninguém além de Célia mexe no contêiner. O risco está em uma pessoa só, e não nas dúvidas de hoje. Pessoa-chave é assunto de [aula:pessoachave].

**O desenho de 2022 não passa na exatidão mínima.** O acordo de nomes é $19/(19+4+6) = 19/29$, ou 66%. Um erro em Tarifas custou 11 mil contas refeitas. Se um engano custa muito mais que um acerto poupa, 66% é pouco. "Quase certo" é o estado mais perigoso, porque convence. A figura deve sair do lugar oficial hoje, com um aviso.

**Gerar outro ajuda na estrutura e não captura o que vai embora com Célia.** O que falta é por que cada regra está onde está.

**Recomendação.** (a) Retirar a figura antiga e marcá-la como histórica. (b) Escolher um recorte: o caminho de uma alteração de regra da agência, que é a única mudança que acontece. (c) Uma segunda pessoa faz a próxima alteração, com Célia ao lado, e desenha o recorte enquanto faz. (d) Quem confere o desenho é quem não o fez, tentando prever onde mexer na alteração seguinte. (e) Rever em seis meses, antes da aposentadoria.

**O que essa resposta arrisca.** Se não houver mudança de regra em oito meses, o treino não acontece. Por isso convém ensaiar com uma alteração passada. E o recorte deixa 23 caixas menos sete ou oito sem explicação.

**Outra resposta defensável** é investir em testes que descrevam as regras, e não em desenho nenhum. Ela é mais forte se as regras forem muitas e parecidas, e mais fraca para ensinar a visão geral a quem chega.

**Critérios de correção.** Percebe que a contagem de dúvidas é enganosa (3 pontos). Usa o custo do erro para julgar os 66% (2). Separa estrutura de motivo (2). Propõe um recorte, e não o contêiner (2). Diz o que faria mudar de ideia (1). Perde ponto quem recomenda "atualizar o diagrama" sem dizer quem, quando e como se confere.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Um diagrama de componentes desatualizado faz as pessoas errarem mais que nenhum diagrama?

**Por que importa.** Os experimentos desta aula compararam diagrama certo com nenhum. O caso comum é o terceiro, e não encontramos nesta busca um experimento que o medisse no nível de componentes.

**Método.** Um sistema aberto pequeno, com quatro tarefas de localizar e alterar. Quatro grupos sorteados: sem diagrama, diagrama certo, diagrama com duas setas erradas, e o mesmo diagrama errado com data e origem no rodapé. Meça acerto, tempo e confiança declarada. Registre a análise planejada antes de coletar.

**Dado.** Com 25 pessoas por grupo dá para ver efeitos grandes, e efeitos pequenos vão passar sem ser vistos. Diga isso no texto.

**Ameaças à validade.** Estudantes não são a equipe que mantém. As setas erradas são escolhidas por quem pesquisa; sorteie quais. Quem recebe um diagrama em um experimento supõe que ele está certo, mais do que faria no trabalho.

**O que faria mudar de conselho.** Se o grupo com desenho errado empatar com o grupo sem desenho, o medo de Vera é menor do que esta aula supõe, e a exatidão mínima deve ser recalculada com um $w$ menor.

# lembrar
## O que está firme, o que é razoável e o que é costume
| Afirmação | De onde vem | Quanto confiar |
|---|---|---|
| Diagramas ajudam a acertar mudanças difíceis | Dois estudos com experimentos controlados, um deles com profissionais | Bom, para UML mantida; não testado para C4 |
| Diagramas poupam tempo | Os mesmos estudos | Não foi mostrado quando se conta a atualização |
| Documentação fica desatualizada por anos | Medida em mais de 3 mil projetos abertos | Bom; o número é um piso |
| Desenho parcial e velho ainda serve | Questionário com 48 pessoas, 2002 | Opinião, coerente com o modelo desta aula |
| O nível de componentes é opcional | Documentação do autor do C4 | Conselho de especialista |
| Gerar do código resolve | Comparações de técnicas e estudos de 2025 e 2026 | Resolve a estrutura; falha no nível de detalhe e no motivo |
| Até sete ou oito caixas por figura | Costume | Fraco; use como alerta |

## O que ainda se discute
**O desenho é documentação ou é conversa?** Quem o vê como conversa aceita que ele morra em uma semana. Quem o vê como documentação quer teste automático. Baltes e Diehl mostram que os dois usos existem e que o mesmo desenho costuma passar de um a outro [@baltes2014, p. 6, 9]. A briga some quando a equipe diz, em cada figura, qual dos dois ela é.

**O código é suficiente?** A pesquisa de Brasília põe o código no topo, com folga. Muita gente conclui que o resto é luxo. Só que o código responde "o que acontece" e raramente "por que está separado assim". E quem não lê código também faz perguntas. No caso da aula, metade do público da figura é Ana.

**Quem deve arcar com o custo?** O benefício do desenho cai sobre quem chega, e o custo sobre quem já sabe. Enquanto a conta for feita por quem já sabe, ela tende a dar negativo. É um problema de distribuição, e não de método.

## Três perguntas em aberto
- **Quanto custa um desenho errado?** O modelo inteiro depende de $w$, e quase ninguém o mede. Um caminho é o diário de investigação: quem resolve incidentes anota quando um documento o levou ao lugar errado e quanto tempo perdeu. Ameaça: a pessoa só anota os enganos que percebeu.
- **O nível de detalhe se aprende?** O estudo de Sathvika e colegas aponta a granularidade como o defeito persistente das visões geradas [@sathvika2026, p. 1]. Falta saber se dar à máquina a definição de componente da empresa, como a da Grundfos, reduz esse defeito.
- **Um desenho que responde bem apaga a prova do próprio valor?** Se as dúvidas somem, a medida cai. Um estudo que retire a figura por sorteio, em equipes diferentes, separaria "não é mais preciso" de "está funcionando".

## O que faria esta aula mudar de conselho
Se surgir um experimento mostrando que desenho desatualizado não prejudica, a preocupação com exatidão perde força, e vale desenhar mais. Se as ferramentas passarem a acertar o nível de detalhe e a guardar o motivo escrito por gente, o custo de manter cai, e outros contêineres passam a valer. Se a sua equipe não muda o contêiner, a conta de envelhecimento não se aplica: desenhe uma vez e guarde.

## Quatro frases para levar
1. A pergunta vem antes do desenho, e tem ponto de interrogação.
2. O recorte pequeno não é preguiça: ele dura mais.
3. Um desenho quase certo é perigoso na medida do preço de acreditar nele.
4. Quando a figura e o sistema discordam, há três suspeitos: a figura, o sistema e o combinado.
