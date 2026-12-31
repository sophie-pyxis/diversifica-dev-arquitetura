# ideia
## Uma pasta guarda; um repositório responde
Rosa perguntou no grupo e recebeu três respostas seguras. Os três registros existiam, estavam bem escritos e moravam na mesma página. O que faltava não era papel. Era uma maneira de ir da pergunta a **uma** resposta.

::: definicao Repositório de decisões
Um repositório de decisões é um conjunto de registros com uma regra de leitura. Dada uma pergunta com **assunto**, **caso** e **data**, a regra devolve um registro, ou devolve "não há decisão". Se devolve dois, ou se cada pessoa chega a um diferente, o conjunto ainda é uma pasta.
:::

A definição é da aula, e a segunda resposta possível vale tanto quanto a primeira. "Não há decisão" é uma informação preciosa. Ela diz que cada equipe está escolhendo sozinha, e que alguém deveria saber disso.

O TOGAF usa a palavra repositório para algo maior. A parte pública do padrão descreve um conjunto de áreas: o modelo que define o que se guarda, a organização que cuida disso, o retrato do que existe, os padrões obrigatórios, o material de referência, o registro da governança, os requisitos autorizados e as soluções [@togaf10, seção 3.11]. É uma planta de biblioteca. Ela separa as estantes e não diz como achar, entre dois livros da mesma estante, o que vale hoje.

Esta aula fica com a estante mais difícil, a das decisões. Escrever uma decisão é assunto de [aula:adr], e cuidar da vida de cada uma, de [aula:adrvivo]. Os artefatos que descrevem o que existe estão em [aula:catalogos]. Aqui o objeto é o **conjunto**.

## O conjunto tem defeitos que nenhum registro tem
Leia dez registros, um por um, e todos podem estar corretos. Coloque-os lado a lado e aparecem falhas de outra espécie.

| falha do conjunto | como se nota | exemplo |
|---|---|---|
| buraco | uma pergunta frequente não encontra registro | ninguém escreveu quem decide quando venta |
| sobreposição | dois registros respondem à mesma pergunta | as duas regras de maio, no desafio da primeira passada |
| resto | um registro manda em algo que já não existe | prioridade para um caminhão que não passa mais |
| promessa aberta | o texto diz "a consultar", e a consulta não voltou | a opinião das três pessoas ouvidas |
| dispersão | a resposta exige juntar quatro papéis | a ordem de embarque, em notas de quatro anos |

Nenhuma dessas falhas se conserta escrevendo melhor. Todas pedem que alguém leia **tudo de uma vez**, por assunto, e dê um destino a cada peça. É um trabalho raro, porque não pertence a projeto nenhum. A parte "Veja acontecer" o faz inteiro, em um caso.

## O direito brasileiro já escreveu a regra de leitura
Um país tem o mesmo problema em outra escala: milhares de normas, escritas em décadas diferentes, por pessoas que não se conheceram. A Lei Complementar 95, de 1998, cuida de como as leis são redigidas e reunidas. Quatro das regras dela servem a qualquer conjunto de decisões.

- **Um assunto, uma lei.** O mesmo tema não pode ser tratado por mais de uma lei, salvo quando a nova complementa uma básica e aponta para ela de modo expresso [@lc95, art. 7º, IV].
- **Quem revoga diz o quê.** A cláusula de revogação deve enumerar as leis ou os trechos revogados [@lc95, art. 9º]. "Revogam-se as disposições em contrário" deixa a tarefa para o leitor.
- **Mudar uma parte é permitido, e tem forma.** A alteração pode ser feita por revogação parcial, e os artigos que ficam não são renumerados [@lc95, art. 12].
- **Reunir não é mudar.** Consolidar é juntar as leis de um tema em um texto só, sem alterar o alcance do que elas dizem [@lc95, art. 13, § 1º].

Outra lei, a de Introdução às Normas, resolve o que acontece no tempo. A norma vale até que outra a modifique ou revogue. E uma surpresa: se a norma nova cair, a antiga **não volta sozinha** [@lindb, art. 2º, § 3º].

Teste essa última no Alameda. A D-19 substituiu a D-12. Se amanhã alguém cancelar a D-19 sem pôr nada no lugar, a tela volta a mostrar "aberta"? Muita gente diria que sim. Pela lógica da lei, não: fica um buraco, e alguém precisa decidir. Já com a exceção E-03 é diferente. Quando ela acaba, o parceiro volta à regra geral, porque **a regra geral nunca deixou de valer**. Exceção suspende. Substituição encerra. Escreva qual das duas você está fazendo.

## Quatro prateleiras, quatro promessas
Quem abre um repositório não quer "documentos". Quer uma de quatro coisas, e cada uma pede um texto diferente. Na prática da autora, todo texto diz na primeira linha de que tipo é.

| tipo | responde a | promete | envelhece quando |
|---|---|---|---|
| **guia** | por que é assim? | explicar | o motivo muda |
| **referência** | o que vale hoje? | estar certa agora | a regra muda, no mesmo dia |
| **roteiro** | o que eu faço, passo a passo? | funcionar às duas da manhã | a ferramenta muda |
| **registro** | o que se decidiu, e quando? | nunca ser reescrito | não envelhece: é história |

```svg alt="Quatro prateleiras com ícone: guia, por que é assim; referência, o que vale hoje; roteiro, o que eu faço; registro, o que se decidiu. Uma faixa lembra que, se dois discordam, a referência vence" legenda="Escolha a prateleira pela pergunta. O ponto amarelo mostra para onde vai o desempate: se dois textos discordam sobre hoje, vale a referência."
<svg viewBox="0 0 400 328" font-family="system-ui"><rect width="400" height="328" fill="#0f1419"/><rect x="20" y="64" width="330" height="6" rx="3" fill="#c084fc"/><g transform="translate(28 22) scale(1.45)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="78" y="34" font-size="17" text-anchor="start" fill="#c084fc" font-weight="700">guia</text><text x="78" y="55" font-size="15" text-anchor="start" fill="#e6edf3">por que é assim?</text><rect x="20" y="128" width="330" height="6" rx="3" fill="#34d399"/><g transform="translate(28 86) scale(1.45)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 12a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M7 12a5 5 0 1 0 10 0a5 5 0 1 0 -10 0" /><path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0" /></g><text x="78" y="98" font-size="17" text-anchor="start" fill="#34d399" font-weight="700">referência</text><text x="78" y="119" font-size="15" text-anchor="start" fill="#e6edf3">o que vale hoje?</text><rect x="20" y="192" width="330" height="6" rx="3" fill="#6aaeff"/><g transform="translate(28 150) scale(1.45)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="78" y="162" font-size="17" text-anchor="start" fill="#6aaeff" font-weight="700">roteiro</text><text x="78" y="183" font-size="15" text-anchor="start" fill="#e6edf3">o que eu faço agora?</text><rect x="20" y="256" width="330" height="6" rx="3" fill="#f472b6"/><g transform="translate(28 214) scale(1.45)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 8l0 4l2 2" /><path d="M3.05 11a9 9 0 1 1 .5 4m-.5 5v-5h5" /></g><text x="78" y="226" font-size="17" text-anchor="start" fill="#f472b6" font-weight="700">registro</text><text x="78" y="247" font-size="15" text-anchor="start" fill="#e6edf3">o que se decidiu, e quando?</text><path d="M352 53H374V104H362" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M354 104l9.600000000000001 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="0s" repeatCount="indefinite" path="M352 53H374V104H358"/></circle><text x="20" y="294" font-size="15" text-anchor="start" fill="#facc15">se dois discordam sobre hoje,</text><text x="20" y="314" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">vence a referência</text></svg>
```

O tipo resolve brigas antes que comecem. **Se dois textos discordam sobre hoje, a referência vence**, e isso está escrito na porta. Um guia bom pode envelhecer com dignidade, sem virar regra errada. O erro comum é o texto que quer ser os quatro e não serve bem a ninguém.

Falta separar um vizinho: o que o mercado recomenda. "Todo mundo faz cópia diária" é conhecimento comum. Não é decisão desta casa, porque ninguém daqui concordou com ela. O adr_hub, projeto público da autora, guarda os dois em lugares separados: o conhecimento tem fonte, dia da conferência e dia de olhar de novo, e **nenhuma autoridade** [@adrhub, decisão 0015]. Se a prática deve obrigar, escreva a decisão.

O preço é decidir onde cada coisa mora, e às vezes partir um texto ao meio. Com três páginas ao todo, dois tipos já servem.

## A regra que ninguém escreveu também manda
Pergunte a quem trabalha há muito tempo em um lugar por que se faz algo de certo modo. Às vezes a resposta é um documento. Muitas vezes é "sempre foi assim", ou "o pessoal combinou". São decisões de verdade. Têm efeito todo dia, e custam caro a quem não as conhece.

::: definicao Regra não escrita
Uma regra não escrita é um padrão de escolha que as pessoas de um lugar seguem e cobram umas das outras, sem que exista registro de quem decidiu, quando e por quê.
:::

Elinor Ostrom estudou por décadas grupos que cuidavam de água, pesca e floresta. Chamava de **regras em uso** o entendimento comum de quem participa sobre quem deve, não deve ou pode fazer cada coisa, com consequência para quem descumpre [@ostrom2009, p. 414]. A expressão separa duas listas que raramente coincidem: o que está no papel e o que de fato governa.

A lei brasileira reconhece o peso da segunda lista. Ao rever um ato antigo, a autoridade deve levar em conta as orientações gerais da época. Entre elas estão as adotadas por **prática administrativa reiterada e de amplo conhecimento público** [@lindb, art. 24]. Quem seguiu o costume de boa-fé não pode ser tratado como quem descumpriu uma norma.

Há também um experimento recente, feito em outro mundo. Youngwoo Kim e colegas examinaram 60 comunidades de um grande fórum da internet, em que voluntários removem comentários. As regras oficiais estavam publicadas. Os pesquisadores treinaram modelos com as **decisões** passadas e compararam com um modelo de linguagem que recebia as regras oficiais. Em uma comunidade sobre futebol de fantasia, quem aprendeu com as decisões alcançou 0,82 em uma escala de 0 a 1. Quem leu as regras ficou em 0,48 [@kim2025, p. 6]. Os autores concluem que o critério real, em vários casos, não se deduz do que está escrito.

É a ideia central desta aula, medida: **as decisões contêm regras que a lista de regras não contém.** Quem quer o repositório completo precisa procurá-las nas decisões.

## Quem escreve a regra muda o poder de alguém
Uma regra não escrita costuma ter um guardião. É a pessoa a quem todos perguntam. Ela conhece as exceções, lembra dos casos e decide na hora. Quando a regra vai para o papel, qualquer pessoa passa a poder responder.

Isso é bom para quem chega, e tira algo de quem estava. Não é só vaidade. A guardiã pode saber coisas que o papel não vai pegar: que aquela regra tem um motivo delicado, que falha em um caso raro, que protege alguém. Registrar sem ouvi-la perde as duas coisas, a boa vontade e o conhecimento.

A pesquisa traz uma surpresa sobre o medo de perder poder. Atreyi Kankanhalli e colegas perguntaram a pessoas de organizações públicas o que as levava a contribuir com repositórios de conhecimento. Contaram a confiança de ter algo útil a dizer e o prazer de ajudar. A **perda do poder de saber** e a perda de imagem não apareceram como freio [@kankanhalli2005]. Só o resumo foi lido, e quem responde a um questionário pode não admitir esse motivo. Mesmo assim, serve de conselho: comece supondo que a pessoa não escreveu porque ninguém pediu, ou porque acha que todo mundo já sabe.

# imagine
## O que o ponto de ônibus ensina e o que ele esconde
As três tabelas coladas uma sobre a outra acertam no essencial. Cada uma vale para um período, a mais nova não responde a todas as perguntas, e arrancar as velhas destrói a prova.

A imagem esconde quatro coisas.

**Quem cola.** Alguém sai com um balde e um pincel. Se essa pessoa entra de férias, o ponto passa a mentir sem que nada tenha mudado nele.

**O que não está colado.** Todo mundo no bairro sabe que o das 18h passa às 18h10. Não há tabela que diga isso. Quem se muda para lá perde o ônibus por excesso de pontualidade: chega às 18h, vê o ponto vazio e vai embora.

**O pedaço que mudou.** Se só o horário de sábado mudou, colar uma tabela inteira por cima esconde os cinco dias que continuam iguais. Alguém vai perguntar se eles mudaram também.

**O ponto seguinte.** Cada ponto tem a sua pilha. Uma mudança na linha pede uma visita a quarenta. É o preço de cada tabela a mais, e ele não aparece no dia em que ela é criada.

# preveja
## "É só procurar que se acha"
A primeira previsão de quem monta um repositório é que as pessoas vão usar a busca. Uma universidade pública brasileira tem dados sobre isso.

A UFSCar reuniu em uma página os atos normativos que estavam espalhados. Juliana Santos, que participou do trabalho, estudou o uso em dissertação de 2026. De junho de 2023 a dezembro de 2025 houve 19.136 visualizações. **Só 9,3%** foram nas telas de busca e consulta. As telas organizadas por tema tiveram 26% [@santosj2026, p. 135]. E o uso é muito concentrado: 38 telas, de 812, receberam 80% das visitas [@santosj2026, p. 93].

A autora lê os números como sinal de que as pessoas evitam a busca direta e preferem caminhos já arrumados. 

