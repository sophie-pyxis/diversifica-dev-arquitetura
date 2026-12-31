# ideia
## Um cenário é uma amostra do trabalho, e toda amostra deixa algo de fora
A primeira passada mostrou para que serve o cenário: conversar e achar dependências. Falta dizer que tipo de conhecimento ele produz, porque é aí que as equipes se enganam.

O guia de 2020 do BIAN pede que o cenário tenha começo, fim e objetivo claros, com conteúdo suficiente para uma pessoa do negócio avaliar. E afasta quatro leituras: ele não é prescritivo, não impõe ligação em série, não é exaustivo e não precisa repetir o que outro cenário já mostrou [@bianguia, p. 47]. Uma troca desenhada quer dizer que existe uma dependência **naquele caso**. Quando e como ela acontece fica em aberto.

::: definicao Cenário, nesta aula
Uma lista finita de **trocas**, do acontecimento que dispara ao estado em que o caso termina. Cada troca tem quem pede, quem atende, o verbo e o motivo. O cenário afirma "neste caso, isto foi preciso". Ele não afirma "é tudo o que existe".
:::

A definição tem uma consequência que guia a aula inteira. Um cenário prova **presenças**. Se a troca aparece na folha e todos concordam, a dependência existe. Ele não prova **ausências**: o que não está na folha pode não existir ou pode não ter sido lembrado. Por isso o valor maior não está em desenhar a folha. Está em interrogá-la.

## A mesma palavra serve a quatro ofícios
Quem chega de outra área traz outro cenário na cabeça.

| Ofício | O que chama de cenário | Para que usa |
|---|---|---|
| Desenho de interação | Uma história concreta de alguém usando algo | Pensar no uso sem congelar a solução |
| Engenharia de requisitos | Uma situação descrita com objetivo, contexto, atores, recursos e episódios | Descobrir e validar o que o sistema precisa fazer |
| BIAN | Uma sequência de pedidos entre domínios | Mostrar o papel de cada domínio em um caso |
| Planejamento estratégico | Um futuro possível | Testar a estratégia contra o que pode mudar |

John Carroll, do primeiro ofício, resume a força da ideia: cenários são ao mesmo tempo concretos e flexíveis, admitem vários pontos de vista e aproximam pessoas com conhecimentos diferentes [@carroll2000].

O segundo ofício tem uma escola brasileira. Na PUC do Rio de Janeiro, Karin Breitman e Julio Leite trabalharam com um modelo em que o cenário tem objetivo, contexto, recursos, atores e episódios, usa linguagem natural e se liga a um léxico das palavras da própria área [@breitman1998, p. 1-2]. A nota sobre o léxico merece atenção de quem usa o BIAN. Antes de trocar "bloquear" por Control, vale escrever o que "bloquear" quer dizer para quem atende.

O quarto ofício não aparece mais nesta aula. Ele entra na lista para evitar a reunião em que metade da sala fala de um cliente e a outra metade fala de 2035.

A prática sempre foi mais variada que os manuais. Klaus Weidenhaupt e colegas visitaram projetos industriais que usavam cenários, no fim dos anos 1990, e viram que o uso real muitas vezes escapa ao que os livros descrevem, e que as equipes tinham dificuldade para administrar a coleção de cenários [@weidenhaupt1998]. Se a sua equipe inventou um jeito próprio de escrever a folha, ela está em boa companhia. O que não dá para dispensar é a data e o nome de quem mantém.

## Três faltas que a folha denuncia
Uma jornada bem interrogada revela três defeitos que um mapa de domínios, sozinho, esconde. Cada um tem um sinal visível na folha.

::: definicao Domínio que falta
Uma troca em que ninguém sabe dizer **quem atende**. O trabalho existe, e nenhum domínio do seu mapa responde por ele.
:::

::: definicao Passo sem dono
Um acontecimento que exige ação, com ou sem prazo, e do qual **não sai nenhuma troca**. Todo mundo sabe que aquilo acontece. Ninguém ficou de agir.
:::

::: definicao Conversa repetida
A mesma pergunta feita **mais de uma vez** à mesma pessoa, ou o mesmo dado buscado de novo por domínios que poderiam tê-lo recebido.
:::

Os nomes e as definições são da aula. O primeiro defeito aparece na ponta da seta. O segundo aparece onde deveria haver uma seta e não há. O terceiro aparece quando se contam as setas iguais. Três leituras da mesma folha, portanto, e cada uma com o olho em um lugar.

```svg alt="Três quadros. No primeiro, uma seta chega a uma caixa com interrogação. No segundo, um acontecimento sem nenhuma seta. No terceiro, três áreas apontam para Joana com a mesma pergunta" legenda="Cada falta pede o olho em um lugar: na ponta da seta, onde não há seta e nas setas iguais."
<svg viewBox="0 0 400 348" font-family="system-ui"><rect width="400" height="348" fill="#0f1419"/><text x="12" y="26" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Domínio que falta</text><rect x="12" y="38" width="130" height="40" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="77" y="63" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Caso</text><path d="M142 58H245" stroke="#a9b7c6" stroke-width="2.5"/><path d="M254 58l-12 -7v14z" fill="#a9b7c6"/><rect x="256" y="38" width="132" height="40" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="322" y="63" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">?</text><text x="12" y="112" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Passo sem dono</text><circle cx="32" cy="144" r="14" fill="#facc15"/><text x="32" y="150" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">!</text><text x="56" y="150" font-size="15" text-anchor="start" fill="#e6edf3">a análise terminou</text><text x="388" y="150" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">nenhuma seta</text><text x="12" y="200" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">Conversa repetida</text><rect x="12" y="222" width="100" height="66" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="62" y="260" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Joana</text><path d="M284 227H123" stroke="#c084fc" stroke-width="2.5"/><path d="M114 227l12 -7v14z" fill="#c084fc"/><rect x="286" y="214" width="102" height="27" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="337" y="232.5" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">Contato</text><path d="M284 259H123" stroke="#c084fc" stroke-width="2.5"/><path d="M114 259l12 -7v14z" fill="#c084fc"/><rect x="286" y="246" width="102" height="27" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="337" y="264.5" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">Caso</text><path d="M284 291H123" stroke="#c084fc" stroke-width="2.5"/><path d="M114 291l12 -7v14z" fill="#c084fc"/><rect x="286" y="278" width="102" height="27" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="337" y="296.5" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">Cartão</text><text x="200" y="332" font-size="15" text-anchor="middle" fill="#e6edf3">“Quem é você?”, três vezes</text></svg>
```

## A jornada é da pessoa, e o cenário é da casa
Katherine Lemon e Peter Verhoef revisaram a pesquisa sobre a experiência de clientes e separaram os pontos de contato por quem os controla: a empresa, os parceiros dela, a própria pessoa e o mundo em volta [@lemon2016, p. 76]. Uma jornada passa pelos quatro. Um cenário do BIAN mostra bem o primeiro, mostra o segundo quando há um domínio de fronteira, e costuma calar sobre os dois últimos.

| Quem controla | Exemplo na jornada desta aula | Aparece no cenário? |
|---|---|---|
| A cooperativa | Atendimento, aplicativo, bloqueio | Sim |
| Parceiros e sistema financeiro | O outro banco, o diretório do Pix | Pela borda |
| A própria pessoa | Conseguir um telefone emprestado, achar o número da cooperativa | Quase nunca |
| O mundo em volta | Delegacia, operadora de celular, família | Quase nunca |

Guarde a última coluna. O que o cenário não mostra continua acontecendo, e às vezes é o que decide se a jornada termina bem.

## O que fica com as vizinhas
Mapear uma ação a um verbo é o assunto de [aula:bianapi]. Navegar pelas áreas do BIAN está em [aula:bian] e [aula:areabian]. A forma dos domínios por dentro é de [aula:sd]. O caminho de um Pix recebido, com bloqueio e devolução, está em [aula:pixreal]; o consignado, em [aula:consignado]. Escolher entre esperar a resposta e receber um aviso é de [aula:sincassinc]. Distribuir responsabilidades em uma matriz é de [aula:raciprojeto].

# imagine
## O que o ensaio mostra, e o que a plateia nunca vê
**Onde acerta.** No ensaio, a falta aparece com o corpo. A atriz estende a mão para receber a carta, e não há ninguém do outro lado. O texto dizia "ela recebe a carta" sem dizer de quem. Ler em voz alta teria passado por cima. Andar pela cena não passa.

**Onde engana.** A peça tem um texto, e o ensaio serve para cumpri-lo. No banco, o texto está sendo descoberto. Quando a cena empaca, a culpa pode ser do elenco ou pode ser da peça, e o ensaio não diz qual.

**O que esconde.** Há trabalho entre as cenas. Alguém troca o cenário no escuro, alguém guarda a chave do teatro, alguém fica até tarde esperando o eletricista. Nada disso está em nenhuma folha, e sem isso não há peça. As jornadas de banco também têm esse trabalho no escuro: a pessoa que confere uma lista toda manhã porque um dia deu errado. Pergunte sempre quem ela é.

# preveja
## "Temos todos os domínios, então não falta nenhum"
Uma lista de referência ajuda a achar o que falta, e há medida disso. Chetan Arora, Mehrdad Sabetzadeh e Lionel Briand trabalharam com três casos industriais. Pediram a especialistas que construíssem modelos do domínio, retiraram requisitos de propósito, em simulação, e viram quanto o modelo perdia de apoio. A resposta foi quase proporcional: quanto mais se omite, mais elementos do modelo ficam sem par. E a sensibilidade a um requisito **ausente** foi mais de quatro vezes maior que a um requisito **incompleto** [@arora2019].

A leitura para nós: comparar a jornada com o mapa do BIAN tende a mostrar o que está inteiramente ausente e a deixar passar o que está pela metade. "Falta alguém que cuide dos aparelhos" aparece. "O bloqueio não vale para o cartão que mora no aparelho" passa.

O estudo mediu se a pista **existe** no modelo. Os autores avisam que falta saber se as pessoas conseguem aproveitá-la [@arora2019]. Ter o mapa na parede não é o mesmo que consultá-lo.

