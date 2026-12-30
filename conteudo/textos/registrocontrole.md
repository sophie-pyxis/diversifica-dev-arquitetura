# ideia
## Três coisas atendem pelo mesmo nome
Alguém diz "o pagamento 7 está errado". A frase pode falar de três coisas. Do **dinheiro**, que foi para a conta errada. Do **trabalho** de mandar o dinheiro, que parou no meio. Ou da **anotação** sobre esse trabalho, que diz "enviado" quando nada saiu. Cada uma se conserta de um jeito, e com pessoas diferentes.

O registro de controle é a terceira, a serviço da segunda. O guia público do BIAN o descreve como o mecanismo que um domínio usa para controlar ou acompanhar **uma ocorrência** do seu trabalho por um ciclo de vida inteiro. Cada domínio tem um só tipo de registro de controle, e é dele que sai a maior parte da informação que os outros pedem [@bianguia2020, p. 21].

::: definicao Registro de controle, nesta aula
O conjunto de informações com que um domínio sabe, a qualquer momento, em que pé está uma ocorrência do seu trabalho, o que já aconteceu com ela e o que ainda pode acontecer. Tem **identidade** (qual ocorrência), **conteúdo** (o que se sabe), **caminho** (o que já houve) e **regra** (o que pode vir). Quem o controla é quem decide a próxima mudança.
:::

As quatro partes são uma arrumação da aula. O guia fala de um conjunto amplo: o que é preciso para conduzir o trabalho, o que pode ser consultado e o que o trabalho produz [@bianguia2020, p. 32]. A última frase da definição é a mais importante. Muita gente **vê** o registro. Muita gente **copia** o registro. Controlar é outra coisa: é poder dizer "agora mudou" e poder dizer "isso não pode".

O que é um Service Domain, e como saber se um trabalho cabe nele, está em [aula:sd]. Aqui a pergunta é o que ele segura na mão.

## O nome é uma soma de duas partes
O nome do registro junta o tipo de coisa com um substantivo que representa o comportamento. O guia chama esse substantivo de artefato genérico. Ele existe para transformar um verbo em algo que se possa guardar: de avaliar sai uma avaliação, de operar sai uma sessão, de registrar fatos sai um registro de lançamentos [@bianguia2020, p. 29 e 32].

A passagem do verbo ao substantivo parece detalhe de gramática. Ela resolve um problema real. Um verbo não tem dono, não tem data e não se consulta. Ninguém pergunta "em que pé está o avaliar?". Perguntam "a avaliação saiu?".

| Se o trabalho é... | ...o que fica na mão é | A pergunta que ele responde |
|---|---|---|
| avaliar | um parecer | qual foi a conclusão, e com que base? |
| processar | um caso em andamento | em que etapa está? |
| gerir | um plano | estamos no rumo? |
| catalogar | uma entrada | qual é o dado certo hoje? |
| operar | uma sessão | está funcionando agora? |
| lançar | um histórico | o que aconteceu, e quando? |

A tabela é da aula e tem seis linhas porque com seis já se lê a maioria dos nomes. O guia de 2020 tem 19 padrões.

## A mesma ideia nasceu na IBM, com outro nome
Em 2003, Anil Nigam e Nathan Caswell descreveram uma técnica usada na IBM e com clientes dela. Partiam de esta observação: qualquer negócio depende de registros. Chamaram de **artefato de negócio** o pedaço de informação concreto, identificável, que se descreve sozinho e que não se divide [@nigam2003].

Quatro anos depois, uma equipe com os mesmos dois autores contou três trabalhos feitos com o método em empresas [@bhattacharya2007]. Kamal Bhattacharya, Richard Hull e Jianwen Su organizaram a ideia em quatro peças: a informação do artefato, o ciclo de vida, os serviços que o alteram e as regras que dizem quando cada serviço pode agir [@bhattacharya2008, p. 3-5]. O exemplo que abre o texto deles é bancário: um pedido de saque.

O guia do BIAN não cita essa linha, e não afirmamos que uma venha da outra. As duas se parecem e se separam em um ponto.

| | Artefato de negócio | Registro de controle do BIAN |
|---|---|---|
| De onde vem | da observação de uma empresa | de uma lista do setor inteiro |
| Operação principal | reconhecer o que já existe | localizar em um catálogo |
| Ciclo de vida | desenhado em detalhe, estado por estado | dito que existe; os estados ficam para o banco |
| Um por domínio? | não é regra | sim |
| Serve bem para | entender uma operação particular | conversar entre bancos e fornecedores |

Na segunda linha há uma discordância de fundo. Nigam e Caswell dizem que a operação central é **reconhecer**, e não classificar: o artefato é uma instância pura, e não o caso de um tipo de uma árvore [@nigam2003]. O BIAN faz o contrário, e começa pela classificação. Você vai precisar dos dois movimentos. Reconheça primeiro, olhando para o seu banco. Classifique depois, para conversar com o resto do mundo.

## "Controle" nasceu como uma segunda via
A palavra guarda uma surpresa que serve a esta aula. O dicionário histórico do francês registra em 1367 a forma antiga de *contrôle* com este sentido: um registro mantido em duplicata para verificar outro [@cnrtl]. O sentido de verificação aparece em 1419.

Na origem, portanto, controlar era ter **dois** registros da mesma coisa, de propósito, em mãos diferentes. Isso parece contradizer tudo o que você acabou de ler, e a contradição ensina. A segunda via medieval não decidia nada. Quem a guardava não podia mudar o que tinha sido pago. Podia comparar e apontar a diferença. A força dela vinha de ser independente e de **não** mandar.

Um banco precisa dos dois arranjos, e o erro é confundir um com o outro. Para **decidir**, um controlador. Para **conferir**, uma segunda via em outra mão. Quando alguém disser "vamos ter um só registro, então podemos desligar a conferência", lembre a Idade Média. Quando alguém disser "temos dois, então estamos seguros", pergunte se a segunda via também muda o estado. A rotina de conferir está em [aula:reconciliar].

## "Controlador", na lei de proteção de dados, é outra coisa
Quem trabalha em banco brasileiro ouve "controlador" em duas reuniões no mesmo dia, com dois sentidos. Na Lei Geral de Proteção de Dados, é a pessoa ou a empresa a quem cabem as decisões sobre o tratamento de dados pessoais [@lgpd, art. 5]. Em regra, é o banco inteiro. Nesta aula, controlador é o domínio, dentro do banco, que decide a próxima mudança de um registro.

A confusão tem efeito prático. Quando Cecília pede a correção de um dado, o direito dela é contra o banco, e não contra o domínio de Vera [@lgpd, art. 18]. Ela não precisa saber quem controla o quê. A divisão interna existe para que o banco consiga cumprir o que deve. Com um só controlador do registro, corrigir é um ato e muitos avisos. Com dois, a correção feita em um lado pode ser desfeita pelo outro na mesma noite.

A lei também olha para as cópias. Quem corrige precisa informar os outros com quem compartilhou o dado, para que repitam o procedimento, salvo quando isso for comprovadamente impossível ou exigir esforço desproporcional [@lgpd, art. 18]. Para avisar, é preciso saber quem copiou. A linha "quem só copia", na ficha que você verá adiante, deixa de ser capricho. O pedido da pessoa titular tem aula própria em [aula:titular].

## Uma ocorrência, o conjunto e a casa
A palavra "registro" engana pelo tamanho. Pode ser uma linha, uma pasta ou um arquivo inteiro. No BIAN, é uma ocorrência: um pagamento, um plano, um turno. O domínio também guarda informação sobre o conjunto das ocorrências e sobre o próprio funcionamento, e o guia trata isso à parte [@bianguia2020, p. 41].

A diferença evita uma armadilha. "Quantos pagamentos foram devolvidos ontem?" não está em registro nenhum. É uma conta sobre muitos. Quem guarda esse número dentro de um registro, por exemplo em um campo "total de devoluções do cliente" na ficha do pagamento, criou um dado que envelhece sozinho.

## Cinco vizinhos que se confundem
**A tabela** guarda. O registro de controle diz o que precisa ser guardado; pode virar uma tabela, dez, ou um documento. **O agregado** diz o que muda junto em uma gravação, e está em [aula:agregado]. **A fonte da verdade** diz em quem acreditar quando dois lugares discordam, inclusive durante uma migração, e está em [aula:fonteverdade]. **O modelo canônico** diz com que formato os sistemas conversam, e está em [aula:canonico]. **O documento de arquivo** prova que algo aconteceu, para quem duvidar anos depois.

O registro de controle encosta em todos. O que só ele responde é: quem decide a próxima mudança desta ocorrência?

# imagine
## O tíquete acerta no fio condutor e esconde a segunda via
A imagem acerta no principal. O tíquete não é o casaco. Ele tem um número, junta o que já aconteceu e diz o que falta. Se a lavanderia trocar de máquina, ele continua valendo.

Ela engana em dois pontos. Um tíquete termina quando o casaco sai. Muitos registros de banco não terminam assim: um cadastro continua por décadas, e um canal de pagamento abre e fecha todos os dias. A próxima parte separa essas formas de durar.

O segundo ponto é o mais importante, e a lavanderia o mostra se você ficar mais um minuto. O tíquete tem **duas vias**. Uma vai com você, a outra fica presa na roupa. As duas têm o número 7. Enquanto só o balcão escreve nas duas, ao mesmo tempo, está tudo bem: a sua é uma lembrança, e a dele é a que vale.

Agora imagine que a costureira, nos fundos, também anote. Ela escreve "falta botão, segurar" na via dela. O balcão, na via dele, escreve "pronto". Você chega às seis, mostra o seu papel, e a resposta depende de quem estiver no balcão. Ninguém mentiu. Ninguém errou o próprio trabalho. Faltou combinar qual das duas anotações decide se o casaco sai.