E quando se digita, o resultado engana. David Blair e M. E. Maron avaliaram um sistema de busca com cerca de 350 mil páginas de um processo judicial. Ele devolvia **menos de 20%** dos documentos que importavam [@blair1985]. O sistema é de 1985. O mecanismo não envelheceu: quem procura "aviso" não acha "notificação".

Antes da busca há um problema mais simples, o das gavetas demais. Em uma empresa brasileira de energia, um projeto levantou os tipos de pasta que o sistema oferecia para guardar documentos. Eram 126. Depois de conversas com quem usava, sobraram 37 em uso de verdade [@rocha2018, p. 90]. Quem procurasse em um dos outros 89 acharia uma gaveta vazia, sem saber se o documento não existia ou se estava em outra.

Guarde a consequência para um conjunto pequeno. Com treze registros, ninguém precisa de busca. Precisa de uma página, com os registros **por assunto**, na ordem em que as pessoas perguntam.

## "Se está no repositório, as pessoas consultam"
A segunda previsão é mais cara. A NASA mantinha desde 1994 um sistema com lições de projetos anteriores. As normas da agência mandavam os gerentes consultarem e contribuírem. O órgão de controle interno foi conferir. De 28 gerentes de projeto ouvidos, 16 disseram ter usado o sistema em algum momento, e 12 tinham contribuído [@nasa2012, p. iii]. Só 10 conheciam a obrigação [@nasa2012, p. 10].

Os motivos soam familiares: desatualizado, difícil de usar, sem nada que servisse. Um gerente contou que não achou nada útil, mas pôde dizer que havia marcado a caixinha [@nasa2012, p. 11]. A parte "Quebre de propósito" volta a esse caso.

## "Se o texto for bem organizado, quem chega aprende"
Esta previsão agrada a quem escreve. Neil Ernst e Martin Robillard a testaram com 65 estudantes no fim do curso ou na pós. Cada um recebeu a descrição da arquitetura de um programa em um de dois formatos: uma narrativa corrida ou um documento estruturado em seções padronizadas. Depois respondeu a perguntas sobre o sistema [@ernst2023, p. 5 a 9].

O formato não fez diferença clara; em uma das perguntas, o documento estruturado foi até pior [@ernst2023, p. 15]. O que mais pesou foi outra coisa: **já ter visto o código** do programa antes. Na análise de uma das perguntas, a chance de tirar a nota mais baixa era de quase 40% para quem nunca o tinha visto e de 12% para quem tinha [@ernst2023, p. 15]. E as respostas aproveitáveis às perguntas que pediam para aplicar ou criar algo recorriam muito mais ao código do que as da pergunta que só pedia para entender [@ernst2023, p. 17].

São cerca de mil palavras de documento, um sistema pequeno e uma sessão de 75 minutos. Os autores avisam que um texto de centenas de páginas pode dar outro resultado [@ernst2023, p. 22]. Mesmo assim, o achado muda a ordem do trabalho de quem recebe gente: antes de reformar as páginas, **ponha a mão da pessoa no sistema**. O repositório explica o que ela já tocou.

## "O risco não aconteceu, então a decisão foi boa"
A terceira previsão estraga a leitura do passado. Robin Dillon, Catherine Tinsley e Edward Rogers escreveram três versões da história de um gestor de missão espacial. Em todas, ele toma **as mesmas** decisões, inclusive a de não investigar um problema improvável e grave. Muda só o fim: sucesso, falha, ou um defeito que por sorte não foi fatal. Os textos foram dados a 24 gestores da NASA e 178 estudantes [@dillon2006, p. 12-13]. Em uma escala de 1 a 7, a capacidade de decidir recebeu 4,7 no sucesso, 4,4 no quase desastre e 3,8 na falha. As duas primeiras notas não se distinguem com segurança; a terceira, sim [@dillon2006, p. 16]. A sorte entrou na conta como competência.

Um trabalho posterior de Tinsley e Dillon, com um colega, traz a contrapartida. A leitura depende de como o caso é contado. Lembrado como "desastre que não houve", ele relaxa. Lembrado como "desastre que **quase** houve", ele aumenta o cuidado [@tinsley2012]. Deste, só o resumo foi lido.

Um repositório escolhe qual das duas histórias fica. "Previmos fila, e não houve fila" ensina pouco. "Previmos fila; em 48 semanas não houve; não testamos em dia de festa" ensina o que se sabe e o que não se sabe.

# rodar
## O caso: onze registros e uma temporada de vento
Este é o trabalho que a aula propõe, feito do começo ao fim. O roteiro é **prática da autora**, e não método testado por pesquisa. As fontes entram onde apoiam ou contrariam um passo. Empresa, pessoas e números são inventados.

**A Travessias do Rio Manso** opera balsas em seis atracadouros. Tem 7 balsas e 90 pessoas. As decisões ficam em uma pasta: onze registros, de T-01 a T-11, escritos entre 2019 e 2026, em ordem de data. Célia acaba de assumir a operação. Na primeira semana, três pessoas lhe dão três respostas sobre quem embarca primeiro.

Ela conversa com quatro colegas. **Abílio** é o mestre mais antigo, com 26 anos de rio. **Odete** organiza as filas no atracadouro principal. **Tainá** comanda balsas à noite há três anos. **Ivo** cuida do dinheiro. O diretor, Saulo, quer "uma pasta limpa até o fim do mês".

Célia faz uma pergunta antes de abrir a pasta: *limpa para quê?* Uma pasta limpa para mostrar é uma coisa. Uma pasta em que Tainá, às dez da noite, acha a resposta em um minuto é outra. Saulo concorda com a segunda. É essa a medida do trabalho.

## Primeiro passo: arrumar por assunto
Na ordem de data, a pasta conta a história da empresa. Quem trabalha não pergunta "o que decidimos em 2023?". Pergunta "quem entra primeiro?". Célia espalha os onze papéis em uma mesa e os junta por pergunta.

| assunto | registros |
|---|---|
| **quem embarca, e em que ordem** | T-01 (2019), por ordem de chegada, veículos e pedestres na mesma fila · T-04 (2021), animais por último · T-08 (2024), vaga guardada até 6h30 para o caminhão do leite |
| **quando sai** | T-02 (2019), sai na hora, mesmo vazia · T-05 (2022), última travessia às 22h · T-09 (2025), viagem extra em noite de feira |
| **quanto custa** | T-03 (2020), tarifa única por veículo, "nas cinco balsas" · T-06 (2023), fim do bilhete de papel · T-10 (2025), meia tarifa para estudante |
| **como se cuida** | T-07 (2023), revisão do motor a cada 500 horas · T-11 (2026), colete infantil a bordo |

Levou uma tarde, e a mesa já mostrou algo. O primeiro assunto tem três registros que se cruzam, e nenhum cita os outros. O segundo não diz quem decide quando o tempo fecha.

## Segundo passo: achar a regra que ninguém escreveu
Aqui a pasta não ajuda. Célia pega o **diário de bordo**, em que cada mestre anota o que saiu do normal. Lê os últimos 60 dias de operação e separa os casos em que o que se fez **não se explica por nenhum dos onze registros**. São 40.

Depois agrupa os casos pelo que têm em comum, e não pelo que as pessoas dizem que é a regra.

| o que aconteceu | casos | regra que explicaria |
|---|---|---|
| balsa parada ou atrasada por vento, sem critério anotado | 18 | "com vento, vale a palavra do mestre mais antigo do turno" |
| carros de um enterro passaram na frente | 11 | "cortejo não espera" |
| uma passageira não pagou | 7 | "professora da escola da ilha não paga" |
| casos soltos, sem padrão | 4 | nenhuma |

Três regras explicam 36 dos 40 casos. Nenhuma tem registro. Todo mundo antigo as conhece.

```svg alt="Fileiras de pontos: 18 casos de vento, 11 de cortejo, 7 da professora e 4 sem padrão, em contorno" legenda="Números inventados. Cada ponto é um caso do diário de bordo em 60 dias. Os casos vieram primeiro; os nomes das regras, depois."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="20" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">40 casos que nenhum registro explica</text><text x="20" y="62" font-size="15" text-anchor="start" fill="#e6edf3">vento</text><circle cx="124" cy="57" r="5" fill="#6aaeff"/><circle cx="138" cy="57" r="5" fill="#6aaeff"/><circle cx="152" cy="57" r="5" fill="#6aaeff"/><circle cx="166" cy="57" r="5" fill="#6aaeff"/><circle cx="180" cy="57" r="5" fill="#6aaeff"/><circle cx="194" cy="57" r="5" fill="#6aaeff"/><circle cx="208" cy="57" r="5" fill="#6aaeff"/><circle cx="222" cy="57" r="5" fill="#6aaeff"/><circle cx="236" cy="57" r="5" fill="#6aaeff"/><circle cx="250" cy="57" r="5" fill="#6aaeff"/><circle cx="264" cy="57" r="5" fill="#6aaeff"/><circle cx="278" cy="57" r="5" fill="#6aaeff"/><circle cx="292" cy="57" r="5" fill="#6aaeff"/><circle cx="306" cy="57" r="5" fill="#6aaeff"/><circle cx="320" cy="57" r="5" fill="#6aaeff"/><circle cx="334" cy="57" r="5" fill="#6aaeff"/><circle cx="348" cy="57" r="5" fill="#6aaeff"/><circle cx="362" cy="57" r="5" fill="#6aaeff"/><text x="380" y="62" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">18</text><text x="20" y="102" font-size="15" text-anchor="start" fill="#e6edf3">cortejo</text><circle cx="124" cy="97" r="5" fill="#c084fc"/><circle cx="138" cy="97" r="5" fill="#c084fc"/><circle cx="152" cy="97" r="5" fill="#c084fc"/><circle cx="166" cy="97" r="5" fill="#c084fc"/><circle cx="180" cy="97" r="5" fill="#c084fc"/><circle cx="194" cy="97" r="5" fill="#c084fc"/><circle cx="208" cy="97" r="5" fill="#c084fc"/><circle cx="222" cy="97" r="5" fill="#c084fc"/><circle cx="236" cy="97" r="5" fill="#c084fc"/><circle cx="250" cy="97" r="5" fill="#c084fc"/><circle cx="264" cy="97" r="5" fill="#c084fc"/><text x="282" y="102" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">11</text><text x="20" y="142" font-size="15" text-anchor="start" fill="#e6edf3">professora</text><circle cx="124" cy="137" r="5" fill="#34d399"/><circle cx="138" cy="137" r="5" fill="#34d399"/><circle cx="152" cy="137" r="5" fill="#34d399"/><circle cx="166" cy="137" r="5" fill="#34d399"/><circle cx="180" cy="137" r="5" fill="#34d399"/><circle cx="194" cy="137" r="5" fill="#34d399"/><circle cx="208" cy="137" r="5" fill="#34d399"/><text x="226" y="142" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">7</text><text x="20" y="182" font-size="15" text-anchor="start" fill="#e6edf3">sem padrão</text><circle cx="124" cy="177" r="5" fill="none" stroke="#94a3b8" stroke-width="2"/><circle cx="138" cy="177" r="5" fill="none" stroke="#94a3b8" stroke-width="2"/><circle cx="152" cy="177" r="5" fill="none" stroke="#94a3b8" stroke-width="2"/><circle cx="166" cy="177" r="5" fill="none" stroke="#94a3b8" stroke-width="2"/><text x="184" y="182" font-size="15" text-anchor="start" fill="#94a3b8" font-weight="700">4</text><text x="200" y="226" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">três regras não escritas cobrem 36</text></svg>
```

A ordem importa. Se Célia tivesse começado perguntando "que regras não estão escritas?", as pessoas diriam "nenhuma". Não por esconder: a regra que se segue há dez anos deixa de parecer regra. **Os casos vêm primeiro, e a pergunta depois, com o caso na mão:** "no dia 14, três carros passaram na frente. O que era?" Odete responde sem pensar: "era o enterro do seu Nonato".

Falta a origem de cada uma. A do cortejo é antiga, ninguém sabe de quem. A do vento nasceu em 2016, depois de um susto, em uma conversa no cais. A da professora foi dita pelo diretor anterior, em 2021, em um almoço. São três coisas diferentes: um costume, um acordo de trabalho e uma ordem verbal de alguém que saiu.

## Terceiro passo: um veredito para cada registro
Agora os onze. Célia escreve uma palavra para cada um, com o motivo em uma linha. Não há "ver depois".

| registro | veredito | motivo |
|---|---|---|
| T-01, ordem de chegada | **substituir em parte** | duas balsas novas têm passarela lateral para pedestres |
| T-02, sai na hora | manter | é a regra mais elogiada pelos passageiros |
| T-03, tarifa única | **atualizar** | diz "cinco balsas"; hoje são sete |
| T-04, animais por último | manter | |
| T-05, última às 22h | manter | |
| T-06, fim do bilhete | manter, **com nota** | o risco previsto não apareceu |
| T-07, revisão do motor | manter | |
| T-08, caminhão do leite | **encerrar** | a cooperativa usa a ponte desde 2025 |
| T-09, viagem extra | **cobrar resposta** | cita três mestres consultados e não diz o que responderam |
| T-10, meia tarifa | manter | |
| T-11, colete infantil | manter | |

Sete para manter, uma para atualizar, uma para substituir em parte, uma para encerrar e uma em aberto. A maioria fica como está, e isso é um bom resultado. Uma revisão que muda tudo costuma dizer mais sobre quem revisa do que sobre a pasta.

