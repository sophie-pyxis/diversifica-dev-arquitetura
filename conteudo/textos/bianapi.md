# ideia
## Um verbo controlado diz que tipo de pedido é aquele
A primeira passada tratou os action terms como uma lista de verbos. Vale dizer agora o que cada verbo **faz** dentro do modelo, porque a confusão mais cara nasce de esperar dele o que ele não promete.

O guia de 2020 do BIAN apresenta os termos como um conjunto geral, pensado para não ter sobreposição e para cobrir juntos os principais tipos de troca que um domínio aceita [@bianguia, p. 36]. São rótulos de **finalidade**. "Initiate" diz que o pedido faz nascer um registro. "Exchange" diz que alguém responde a uma pergunta do trabalho em curso, por exemplo aceitando ou recusando. Nenhum dos dois diz como a mensagem viaja, quanto tempo leva ou o que acontece se ela chegar duas vezes.

::: definicao Operação de serviço, nesta aula
Um trio: o **domínio** que atende, o **verbo** que diz a finalidade e a **parte do registro** a que o pedido se refere. Quando a parte não aparece, o pedido vale para o registro inteiro. O trio diz **a quem pedir, o quê e sobre o quê**. Ele deixa em branco **como, quando e com que garantia**.
:::

O registro e as suas partes são assunto de [aula:registrocontrole], e o domínio por dentro é de [aula:sd]. Aqui interessa o trio inteiro, visto por quem precisa ligar uma ação do banco a ele.

O guia lista 17 verbos em quatro grupos [@bianguia, p. 36-37]. Nos arquivos publicados da versão 14.0, contamos quantos são de fato usados.

| Grupo | Verbos usados nos arquivos | Operações | Parte do total |
|---|---|---|---|
| Fazer nascer um registro | Create, Initiate, Register, Evaluate, Provide | 687 | 15% |
| Agir sobre um registro que existe | Update, Control, Exchange, Capture, Execute, Request, Grant | 2.664 | 58% |
| Ler ou receber avisos | Retrieve, Notify | 1.228 | 27% |
| Controlar o domínio como um todo | Activate | 1 | menos de 0,1% |

A contagem é desta aula, feita em 30 de dezembro de 2026 sobre os 258 arquivos REST da versão 14.0 no repositório público [@bianrepo]. São 4.580 operações. Dois verbos do guia, Configure e Feedback, não aparecem nenhuma vez. Activate aparece uma. O grupo que controla o domínio inteiro existe na teoria e quase sumiu dos contratos.

Isso já rende uma regra de trabalho. **O guia explica o vocabulário; o arquivo diz o que está oferecido.** Os dois têm seis anos de distância, e nem sempre concordam. O guia avisa que Notify não era usado no mapeamento para REST [@bianguia, p. 55]. Na 14.0, ele tem 247 operações.

## Cinco versões, quase os mesmos verbos
Um vocabulário só economiza conversa se ficar parado tempo suficiente. Contamos os verbos nas cinco versões publicadas no repositório [@bianrepo].

| Versão | Operações | Agir: Control | Agir: Exchange | Agir: Execute | Avisar: Notify |
|---|---|---|---|---|---|
| 10.0 | 4.057 | 107 | 295 | 316 | 220 |
| 11.0 | 4.359 | 109 | 339 | 359 | 266 |
| 12.0 | 4.484 | 143 | 384 | 374 | 266 |
| 13.0 | 4.336 | 197 | 442 | 392 | 262 |
| 14.0 | 4.580 | 198 | 473 | 387 | 247 |

A **lista** de verbos quase não se mexeu: catorze aparecem em todas, e Activate entrou na 13.0. O **uso** mudou bastante. Control quase dobrou em quatro versões, e Exchange cresceu 60%. Ou seja, muitos domínios ganharam pedidos que antes não ofereciam.

A lição serve a quem mantém uma tabela de equivalência. O que você aprendeu sobre o significado dos verbos continua valendo por anos. O que você anotou sobre **onde** cada um está disponível tem prazo de validade. A parte seguinte calcula esse prazo.

## Fixar os verbos é uma ideia antiga, e a objeção a ela também
Muito antes das APIs de banco, um grupo de pesquisa propôs desenhar sistemas de trabalho a partir do que as pessoas **fazem** quando falam: pedir, prometer, recusar, declarar pronto. Terry Winograd levou a proposta à primeira conferência de trabalho cooperativo apoiado por computador, em 1986 [@winograd1986]. A lista de verbos do BIAN tem parentesco com essa família de ideias. O parentesco é leitura da aula; não encontramos, no guia, menção a essa tradição.

A mesma ideia foi testada entre programas. Nos anos 1990, linguagens de comunicação entre agentes tentaram fixar um conjunto de atos, como informar e pedir, para que sistemas de fornecedores diferentes conversassem. Munindar Singh observou em 1998 que isso não tinha acontecido: agentes de fornecedores diferentes, e até de projetos de pesquisa diferentes, não conseguiam se comunicar. Ele propôs deixar de definir os atos pelo estado interno de cada agente e passar a defini-los pela interação social [@singh1998]. Lemos só o resumo.

Traduzido para cá, o conselho é forte. Um verbo definido pelo que o sistema "pretende" não pode ser conferido por quem está de fora. Um verbo definido pelo que os dois lados podem **observar** pode. A parte da linha a linha usa essa diferença para separar as promessas que dá para testar.

A objeção política veio de Lucy Suchman, em 1993. Ela criticou a ideia de encaixar a fala das pessoas em categorias explícitas, porque quem define as categorias ganha poder sobre quem é encaixado [@suchman1993]. A discussão completa está em [aula:resumoreuniao]. No BIAN, a pergunta vira prática: quem estava na sala quando se decidiu que "contestar uma compra" seria um caso e "reclamar da fila" seria outra coisa?

## "Semântica" muda de sentido conforme a sala
Três comunidades usam a palavra e podem concordar numa reunião sem estar falando da mesma coisa.

| Quem fala | O que "semântica" quer dizer | Como se confere |
|---|---|---|
| Pesquisa em web semântica | O significado está escrito em uma linguagem formal, e um programa consegue raciocinar sobre ele | Um programa deduz algo que não estava escrito |
| HTTP | O que cada método promete a quem pede: só lê, pode repetir, substitui | A norma diz; testes conferem parte |
| BIAN | O significado está descrito em palavras de negócio, para pessoas entenderem do mesmo jeito | Duas pessoas leem e apontam a mesma coisa |

A primeira linha tem história no Brasil. Otávio Ferreira Filho, em dissertação na Universidade de São Paulo, juntou serviços semânticos ao estilo REST. A proposta usa OWL-S, uma ontologia de serviços, e outra linguagem para a descrição sintática, além dos métodos do HTTP [@ferreirafilho2010]. Repare no trabalho extra: foi preciso criar uma peça para ligar o significado formal ao HTTP. Ele não vem de graça com o nome.

O BIAN fica na terceira linha, e o guia é franco sobre isso. As definições são semânticas, de alto nível, e não trazem definição formal de dados [@bianguia, p. 43-44]. O exemplo do guia é bom: a referência do cliente é algo que identifica o cliente de modo único, e cada banco decide como ela é por dentro [@bianguia, p. 44].

::: limite O que "API semântica" não quer dizer aqui
Não quer dizer que um programa entende o banco. Não quer dizer que dois bancos que usam o BIAN já conseguem conversar. O próprio guia afirma que as descrições têm formato de contrato REST para facilitar a adoção, e que estão a certa distância de uma especificação que se possa construir [@bianguia, p. 56].
:::

## Quatro andares de contrato, e em qual deles o BIAN para
Para medir essa distância, precisamos de uma régua que não seja do BIAN nem do banco. Antoine Beugnard, Jean-Marc Jézéquel e Noël Plouzeau classificaram em 1999 os contratos entre componentes em quatro níveis, e revisaram a ideia dez anos depois [@beugnard2010, p. 1-2].

1. **Sintático.** Os nomes, os campos e os tipos encaixam.
2. **De comportamento.** Cada operação diz o que exige antes e o que garante depois.
3. **De sincronização.** A ordem e a combinação das operações estão ditas.
4. **De qualidade de serviço.** Tempo, disponibilidade e qualidade do resultado estão quantificados.

Os autores acrescentam que a verificação muda de lugar. Os dois primeiros níveis costumam ser conferidos antes de rodar; os dois últimos pedem acompanhamento com o sistema funcionando [@beugnard2010, p. 2].

A tabela abaixo aplica a régua. A leitura é da aula.

| Nível | O que o BIAN 14.0 traz | O que falta para rodar |
|---|---|---|
| Sintático | Caminho, verbo, método HTTP, nomes de campos, listas de valores | Campos obrigatórios, tamanhos, formatos |
| Comportamento | A finalidade do verbo e uma frase por operação | Condições antes, garantias depois, erros de negócio |
| Sincronização | Quase nada: o guia diz que a operação não supõe protocolo [@bianguia, p. 37] | Ordem, estados, prazos, repetição |
| Qualidade de serviço | Nada nos arquivos | Tempo, disponibilidade, limites de uso |

```svg alt="Quatro andares empilhados. Sintaxe está preenchida em boa parte, comportamento em quase metade, ordem e qualidade estão vazias" legenda="Leia de baixo para cima. A parte colorida é uma estimativa da aula, sem medida exata. Os dois andares de cima ficam com o banco."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><rect x="12" y="14" width="376" height="54" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="26" y="47" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Qualidade</text><text x="376" y="47" font-size="15" text-anchor="end" fill="#a9b7c6">tempo, limites</text><rect x="12" y="80" width="376" height="54" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="26" y="113" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Ordem</text><text x="376" y="113" font-size="15" text-anchor="end" fill="#a9b7c6">estados, prazos</text><rect x="12" y="146" width="376" height="54" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><rect x="14" y="148" width="167" height="50" rx="7" fill="#facc15" fill-opacity=".22"/><text x="26" y="179" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Comportamento</text><text x="376" y="179" font-size="15" text-anchor="end" fill="#e6edf3">finalidade do verbo</text><rect x="12" y="212" width="376" height="54" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><rect x="14" y="214" width="216" height="50" rx="7" fill="#34d399" fill-opacity=".22"/><text x="26" y="245" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Sintaxe</text><text x="376" y="245" font-size="15" text-anchor="end" fill="#e6edf3">nomes e caminhos</text><text x="200" y="298" font-size="15" text-anchor="middle" fill="#e6edf3">Preenchido: o que o arquivo do BIAN traz.</text></svg>
```