É disso que trata a parte mais longa desta aula.

# preveja
## O final do nome diz como o tempo passa ali
Você aprendeu a ler o nome de trás para a frente. Dá para ir além de "que comportamento é este" e perguntar: **o que devo esperar do tempo?** Agrupamos os finais que encontramos na versão 14.0 em três formas de durar. O agrupamento é da aula; o BIAN não o faz.

```svg alt="Três formas: uma linha que termina em um quadrado; uma seta com três marcas de mudança que segue adiante; três caixas com pontos dentro, uma por turno" legenda="Na primeira, pergunte pelo resultado. Na segunda, pergunte quando foi a última mudança. Na terceira, pergunte qual turno: os pontos são os pagamentos que passaram por ele."
<svg viewBox="0 0 400 264" font-family="system-ui"><rect width="400" height="264" fill="#0f1419"/><text x="16" y="28" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">Termina com um resultado</text><path d="M24 58H250" stroke="#6aaeff" stroke-width="5"/><circle cx="24" cy="58" r="8" fill="#6aaeff"/><rect x="244" y="46" width="24" height="24" rx="4" fill="#6aaeff"/><text x="284" y="64" font-size="15" fill="#a9b7c6" text-anchor="start">parecer, caso</text><text x="16" y="112" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Continua e recebe mudanças</text><path d="M24 142H262" stroke="#34d399" stroke-width="5"/><path d="M282 142l-22 -11v22z" fill="#34d399"/><circle cx="24" cy="142" r="8" fill="#34d399"/><path d="M80 132V152" stroke="#e6edf3" stroke-width="3"/><path d="M140 132V152" stroke="#e6edf3" stroke-width="3"/><path d="M215 132V152" stroke="#e6edf3" stroke-width="3"/><text x="294" y="148" font-size="15" fill="#a9b7c6" text-anchor="start">cadastro</text><text x="16" y="196" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Abre e fecha em turnos</text><rect x="24" y="212" width="66" height="32" rx="6" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><circle cx="38" cy="228" r="3.5" fill="#e6edf3"/><circle cx="51" cy="228" r="3.5" fill="#e6edf3"/><circle cx="64" cy="228" r="3.5" fill="#e6edf3"/><circle cx="77" cy="228" r="3.5" fill="#e6edf3"/><rect x="108" y="212" width="66" height="32" rx="6" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><circle cx="122" cy="228" r="3.5" fill="#e6edf3"/><circle cx="135" cy="228" r="3.5" fill="#e6edf3"/><circle cx="148" cy="228" r="3.5" fill="#e6edf3"/><circle cx="161" cy="228" r="3.5" fill="#e6edf3"/><rect x="192" y="212" width="66" height="32" rx="6" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><circle cx="206" cy="228" r="3.5" fill="#e6edf3"/><circle cx="219" cy="228" r="3.5" fill="#e6edf3"/><circle cx="232" cy="228" r="3.5" fill="#e6edf3"/><circle cx="245" cy="228" r="3.5" fill="#e6edf3"/><text x="284" y="234" font-size="15" fill="#a9b7c6" text-anchor="start">sessão do canal</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M24 58H244"/></circle></svg>
```

| Forma | Finais que pusemos aqui | Arquivos | O que esperar |
|---|---|---|---|
| **Termina com um resultado** | `Procedure`, `Assessment`, `Transaction`, `Analysis`, `Advice`, `Development`, `Measurement` | 81 | existe um último estado, e depois dele só se consulta |
| **Continua e recebe mudanças** | `Facility`, `Plan`, `Entry`, `Agreement`, `Specification`, `Log`, `Allocation`, `State`, `Strategy`, `Membership` | 133 | não pergunte se acabou; pergunte se está em dia |
| **Abre e fecha em turnos** | `Session` | 25 | muitas coisas passam por dentro de um período |

A soma é 81 + 133 + 25 = 239, os arquivos da versão 14.0 em que o nome do registro pôde ser lido [@bianrepo].

A linha do meio é a maior, e isso contraria a intuição de quem trabalha com processos. Mais da metade dos registros dessa amostra não caminha para um fim. Quem desenha todos eles com "aberto, em andamento, concluído" está forçando um molde de pedido em coisas que se parecem mais com jardins.

::: limite Três casos em que a tabela pode estar errada
`Agreement` termina quando o acordo vence; ficou no meio porque, enquanto vale, ele recebe mudanças. `Development` pode ser um sistema que nunca fica pronto. E `Analysis` às vezes é refeita todo mês sobre a mesma coisa. Uma palavra dá uma boa primeira hipótese. A descrição do domínio e a conversa com quem trabalha nele corrigem.
:::

## Quatro perguntas trocadas
Quando a pergunta combina com a forma errada, a resposta sai estranha, e o sistema leva a culpa.

| Alguém pergunta | A quem | Por que não funciona | A pergunta boa |
|---|---|---|---|
| "O cadastro dela já foi concluído?" | entrada de cadastro | não existe conclusão | "O endereço foi confirmado quando?" |
| "Qual é o estado da sessão do pagamento 7?" | sessão do canal | a sessão tem milhares de pagamentos | "Qual sessão levou o pagamento 7?" |
| "Pode corrigir o lançamento de ontem?" | histórico | fato lançado não se apaga | "Pode lançar o acerto hoje?" |
| "O parecer mudou de ideia?" | avaliação | o parecer foi dado sobre o que se sabia | "Há uma avaliação nova?" |

## Três palpites que costumam falhar
**"Se tem um campo de situação, tem ciclo de vida."** Um campo aceita qualquer texto. Ciclo de vida é a regra que recusa. Pergunte o que acontece quando alguém tenta ir de "cancelado" para "enviado". Se a resposta é "grava", o campo é um rótulo.

**"Dois sistemas com o mesmo número têm o mesmo registro."** Às vezes um tem o registro e o outro tem uma lembrança dele. Às vezes são dois registros sobre a mesma coisa, como o parecer de fraude e a transação. O número igual só diz que os dois falam do pagamento 7.

**"Cópia é sempre um problema."** Cópia com data e sem poder de decidir costuma ser uma boa solução. O problema começa quando a cópia passa a decidir, e quase sempre isso acontece sem anúncio.

# rodar
## A manhã de Noemi, vista por cinco registros
Depois do caso de Cecília, Noemi pediu que cada equipe trouxesse a ficha de uma ocorrência do dia. Os exemplos são inventados. As cinco falam do mesmo pagamento, e nenhuma é cópia da outra.

| Registro | Ocorrência | Nasceu | Mudou | Terminou? |
|---|---|---|---|---|
| Transação do pagamento | pagamento 7 | 10h00 | 10h03, 10h20 | sim, devolvido |
| Parecer de fraude | avaliação do pagamento 7 | 10h01 | não muda | sim, às 10h01 |
| Sessão do canal | canal aberto às 6h00 | 6h00 | 10h12, lentidão | não, fecha às 23h30 |
| Lançamentos da conta | conta de Cecília | 2019 | 10h03 débito, 10h20 crédito | não |
| Cadastro | Cecília | 2019 | não hoje | não |

Leia as colunas do tempo. O pagamento viveu 20 minutos. O parecer nasceu e terminou no mesmo minuto. A sessão tem 17 horas e meia de vida e viu o pagamento 7 passar. A conta e o cadastro são de 2019 e continuam.

Agora a pergunta de Cecília fica clara. "Meu pagamento saiu?" tem resposta em um só desses cinco. Os outros quatro sabem coisas verdadeiras e não respondem.

## O caso que mudou o desenho: a lentidão das 10h12
Às 10h12 o canal ficou lento. A equipe do canal registrou "degradado" na sessão. Um sistema antigo entendeu "problema" e marcou como "pendente" todos os pagamentos daquela sessão. Entre eles estava o 7, que já tinha sido enviado às 10h03.

O erro não foi de programação. Foi de controle. A sessão tem o direito de dizer que ela está lenta. Não tem o direito de mudar o estado de um pagamento, porque não é ela que o controla. O que ela pode fazer é **avisar**, e a transação decide o que o aviso significa para cada pagamento. Para o 7, nada. Para um que estava prestes a sair, esperar.

Noemi escreveu a regra assim: *um registro pode contar a outro o que aconteceu; só o dono muda o próprio estado*. A linha entre avisar e mandar tem uma aula sobre eventos, [aula:eventos].

## Seis formas de viver, com os estados escritos
A manhã mostrou cinco registros. Noemi quis um cartão para as equipes que estavam desenhando fichas novas. Para cada comportamento, escreveu os estados que faziam sentido no Alameda e o erro que mais tinha visto. O BIAN não fixa estas listas; são escolhas do banco inventado.

| Registro | Estados no Alameda | Termina? | Erro que já aconteceu |
|---|---|---|---|
| Caso (`Procedure`) | aberto, em análise, decidido, encerrado | sim | "em análise" sem prazo, por meses |
| Parecer (`Assessment`) | pedido, emitido, substituído por outro | sim | corrigir o parecer antigo em vez de emitir um novo |
| Plano (`Plan`) | em preparação, em vigor, suspenso, encerrado | um dia | marcar "concluído" quando uma meta foi batida |
| Entrada (`Entry`) | válida, em dúvida, inativa | não | apagar quem saiu do banco e perder a prova |
| Sessão (`Session`) | aberta, degradada, fechada | todo dia | mudar o estado do que passa por dentro |
| Lançamento (`Log`) | sem estado; a lista cresce | não | trocar o valor de um lançamento antigo |

A linha do parecer é a que mais surpreende. Um parecer emitido não muda, mesmo que se descubra um engano. Ele dizia o que se concluía às 10h01 com o que se sabia às 10h01. O conserto é emitir outro e ligar os dois. Se você altera o antigo, some a resposta para a pergunta que virá: "o que vocês sabiam quando liberaram?".