Duas linhas merecem parada.

**T-03 e o número que envelhece.** "Nas cinco balsas" era verdade em 2020. A tarifa não dependia do número; ele entrou na frase por hábito. Célia não troca 5 por 7, porque em 2028 o problema volta. A nota datada diz: "vale para toda a frota; a lista de balsas é mantida pela manutenção, no quadro da oficina". **O registro aponta para o lugar em que o número é cuidado.**

**T-09 e a resposta que não veio.** O texto diz "consultados os mestres dos três turnos". O que disseram? Célia liga para um deles. Ele lembra da conversa e tinha sido contra, por causa do cansaço na segunda viagem. A objeção não está no papel. O registro parecia ter apoio, e tinha uma consulta. Ela o marca como **aberto**, com prazo antes da próxima feira.

## Quarto passo: substituir só o pedaço que mudou
T-01 diz: "veículos e pedestres embarcam por ordem de chegada, na mesma fila". Com a passarela lateral, os pedestres podem subir antes, sem cruzar com os carros. Para os veículos, nada mudou.

Há três jeitos de escrever isso. Reescrever o T-01, e perder o que valeu por sete anos. Fazer um registro novo com tudo, e obrigar cada leitor a descobrir se a parte dos veículos mudou. Ou substituir em parte.

O **registro novo**, com nome provisório até ser aceito, "pedestres pela passarela", diz: "Nas balsas com passarela lateral, pedestres embarcam primeiro, por ela. Substitui o T-01 **só** quanto a pedestres nessas balsas. Vale desde 1º de setembro."

No **T-01**, nada do texto é alterado. No alto entra uma nota: "Em 1º de setembro de 2026, substituído em parte por *pedestres pela passarela*. **Continua valendo:** veículos em todas as balsas; pedestres nas balsas sem passarela."

A segunda frase da nota é a que quase todo mundo esquece. "Substituído em parte" sem dizer qual parte deixa o leitor pior do que antes: agora ele sabe que algo ali é falso, e não sabe o quê.

```svg alt="Um retângulo inteiro, T-01, à esquerda; à direita da linha de 1º de setembro, uma faixa verde para o registro novo e uma azul para o T-01, que continua" legenda="Leia o tempo da esquerda para a direita e os casos de cima para baixo. A faixa verde sai do T-01, e o azul que sobra precisa estar escrito."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="110" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">até 31 de agosto</text><text x="290" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6">desde 1º de setembro</text><path d="M196 38V216" stroke="#facc15" stroke-width="3" stroke-dasharray="7 4"/><rect x="24" y="44" width="168" height="164" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="108" y="122" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">T-01</text><text x="108" y="146" font-size="15" text-anchor="middle" fill="#b9c5d2">todos os casos</text><rect x="200" y="44" width="184" height="52" rx="6" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="292" y="66" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">registro novo</text><text x="292" y="86" font-size="15" text-anchor="middle" fill="#b9c5d2">pedestres, passarela</text><rect x="200" y="104" width="184" height="104" rx="6" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="292" y="142" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">T-01 continua</text><text x="292" y="164" font-size="15" text-anchor="middle" fill="#b9c5d2">veículos; pedestres</text><text x="292" y="183" font-size="15" text-anchor="middle" fill="#b9c5d2">onde não há passarela</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">nenhum caso sem regra, nenhum com duas</text></svg>
```

O nome provisório evita um problema pequeno e chato. Se três pessoas propõem registros ao mesmo tempo e cada uma pega "T-12", alguém vai ter de renumerar. O número definitivo entra no dia do aceite.

## Quinto passo: anotar o risco que não aconteceu
O T-06 acabou com o bilhete de papel e previa: "risco de fila acima de 15 minutos nas noites de sexta". Célia pergunta a Odete, que cronometra as filas. Passaram-se 48 sextas-feiras medidas. Nenhuma com fila acima de 15 minutos.

A tentação é escrever "risco afastado". Quanto 48 semanas provam?

::: teorema Zero em $n$ não é zero
Suponha que o evento tenha a mesma chance $p$ em cada uma de $n$ ocasiões independentes, e que não tenha ocorrido em nenhuma. Os valores de $p$ que dariam a esse resultado uma chance de pelo menos 5% são os que satisfazem $p \le 1 - 0{,}05^{1/n}$. Para $n$ grande, esse limite fica perto de $3/n$.
:::

::: demonstracao
A chance de não ocorrer nenhuma vez em $n$ ocasiões é $(1-p)^n$. Exigir $(1-p)^n \ge 0{,}05$ dá $1 - p \ge 0{,}05^{1/n}$, ou seja, $p \le 1 - 0{,}05^{1/n}$. Escrevendo $0{,}05^{1/n} = e^{\ln(0{,}05)/n}$ e usando $e^{-x} \approx 1 - x$ para $x$ pequeno, com $-\ln 0{,}05 \approx 3{,}0$, o limite se aproxima de $3/n$.
:::

Para 48 sextas, o limite é de 6,1%. Em um ano de 52 sextas, os dados ainda são compatíveis com **até três noites de fila longa**. O risco pode ser zero. Pode também ser de três por ano, com alguma sorte.

E há o que nenhuma conta alcança. A regra supõe que as sextas são parecidas. Nenhuma das 48 caiu na festa da padroeira, quando o movimento triplica, porque naquele fim de semana a empresa montou bilheteria extra. A nota de Célia diz:

*"Risco previsto em 2023: fila acima de 15 minutos às sextas. Em 48 sextas medidas, nenhuma. **A prova vale para semanas comuns.** Não vale para a festa, que teve reforço. Rever se o reforço for cortado."*

A última frase protege a empresa de si mesma. Daqui a dois anos alguém vai olhar o custo da bilheteria extra e dizer "nunca deu fila".

## Sexto passo: guardar a ideia deixada de lado
Odete sugere reserva de vaga por aplicativo. Todos gostam. Fazendo as contas, metade dos passageiros mora em um trecho sem sinal de celular e chegaria ao cais atrás de quem reservou da cidade. A ideia sai da mesa.

Sai da mesa e entra no repositório, em quatro linhas:

*"Reserva por aplicativo. Proposta por Odete, julho de 2026. **Deixada de lado** porque favorece quem tem sinal e empurra para o fim da fila quem mora na margem norte. **Voltaria** se houver sinal nos seis atracadouros ou reserva por telefone."*

São dois serviços. No ano que vem, outra pessoa terá a mesma ideia e encontrará a conversa pronta. E Odete vê que a proposta foi levada a sério. Uma ideia recusada sem registro ensina quem a trouxe a não trazer a próxima.

## Sétimo passo: somar o custo da própria proposta
Célia tem agora uma lista de criações: pedestres, vento, cortejo e professora. Antes de levar a Saulo, escreve contra si mesma.

A pasta tinha 11 registros. Sai um, o do leite. Se entrarem quatro, ficam 14. **Uma revisão que prometia limpar vai aumentar a pasta.** É honesto dizer isso na primeira linha.

Quanto pesa cada registro a mais? A leitura é a parte barata. O peso maior está na mudança seguinte: quem for alterar uma regra terá de conferir se ela briga com as outras. Com 13 registros existem $13 \times 12 / 2 = 78$ pares possíveis. Ninguém confere 78. Mas, se cada registro só pode brigar com os do mesmo assunto, em grupos de 4, 4, 3 e 2, são $6 + 6 + 3 + 1 = 16$. O mapa por assunto, feito no primeiro passo, paga a conta aqui.

Com isso na mão, ela corta. A regra da professora não vira registro dela: envolve dinheiro, e a decisão é de Ivo e Saulo. Entra como **pergunta aberta**, com data. Os criados caem para três, e a pasta vai a 13. O embarque, que dependia de dois registros vivos sobre ordem, T-01 e T-04, passa a depender de quatro. Quem quiser mexer na fila em 2027 terá mais trabalho por causa do que Célia fez. Está escrito, com a assinatura dela.

## A página que Tainá lê às dez da noite
| pergunta | hoje vale | exceção | dúvida: fale com |
|---|---|---|---|
| quem embarca primeiro? | veículos por ordem de chegada (T-01, em parte); pedestres pela passarela, onde houver | cortejo passa; animais por último (T-04) | Odete |
| quando sai? | na hora, mesmo vazia (T-02); última às 22h (T-05) | vento: ver o registro novo; noite de feira: **em aberto** até 20 de outubro (T-09) | quem comanda o turno |
| quanto custa? | tarifa única por veículo (T-03); sem bilhete de papel (T-06) | meia para estudante (T-10); professoras da ilha: **em aberto** até 30 de setembro | Ivo |
| como se cuida? | motor a cada 500 horas (T-07); colete infantil (T-11) | não há | oficina |

É a única folha que a maioria das pessoas vai abrir. Ela mostra as perguntas sem resposta com o mesmo destaque das respondidas. Os registros ficam por trás, para quem precisa do motivo ou da data. A história inteira continua lá, incluindo o caminhão do leite, com a data em que deixou de valer.

## Um segundo caso: três pessoas novas e um cabo que não existia
As Travessias mostraram como arrumar a pasta. Este caso mostra para que ela serve: ensinar a casa a quem chega. O que mais a chegada pede, além do repositório, está em [aula:integrar]. O caso é composto e fictício, com números inventados.

**O pedido.** Os Bondes da Serra do Sino levam turistas morro acima. Uma equipe de 11 pessoas cuida de bilhetes, escala e oficina. Chegam três pessoas na mesma semana: Marisol, no primeiro emprego; Edite, que veio de outra equipe; e Clóvis, com quinze anos de ofício. O diretor, Gaspar, pede: "quero os três produzindo em trinta dias". O gerente, Custódio, encaminha a pasta: 96 páginas, 38 decisões e 17 desenhos, por ordem de data.

Amparo, a principal, abre três caminhos.

| caminho | melhora | piora |
|---|---|---|
| ler tudo na primeira semana | ninguém precisa parar para ensinar | as pessoas leem e não perguntam |
| tarefa real no segundo dia | aprendem fazendo | aprendem com medo, na frente do passageiro |
| porta de entrada, primeira volta e cinco decisões | tocam o sistema antes de ler sobre ele | 10 horas de Amparo, 6 de cada colega que acompanha, e alguém que mantenha a porta |

Escolheram o terceiro. Custódio perguntou de onde sairiam as horas. Saíram da reforma visual da página inicial, que ele tinha prometido a Gaspar.

**Dia 1: a porta.** Uma página, com promessa de vinte minutos. O que é, quem cuida de quê, o que nunca se faz, e uma tabela de **perguntas** com o texto que responde a cada uma.

**Dias 2 e 3: a primeira volta.** Cada pessoa leva uma mudança inútil do próprio computador até o ensaio: troca uma palavra em um horário de mentira, vê aparecer e desfaz. O ensaio é reservado, porque o de uma apaga o da outra.

```svg alt="Circuito com cinco paradas: pegar uma cópia, mudar uma palavra, conferir, ver no ensaio e desfazer. Uma placa no ensaio diz ocupado por Marisol, até as 11h. Um ponto percorre o circuito" legenda="O ponto faz a volta completa e termina onde começou, sem deixar marca. A placa no ensaio evita que uma pessoa apague o teste da outra."
<svg viewBox="0 0 400 324" font-family="system-ui"><rect width="400" height="324" fill="#0f1419"/><path d="M66 68H334V190H120H66V68" fill="none" stroke="#475569" stroke-width="3"/><path d="M140 68l-9.600000000000001 -6v12z" fill="#a9b7c6"/><path d="M274 68l-9.600000000000001 -6v12z" fill="#a9b7c6"/><path d="M334 140l-6 -9.600000000000001h12z" fill="#a9b7c6"/><path d="M218 190l9.600000000000001 -6v12z" fill="#a9b7c6"/><path d="M66 122l-7 11h14z" fill="#a9b7c6"/><circle class="pulso" r="6" fill="#ffffff"><animateMotion dur="9s" begin="0s" repeatCount="indefinite" path="M66 68H334V190H120H66V68"/></circle><circle cx="66" cy="68" r="24" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><g transform="translate(52 54) scale(1.15)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M5 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M15 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M7 8l0 8" /><path d="M9 18h6a2 2 0 0 0 2 -2v-5" /><path d="M14 14l3 -3l3 3" /></g><text x="66" y="28" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">1 copiar</text><circle cx="200" cy="68" r="24" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><g transform="translate(186 54) scale(1.15)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="200" y="28" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">2 mudar</text><circle cx="334" cy="68" r="24" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><g transform="translate(320 54) scale(1.15)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.615 20h-2.615a2 2 0 0 1 -2 -2v-12a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v8" /><path d="M14 19l2 2l4 -4" /><path d="M9 8h4" /><path d="M9 12h2" /></g><text x="334" y="28" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">3 conferir</text><circle cx="334" cy="190" r="24" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><g transform="translate(320 176) scale(1.15)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 13a8 8 0 0 1 7 7a6 6 0 0 0 3 -5a9 9 0 0 0 6 -8a3 3 0 0 0 -3 -3a9 9 0 0 0 -8 6a6 6 0 0 0 -5 3" /><path d="M7 14a6 6 0 0 0 -3 6a6 6 0 0 0 6 -3" /><path d="M14 9a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /></g><text x="334" y="235" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">4 ver no ensaio</text><circle cx="120" cy="190" r="24" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><g transform="translate(106 176) scale(1.15)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="120" y="235" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">5 desfazer</text><g class="move"><rect x="206" y="260" width="178" height="52" rx="9" fill="#1d1a0c" stroke="#facc15" stroke-width="2"/><animateTransform attributeName="transform" type="translate" values="0 0;0 -3;0 0" dur="3s" repeatCount="indefinite"/></g><g transform="translate(214 270) scale(1.2)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="250" y="282" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">ocupado: Marisol</text><text x="250" y="302" font-size="15" text-anchor="start" fill="#e6edf3">até as 11h</text><path d="M334 242V258" fill="none" stroke="#facc15" stroke-width="2" stroke-dasharray="3 3"/><text x="16" y="286" font-size="15" text-anchor="start" fill="#a9b7c6">termina onde</text><text x="16" y="306" font-size="15" text-anchor="start" fill="#a9b7c6">começou</text></svg>
```