Repare que o BIAN não preenche um andar e para. Ele é forte em **significado** no primeiro e no segundo, e deixa aberto o resto dos dois. Por isso a frase "seguimos o BIAN" não responde a "em que nível está o contrato?". São perguntas de eixos diferentes.

## O que fica com as vizinhas
Traduzir para mensagens entre instituições é assunto de [aula:iso20022]. Limitar o alcance de um modelo comum está em [aula:canonico]. O que vale dentro de um contexto e muda no vizinho está em [aula:contexto2]. Quem combina a regra de um grupo de serviços aparece em [aula:soa]. O que o BIAN não decide sobre fronteiras de sistema é de [aula:bianlimite], e como cobrar aderência de um fornecedor, de [aula:contratobian]. As telas e prazos do Open Finance estão em [aula:statusopen].

# imagine
## Onde a cozinha ensina, e onde ela cala
**Onde acerta.** O verbo curto funciona porque todo mundo ali já combinou o que ele pede. "Segura a mesa 4" dispensa explicação para quem trabalha na casa há um mês. É o papel do vocabulário: tirar da conversa a parte que se repete.

**Onde engana.** Na cozinha, quem grita e quem ouve estão na mesma sala. Se a cozinheira entendeu errado, o garçom vê na hora. Entre dois sistemas, ninguém vê a cara do outro. O pedido que se perdeu e o pedido que foi atendido em silêncio são iguais para quem espera.

**O que esconde.** A cozinha tem outra regra, que ninguém escreve: o garçom que repete "abre a mesa 4" não ganha duas mesas. A cozinheira sabe que é a mesma. Esse bom senso é o que falta em um contrato que só traz verbos, e ele volta mais adiante, na conta das tarifas cobradas em dobro.

Existe ainda a cliente que pede algo fora da lista. "Pode embrulhar para viagem?" Um restaurante bom tem resposta para isso, com nome próprio, escrita na parede. Um restaurante ruim grita "muda a mesa 4" e deixa a cozinha adivinhar.

# preveja
## "Se o verbo está no guia, o domínio oferece"
Foi o tropeço de Igor, e ele tem base. O guia descreve um conjunto padrão de verbos para cada tipo de domínio [@bianguia, p. 37]. Quem leu essa página prevê, com razão, que quase tudo estará em quase todo lugar.

Contamos. Dos 258 arquivos REST da versão 14.0, 242 têm ao menos uma operação. Control aparece em 173 deles. Faltam 69, ou 29% [@bianrepo]. Quem escreve Control de memória erra em quase três de cada dez domínios.

Outros 16 arquivos existem e não oferecem **nenhuma** operação. As notas da versão confirmam: são 242 APIs publicadas, e 16 domínios listados como sem operações [@bian14, p. 23]. Ter o domínio no mapa não garante que haja algo a pedir a ele. Entre os 16 estão os de pesquisa com clientes e os de avaliação de sinistros.

## "O arquivo já traz os erros"
Todo arquivo declara respostas de erro, e isso passa uma sensação de contrato completo. Olhe de perto: as 4.580 operações declaram exatamente os mesmos sete códigos: 200, 400, 401, 403, 404, 429 e 500 [@bianrepo]. Consultar um saldo e executar um saque têm a mesma lista.

Quando uma lista é igual em todo lugar, ela não fala de nenhum lugar. Os sete códigos dizem que algo deu errado no transporte, na identidade ou no servidor. Nenhum diz "o prazo de cancelar passou" ou "o saldo mudou desde a confirmação". Aliás, a operação que cria também responde 200, e o código que o HTTP reserva para "criado" é o 201. O guia já avisava: as definições cobrem o caminho feliz, e o tratamento de erro em geral ficou de fora [@bianguia, p. 43].

## "Verbo ou substantivo, tanto faz"
Aqui há pesquisa. Jan Mendling e Hajo Reijers mostraram um processo real de reclamações a 29 estudantes e pediram os três rótulos mais ambíguos. A chance de um rótulo ser apontado foi de 13% quando tinha verbo e objeto, 24% quando a ação virou substantivo e 45% quando não havia ação [@mendling2008, p. 123].

Grandes coleções misturam os estilos. Henrik Leopold e colegas examinaram três, de origens diferentes. No modelo de referência da SAP, 81% dos rótulos traziam a ação como substantivo. Em uma empresa de telecomunicação, 81% traziam verbo e objeto [@leopold2012, p. 14].

O BIAN passou pelos dois lados. O guia de 2020 converteu os verbos em substantivos para caber no estilo REST: Execute virou Execution, Grant ficou como estava [@bianguia, p. 55]. Os arquivos da 14.0 trazem o verbo de volta no fim do endereço [@bianrepo]. Quem tem uma tabela de equivalência feita com o guia precisa refazer a coluna do verbo.

O experimento foi com 29 estudantes e um processo. Ele sustenta "prefira verbo e objeto nos nomes que o banco cria". Não sustenta um número para a sua equipe.

## "Do jeito que está, dá para publicar"
A última previsão errada é a mais cara. O arquivo abre em qualquer ferramenta, desenha uma tela bonita e deixa testar com um servidor de mentira. Parece pronto. A distância entre isso e uma operação que pode rodar com dinheiro é o assunto da próxima parte, medida linha a linha contra uma API brasileira que roda.

# rodar
## Cinco perguntas levam da ação ao trio
Samira transformou a conversa da equipe em um roteiro. A ordem importa: quem começa pelo verbo costuma escolher o domínio que combina com ele.

1. **O que muda no mundo do cliente se isso der certo?** Escreva em uma frase, sem nome de sistema. "O pagamento de sexta não sai."
2. **Quem responde por esse resultado?** É o domínio. Procure pelo que ele controla, e não pelo nome que soa parecido.
3. **O registro já existe?** Se não, o verbo é de fazer nascer. Se sim, é de agir ou de ler.
4. **A quem cabe decidir?** Um sistema executa sozinho: Execute. Alguém responde a uma pergunta: Exchange. Uma pessoa precisa analisar: Request. Alguém pede licença: Grant. Mudou um dado, e só: Update.
5. **O arquivo desta versão oferece isso?** Abra e leia. Se não oferece, escreva "local" e siga.

A quarta pergunta resume com palavras da aula a diferença que o guia estabelece entre os verbos de ação [@bianguia, p. 36]. Ela resolve a maioria das dúvidas entre Execute e Request, que é a mais comum: a primeira é para tarefa automática, a segunda envolve julgamento de alguém.

## Catorze ações do Alameda, com a resposta preenchida
Esta é a tabela que a equipe entregou. O banco e as ações são fictícios. Os domínios, verbos e partes foram conferidos um a um nos arquivos da versão 14.0 em 30 de dezembro de 2026 [@bianrepo].

| Ação, nas palavras do banco | Domínio | Verbo | Parte | Situação |
|---|---|---|---|---|
| Abrir conta corrente | CurrentAccount | Initiate | registro inteiro | oferecido |
| Bloquear a conta a pedido | CurrentAccount | Control | registro inteiro | oferecido |
| Cobrar a tarifa do mês | CurrentAccount | Execute | Charge | oferecido |
| Registrar cliente novo | PartyReferenceDataDirectory | Register | registro inteiro | oferecido |
| Mudar o endereço | PartyReferenceDataDirectory | Update | Reference | oferecido |
| Agendar um pagamento | PaymentOrderInitiation | Initiate | registro inteiro | oferecido |
| Confirmar o pagamento | PaymentOrderInitiation | Exchange | OrderInitiation | oferecido |
| Ver em que pé está | PaymentOrderInitiation | Retrieve | registro inteiro | oferecido |
| Cancelar o agendado | PaymentOrderInitiation | não há | não há | **local** |
| Avaliar risco de fraude | FraudEvaluation | Evaluate | registro inteiro | oferecido |
| Chamar uma analista | FraudEvaluation | Request | registro inteiro | oferecido |
| Avisar que o Pix chegou | PaymentRail | Notify | InboundTransaction | oferecido |
| Abrir uma contestação | CustomerCase | Initiate | registro inteiro | oferecido |
| Cadastrar chave Pix | sem par direto | não há | não há | **local** |

São 12 com par e 2 locais: 14% de extensões, abaixo do limite de uma em cada cinco que a aula adotou. As duas ausências têm naturezas diferentes. Cancelar é uma ação que qualquer banco do mundo tem, e o contrato deste domínio não a oferece. Chave Pix é uma invenção brasileira, e seria estranho que um modelo mundial a trouxesse.

Essa distinção orienta o que fazer. Uma falta do primeiro tipo merece ser levada ao BIAN como sugestão. Uma do segundo tipo é sua para sempre, e o nome dela pode ser escolhido sem esperar ninguém.

## Uma linha difícil, do começo ao fim
Doze linhas saíram em uma manhã. A da contestação tomou uma tarde, e a conversa mostra como o roteiro trabalha.

Noemi escreveu a ação como o atendimento fala: "a cliente não reconhece uma compra". Igor propôs CardCase, porque o nome tem cartão, e o arquivo fala de cobrança contestada. Samira perguntou o que muda no mundo da cliente. Noemi respondeu: "ela quer que alguém descubra o que houve e, se for o caso, devolva o dinheiro".

Veio a segunda pergunta, quem responde por isso. Havia três candidatos. CardCase trata a contestação de compra com cartão. CustomerCase trata casos de clientes em geral. E há um domínio para resolver casos de fraude já detectada. Os três têm Initiate. Se a equipe tivesse começado pelo verbo, qualquer um serviria.

Igor olhou as partes do registro. CardCase tem uma parte para o estorno pela rede de cartões e outra para arbitragem. São etapas da rede de cartões, e um Pix não reconhecido segue outro caminho. Então a ação de Noemi escondia **duas**: contestar compra no cartão e contestar Pix. A cliente usa a mesma frase para as duas.

A tabela final ficou com a contestação geral em CustomerCase e uma observação: "se for cartão, o caso abre outro em CardCase". Ficou também uma pergunta para o atendimento: quem descobre qual das duas é, a cliente na tela ou o sistema pela transação? Ninguém tinha decidido.

Foi a linha mais demorada e a mais útil. Ela não achou um verbo. Achou uma ação que eram duas e uma decisão sem dono. O próximo passo natural, seguir a jornada inteira entre domínios, é a aula [aula:biancenario].

## Duas áreas, o mesmo guia, e cada uma com uma página
A linha da contestação ficou pronta na tabela de Samira. Na semana seguinte, ela virou assunto de duas diretorias. Samira recebeu duas mensagens com quarenta minutos de diferença.

*Renan, de cartões:* "Vi que vocês puseram a contestação em CustomerCase. O BIAN tem CardCase, com estorno e arbitragem. O padrão é claro. A porta de entrada é nossa."