A linha da entrada tem um estado que quase ninguém prevê, "em dúvida". Sem ele, a equipe só pode afirmar que o telefone está certo ou apagar o telefone. As duas opções são mentiras quando a verdade é "alguém ligou dizendo que não é mais dele".

## A conta de quem mistura uma sessão com mil pagamentos
Ravi queria um relatório: "quantas coisas aconteceram hoje no meu setor?". Ele juntou tudo em uma tabela com uma linha por acontecimento e o número do pagamento ao lado. O resultado deu 6.000. Noemi contou 3.606. Os dois usaram os mesmos dados.

O dia, em números inventados, foi este. Três sessões, cada uma com dois acontecimentos: abrir e fechar. Mil e duzentos pagamentos, cada um com três: iniciar, enviar e confirmar.

| | Conta | Total |
|---|---|---|
| O que aconteceu | 3 × 2 + 1.200 × 3 | 3.606 |
| A tabela de Ravi | 1.200 × (3 + 2) | 6.000 |
| Diferença | 1.200 × 2 − 3 × 2 | 2.394 |

Como toda linha precisava de um número de pagamento, abrir e fechar a sessão foram repetidos em cada pagamento que passou por ela. No relatório de Ravi, o canal abriu 1.200 vezes.

Quem estuda dados de processos conhece esse efeito. Alessandro Berti, Marco Montali e Wil van der Aalst, em uma revisão de 2023, descrevem três defeitos de contar tudo por um só tipo de caso: acontecimentos que ficam de fora, acontecimentos repetidos em vários casos e várias ocorrências da mesma ação espremidas em um caso [@berti2023, p. 7]. Ravi caiu no segundo.

A saída é a mesma em qualquer ferramenta: conte cada acontecimento no registro que o controla e ligue os registros por seus números. A abertura do canal pertence à sessão. O envio pertence à transação. A transação guarda "passei pela sessão 2".

## Duas perguntas sobre o passado, com respostas diferentes
Uma semana depois, a auditoria perguntou sobre o pagamento 7: "às 10h21, o que o banco sabia?". Parece a pergunta do desafio, e não é. A devolução **aconteceu** às 10h20. O banco só **soube** às 10h24, quando o aviso do outro lado chegou.

| Hora da pergunta | O que era verdade | O que o banco sabia |
|---|---|---|
| 10h05 | enviado | enviado |
| 10h21 | devolvido | enviado |
| 10h30 | devolvido | devolvido |

Se a ficha guarda uma hora só, uma das duas colunas se perde. Com a hora do fato, parece que Ravi mentiu a um cliente às 10h21. Com a hora da anotação, parece que o dinheiro voltou às 10h24, e a conta dos juros sai errada.

Para registros que podem ir parar em uma reclamação ou em uma auditoria, guarde as duas horas em cada linha do caminho: quando aconteceu e quando ficamos sabendo. É um campo a mais. Ele separa um erro de uma informação que ainda não tinha chegado, e isso muda como as pessoas são tratadas.

## Uma ficha em que dá para confiar
No fim da semana, a ficha da transação ficou com esta cara. Ela serve de modelo para qualquer registro que termine com um resultado.

| Parte | No pagamento 7 |
|---|---|
| Identidade | número 7, criado pela transação, nunca reaproveitado |
| Conteúdo | valor, conta de origem, conta de destino, data |
| Caminho | 10h00 iniciado, pelo aplicativo; 10h03 enviado, pela sessão 2; 10h20 devolvido, conta de destino inexistente |
| Regra | de iniciado: enviar ou cancelar; de enviado: confirmar ou devolver; de confirmado ou devolvido: nada |
| Ligações | parecer de fraude 7731; sessão 2; lançamentos 88 e 91 |
| Quem decide | domínio de pagamentos; responde Noemi |
| Quem só copia | tela de atendimento, a cada dez minutos, com a hora à vista |

A primeira passada deixou de fora o estado "confirmado", para caber em um desenho pequeno. Aqui ele entra: um pagamento enviado pode ser confirmado pelo outro lado ou voltar.

As duas últimas linhas quase nunca aparecem em documentação de sistema. São as que resolvem a ligação das 10h05.

# linhas
## O nome lido em câmera lenta: três testes
`PaymentOrderInitiationTransaction` tem quatro palavras coladas. Ler de trás para a frente dá a primeira hipótese. Três testes dizem se ela se sustenta.

1. **Teste do plural.** Ponha o nome no plural e imagine a lista. "As transações de ontem" é uma lista com muitas linhas. "Os cadastros de ontem" soa estranho, e o estranhamento informa: cadastro não é coisa de um dia.
2. **Teste do fim.** Complete: "isto acaba quando...". Se você precisa inventar, a forma de durar é outra.
3. **Teste da pergunta às oito da noite.** Que pergunta alguém faria com urgência sobre uma ocorrência? Se a resposta natural está em outro registro, você está na ficha errada.

Aplique em `FinancialPositionLog`. Plural: "os históricos das contas". Fim: não tem, enquanto a conta existir. Pergunta urgente: "de onde veio este débito?". Bate com um histórico de lançamentos.

## O registro se divide em partes do mesmo tipo
Um registro inteiro é grande demais para muitos pedidos. O guia o divide em pedaços chamados qualificadores de comportamento. A regra de divisão é curiosa: cada pedaço continua sendo do mesmo tipo de comportamento do todo. Um processo se divide em etapas de trabalho; um arranjo de atendimento contínuo, em facilidades do produto. O guia compara isso a um desenho que se repete em escala menor, e pede que os pedaços de um mesmo nível não se sobreponham e cubram o todo [@bianguia2020, p. 34-35].

Contamos quantos pedaços os arquivos da versão 14.0 trazem. A mediana é 3. O maior número é 12, em dois tipos de empréstimo. E 25 dos 239 arquivos não trazem nenhum [@bianrepo].

A divisão interessa a esta aula por um motivo: ela é a primeira resposta honesta para "duas equipes mexem no mesmo registro". Se cada equipe cuida de um pedaço, os pedaços não se cruzam e uma pessoa responde pelo todo, existe divisão de trabalho, e não dois controladores. A palavra que carrega o peso é "se". É suficiente que uma regra envolva dois pedaços, como um limite total que soma o que cada um concedeu, para o problema voltar.

## O limite de dez mil e as duas partes de seis
Veja como pedaços bem divididos viram dois donos. Cecília tem um limite total de crédito de R\$ 10.000. O registro foi repartido: uma equipe cuida do cartão, outra do cheque especial. Cada uma pode conceder dentro do total, e cada uma consulta quanto a outra já concedeu.

Na terça, às 14h, as duas consultam. O cartão vê 0 no cheque especial e aprova R\$ 6.000. O cheque especial vê 0 no cartão e aprova R\$ 6.000. Somados, R\$ 12.000. Ninguém passou do que podia ver.

Os pedaços não se sobrepõem. A regra é que se sobrepõe: "a soma não passa de dez mil" pertence aos dois e a nenhum. Há três consertos, com preços diferentes.

| Conserto | Como fica | Preço |
|---|---|---|
| Devolver a regra ao todo | as duas pedem; quem cuida do registro inteiro aprova | uma consulta a mais em cada concessão |
| Repartir o limite | 5.000 para cada uma, com troca combinada | crédito parado de um lado enquanto falta no outro |
| Aceitar e corrigir | o excesso é visto no fim do dia | alguém precisa tirar o que já foi prometido |

O terceiro só presta se a promessa puder ser desfeita sem ferir a pessoa. Crédito já gasto não pode. A escolha entre os dois primeiros depende de quantas vezes por dia a soma chega perto do teto.

## Uma regra que recusa: o ciclo de vida, escrito
Dizer que um registro tem ciclo de vida é dizer que existe uma tabela de permissões. Na linha, o estado de agora. Na coluna, o movimento pedido. Na casa, o próximo estado ou uma recusa.

| Estado de agora | enviar | cancelar | confirmar | devolver |
|---|---|---|---|---|
| iniciado | enviado | cancelado | recusa | recusa |
| enviado | recusa | recusa | confirmado | devolvido |
| cancelado, confirmado ou devolvido | recusa | recusa | recusa | recusa |

De 20 casas, contando os três estados finais em separado, 4 permitem e 16 recusam. Um ciclo de vida é, em boa parte, uma lista de "não". É por isso que ele se perde quando o estado vira um campo que qualquer tela edita.

A tradição dos artefatos levou essa tabela bem longe. Um grupo da IBM criou uma forma de descrever ciclos por condições de entrada, etapas e marcos alcançados, em vez de um desenho com todas as setas, e provou que três maneiras de definir o funcionamento são equivalentes [@hull2011]. Montserrat Estañol, na tese defendida em Barcelona, combinou diagramas conhecidos com uma linguagem formal para que o modelo pudesse ser entendido por pessoas e conferido por máquina [@estanol2016]. Dos dois, lemos os resumos.

Para um banco, uma planilha com a tabela acima, assinada pela dona do registro, já resolve muita coisa. O passo seguinte é impedir de verdade. Gaurav Gupta, Saumya Shankar e Srinivas Pinisetty construíram um vigia que observa cada alteração de um documento e bloqueia a que desrespeita a ordem combinada. Um dos dois casos do artigo é um pedido de empréstimo [@gupta2024, p. 1].

## O que acontece quando duas mãos movem ao mesmo tempo
Chegamos ao centro da aula. Suponha que o registro esteja em dois lugares e que cada lugar possa mudá-lo. Cada um consulta a **própria** tabela de permissões, que é a mesma, e obedece a ela. Ninguém quebra regra nenhuma. O resultado pode ser impossível.

::: teorema Duas obediências podem somar uma desobediência
Dois controladores têm o registro no mesmo estado. Antes de se falarem, um faz o movimento A e o outro faz o movimento B, ambos permitidos naquele estado. Existe uma história única que contenha os dois e respeite a tabela **se, e somente se**, B é permitido depois de A, ou A é permitido depois de B.
:::