Clóvis achou infantil e fez em quarenta minutos. Descobriu que o quarto passo pedia uma permissão que ninguém tinha escrito. Os antigos a tinham havia tanto tempo que não a viam mais.

**Dias 4 e 5: cinco decisões, na ordem em que mudaram.** Amparo não entregou as 38. Escolheu cinco que contam uma história, incluindo uma que foi substituída:

```svg alt="Linha com cinco decisões: 2019, bilhete de papel; 2021, cartão recarregável, riscada em parte; 2022, bilhete avulso para turista, que a substitui em parte; 2023, escala fecha às 18h; 2025, a oficina segura o bonde sem pedir licença" legenda="Leia de cima para baixo. A caixa tracejada perdeu uma parte, e a seta mostra para quem. O ponto branco é quem chega, andando pela história da casa."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><path d="M46 22V318" fill="none" stroke="#475569" stroke-width="3"/><circle cx="46" cy="38" r="7" fill="#6aaeff"/><rect x="70" y="14" width="246" height="48" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(80 23) scale(1.2)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -8" /><path d="M3 10l18 0" /><path d="M7 15l.01 0" /><path d="M11 15l2 0" /></g><text x="120" y="34" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">2019</text><text x="120" y="54" font-size="15" text-anchor="start" fill="#e6edf3">bilhete de papel</text><circle cx="46" cy="100" r="7" fill="#facc15"/><rect x="70" y="76" width="246" height="48" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(80 85) scale(1.2)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11a8.1 8.1 0 0 0 -15.5 -2m-.5 -4v4h4" /><path d="M4 13a8.1 8.1 0 0 0 15.5 2m.5 4v-4h-4" /></g><text x="120" y="96" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">2021</text><text x="120" y="116" font-size="15" text-anchor="start" fill="#e6edf3">cartão recarregável</text><circle cx="46" cy="162" r="7" fill="#34d399"/><rect x="70" y="138" width="246" height="48" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(80 147) scale(1.2)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="120" y="158" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">2022</text><text x="120" y="178" font-size="15" text-anchor="start" fill="#e6edf3">avulso para turista</text><circle cx="46" cy="224" r="7" fill="#6aaeff"/><rect x="70" y="200" width="246" height="48" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(80 209) scale(1.2)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 7a2 2 0 0 1 2 -2h12a2 2 0 0 1 2 2v12a2 2 0 0 1 -2 2h-12a2 2 0 0 1 -2 -2v-12" /><path d="M16 3v4" /><path d="M8 3v4" /><path d="M4 11h16" /></g><text x="120" y="220" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">2023</text><text x="120" y="240" font-size="15" text-anchor="start" fill="#e6edf3">escala fecha às 18h</text><circle cx="46" cy="286" r="7" fill="#6aaeff"/><rect x="70" y="262" width="246" height="48" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(80 271) scale(1.2)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="120" y="282" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">2025</text><text x="120" y="302" font-size="15" text-anchor="start" fill="#e6edf3">oficina segura o bonde</text><path d="M316 100H350V162H328" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M320 162l9.600000000000001 -6v12z" fill="#facc15"/><text x="326" y="188" font-size="15" text-anchor="start" fill="#facc15">em parte</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="7s" begin="0s" repeatCount="indefinite" path="M46 24V312"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" begin="0s" repeatCount="indefinite" path="M316 100H350V162H324"/></circle></svg>
```

A tarefa era uma página: o que se tentou, o que se aprendeu, o que ainda não entendi. A decisão abandonada é a que mais ensina. Ela explica por que a ideia óbvia não está lá, e poupa a pessoa nova de propô-la com entusiasmo na segunda semana.

### A pergunta que Marisol quase não fez
No quinto dia, ela comparou os desenhos com o que tinha visto na volta. O desenho 4 mostrava um cabo entre a oficina e a bilheteria. Nenhuma das 38 decisões falava dele. No rodapé: "atualizado em 2024".

Ela escreveu na página: "não entendi o cabo". Quase apagou, por achar que todos sabiam. Ninguém sabia. Amparo foi à oficina com Valter, que tinha feito o desenho. Não havia cabo. Ele fora planejado em 2022, a obra nunca aconteceu, e a data de 2024 era de uma correção de cor.

O desenho não estava parado na pasta. Alguém o tinha usado para contratar a **manutenção** da ligação: 1.900 reais por mês, havia 26 meses. São 49.400 reais para cuidar de um cabo que não existia.

```svg alt="Dois quadros. No desenho, a oficina liga-se à bilheteria por um cabo, e há um contrato de 1.900 por mês. Na casa, os dois prédios existem e entre eles não há nada" legenda="À esquerda, o que o papel dizia. À direita, o que se viu no lugar. O traço tracejado é o cabo planejado, e o dinheiro saía de verdade."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><rect x="10" y="10" width="184" height="250" rx="9" fill="#121a24" stroke="#6aaeff" stroke-width="2"/><text x="102" y="36" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">no desenho</text><rect x="32" y="52" width="140" height="46" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><g transform="translate(40 61) scale(1.1)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="74" y="81" font-size="15" text-anchor="start" fill="#e6edf3">oficina</text><rect x="32" y="160" width="140" height="46" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><g transform="translate(40 169) scale(1.1)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -8" /><path d="M3 10l18 0" /><path d="M7 15l.01 0" /><path d="M11 15l2 0" /></g><text x="74" y="189" font-size="15" text-anchor="start" fill="#e6edf3">bilheteria</text><rect x="206" y="10" width="184" height="250" rx="9" fill="#121a24" stroke="#34d399" stroke-width="2"/><text x="298" y="36" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">na serra</text><rect x="228" y="52" width="140" height="46" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><g transform="translate(236 61) scale(1.1)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="270" y="81" font-size="15" text-anchor="start" fill="#e6edf3">oficina</text><rect x="228" y="160" width="140" height="46" rx="9" fill="#17202c" stroke="#a9b7c6" stroke-width="2"/><g transform="translate(236 169) scale(1.1)" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 8a3 3 0 0 1 3 -3h12a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-12a3 3 0 0 1 -3 -3l0 -8" /><path d="M3 10l18 0" /><path d="M7 15l.01 0" /><path d="M11 15l2 0" /></g><text x="270" y="189" font-size="15" text-anchor="start" fill="#e6edf3">bilheteria</text><path d="M102 98V160" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="7 5"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2s" begin="0s" repeatCount="indefinite" path="M102 98V160"/></circle><text x="114" y="134" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">cabo</text><g transform="translate(284 106) scale(1.15)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="298" y="152" font-size="15" text-anchor="middle" fill="#34d399">nada aqui</text><text x="102" y="234" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">1.900 por mês</text><text x="102" y="252" font-size="15" text-anchor="middle" fill="#fb8b8b">de manutenção</text><text x="298" y="234" font-size="15" text-anchor="middle" fill="#e6edf3">conferido a pé</text><rect x="10" y="272" width="380" height="40" rx="9" fill="#2a1518" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(22 279) scale(1.05)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 5h-2a2 2 0 0 0 -2 2v12a2 2 0 0 0 2 2h5.697" /><path d="M18 14v4h4" /><path d="M18 11v-4a2 2 0 0 0 -2 -2h-2" /><path d="M8 5a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2" /><path d="M14 18a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M8 11h4" /><path d="M8 15h3" /></g><text x="60" y="297" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">26 meses pagos: 49.400 reais</text></svg>
```

### O que foi dito na sala
Valter estava pálido. Amparo falou primeiro: "O desenho estava certo no dia em que você o fez. Era o plano. Faltava uma linha dizendo contra o que ele foi conferido, e essa linha eu nunca pedi." Era verdade, e era dela.

Custódio levou a conta a Gaspar no mesmo dia, antes que ela chegasse pelo financeiro. O diretor perguntou quem tinha errado. Custódio respondeu: "Vou lhe dizer quem achou." E disse o nome de Marisol, com ela na sala.

### O que ficou por escrito
"Todo desenho leva um selo: o que mostra, contra o que foi conferido, em que dia e por quem. Mudar a aparência não muda a data. Desenho sem selo não serve de base para compra." Em três tardes, a equipe olhou os 17: 9 conferiam, 5 foram corrigidos e 3 foram para o arquivo, com a palavra **plano** no alto.

**Quem ganhou.** As três pessoas novas. A primeira mudança de verdade delas saiu em 4, 5 e 9 dias. As duas contratações anteriores tinham levado 19 e 23. Cinco pessoas não provam um método; o número só diz que não atrapalhou. **Quem perdeu.** Valter passou semanas ouvindo piada de cabo, até Amparo pedir que parassem. O fornecedor perdeu um contrato. Custódio ficou sem a página bonita. E dois colegas gastaram seis horas cada um, no mês da festa da serra.

**O que ninguém previu.** A porta agradou tanto que cada área pediu uma seção. No quarto mês, tinha nove páginas e levava uma hora. A porta estava virando o prédio. A regra nova: entra uma pergunta, sai outra.

**Em uma frase:** a melhor revisora de um repositório é quem ainda não sabe o que deveria estar nele.

# linhas
## Quando um índice dá exatamente uma resposta por dia
Volte às cinco linhas do índice do Alameda. Elas fazem uma promessa: para cada dia e cada canal, um registro só. Dá para dizer com precisão quando a promessa se cumpre.

Cada registro vale de um dia de começo, incluído, até um dia de fim, excluído. É a quarta linha da folha, "no dia do fim o registro já não vale". Escreva o período como $[a, b)$.

::: teorema Sem buraco e sem sobreposição
Sejam $n$ registros gerais sobre o mesmo assunto e o mesmo caso, em ordem de começo, com períodos $[a_1, b_1), \dots, [a_n, b_n)$ não vazios. Todo dia de $a_1$ até a véspera de $b_n$ tem exatamente um registro se, e só se, $b_i = a_{i+1}$ para cada $i$ de 1 a $n-1$.
:::

::: demonstracao
Se $b_i = a_{i+1}$ sempre, os períodos se encostam. Cada dia do intervalo cai em um deles, e em um só, porque o dia da emenda pertence ao que começa. Ao contrário, suponha que algum $b_i \ne a_{i+1}$. Se $b_i < a_{i+1}$, o dia $b_i$ já saiu do registro $i$ e ainda não entrou no seguinte. Se nenhum registro anterior o cobrir, há um buraco; se algum anterior o cobrir, esse anterior avança sobre o registro $i$ inteiro, e há sobreposição nos dias dele. Se $b_i > a_{i+1}$, o dia $a_{i+1}$ está em $i$ e em $i+1$. Em todos os casos, algum dia não tem exatamente um registro.
:::

A consequência é de trabalho, e não de matemática. **O fim de um registro não é um dado a mais: ele é o começo do seguinte.** Quem preenche os dois em dias diferentes, ou deixa duas pessoas preencherem, cria o defeito. O certo é um gesto só: ao aceitar o novo, feche o velho com a mesma data.

A tela que mostra isso a Rosa resolve parte do problema. Alguém ainda precisa saber **quando a decisão chegou ao mundo**. A D-19 vale desde 15 de março no índice. Se o aplicativo só mudou no dia 18, há três dias em que a regra dizia uma coisa e a tela mostrava outra. As duas datas de cada decisão estão explicadas em [aula:adrvivo].

## A exceção ganha, até que haja duas
"A exceção ganha da regra geral" resolve o caso do parceiro porque só existe uma exceção. Acrescente outra: "em pedidos de pessoa jurídica, a tela mostra *em análise*". Um pedido de empresa, feito pelo parceiro em 2 de abril, cai nas duas. Qual ganha?

A regra de leitura precisa de uma ordem, e há três candidatas.

| ordem | como decide | onde falha |
|---|---|---|
| a mais específica ganha | quem cobre menos casos prevalece | "parceiro" e "empresa" não estão um dentro do outro |
| a mais nova ganha | olha a data | uma exceção pequena e recente derruba uma antiga e importante |
| quem aprovou mais alto ganha | olha a assinatura | uma decisão velha da diretoria vence uma nova, de quem conhece o caso |

Nenhuma resolve tudo. O direito convive com as três e, quando elas brigam, chama um juiz. Em um repositório, a saída mais limpa é outra: **duas exceções que podem se cruzar exigem que a segunda diga o que acontece no cruzamento.** Quem propõe a exceção para empresas responde, no texto, "e se for do parceiro?". A pergunta cabe na ficha. Custa um minuto a quem escreve e poupa uma discussão a quem lê, no dia da reclamação.