## "Se cada área fizer a sua parte, a jornada anda"
É a previsão mais comum, e a mais fácil de desmentir em uma folha. Imagine seis áreas perfeitas, cada uma cumprindo tudo o que está na sua descrição. Se um acontecimento não está na descrição de ninguém, ele fica parado, e as seis continuam perfeitas.

A medicina conhece bem o fenômeno. Richard Cook, Marta Render e David Woods chamam de **lacunas** as descontinuidades do cuidado. Elas ficam mais visíveis nas fronteiras: troca de turno, transferência de um hospital a outro. A maior parte é antecipada e coberta por quem trabalha ali, e por isso raramente vira acidente [@cook2000].

O achado tem dois lados. As lacunas são normais, e não sinal de gente ruim. E quem as cobre costuma ser invisível, até a semana em que sai de férias.

## "A pessoa conta uma vez, e o sistema lembra"
Quem desenha a jornada olhando os sistemas vê um caso aberto e supõe que o relato está nele. Quem ouve as ligações conta outra história. Faça a previsão no seu trabalho: quantas vezes alguém que perde o celular diz o próprio documento até o problema acabar? Escreva um número. Depois ouça três ligações, com autorização, e conte.

## "Vamos achar os problemas na reunião"
Adam Porter, Lawrence Votta e Victor Basili puseram 48 estudantes de pós-graduação, em 16 trios, para procurar falhas em especificações. Um grupo leu de forma livre, outro com lista de conferência, outro com um roteiro em que cada pessoa procurava um tipo de falha. O terceiro modo achou mais. E a reunião que juntava os achados não trouxe ganho líquido [@porter1995].

O estudo chama de "cenário" o roteiro de leitura, e não uma jornada de cliente. Usamos dele uma coisa só: **dividir o olhar** entre pessoas funciona melhor que pedir a todos que procurem tudo. A parte seguinte aplica isso às três faltas. Os participantes eram estudantes, e as especificações, pequenas.

# rodar
## A noite em que levaram o celular de Joana
A Cooperativa Ipê já tinha os três cenários de pagamento. Dalva propôs um caso em que tudo dá errado ao mesmo tempo. A história, os horários e os valores são inventados. As regras do Pix citadas são reais, e as fontes estão ao lado.

**18h40.** Levam o celular de Joana, desbloqueado, em um ponto de ônibus. **18h52.** Sai um Pix de R\$ 1.800,00 da conta dela. **19h10.** Da casa da irmã, ela liga para a cooperativa.

Pedir a cada área o seu pedaço dá um cenário em uma hora. A equipe fez a primeira folha assim, com a verdade do que acontece hoje. Os domínios e verbos foram conferidos nos arquivos da versão 14.0 em 30 de dezembro de 2026 [@bianrepo].

| Nº | Quem pede | Quem atende | Verbo | Para quê |
|---|---|---|---|---|
| 1 | Joana | ContactHandler | Initiate | Registrar o contato |
| 2 | ContactHandler | PartyAuthentication | Evaluate | Saber se é ela |
| 3 | ContactHandler | CustomerCase | Initiate | Abrir o caso |
| 4 | CustomerCase | PartyAuthentication | Evaluate | Saber se é ela, de novo |
| 5 | CustomerCase | PositionKeeping | Retrieve | Ver o que saiu da conta |
| 6 | CustomerCase | CreditCard | Control | Bloquear o cartão |
| 7 | CreditCard | PartyAuthentication | Evaluate | Saber se é ela, outra vez |
| 8 | CustomerCase | **?** | ? | Tirar o aparelho levado da lista de confiança |
| 9 | CustomerCase | FraudDiagnosis | Evaluate | Examinar o Pix das 18h52 |
| 10 | CustomerCase | PaymentRail | Request | Pedir a recuperação do valor |
| 11 | (o diretório do Pix) | PaymentRail | | Avisar que a análise dos outros bancos terminou |
| 12 | CustomerCase | Correspondence | Initiate | Escrever para Joana |
| 13 | Joana, com aparelho novo | PartyAuthentication | Evaluate | Voltar a entrar |

A folha parece boa. Tem começo, fim e domínios conhecidos. Agora vem o trabalho de verdade.

## Primeira leitura: quem atende?
Rui leu só a terceira coluna e parou na linha 8. "Quem cuida da lista de aparelhos?" Caetano respondeu que era o aplicativo. "Então, se a Joana ligar, quem a tira da lista?" O aplicativo só tirava um aparelho da lista a pedido de alguém **dentro** do aplicativo. Joana não tinha mais aplicativo.

Era um domínio que faltava no mapa da Ipê. O dado existia, em uma tabela que a equipe de tela criou três anos antes, sem dono de negócio.

A lista de referência ajudou a dar nome. No BIAN, três domínios falam do assunto. IssuedDeviceAdministration administra credenciais emitidas para clientes, de cartões a senhas, e tem uma parte sobre aparelhos. CustomerAccessEntitlement guarda o que cada cliente pode fazer, por canal e aparelho. PartyAuthentication avalia, entre outras coisas, o aparelho que se apresenta [@bianrepo].

Escolher entre eles pediu uma distinção que ninguém tinha feito. **O celular é de Joana. A credencial que mora nele foi emitida pela cooperativa.** A equipe decidiu:

- a credencial de cada aparelho, com emissão e cancelamento, fica em IssuedDeviceAdministration;
- o que Joana pode fazer em cada canal, com restrições temporárias, fica em CustomerAccessEntitlement;
- a pergunta "este aparelho é confiável agora?" fica em PartyAuthentication, que consulta os outros dois.

O BIAN deu os candidatos. A decisão foi da Ipê, e está escrita com o motivo.

## Segunda leitura: de onde não sai nenhuma seta?
Dalva cobriu as colunas e leu só os **acontecimentos**, inclusive os que vêm de fora. Parou na linha 11.

Quando um cliente contesta um Pix por fraude, o banco dele abre uma recuperação de valores no diretório central do Banco Central. Os bancos que receberam o dinheiro têm até 7 dias corridos para analisar. Terminada a análise, a recuperação muda de estado. Aí vem a parte que importa: o banco de quem pagou tem **72 horas para pedir a devolução**. Se não pedir, o diretório encerra a recuperação sozinho, e os outros bancos liberam o dinheiro bloqueado [@guiamed, p. 15-16, 18].

Dalva perguntou: "quem, aqui, percebe que a análise terminou?" O sistema recebia a mudança de estado e gravava. Ninguém olhava. "E quem pede a devolução?" Silêncio.

A cooperativa tinha feito tudo certo até ali. Abriu o pedido rápido, ouviu Joana, examinou o caso. E podia perder o dinheiro dela por falta de uma seta. O passo sem dono não aparecia na folha porque a folha só mostra o que alguém faz.

```svg alt="Linha do tempo de sexta a terça. O prazo de 72 horas começa na sexta às 17h e acaba na segunda às 17h. As conferências são na sexta e na terça, às 9h" legenda="A barra amarela é o prazo. As marcas verdes são as manhãs em que alguém olha a lista. Segunda, em vermelho, é feriado."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="200" y="26" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Outubro de 2026</text><path d="M20 62V74" stroke="#a9b7c6" stroke-width="2"/><text x="28" y="54" font-size="15" text-anchor="middle" fill="#a9b7c6">sex 9</text><path d="M110 62V74" stroke="#a9b7c6" stroke-width="2"/><text x="110" y="54" font-size="15" text-anchor="middle" fill="#a9b7c6">sáb 10</text><path d="M200 62V74" stroke="#a9b7c6" stroke-width="2"/><text x="200" y="54" font-size="15" text-anchor="middle" fill="#a9b7c6">dom 11</text><path d="M290 62V74" stroke="#a9b7c6" stroke-width="2"/><text x="290" y="54" font-size="15" text-anchor="middle" fill="#fb8b8b">seg 12</text><path d="M380 62V74" stroke="#a9b7c6" stroke-width="2"/><text x="372" y="54" font-size="15" text-anchor="middle" fill="#a9b7c6">ter 13</text><path d="M20 68H380" stroke="#a9b7c6" stroke-width="2.5"/><rect x="50" y="92" width="270" height="38" rx="7" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="185" y="117" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">prazo: 72 horas</text><path d="M20 150V190M380 150V190" stroke="#34d399" stroke-width="4"/><text x="28" y="176" font-size="15" text-anchor="start" fill="#34d399">olha</text><text x="372" y="176" font-size="15" text-anchor="end" fill="#34d399">olha</text><path d="M320 130V214" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="314" y="212" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">acabou seg, 17h</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M50 111H320"/></circle><text x="200" y="246" font-size="15" text-anchor="middle" fill="#e6edf3">Entre uma conferência e outra, o prazo coube.</text></svg>
```

## Terceira leitura: quem já perguntou isso?
Bento, do atendimento, contou quantas vezes Joana responde a cada pergunta. Ele não precisou de sistema: ouviu as ligações.

| Pergunta | Quantas vezes | Quantas eram necessárias |
|---|---|---|
| Quem é você? | 4 (linhas 2, 4, 7 e 13) | 2: uma na ligação, outra com o aparelho novo |
| O que aconteceu? | 3 | 1 |
| Quais transações você não reconhece? | 2 | 1 |

A quarta confirmação de identidade tem razão de ser: é outro dia, em outro aparelho. As duas do meio não têm. Elas existem porque cada área confia só na própria pergunta.

Há um custo contável. Se cada confirmação toma 90 segundos e cada relato, 4 minutos, o excesso é de $2 \times 1{,}5 + 2 \times 4 = 11$ minutos por caso. Com 1.200 casos por ano, são 220 horas de ligação. E há um custo que não entra na conta: Joana conta três vezes, para três desconhecidos, como levaram o celular da mão dela.

## O relógio mudou a ordem das trocas
A primeira folha não tinha horários. Quando Bento os acrescentou, a equipe viu outra coisa.