::: demonstracao
Uma história única põe os dois movimentos em fila. Só existem duas filas: A e depois B, ou B e depois A.

Se B é permitido depois de A, a primeira fila respeita a tabela, porque A era permitido no estado de partida. Se A é permitido depois de B, a segunda fila respeita, pelo mesmo motivo. Isso prova uma direção.

Para a outra, suponha que exista uma história que respeite a tabela e contenha os dois. Ela é uma das duas filas. Se é a primeira, B foi feito depois de A, e portanto é permitido ali. Se é a segunda, A é permitido depois de B. Uma das condições vale.
:::

Quando nenhuma das duas vale, chamaremos o par de **conflito sem volta**. Nenhum programa de sincronização resolve, por melhor que seja, porque não há resposta certa para achar. Resta escolher qual dos dois fatos será desmentido.

No pagamento 7, em "iniciado", os dois movimentos possíveis são enviar e cancelar. Depois de enviado, cancelar é recusado. Depois de cancelado, enviar é recusado. É um conflito sem volta. Se o aplicativo cancela e a agência envia, no mesmo minuto, cada um na sua cópia, alguém vai ligar para um cliente com uma notícia ruim.

```svg alt="Do estado iniciado saem dois caminhos ao mesmo tempo: a agência envia e o aplicativo cancela; entre enviado e cancelado não há passagem, em nenhum sentido" legenda="Cada lado obedeceu à regra na sua cópia. Para juntar as duas histórias, um movimento teria de vir depois do outro, e os dois caminhos estão fechados."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><rect x="125" y="12" width="150" height="44" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="200.0" y="39.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">iniciado</text><path d="M160 56L92 112" stroke="#34d399" stroke-width="2.5"/><path d="M240 56L308 112" stroke="#facc15" stroke-width="2.5"/><path d="M84 119l4 -13l9 10z" fill="#34d399"/><path d="M316 119l-13 -3l9 -10z" fill="#facc15"/><text x="56" y="84" font-size="15" fill="#34d399" text-anchor="middle">agência: envia</text><text x="344" y="84" font-size="15" fill="#facc15" text-anchor="middle">app: cancela</text><rect x="14" y="122" width="150" height="56" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="89.0" y="147.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">enviado</text><text x="89.0" y="167.0" font-size="15" fill="#b9c5d2" text-anchor="middle">recusa cancelar</text><rect x="236" y="122" width="150" height="56" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2.5"/><text x="311.0" y="147.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">cancelado</text><text x="311.0" y="167.0" font-size="15" fill="#b9c5d2" text-anchor="middle">recusa enviar</text><path d="M166 140L232 140" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M166 162L232 162" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M190 142L208 160M208 142L190 160" stroke="#fb8b8b" stroke-width="4"/><text x="200" y="210" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">Nenhuma ordem serve</text><text x="200" y="232" font-size="15" fill="#a9b7c6" text-anchor="middle">um dos dois fatos será desmentido</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="2.4s" repeatCount="indefinite" path="M160 56L92 112"/></circle></svg>
```

O teorema vira ferramenta de trabalho. Pegue a tabela, tome cada estado e examine os pares de movimentos. O resultado cai em três grupos.

| Grupo | O que acontece | O que fazer |
|---|---|---|
| **Tanto faz a ordem** | os dois cabem, e o final é igual | dois lugares podem agir; acerte depois |
| **Uma ordem só** | cabem, se um for antes | acerte depois, com cuidado: a ordem que vale pode não ser a das horas |
| **Conflito sem volta** | não cabem | um só controlador, sempre |

Um caso merece aviso à parte: o **mesmo** movimento feito duas vezes. Os dois lados enviam o pagamento 7. No registro, parecem um só, e a conciliação junta os dois com alegria. No mundo, o dinheiro saiu duas vezes. A tabela não vê isso, porque o efeito está fora dela. Movimento que mexe no mundo pede um controlador só, mesmo quando a tabela parece inofensiva. As condições gerais em que regras dispensam combinação prévia estão em [aula:agregado], e o custo de sincronizar nos dois sentidos, em [aula:bidirecional].

## Ter o mesmo valor não é ter o mesmo registro
Dois sistemas guardam a rua de Cecília. São dois controladores do mesmo registro? O guia trata um caso parecido, o do endereço residencial, e a resposta é instrutiva. O cadastro governa o endereço de moradia: confere, atualiza e diz quão confiável ele é. A área que envia correspondência guarda um endereço **de entrega**. Os valores podem ser idênticos hoje. São conceitos diferentes, porque a pessoa pode pedir que a carta vá para outro lugar durante as férias [@bianguia2020, p. 68-69].

O teste que tiramos dali é este: **se um mudar, o outro está errado?**

| Mudou | O outro ficou errado? | O que existe |
|---|---|---|
| A moradia, no cadastro; a entrega continua antiga por escolha da pessoa | não | dois registros, dois donos, tudo certo |
| A moradia, no cadastro; a cópia na tela de atendimento continua antiga | sim | um registro e uma cópia atrasada |
| A moradia, no cadastro; o crédito tem outra moradia, que ele mesmo confirmou | os dois dizem que não | dois controladores do mesmo registro |

A terceira linha é a única grave. Repare em como ela nasce: o crédito pediu um comprovante, conferiu e gravou. Fez um bom trabalho. Não avisou ninguém.

O guia afirma que, no desenho por componentes, toda informação da empresa pode ser atribuída a um só domínio governante, e reconhece o preço: buscar em um lugar só pode trazer espera e limite de acesso [@bianguia2020, p. 67 e 73]. Escolher um dono é comprar certeza com demora.

## Entregar o controle: um momento em que ninguém manda
Decidir que haverá um só controlador é metade do caminho. A outra metade é passar o controle de quem o tinha para quem vai ter. O perigo mora no meio. Se o novo começa antes de o antigo parar, há dois donos por alguns minutos. Se o antigo para antes de o novo começar, não há nenhum.

A saída segura prefere o segundo perigo ao primeiro. Fecha-se o antigo, confere-se, abre-se o novo. No intervalo, os pedidos esperam. Para uma ocorrência que mexe em dinheiro, esperar dois minutos é um incômodo, e decidir duas vezes é um prejuízo.

Quatro coisas precisam atravessar juntas, e a quarta é a que se esquece.

1. **A identidade.** O mesmo número, ou uma tabela que ligue o antigo ao novo.
2. **O caminho.** O histórico, e não só o último estado. Sem ele, o novo dono não sabe responder sobre ontem.
3. **A regra.** A tabela de movimentos, inclusive as recusas.
4. **As promessas em aberto.** O cancelamento que alguém pediu às 9h58 e ainda não foi decidido; a resposta prometida para sexta.

A prova de que fechar primeiro é seguro, com o cuidado que ela exige, está em [aula:fonteverdade], e o planejamento do corte em [aula:corte]. O que cabe a esta aula é a quarta linha: um registro tem mais do que passado. Tem compromissos.

## O padrão sugere como o registro nasce, e só sugere
Existe uma expectativa razoável de que o comportamento determine como um registro começa. Um cadastro nasce por inclusão; uma avaliação nasce quando alguém pede um parecer. O guia de 2020 dizia que, dos cinco termos de criação, um só se aplica a cada padrão, e avisava que isso era o ponto de partida, sujeito a exceções [@bianguia2020, p. 37-38].

Conferimos na versão 14.0. Em 231 arquivos deu para ler o nome do registro e o termo de criação. Em 208, ou 90%, o termo é o mais comum daquele final. Em 23, é outro. Sete finais aparecem com dois termos. `Specification`, por exemplo, se divide ao meio: cinco arquivos usam um termo, cinco usam outro [@bianrepo].

A consequência é prática. O final do nome dá uma boa aposta. Para escrever um pedido de verdade, abra o arquivo daquele domínio. As operações e os termos têm aula própria em [aula:bianapi].

## Quando o padrão de um domínio muda
Nas notas da versão 14.0, cinco domínios trocaram de padrão. Todos saíram de "cumprir um arranjo de serviço". Dois foram para "combinar termos"; três, para "aconselhar" [@bian14, p. 12]. No repositório, `ConsumerAdviceFacility` virou `ConsumerAdvice`.

Parece troca de etiqueta. Percorra as três formas de durar e veja o tamanho. Um serviço contínuo fica aberto, recebe mudanças e não acaba. Um conselho é dado e termina. Quem desenhou o registro como arranjo aberto tem uma pasta por cliente, com situação "ativa". Quem o lê como conselho precisa de uma ficha **por conselho**, com data, quem aconselhou e o que foi dito. Em caso de reclamação, a segunda responde, e a primeira não.

Antes de seguir uma mudança dessas, faça quatro perguntas. Quantas ocorrências passarão a existir onde havia uma? O que acontece com as abertas? Quem de fora guarda o número antigo? O que o nosso banco faz de verdade: mantém um serviço ou dá conselhos? A última vem antes das outras. O catálogo pode ter corrigido um erro dele, e o seu desenho pode já estar certo.

# quebre
## Quatro cenas que se parecem, e só uma é grave
"Dois sistemas têm o mesmo registro" descreve situações muito diferentes. Antes de abrir um projeto, descubra em qual você está.

| Cena | Como reconhecer | Gravidade |
|---|---|---|
| **Lembrança**: um decide, o outro copia | o segundo nunca muda por conta própria | baixa, se mostrar a data |
| **Pedaços**: cada um cuida de uma parte | nenhuma regra soma os pedaços | baixa, com alguém respondendo pelo todo |
| **Turmas**: cada um cuida de um grupo de ocorrências | cada ocorrência está em um só lugar | média; o perigo é a ocorrência que cabe nas duas |
| **Dois donos**: os dois decidem sobre a mesma ocorrência | os dois mudam o mesmo estado | alta |