*Glória, do atendimento:* "Que bom que ficou em CustomerCase. O padrão é claro. A contestação é um caso de cliente, e a porta de entrada é nossa. Pode confirmar por escrito?"

Os dois leram o arquivo, e os dois acertaram a citação. **Os dois domínios existem, e nenhum deles sabe quem deve atender o telefone no Banco Alameda.** Renan e Glória não estão discutindo um verbo. Discutem quem contrata as oito pessoas da nova equipe de contestação.

### O que está por baixo da citação
Renan responde por um prazo da rede de cartões. Se o estorno atrasar, quem explica é ele, e na última reforma uma porta única perdeu 300 casos no caminho. Glória ouve a cliente que já contou a história duas vezes, e a meta dela é resolver no primeiro contato. Noemi, de produto, quer a tela pronta em junho e assina o que sair. Samira gosta do padrão. Percebeu, com desconforto, que gostaria também de ser quem decide.

O convite é tentador. Cada área lhe oferece um papel: juíza, com o guia na mão.

James Backhouse, Carol Hsu e Leiser Silva contaram como nasceu a primeira norma de gestão de segurança da informação. Começou com um grupo informal de chefes de segurança no Reino Unido, virou norma britânica e depois internacional. O caso mostra **interesses diferentes, recursos e poder** moldando o texto, em conjunto com pressões de fora [@backhouse2006]. Lemos o resumo, sobre uma norma de segurança, e não sobre o BIAN. Ele ajuda a tirar da frase "o padrão manda" o tom de lei da natureza. Um padrão é o acordo de um grupo, em uma data. Aqui, o grupo nem estava pensando no Alameda.

### A resposta que não agrada a ninguém no primeiro dia
Samira poderia escolher a leitura mais forte, e ela tem uma opinião. Poderia responder "depende" e perder a confiança dos dois. Escreveu uma mensagem só, para ambos, com cópia para Noemi:

"O guia sustenta os dois nomes. Ele separa os trabalhos, e não diz quem atende primeiro. Sobre o nome, decido eu até sexta. Sobre a porta e as oito vagas, não tenho alçada, e o BIAN também não. Sugiro levar à diretora de operações três fatos: quantas contestações são de cartão, quantas a cliente não sabe classificar e quantos casos se perderam na passagem anterior. Eu junto os números com uma pessoa de cada área. Não levo recomendação minha sobre a equipe."

Os números vieram em nove dias. De cada cem contestações, 71 eram de cartão. Em 38, a cliente apontava o tipo errado. O primeiro dado ajudava Renan. O segundo ajudava Glória. A diretora pôs a porta no atendimento, com duas pessoas de cartões sentadas ali e um relógio visível para o prazo da rede.

**O preço.** Nove dias de espera e uma tela que saiu em julho. Renan passou a mandar as dúvidas de padrão para outra pessoa. E Samira abriu mão de dizer o que pensava sobre a equipe, embora tivesse visto o trabalho mais de perto do que a diretora.

Essa última parte se discute. Há quem diga que a arquiteta deve opinar. Pode, com duas condições: dizer que ali fala como colega, e não em nome do padrão, e dizer o que a faria mudar de ideia.

::: exercicio Tirar o padrão da briga
Duas áreas citam a mesma norma, o mesmo guia ou o mesmo modelo a favor de conclusões opostas. Escreva uma mensagem única para as duas, em até sete frases. Diga o que o texto sustenta, o que ele não diz, o que você decide e o que precisa de outra pessoa.
:::
::: solucao
Exemplo, com a palavra "cliente" em um guia de dados. "Vendas e Cobrança estão certas sobre o que o guia traz: ele aceita as duas definições, em contextos diferentes. Ele não diz qual das áreas aprova um cadastro novo. O nome dos campos eu resolvo até quarta. Quem aprova o cadastro é decisão da gerência comercial, porque muda a fila de vocês. Para ela, sugiro contar quantos cadastros voltaram por erro em cada área no último trimestre. Mostro a conta às duas antes de enviar".

**Correção, de 0 a 5.** Usa uma mensagem só, igual para os dois lados (1). Reconhece o que cada leitura tem de certo (1). Separa a questão de nome da disputa de verba, gente ou controle (1). Diz com clareza onde acaba a própria alçada (1). Propõe um fato que pode contrariar qualquer uma das duas (1).
:::

**Um degrau acima.** Quem é principal guarda o padrão para as perguntas que ele responde, porque a autoridade emprestada se gasta. Uma diretora pergunta por que duas áreas competentes precisaram de um guia estrangeiro para falar de oito vagas. No Alameda, a diretora de operações tinha anunciado a equipe nova sem dizer onde ela ficaria, "para ver quem se apresentava". As duas se apresentaram. A disputa que chegou a Samira vestida de semântica tinha nascido naquele anúncio.

## As operações do Open Finance, lidas com os verbos do BIAN
Mapear também funciona no outro sentido, para entender uma API que já existe. Tomamos as 11 operações de duas especificações brasileiras, a de Pagamentos 4.0.0 e a de Consentimentos 3.3.1 [@pagamentos; @consentimentos], e procuramos o verbo mais próximo. A leitura é da aula, e uma colega sua pode discordar de algumas linhas com bons motivos.

| Operação brasileira | Método | Verbo mais próximo | Domínio candidato |
|---|---|---|---|
| Criar consentimento de pagamento | POST | Grant | CustomerAccessEntitlement |
| Consultar consentimento de pagamento | GET | Retrieve | CustomerAccessEntitlement |
| Criar iniciação de pagamento | POST | Initiate | PaymentOrderInitiation |
| Consultar iniciação | GET | Retrieve | PaymentOrderInitiation |
| Cancelar um pagamento | PATCH | sem par no domínio | PaymentOrderInitiation |
| Cancelar todos do consentimento | PATCH | sem par no domínio | PaymentOrderInitiation |
| Criar pedido de compartilhar dados | POST | Grant | CustomerAccessEntitlement |
| Consultar esse pedido | GET | Retrieve | CustomerAccessEntitlement |
| Revogar | DELETE | Control ou Update | CustomerAccessEntitlement |
| Consultar renovações | GET | Retrieve | CustomerAccessEntitlement |
| Renovar | POST | Update ou Grant | CustomerAccessEntitlement |

Três coisas aparecem.

**A leitura casa sem esforço.** As quatro consultas são Retrieve. É o verbo com menos ambiguidade.

**O consentimento não cabe bem.** Para o regulador brasileiro, ele tem identidade própria, estados, prazo e renovação. No candidato do BIAN, ele vira um aspecto do direito de acesso do cliente. O domínio nem oferece um verbo de fazer nascer o registro inteiro que combine: a escolha mais próxima, Grant, age sobre um que já existe. Se o banco tratar consentimento como detalhe, vai ter trabalho para provar quando ele começou e acabou.

**Desfazer é onde a diferença grita.** Cancelar, revogar: três das onze operações desfazem algo, com métodos que o BIAN não usa em arquivo nenhum. Modelos de referência descrevem bem o começo das coisas. O regulador foi obrigado a pensar no fim.

## Duas pessoas, a mesma lista, e o que as diferenças contam
Uma tabela feita por uma pessoa só registra a opinião dela. Samira e Igor preencheram separados uma lista de 40 ações. Os números são inventados.

| Resultado | Ações |
|---|---|
| Trio igual | 28 |
| Domínio diferente | 5 |
| Mesmo domínio, verbo diferente | 4 |
| Mesmo domínio e verbo, parte diferente | 3 |
| Total | 40 |

A concordância bruta é 28 de 40, ou 70%. O índice que desconta o acaso está explicado em [aula:capacidade]. Aqui rende mais olhar para a natureza de cada divergência, porque cada uma tem um remédio.

- **Domínio diferente (5).** É discussão de responsabilidade. Leve às áreas de negócio antes de qualquer API. Em geral os dois domínios têm pedaços da resposta, e falta escolher quem responde por ela.
- **Verbo diferente (4).** Quase sempre é a quarta pergunta: um dos dois achava que a decisão era automática. Chame quem faz o trabalho hoje e pergunte.
- **Parte diferente (3).** Costuma ser nível de detalhe. Se a permissão é igual para as duas, qualquer uma serve. Se é diferente, vale separar.

::: experimento Faça com as suas dez ações mais usadas
Escolha dez ações do seu sistema. Duas pessoas preenchem o trio sem conversar, com o arquivo da versão aberto. Classifique as divergências nos três tipos acima. Anote quanto tempo levou cada linha. Com dez linhas, o resultado serve para conversar, e não para publicar.
:::

## A tabela envelhece, e dá para prever quanto
O BIAN publica versões. A pergunta prática é quantas linhas da tabela precisam ser conferidas a cada uma. Comparamos os arquivos de três versões. Consideramos que uma operação foi **mantida** quando o domínio, o caminho e o método continuam iguais, sem olhar os nomes dos identificadores.

| De | Para | Operações na antiga | Mantidas | Parte mantida |
|---|---|---|---|---|
| 12.0 | 13.0 | 4.484 | 3.687 | 82,2% |
| 13.0 | 14.0 | 4.336 | 3.664 | 84,5% |
| 12.0 | 14.0 | 4.484 | 3.543 | 79,0% |

A contagem é da aula, em 30 de dezembro de 2026 [@bianrepo]. De uma versão para a seguinte, algo como uma linha em cada seis deixa de bater.

O que isso faz com a tabela de 14 linhas? Se as mudanças caíssem ao acaso, o número esperado de linhas quebradas seria:

$$ 14 \times (1 - 0{,}845) \approx 2{,}2 $$

E a chance de as 14 passarem intactas seria $0{,}845^{14} \approx 9\%$.

::: limite Por que a conta otimista e a pessimista erram
As mudanças não caem ao acaso. Dos 239 domínios presentes nas duas versões, 164 não mudaram nenhuma operação. As trocas se concentraram, e pagamentos foi uma das áreas atingidas: cinco domínios de pagamento da 13.0 saíram e deram lugar a outros [@bianrepo; @bian14, p. 6]. Uma tabela só de cadastro pode passar intacta. Uma tabela de pagamentos pode precisar ser refeita. Use a média para reservar tempo, e o arquivo para saber onde.
:::

Um exemplo do que muda. Na 13.0, a verificação de saldo era uma parte chamada FundingCheck, dentro do domínio PaymentInitiation. Na 14.0, a parte se chama Confirmation, dentro de PaymentOrderInitiation [@bianrepo]. O significado é parecido, e todo o endereço mudou. Quem publicou o arquivo do BIAN direto para os clientes teria de escolher entre quebrar os clientes ou ficar na versão antiga. Quem manteve contrato próprio muda uma linha da tabela.