## Substituir em parte, visto como um retângulo que se divide
Pense em um registro como um retângulo. Na horizontal, o tempo. Na vertical, os casos que ele cobre. O T-01 cobria todos os casos, de 2019 em diante. Em 1º de setembro, uma faixa horizontal passa ao registro novo.

::: lema A troca parcial fecha a conta
Um registro cobre um conjunto $S$ de casos. Na data $d$, um novo passa a cobrir $N$, e o antigo continua com $M$. Depois de $d$, cada caso de $S$ tem exatamente um registro se, e só se, $M$ e $N$ não têm casos em comum e, juntos, formam $S$.
:::

::: demonstracao
Se um caso está em $M$ e em $N$, tem dois registros. Se está em $S$ e fora dos dois, não tem nenhum. Se nenhuma das duas coisas acontece, cada caso de $S$ está em exatamente um dos conjuntos.
:::

O lema diz que se devem escrever **três** listas, e não uma: o que passa ao novo, o que fica com o antigo e a conferência de que nada sobrou. Refaça com o T-01. Passam: pedestres em balsas com passarela. Ficam: veículos em todas; pedestres nas balsas sem passarela. Sobrou alguém? Sobrou. **Ciclistas.** Empurram a bicicleta e descem como pedestres; ocupam espaço como veículo. Antes ninguém precisava saber, porque a fila era uma só. A troca parcial criou a pergunta.

É o que costuma acontecer. A divisão de uma regra inventa uma fronteira, e alguém sempre está em cima dela. Procure essa pessoa antes de assinar. No caso, Odete decide: bicicleta empurrada é pedestre. Entra no texto.

A internet tem prática nisso. Os documentos técnicos que a definem trazem no cabeçalho dois campos diferentes, um para "torna obsoleto" e outro para "atualiza" [@rfc7322, seção 4.1.4]. O segundo é a substituição em parte. O guia de estilo pede só o número do documento atingido. O leitor precisa abrir os dois para saber o que mudou, e é esse o passo que a nota "continua valendo" economiza.

## Como se escreve uma regra que sempre foi oral
O registro de uma regra não escrita tem uma armadilha própria. Quem escreve fica tentado a pôr no papel a regra que **gostaria** que existisse. A ficha separa as duas coisas.

**Prática encontrada: cortejo de enterro** (fictício)

- **O que se faz hoje.** Carros de um enterro embarcam na frente dos outros. Vistos 11 casos em 60 dias.
- **Quem deve, pode ou não pode.** Quem organiza a fila **deve** dar passagem. O motorista do cortejo **pode** pedir. Ninguém cobra diferente.
- **Limite observado.** Nunca mais de quatro carros. Dois casos com cinco: Odete dividiu em duas viagens.
- **O que acontece com quem não segue.** Nada formal. Um funcionário novo recusou, em 2024, e a cidade inteira comentou.
- **De onde veio.** Não se sabe. Mais antiga que a empresa.
- **Quem contou.** Odete, Abílio e duas passageiras.
- **Proposta.** Manter como está, com o limite de quatro carros por viagem.

As duas últimas linhas estão separadas de propósito. As de cima descrevem. A de baixo decide, e alguém com alçada precisa aceitar. O segundo item segue a fórmula de Ostrom para uma regra em uso: quem deve, não deve ou pode, e com que consequência [@ostrom2009, p. 414].

A linha da consequência é a mais reveladora. "A cidade inteira comentou" é uma punição pesada, sem multa e sem papel. Ela mostra que a regra não pertence só à empresa. Um registro que a revogasse por eficiência descobriria isso do pior jeito.

## O que o mapa mostra que a lista esconde
A lista por data e o mapa por assunto guardam os mesmos papéis. Diferem no que fazem o leitor perguntar.

```svg alt="À esquerda, onze papéis em fila por data. À direita, os mesmos em quatro perguntas; em quando sai há um espaço tracejado com a palavra vento" legenda="Os papéis são os mesmos. Arrumados por pergunta, deixam ver o espaço tracejado, que a fila por data não mostra."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="75" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">por data</text><text x="265" y="26" font-size="15" text-anchor="middle" fill="#a9b7c6">por pergunta</text><rect x="40" y="38" width="70" height="16" rx="3" fill="#17202c" stroke="#6aaeff" stroke-width="1.8"/><rect x="40" y="58" width="70" height="16" rx="3" fill="#17202c" stroke="#c084fc" stroke-width="1.8"/><rect x="40" y="78" width="70" height="16" rx="3" fill="#17202c" stroke="#34d399" stroke-width="1.8"/><rect x="40" y="98" width="70" height="16" rx="3" fill="#17202c" stroke="#6aaeff" stroke-width="1.8"/><rect x="40" y="118" width="70" height="16" rx="3" fill="#17202c" stroke="#c084fc" stroke-width="1.8"/><rect x="40" y="138" width="70" height="16" rx="3" fill="#17202c" stroke="#34d399" stroke-width="1.8"/><rect x="40" y="158" width="70" height="16" rx="3" fill="#17202c" stroke="#facc15" stroke-width="1.8"/><rect x="40" y="178" width="70" height="16" rx="3" fill="#17202c" stroke="#6aaeff" stroke-width="1.8"/><rect x="40" y="198" width="70" height="16" rx="3" fill="#17202c" stroke="#c084fc" stroke-width="1.8"/><rect x="40" y="218" width="70" height="16" rx="3" fill="#17202c" stroke="#34d399" stroke-width="1.8"/><rect x="40" y="238" width="70" height="16" rx="3" fill="#17202c" stroke="#facc15" stroke-width="1.8"/><text x="160" y="52" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">quem embarca?</text><rect x="160" y="61" width="44" height="18" rx="3" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="212" y="61" width="44" height="18" rx="3" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><rect x="264" y="61" width="44" height="18" rx="3" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="160" y="108" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">quando sai?</text><rect x="160" y="117" width="44" height="18" rx="3" fill="#17202c" stroke="#c084fc" stroke-width="2"/><rect x="212" y="117" width="44" height="18" rx="3" fill="#17202c" stroke="#c084fc" stroke-width="2"/><rect x="264" y="117" width="44" height="18" rx="3" fill="#17202c" stroke="#c084fc" stroke-width="2"/><rect x="316" y="117" width="68" height="18" rx="3" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 4"/><text x="350" y="131" font-size="15" text-anchor="middle" fill="#fb8b8b">vento?</text><text x="160" y="164" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">quanto custa?</text><rect x="160" y="173" width="44" height="18" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="212" y="173" width="44" height="18" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><rect x="264" y="173" width="44" height="18" rx="3" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="160" y="220" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">como se cuida?</text><rect x="160" y="229" width="44" height="18" rx="3" fill="#17202c" stroke="#facc15" stroke-width="2"/><rect x="212" y="229" width="44" height="18" rx="3" fill="#17202c" stroke="#facc15" stroke-width="2"/><path d="M116 140L141.0 140.0" stroke="#a9bdd3" stroke-width="2.5" fill="none"/><path d="M150 140L141.0 145.0L141.0 135.0z" fill="#a9bdd3"/></svg>
```

Na lista, o olho procura o último. No mapa, procura o vazio. "Quando sai?" tem três registros e nenhum fala de vento. Só se percebe isso com os três lado a lado.

O mapa pede uma decisão que parece pequena: quais são os assuntos. Use as perguntas de quem trabalha, e não o organograma. "Quem embarca primeiro?" é uma pergunta. "Assuntos da Gerência de Operações" é um endereço, e muda na próxima reforma. Se um registro responde a duas perguntas, provavelmente tem duas decisões dentro.

## O selo de um desenho: o quê, contra o quê, quando
Decisão velha é história. Desenho velho é um engano, porque se lê como retrato de hoje. Por isso o selo tem três campos, e o do meio faz quase todo o trabalho.

- **O quê.** "Como está", "como vai ficar" ou "como foi decidido". O cabo da serra era o segundo, lido como o primeiro.
- **Contra o quê.** O sistema em funcionamento, o arquivo de configuração, uma pessoa que cuida, a lembrança de quem desenhou. Do mais forte para o mais fraco.
- **Quando, e por quem.** O dia da **conferência**, e não o da última edição.

Os quatro "contra o quê" não autorizam a mesma frase. O adr_hub leva isso para as checagens automáticas: a resposta pode ser quebrada, vale, **vale como declarado** ou não se sabe, e nunca é mais certa do que o que foi visto [@adrhub, decisão 0014]. Um desenho conferido contra um arquivo de configuração "vale como declarado". O arquivo diz o que alguém pediu. Só quem foi até a oficina pôde dizer que o cabo não estava lá.

O selo custa pouco para escrever e muito para manter: três tardes na Serra do Sino, e o trabalho volta. Nem todo desenho merece. O que serviu a uma reunião vai para o registro dela, com data, e ninguém o confere de novo. Reserve o selo para os que alguém usa para **comprar, desligar ou ensinar**.

## O índice aponta para fora, e o lado de fora se mexe
A escolha do Alameda foi manter um índice que aponta para onde cada documento já mora. É sensata, e traz uma dívida: o índice depende de endereços que outras pessoas controlam.

Martin Klein e colegas mediram isso em mais de 3,5 milhões de artigos científicos, com mais de um milhão de referências a páginas da internet. Um artigo em cada cinco sofria do problema: não dava mais para ver o que a autora tinha visto. Entre os artigos que **citavam** alguma página, eram sete em cada dez [@klein2014]. O estudo junta dois defeitos. O endereço que não abre se denuncia sozinho. O que abre, com outro conteúdo, engana. Os autores deixam no ar a pergunta de qual dos dois é pior [@klein2014, p. 26].

Nos repositórios de arquitetura o quadro também é de manutenção à mão. Uma pesquisa de 2011 ouviu 29 profissionais, metade deles da Alemanha e do Reino Unido. Quarenta e cinco por cento disseram que o repositório era mantido de modo contínuo pela equipe de arquitetura, e 20,7% tinham alguma atualização automática [@farwick2011, p. 329]. A amostra é pequena, antiga e de voluntários, e serve só para lembrar que alguém digita.

Três cuidados cabem em qualquer índice. Guarde no próprio índice a **frase da decisão**, além do endereço: se o documento sumir, a regra sobrevive. Registre a data em que alguém abriu o endereço pela última vez. E combine com o dono do outro lado que ele avise antes de mudar de lugar.

# quebre
## A NASA mandou consultar, e a consulta virou caixinha
O sistema de lições da NASA tinha quase tudo o que se recomenda: página pública, busca, norma que obrigava a usar, comitê em cada centro e gente dedicada. Em 2012, o inspetor-geral da agência concluiu que ele estava **subutilizado e à margem** e questionou se os cerca de 750 mil dólares por ano eram um gasto prudente [@nasa2012, p. v].

Olhe a tabela de contribuições. De 2005 a 2010, entraram 265 lições. Um único centro, o de Propulsão a Jato, mandou de 10 a 15 por ano, todos os anos. Os demais mandavam poucas ou nenhuma, fora alguns picos. No maior, em 2010, um centro enviou 80, das quais 78 vinham de um só programa [@nasa2012, p. 9].

Três causas do relatório servem a qualquer repositório.

**A obrigação perdeu a hora.** Até 2005, a norma mandava registrar em cada marco do projeto. A de 2007 passou a pedir só no encerramento [@nasa2012, p. 11-12]. No encerramento, a equipe já foi desfeita e a memória também.

**O registro não entrava no trabalho.** Em 6 de 10 centros, as lições não eram ligadas às normas de engenharia [@nasa2012, p. iv]. Quem seguia a norma não encontrava a lição no caminho.

**Ninguém pagava pelo tempo.** Um gerente explicou que documentar lições era trabalho sem verba, em projetos que já viviam no limite do prazo e do custo [@nasa2012, p. 10].

E há um detalhe que desarma o conselho mais comum. O dinheiro distribuído aos centros **não** acompanhava o número de contribuições [@nasa2012, p. iv]. Pagar mais não fez aparecer mais. O responsável pelo sistema discordou em parte: disse que era uma ferramenta entre várias e que valia o investimento [@nasa2012, p. vi].

A auditoria ouviu 28 gerentes de uma agência só e mediu uso, não benefício. Uma lição lida por uma pessoa na hora certa pode pagar anos de sistema, e isso não apareceria na tabela.

## Uma universidade limpou 432 atos e descobriu que o trabalho não acaba
O caso da UFSCar é o mais parecido com o de Célia que encontramos, em tamanho muito maior. Um decreto federal mandou cada órgão rever as próprias normas. A comissão da universidade levantou 432 atos em vigor. Depois do exame, retirou 12 que não eram normas, revogou 64, juntou 3 grupos e incluiu **24 que ninguém tinha achado na primeira contagem**. Ficaram 380, uma redução de 12% [@santosj2026, p. 65-66].

Confira: $432 - 12 - 64 + 24 = 380$. A parcela mais instrutiva é a que soma. Uma instituição com cargos, protocolo e diário procurou as próprias regras com método, e cerca de uma em cada vinte ficou de fora na primeira vez. Nas Travessias, onde a pasta era pequena, três regras de quatorze não estavam nela.

A página resultante foi bem recebida por quem a fez. Dezoito pessoas da comissão e do grupo de trabalho responderam a um questionário. A clareza da finalidade recebeu média 4,78 em 5, e a **frequência de uso**, 3,50 [@santosj2026, p. 136]. Entender para que serve e usar são coisas diferentes, até entre quem a construiu. Nas respostas abertas, houve queixa da busca e pedido para que atos novos entrassem mais depressa [@santosj2026, p. 101, 103].