A terceira cena é comum em bancos que compraram outros bancos. Clientes de um lado ficam no sistema A; os do outro, no B. Funciona até o dia em que uma pessoa é cliente dos dois.

Para distinguir a primeira da quarta, não pergunte aos responsáveis. Os dois dirão que o outro só copia. Procure uma ocorrência em que os valores são diferentes e veja, no histórico de cada lado, quem mudou por decisão própria.

## Cinco portas por onde entra o segundo dono
Ninguém decide ter dois controladores. Nos casos que inventamos para esta aula, e nos relatos que lemos, o segundo dono chega por caminhos bem-intencionados.

1. **A tela de emergência.** O sistema principal caiu, e alguém criou um jeito de gravar em outro lugar. O sistema voltou. A tela ficou.
2. **A cópia que aprendeu a corrigir.** Era só leitura. Um dia o dado estava errado, a correção demorava, e a cópia ganhou um botão.
3. **A compra de outro banco.** Dois sistemas bons, cada um controlando os seus, até aparecer a primeira pessoa que é cliente dos dois.
4. **O fornecedor.** O pacote comprado traz o próprio cadastro e só funciona se for ele a mandar.
5. **A exceção com nome.** "Só a Marta pode mudar direto na base." Marta é cuidadosa. E é um segundo controlador.

Para cada porta existe uma pergunta de prevenção. Quando a tela de emergência será desligada? Quem atende o pedido de correção, e em quanto tempo? Quem decide sobre o cliente que está nos dois? O contrato diz quem controla? Por que Marta precisa disso toda semana? A última costuma revelar um movimento que falta na tabela de estados.

## A justiça brasileira já escreveu os três tipos de confusão
O Código de Processo Civil precisa responder a uma pergunta idêntica: quem decide este caso? Ele diz que há conflito de competência em três situações [@cpc2015, art. 66]. A tradução para registros é nossa.

1. **Dois ou mais juízes se declaram competentes.** Dois donos.
2. **Dois ou mais se consideram incompetentes, e um atribui ao outro.** Nenhum dono. É a cena dos quatro times que dizem "não é nosso".
3. **Surge controvérsia sobre reunir ou separar processos.** Discute-se se isto é um registro ou dois.

A lista cobre um caso que costuma ser esquecido em arquitetura, o segundo. Um registro sem controlador não gera divergência nem alarme. Ele envelhece em silêncio.

Mais úteis ainda são as regras do que fazer. Enquanto o conflito não é decidido, um dos juízes é designado para resolver, em caráter provisório, as medidas urgentes [@cpc2015, art. 955]. E quem decide o conflito diz qual é o competente **e também se valem os atos praticados pelo outro** [@cpc2015, art. 957].

São as duas coisas que faltam na maioria dos planos de "vamos unificar". Quem atende a urgência até lá? E o que fazemos com as mudanças que o lado errado já gravou? A segunda pergunta tem três respostas possíveis: valem, não valem, ou valem depois de conferidas uma a uma. Escolha por escrito.

## Um caso brasileiro em escala nacional: a venda que ainda vai ser paga
Uma padaria vende no cartão e recebe em cerca de 30 dias. Esse dinheiro a receber tem valor hoje: ela pode vendê-lo com desconto ou dá-lo como garantia de um empréstimo. Surge o risco óbvio. E se a mesma venda futura garantir dois empréstimos?

A norma brasileira definiu primeiro o que é **uma ocorrência**. A unidade de recebíveis é identificada por quatro coisas: quem vai receber, o arranjo de pagamento, a empresa que credenciou a loja e a data de liquidação [@bcb264, art. 2]. Só depois de dizer o que é "a mesma" faz sentido proibir duas.

Existe mais de uma empresa autorizada a registrar esses recebíveis. A norma exige que os sistemas delas conversem e permitam verificar que o registro é único [@bcb264, art. 16]. A forma de cumprir está em uma convenção entre as registradoras, publicada pelo Banco Central. Lemos a versão de 1º de julho de 2025.

```svg alt="A credenciadora tem conexão ativa com a registradora 1; o pedido à registradora 2 é recusado depois que ela consulta a base comum" legenda="A base comum não guarda uma terceira versão. Ela responde a uma pergunta: quem já tem? Desenho da aula, a partir da convenção e da norma."
<svg viewBox="0 0 400 294" font-family="system-ui"><rect width="400" height="294" fill="#0f1419"/><rect x="12" y="16" width="128" height="52" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="76.0" y="39.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Credenciadora</text><text x="76.0" y="59.0" font-size="15" fill="#b9c5d2" text-anchor="middle">traz as vendas</text><rect x="216" y="8" width="172" height="60" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="302.0" y="35.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Registradora 1</text><text x="302.0" y="55.0" font-size="15" fill="#b9c5d2" text-anchor="middle">controla o registro</text><rect x="216" y="118" width="172" height="52" rx="9" fill="#2a2140" stroke="#c084fc" stroke-width="2.5"/><text x="302.0" y="141.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Base comum</text><text x="302.0" y="161.0" font-size="15" fill="#b9c5d2" text-anchor="middle">só aponta quem tem</text><rect x="216" y="220" width="172" height="60" rx="9" fill="#232c38" stroke="#94a3b8" stroke-width="2.5"/><text x="302.0" y="247.0" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Registradora 2</text><text x="302.0" y="267.0" font-size="15" fill="#b9c5d2" text-anchor="middle">consulta e recusa</text><path d="M140 40H206" stroke="#34d399" stroke-width="3"/><path d="M216 40l-12 -6v12z" fill="#34d399"/><text x="178" y="30" font-size="15" fill="#34d399" text-anchor="middle">ativa</text><path d="M76 68V250H206" fill="none" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="7 5"/><path d="M216 250l-12 -6v12z" fill="#fb8b8b"/><text x="140" y="240" font-size="15" fill="#fb8b8b" text-anchor="middle">recusado</text><path d="M302 68V110M302 220V178" stroke="#c084fc" stroke-width="2.5"/><path d="M302 118l-6 -11h12zM302 170l-6 11h12z" fill="#c084fc"/><text x="150" y="140" font-size="15" fill="#a9b7c6" text-anchor="middle">uma conexão</text><text x="150" y="160" font-size="15" fill="#a9b7c6" text-anchor="middle">por vez</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M302 220V178"/></circle></svg>
```

| Peça do desenho | O que a convenção diz | O princípio por trás |
|---|---|---|
| Uma conexão por vez | a credenciadora só mantém conexão ativa com uma registradora, podendo separar por unidade de negócio [@convencao2025, p. 7] | um dono por turma de ocorrências |
| Consulta antes de aceitar | a registradora consulta uma base comum; se já houver registro em outra, recusa e informa [@convencao2025, p. 33] | recusar na entrada, e não conciliar na saída |
| Base que só aponta | a base comum serve para direcionar a troca de informações entre as registradoras envolvidas [@convencao2025, p. 3] | um índice de quem controla, sem virar um terceiro dono |
| Mudança de casa | a credenciadora pode trocar de registradora, levando registros e contratos, e a conexão nova substitui a antiga [@convencao2025, p. 8] | o controle se transfere inteiro |
| Conferência com prazo | conciliações mínimas diárias, semanais e mensais, conforme a informação [@bcb264, art. 11 e 15] | regra boa também é conferida |

Repare no que **não** foi feito. Ninguém escolheu uma empresa única para o país. Ninguém deixou todas escreverem para acertar depois. A solução foi repartir por turmas, com troca possível, índice comum e recusa na porta.

Há um detalhe para quem projeta. As informações sobre conexões e sobre novos recebedores devem entrar na base comum em até uma hora, respeitada a grade de horários [@convencao2025, p. 8]. Uma hora é uma janela. O desenho a torna pouco perigosa porque a disputa pela mesma ocorrência já foi evitada antes, pela regra da conexão única.

A pesquisa brasileira sobre o tema está começando. Guilherme Anzoategui, em dissertação de 2025 na Universidade de São Paulo, atribui ao registro mais segurança jurídica e a eliminação do risco de duplicidade [@anzoategui2025]. Julio Martins, em dissertação de 2024 na Fundação Getulio Vargas, reconhece o avanço e aponta lacunas na clareza das normas, que geram incerteza entre os financiadores [@martins2024]. Lemos os dois resumos.

## E se ninguém aceitar que o outro seja o dono?
Dentro de um banco, alguém pode decidir quem controla. Entre empresas, muitas vezes ninguém pode. O caso dos recebíveis foi resolvido porque existe um regulador. Sem ele, surge a proposta de um registro repartido entre todas, em que nenhuma manda sozinha e as regras de mudança rodam em um programa comum.

Marleen van Wingerde e Hans Weigand estudaram essa combinação. Para eles, quando artefatos e seus ciclos de vida são divididos entre organizações, uma fonte única é preferível, e contratos programados em uma rede de blocos podem mantê-la sem administração central [@wingerde2020]. Lemos só o resumo, que apresenta uma análise conceitual e não uma medida de resultado.

Repare no que a proposta conserva. Continua existindo **uma** sequência de mudanças aceita por todos, e uma tabela que recusa. O que muda é quem aplica a tabela: em vez de uma pessoa nomeada, um acordo entre as participantes. O teorema dos pares sem volta continua valendo. Alguém, ou algum mecanismo, precisa pôr enviar e cancelar em fila.

E três perguntas do Alameda voltam maiores. Quem altera a regra quando ela estiver errada? Quem desfaz uma mudança que a regra aceitou e a justiça não? A quem uma pessoa reclama? Se as respostas apontarem para um comitê, compare o custo com o de um regulador e uma base comum.