| Hora | O que aconteceu |
|---|---|
| 19h10 | Joana liga |
| 19h14 | Identidade confirmada |
| 19h22 | Caso aberto |
| 19h40 | Cartão bloqueado |
| 19h48 | Sai outro Pix, de R\$ 900,00 |
| 20h02 | Acesso do aparelho cortado, por um pedido no grupo de mensagens da equipe de tela |

Entre a identidade confirmada e o acesso cortado passaram 48 minutos. O segundo Pix saiu nesse intervalo. O cenário não errou o conteúdo; a lista de tarefas estava completa. O que ninguém tinha perguntado é **qual troca não pode esperar**.

## A folha refeita
A segunda versão tem 14 trocas. Mudaram a ordem, um domínio, um dono e o que viaja junto com o pedido.

| Nº | Quem pede | Quem atende | Verbo | O que vai junto, ou o prazo |
|---|---|---|---|---|
| 1 | Joana | ContactHandler | Initiate | |
| 2 | ContactHandler | PartyAuthentication | Evaluate | Devolve uma prova: "confirmada às 19h14, vale para este caso" |
| 3 | ContactHandler | CustomerAccessEntitlement | Update | **Antes de tudo:** cortar o acesso |
| 4 | ContactHandler | IssuedDeviceAdministration | Control | Cancelar a credencial do aparelho |
| 5 | ContactHandler | CustomerCase | Initiate | Leva a prova e o relato, já escrito |
| 6 | CustomerCase | PaymentRail | Request | Abrir a recuperação, em minutos |
| 7 | CustomerCase | CreditCard | Control | Leva a prova; não pergunta de novo |
| 8 | CustomerCase | PositionKeeping | Retrieve | |
| 9 | CustomerCase | FraudDiagnosis | Evaluate | Depois de abrir, e não antes |
| 10 | CustomerCase | Correspondence | Initiate | Protocolo, prazo e o que pode dar errado |
| 11 | PaymentRail | CustomerCase | Update | "A análise terminou" |
| 12 | CustomerCase | PaymentRail | Request | Pedir a devolução. **Prazo: 72 horas.** Dona: Dalva |
| 13 | CustomerCase | Correspondence | Initiate | O resultado, seja qual for |
| 14 | Joana, com aparelho novo | PartyAuthentication | Evaluate | Nova credencial em seguida |

A ordem entre 6 e 9 vem da regra. O banco não deve julgar o mérito nem pedir documentos, como boletim de ocorrência, antes de abrir a recuperação. Pode pedir depois. O guia recomenda abrir em até 10 minutos após o fim do atendimento e fixa um limite de 30 minutos entre a reclamação e a abertura em 95% dos casos [@guiamed, p. 14]. A primeira folha examinava antes e abria depois. Parecia prudência e gastava o tempo em que o dinheiro ainda podia estar lá.

```svg alt="Duas faixas de tempo. Na primeira, o aparelho entra na conta por 52 minutos, e outro Pix sai às 19h48. Na segunda, o corte acontece às 19h15" legenda="As trocas são quase as mesmas. Mudou a ordem, e com ela o tempo de exposição. Horários inventados."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="12" y="30" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Primeira folha</text><rect x="20" y="66" width="312" height="24" rx="5" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2"/><rect x="332" y="66" width="48" height="24" rx="5" fill="#34d399" fill-opacity=".25" stroke="#34d399" stroke-width="2"/><text x="20" y="60" font-size="15" text-anchor="start" fill="#a9b7c6">19h10</text><text x="380" y="60" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">corte 20h02</text><circle cx="248" cy="78" r="9" fill="#facc15"/><text x="248" y="112" font-size="15" text-anchor="middle" fill="#facc15">19h48: outro Pix</text><text x="12" y="150" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Folha refeita</text><rect x="20" y="186" width="30" height="24" rx="5" fill="#fb8b8b" fill-opacity=".35" stroke="#fb8b8b" stroke-width="2"/><rect x="50" y="186" width="330" height="24" rx="5" fill="#34d399" fill-opacity=".25" stroke="#34d399" stroke-width="2"/><text x="20" y="180" font-size="15" text-anchor="start" fill="#a9b7c6">19h10</text><text x="100" y="180" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">corte 19h15</text><text x="215" y="230" font-size="15" text-anchor="middle" fill="#a9b7c6">o resto do caso segue com calma</text><text x="200" y="262" font-size="15" text-anchor="middle" fill="#e6edf3">Vermelho: o aparelho levado ainda entra.</text></svg>
```

## "Bloquear" queria dizer quatro coisas
A discussão mais longa da tarde foi sobre uma palavra. Dalva pediu que cada área escrevesse, sem conversar, o que acontece quando alguém diz "bloquear".

| Área | "Bloquear" quer dizer | Dá para desfazer? |
|---|---|---|
| Atendimento | Ninguém entra na conta pelo aplicativo | Sim, com nova prova |
| Cartões | O cartão deixa de comprar | Depende: suspenso volta, cancelado não |
| Fraude | O dinheiro que entrou fica retido | Sim, depois da análise |
| Jurídico | Uma ordem judicial prende o saldo | Só quem mandou |

Joana diz "bloqueia tudo". Ela quer a primeira e a segunda. Ouve de alguém que "a conta está bloqueada" e entende que não vai conseguir pagar o aluguel. É outra coisa: as contas dela continuam sendo pagas, e o que parou foi o acesso daquele aparelho.

É o papel do léxico de Breitman e Leite: o cenário usa as palavras da própria área e se liga a uma lista em que cada uma está explicada [@breitman1998, p. 1]. A Ipê passou a usar três palavras: **cortar o acesso**, **suspender o cartão** e **reter o valor**. O verbo do BIAN ficou na coluna ao lado, para quem integra sistemas. Na frase dita a Joana, nenhum dos dois vocabulários aparece.

## Qual falta consertar primeiro?
As três leituras deram faltas demais para dois meses de trabalho. A equipe pôs números, todos inventados, para comparar as principais em um ano com 1.200 casos.

| Falta | Conta | Valor por ano |
|---|---|---|
| Acesso cortado tarde: um segundo Pix sai em 6% dos casos, de R\$ 900 em média | 1.200 × 0,06 × 900 | R\$ 64.800 |
| Devolução não pedida: 35% dos casos teriam valor a devolver, 18% passam do prazo, R\$ 640 em média | 1.200 × 0,35 × 0,18 × 640 | R\$ 48.384 |
| Perguntas repetidas: 220 horas a R\$ 60 | 220 × 60 | R\$ 13.200 |

A ordem das trocas vem primeiro, e é a mais barata de mudar: não pede sistema novo, pede que o atendente corte o acesso antes de abrir o caso.

A conta tem uma injustiça embutida. As duas primeiras linhas são dinheiro **de clientes**; a terceira é custo da cooperativa. Somar as três esconde quem paga. E nenhuma mede o que Joana sente ao repetir a história. A equipe decidiu pela ordem da tabela e anotou o motivo de a terceira não ficar para nunca: é a única falta que atinge **todos** os casos.

## A regra que supõe um aparelho na mão
Um último achado veio de Joana, ou de quem fazia o papel dela. A norma obriga os bancos a oferecer a contestação dentro do aplicativo, sem depender de atendente [@guiamed, p. 27]. É um avanço para muita gente. Para quem perdeu o celular, a porta principal está no aparelho que o ladrão levou.

O guia prevê o caminho do atendimento como alternativa [@guiamed, p. 14, 27]. O cenário mostra que, **nesta** jornada, a alternativa é a única. Então ela precisa funcionar às 19h10 de uma sexta, por um telefone emprestado, para alguém que não sabe o número da própria conta de cor.

## Uma jornada calma também tem as três faltas
Para não aprender só com o desastre, a equipe repetiu o exercício em um dia comum. Mário pede um limite maior no cartão. Ele já é cliente, e tudo dá certo.

| Nº | Quem pede | Quem atende | Verbo | O que aconteceu |
|---|---|---|---|---|
| 1 | Mário, no aplicativo | CreditCard | Update | Pede limite de R\$ 6.000 |
| 2 | CreditCard | Mário | | "Envie o comprovante de renda" |
| 3 | Mário | **?** | ? | Envia uma foto do holerite |
| 4 | CreditCard | CustomerCreditRating | Retrieve | Consulta a nota de crédito |
| 5 | CreditCard | Correspondence | Initiate | "Seu limite agora é de R\$ 4.500" |

**Quem atende?** Na linha 3, a foto ia para uma caixa de mensagens lida por três áreas. O BIAN tem um domínio de serviços de documentos, com arquivos publicados [@bianrepo]. A Ipê tinha o trabalho e não tinha quem respondesse por ele: por quanto tempo guardar o holerite, quem pode ver, quando apagar. A pergunta sobre dado pessoal está em [aula:lgpd].

**De onde não sai seta?** Mário pediu 6.000 e recebeu 4.500. A recusa parcial é um acontecimento, e ninguém ficou de explicar o motivo. Ele vai ligar.

**Quem já perguntou?** Dois meses antes, Mário tinha enviado o mesmo holerite para um empréstimo.

Nenhum alarme tocou, e nenhum indicador ficou vermelho. A jornada terminou "com sucesso". As faltas calmas custam menos por caso e acontecem mil vezes mais.

## Uma segunda porta de entrada
Existe um programa federal, o Celular Seguro, em que a pessoa registra o roubo e instituições parceiras são alertadas para tomar providências, como bloquear aplicativos de banco. A pessoa também pode cadastrar alguém de confiança para emitir o alerta [@celularseguro]. Se a cooperativa participasse, a jornada poderia começar **sem Joana na linha**: chega um alerta, e a primeira troca é o corte.

Não cabe na mesma folha. O disparo é outro, a prova de identidade é outra, e falta a conversa. A equipe abriu um segundo cenário, "chegou um alerta externo", com uma pergunta no topo: se o alerta foi engano, quem devolve o acesso, e com que prova?