## Quanto custa a tabela, e quando ela se paga
A tabela dá trabalho duas vezes: para criar e para reler. Chame de $L$ o número de linhas, de $q$ a parte que muda por versão, de $t_m$ os minutos para refazer uma linha mudada e de $t_c$ os minutos para conferir uma que não mudou. O trabalho por versão, em horas, é:

$$ H = \frac{L \, [\, q\, t_m + (1-q)\, t_c \,]}{60} $$

Com 60 linhas, 15,5% de mudança, 25 minutos por linha mudada e 2 por linha conferida:

$$ H = \frac{60 \times (0{,}155 \times 25 + 0{,}845 \times 2)}{60} \approx 5{,}6 \text{ horas} $$

Some a criação: 60 linhas a 20 minutos dão 20 horas. Em três versões, são cerca de 36,7 horas de trabalho.

Do outro lado, suponha que cada integração nova economize 4 horas de conversa sobre o que cada operação quer dizer. A tabela empata com $36{,}7 / 4 \approx 9{,}2$ integrações em três versões, perto de três por ano. Os tempos são inventados, e a economia por integração é o número que menos se conhece. Se ela for de 1 hora, o empate sobe para 37 integrações, e uma cooperativa pequena nunca chega lá.

A conta sugere um meio-termo: mapeie as ações que atravessam a fronteira da empresa ou de um fornecedor, e deixe o resto em paz. Uma tabela de 15 linhas vivas vale mais que uma de 300 que ninguém relê.

## Três exigências para uma operação local
A extensão é legítima. O guia prevê que o conjunto padrão pode não servir em todo caso e que operações adicionais podem ser necessárias [@bianguia, p. 37]. O problema é a extensão clandestina. O Alameda adotou três exigências:

1. **O nome denuncia a origem.** A operação aparece na tabela como "local do Alameda", e nunca com um verbo do BIAN que o domínio não oferece.
2. **Ela diz o que faltava.** Uma frase: "a 14.0 não traz operação de cancelar neste domínio".
3. **Ela tem data de releitura.** A cada versão, alguém pergunta se a falta foi preenchida. Se foi, a equipe decide se migra, com calma.

# linhas
## A primeira linha é um endereço que se lê em voz alta
A oferta do domínio vem escrita em caminhos. Cada caminho segue uma ordem fixa, e saber lê-lo dispensa boa parte da documentação. O guia descreve o formato: o domínio e o seu registro, a parte do registro quando existe, e a ação no fim [@bianguia, p. 57].

```svg alt="Um caminho dividido em cinco pedaços: domínio, número do pagamento, parte do registro, número da ordem e verbo, com o método PUT acima" legenda="Leia de cima para baixo, como uma frase. As caixas coloridas são fixadas pelo BIAN; os números em cinza são do banco."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><rect x="12" y="14" width="70" height="34" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="47" y="36" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">PUT</text><text x="94" y="37" font-size="15" text-anchor="start" fill="#a9b7c6">o método também fala</text><rect x="12" y="62" width="204" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="114" y="86" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">PaymentOrderInitiation</text><text x="388" y="86" font-size="15" text-anchor="end" fill="#e6edf3">quem atende</text><rect x="22" y="108" width="204" height="36" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="124" y="132" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">/ {id}</text><text x="388" y="132" font-size="15" text-anchor="end" fill="#e6edf3">qual pagamento</text><rect x="32" y="154" width="204" height="36" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="134" y="178" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">/ OrderInitiation</text><text x="388" y="178" font-size="15" text-anchor="end" fill="#e6edf3">qual parte</text><rect x="42" y="200" width="204" height="36" rx="8" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5"/><text x="144" y="224" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">/ {id}</text><text x="388" y="224" font-size="15" text-anchor="end" fill="#e6edf3">qual ordem</text><rect x="52" y="246" width="204" height="36" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="154" y="270" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">/ Exchange</text><text x="388" y="270" font-size="15" text-anchor="end" fill="#e6edf3">o que se pede</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M8 62V290"/></circle><text x="200" y="316" font-size="15" text-anchor="middle" fill="#e6edf3">Domínio, parte e verbo formam o trio.</text></svg>
```

Leia o exemplo do desenho como uma frase: "no início de pagamento número tal, na ordem número tal, registre uma resposta". Dois detalhes valem atenção.

O caminho traz **dois identificadores**. Um diz qual pagamento; o outro, qual ordem dentro dele. O BIAN não diz quem os cria nem como são. Se o banco usar o número interno do sistema antigo, esse número vira público no dia em que a API for publicada, e trocar de sistema passa a quebrar parceiros. A aula [aula:ocultar] trata desse vazamento.

A ação está no **endereço**, e o HTTP também tem a sua, no método. São duas camadas de verbo na mesma linha. Quase toda a confusão da próxima seção vem daí.

## O método também promete, e às vezes promete demais
Nos 258 arquivos, a correspondência entre verbo e método é rígida: quem faz nascer usa POST, quem age usa PUT, quem lê usa GET. São 688 operações com POST, 2.664 com PUT e 1.228 com GET. PATCH e DELETE não aparecem [@bianrepo].

Acontece que o PUT tem significado próprio na norma do HTTP. Ele pede que o estado do recurso seja criado ou **substituído** pelo que vai na mensagem. E é **idempotente**: o efeito pretendido de vários pedidos iguais é o mesmo de um só. A norma explica para que serve a distinção: se a conexão cai antes da resposta, o cliente pode repetir sozinho [@rfc9110, seções 9.2.2 e 9.3.4].

Agora junte as duas coisas. Das 2.664 operações com PUT, 387 terminam em Execute [@bianrepo]. Entre elas estão cobrar uma tarifa da conta corrente e executar um saque. São ações que, repetidas, fazem de novo.

::: definicao Promessa sem lastro
Um contrato faz uma promessa sem lastro quando a forma escolhida diz ao cliente que algo é seguro e nenhuma parte do texto diz como quem atende vai garantir isso. O PUT diz "pode repetir". O arquivo não diz como duas chegadas do mesmo pedido são reconhecidas.
:::

Isso não quer dizer que o BIAN errou. O identificador da parte do registro pode cumprir o papel: se cada cobrança de tarifa tem o seu, repetir o pedido com o mesmo identificador poderia ser inofensivo. O arquivo não afirma que é, nem que não é. Procuramos a palavra idempotência nos 508 arquivos REST das versões 13.0 e 14.0 e não achamos nenhuma ocorrência [@bianrepo]. O guia fala do assunto uma vez, numa seção sobre eventos apresentada como extensão proposta: ali, as trocas entre domínios precisariam tolerar repetição e ordem trocada [@bianguia, p. 59].

Quem escreve o contrato do banco precisa decidir. As maneiras de cumprir a promessa estão em [aula:idempotente].

## A linha do Retrieve: a promessa mais fácil de conferir de fora
Volte à proposta de Singh: definir os atos pelo que se pode observar. Alguns verbos do BIAN têm uma promessa que os dois lados conseguem conferir. Outros têm só uma intenção.

| Verbo | O que se pode exigir em um teste | Quem consegue conferir |
|---|---|---|
| Retrieve | Consultar duas vezes seguidas e nada mudar, nem no registro nem nos avisos enviados | Quem consulta, em parte; quem atende, por inteiro |
| Initiate, Create, Register | Depois da resposta, o registro novo pode ser consultado pelo identificador devolvido | Os dois lados |
| Update | Depois da resposta, a consulta mostra o valor novo | Os dois lados |
| Exchange | A resposta dada fica registrada, com quem respondeu e quando | Os dois lados, se o registro for consultável |
| Request | Existe um estado "aguardando pessoa" e um prazo combinado | Só se o contrato criar o estado |
| Notify | O aviso chega em até tanto tempo depois da mudança | Só se o contrato disser o tempo |
| Grant | A licença vale para um alcance e uma duração | Só se o contrato disser os dois |

A tabela é da aula. A coluna do meio tem a forma de um teste, e é ela que transforma vocabulário em contrato. As três últimas linhas mostram verbos que não têm promessa nenhuma até alguém completá-los.

## A linha do Control: a palavra existe, a operação não
A primeira passada disse que o domínio não oferece Control. Há um detalhe mais curioso no mesmo arquivo. O contrato de PaymentOrderInitiation traz listas de valores para o estado do pagamento. Uma delas tem 17 valores, e 6 falam de cancelamento: pagamento cancelado, pedido de cancelamento aceito, recusado, aceito em parte, pendente, e pagamento que não admite cancelamento [@bianrepo]. Os nomes em português são nossos.

```svg alt="À esquerda, estados do pagamento, entre eles cancelado. À direita, Initiate, Update e Retrieve, e uma caixa tracejada: cancelar, com interrogação" legenda="Amostra do arquivo, com os estados traduzidos. A seta tracejada é o que o banco precisa criar ou definir com Update."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><text x="100" y="28" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Estados com nome</text><text x="306" y="28" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Operações</text><rect x="20" y="44" width="160" height="38" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="100" y="68" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">pendente</text><rect x="20" y="94" width="160" height="38" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="100" y="118" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">aceito</text><rect x="20" y="144" width="160" height="38" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="100" y="168" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">rejeitado</text><rect x="20" y="194" width="160" height="38" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="100" y="218" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">cancelado</text><rect x="226" y="44" width="160" height="38" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="306" y="68" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Initiate</text><rect x="226" y="94" width="160" height="38" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="306" y="118" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Update</text><rect x="226" y="144" width="160" height="38" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="306" y="168" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Retrieve</text><rect x="226" y="194" width="160" height="38" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="306" y="218" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">cancelar ?</text><path d="M224 213H193" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><path d="M184 213l12 -7v14z" fill="#fb8b8b"/><text x="200" y="262" font-size="15" text-anchor="middle" fill="#e6edf3">O nome existe. O caminho até ele, não.</text></svg>
```

O arquivo sabe **descrever** um pagamento cancelado. O que ele não traz é a operação que leva até lá. O estado tem nome, e o caminho não.

Isso melhora a decisão do Alameda. Usar Update com o estado "cancelado" ganha um argumento que a equipe não tinha: o próprio modelo de dados prevê o valor. E mostra o que ainda falta, que é a regra de quando essa mudança é permitida. Um Update que aceita qualquer estado permite também "descancelar".

## O arquivo de eventos sabe dizer que mudou, e cala sobre o quê
A partir da versão 12.0, o repositório traz também arquivos no formato AsyncAPI, próprio para avisos entre sistemas. Quem procura o cancelamento pode ter esperança de achá-lo ali. Contamos os canais dos 258 arquivos de eventos da 14.0: são 2.689. Deles, 1.221 terminam em "criado", 1.221 em "atualizado" e 247 em Notify [@bianrepo]. Nenhum termina em cancelado, recusado ou concluído.