## O dono único também cobra pedágio
A história teria um final feliz se terminasse ali. Em 2024, o Banco Central publicou uma análise do funcionamento desse mercado, e o diagnóstico merece ser lido por qualquer pessoa que defenda "um só controlador".

Se cada recebível está em uma só registradora, ela é a única que pode informar sobre ele. A análise usa a expressão **monopólio local** e a aponta entre as causas do problema [@air2024, p. 8 e 10]. Quem queria emprestar precisava consultar a registradora do outro lado e pagar por isso. As tarifas de 2024 para o mesmo serviço variavam muito: na consulta de agenda, a mais alta era 6,54 vezes a mais baixa [@air2024, p. 13]. Vários financiadores relataram que o preço inviabilizava oferecer crédito a clientes de certas credenciadoras [@air2024, p. 8].

A diretoria do banco concluiu, em voto de maio de 2025, que o modelo de tarifas acertado entre as empresas não conseguia reduzir de fato o custo dos financiadores [@voto51, p. 2]. A proposta foi um teto.

Traga a lição para dentro de casa. Quando você nomeia Noemi controladora do pagamento, dá a ela o poder de dizer sim, não e "daqui a três semanas". O pedágio interno raramente é em dinheiro. É a fila, o formulário, a reunião. Por isso a nomeação precisa vir com três obrigações escritas: em quanto tempo ela responde, o que não pode recusar, e a quem se recorre.

## Do outro lado do mundo, vários papéis para o mesmo metal
Em 2014, investigações no porto chinês de Qingdao expuseram uma empresa que comercializava metais. Segundo a revista especializada Global Trade Review, ela usou recibos de armazém falsos para obter vários empréstimos com a mesma carga de cobre e alumínio. A reportagem fala em perdas internacionais estimadas acima de 1 bilhão de dólares e em mais de 3 bilhões de exposição de bancos chineses [@gtr2017]. São estimativas de imprensa.

O recibo era o registro de controle. O metal estava lá, ou uma parte dele estava, e isso não ajudava ninguém: quem tinha o papel não tinha como saber se havia outro. Uma das respostas do mercado foi um registro eletrônico central, em que, segundo o responsável pelo projeto, o sistema não permite dois recibos iguais [@gtr2017]. É a fala de quem vende a solução, e mostra bem a ideia: trocar a confiança em cada papel pela impossibilidade de emitir o segundo.

O caso ensina um limite. Nenhum registro único garante que o metal existe. Ele garante que não há duas promessas sobre a mesma ficha. A ligação entre a ficha e o mundo continua dependendo de alguém ir até o galpão.

## Dois arquivos do próprio BIAN com o mesmo registro
Procuramos, na versão 14.0, nomes de registro usados por mais de um arquivo. Entre os 239 lidos, há um caso. `TrustServices` e `CorporateTrustServices` marcam as suas operações com o mesmo nome, `CorporateTrustServicesFacility`. O mesmo se repete em todas as versões desde a 10.0 [@bianrepo].

As descrições são diferentes. Um fala de serviços fiduciários para clientes de alto patrimônio. O outro, de instrumentos de dívida de empresas e contas de garantia. Os pedaços em que os dois se dividem também não são iguais.

Pode ser um engano de etiqueta que ninguém corrigiu. Pode ser uma sobra de quando eram um só. Não sabemos, e seria injusto concluir mais do que isso. O achado serve por dois motivos. Mostra que um catálogo mantido por gente experiente carrega, por cinco versões, uma ambiguidade que um programa de vinte linhas encontra. E sugere rodar o mesmo programa no **seu** catálogo antes da próxima reunião.

## Quando todos podem dizer não
Até aqui, o perigo foi ter gente demais podendo mudar. Existe o perigo simétrico. Michael Heller descreveu, em 1998, as lojas vazias de Moscou enquanto as barracas da calçada estavam cheias. Muitos órgãos podiam impedir o uso de cada loja, e nenhum podia sozinho autorizar. Quando direitos de excluir se acumulam, o recurso fica parado [@heller1998].

Em um banco, isso acontece quando a solução para "dois donos" é exigir que os dois aprovem. Pagamentos, risco, jurídico e atendimento precisam concordar para mudar um estado. Não há mais divergência. Também não há mais mudança: a ocorrência fica "em análise" por semanas, e alguém cria uma planilha para tocar a vida. A planilha vira o segundo controlador.

Um dono e vários **consultados** com prazo resolve melhor que vários donos com veto. Se o silêncio de um consultado significa "pode seguir", escreva isso.

## O que ainda não foi mostrado
A linha dos artefatos tem mais de vinte anos, e convém saber o que ela sustenta. Os relatos de uso nas empresas, como o de Bhattacharya e colegas, foram escritos por quem criou o método. Há bastante trabalho formal sobre como verificar modelos. A revisão de Berti e colegas diz que a adoção de técnicas de análise por objetos em casos reais continua limitada [@berti2023, p. 1]. Não encontramos, nesta busca, estudo que compare bancos com e sem um controlador por registro.

Vera Künzle e Manfred Reichert acrescentam um motivo para a dificuldade. Ao estudar processos que os sistemas de fluxo não atendiam bem, viram que era preciso tratar duas alturas ao mesmo tempo: o comportamento de cada objeto e a interação entre eles [@kunzle2011]. Um registro bem controlado é metade do trabalho. A outra metade é a conversa entre registros, e está em [aula:biancenario].

## Quem fica preso no estado errado
"Recusado", "inativo", "em análise". Para o sistema, são valores. Para alguém, é o salário do mês. O ciclo de vida desenhado por quem opera costuma ter estados para tudo que a operação precisa, e nenhum para o que a pessoa vive: "esperando vocês há nove dias".

Bowker e Star estudaram o que classificações fazem com quem não cabe nelas, e insistem que cada escolha dá vantagem a alguns e sofrimento a outros [@bowker1999]. Três cuidados cabem em qualquer tabela de estados. Todo estado de espera tem prazo e responsável. Toda recusa tem motivo escrito em português comum. E existe um movimento para o caso que o desenho não previu, com uma pessoa do outro lado.

::: debate Um ciclo de vida bem amarrado ajuda ou engessa?
**Ajuda.** Sem uma lista de "não", o pagamento cancelado sai mesmo assim. Quem já respondeu a um cliente sobre dinheiro enviado duas vezes sabe o valor de uma recusa automática.

**Engessa.** O trabalho real tem exceções que ninguém previu. Se o sistema só aceita o que está na tabela, as pessoas trabalham por fora e atualizam a ficha no fim do dia, com o que a ficha aceita. O registro fica perfeito e falso.

**Como a aula lê.** Separe os movimentos em dois grupos. Os que mexem em dinheiro, em direito de alguém ou em prova recebem regra dura. Os outros recebem registro livre, com quem fez e por quê. E conte as exceções por mês: quando a mesma aparece cinco vezes, ela é um movimento que falta na tabela.
:::

# agora
## Um roteiro para quando dois domínios dizem "é meu"
O roteiro tem o nome de audiência porque copia, com liberdade, a ideia do código de processo: alguém decide, há uma medida provisória, e os atos do lado que perdeu recebem um destino. Cabe em uma hora e meia, com uma ocorrência real na mesa.

| Passo | Tempo | O que sai dele |
|---|---|---|
| 1. Escolher uma ocorrência em que os dois discordam | 10 min | um número, dois valores |
| 2. Ler o caminho dela nos dois lados, em ordem de hora | 20 min | a primeira linha em que se separaram |
| 3. Dizer em qual das quatro cenas estamos | 10 min | lembrança, pedaços, turmas ou dois donos |
| 4. Fazer o teste "se um mudar, o outro está errado?" | 10 min | um registro ou dois |
| 5. Listar os movimentos e marcar os conflitos sem volta | 15 min | os movimentos que exigem um só dono |
| 6. Nomear quem decide e o que ele deve aos outros | 10 min | nome, prazo de resposta, a quem recorrer |
| 7. Medida provisória | 5 min | quem atende a urgência até a mudança |
| 8. Destino das mudanças que o outro lado gravou | 10 min | valem, não valem ou serão conferidas |

O passo 3 encerra muitas audiências. Descobre-se que um dos lados só copiava, e o trabalho vira pôr a data na tela.

O passo 6 tem uma regra de cortesia que evita meses de resistência: antes de nomear, pergunte a cada lado o que ele perderia. Quem deixa de controlar costuma ter um motivo prático para ter começado, como um pedido que ninguém atendia. Se o motivo continuar sem resposta, a segunda anotação volta com outro nome.

## A ata, preenchida
| Campo | Audiência sobre a moradia do cliente, Banco Alameda (fictício) |
|---|---|
| Ocorrência examinada | moradia de Cecília: rua A no cadastro, rua B no crédito |
| Onde se separaram | março; o crédito conferiu um comprovante e gravou só no seu lado |
| Cena | dois donos |
| Decisão | o cadastro controla a moradia; o crédito guarda o comprovante e pede a mudança |
| O cadastro deve | responder a um pedido com comprovante em até 10 minutos, no horário do atendimento |
| Não pode recusar | pedido com comprovante válido de menos de 90 dias |
| A quem recorrer | coordenação de dados, no mesmo dia |
| Provisório, até 30 de abril | o crédito continua gravando e manda uma lista diária ao cadastro |
| Mudanças já gravadas | 214 casos diferentes; conferidos um a um, começando por quem tem contrato em andamento |
| O que mudaria a decisão | o cadastro não cumprir os 10 minutos por duas semanas seguidas |

O último campo protege a todos. Ele diz que o controle é uma tarefa com condições, e não um título.

## Uma frase para cada pessoa na sala
**Para quem vai perder o controle:** "A sua conferência foi boa, e foi ela que mostrou o erro. O que muda é quem grava. O que você precisa receber, e em quanto tempo?"