# linhas
## Cada linha da folha tem cinco campos, e o vazio informa mais que o cheio
Uma troca bem escrita responde a cinco perguntas: quem pede, quem atende, com que verbo, por que motivo e o que vai junto. A primeira passada usou três campos e a espera. Quando o cenário serve para achar faltas, os campos vazios são o produto.

| Campo vazio | O que costuma significar | A pergunta que resolve |
|---|---|---|
| Quem atende | Domínio que falta, ou responsabilidade em disputa | Se isto falhar hoje, quem é chamado? |
| Quem pede | Acontecimento sem dono | Como alguém fica sabendo? |
| Verbo | Ação mal definida, ou não oferecida pelo domínio | O que muda no mundo se der certo? |
| Motivo | Troca herdada, que talvez não precise existir | Quem sentiria falta? |
| O que vai junto | Pergunta que será repetida adiante | O que a próxima pessoa vai ter de perguntar de novo? |

A regra prática é proibir o preenchimento por educação. "A definir" com nome e data vale mais que um domínio plausível escrito para a folha ficar bonita.

## Duas ausências têm forma, e a terceira precisa de conta
Vale escrever as três faltas com precisão suficiente para um programa procurá-las. Um cenário é uma lista de trocas $t = (a, b, v, q)$: $a$ pede, $b$ atende, $v$ é o verbo e $q$ é o que se pergunta ou se manda. Junte também o conjunto $E$ dos **acontecimentos** do caso, inclusive os de fora, e marque quais **exigem ação**.

- **Domínio que falta:** existe uma troca com $b$ vazio.
- **Passo sem dono:** existe um acontecimento em $E$ que exige ação e não é a causa de nenhuma troca.
- **Conversa repetida:** a mesma pergunta $q$ aparece em mais de uma troca, com a mesma resposta esperada, sem que nada tenha mudado entre elas.

A primeira se acha lendo a lista de trocas. A terceira, contando. A segunda não se acha na lista de trocas de jeito nenhum: é preciso ter escrito $E$ antes. É por isso que ela é a mais perigosa e a que mais escapa. **Faça a lista de acontecimentos antes da lista de trocas**, com pessoas diferentes se der.

## A tabela de quem pergunta o quê
Para achar conversa repetida, vire a folha. Ponha as perguntas nas linhas e os domínios nas colunas. Marque P em quem pergunta **a Joana**, C em quem consulta outro domínio, R em quem recebe pronto e D em quem responde pela informação.

| Informação | ContactHandler | PartyAuthentication | CustomerCase | CreditCard | FraudDiagnosis |
|---|---|---|---|---|---|
| Identidade confirmada | P | D | P | P | |
| Relato do que houve | P | | P e D | | P |
| Transações contestadas | | | P e D | | P |
| Aparelho levado | P | | C | | |
| Telefone para retorno | P | | P | | |

É a primeira versão da jornada. O trabalho é trocar P por R sempre que a resposta já existe. A meta não é ter um só P por linha a qualquer custo. Quando o risco muda, perguntar de novo é proteção. A pergunta que separa os casos: "se a resposta fosse diferente da primeira, faríamos algo diferente?". Se não, é hábito.

A área da saúde separa três tipos de continuidade, e a divisão ajuda aqui. Jeannie Haggerty e colegas, em uma síntese feita no Canadá, falam em continuidade de **informação**, quando o que se sabe acompanha a pessoa; de **gestão**, quando as ações seguem um plano coerente; e de **relação**, quando alguém permanece [@haggerty2003].

| Continuidade | Quebra na jornada de Joana | Conserto |
|---|---|---|
| De informação | Cada área pergunta de novo | A prova e o relato viajam com o caso |
| De gestão | A análise termina e ninguém pede a devolução | Um dono para o próximo passo, com prazo |
| De relação | Três desconhecidos ouvem a mesma história | Um nome e um telefone para voltar |

Os sistemas costumam consertar a primeira e parar. Os autores dizem que a continuidade é o que a **pessoa** vive, e não o que a organização arranjou [@haggerty2003]. O caso pode ter todos os dados, e Joana continuar sentindo que recomeça do zero.

## Um prazo de 72 horas não cabe em "olhamos todo dia útil"
A equipe quis resolver o passo sem dono com uma rotina: alguém olha a lista toda manhã, às 9h, de segunda a sexta. Parece suficiente para 72 horas. Vale fazer a conta.

::: teorema Quando a conferência periódica garante o prazo
Um estado novo dá um prazo $J$ para agir. A conferência acontece em horários fixos, com intervalo máximo $G$ entre duas seguidas. Depois de ver, a pessoa leva no máximo $d$ para agir. A ação sai sempre dentro do prazo se e somente se $G + d \le J$.
:::

::: demonstracao
O estado pode mudar logo depois de uma conferência. A espera até a próxima chega tão perto de $G$ quanto se queira, e nunca passa disso. Somando a ação, o tempo total no pior caso se aproxima de $G + d$. Se $G + d \le J$, nenhum caso passa do prazo. Se $G + d > J$, escolha uma mudança tão perto da conferência que a espera supere $J - d$; esse caso perde o prazo.
:::

Agora os números. De segunda a sexta às 9h, o maior intervalo vai da sexta às 9h até a segunda às 9h: $G = 72$ horas. Como $J = 72$, qualquer $d$ maior que zero já reprova a rotina. Ela não garante nem a semana comum.

Com feriado, a perda deixa de ser teórica. Tome um caso no calendário de 2026: a análise termina na sexta, 9 de outubro, às 17h. O prazo corre em horas, e não em dias úteis, e acaba na segunda, 12 de outubro, às 17h. Dia 12 é feriado nacional. A próxima conferência é na terça, às 9h, 88 horas depois da mudança e **16 horas depois do fim**.

| Rotina | $G$ | Com $d = 4$ h | Garante 72 h? |
|---|---|---|---|
| Dias úteis, às 9h | 72 h | 76 h | Não |
| Dias úteis, com segunda de feriado | 96 h | 100 h | Não |
| Todos os dias, às 9h | 24 h | 28 h | Sim |
| O sistema avisa em minutos, com plantão | menos de 1 h | perto de 5 h | Sim |

A Ipê escolheu a última linha, com a terceira como reserva: um aviso que falha em silêncio é outro passo sem dono.

## Até quando Joana espera? Some os prazos, e não as esperanças
O atendimento queria uma frase honesta para dizer na primeira noite. O guia permite montá-la com os prazos máximos de cada etapa [@guiamed, p. 15-18].

| Etapa | Quem age | Tempo máximo |
|---|---|---|
| Analisar a suspeita | Bancos que receberam | 7 dias corridos |
| Pedir a devolução | O banco de Joana | 72 horas |
| Devolver | Cada banco que recebeu, um depois do outro | 6 horas cada, em 99% dos casos |

Com um banco do outro lado, são 7 dias, mais 3 dias, mais 6 horas: 10 dias e 6 horas. Se o dinheiro passou por quatro bancos, a última etapa chega a 24 horas, e o total, a 11 dias. O guia faz a mesma observação sobre os quatro bancos [@guiamed, p. 17-18].

O prazo diz quando ela terá **resposta**, e não que terá o dinheiro. A devolução alcança o que houver de saldo na conta de quem recebeu. Se a conta estiver vazia, o pedido é recusado por falta de saldo, e os bancos que cumpriram as regras não são obrigados a cobrir com dinheiro próprio [@guiamed, p. 16, 18].

A frase que a Ipê aprovou: "Já cortamos o acesso e abrimos o pedido de devolução. A resposta pode levar até 11 dias. Podemos recuperar tudo, uma parte ou nada, porque depende do que ainda houver na outra conta. O Bento liga para a senhora na sexta que vem, mesmo que não haja novidade."

A última parte é a que mais custa e a que mais vale. Ela transforma um silêncio em um combinado.

## O que a norma manda dizer, e a quem
O outro lado também precisa ouvir. O regulamento do Pix determina que quem recebeu seja prontamente comunicado quando o valor é bloqueado na conta e quando a devolução se concretiza [@bcb1, regulamento, art. 41-F]. A folha da Ipê não tinha essa troca, porque naquela noite ela era o banco de quem pagou. Na semana seguinte, ela será o banco de quem recebeu.

Daí uma regra para jornadas que atravessam instituições: **escreva a folha dos dois lados**. O mesmo caso vira duas folhas com o centro em comum. As trocas da fronteira precisam aparecer nas duas, com o mesmo nome e o mesmo prazo. Se uma folha diz "em minutos" e a outra diz "no próximo dia útil", a falta está na diferença.

## Três regras que se leem direto na folha
Do que vimos sai um exame curto, que cabe em uma reunião de quarenta minutos.

1. **Toda ponta tem nome.** Nenhuma troca sem quem atende. Se dois domínios disputam, escreva os dois e marque quem decide, com data.
2. **Todo estado com prazo tem uma saída.** Para cada acontecimento que exige ação: qual troca ele dispara, quem é o dono e o que acontece se o prazo vencer.
3. **Toda pergunta repetida tem um motivo.** Ou a resposta viaja com o pedido, ou está escrito que risco justifica perguntar de novo.

Uma quarta regra veio do relógio: **marque a troca que não pode esperar**. Em cada cenário de dano em curso há uma ação que estanca. Ela vem antes de registrar, classificar e agradecer.

## Juntar cenários dá um mapa, e o mapa só cresce onde você andou
O BIAN chama de wireframe o mapa das conexões disponíveis entre um grupo de domínios. Se o cenário é uma viagem, o wireframe é a planta das ruas [@bianguia, p. 49]. Ele costuma ser montado com as trocas de uma coleção de cenários [@bianguia, p. 50].

::: teorema O mapa montado de cenários nunca mostra uma conexão que ninguém percorreu
Seja $W(C)$ o conjunto de conexões que aparecem em alguma folha da coleção $C$. Se $C \subseteq C'$, então $W(C) \subseteq W(C')$. E uma conexão real que não está em nenhuma folha de $C$ não está em $W(C)$.
:::