Entre as melhorias sugeridas no fim está a desta aula: um **histórico** que indique se cada ato estava em vigor ou revogado ao longo do tempo [@santosj2026, p. 139]. A página mostra o que vale hoje. Rosa, com o caso de março na mão, ficaria sem resposta.

A dissertação diz com franqueza o seu limite: ouviu quem produz e cuida dos atos, e a própria autora integrou o grupo. Quem só precisa achar uma norma às pressas não foi ouvido.

## O governo que contou só o que quis contar
O custo da própria proposta é o passo mais fácil de pular. O Reino Unido mostra como.

Em 2016, o governo tinha a meta de cortar 10 bilhões de libras em custos de regras para empresas. O órgão nacional de auditoria foi conferir. As decisões que entravam na meta somavam uma redução de 0,9 bilhão. As que os ministros tinham deixado **fora** da conta somavam um aumento de 8,3 bilhões [@nao2016, p. 4, 7]. E o governo não sabia quanto custavam as regras já existentes, de modo que não tinha como dizer se a meta era ambiciosa [@nao2016, p. 6].

Também faltou voltar para olhar. De 83 decisões tomadas em 2011 e incluídas na conta, duas tinham sido reavaliadas e verificadas cinco anos depois [@nao2016, p. 8].

O relatório reconhece um mérito: a meta fez os departamentos pensarem no custo de cada regra nova. Os dois lados cabem em uma pasta pequena. Dê a cada revisão um saldo honesto, com **tudo** o que entrou e saiu, inclusive o que alguém acha que "não conta". E marque o dia de conferir se a regra fez o que prometia.

## O documento que atrapalha quem já sabe
Mais registros consultados significam trabalho melhor? Martine Haas e Morten Hansen testaram a ideia em uma empresa de consultoria. Reuniram 182 propostas de venda e mediram quanto cada equipe usou de documentos internos e de conselhos de colegas. Equipes **experientes** que usavam muito esse material tinham mais chance de perder. As novatas, em alguns casos, ganhavam com ele [@haas2004].

É um estudo de uma firma, com relato das próprias equipes, e a diferença pode ter outras causas. Combina com a cena do rio. Abílio não precisa abrir a pasta para saber se dá para cruzar. Se for obrigado a abrir, perde o tempo em que olharia a água. Tainá, no terceiro ano, precisa. **Um bom repositório é consultado de modo desigual**, e medir o sucesso por número de acessos pune quem já sabe.

## A palavra de Abílio
Resta a regra do vento, a mais difícil das três, porque mexe com pessoas que se respeitam.

O diário mostra 18 noites com vento. Em duas delas, Tainá comandava a balsa e queria parar. Abílio, no cais, disse que dava. Ela cruzou. Nada aconteceu. Depois da segunda, ela comentou com Célia, sem tom de queixa: "eu não sabia que podia dizer não".

**O que cada um protege.** Abílio protege os passageiros e um saber que não cabe em número: a cor da água, o lado de onde vem a rajada. Protege também o lugar dele, e isso é humano. Foi a palavra dele que manteve o rio sem acidentes por anos. Tainá protege o direito de responder pelo barco que comanda. Saulo quer uma regra que não o deixe exposto se algo der errado. Célia precisa que os três continuem trabalhando juntos na segunda-feira.

**Escrever como está** seria registrar "vale a palavra do mestre mais antigo". É fiel ao costume e tem dois defeitos. Tira a decisão de quem está no barco. E depende de alguém que vai se aposentar.

**Escrever um número** resolve outra coisa: "acima de tantos quilômetros por hora no medidor do cais, ninguém sai". Vale para todos e não ofende ninguém. O preço é que o número não vê a rajada. Haverá noites abaixo dele em que não se deve cruzar, e noites acima em que Abílio cruzaria com segurança. E com um número na parede as pessoas passam a olhar a parede.

**Dar a palavra final a quem comanda** é a terceira: "qualquer mestre pode decidir não sair, sem precisar justificar na hora; ninguém pode mandar outro cruzar; na dúvida, chama-se o mais experiente, que aconselha". O saber de Abílio continua no processo, como conselho. O preço é real: ele perde a última palavra, vai perceber, e pode ler isso como desconfiança.

A aula fica com a terceira, junto com o número como teto. Nenhum mestre sai acima dele; abaixo dele, decide quem comanda. O limite em si não é escolha da empresa sozinha. Segurança da navegação tem autoridade própria, e Célia pergunta a ela antes de escrever qualquer valor.

**Como se conta isso a Abílio.** Antes de todo mundo, e em pessoa. "Achei 18 casos de vento no diário. Em todos, a sua palavra decidiu, e não houve acidente. Quero que isso não dependa de você estar no cais. Me ajuda a escrever o que você olha antes de dizer que dá?" A pergunta é verdadeira. O registro fica com uma lista de sinais escrita por ele, com o nome dele. Se ele recusar, Célia escreve mesmo assim e anota a discordância, com as palavras dele.

O que ela não faz é usar os dois casos de Tainá como exemplo na reunião. Ela contou em confiança. O diário já traz os fatos, e não traz a conversa.

A pesquisa apoia a inclusão dele por outro caminho. Ostrom relata experimentos em que grupos que conversavam cuidavam melhor de um recurso comum do que grupos submetidos a uma regra vinda de fora, com fiscalização fraca [@ostrom2009, p. 425-426]. E um traço das organizações duradouras que ela estudou é que a maioria dos afetados participa de fazer e mudar as regras [@ostrom2009, p. 422]. Balsa não é floresta, e uma empresa tem hierarquia. O ponto que atravessa é modesto: **quem ajudou a escrever a regra tem mais motivo para segui-la quando ninguém está olhando.**

*Um degrau acima.* Para uma diretora, a cena fala de sucessão. Uma decisão de segurança que mora na cabeça de uma pessoa é um risco da empresa, mesmo quando a pessoa é excelente, e **principalmente** quando é. A pergunta dela a Célia seria: "que outras decisões nossas param se alguém ficar doente amanhã?".

## A gentileza do diretor que saiu
A pergunta de Ivo sobre a professora parece a menor das três: sete viagens em 60 dias. É a que mais divide.

O diretor anterior disse, em um almoço, que ela não precisava pagar. Ela atravessa para dar aula na escola da ilha, e a tarifa comeria uma parte do salário. Odete ouviu e passou adiante. Desde então, quem trabalha no cais acena, e ela passa. Neste ano chegaram à escola outras quatro pessoas. Ninguém lhes disse nada, e elas pagam.

Ivo não quer acabar com a isenção. Quer saber **de quem ela é**. Se é da professora, é um favor pessoal, e as colegas têm razão em achar injusto. Se é da função, vale para as cinco. Se era do diretor, acabou quando ele saiu.

Saulo tem duas respostas razoáveis. *Isenção para quem trabalha na escola da ilha*, escrita, com data de revisão e o custo no orçamento. É justa entre iguais e abre a fila: a enfermeira do posto e o carteiro também atravessam a trabalho. *Fim da isenção em janeiro*, com aviso. É clara, e a empresa vira notícia por ter cobrado de uma professora depois de anos.

A aula fica com a primeira, com o critério dito em voz alta: serviço público prestado na ilha, por quem não mora nela. O critério responde à enfermeira e ao carteiro antes que eles perguntem.

O que não serve é descobrir a isenção e suspendê-la na segunda-feira, "até decidir". A professora agiu de boa-fé, sob uma prática que todos conheciam. A lei citada no começo da aula protege esse tipo de confiança quando se julga o passado [@lindb, art. 24]. Para o futuro, a empresa pode mudar. Deve a ela um aviso, dado em particular e antes do cartaz.

*Um degrau acima.* Uma diretora notaria que regra dita em almoço é um modo de governar. Rende gratidão a quem concede e deixa a conta para quem vem depois. A pergunta que ela faria ao assumir um cargo: "o que o meu antecessor prometeu de viva voz, e a quem?".

## A página que termina em "não sabemos"
Um repositório de decisões fica com cara de quem sabe tudo. As pessoas aprendem a esconder o que não entenderam, e a dúvida volta todo ano, com outro rosto.

A autora guarda também a página do problema sem causa. Uma noite, o sistema de bilhetes da serra parou, e religar resolveu. A página diz: o **sintoma** exato, com a hora; o que **não é**, com a prova; as três explicações que ainda cabem; **que observação separaria uma da outra**; o que fazer se voltar. E termina com "causa desconhecida".

Isso serve duas vezes. Na próxima parada, quem estiver de plantão descarta o que já foi descartado. E quem chega vê, no segundo dia, que ali se pode escrever "não sei". Marisol contou depois que foi essa página que a fez deixar a pergunta do cabo.

Há um limite firme: falha de segurança não entra nela. Vai pelo canal próprio, com acesso restrito. E se a lista de causas desconhecidas só cresce, o defeito já não é da página.

## O custo que recai sobre quem não estava na sala
- **Quem ganhava com a regra oral.** A professora da ilha não pagava. Assim que alguém escreve a pergunta, a gentileza vira despesa e precisa de dono. Ela pode perder algo que tinha por confiança. Fale com ela antes de decidir.
- **Quem seguia a regra antiga.** Pedestres habituados a uma fila só. O papel mudou em 1º de setembro; o hábito leva mais tempo.
- **Quem cuida da página.** Alguém vai fechar datas, cobrar respostas e ouvir reclamações. Se for "todo mundo", será ninguém.
- **Quem foi citado sem saber.** "Mestres consultados" pôs três nomes em uma decisão com que um deles não concordava. Pedir a frase antes de citar é barato.

## Quando não escrever
Algumas regras funcionam **porque** não estão escritas. Um funcionário espera dois minutos por quem vem correndo com criança no colo. Escreva "tolerância de dois minutos" e amanhã alguém exigirá os dois minutos, com relógio na mão, em noite de chuva.

Três perguntas separam o que registrar do que deixar em paz. Alguém novo se machuca, perde dinheiro ou passa vergonha por não saber? Duas pessoas aplicam a regra de modos diferentes? Ela depende de uma pessoa só? Três respostas "não" recomendam deixar como está.

E não monte um repositório para seis decisões de uma equipe que almoça junta. Uma página resolve, e já é o repositório.

::: limite O que esta parte sustenta
A NASA, a universidade e o governo britânico são casos, com medidas de uso e de contagem, e não de benefício. O estudo com consultores mostra associação. O resultado sobre comunidades da internet vem de moderação de comentários, e a ponte para empresas é nossa. As Travessias são inventadas. O roteiro de Célia é prática da autora: tem lógica, foi útil a quem o usou, e nenhum estudo que encontramos o compara com outro.
:::

# agora
## Duas semanas para rever uma pasta de até trinta registros
Uma pessoa conduz, com meia hora por dia de quem conhece a casa. É a prática da autora, na ordem em que cada passo ajuda o seguinte.

**Primeira semana: olhar.**
1. *Segunda.* Escreva para quem é a revisão e qual pergunta essa pessoa precisa responder em um minuto.
2. *Terça.* Espalhe os registros e junte por pergunta de quem trabalha. Anote os vazios.
3. *Quarta e quinta.* Pegue um lugar em que o trabalho deixa rastro: diário, chamados, mensagens de um canal. Separe os casos que nenhum registro explica. Pare em quarenta.
4. *Sexta.* Agrupe os casos. Leve cada grupo a alguém antigo, com o caso na mão, e pergunte o que era aquilo.

**Segunda semana: decidir.**
5. *Segunda.* Dê um veredito a cada registro: manter, atualizar, substituir em parte, encerrar, cobrar resposta. Uma linha de motivo.
6. *Terça.* Escreva as regras encontradas em duas partes: o que se faz hoje e o que se propõe.
7. *Quarta.* Anote os riscos previstos que não vieram e as ideias deixadas de lado.
8. *Quinta.* Faça a conta contra você: quantos entram, quantos saem, quem vai cuidar.
9. *Sexta.* Monte a página de perguntas e teste com alguém de outro turno.

Se só houver um dia, faça os passos 2 e 3 com dez casos. São os que mais surpreendem.

## O que se pede, e a quem
A revisão termina em pedidos. A primeira tela traz um por papel, na ordem em que as respostas destravam o resto. A de Célia:

| ordem | a quem | pedido | até | o que destrava |
|---|---|---|---|---|
| 1 | Abílio | escrever comigo os sinais que você olha antes de cruzar | 5 set. | o registro do vento |
| 2 | autoridade de navegação, por Saulo | que limite de vento se aplica às nossas balsas | 12 set. | o teto no mesmo registro |
| 3 | os três mestres consultados | cada um diz, em uma frase, se concorda com a viagem extra | 19 set. | T-09 |
| 4 | Ivo e Saulo | professoras da ilha: isenção para todas, para nenhuma ou com fim marcado | 30 set. | a pergunta aberta sobre tarifa |

São quatro linhas, e nenhuma pede "ciência" ou "contribuições". Como montar essa tela para quem decide está em [aula:umapagina].

## Frases para a conversa difícil
**Para quem guarda a regra na cabeça.** "Percebi que todo mundo pergunta isto a você. Quero que você possa tirar férias. Vamos escrever juntos? O texto sai com o seu nome."