Para o domínio de início de pagamento, são oito canais: criado e atualizado, para o registro inteiro e para cada uma das três partes. Um cancelamento chegaria como "atualizado", igual a uma mudança de data. Quem ouve precisa abrir a mensagem, olhar o estado e comparar com o anterior.

É a mesma junção de antes, agora do lado de quem escuta. O banco que publica eventos ganha ao dar nome próprio ao que o negócio trata como fato: "pagamento cancelado". O conteúdo desse aviso é assunto de [aula:eventos], e o nome, de [aula:eventodominio].

## Juntar duas ações em uma operação apaga uma diferença que a permissão precisa
O comentário da primeira passada sobre a permissão pode ser demonstrado. Chame de $A$ o conjunto de ações do negócio, de $O$ o conjunto de operações e de $m: A \to O$ a tabela de equivalência. Uma regra de acesso **por operação** olha a pessoa e a operação, e responde sim ou não.

::: teorema Permissão por operação não separa o que a tabela juntou
Se duas ações $a \neq b$ têm $m(a) = m(b)$, nenhuma regra por operação permite $a$ e proíbe $b$ para a mesma pessoa.
:::

::: demonstracao
Uma regra por operação é uma função $r(p, o)$ da pessoa $p$ e da operação $o$. Para a pessoa $p$, a decisão sobre $a$ é $r(p, m(a))$ e a decisão sobre $b$ é $r(p, m(b))$. Como $m(a) = m(b)$, os dois valores são iguais. Logo, ou as duas ações são permitidas, ou as duas são proibidas.
:::

A saída é olhar para dentro do pedido: uma regra por **conteúdo**, que diferencia mudar a data de mudar o estado. Funciona, e tem preço. A regra deixa de morar no ponto de entrada e passa a morar no domínio, onde mais gente mexe. Para cancelar um pagamento, vale separar a operação ou assumir esse preço por escrito.

O mesmo argumento vale para outras coisas que se configuram por operação: limite de chamadas, tempo de espera, alarme, painel. Ações juntas dividem o mesmo limite e o mesmo alarme.

## Uma garantia se escreve em três frases
O segundo andar do contrato, o de comportamento, tem uma forma consagrada: o que a operação **exige antes**, o que **garante depois** e o que **nunca muda**. Os autores da régua dos quatro níveis partem dessa ideia, que vem de Bertrand Meyer [@beugnard2010, p. 2]. Aplicada ao cancelamento do Alameda, fica assim.

::: exemplo Cancelar, em antes, depois e sempre
**Exige antes.** O pagamento existe. O estado é "agendado" ou "em análise". Quem pede tem poderes na conta. O prazo não passou.

**Garante depois.** O estado é "cancelado". Ficaram gravados quem pediu, quando e por qual canal. Nenhuma ordem sai para o canal externo por causa deste pagamento.

**Nunca muda.** Um pagamento cancelado não volta a "agendado". Um pagamento já enviado nunca passa a "cancelado".
:::

Repare no que cada frase descobre. O "antes" revelou que existe um prazo, e alguém precisa dizer qual. O "depois" revelou uma corrida: se o envio começou no mesmo segundo, quem ganha? O "nunca" revelou que o verbo Update, sozinho, é largo demais, porque permite mudar o estado em qualquer sentido.

As recusas saem da lista do "antes", uma por condição: pagamento inexistente, estado que não permite, pessoa sem poderes, prazo encerrado. São quatro motivos diferentes, e a cliente merece saber qual. Um código 400 para todos economiza dez minutos de quem programa e custa uma ligação de quem tenta entender.

## Dois bancos conformes podem não se entender
O guia registra uma ambição: o nível de detalhe deveria permitir trocar um provedor por outro, ambos conformes, sem desestabilizar muito as dependências de negócio [@bianguia, p. 56]. Vale examinar o que os arquivos sustentam.

Três fatos sobre a 14.0, contados pela aula [@bianrepo]:

1. Nenhum esquema de dados traz lista de campos obrigatórios. São 63.712 propriedades declaradas, somando todos os arquivos, e nenhuma marcada como exigida.
2. Nenhum campo traz padrão de escrita, tamanho máximo nem valor mínimo. As etiquetas de formato são palavras como "Text", "Value" e "Class", que uma ferramenta comum não sabe conferir.
3. O valor de uma quantia é um texto, com a etiqueta de formato "Value".

O primeiro fato tem uma consequência estranha. Um pedido de pagamento cujo corpo é um objeto **vazio** respeita o esquema. Sem valor, sem destinatário, sem data. O corpo precisa existir; o que vai nele, não.

::: teorema Respeitar o arquivo não garante substituição
Existem dois serviços que respeitam o arquivo de PaymentOrderInitiation 14.0 e um cliente que também o respeita, tal que o cliente funciona com o primeiro e falha com o segundo.
:::

::: demonstracao
Seja o serviço $S_1$, que aceita a quantia escrita com ponto decimal, como "1234.56", e recusa as demais com 400. Seja $S_2$, que aceita com vírgula decimal, como "1234,56", e recusa as demais com 400. As duas escritas são textos, e o arquivo pede um texto. O código 400 está entre os declarados. Os dois serviços respeitam o arquivo. O cliente que envia "1234.56" também o respeita. Ele funciona com $S_1$ e é recusado por $S_2$.
:::

O exemplo escolhido falha alto, com erro. O caso perigoso falha em silêncio: um serviço que lê "1.234" como mil duzentos e trinta e quatro, e outro que lê como pouco mais de um. Nenhum dos dois devolve erro.

A prova não diminui o BIAN. Ela mostra o que falta combinar. Compare com um campo equivalente na API de pagamentos do Open Finance: texto de 4 a 19 caracteres, até 16 algarismos, ponto, duas casas, com exemplo [@pagamentos]. Ali, a segunda leitura não é possível.

## Cancelar, medido decisão por decisão
Chegamos à distância que a aula prometeu. Escolhemos a ação que faltou, cancelar um pagamento agendado, e listamos as decisões que alguém precisa tomar antes de ela rodar. Do lado direito está a API de Pagamentos do Open Finance Brasil, versão 4.0.0, lida em 30 de dezembro de 2026 [@pagamentos]. Do lado esquerdo, o arquivo do BIAN [@bianrepo].

| Decisão | BIAN, PaymentOrderInitiation 14.0 | Open Finance Brasil, Pagamentos 4.0.0 |
|---|---|---|
| 1. Qual operação | Não há | Uma para um pagamento, outra para todos os do mesmo consentimento |
| 2. Quem pode pedir | Não diz | A pedido de quem paga |
| 3. Em que estados | Lista estados, sem regra | Agendado ou retido para análise |
| 4. Até quando | Não diz | Agendado: até 23h59 de Brasília do dia anterior |
| 5. Que estado resulta | Há nome para "cancelado" | Um só estado final, com código |
| 6. O que vai no corpo | Não se aplica | Novo estado e quem cancelou, os dois obrigatórios |
| 7. Como recusar | Sete códigos gerais | 422, com código próprio para "não permite cancelamento" |
| 8. O que fazer após a recusa | Não diz | Consultar o pagamento para saber o estado atual |
| 9. Com que credencial | Nenhum esquema de segurança | Credencial de sistema, com escopo de pagamentos |
| 10. Como provar autoria | Não diz | Pedido e resposta assinados |
| 11. Como rastrear a conversa | Não diz | Identificador de interação obrigatório |
| 12. Pode repetir? | Não diz | Exige chave de repetição para criar e para cancelar em bloco; no cancelamento de um só, o cabeçalho não aparece na lista |

O BIAN ajuda em duas das doze, a 3 e a 5, e em ambas só com o nome do estado. A segunda coluna responde a onze e meia. A meia é a linha 12, que deixa uma pergunta até na API que roda.

Veja a decisão 6 de perto. A API exige o documento de **quem** cancelou, e o texto explica o motivo: em contas com mais de uma pessoa autorizando, uma pode pedir o pagamento e outra cancelar [@pagamentos]. Nenhuma lista de verbos faria essa pergunta aparecer. Ela vem de alguém que pensou na conta de uma empresa com dois sócios.

```svg alt="Duas fileiras de doze caixas numeradas. No BIAN, só a 3 e a 5 estão claras. No Open Finance, onze estão cheias e a 12 está clara" legenda="Os números são os da tabela. As caixas vazias são decisões que alguém no banco ainda precisa tomar."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="12" y="28" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Doze decisões para cancelar</text><text x="12" y="62" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">BIAN 14.0</text><rect x="12" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="25" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">1</text><rect x="43.5" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="56.5" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">2</text><rect x="75" y="72" width="26" height="34" rx="5" fill="#6aaeff" fill-opacity="0.4" stroke="#6aaeff" stroke-width="2"/><text x="88" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">3</text><rect x="106.5" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="119.5" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">4</text><rect x="138" y="72" width="26" height="34" rx="5" fill="#6aaeff" fill-opacity="0.4" stroke="#6aaeff" stroke-width="2"/><text x="151" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">5</text><rect x="169.5" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="182.5" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">6</text><rect x="201" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="214" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">7</text><rect x="232.5" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="245.5" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">8</text><rect x="264" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="277" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">9</text><rect x="295.5" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="308.5" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">10</text><rect x="327" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="340" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">11</text><rect x="358.5" y="72" width="26" height="34" rx="5" fill="#17202c" fill-opacity="1" stroke="#64748b" stroke-width="2"/><text x="371.5" y="94" font-size="15" text-anchor="middle" fill="#e6edf3">12</text><text x="12" y="146" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Open Finance 4.0.0</text><rect x="12" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="25" y="178" font-size="15" text-anchor="middle" fill="#0f1419">1</text><rect x="43.5" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="56.5" y="178" font-size="15" text-anchor="middle" fill="#0f1419">2</text><rect x="75" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="88" y="178" font-size="15" text-anchor="middle" fill="#0f1419">3</text><rect x="106.5" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="119.5" y="178" font-size="15" text-anchor="middle" fill="#0f1419">4</text><rect x="138" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="151" y="178" font-size="15" text-anchor="middle" fill="#0f1419">5</text><rect x="169.5" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="182.5" y="178" font-size="15" text-anchor="middle" fill="#0f1419">6</text><rect x="201" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="214" y="178" font-size="15" text-anchor="middle" fill="#0f1419">7</text><rect x="232.5" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="245.5" y="178" font-size="15" text-anchor="middle" fill="#0f1419">8</text><rect x="264" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="277" y="178" font-size="15" text-anchor="middle" fill="#0f1419">9</text><rect x="295.5" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="308.5" y="178" font-size="15" text-anchor="middle" fill="#0f1419">10</text><rect x="327" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="1" stroke="#34d399" stroke-width="2"/><text x="340" y="178" font-size="15" text-anchor="middle" fill="#0f1419">11</text><rect x="358.5" y="156" width="26" height="34" rx="5" fill="#34d399" fill-opacity="0.4" stroke="#34d399" stroke-width="2"/><text x="371.5" y="178" font-size="15" text-anchor="middle" fill="#e6edf3">12</text><text x="200" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">Cheia: respondida. Clara: em parte.</text></svg>
```