**Para quem vai ganhar:** "A partir de abril, quando estiver errado, ligam para você. Do que você precisa para aceitar isso?"

**Para a chefia:** "Hoje temos 214 clientes com duas moradias. A mudança custa três semanas de uma pessoa e uma consulta a mais por contrato."

**Para quem atende:** "Até 30 de abril, se as duas telas discordarem, vale a do crédito. Depois, vale a do cadastro. Este papel fica ao lado do telefone."

## Três semanas depois, ninguém mais lia o comprovante
A audiência sobre a moradia deu certo. O cadastro, de Vera, controla o endereço. O crédito pede a mudança e guarda o comprovante. Os pedidos são respondidos em menos de 10 minutos, dentro do combinado.

Em maio, Noemi separa 40 mudanças e olha os comprovantes. **Quatro não serviam**: dois tinham mais de 90 dias, um era de outra pessoa e o último, ilegível. Uma em cada dez. Antes da audiência, o crédito achava problema em 5 de cada 60, e nenhum desses virava endereço gravado.

Ela pergunta a Ivo, que conferia os comprovantes no crédito havia seis anos. "Agora quem manda é a Vera." Pergunta a Vera. "Em dez minutos eu gravo. Quem confere é quem recebeu o papel."

### Leia a ata antes de ler as pessoas
A explicação mais simples está na linha "Decisão": *o crédito guarda o comprovante e pede a mudança*. Há dois verbos, guardar e pedir. **Ninguém escreveu conferir.** Ivo e Vera cumprem o que foi assinado, e cada um supõe que o outro faz o resto.

Há uma segunda camada, e convém tratá-la como hipótese. Até março, Ivo decidia. Dizia "este não vale" e ligava para o cliente. Depois da audiência, passou a mandar papéis para outra pessoa decidir, e a meta da equipe dele perdeu a linha "comprovantes conferidos". A conferência era a parte do trabalho em que ele era bom.

Björn Bartling, Ernst Fehr e Holger Herz criaram um experimento para medir quanto vale o direito de decidir, descontado o ganho que ele traz. A grande maioria das pessoas dava valor à decisão **em si**, além do resultado [@bartling2014]. Lemos o resumo. É um laboratório, e ele não diz por que Ivo parou. Sugere que tirar uma decisão de alguém tem um custo, mesmo quando tudo o mais fica igual, e que esse custo não apareceu na ata.

### Onde pôr o verbo que falta
| Saída | O que resolve | O que cria |
|---|---|---|
| Devolver a gravação ao crédito | Ivo volta a conferir | O segundo dono, que a audiência acabou de encerrar |
| Vera confere tudo | Uma pessoa responde por tudo | 60 por semana, a 6 minutos: 6 horas a mais, e adeus aos 10 minutos |
| Ivo confere e **assina** | O papel é lido por quem fala com o cliente | O pedido para quando ele falta |

Vera teme a terceira: "Se ele assina, ele manda no meu registro". O teste desta aula responde. Ivo muda o estado do endereço? Não. Ele produz outra coisa: um **parecer** sobre o comprovante, com data, conclusão e autor. É um registro separado, que termina com um resultado, e o dono dele é Ivo. O endereço continua com um só controlador, que agora recusa pedido sem parecer.

São dois registros, com dois donos. A briga era sobre um deles, e o outro não tinha nome.

Noemi leva a proposta aos dois juntos e começa por Ivo. "Na audiência, a gente perguntou o que você perderia. Você disse 'nada', e eu não insisti. Devia ter insistido."

**O preço.** Ivo volta a ter o nome em cada parecer, e portanto em cada erro. Precisa treinar uma substituta, porque na semana em que faltou doze contratos esperaram. E as três semanas de mudanças sem leitura, 180 ao todo, têm de ser revistas: são 18 horas.

::: exercicio Que verbo falta?
Uma ata diz: "A área de compras cadastra o fornecedor. O jurídico recebe o contrato. O financeiro paga". Ache o verbo que ninguém recebeu, escreva a linha que falta e a pergunta que faria a quem deixou de decidir.
:::
::: solucao
Falta **conferir** que o contrato corresponde ao fornecedor e à conta em que se vai pagar. Linha: "O jurídico emite um parecer sobre o contrato em dois dias, com nome e data. O financeiro recusa pagamento sem parecer. Na ausência, responde a substituta indicada". Pergunta: "Antes, você barrava alguma coisa. O que era, e quem barra agora?".

**Correção, de 0 a 5.** Acha o verbo, e não um culpado (1). A linha tem pessoa, prazo e resultado (1). Alguém recusa quando o resultado falta (1). Há saída para a ausência (1). A pergunta trata o que se perdeu como informação (1).
:::

**Um degrau acima.** Quem é principal relê cada ata de transferência com cinco verbos na mão: ver, conferir, pedir, gravar, avisar. O que não tiver pessoa ao lado vai sumir em silêncio. Uma diretora procura o mesmo sumiço nas metas. Ela comemorou "um só dono" no relatório do trimestre e, no mesmo mês, apagou da meta do crédito os comprovantes conferidos. Ivo leu as duas coisas e tirou a conclusão que elas permitiam.

## Exercícios
::: exercicio 1. Qual é a forma do tempo?
Para cada registro, diga se ele termina com um resultado, se continua recebendo mudanças ou se abre e fecha em turnos. **a)** A ficha de um cartão que pode ser bloqueado e desbloqueado. **b)** O pedido de aumento de limite. **c)** O plantão da equipe de fraude. **d)** O histórico de limites de um cliente. **e)** A resposta a "este documento é verdadeiro?".
:::

::: solucao
**a)** Continua recebendo mudanças. Um dia será cancelada, e enquanto existe ninguém pergunta se acabou. **b)** Termina com um resultado: aprovado ou negado. **c)** Turno. Muitos casos passam por um plantão. **d)** Continua, e de um jeito próprio: só cresce. **e)** Termina com um resultado, o parecer. Se o documento for reexaminado, nasce outro parecer.

Se você respondeu que **a** termina, talvez tenha pensado no pedido de bloqueio, que é outra ocorrência, de outro registro.
:::

::: exercicio 2. Examine os pares
Uma contestação de compra tem estas permissões. De **aberta**: juntar prova (continua aberta), analisar (vai para em análise), desistir (encerrada). De **em análise**: juntar prova (continua em análise), aceitar (aceita), negar (negada), desistir (encerrada). De **negada**: recorrer (em análise). De **aceita** e **encerrada**: nada.

**a)** Para cada par de movimentos **diferentes** possíveis em "em análise", diga o grupo: tanto faz a ordem, uma ordem só ou conflito sem volta. **b)** O aplicativo deixa a pessoa desistir e juntar prova. A equipe analisa, aceita e nega em outro sistema. Quais pares podem acontecer ao mesmo tempo, um de cada lado, e quais são perigosos? **c)** Proponha uma mudança pequena.
:::

::: solucao
**a)** São seis pares.

| Par | Um depois do outro | Grupo |
|---|---|---|
| juntar prova e aceitar | prova, depois aceitar: permitido; o contrário, não | uma ordem só |
| juntar prova e negar | igual ao anterior | uma ordem só |
| juntar prova e desistir | prova, depois desistir: permitido; o contrário, não | uma ordem só |
| aceitar e negar | nenhuma ordem | conflito sem volta |
| aceitar e desistir | nenhuma ordem | conflito sem volta |
| negar e desistir | nenhuma ordem | conflito sem volta |

**b)** De um lado estão juntar prova e desistir; do outro, aceitar e negar (analisar já aconteceu). Os quatro pares cruzados são: prova com aceitar e prova com negar, que têm uma ordem só; desistir com aceitar e desistir com negar, que são conflitos sem volta. O par "aceitar e negar" está todo de um lado, e não pode acontecer entre os dois. Há uma sutileza no par "prova e negar". Ele cabe na tabela se a prova for posta antes. Só que a equipe negou **sem ter visto** a prova. A história aceita pela regra pode ser injusta com a pessoa.

**c)** O aplicativo deixa de gravar a desistência e passa a **pedir** a desistência. O sistema da equipe decide, e responde "encerrada" ou "já foi aceita, o valor volta amanhã". Juntar prova pode continuar no aplicativo, com um cuidado: prova que chega depois da decisão reabre a conversa, e isso pede um movimento novo ou um aviso a quem negou.
:::

::: exercicio 3. A contagem de Ravi em outro dia
Um dia teve 2 sessões, cada uma com 4 acontecimentos (abrir, degradar, normalizar, fechar), e 500 pagamentos com 3 acontecimentos cada. **a)** Quantos acontecimentos houve? **b)** Quantas linhas teria a tabela com um pagamento por linha? **c)** O relatório diz "o canal ficou degradado 500 vezes". Escreva a frase certa.
:::

::: solucao
**a)** 2 × 4 + 500 × 3 = 8 + 1.500 = 1.508.

**b)** Cada pagamento carrega os seus 3 e os 4 da sessão: 500 × 7 = 3.500.

**c)** "O canal ficou degradado 2 vezes, e 500 pagamentos passaram por sessões que tiveram degradação." Cuidado com a segunda metade: ela não diz que os 500 foram afetados. Para isso, compare a hora de cada pagamento com o período degradado.
:::

::: exercicio 4. Um dono ou dois?
Decida em cada caso se há um registro com cópia, dois registros ou dois controladores do mesmo registro. **a)** O marketing guarda o apelido preferido da cliente; o cadastro guarda o nome civil e o nome social. **b)** A tela da agência mostra o limite do cartão com a hora da consulta. **c)** A agência e a central podem mudar o limite, cada uma no seu sistema, e à noite vale o maior. **d)** A filial de Recife e a de Belém usam cópias do mesmo sistema, cada uma com os seus clientes.
:::