**Para quem diz que não há regra nenhuma.** "Pode ser. No dia 14 três carros passaram na frente. O que você teria respondido ao quarto motorista?"

**Para quem quer apagar os antigos.** "Eles saem da página de hoje e continuam no histórico. Na última reclamação, foi o antigo que nos salvou."

**Para quem quer escrever tudo.** "Cada regra a mais atrasa a próxima mudança nela. Quem se machuca se esta ficar de fora?"

**Para quem teve a ideia recusada.** "Está registrada com o seu nome, o motivo e o que faria voltar. Se o motivo mudar, me avise antes de mim."

## A ficha de um registro dentro do conjunto
Um registro bom sozinho já tem contexto, decisão e consequências. Para viver em um conjunto, ganha seis campos no alto.

| campo | exemplo, "pedestres pela passarela" |
|---|---|
| pergunta a que responde | quem embarca primeiro? |
| vale desde, até | 1º de setembro de 2026, sem data de fim |
| para quem, para quê | pedestres e bicicletas empurradas, em balsas com passarela |
| tira o quê de quem | do T-01, só pedestres nessas balsas; o resto do T-01 continua |
| se cruzar com outro | cortejo e animais seguem as próprias regras |
| quem responde | Odete |

O quarto e o quinto campos são os que evitam sobreposição. Se quem escreve não consegue preenchê-los, ainda não leu os vizinhos.

## O teste de dez perguntas
Antes de anunciar a página, descubra se ela responde. Escolha dez perguntas que alguém fez de verdade no último mês. Misture: cinco sobre hoje, três sobre uma data passada, uma sobre um cruzamento e uma que **não tem** resposta no conjunto.

Entregue a duas pessoas que não participaram da revisão, uma nova e uma antiga. Marque o tempo e anote três coisas: se acharam, se a resposta estava certa e se precisaram perguntar a alguém.

| resultado | o que quer dizer |
|---|---|
| acha rápido e certo | o assunto está bem nomeado |
| acha rápido e errado | há sobreposição, ou um "substituído em parte" sem dizer qual |
| demora e acha | o nome do assunto é seu, e não de quem procura |
| pergunta a alguém | você encontrou mais uma regra que não está escrita |
| inventa resposta para a que não existe | a página não mostra os vazios |

A última linha é a que mais importa. Uma página que não diz "não há decisão" convida cada pessoa a preencher o silêncio com o próprio palpite. E, na ficha do teste, não ponha o nome de quem errou: o teste é da página.

## A porta de entrada, preenchida e em branco
Cabe em uma folha e promete vinte minutos. Esta é a da Serra do Sino, encurtada.

| parte | preenchida |
|---|---|
| o que é | três sistemas: bilhetes, escala e oficina; onze pessoas cuidam deles |
| quem cuida | bilhetes, Edite; escala, Custódio; oficina, Valter |
| nunca se faz | mudar à mão o que está em uso. Exceção: a oficina pode parar um bonde, sempre |
| como uma mudança anda | cópia, mudança, conferência, ensaio, uma segunda pessoa, no ar |
| primeira volta | troque uma palavra no horário de mentira; reserve o ensaio na lousa |
| cinco decisões, nesta ordem | 2019, 2021, 2022, 2023, 2025 |
| o que ninguém entende ainda | a parada de 3 de novembro |
| conferida contra o sistema | 14 de agosto, por Marisol |

E a tabela que mais se usa, por pergunta:

| quero saber | abra |
|---|---|
| que regra vale hoje para o turista | referência dos bilhetes |
| por que não há cartão para turista | decisão de 2022 |
| o que fazer se a bilheteria parar | roteiro da bilheteria |
| como as três partes se ligam | desenho 1, conferido em agosto |
| a quem perguntar | a segunda linha desta folha |

Para copiar, com os campos que fazem falta quando vazios:

| parte | sua casa |
|---|---|
| o que é, em uma frase | |
| quem cuida de cada parte (papel, e o nome de hoje) | |
| o que nunca se faz, com a única exceção | |
| como uma mudança anda, em até seis palavras | |
| primeira volta: a mudança inútil e onde reservar | |
| cinco decisões, na ordem do tempo, uma delas substituída | |
| o que ninguém entende ainda | |
| dez perguntas, e o texto que responde a cada uma | |
| conferida contra o quê, em __/__, por quem **chegou por último** | |

A última linha é o melhor truque da página. Quem acabou de chegar é a única pessoa que ainda tropeça nela.

## Três cargos na semana em que chega gente
**A principal** escolhe as cinco decisões, escreve a porta e lê as páginas de "o que não entendi". É dela o conjunto fazer sentido. Ela **não** vira o guia vivo da casa, respondendo de cabeça o que deveria estar escrito. E não dá nota às pessoas: o que está em prova é o repositório.

**O gerente** arranja as horas de quem acompanha e as tira de algum lugar, dito em voz alta. Combina a primeira tarefa real no fim da semana, e não antes. Ele **não** encaminha a pasta e chama isso de chegada. Também não usa "dias até a primeira mudança" para comparar Marisol com Clóvis.

**O diretor** pergunta uma coisa por trimestre: "o que quem chegou por último achou de errado?". Se a resposta é "nada", ou a casa é perfeita, ou ninguém se sentiu à vontade. Ele **não** pede a contagem de documentos. Uma meta de registros traz registros, e não decisões.

Uma medida serve aos três, e vem do guia de revisão do adr_hub: peça a quem chegou agora que descubra **que regra valia em um certo dia**, e veja se ela encontra ou se precisa perguntar a alguém [@adrhub, guia da revisão]. Na serra, as três acharam em 3, 4 e 11 minutos. Valter respondeu de cabeça em dez segundos, e errou: lembrava da regra mais nova.

## Trabalhar com IA: o que ela lê, arruma e não consegue ver
A parte "Para lembrar" discute a máquina que responde no lugar da pasta. Aqui, o trabalho de manter a pasta. Há três usos, do mais ao menos seguro.

**Rearrumar para quem chega.** Zixuan Feng e colegas fizeram uma ferramenta que corta documentos de chegada em tarefas, com um mapa visual. Testaram com 14 pessoas novas em um projeto aberto, sete em cada grupo. Com a versão rearrumada, completaram 20 de 21 tarefas. Com os documentos originais e um assistente de conversa ao lado, 13 de 21 [@feng2026, p. 26]. É um grupo pequeno, e quem mediu foi quem construiu. A pista é boa: **arrumar o texto antes ajudou mais do que pôr uma conversa em cima do texto bagunçado**.

**Achar o que se contradiz.** Peça pares de textos que discordam, desenhos que mostram algo que nenhuma decisão menciona, registros que citam um número que envelheceu. O cabo da serra é uma pergunta desse tipo. A lista volta com alarmes falsos, e uma pessoa abre cada item.

**Conferir se a casa obedece às decisões.** Aqui o cuidado cresce. Ruoyu Su e colegas deram a quatro modelos 980 registros de 109 projetos, com o código ao lado. O melhor acertou 91% de uma amostra conferida por pessoas [@su2026, p. 6 e 7]. Mas, quando o código não era suficiente para julgar, ele só reconheceu isso em 69% das vezes [@su2026, p. 8]. No resto, deu um veredito assim mesmo. E o maior grupo de erros, 39 de 92, estava em infraestrutura e publicação [@su2026, p. 8]. Um cabo é infraestrutura. Nenhum modelo, lendo a pasta inteira, veria que ele não existe.

| a máquina | a pessoa | como se confere |
|---|---|---|
| rascunha a porta a partir dos registros | escolhe as cinco decisões e corta | alguém novo tenta usar, com relógio |
| lista contradições | decide qual texto está certo | abre os dois, no trecho citado |
| propõe o que cada desenho mostra | vai ao lugar e assina o selo | data e nome de quem foi |
| responde com o número do registro | duvida quando não vem número | abre o registro |

O que ela nunca faz: assinar uma conferência, ou transformar uma prática comum em regra da casa.

## A semana seguinte, em minutos
Cerca de cinco horas, por estimativa da aula. Se alguém chega neste mês, comece já.

| dia | o que fazer | minutos |
|---|---|---|
| segunda | escrever na primeira linha de dez textos: guia, referência, roteiro ou registro | 40 |
| terça | listar as dez perguntas que mais fazem a você, e o texto que responde a cada uma | 45 |
| quarta | escolher cinco decisões que contam a história, com uma substituída | 40 |
| quarta | pôr o selo em três desenhos, indo ver o que eles mostram | 75 |
| quinta | fazer a primeira volta com as próprias mãos, anotando cada tropeço | 60 |
| sexta | pedir a quem chegou por último que use a folha, e só observar | 30 |
| sexta | cortar da folha o que ela não usou | 15 |

Com uma hora só, faça a de quinta. Quem tem anos de casa descobre ali as permissões que esqueceu que tem.

::: exercicio O selo que falta
Um hospital veterinário tem quatro desenhos na página inicial. (a) "Rede das salas, atualizado em março", feito de memória por quem saiu. (b) "Fluxo do exame, conferido contra o sistema em 2 de maio, por Nara". (c) "Nova ala, versão final", sem data; a ala ainda está em obra. (d) "Backup dos exames", copiado do manual do fabricante. A diretora quer usar os quatro para comprar equipamento amanhã. O que você diz de cada um, e o que faz hoje?
:::
::: solucao
(a) Conferido contra a lembrança, por alguém que não pode mais responder: não se sabe se vale. (b) É o único que sustenta uma compra, e só do que mudou pouco desde maio. (c) É um plano. Precisa da palavra "plano" no alto; quem comprar por ele compra para uma sala que não existe. (d) É conhecimento comum, e não decisão desta casa: diz como o produto pode funcionar, e não como foi ligado aqui.

Hoje: ir a duas salas com o desenho (a) na mão, por uma hora, começando pelas que a compra afeta. À diretora: "com o (b) dá para comprar amanhã. Os outros três precisam de um dia. Se a data não pode mudar, compre só o que depende do (b)."

**Correção, de 0 a 5.** Separa plano de retrato em (c) (1). Vê que (d) não é decisão da casa (1). Aponta a fonte fraca de (a) (1). Propõe uma conferência que cabe hoje (1). Dá à diretora uma saída parcial, e não um "não" (1).
:::

**Um degrau acima.** Uma diretora lê o caso do cabo e pergunta quanto se perdeu. A pergunta melhor é por que 26 pagamentos passaram por mesas que confiavam no desenho. A assinatura de cada uma estava certa. Ninguém tinha a tarefa de ir olhar.

## Exercícios
::: exercicio Básico: um veredito e um motivo
Uma escola de música revê quatro registros. (a) "Ensaios do coral às terças", e o coral acabou em 2024. (b) "Instrumentos emprestados aos 34 alunos", e hoje são 51. (c) "Aulas de reposição só com aviso de 24 horas; vale para aulas em grupo e individuais", e as individuais passaram a ter regra própria. (d) "Decisão a confirmar com as famílias", de março, sem mais nada. Dê o veredito e diga o que escreveria.
:::
::: solucao
(a) Encerrar, com a data em que o coral acabou. Não apague: o registro explica por que a sala ficava ocupada às terças. (b) Atualizar, com nota que aponte para a lista de alunos em vez de trocar 34 por 51. (c) Substituir em parte: "continua valendo para aulas em grupo". (d) Cobrar resposta. O registro está aberto e pode estar sendo tratado como decidido há meses. Pergunte também o que se fez nesse tempo.
:::

::: exercicio Básico: o que volta a valer?
No Alameda, responda e justifique. (1) A exceção E-03 é cancelada em 1º de abril, antes do fim. O que vale para o parceiro no dia 2? (2) A D-19 é cancelada em 1º de junho, sem substituta. O que vale no dia 2? (3) O que você escreveria no cancelamento da D-19 para não deixar dúvida?
:::
::: solucao
(1) A D-19. A exceção suspendia a regra geral para um caso; sem ela, a geral aparece de novo, porque nunca deixou de valer. (2) Nada, até alguém decidir. A D-12 foi encerrada, e a lógica da lei brasileira é que a norma antiga não se restaura porque a nova caiu [@lindb, art. 2º, § 3º]. Cada equipe vai supor uma coisa. (3) Uma destas duas frases: "a partir de 1º de junho volta a valer a regra da D-12, aqui repetida", ou "a partir de 1º de junho não há regra; Bento propõe uma até o dia 10; até lá, a tela fica como está".
:::

::: exercicio Intermediário: quanto prova o silêncio
Um registro previa atrasos na entrega de pães quando a padaria trocou de fornecedor. Em 20 semanas não houve nenhum. (1) Até que chance semanal de atraso é compatível com esse resultado, pelo critério de 5%? (2) Quantas semanas sem atraso seriam necessárias para sustentar "menos de 2% por semana"? (3) Descubra um motivo para desconfiar da conta mesmo com 200 semanas.
:::
::: solucao
(1) $1 - 0{,}05^{1/20} = 13{,}9\%$. A regra de $3/n$ dá 15%, um pouco acima, porque 20 ainda é pouco. Um atraso a cada sete semanas não está descartado.

(2) É preciso que $0{,}98^n \le 0{,}05$, ou seja, $n \ge \ln 0{,}05 / \ln 0{,}98 = 148{,}3$. São 149 semanas, quase três anos.

(3) A conta supõe semanas parecidas e independentes. Se as 200 não incluíram uma greve de caminhoneiros, nada dizem sobre ela. Também vale conferir se um atraso teria sido **anotado**. Zero registro e zero atraso não são a mesma coisa.
:::