## O regulador também separa as camadas, e põe um dono em cada uma
Seria injusto concluir que o Open Finance é "melhor". Ele resolve outro problema, com outra autoridade. Vale ver como.

O Manual de APIs do Banco Central, versão 7.0, é de observância obrigatória e vigora desde 1º de julho de 2025. Em 30 de dezembro de 2026, o serviço de normas do Banco Central o mostrava como não revogado [@in615]. O manual se apresenta como diretrizes gerais, que não esgotam o assunto. As demais definições ficam com as instituições participantes, reunidas em uma estrutura de governança [@in615, seção 1].

| Camada | Quem escreve | O que fixa |
|---|---|---|
| Princípios e obrigações | Banco Central | Obrigatoriedade declarada, versões, padrões abertos |
| Guia de estilo e especificações | Estrutura de governança | Endereços, cabeçalhos, códigos, nomes, tipos, paginação |
| Implementação | Cada instituição | Código, desempenho, atendimento |

Quatro regras do manual conversam direto com o que faltou no BIAN:

- **Obrigatoriedade explícita.** Todo elemento da especificação é declarado obrigatório, opcional ou condicional [@in615, seção 3.8].
- **Conferência automática.** A especificação passa por uma ferramenta de análise e o resultado não pode ter erro nem alerta [@in615, seção 4.1].
- **Exemplo que funciona.** Devem existir implementações de exemplo, para tirar dúvidas de quem constrói e de quem usa [@in615, seção 4.1].
- **Versão com significado.** Mudança que pode quebrar é versão principal; a secundária conserva a compatibilidade [@in615, seção 4.2].

O manual também se apoia em um padrão de significado, e não é o BIAN: as respostas têm como base os elementos do ISO 20022 sempre que possível, e as exceções são levadas ao Banco Central [@in615, seção 3.7]. A diferença entre os dois é assunto de [aula:iso20022].

## Pondo as duas APIs na mesma balança
Contamos os esquemas de dados das duas com o mesmo programa.

| Medida | BIAN, PaymentOrderInitiation 14.0 | Open Finance, Pagamentos 4.0.0 |
|---|---|---|
| Operações | 7 | 6 |
| Propriedades declaradas | 522 | 230 |
| Itens em listas de obrigatórios | 0 | 178 |
| Listas de valores | 70 | 20 |
| Regras de formato | 0 | 108 |
| Tamanho máximo | 0 | 103 |
| Esquemas de segurança | 0 | 3 |

Contagem da aula em 30 de dezembro de 2026 [@bianrepo; @pagamentos]. O retrato é nítido. O BIAN declara mais do dobro das propriedades e mais do triplo das listas de valores. O Open Finance tem mais regras sobre menos coisas.

Um é um dicionário rico. O outro é um acordo estreito e verificável. Quem espera do dicionário o trabalho do acordo se decepciona, e o contrário também vale: a API de pagamentos não ajuda a decidir de quem é a contestação ou a tarifa.

::: limite O que a contagem não mede
Contar propriedades não mede qualidade. Parte das 522 vem de estruturas compartilhadas com outros produtos, como empréstimo e seguro, que entram no arquivo de pagamento pela porta dos fundos. E o Open Finance só cobre as jornadas que o regulador escolheu. A tabela serve para uma conclusão: são tipos de documento diferentes.
:::

## A linha da consulta frequente
"Pode perguntar quantas vezes quiser", anotou Igor ao lado do Retrieve. A frase vale para o efeito, e não para o custo. O guia separa ler de agir em parte para permitir arquiteturas em que a leitura tem caminho próprio [@bianguia, p. 37]. A própria lista de códigos traz o 429, que quer dizer "pedidos demais". Perguntar é inofensivo para o dado e pesa no servidor. O contrato do banco diz os dois: "não muda nada" e "até tantas vezes por minuto". O outro lado dessa conta, quando avisar em vez de esperar a pergunta, está em [aula:sincassinc].

# quebre
## A tarifa cobrada duas vezes por um cliente educado
O caso da consulta que age, na primeira passada, tem um irmão mais discreto. Ele aparece quando alguém publica a forma do BIAN sem completar a promessa de repetição. Os números são inventados.

No dia 5, o Alameda cobra a tarifa mensal de 200.000 contas. A operação é a de executar uma cobrança na conta corrente, com PUT. O programa que chama segue a norma do HTTP: se a resposta não chega, repete.

| Passo | Conta | Resultado |
|---|---|---|
| Cobranças no dia | | 200.000 |
| Sem resposta (0,4%) | 200.000 × 0,004 | 800 |
| Dessas, já cobradas (60%) | 800 × 0,60 | 480 |
| Tarifa | | R\$ 12,90 |
| Cobrado em dobro | 480 × R\$ 12,90 | R\$ 6.192,00 |

```svg alt="Sequência: quem pede manda cobrar, a conta cobra, a resposta se perde, quem pede repete e a conta cobra de novo" legenda="O tempo desce. O erro não está em nenhuma das setas: falta a regra que reconhece o segundo pedido como o mesmo."
<svg viewBox="0 0 400 302" font-family="system-ui"><rect width="400" height="302" fill="#0f1419"/><text x="74" y="26" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Quem pede</text><text x="326" y="26" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">Conta</text><path d="M74 36V262M326 36V262" stroke="#64748b" stroke-width="2"/><path d="M74 68H317" stroke="#6aaeff" stroke-width="2.5"/><path d="M326 68l-12 -7v14z" fill="#6aaeff"/><text x="200" y="60" font-size="15" text-anchor="middle" fill="#e6edf3">cobrar tarifa (PUT)</text><rect x="246" y="80" width="148" height="34" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="320" y="102" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">cobrou 1 vez</text><path d="M322 136H200" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="188" y="143" font-size="20" text-anchor="middle" fill="#fb8b8b" font-weight="700">X</text><text x="92" y="134" font-size="15" text-anchor="start" fill="#fb8b8b">resposta</text><text x="92" y="153" font-size="15" text-anchor="start" fill="#fb8b8b">perdida</text><path d="M74 192H317" stroke="#6aaeff" stroke-width="2.5"/><path d="M326 192l-12 -7v14z" fill="#6aaeff"/><text x="200" y="184" font-size="15" text-anchor="middle" fill="#e6edf3">repete, como o PUT permite</text><rect x="246" y="204" width="148" height="34" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="320" y="226" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">cobrou 2 vezes</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.6s" repeatCount="indefinite" path="M74 192H320"/></circle><text x="200" y="286" font-size="15" text-anchor="middle" fill="#e6edf3">Cada lado cumpriu a sua parte.</text></svg>
```

Seis mil reais não derrubam um banco. As 480 pessoas que olham o extrato e veem duas tarifas, sim, dão trabalho: cada uma liga, reclama, espera o estorno. E ninguém fez nada errado sozinho. O cliente obedeceu ao método. O serviço obedeceu ao arquivo. A falha está no espaço entre os dois.

O conserto cabe em três frases no contrato do banco: cada cobrança leva um identificador criado por quem pede; o serviço guarda esse identificador; se ele chegar de novo, a resposta é a mesma da primeira vez, sem cobrar.

## O mesmo significado em cinco países, e mesmo assim foi preciso traduzir
Há um caso recente e público que testa a ideia de que definições parecidas já bastam para conversar. Em maio de 2026, o Banco de Compensações Internacionais publicou as conclusões do Projeto Aperta, feito com quatro autoridades, entre elas o Banco Central do Brasil. O protótipo ligou redes de Open Finance de cinco jurisdições: Brasil, Hong Kong, Índia, Emirados Árabes Unidos e Reino Unido [@aperta, p. 40].

Todas falam de contas, saldos, pagamentos e consentimento. Todas têm padrão escrito e autoridade por trás. O relatório lista o que difere entre elas: padrões técnicos, infraestrutura, regulação e governança [@aperta, p. 5]. A equipe comparou quatro desenhos e escolheu um serviço central que traduz entre os formatos nacionais, por ser o mais rápido de montar e não exigir mudança nos padrões de cada país [@aperta, p. 8, 32, 35].

A conta explica parte da escolha. Com cinco redes ligadas duas a duas, cada sentido pede uma tradução: $5 \times 4 = 20$. Com um ponto comum, cada rede traduz para ele e dele: $5 \times 2 = 10$. O raciocínio, com os seus limites, está em [aula:canonico].

O que o caso ensina sobre a nossa aula? O relatório afirma que modelos semânticos comuns foram decisivos para reduzir a complexidade da tradução [@aperta, p. 41]. O significado combinado **barateou** o tradutor. Ele não o dispensou. É o lugar certo para pôr o BIAN em um projeto. O relatório acrescenta um aviso que serve a qualquer adoção de padrão: a interoperabilidade técnica sozinha não é suficiente para operar em escala, e faltam governança, regras e uma entidade responsável [@aperta, p. 42].

::: limite O que o Aperta não prova
Foi uma prova de conceito. Vinte e uma organizações testaram, com dados sintéticos, sem ligação com redes reais [@aperta, p. 36]. Quem conta é quem fez. O relatório reconhece que operar de verdade pediria mudanças legais e regulatórias [@aperta, p. 8]. E o projeto não usou o BIAN: a ligação com esta aula é nossa.
:::

## O que o contrato cala, alguém decide
A economia tem um nome para o espaço que o arquivo deixou em branco. Oliver Hart lembra que contratos reais são ambíguos e deixam de fora coisas importantes, e que a pergunta decisiva vem depois: quando o papel não diz nada, quem tem o direito de decidir? Ele chama isso de controle residual [@hart2017, p. 1732]. A teoria está em [aula:clausulas].

Aplique às doze decisões. O arquivo do BIAN não diz o formato do valor, o prazo nem o que acontece na repetição. Alguém vai dizer. Se o banco contrata um produto "aderente ao BIAN" e não escreve essas respostas, quem decide é o fornecedor, no código dele, e o banco descobre em produção.