::: demonstracao
Se uma conexão está em $W(C)$, ela aparece em uma folha de $C$. Essa folha também está em $C'$. Logo a conexão está em $W(C')$. A segunda afirmação é a própria definição lida ao contrário.
:::

O resultado parece óbvio, e a consequência é esquecida com frequência. Um mapa que deixou de crescer pode estar completo ou pode ter sido alimentado sempre com o mesmo tipo de história. Cinco cenários de pagamento bem-sucedido não descobrem o domínio que cuida de aparelhos roubados.

As notas da versão 14.0 mostram o próprio BIAN crescendo assim: a seção de novidades lista cinco cenários de pagamento, de transferência externa a pagamento de cartão, e novos diagramas de conexão para pagamentos, cartões e produtos [@bian14, p. 21-22].

## Quantas folhas escrever? Seis em vez de trinta e duas
A noite de Joana tem variações. Tome cinco perguntas de sim ou não: o aparelho estava desbloqueado? Saiu algum Pix? O cartão estava na carteira do aparelho? Ela veio pela agência, em vez de ligar? Já recuperou o número? São $2^5 = 32$ combinações, e ninguém escreve 32 folhas.

Uma técnica de teste de software oferece um meio-termo: escolher um conjunto pequeno em que **cada par** de condições aparece junto nas quatro combinações. Para cinco perguntas de sim ou não, seis folhas dão conta.

| Folha | Desbloqueado | Saiu Pix | Cartão no aparelho | Veio à agência | Recuperou o número |
|---|---|---|---|---|---|
| 1 | não | não | não | não | não |
| 2 | não | não | não | não | sim |
| 3 | não | sim | sim | sim | não |
| 4 | sim | não | sim | sim | não |
| 5 | sim | sim | não | sim | sim |
| 6 | sim | sim | sim | não | sim |

Conferimos por programa que os dez pares de colunas trazem as quatro combinações, e que com cinco folhas isso é impossível. A técnica cobre pares. Um defeito que só aparece com três condições juntas pode escapar. E a tabela não sabe o que é grave: a folha 6, com aparelho desbloqueado, Pix enviado e cartão dentro, merece mais tempo que a folha 1.

O guia fala em quinze a vinte cenários para uma área como pagamentos ou atendimento, conforme o alcance [@bianguia, p. 49]. Seis variações de uma jornada cabem nessa conta.

## Três medidas dizem se a folha virou realidade
Uma folha aprovada é uma promessa. Três números, tirados dos registros, dizem se ela está sendo cumprida, e cada um corresponde a uma falta.

| Falta | Medida | Ponto de partida da Ipê | Sinal de alerta |
|---|---|---|---|
| Domínio que falta | Casos em que alguém precisou pedir por mensagem ou telefone interno | 38 em 100 | Qualquer pedido fora do sistema para cortar acesso |
| Passo sem dono | Maior tempo entre "análise terminou" e a ação da casa | Desconhecido | Passar de 24 horas |
| Conversa repetida | Confirmações de identidade por caso | 4 | Mais de 2 |

Os valores são inventados. Repare na segunda linha: a cooperativa não sabia o próprio número. É comum. Ninguém mede o que ninguém tem.

Use o **maior** tempo, e não a média, quando existe prazo. Se 99 casos levam uma hora e um leva 80, a média é de 1,8 hora e parece ótima. Aquele um perdeu as 72 horas. E desconfie da primeira medida se ela cair depressa demais: pode ser que as pessoas tenham parado de registrar o pedido por fora, e não de fazê-lo.

## Quanto ainda não vimos?
Duas duplas leram a mesma folha sem conversar. A primeira achou 12 faltas, a segunda 9, e 6 foram iguais. São 15 faltas diferentes. Pela conta das duas listas, explicada em [aula:dependencia], o total estimado é $12 \times 9 / 6 = 18$. Faltariam umas 3.

Leia como piso. Lionel Briand e colegas compararam estimativas desse tipo com inspeções reais: elas tendem a ficar abaixo da verdade, e com poucas pessoas nenhuma é precisa o bastante [@briand2000, p. 1, 3]. O número serve para uma decisão: vale outra rodada? Três ou mais faltas estimadas, em um caso que mexe com dinheiro, pedem mais uma.

# quebre
## Duas folhas corretas podem criar uma terceira que ninguém escreveu
A primeira passada quebrou por falta de uma folha. Existe uma quebra mais traiçoeira, em que todas as folhas estão certas.

A Ipê escreveu duas cenas sobre bloqueio. Na cena A, o atendimento manda bloquear o aplicativo e o cartão; mais tarde, a reabilitação manda liberar os dois. Fim: tudo liberado. Na cena B, chega atrasada uma liberação de um caso antigo, para os dois; em seguida o atendimento manda bloquear os dois. Fim: tudo bloqueado. As duas são coerentes, e a equipe aprovou as duas.

Agora olhe pelos olhos de cada domínio, que só vê o que chega a ele.

| | O que o aplicativo recebe | O que o cartão recebe |
|---|---|---|
| Cena A | bloquear, liberar | bloquear, liberar |
| Cena B | liberar, bloquear | liberar, bloquear |
| Cena que ninguém escreveu | bloquear, liberar | liberar, bloquear |

```svg alt="Três linhas e duas colunas. Na cena A, aplicativo e cartão recebem bloquear e depois liberar. Na B, liberar e depois bloquear. Na terceira, tracejada, cada um recebe uma ordem diferente" legenda="Compare a terceira linha com as duas de cima, uma coluna por vez. Cada coluna já apareceu em uma cena aprovada; a linha inteira, não."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><text x="150" y="26" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">Aplicativo</text><text x="310" y="26" font-size="15" text-anchor="middle" fill="#c084fc" font-weight="700">Cartão</text><text x="10" y="70" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Cena A</text><rect x="86" y="40" width="146" height="60" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="159" y="75" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700"></text><text x="159" y="65" font-size="15" text-anchor="middle" fill="#fb8b8b">1. bloquear</text><text x="159" y="87" font-size="15" text-anchor="middle" fill="#34d399">2. liberar</text><rect x="240" y="40" width="146" height="60" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="313" y="75" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700"></text><text x="313" y="65" font-size="15" text-anchor="middle" fill="#fb8b8b">1. bloquear</text><text x="313" y="87" font-size="15" text-anchor="middle" fill="#34d399">2. liberar</text><text x="10" y="146" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Cena B</text><rect x="86" y="116" width="146" height="60" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="159" y="151" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700"></text><text x="159" y="141" font-size="15" text-anchor="middle" fill="#34d399">1. liberar</text><text x="159" y="163" font-size="15" text-anchor="middle" fill="#fb8b8b">2. bloquear</text><rect x="240" y="116" width="146" height="60" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="313" y="151" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700"></text><text x="313" y="141" font-size="15" text-anchor="middle" fill="#34d399">1. liberar</text><text x="313" y="163" font-size="15" text-anchor="middle" fill="#fb8b8b">2. bloquear</text><text x="10" y="222" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">Ninguém</text><text x="10" y="242" font-size="15" text-anchor="start" fill="#fb8b8b">escreveu</text><rect x="86" y="192" width="146" height="60" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="159" y="227" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700"></text><text x="159" y="217" font-size="15" text-anchor="middle" fill="#fb8b8b">1. bloquear</text><text x="159" y="239" font-size="15" text-anchor="middle" fill="#34d399">2. liberar</text><rect x="240" y="192" width="146" height="60" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="313" y="227" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700"></text><text x="313" y="217" font-size="15" text-anchor="middle" fill="#34d399">1. liberar</text><text x="313" y="239" font-size="15" text-anchor="middle" fill="#fb8b8b">2. bloquear</text><text x="200" y="290" font-size="15" text-anchor="middle" fill="#e6edf3">Cada coluna só enxerga a sua fila.</text></svg>
```

Na terceira linha, o aplicativo acha que está na cena A. O cartão acha que está na cena B. Cada um segue uma folha aprovada. O resultado é aplicativo liberado e cartão bloqueado, um estado que as duas folhas proíbem.

Rajeev Alur, Kousha Etessami e Mihalis Yannakakis estudaram essa armadilha. O exemplo deles é mais assustador: dois operadores ajustam, em uma usina, duas quantidades que precisam ser iguais. Dois diagramas corretos implicam um terceiro em que elas ficam diferentes [@alur2003, p. 101]. A causa está no modelo: cada parte tem só a sua visão local, e os comportamentos se combinam de maneiras inesperadas. Eles mostram também que uma versão do problema se confere em tempo aceitável por um programa, com uma lista das cenas que faltam [@alur2003, p. 100].

Sebastián Uchitel, Jeff Kramer e Jeff Magee fizeram disso um método. As cenas implícitas apontam buracos na especificação. Cada uma precisa ser julgada por gente: é desejada ou indesejada? A resposta vira uma cena nova, positiva ou negativa, e o processo recomeça [@uchitel2004].

::: exemplo O conserto da Ipê
Os dois comandos passaram a levar o **número do caso**. Cada domínio guarda qual foi o último caso que bloqueou e só aceita liberação do mesmo caso. A liberação atrasada, de um caso antigo, é recusada nos dois lados. A cena implícita deixou de ser possível, e a equipe escreveu uma folha a mais: "liberação de caso antigo é recusada e registrada".
:::

A pergunta para levar à reunião, sem fórmula: "se dois pedidos chegarem em ordem diferente a dois domínios, o que acontece?".

## A folha não mostra o que o desenho de origem não tinha
Uma jornada revela faltas dentro do que ela percorre. Um caso brasileiro documenta o limite.

Carlos Eduardo da Silva, Eduardo Luiz Gomes e Soumya Sankar Basu criaram um método para tirar domínios de modelos de processo e o aplicaram no órgão de transporte de Natal, no Rio Grande do Norte [@dasilva2022, p. 429-430]. O método nasceu na dissertação de Gomes, na Universidade Federal do Rio Grande do Norte [@gomes2020]. Não é BIAN, e a pergunta é a mesma: que responsabilidades aparecem quando seguimos o trabalho?