::: exercicio Avançado: a troca parcial que deixou alguém de fora
Uma biblioteca tem a regra B-4: "empréstimo de 14 dias para todos os livros e todos os leitores". Em 1º de maio aceita a B-9: "empréstimo de 30 dias para professores". Em 1º de junho aceita a B-11: "livros da lista de vestibular: 7 dias". Nenhuma cita as outras. (1) Que casos têm mais de uma resposta em 15 de junho? (2) Escreva as notas que a B-4 deveria ter recebido. (3) Proponha a frase que resolve o cruzamento e diga de quem é a decisão.
:::
::: solucao
(1) A B-4 continua inteira, porque ninguém disse que ela perdeu casos. Professor com livro comum tem B-4 e B-9. Aluno com livro da lista tem B-4 e B-11. **Professor com livro da lista tem as três**: 14, 30 ou 7 dias.

(2) Em 1º de maio: "substituída em parte pela B-9 para professores; continua valendo para os demais leitores". Em 1º de junho: "substituída em parte pela B-11 para livros da lista de vestibular; continua valendo para os outros livros, exceto professores (B-9)".

(3) Uma frase na B-11: "vale também para professores", ou "não se aplica a professores". Nenhuma ordem automática resolve bem. A mais nova daria 7 dias; "professor" e "livro da lista" se cruzam sem que um esteja dentro do outro. A escolha é de quem responde pelo acervo, e depende de uma pergunta concreta: quantos exemplares há? Com dois exemplares e sessenta candidatos, 30 dias na mão de uma professora são um problema. Com quarenta, não.
:::

::: exercicio Qualificação: a feira da praça
**O caso, fictício.** A associação de uma feira de sábado tem 64 barracas e nove regras escritas. A nova presidente, Jurema, pede a você uma revisão em três semanas. Você recebe:

1. A regra F-2, de 2017: "lugares sorteados a cada janeiro entre as 48 barracas".
2. Fotos dos últimos seis sábados. As quatro barracas de esquina são sempre das mesmas famílias.
3. A fala de um feirante: "esquina é de quem fundou a feira. Todo mundo sabe".
4. A regra F-6, de 2022, permitindo caixas de som, com um risco anotado: "pode haver reclamação de vizinhos". Não há reclamação registrada em 80 sábados. A associação não tem canal para vizinhos reclamarem.
5. A regra F-8, de 2025: "proibido plástico descartável, após ouvir os feirantes de comida". A ata da conversa não existe. Dois deles dizem que não foram ouvidos.
6. Uma carta de três feirantes novas: vendem menos, nunca conseguiram esquina e pensam em sair. Pedem que os nomes não sejam lidos em assembleia.
7. Uma proposta do tesoureiro: juntar tudo em um regulamento único de doze páginas.

Escreva para Jurema: o veredito das três regras citadas, o que fazer com a regra não escrita, a resposta ao tesoureiro e a ordem das conversas.
:::
::: solucao
**F-2: a mais delicada.** O texto manda sortear todos os lugares. A prática exclui quatro. São duas questões. O "48" é um número velho e se resolve com uma nota que aponte para o cadastro. A esquina é uma regra em uso que **contraria** a escrita. Não dá para escolher o veredito sozinha. O que se leva à assembleia é o fato, com as fotos como contagem e sem os nomes: "a regra diz sorteio; em seis sábados, quatro lugares não mudaram".

**A regra da esquina.** Registre primeiro como prática encontrada: o que se faz, desde quando, quem contou. Só depois a proposta. Há pelo menos três defensáveis: sortear tudo, como está escrito; reconhecer a esquina das famílias fundadoras, com prazo ou com uma contribuição maior; ou girar as esquinas por trimestre. A lei dá uma orientação útil sobre o passado: quem seguiu uma prática conhecida por todos não deve ser tratado como infrator [@lindb, art. 24]. Isso protege as famílias de cobrança retroativa. Não lhes dá o lugar para sempre.

**F-6: o silêncio não prova.** Zero reclamação em 80 sábados parece muito: por conta, o risco ficaria abaixo de 3,7% por sábado. A conta não se aplica, porque **não havia como reclamar**. O veredito é manter, com nota honesta, e abrir um canal. Se em três meses com canal houver silêncio, ele passa a valer algo.

**F-8: em aberto.** O texto afirma uma consulta que duas pessoas negam. Não acuse ninguém. Pergunte a todos os feirantes de comida, por escrito, em uma semana, e registre as respostas, inclusive as contrárias. Enquanto isso, a regra continua em vigor, com aviso de que está em revisão.

**O tesoureiro.** O regulamento único tem um mérito: um lugar só para procurar. O preço é que toda mudança pequena reabre doze páginas, e que a história se perde. Ofereça o que ele quer sem o custo: uma página de perguntas na frente, com as regras separadas atrás.

**A ordem das conversas.** Primeiro as três feirantes, em particular, para saber o que pode ser dito e como. Depois as quatro famílias, **antes** da assembleia, para que não se vejam nas fotos em público. Então Jurema. Só depois a assembleia. A carta não é lida nem mencionada. O argumento da desigualdade se sustenta pela contagem de vendas por lugar, se a associação puder levantá-la sem expor ninguém.

**O que não se sustenta.** Apagar a F-2 porque "não é seguida"; aplicar o sorteio no próximo sábado de surpresa; escrever a prática da esquina como se fosse decisão antiga.

**Correção, de 0 a 10.** Dois pontos por separar a prática encontrada da proposta. Dois por notar que o silêncio da F-6 não vale sem canal. Um pela nota do número. Um pela F-8 em aberto, sem acusação. Dois por proteger as três feirantes e avisar as famílias antes. Um pela resposta ao tesoureiro com ganho e custo. Um pelo uso prudente da lei. Perde pontos quem propõe uma solução para a esquina como se só houvesse uma.
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** Que parte das escolhas de uma organização é explicada pelas regras escritas?

**Método.** Escolha uma operação que deixe rastro diário. Sorteie 200 ocorrências fora do comum. Duas pessoas, em separado, tentam explicar cada uma com os registros existentes. As que sobram são agrupadas, e cada grupo é levado a três pessoas antigas e três novas, com a mesma pergunta: "o que era isto?".

**Dado.** A proporção explicada, a concordância entre as duas leitoras e a diferença entre antigas e novas. Com 200 casos, uma proporção de 60% traz incerteza de uns 7 pontos para cada lado.

**Ameaças.** O rastro só guarda o que alguém achou digno de nota. Regras muito respeitadas não geram ocorrência: ninguém anota que o cortejo passou, se passar é o normal. As pessoas podem dar uma razão bonita para um hábito. E algumas regras encontradas podem expor alguém: combine antes o que será feito com elas.

**O que mudaria a prática.** Se quase tudo o que falta couber em três ou quatro regras, como no caso inventado das Travessias, vale mais procurar essas poucas do que comprar uma ferramenta.

# lembrar
## O que está firme e o que é aposta
| afirmação | em que se apoia |
|---|---|
| Períodos que se encostam dão uma resposta por dia | prova da aula |
| Zero ocorrências em $n$ vezes não afasta um risco de até perto de $3/n$ | prova da aula, para ocasiões parecidas e independentes |
| Decisões passadas contêm critérios que as regras escritas não têm | um experimento com comunidades da internet |
| Obrigar a consultar não faz consultar | auditoria de uma agência, com 28 gerentes |
| Levantar regras deixa algumas para trás | uma universidade: 24 atos achados depois da primeira contagem |
| O roteiro de revisão de Célia funciona | prática da autora, sem comparação com alternativas |

## Escrever tudo ou deixar o costume em paz?
::: debate Duas maneiras de respeitar quem trabalha
**Escrever.** Uma regra oral favorece quem já está dentro. A pessoa nova erra em público, e quem conhece os antigos sabe a quem pedir. Pôr no papel iguala. Também permite discordar: ninguém contesta "todo mundo sabe".

**Deixar.** Grupos que cuidam bem de algo comum costumam ter regras em uso ajustadas ao lugar e feitas por quem as vive [@ostrom2009, p. 422]. Congelá-las em um texto pode tirar a adaptação, e o texto passa a pertencer a quem tem a caneta.

**Em que condição cada um tem razão.** Depende de quanto custa não saber e de quanto o caso varia. Vento, dinheiro e vez na fila pedem papel: o erro machuca ou é injusto. Gentilezas pequenas, com muitas variações, vivem melhor sem ele. No meio fica uma saída que esta aula usou: registrar **a prática**, dizendo que é prática, sem transformá-la em ordem.
:::

## Regra chama regra?
::: debate Uma pasta cresce sozinha até sufocar?
**Sim, dizem a intuição e a experiência.** Cada problema vira uma regra, e nenhuma sai.

**Os dados são menos dramáticos.** Martin Schulz acompanhou a produção de regras de uma universidade americana. Quanto maior o conjunto, **menor** o ritmo de regras novas. A explicação dele: com mais situações cobertas, aparecem menos surpresas, e a organização também aprende menos com elas [@schulz1998]. Xueguang Zhou, na história de cem anos de uma universidade, viu que as regras **nascem** de crises e pressões de fora, e **mudam** por um processo interno, de aprendizado [@zhou1993]. Nikolaus Beck e Alfred Kieser estudaram vinte anos de regras de pessoal em um banco alemão. O tamanho do conjunto não travou as mudanças. Regras mais longas, sim, mudavam mais [@beck2003].

**O que tirar disso.** São três organizações, lidas nos resumos, com regras formais de épocas anteriores à internet ou próximas dela. Elas desmentem a explosão e não prometem limpeza. O achado de Beck e Kieser conversa com o tesoureiro da feira: um texto maior tende a ser mexido mais vezes. E o de Zhou explica por que o repositório envelhece em tempos calmos: sem crise, ninguém abre a pasta. É por isso que a revisão precisa de data.
:::

## Quando a máquina responde no lugar da pasta
Um assistente lê a pasta inteira e responde a Tainá em uma frase. É tentador, e pode ajudar. Três cautelas decorrem do que vimos.

A primeira: ele só lê o que foi escrito. Sem a regra do vento no papel, responderá com segurança a partir do que há, e o vazio vai soar como permissão. A segunda: precisa saber a data da pergunta e o que "substituído em parte" deixou de pé. Uma nota que diga o que continua valendo ajuda a pessoa e ajuda a máquina. A terceira vem do experimento com as comunidades: dar as regras oficiais ao modelo nem sempre o fez decidir como quem modera [@kim2025, p. 6]. Peça sempre o número do registro junto com a resposta. Sem número, é palpite.

O caminho inverso é mais promissor. O mesmo tipo de técnica que extraiu critérios de comentários removidos poderia sugerir regras não escritas a partir de um diário de bordo. Seria um começo de conversa com Odete, e não um substituto dela.

## Problemas em aberto
::: aberto Dá para extrair regras não escritas de registros de trabalho?
**Pergunta.** Kim e colegas mostraram que um modelo recupera critérios das decisões de moderação, com muitos exemplos por comunidade [@kim2025]. Em uma empresa, há dezenas de casos, e não milhares. Ainda funciona?
**Como investigar.** Dar o mesmo diário a uma pessoa e a um modelo, e levar as duas listas a quem trabalha há mais tempo. **Ameaça.** O modelo pode achar padrões verdadeiros que ninguém reconhece como regra, ou que revelam favorecimento. É preciso combinar antes o que fazer com isso. **Mudaria a conclusão** o modelo achar regras que as pessoas confirmam e que a leitura humana não viu.
:::

::: aberto Quanto vale registrar uma ideia recusada?
**Pergunta.** O registro da recusa evita repetir a discussão, ou desanima quem teria uma versão melhor da ideia? Não encontramos, nesta busca, estudo que meça os dois efeitos.
**Como investigar.** Em uma organização com o hábito, seguir por dois anos as ideias que voltam: quantas voltaram porque a condição mudou, e quantas por desconhecimento. **Ameaça.** As ideias que não voltaram são invisíveis. **Mudaria a conclusão** achar menos propostas de quem é novo depois que o arquivo de recusas ficou público.
:::

::: aberto O histórico é usado por quem?
**Pergunta.** Quase toda página de normas mostra o que vale hoje. A dissertação da UFSCar pede o histórico como melhoria [@santosj2026, p. 139]. Quantas perguntas reais precisam dele?
**Como investigar.** Classificar 300 consultas recebidas por um atendimento: quantas têm data no passado? **Ameaça.** Quem já desistiu de achar não pergunta. **Mudaria a conclusão** uma proporção muito baixa, concentrada em uma área: o histórico poderia ficar só com ela, e a página de todos, mais leve.
:::

## O que levar daqui
Uma pasta de decisões corretas pode dar três respostas à mesma pergunta. O remédio é tratar o conjunto como uma coisa só, com assunto, datas e uma regra de leitura.

Quatro hábitos sustentam quase tudo. **Ao aceitar o novo, feche o velho no mesmo gesto e diga o que continua valendo.** **Procure as regras nos casos, antes de perguntar às pessoas.** **Anote o risco que não veio e até onde a prova alcança.** **Some, contra você, o que a sua revisão acrescenta.**

E pense em Tainá, às dez da noite, com vento. Se a pasta estiver bem cuidada, ela não vai abri-la. Vai saber que pode dizer não, porque alguém escreveu isso com Abílio, e contou a ela.