Um ano depois, quarenta sistemas dependem das respostas que o fornecedor escolheu. A segunda empresa que chega, também aderente, escolheu outras. A troca que parecia garantida pelo padrão exige mexer nos quarenta. Esta leitura é da aula; o artigo trata de empresas e ativos, e não de APIs.

| O que sobrevive à troca de fornecedor | O que precisa ser refeito ou renegociado |
|---|---|
| Os nomes dos domínios e dos verbos | Formato dos valores, datas e identificadores |
| A divisão de responsabilidades | Erros de negócio e seus códigos |
| A maior parte dos nomes de campos | Regra de repetição, prazos e limites |
| As conversas com a área de negócio | Extensões locais que viraram essenciais |

A coluna da esquerda tem valor: é o entendimento, que custa caro para construir. A da direita é a que aparece no orçamento. A defesa cabe numa frase do edital: "aderência significa entregar o arquivo **e** as respostas às doze decisões, que passam a ser do banco". Como cobrar isso é assunto de [aula:contratobian].

## O leito de Procusto: quando o padrão corta o que não cabe
Jan Damsgaard e Duane Truex estudaram padrões de mensagem comercial e concluíram que eles precisam significar coisas diferentes no nível da instituição e no nível local, e que os dois níveis podem conviver. A recomendação é uma gramática básica que cada relação ajusta [@damsgaard2000]. A discussão está em [aula:canonico]; aqui interessa a versão que aparece com verbos.

Ela acontece assim. Uma ação do banco não tem par. Alguém, com medo de parecer fora do padrão, força a mais próxima. "Cadastrar chave Pix" vira uma mudança de referência do cliente. Três efeitos vêm atrás:

1. Quem lê a tabela acha que está resolvido, e ninguém pergunta quem responde pelas chaves.
2. O verbo perde precisão. "Update em Reference" passa a querer dizer endereço, telefone **e** chave de pagamento, com riscos muito diferentes.
3. No ano seguinte, outra equipe usa o precedente para forçar mais uma.

O sinal de alerta é uma parte do registro que recebeu ações de áreas que nunca conversam. O antídoto é a palavra "local", escrita sem vergonha.

## O número que parece ciência
Em abril de 2026, um artigo sem revisão por pares usou a teoria das categorias para defender que as APIs bancárias públicas compartilham 14 dimensões independentes, como conta, pagamento, consentimento e limite de crédito. O autor analisou 4.590 operações, incluindo as da versão 12 do BIAN e padrões da Austrália e do Reino Unido [@doyle2026, p. 1, 5]. A tese agrada quem trabalha com o assunto: haveria uma estrutura comum por baixo das diferenças.

O texto é cuidadoso em pontos importantes, e vale lê-lo com as mesmas perguntas de sempre.

- **Como foi medido?** Um programa procura palavras nos textos das operações, com padrões que o autor escreveu e refinou enquanto olhava os dados. Ele declara que o resultado é uma propriedade desse medidor, e não do domínio [@doyle2026, p. 4, 7].
- **Quanto ficou de fora?** Com o conjunto ampliado de padrões, 48% das operações do BIAN não acionaram nenhuma dimensão. Com o conjunto congelado, 62% [@doyle2026, p. 7].
- **Quem conferiu?** O autor é um só, o texto é uma versão preliminar, e ele mesmo oferece um modo de refutar [@doyle2026, p. 1, 7].

Por uma via diferente, a nossa contagem bate com a base dele. Os 2.155 casos que ele apresenta como 48% implicam cerca de 4.490 operações do BIAN; contamos 4.484 na versão 12.0. Isso confere o tamanho da base. Não confere a conclusão.

A leitura prática: quase metade do BIAN descreve trabalho de banco que não move dinheiro, como gestão de agência, campanha e pessoas. Quem o avalia só por pagamentos está olhando para menos da metade.

## O que a pesquisa ainda não sabe sobre o BIAN
Procuramos estudos independentes que medissem o efeito de adotar as APIs do BIAN: tempo de integração, erros, custo de troca de fornecedor. Buscamos no Crossref, no OpenAlex, no arXiv e na biblioteca brasileira de teses, em português e inglês. Encontramos relatos de fornecedores, de consultorias e da própria associação, e pouca pesquisa. Um dos trabalhos acadêmicos que achamos, de Sabah Al-Fedaghi e Mousa Alsulaimi, discute como representar o comportamento dos serviços do BIAN e propõe outra linguagem de modelagem ao lado da UML [@alfedaghi2018]. Só lemos o resumo, e ele não traz medida de resultado.

Não ter achado não prova que não exista. Prova que "o BIAN reduz o tempo de integração em tantos por cento" precisa vir acompanhado de quem mediu, onde e contra o quê. Sem isso, trate como propaganda.

O que há de evidência próxima vem das APIs em geral. Justus Bogner e colegas pediram a 105 pessoas que interpretassem trechos de API. Violar a regra de desenho piorou a compreensão em 11 das 12 regras, com efeitos de pequeno a enorme [@bogner2023]. Uma das regras é justamente não usar GET ou POST para disfarçar outra ação. O estudo mediu trechos isolados, lidos por pouco tempo, e não anos de convivência com uma API.

## Quem paga quando o vocabulário manda
**A equipe pequena.** Aprender dezenas de domínios e quinze verbos custa semanas. Um banco grande dilui; uma cooperativa com seis pessoas de tecnologia, não. Se o contrato exige "aderência total", o porte vira barreira.

**Quem fala a língua do balcão.** A tabela é escrita em inglês, com termos de um modelo. Se a gerente que conhece a contestação de verdade não entende a linha, ela não consegue dizer que está errada. Mantenha a primeira coluna nas palavras dela, sempre.

**Quem vem depois.** Uma equivalência sem o motivo escrito vira lei sem autor. A pessoa que chega em 2028 não sabe se "Update" foi escolha ou descuido.

## Quando não usar
- **O banco tem um sistema só e nenhum parceiro.** O vocabulário resolve conversa entre partes. Sem partes, é custo.
- **O regulador já definiu a API.** No Open Finance, siga a especificação obrigatória. O BIAN pode nomear o que acontece do lado de dentro.
- **A dúvida é de desempenho.** Nenhum verbo responde quantas chamadas cabem por segundo.
- **A equipe procura permissão.** "O BIAN manda" é uma frase para suspeitar. Ele não manda; alguém no banco decidiu usá-lo.

# agora
## A ficha que acompanha cada operação do banco
A tabela liga ação e verbo. A ficha completa o que o verbo não diz. Este é o modelo do Alameda, preenchido para a operação que faltava. O caso é fictício; os prazos do banco se inspiram na regra pública do Open Finance, e cada instituição decide os seus onde a norma não obriga.

| Campo | Cancelar um pagamento agendado |
|---|---|
| Resultado para a cliente | O pagamento não sai, e ela sabe disso na hora |
| Domínio que responde | PaymentOrderInitiation |
| Verbo do BIAN | Não oferecido na 14.0. Operação **local do Alameda** |
| Quem pode pedir | Quem tem poderes na conta; em conta conjunta, qualquer titular |
| Exige antes | Pagamento agendado ou retido para análise |
| Garante depois | Estado "cancelado", com data, hora e quem cancelou |
| Prazo | Até 23h59 do dia anterior |
| Recusas próprias | "Já enviado", "prazo encerrado", "sem poderes" |
| Se repetir | Mesma resposta, sem efeito novo |
| Tempo combinado | 95 em cada 100 respostas em até 1 segundo |
| O que não faz | Não devolve dinheiro que já saiu; isso é contestação |
| Dona e releitura | Noemi; conferir na próxima versão do BIAN |

A linha **O que não faz** é a que mais evita ligação. Ela separa duas ações que a cliente chama pelo mesmo nome.

## Três verificações que cabem em uma tarde
1. **A leitura lê?** Escolha uma consulta. Anote o registro e os avisos enviados, consulte dez vezes, compare. Qualquer diferença é defeito.
2. **O pedido vazio passa?** Envie ao ambiente de testes um corpo vazio para cada operação que cria algo. Se alguma aceitar, a lista de obrigatórios está faltando.
3. **A repetição repete?** Envie duas vezes o mesmo pedido que executa algo, com o mesmo identificador. Conte os efeitos.

Faça em ambiente de testes, com dados inventados e com aviso à equipe que cuida dele.

## Exercícios
::: exercicio 1. Ache o trio
O Alameda quer que uma analista examine uma transação suspeita. Há um domínio de avaliação de fraude que oferece Evaluate, Exchange, Execute, Grant, Request e Retrieve para o registro inteiro. A avaliação automática já foi feita. Qual verbo? E qual verbo registra a decisão da analista?
:::

::: solucao
Chamar a analista é **Request**: pede trabalho que envolve julgamento, sobre uma avaliação que existe. Evaluate estaria errado, porque criaria outra avaliação. A decisão dela é **Exchange**: responde a uma pergunta do trabalho em curso, aceitando ou recusando. Os dois verbos juntos contam a história: um pede, o outro devolve. Falta ao contrato o que há entre eles, o estado "aguardando a analista" e o prazo.
:::

::: exercicio 2. Refaça a conta da tabela
Uma tabela tem 60 linhas. Usando a parte mantida entre a 13.0 e a 14.0, 84,5%, quantas linhas você espera reler com mudança? Se cada uma toma 25 minutos, quanto tempo reservar? O que faria essa previsão errar?
:::

::: solucao
$60 \times (1 - 0{,}845) = 9{,}3$ linhas. A 25 minutos, são 232 minutos e meio, perto de 3 horas e 55 minutos. Some a conferência das que não mudaram, que é rápida e não é zero.

A previsão erra porque as mudanças se concentram. Se as 60 linhas são de pagamento, o número pode ser muito maior; se são de cadastro, menor. Um plano honesto reserva meio dia e refaz a estimativa depois de comparar os arquivos, o que um programa faz em minutos.
:::

::: exercicio 3. A permissão que não separa
Na conta de uma empresa, a assistente pode mudar a data de um pagamento e não pode cancelar. As duas ações foram mapeadas para Update. Explique por que a regra por operação falha e proponha duas saídas, com o custo de cada uma.
:::

::: solucao
As duas ações têm a mesma imagem na tabela. Pelo teorema da linha a linha, uma regra que só olha pessoa e operação dá a mesma resposta às duas.

**Saída A: operação local para cancelar.** A regra volta a ser simples. Custa trabalho de quem se liga ao banco e uma linha a mais para manter.

**Saída B: regra por conteúdo.** O domínio examina o que mudou: se o estado vira "cancelado", exige outro poder. Mantém o vocabulário e espalha a regra para dentro do serviço. Exige um teste para cada combinação de papel e campo.