Os especialistas confirmaram o resultado, com uma exceção: dois contextos pertenciam a um órgão de fora, e o método não percebeu. O motivo foi investigado: a informação não estava no modelo de processo original [@dasilva2022, p. 441]. E aconteceu algo bom. Ao ver o mapa, os especialistas lembraram de outras áreas do negócio, que não estavam nos processos estudados, e quiseram incluí-las [@dasilva2022, p. 441].

Duas lições. O que o desenho de origem cala, a análise não inventa. E um desenho concreto na mesa faz as pessoas lembrarem do que falta nele. O segundo efeito talvez valha mais que o método.

O mesmo artigo relata uma aplicação por duas pessoas de fora. Elas deram outros nomes a dois contextos, ligaram um deles a outra área e deixaram de registrar os genéricos, como a impressão de documentos [@dasilva2022, p. 443]. Conhecimento do domínio mudou a resposta. São dois processos e duas pessoas: serve como aviso, e não como medida.

## O modelo de referência também tem as suas faltas
Comparar a sua folha com o BIAN ajuda. Convém saber onde o próprio BIAN fica quieto. O guia declara que as definições cobrem o comportamento principal e o caminho feliz, e que erros e exceções em geral ficaram de fora [@bianguia, p. 43]. Os arquivos confirmam. Nos 2.689 canais de eventos publicados para a versão 14.0, os avisos são de criado, atualizado ou notificado. Nenhum diz "venceu", "falhou" ou "foi abandonado" [@bianrepo]. A contagem é da aula, de 30 de dezembro de 2026.

Logo, a lista de referência é boa para achar **domínio que falta** e fraca para achar **passo sem dono**. Quem usa só o BIAN como gabarito vai dar por completa uma folha que não sabe o que fazer quando o prazo vence.

Um detalhe das notas da versão pede a mesma leitura atenta. O quadro de números mostra 362 cenários de ponta a ponta na 13.0 e os mesmos 362 na 14.0 [@bian14, p. 6]. Mais adiante, o documento lista cinco cenários novos de pagamento [@bian14, p. 21]. Pode ter havido saída de outros cinco, ou o quadro pode não ter sido atualizado. O documento não explica, e nós não sabemos. Número de catálogo também precisa de quem responda por ele.

## A passagem de mão é o lugar onde se perde
O passo sem dono e a conversa repetida nascem no mesmo ponto: a passagem de uma área a outra. A evidência mais forte sobre isso vem de hospitais. Amy Starmer e colegas acompanharam nove hospitais antes e depois de um programa que padronizou a passagem de plantão, com treino. Os erros médicos caíram 23% [@starmer2014].

Três cuidados ao trazer isso para um banco. O estudo comparou antes e depois, e outras mudanças no período podem ter ajudado. O programa incluía treino e acompanhamento, e não só um formulário. E um plantão passa uma pessoa inteira a outra, enquanto uma jornada bancária passa pedaços a muitos lugares.

O que se aproveita é a forma: quem entrega diz o que falta fazer e o que pode dar errado, e quem recebe **repete o que entendeu**. Nas trocas entre sistemas, isso vira três campos: próximo passo, prazo e condição de alarme. Na linha 12 da folha refeita, é exatamente o que faltava.

## Quem achou a falta ficou com ela
Releia a linha 12 da folha refeita: *Pedir a devolução. Prazo: 72 horas. Dona: Dalva.* E lembre por que ela está ali. Dalva cobriu as colunas, viu que ninguém olhava o fim da análise e perguntou em voz alta. A sala agradeceu e escreveu o nome dela.

A agenda de Dalva, quatro meses depois, na Cooperativa Ipê:

- a devolução do Pix, com o plantão de sobreaviso;
- o holerite de Mário, porque foi ela quem notou que ele ia para uma caixa sem dono;
- o segundo cenário, "chegou um alerta externo";
- o trabalho para o qual ela foi contratada, que é cuidar de pagamentos.

Na última sessão de cenários, Dalva leu a folha inteira e disse: "Para mim está tudo certo". Bento, do atendimento, achou estranho. No corredor, ela explicou: "Vi duas faltas. Não tenho mais braço para ver falta."

**A técnica desta aula continua boa. O que falhou foi o que a casa faz com quem a usa bem.** Quem enxerga o passo sem dono vira o dono, e a sala aprende a não enxergar.

### Ninguém fez isso por maldade
A equipe pôs o nome de Dalva porque confiava nela, e porque uma linha vazia é incômoda. Caetano, do aplicativo, calou-se por medo de sobrar para ele, e sentiu alívio. Ivana, a superintendente, gosta de gente que "pega e resolve", e disse isso na festa de fim de ano olhando para Dalva. A própria Dalva aceitou. Era o dinheiro de alguém como Joana.

Dois estudos ajudam a ver a conta. Mark Bolino e William Turnley ouviram 98 casais. Quanto mais iniciativa individual a pessoa tinha no trabalho, na avaliação de quem vivia com ela, maiores eram a sobrecarga, o estresse e o conflito entre trabalho e família [@bolino2005]. Diane Bergeron e colegas examinaram registros de 3.680 pessoas de uma empresa de serviços profissionais, que avaliava por resultado. Entre quem dedicava o mesmo tempo às próprias tarefas, quem gastava **mais** tempo ajudando a casa teve aumentos menores e subiu mais devagar [@bergeron2011].

Lemos os dois resumos. São associações: quem toma mais iniciativa pode ser diferente em muitas outras coisas. E a empresa do segundo estudo media resultado individual; onde a ajuda conta na avaliação, o retrato pode mudar. O recado para a folha é modesto. Uma linha com o nome de alguém é também um pedaço da carreira dessa pessoa.

### Achar e carregar são duas decisões
Rui, que conduz as sessões, levou a Ivana uma mudança na folha. São duas colunas onde havia uma: **quem viu** e **quem responde**. A segunda nunca se preenche na mesma reunião. A linha fica com "sem dono até sexta", e Ivana decide, com uma pergunta obrigatória: *o que sai da mesa dessa pessoa?*

Havia alternativas. Um rodízio de donos divide o peso e põe um prazo de 72 horas na mão de quem nunca viu o caso. Criar um time só para faltas alivia todo mundo e ensina as áreas a empurrar. A Ipê ficou com a decisão da chefia.

A devolução do Pix foi para a tesouraria, que tinha plantão. O holerite ficou com crédito. Dalva manteve o segundo cenário, porque quis.

**O preço.** Entre a reunião e a sexta, a linha fica mesmo sem dono, e um caso real pode cair no buraco. Por isso, para as faltas com dinheiro de cliente correndo, Ivana responde pessoalmente até lá. Ela foi chamada em um domingo. E a tesouraria levou seis semanas para fazer bem o que Dalva fazia em duas horas.

::: exercicio Devolver o que caiu no seu colo
Você apontou um problema e saiu da reunião responsável por ele, sem nada sair da sua mesa. Escreva a mensagem que manda, em até seis frases, a quem distribui o trabalho. Depois escreva a frase que quem conduz a reunião deveria ter dito quando você apontou a falta.
:::
::: solucao
Mensagem: "Na quinta apontei que ninguém avisa a família quando o exame é remarcado, e a linha ficou no meu nome. O problema é sério e quero que alguém cuide dele bem. Hoje isso toma quatro horas por semana e sai do fechamento do mês. Vejo duas saídas: passar à central, que já telefona às famílias, ou ficar comigo, e o relatório de custos vai para o Nilo. Preciso da escolha até terça. Até lá, eu faço as ligações dos casos desta semana". Quem conduz: "Obrigada por ver isso. Quem responde nós decidimos depois, e não precisa ser você".

**Correção, de 0 a 5.** Mantém o problema importante, sem se arrepender de tê-lo apontado (1). Diz o custo em horas e o que deixa de ser feito (1). Dá opções que protegem quem é atendido (1). Pede uma escolha com data e cobre o intervalo (1). A frase de quem conduz separa ver de carregar (1).
:::

**Um degrau acima.** Quem é principal conta, a cada trimestre, quantas linhas cada nome carrega, e desconfia da folha em que só uma pessoa acha faltas. Uma superintendente escuta o próprio elogio. "Pega e resolve" foi dito com carinho, e a sala entendeu a regra: ver custa. No ano em que Dalva parou de falar, a lista de faltas encolheu, e Ivana a mostrou ao conselho como sinal de melhora.

## O exame que protege pode esvaziar quem protegia
Cook, Render e Woods trazem um alerta contra a pressa de consertar. Quem está na ponta cria pontes sobre as lacunas, e a mudança organizacional pode destruí-las sem perceber, além de criar lacunas novas [@cook2000].

Antes da folha refeita, uma pessoa da retaguarda, Marlene, abria por conta própria a tela do diretório do Pix todo fim de tarde. Ninguém pediu. Se a cooperativa automatiza o aviso e muda Marlene de função, ganha o caso comum. E perde o olhar que estranhava uma recuperação parada, um valor esquisito, um cliente que ligou chorando.

Pergunte antes de redesenhar: "o que alguém faz aqui que não está na descrição do cargo?". Ponha a resposta na folha com o nome do trabalho, e com o devido crédito.

## Quando a folha vira teatro
**O cenário aprovado que ninguém usa.** Lemon e Verhoef registram a crítica ao mapeamento feito só com gente de dentro: ele tende a ser voltado para a organização e pouco centrado na pessoa atendida, o que pode explicar por que muitos não funcionam [@lemon2016, p. 79]. Se nenhuma Joana de verdade leu a folha, escreva isso no rodapé.

**A folha que não envelhece.** Breitman e Leite acompanharam cenários ao longo de projetos e viram que raros ficam inalterados. Eles se juntam, se dividem, são consolidados e excluídos. Tratar isso só como troca de versão não é suficiente, porque a mudança transforma a coleção [@breitman1998, p. 7]. A tese de Ulf Bergmann, também na PUC do Rio, trabalha o problema seguinte: a informação que liga requisitos e sistema fica pouco confiável quando cada parte evolui no seu ritmo, e ele propõe registrar as mudanças como transformações para atualizá-la automaticamente [@bergmann2003].