::: solucao
**a)** Dois registros. O apelido pode mudar sem que o cadastro esteja errado. Só confirme que ninguém usa o apelido em contrato, e que o marketing respeita o nome social que o cadastro informa.

**b)** Um registro e uma cópia honesta.

**c)** Dois controladores. "Vale o maior" é uma regra de desempate, e não de controle. Se a central **reduziu** o limite por suspeita de golpe e a agência não mexeu, a regra da noite desfaz a proteção. O movimento de reduzir some, sem recusa e sem aviso.

**d)** Turmas. Cada ocorrência tem um dono. O risco é a pessoa que abre conta nas duas cidades: ali a cena muda para dois donos. A pergunta a fazer é "o que acontece com quem se muda?".
:::

::: exercicio 5. Prove, e depois limite
Mostre que, se **todos** os movimentos de uma tabela são permitidos em **todos** os estados, não existe conflito sem volta entre dois movimentos. Depois explique por que isso não autoriza ter dois controladores.
:::

::: solucao
Tome dois movimentos A e B permitidos no estado de partida. Depois de A, chega-se a algum estado. Por hipótese, todo movimento é permitido nele, e portanto B é. A primeira fila, A e depois B, respeita a tabela. Pelo teorema, existe uma história única, e o par não é conflito sem volta.

Isso não autoriza dois controladores por três motivos. Primeiro, o estado final pode depender da ordem: se A é "mudar para rua A" e B é "mudar para rua B", as duas filas são permitidas e terminam em ruas diferentes. Segundo, o efeito pode estar fora da tabela, como mandar dinheiro duas vezes. Terceiro, uma tabela que permite tudo não protege ninguém: a ausência de conflito foi obtida abrindo mão da regra.
:::

## Um caso de qualificação: dois registros de garantia
::: exercicio 6. A fusão do Alameda com o Banco Serra
O Banco Alameda e o Banco Serra, fictícios, se juntaram. Cada um tem um sistema que controla as garantias de empréstimos: imóveis, veículos e recebíveis. A diretoria quer "um registro único em 90 dias". Os fatos:

- Alameda: 40 mil garantias. Serra: 25 mil. Há 1.900 clientes nos dois.
- Em uma amostra de 200 desses clientes, 34 têm o mesmo bem registrado nos dois sistemas.
- Em 9 dos 34, os dois sistemas dizem que o bem está livre para nova garantia, e ele não está.
- Os estados são diferentes. Alameda: proposta, ativa, liberada. Serra: ativa, em cobrança, liberada, baixada.
- A equipe do Serra diz que "baixada" e "liberada" são a mesma coisa. Duas pessoas da mesma equipe discordam.
- A área comercial não aceita parar novas concessões.
- A auditoria quer saber, para qualquer data passada, o que cada banco acreditava.

Escreva a recomendação: em que cena estão, quem controla o quê, o que fazer nesta semana, como transferir e o que **não** unificar.
:::

::: solucao Uma resposta defensável, comentada
**A cena.** São duas ao mesmo tempo. Para a maioria dos clientes, turmas: cada garantia está em um só lugar. Para quem está nos dois, dois donos. Tratar tudo como o caso difícil custaria caro; tratar tudo como o fácil é perigoso.

**O tamanho, com cautela.** Na amostra, 34 de 200 são 17%. Aplicado a 1.900, dá cerca de 323 clientes com bem repetido. Os 9 casos graves são 4,5% da amostra, o que sugere por volta de 86 clientes. São estimativas, e a de 9 casos é muito incerta: um intervalo de 95% vai de cerca de 2,4% a 8,3%, ou de 45 a 158 clientes. Falta saber se a amostra foi sorteada.

**Nesta semana.** Medida provisória, sem esperar o sistema único. Toda nova garantia de cliente que está nos dois passa por consulta aos dois lados antes da assinatura. São no máximo 1.900 clientes, e a área comercial segue trabalhando com os demais. Os 9 casos já achados vão hoje para uma pessoa, com nome.

**Definir a ocorrência antes de juntar.** O que é "a mesma garantia"? Um imóvel tem matrícula; um veículo, chassi; um recebível, a combinação que a norma define. Sem essa definição, a conversão vai juntar bens diferentes e separar bens iguais.

**Quem controla.** Um dono por tipo de bem ou um dono só; as duas escolhas servem. O que não serve é um dono por banco de origem depois da data de corte.

**Os estados.** Não aceitar que "baixada" e "liberada" são iguais enquanto duas pessoas que trabalham com elas discordam. Peça dez casos de cada e veja o que permitem fazer depois. A diferença pode ser "a dívida acabou" contra "o bem foi vendido". "Em cobrança" não existe no Alameda, e apagá-la perderia informação sobre pessoas com dificuldade.

**A transferência.** Por tipo de bem, começando pelo de menor volume. Fechar o antigo, conferir, abrir o novo. Levar o caminho inteiro e as promessas em aberto, como liberações pedidas e não concluídas.

**O que não unificar.** O passado. A auditoria pergunta o que cada banco acreditava, e a resposta está em dois históricos. Guarde os dois, fechados para mudança, e ligue-os ao novo número.

**O prazo.** Noventa dias servem para um tipo de bem e para eliminar os dois donos. Para tudo, a resposta honesta é que falta medir.

**Critérios de correção.** Uma boa resposta (1) separa as cenas; (2) protege quem está em risco nesta semana; (3) define a ocorrência antes de falar de sistema; (4) desconfia da equivalência entre estados; (5) preserva o que cada lado acreditava; (6) trata a amostra como amostra; (7) diz o que o dono novo deve aos outros. Escolher o sistema do Alameda por ser maior, sem mais argumento, é resposta fraca, mesmo que a escolha acabe sendo boa.
:::

## Segunda-feira, uma hora
**Primeiros 20 minutos.** Escolha um registro importante e escreva a tabela de movimentos com quem trabalha nele. Marque cada recusa que só existe na cabeça das pessoas.

**Mais 20 minutos.** Liste todos os lugares capazes de mudar o estado. Inclua a planilha, a tela de emergência e o acesso direto de alguém ao banco de dados.

**Últimos 20 minutos.** Se a lista tem mais de um lugar, marque os pares sem volta e escolha um para tratar neste mês. Se tem um só, pergunte a três equipes vizinhas quanto tempo ele demora para responder.

## Um projeto de pesquisa pequeno e viável
**Pergunta.** Em um banco, os registros com mais de um lugar capaz de mudar o estado geram mais correções manuais do que os que têm um só?

**Método.** Escolha 30 tipos de registro. Para cada um, conte os lugares que alteram o estado, lendo permissões e não documentação. Conte as correções manuais em seis meses por mil ocorrências. Compare os dois grupos e, dentro de cada um, o volume e a idade do sistema.

**Dado.** Registros de acesso, pedidos de correção e uma entrevista curta por registro.

**Ameaças à validade.** Trinta é pouco. Registros antigos podem ter mais lugares **e** mais correções por motivos próprios. Um controlador único e lento pode esconder o problema em planilhas, que não entram na contagem. E quem corrige à mão nem sempre deixa rastro. Por isso o resultado, se houver, é uma associação dentro de um banco. Para falar de causa, acompanhe um registro antes e depois da mudança de dono.

# lembrar
## O que está firme e o que é escolha
| Afirmação | Que tipo de apoio tem |
|---|---|
| Cada Service Domain tem um só tipo de registro de controle | definição do modelo |
| O final do nome indica o comportamento e sugere a forma do tempo | a primeira parte é do modelo; a segunda, da aula |
| Em cerca de 90% dos arquivos lidos, o final acerta o termo de criação mais comum | contagem nossa, versão 14.0, 231 arquivos |
| Dois controladores obedientes podem somar uma história impossível | provado |
| A norma brasileira de recebíveis exige verificar que o registro é único | lido na norma |
| O controlador único virou monopólio local e encareceu a consulta | diagnóstico do Banco Central em 2024 |
| Um controlador por registro reduz custo ou erro em bancos | não encontramos estudo que compare |

## O que ainda se discute
**Quem define os estados: o padrão ou o banco?** O BIAN diz que o ciclo existe e deixa os estados em aberto. Dois bancos que usam o mesmo domínio podem ter listas diferentes e dizer que seguem o padrão. Para uma conversa com fornecedor, isso pesa. Uma investigação viável: reunir as listas de estados de cinco bancos para o mesmo domínio e medir quanto coincidem. A dificuldade é conseguir as listas.

**Dá para ter dois controladores de propósito?** Dá, quando nenhum par de movimentos é sem volta e nenhum mexe no mundo lá fora. Edição de texto a várias mãos funciona assim, como mostra [aula:crdt]. Em banco, os movimentos que importam costumam ser os que não têm volta. Falta quem conte, em registros reais, que parte dos movimentos é inofensiva.

**E se um programa autônomo puder pedir mudanças?** Um assistente que lê a conversa e aciona o cancelamento é mais um lugar capaz de agir. Dê a ele o mesmo tratamento: ele **pede**, o dono decide e anota quem pediu. A pergunta aberta é quem responde pelo pedido, e ela é mais jurídica do que técnica.

## O que faria esta aula mudar de conselho
- Uma comparação entre bancos mostrando que a demora do controlador único custa mais que a divergência entre dois.
- Evidência de que conciliar depois, com regras boas, resolve quase todos os pares que chamamos de sem volta.
- Um catálogo do setor que passasse a definir estados e recusas, e não só nomes.

## Seis perguntas para a próxima revisão
1. Qual é a ocorrência, e como sabemos que é a mesma?
2. Isto termina, continua ou abre e fecha?
3. O que este registro recusa?
4. Quantos lugares conseguem mudar o estado, contando a planilha?
5. O que o controlador deve a quem depende dele?
6. Quem confere, sem poder mudar?

Se só houver tempo para uma, faça a quarta. A resposta quase sempre surpreende quem respondeu "um".