Se a diferença de poderes existe hoje e vai continuar, a saída A envelhece melhor. Se é um caso raro, a B pode ser suficiente.
:::

::: exercicio 4. Encontre a promessa sem lastro
Um fornecedor afirma: "nossa API segue o BIAN 14.0; cobrar tarifa é PUT, portanto é seguro repetir". Escreva a pergunta que você faria e o teste que provaria a resposta.
:::

::: solucao
**Pergunta:** "como vocês reconhecem que duas chegadas são o mesmo pedido, e por quanto tempo guardam essa informação?" O método declara a intenção. Quem garante é o serviço.

**Teste:** envie a cobrança com um identificador; corte a conexão antes da resposta; repita com o mesmo identificador; confira o extrato. Depois repita após o prazo que o fornecedor informou. E envie o mesmo identificador com **valor diferente**: a resposta correta é uma recusa, e não uma segunda cobrança nem um "tudo certo" silencioso.
:::

::: exercicio 5. Demonstre com quarenta ações
Suponha que a tabela $m: A \to O$ tenha 40 ações e que apareçam 31 operações diferentes. Prove que ao menos uma operação recebe mais de uma ação e diga qual é o menor número possível de ações envolvidas em alguma junção.
:::

::: solucao
Se cada operação recebesse no máximo uma ação, haveria no máximo 31 ações. Há 40. Logo alguma operação recebe duas ou mais.

Para o menor número: chame de $s$ as operações com uma só ação e de $c$ as que têm duas ou mais. Então $s + c = 31$, e as ações envolvidas em junções são $40 - s = 40 - (31 - c) = 9 + c$. Como $c \ge 1$, o mínimo é 10, quando uma única operação recebe dez ações. No outro extremo, nove operações recebem duas cada uma, e 18 ações ficam envolvidas. Os dois casos pedem conversas diferentes: um domínio que virou depósito ou nove pequenas ambiguidades.
:::

## Um caso de qualificação
::: exercicio 6. O parceiro exige a forma do BIAN
A Cooperativa Ipê e o Banco Alameda vão trocar pedidos de pagamento. O parceiro tecnológico da Ipê exige receber **exatamente** o arquivo do BIAN 14.0, "para não depender de formato proprietário". O Alameda já tem API própria, com 40 consumidores. Os fatos são inventados:

- A API própria tem 9 operações; 7 têm par no BIAN, 2 são locais.
- Oferecer a segunda porta toma 6 semanas de duas pessoas, mais 3 dias por mês para manter.
- O diretor comercial quer assinar em 8 semanas.
- A Ipê tem 6 pessoas de tecnologia e nunca usou o BIAN.
- Uma versão nova do BIAN sai por ano. De 13.0 para 14.0, o domínio de início de pagamento mudou de nome.

Escreva uma recomendação de até uma página. Diga o que você decide, o que exige em troca, o que ficaria pior e o que faria você mudar de ideia.
:::

::: solucao
Não há resposta única. Uma recomendação defensável:

**Decisão.** Aceitar uma segunda porta com a forma do BIAN 14.0 para as 7 operações com par, congelada nessa versão, e com um **anexo de completude** assinado pelos dois lados. O arquivo sozinho não é aceito como contrato.

**O anexo diz** o que o arquivo não diz: campos obrigatórios, formato do valor, erros de negócio, chave de repetição, prazos, credencial, tempo de resposta. As duas operações locais entram com nome próprio.

**Em troca,** o parceiro aceita que a versão muda por acordo, e não pelo calendário do BIAN, com 12 meses de convivência.

**O que piora.** Dois contratos para manter. São cerca de 36 dias de trabalho por ano, contando 3 por mês. Se a Ipê sair, a porta fica sem uso e custa igual.

**Alternativa recusada.** Obrigar a Ipê a usar a API própria. É mais barata para o Alameda e transfere o custo para quem tem 6 pessoas. Se o parceiro da Ipê aceitasse uma tradução do lado dele, seria a melhor opção, e vale perguntar antes de assinar.

**O que me faria mudar.** Se um segundo parceiro pedir a mesma forma, a segunda porta deixa de ser exceção. Se em um ano só a Ipê usar, planejo a retirada. Se a Ipê disser que nunca pediu isso, e que a exigência é do fornecedor dela, a conversa muda de mesa.

**Critérios de correção.** Vale mais: separar significado de contrato completo (3 pontos); escrever o que falta combinar, com pelo menos cinco itens (3); tratar a mudança de versão (2); olhar o custo para a parte menor (1); dizer o que mudaria a decisão (1). Perde ponto quem afirma que o arquivo do BIAN garante integração, ou que ele não serve para nada.
:::

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** Pessoas que mapeiam as mesmas ações para o BIAN concordam mais no domínio ou no verbo?

**Método.** Trinta ações de banco escritas em português comum. Oito a doze pessoas, metade de negócio e metade de tecnologia, cada uma com o arquivo da versão e uma folha de cinco perguntas. Ninguém conversa. Registre o trio e o tempo por linha.

**Medida.** Concordância separada para domínio, verbo e parte, com um índice para vários avaliadores e intervalo de confiança.

**Ameaças à validade.** Quem escolheu as 30 ações conhece as respostas; peça a outra pessoa que as escreva. Oito pessoas de um banco não representam o setor. A folha de cinco perguntas é da aula e pode ela mesma criar a concordância: dê a folha só a metade do grupo.

**Cuidados.** Participação voluntária, sem avaliar o desempenho de ninguém, e sem dado de cliente nas ações.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Grau | Por quê |
|---|---|---|
| O arquivo da 14.0 não declara campo obrigatório nem esquema de segurança | Firme | Contagem que qualquer pessoa repete |
| De uma versão para a outra, perto de uma operação em seis muda | Firme para 12.0 a 14.0 | Três versões contadas; o futuro pode ser diferente |
| Verbo e objeto deixam o nome menos ambíguo | Boa evidência | Experimento pequeno e coleções grandes |
| Permissão por operação não separa ações juntadas | Provada | Segue da definição |
| Vocabulário comum barateia a tradução entre partes | Plausível | Relato do Aperta, contado por quem fez |
| Adotar as APIs do BIAN reduz prazo ou custo | Aposta | Não encontramos medida independente |

## Publicar a forma, ou só o significado?
**A favor de publicar o arquivo.** Quem se liga ao banco encontra algo que já viu. Fornecedores têm produtos prontos com essa forma. Ninguém discute nomes.

**Contra.** A promessa de versão passa a ser de outra organização. O contrato sai incompleto e com aparência de completo. E o endereço carrega nomes internos do modelo que a cliente nunca pediu.

**Onde cada lado tem razão.** Entre sistemas de fornecedores diferentes dentro do banco, a forma comum economiza conversa, desde que venha com o anexo que a completa. Para parceiros e aplicativos de fora, o contrato próprio ganha quase sempre. Souhaila Serbout e Cesare Pautasso acompanharam 3.075 interfaces: entre as que quebraram compatibilidade, só parte avisou direito pelo número da versão [@serbout2024]. Quem publica precisa controlar esse aviso. A tese de Serbout registra, entre os padrões que permitem evoluir sem quebrar, a separação entre a forma interna e a publicada [@serbout2025, p. 160 do PDF].

## Agentes de IA vão escolher o verbo por nós?
As notas da versão 14.0 contam que os novos diagramas de conexão nasceram, em parte, de um esforço para mostrar que o BIAN pode ser preparado para gerar agentes de IA [@bian14, p. 6]. É o assunto do momento, e merece duas perguntas antes do entusiasmo.

**O que melhora?** Um vocabulário fechado, com uma frase por operação, é bom material para um modelo de linguagem propor equivalências. A proposta pode sair em minutos, e a revisão humana continua necessária.

**O que piora?** Um agente que executa ações lê o método e a descrição, e decide sozinho se repete. A promessa sem lastro da tarifa deixa de ser um caso do dia 5 e passa a ser rotina. Quanto mais autônomo o cliente, mais o contrato precisa dizer o que uma pessoa adivinharia.

A resposta de Singh a uma geração anterior de agentes continua boa: defina o ato pelo que os dois lados podem conferir [@singh1998].

## Problemas em aberto
::: aberto Quanto o vocabulário economiza?
**Pergunta.** Integrações feitas com um vocabulário comum terminam antes, com menos retrabalho?
**Método.** Comparar pares de integrações do mesmo banco, com e sem a tabela, de tamanho parecido, por dois anos.
**Dado.** Datas, defeitos de significado, horas de reunião.
**Ameaça.** As equipes que adotam a tabela costumam ser as mais organizadas. Sem sorteio, o efeito se mistura com o da equipe.
:::

::: aberto Dá para medir a completude de um contrato?
**Pergunta.** A nossa lista de doze decisões prevê quais integrações falham?
**Método.** Pontuar contratos antes da entrada em produção e contar os incidentes de integração nos seis meses seguintes.
**Ameaça.** Contratos completos podem ser de sistemas mais críticos, que também são mais vigiados e têm mais incidentes registrados.
:::

::: aberto Como manter a equivalência viva?
**Pergunta.** Um programa que compara versões e aponta as linhas afetadas mantém a tabela correta com menos trabalho?
**Dado.** As versões públicas, que já existem desde a 10.0 no repositório.
**Ameaça.** O endereço pode continuar igual e o significado mudar na descrição. Comparar caminhos não pega isso.
:::

São perguntas da aula. Em nossa busca não encontramos trabalho publicado que responda a elas para o BIAN, e isso não prova que não haja.

## Para a segunda-feira
1. Escolha as cinco ações que mais geram integração no seu sistema e escreva o trio de cada uma, com a versão ao lado.
2. Para cada uma, pergunte: "se este pedido chegar duas vezes, o que acontece?". Escreva a resposta no contrato, e não na memória.
3. Ache duas ações que caíram na mesma operação e confira se a permissão delas é mesmo igual.
4. Marque de "local" tudo o que não tem par. Ponha dona e data.
5. Na próxima proposta de fornecedor que diga "aderente ao BIAN", pergunte a versão e peça as doze decisões de uma operação que mexe com dinheiro.

## O que faria esta aula mudar de opinião
Se uma versão futura do BIAN trouxer campos obrigatórios, erros de negócio e regra de repetição, a tabela das doze decisões precisa ser refeita, e publicar a forma fica mais defensável. Se aparecer um estudo independente com comparação de prazos, a linha "aposta" muda de grau. E se a sua operação só conversa consigo mesma, a conclusão já é outra: use nomes claros, e deixe o BIAN para quando houver com quem conversar.