**A avalanche de exceções.** Os mesmos autores dão nome a um efeito conhecido: cada exceção leva a outro cenário, que tem exceções, e a coleção fica ilegível em pouco tempo. Chamam de efeito cascata [@breitman1998, p. 7]. O remédio da aula é escolher pelas consequências: escreva a exceção que muda o que a pessoa ouve, perde dinheiro ou descumpre prazo.

## As exceções têm tipos, e a folha costuma ter um só
Nick Russell, Wil van der Aalst e Arthur ter Hofstede separam cinco tipos de exceção em processos: a tarefa falhou, o prazo venceu, faltou recurso, chegou um aviso de fora, uma regra foi violada [@russell2006, p. 4-6]. Passe a jornada de Joana por eles.

| Tipo | Na jornada | Estava na folha? |
|---|---|---|
| Tarefa falhou | O corte de acesso não respondeu | Não |
| Prazo venceu | As 72 horas passaram | Não |
| Faltou recurso | Não há analista de fraude à noite | Não |
| Aviso de fora | O outro banco discorda da fraude | Não |
| Regra violada | O Pix tem mais de 80 dias | Não |

Nenhuma das cinco estava na primeira folha. Cinco perguntas de um minuto cada deram cinco conversas. As equipes costumam escrever só a primeira linha, porque é a que os programas mostram.

## Quem ligou às 19h10 pode não ser Joana
A folha inteira supõe boa-fé. Leia-a uma vez com outra pessoa no telefone. Quem levou o aparelho pode ter as mensagens, as fotos de documentos e o número da irmã. Se ligar dizendo ser Joana, o que consegue?

O exercício muda o olhar sobre cada troca. Separe as ações em dois grupos.

| Ação pedida por telefone | Se for a Joana | Se for o ladrão |
|---|---|---|
| Cortar o acesso | Estanca o dano | Atrapalha a Joana por uma noite |
| Suspender o cartão | Protege | Atrapalha a Joana por uma noite |
| Trocar o telefone de contato | Ajuda | Entrega a conta |
| Cadastrar aparelho novo | Ajuda | Entrega a conta |

As duas primeiras são seguras mesmo quando a prova é fraca: o pior caso é um incômodo. As duas últimas exigem prova forte, de outro tipo e, se possível, em outro momento. A equipe reescreveu a linha 2: a prova por telefone serve para **fechar** portas. Abrir porta pede outra prova.

A regra resolve um conflito que parecia sem saída. O atendimento queria rapidez, e a segurança queria rigor. Os dois tinham razão, sobre ações diferentes.

## Quem a jornada deixa de fora
**Quem não consegue ligar.** Joana tinha uma irmã por perto e falava a língua do atendimento. Alguém que não usa o telefone por voz, alguém que mora sozinho, um estrangeiro, uma adolescente com conta conjunta: cada um quebra a linha 1. Peça que alguém diga "e se for…" para a **primeira** troca.

**Quem está do outro lado.** A conta que recebeu o Pix pode ser de um golpista ou de alguém cujo nome foi usado. O bloqueio chega aos dois. A folha da Ipê não mostra essa pessoa, e deveria trazer ao menos a frase: "o outro lado também tem uma jornada". Ela está em [aula:pixreal].

**Quem trabalha à noite.** Todo "em minutos" de uma folha é o turno de alguém. Se o cenário cria plantão, o custo e o descanso entram na decisão.

## Quando não escrever um cenário
- **Para medir volume.** A folha conta um caso. Carga se soma em outra tabela.
- **Para decidir se a troca é síncrona.** O cenário mostra a dependência, e o tempo é outra decisão [@bianguia, p. 47].
- **Para substituir uma norma.** A regra do Pix está no regulamento, e a folha é só uma leitura dela, com data.
- **Quando a dúvida é de uma pessoa só.** Pergunte a ela.

# agora
## Um roteiro para noventa minutos
O material é pouco: um caso, uma parede e gente que faz o trabalho. Os tempos são sugestão da aula.

| Minutos | O que fazer | O que sai |
|---|---|---|
| 0 a 10 | Escolher **um** caso com data, pessoa e fim | Uma frase de início e uma de fim |
| 10 a 25 | Listar os acontecimentos, inclusive os de fora | A lista $E$, com o que exige ação |
| 25 a 45 | Escrever as trocas, como são **hoje** | A primeira folha |
| 45 a 60 | Três pessoas, três leituras: quem atende, de onde não sai seta, quem já perguntou | Faltas marcadas |
| 60 a 70 | Pôr horários e achar a troca que não pode esperar | A ordem nova |
| 70 a 85 | Dar dono e data a cada falta | A lista de pendências |
| 85 a 90 | Dizer quem não estava na sala | O convite da próxima vez |

Escreva o que acontece hoje, e não o que deveria. A tentação de corrigir enquanto se escreve apaga justamente o que se veio procurar.

## A ficha de um passo que tinha ficado órfão
| Campo | Pedir a devolução do Pix |
|---|---|
| Acontecimento | O diretório informa que a análise terminou e permite pedir a devolução |
| Como ficamos sabendo | Consulta automática às mudanças de estado, a cada poucos minutos |
| Quem age | O caso, em CustomerCase. Pessoa responsável: Dalva; na folga, Bento |
| O que faz | Confere a análise e pede a devolução, ou registra por que não |
| Prazo externo | 72 horas corridas |
| Prazo da casa | 24 horas |
| Alarme | Com 24 e com 48 horas sem ação; depois de 60 horas, toca o plantão |
| Se vencer | O valor é liberado do outro lado. Avisar Joana no mesmo dia, sem rodeio |
| Como testar | Uma análise simulada que termina na sexta às 17h, antes de um feriado |

## Exercícios
::: exercicio 1. Classifique a falta
Diga se é domínio que falta, passo sem dono ou conversa repetida. (a) O cliente muda de endereço no aplicativo, e a carta do cartão continua indo para o antigo, porque o cartão mantém cadastro próprio. (b) Um cliente morre, e a família não acha quem encerre a conta: cada área diz que é outra. (c) Um documento enviado pela cliente chega ilegível; o sistema marca "ilegível", e nada mais acontece.
:::

::: solucao
**(a)** Conversa repetida em potencial: o dado existe em um lugar e o outro não o recebe. Hoje a cliente terá de contar de novo. Se ninguém respondesse pelo endereço da casa toda, seria também domínio que falta.

**(b)** Domínio que falta **no mapa daquela casa**: o trabalho existe, e ninguém responde. Repare que várias áreas têm pedaços. Falta quem responda pelo resultado inteiro.

**(c)** Passo sem dono. O acontecimento foi percebido e gravado, exige ação, e nenhuma troca sai dele. Quem deveria avisar a cliente?
:::

::: exercicio 2. O prazo e a rotina
Uma contestação precisa de resposta em 48 horas corridas. A equipe confere a fila às 8h e às 16h, só em dias úteis, e leva até 3 horas para responder. A rotina garante o prazo? Qual é a menor mudança que garante?
:::

::: solucao
O maior intervalo vai da sexta às 16h até a segunda às 8h: 8 horas da sexta, 48 do sábado e do domingo e 8 da segunda, 64 horas. Com 3 horas de ação, são 67, acima de 48. Não garante.

Uma conferência no sábado às 16h deixa o maior intervalo em 40 horas, de sábado às 16h a segunda às 8h. Com 3, são 43, dentro das 48. **Mas** uma segunda de feriado leva o intervalo de sábado às 16h a terça às 8h: 64 horas de novo. A mudança que garante sempre é um aviso automático com plantão, ou uma conferência em todos os dias do ano, cujo maior intervalo é de 16 horas.
:::

::: exercicio 3. Perguntar de novo é defeito?
Joana confirma a identidade ao ligar. Dez minutos depois, na mesma ligação, pede para aumentar o limite do Pix. O sistema pede nova confirmação. É conversa repetida?
:::

::: solucao
É repetida e tem motivo. O risco mudou: bloquear é ação que protege, e aumentar limite é ação que expõe. Se um golpista passou pela primeira prova, a segunda, de outro tipo, ainda pode pará-lo. Aplique a pergunta da aula: "se a resposta fosse diferente, faríamos algo diferente?". Sim.

O que seria defeito: pedir **a mesma** prova outra vez, porque quem respondeu à primeira responde à segunda. E, numa conta que acabou de sofrer uma fraude, a boa resposta talvez seja não aumentar limite nenhum naquela ligação.
:::

::: exercicio 4. Ache a cena que ninguém escreveu
Dois sistemas enviam comandos a duas agendas. Cena A: Recepção marca a visita nas duas; depois Reagendamento cancela nas duas. Cena B: Reagendamento cancela nas duas, referindo-se a uma visita antiga; depois Recepção marca nas duas. Escreva uma cena implícita e proponha uma regra que a impeça sem pôr as agendas para conversar.
:::

::: solucao
Agenda 1 recebe "marcar, cancelar". Agenda 2 recebe "cancelar, marcar". Cada uma vê uma cena aprovada. No fim, a primeira está vazia e a segunda tem visita.

**Regra:** cada comando leva o número da visita, e cancelar só vale para o número indicado. Na agenda 2, o cancelamento de uma visita que ainda não chegou fica guardado e se aplica quando ela chegar. As duas terminam iguais, seja qual for a ordem. Falta decidir por quanto tempo guardar um cancelamento sem par, e o que fazer quando ele nunca encontra a visita.
:::

::: exercicio 5. Quantas folhas são precisas?
Uma jornada tem quatro perguntas de sim ou não. Prove que quatro folhas não são suficientes para que todos os pares de perguntas apareçam nas quatro combinações, e mostre cinco que são.
:::

::: solucao
**Quatro não chegam.** Com quatro folhas, cada par de colunas precisa trazer as quatro combinações, uma vez cada. Então toda coluna tem dois "sim" e dois "não". Troque "sim" por "não" em uma coluna inteira, se preciso, para que a primeira folha seja "não" em todas; isso não muda a propriedade. Cada coluna é então definida pela folha, entre as outras três, que também é "não". Há três escolhas e quatro colunas: duas colunas escolhem a mesma folha e ficam idênticas. Colunas idênticas nunca trazem "sim, não". Contradição.

**Cinco chegam.** Escreva 0 para "não" e 1 para "sim": 0000, 0111, 1011, 1101, 1110. Em qualquer par de colunas, a primeira folha dá 00; a folha em que a primeira coluna do par é 0 dá 01; a folha em que a segunda é 0 dá 10; as outras duas dão 11.
:::

## Um caso de qualificação
::: exercicio 6. A jornada da conta de quem morreu
A Cooperativa Ipê recebe 40 comunicações de morte por mês. Os dados são inventados e, em parte, não combinam:

- O atendimento diz que a família liga "três ou quatro vezes" até resolver. A área de contas diz que o prazo médio é de 9 dias.
- A família entrega a certidão ao atendimento, ao cartão, ao seguro e ao empréstimo.
- O débito automático continua até a conta ser encerrada. Em 6 dos últimos 40 casos, a conta foi debitada depois da comunicação.
- O seguro só é acionado se a família perguntar. Ninguém sabe quantas não perguntaram.
- O diretor quer "um cenário por produto". A gerente do atendimento quer um só.
- Há dois meses de orçamento e quatro pessoas.

Escreva em até uma página: quais cenários fazer, que faltas você já enxerga, o que muda primeiro e o que ainda precisa saber.
:::

::: solucao
Há mais de uma boa resposta. Uma delas:

**Quantos cenários.** Um só para o tronco, com a família como quem pede: comunicou, comprovou, parou o que corria, soube o que fazer. Depois, um curto para cada produto que tem regra própria. O desenho por produto repete a organização que faz a família entregar a certidão quatro vezes.

**Faltas visíveis.** *Conversa repetida:* a certidão, quatro vezes. *Passo sem dono:* ninguém avisa a família de que existe um seguro. É o mais grave, porque quem perde não sabe que perdeu. *Domínio que falta, ou em disputa:* quem responde pelo caso inteiro, e não por um produto.

**A troca que não pode esperar.** Suspender os débitos, no primeiro contato. Seis casos em 40 são 15%, e cada um é uma família recebendo uma cobrança em nome de quem morreu.

**O que muda primeiro, em dois meses.** Uma pessoa de referência por família; a certidão recebida uma vez e distribuída; a suspensão no primeiro contato; a consulta ativa ao seguro. Nada disso pede sistema novo.

**Os números que não combinam.** Nove dias pode ser o tempo de **contas**, contado a partir da documentação completa. As "três ou quatro ligações" acontecem antes do relógio começar. Meça da primeira ligação ao último débito, com a família, em 20 casos.

**O que falta saber.** O que a lei permite fazer antes do inventário, com quem é habilitado a dizer. Quantas famílias tinham seguro e não foram avisadas.

**Critérios de correção.** Apontar o aviso do seguro como passo sem dono (2 pontos); pôr a suspensão antes do resto (2); explicar a divergência dos números pela definição do relógio (2); escolher o número de folhas com motivo (2); incluir a família e quem atende na sala (1); chamar a pessoa habilitada para a parte jurídica (1). Perde ponto quem propõe um sistema antes de propor um dono.
:::

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** Dividir as três leituras entre três pessoas acha mais faltas do que três pessoas lendo tudo?

**Método.** Duas folhas de jornadas diferentes, cada uma com 12 faltas plantadas por alguém que não participa. Seis trios. Metade começa com leitura dividida na folha 1 e leitura livre na folha 2; a outra metade faz o inverso. Trinta minutos por folha.

**Medida.** Faltas plantadas encontradas, por tipo, e faltas **não** plantadas que se revelaram reais.

**Ameaças à validade.** Quem faz a segunda folha já aprendeu com a primeira; por isso a ordem se alterna. Faltas plantadas podem ser mais visíveis que as naturais. Seis trios mostram direção, e não tamanho de efeito.

**Cuidados.** Jornadas fictícias, sem caso de cliente real. Resultado por trio, nunca por pessoa.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Grau | Por quê |
|---|---|---|
| Um cenário prova presença, e não ausência | Firme | Segue da definição, e o guia diz que ele não é exaustivo |
| Conferir em dias úteis não garante um prazo de 72 horas corridas | Provada | Conta sobre o pior caso |
| Folhas corretas podem implicar uma cena indesejada | Provada | Resultado formal, com exemplo refeito aqui |
| Listas de referência ajudam a ver o que está ausente | Boa evidência, em três casos | Falta medir se as pessoas aproveitam a pista |
| Padronizar a passagem reduz erro | Boa evidência, em hospitais | O salto para bancos é nosso |
| As três leituras acham a maior parte das faltas | Aposta | É proposta da aula; o projeto de pesquisa testa uma parte |

## Escrever a folha antes, ou tirá-la dos registros?
**A favor de escrever com pessoas.** Só a conversa mostra o que ninguém faz. O registro do sistema não guarda a seta que não existe, e o passo sem dono é exatamente isso. A conversa também cria o combinado: quem escreveu a folha se lembra dela.

**A favor de tirar dos registros.** As pessoas contam o processo que imaginam. O sistema mostra que a confirmação de identidade acontece quatro vezes, e não duas. E mostra os caminhos raros que ninguém lembra de contar.

**Onde cada lado tem razão.** Use o registro para corrigir a folha: ordem, tempo, repetição. Use a conversa para achar a falta e dar dono. Uma equipe que só olha registros conclui que tudo que acontece está registrado. Marlene, que abria a tela todo fim de tarde, não aparecia em registro nenhum como parte do processo.

## Da folha à arquitetura, uma decisão por vez
O cenário termina quando começa a parte técnica, e a tentação é pular direto para o desenho de sistemas. Cada falta leva a uma decisão de tipo diferente.

| O que a folha mostrou | Decisão que pede | Onde estudar |
|---|---|---|
| Domínio que falta | Quem responde pelo resultado e pelo dado | [aula:registrocontrole], [aula:mapacap] |
| Passo sem dono | Aviso, prazo, alarme e pessoa | [aula:eventos], [aula:raciprojeto] |
| Conversa repetida | O que viaja com o pedido, e por quanto tempo vale | [aula:bianapi], [aula:canonico] |
| Ordem que importa | O que estanca o dano primeiro | [aula:saga] |
| Cena que ninguém escreveu | Identificar a que caso cada comando pertence | [aula:idempotente] |

A tabela tem uma utilidade política. Quando alguém diz "isso se resolve com uma plataforma de integração", pergunte qual linha ela resolve. Costuma ser a terceira. As duas primeiras pedem uma pessoa que diga "é meu".

## Um modelo de linguagem escreve a folha por nós?
Ele produz em segundos uma jornada plausível, com domínios do BIAN e verbos no lugar. O perigo está na palavra plausível. As três faltas são justamente os pontos em que a sua casa **difere** do plausível. Uma folha gerada preenche a linha 8 com um domínio que soa bem, e a pergunta "quem cuida da lista de aparelhos?" deixa de ser feita.

Há um uso bom: pedir à ferramenta que **ataque** uma folha escrita por gente. "Que acontecimento de fora falta aqui?", "que ordem diferente quebraria isto?". Ela propõe, e quem conhece o trabalho julga. É a mesma divisão que Uchitel, Kramer e Magee fizeram com as cenas implícitas: a máquina encontra, a pessoa decide se é desejada [@uchitel2004]. E nunca cole em uma ferramenta de fora dados de cliente ou detalhe de defesa contra fraude.

## Problemas em aberto
::: aberto Como saber que uma coleção de cenários é suficiente?
**Pergunta.** Em que ponto uma folha nova deixa de revelar falta nova?
**Método.** Registrar, em dez áreas, quantas faltas inéditas cada cenário trouxe, na ordem em que foi escrito. Depois comparar com os incidentes do ano seguinte.
**Ameaça.** As equipes escolhem primeiro os casos que lembram melhor; a curva pode achatar por falta de imaginação, e não de defeito.
:::

::: aberto A folha refeita sobrevive à operação?
**Pergunta.** Seis meses depois, as trocas acontecem na ordem combinada?
**Dado.** Registros com horário, comparados à folha.
**Ameaça.** O registro só enxerga o que passa por sistema. Um telefonema que resolve o caso parece um desvio.
:::

::: aberto Quem ganha com menos repetição?
**Pergunta.** Levar a prova de identidade de uma área a outra reduz o tempo da pessoa sem aumentar fraude?
**Método.** Sorteio por ligação, com limite de risco e parada combinada.
**Ameaça.** Fraude é rara, e o estudo pode terminar sem casos para comparar. É preciso combinar antes o que se aceita como evidência.
:::

São perguntas da aula. Não encontramos, nesta busca, estudo que as respondesse para cenários do BIAN, e isso não prova que não haja.

## Para a segunda-feira
1. Escolha uma jornada que dói e escreva só a lista de **acontecimentos**, inclusive os que vêm de fora.
2. Ao lado de cada um que exige ação, ponha um nome de pessoa. Onde o lápis parar, está o passo sem dono.
3. Ouça três atendimentos, com autorização, e conte quantas vezes a mesma pergunta é feita.
4. Pegue um prazo externo e calcule: maior intervalo entre conferências, mais o tempo de agir. Compare.
5. Pergunte a quem está há mais tempo na casa: "o que você confere todo dia sem ninguém ter pedido?". Agradeça e escreva.

## O que faria esta aula mudar de opinião
Se a norma do Pix mudar os prazos, a conta das 72 horas precisa ser refeita; a data de leitura está nas fontes. Se um estudo mostrar que as leituras divididas não acham mais do que a leitura livre, o roteiro de noventa minutos perde a parte do meio. E se a sua jornada tem uma área, um sistema e nenhuma passagem de mão, a folha vai confirmar o que você já sabe. Nesse caso, gaste os noventa minutos em outra jornada.
