# ideia
## A fase D recebe uma cobrança e devolve um compromisso
As fases anteriores entregaram uma promessa, um processo, dados e aplicações. A fase D pergunta: **o que a tecnologia precisa aguentar para que isso fique de pé, e o que já temos que aguenta?** O produto dela é um par de retratos, o de hoje e o de destino, com a distância entre os dois anotada.

O texto oficial do TOGAF pede cadastro. Tentamos abrir a página da fase D em 29 de dezembro de 2026, e ela levou à tela de entrada. Esta aula, portanto, não o leu. O que se diz aqui sobre ele vem de duas fontes: as páginas públicas do The Open Group e trabalhos acadêmicos de quem leu.

Gabriel Chequer, em dissertação na PUC-Rio, numerou as atividades do ciclo na versão 9. As da fase D formam uma sequência reconhecível: escolher modelos de referência, descrever a situação atual, descrever o destino, comparar as duas, listar componentes candidatos para o plano, resolver os impactos no conjunto da empresa, revisar com as partes interessadas e finalizar [@chequer2013, p. 52-53, 62-63]. Sunil Kempegowda, em tese na Universidade de Tecnologia de Sydney, resume a fase como identificar a tecnologia e desenvolver a arquitetura dela. E põe a busca de **produtos** no mercado na fase seguinte, a E [@kempegowda2018, p. 90].

Essa divisão surpreende muita gente, porque quase toda reunião de fase D começa por um produto. Pela leitura de Kempegowda, a D decide que é preciso "uma fila com entrega garantida", e a E pergunta quem vende uma. Na prática as duas conversas se misturam, e a primeira passada misturou. O que não pode se perder é a ordem: a necessidade primeiro, a marca depois.

Chequer mostra o que acontece quando a fase é pulada. Ele comparou o ciclo com o processo que um laboratório da universidade usava para desenhar arquiteturas de informação. Das atividades que julgou necessárias na fase de tecnologia, quatro ao todo, nenhuma tinha correspondente no processo do laboratório [@chequer2013, p. 113-114]. Dados e aplicações estavam lá. A máquina onde tudo ia rodar não estava. É um caso só, e ele retrata um buraco comum.

## Requisito, padrão e produto são três coisas
A confusão entre as três explica boa parte das escolhas ruins.

::: definicao Três palavras que esta aula separa
**Requisito medido:** uma exigência com número, condição e forma de conferir. "95 de cada 100 pedidos chegam em até 5 minutos, na hora de pico, medido na entrada e na saída."

**Padrão de tecnologia:** a resposta que a organização combinou dar a uma família de requisitos parecidos, para não decidir de novo a cada projeto. "Avisos entre dois sistemas usam fila gerenciada."

**Produto:** o que se compra ou instala para cumprir o padrão. Tem marca, versão, preço e fim de vida.
:::

As definições são da aula. Cada palavra muda em um ritmo. O requisito muda quando o negócio muda. O padrão muda quando a família de requisitos muda, ou quando surge resposta melhor. O produto muda quando o fornecedor quer. Quem escreve o nome do produto no lugar do padrão amarra a regra ao ritmo de outra empresa.

O próprio TOGAF dá um exemplo de envelhecimento. O modelo técnico de referência, que classificava serviços de plataforma em uma taxonomia, hoje é um guia separado, publicado em 2017. A página pública o descreve como conteúdo **histórico**, ainda útil para compatibilidade com programas e máquinas antigos [@g175]. Se até o catálogo de quem faz padrões envelhece, o seu também vai envelhecer.

```svg alt="Três faixas empilhadas ligadas por setas: requisito, 95 em 100 até 5 minutos; padrão, fila gerenciada para avisos; produto, marca e versão. Ao lado de cada uma, quem a faz mudar" legenda="Desça para escolher e suba para justificar. Um produto sem padrão em cima é um gosto. Um padrão sem requisito em cima é um hábito."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="14" y="14" width="232" height="60" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="130" y="39" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Requisito</text><text x="130" y="61" font-size="15" text-anchor="middle" fill="#b9c5d2">95 em 100 até 5 min</text><text x="262" y="41" font-size="15" text-anchor="start" fill="#b9c5d2">muda com</text><text x="262" y="62" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">o negócio</text><path d="M130 74V96" stroke="#a9bdd3" stroke-width="2.5"/><path d="M130 106l-6 -11h12z" fill="#a9bdd3"/><rect x="14" y="106" width="232" height="60" rx="8" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="130" y="131" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Padrão</text><text x="130" y="153" font-size="15" text-anchor="middle" fill="#b9c5d2">avisos usam fila</text><text x="262" y="133" font-size="15" text-anchor="start" fill="#b9c5d2">muda com</text><text x="262" y="154" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">a família</text><path d="M130 166V188" stroke="#a9bdd3" stroke-width="2.5"/><path d="M130 198l-6 -11h12z" fill="#a9bdd3"/><rect x="14" y="198" width="232" height="60" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="130" y="223" font-size="16" text-anchor="middle" fill="#e6edf3" font-weight="700">Produto</text><text x="130" y="245" font-size="15" text-anchor="middle" fill="#b9c5d2">marca e versão</text><text x="262" y="225" font-size="15" text-anchor="start" fill="#b9c5d2">muda com</text><text x="262" y="246" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">quem vende</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M130 74V106"/></circle></svg>
```

## Quem escreve o requisito que a tecnologia obedece
O senso comum diz que o requisito chega pronto, vindo do negócio. David Ameller e colegas foram perguntar. Entrevistaram 13 arquitetas e arquitetos sobre quem decide os requisitos que não são funções, como prazo, segurança e disponibilidade, que tipos importam, como são escritos e como são conferidos [@ameller2012]. Só lemos o resumo, e ele não traz as respostas. A pergunta já ensina: alguém decide o "5 minutos", e nem sempre é quem espera na fila.

O Instituto de Engenharia de Software da Universidade Carnegie Mellon propôs uma oficina para resolver isso cedo, antes de haver arquitetura. Pessoas de várias áreas contam **cenários**: algo acontece, em certa condição, e o sistema reage de um jeito que dá para medir. Os autores insistem na última parte. Dizer que o sistema será modificado para receber um componente novo não informa nada, porque com tempo e dinheiro qualquer mudança é possível. Dizer que a troca cabe em menos de duas semanas de trabalho de uma pessoa obriga a arquitetura a ser de um jeito e não de outro [@barbacci2003, p. 4].

É a diferença entre um desejo e um requisito medido. A frase "entregar em até 5 minutos", da primeira passada, está quase lá. Faltam duas coisas: para quantos pedidos, e em que hora do dia. A parte "Veja acontecer" mostra que essas poucas palavras aumentam o tamanho da máquina em quase metade e, no extremo mais rigoroso, perto do dobro.

## O que um padrão é, segundo quem estuda padrões e segundo a lei
Stefan Timmermans e Steven Epstein revisaram o que a sociologia escreveu sobre padronização. O resumo aponta um tema que a informática costuma ignorar: padrões são ferramentas de organizar a vida das pessoas, encontram resistência, dão trabalho para funcionar e produzem efeitos que ninguém pediu. Eles recomendam olhar cada caso de perto em vez de tratar toda padronização como progresso ou como opressão [@timmermans2010].

A economia chega por outra porta. Joseph Farrell e Garth Saloner perguntaram se os benefícios de um padrão podem prender um setor inteiro a uma opção ultrapassada quando existe uma melhor. No modelo deles, se todos sabem o que os outros preferem e preferem o mesmo, não. Quando a informação é incompleta, pode acontecer: cada um espera o outro mudar [@farrell1985]. O nome técnico é **inércia excessiva**. Dentro de uma empresa ela tem voz conhecida: "a gente até mudaria, se os outros mudassem".

E a lei brasileira tem uma definição operacional melhor que a de muito manual. A Lei 14.133, de licitações, diz o que um processo de padronização precisa conter: um **parecer técnico**, com desempenho, contratações anteriores, custo e condições de manutenção; um **despacho motivado** de uma autoridade, que adota o padrão; e a **síntese da justificativa**, publicada em página oficial [@lei14133, art. 43]. Também permite adotar o padrão de outro órgão, desde que se diga por que ele serve **e que riscos traz**. A regra vale para compras públicas. Copiada para uma empresa privada, ela já corrige três doenças: padrão sem estudo, padrão sem dono e padrão que ninguém acha.

| Pergunta | Economia | Sociologia | Lei 14.133 |
|---|---|---|---|
| Por que ter um padrão? | Compatibilidade e escala | Tornar coisas comparáveis e pessoas coordenadas | Compatibilidade de especificação e desempenho |
| O que preocupa? | Ficar preso ao pior por espera mútua | Efeitos não previstos sobre quem executa | Escolha de marca sem motivo |
| O que a visão pede de você? | Um jeito de combinar a mudança | Observar o uso real | Estudo, assinatura e publicação |

A terceira linha é leitura desta aula.

## Vizinhas que cuidam de um pedaço
Pontuar opções e testar se a escolha resiste a outros pesos é assunto de [aula:ponderar] e [aula:matrizestilo]. O preço de depender de um fornecedor está em [aula:lockin]. O custo de operar vários tipos de banco, em [aula:poliglota]. Fazer em casa ou comprar, em [aula:makebuy]. Padrões que ninguém cuida, com a limpeza deles, em [aula:antiea]. Esta aula fica com o caminho do meio: do requisito medido ao padrão, o preço de ter e de não ter um, e o que fazer com quem precisa sair dele.

# imagine
## A placa da ponte é um padrão, e alguém a calculou
**Onde acerta.** A placa não discute gosto. Ela elimina antes da soma, e vale para furgão, trator e caminhão de mudança. Ninguém recalcula a ponte a cada travessia. É o serviço que um bom padrão presta.

**Onde engana.** A ponte não muda porque a cooperativa cresceu. Já "5 minutos" foi escrito por alguém, em uma reunião, e pode estar errado para mais ou para menos. Antes de obedecer a uma placa de tecnologia, pergunte quem a pregou e que conta fez.

**O que esconde.** Existe uma terceira saída além de trocar o furgão ou desistir da horta: fazer duas viagens com meia carga. O limite era de peso **por travessia**, e não de verdura por dia. Muita opção "eliminada" volta à mesa quando se lê o requisito com esse cuidado. O lote de hora em hora vai passar por isso daqui a pouco.

E a história não conta quem atravessa a pé. Se um dia chegar um trator de três toneladas com autorização especial, alguém vai ter que ficar ao lado da ponte, olhando. A exceção tem esse custo, e ele raramente aparece no pedido.

# preveja
## "Escolhemos pelo requisito" é o que todos dizem, e quase sempre é verdade em parte
Jonas Fritzsch e colegas, da Universidade de Stuttgart, perguntaram a 558 profissionais de software que fator pesa ao escolher a tecnologia de um projeto. Em uma escala de 1 a 4, os requisitos do sistema tiveram a maior média, 3,54. Depois veio o que a equipe já sabe, 3,06. Tecnologias da moda ficaram com 1,72 [@fritzsch2021, p. 5].

Na mesma pesquisa, 82% concordaram que usar tecnologia da moda no trabalho os torna mais atraentes para outros empregadores. E cerca de 20% admitiram que a equipe já escolheu uma tecnologia da moda sabendo que ela não era a mais adequada [@fritzsch2021, p. 5]. Um em cada cinco, em uma pergunta que ninguém gosta de responder.

Os autores deram ao fenômeno o nome de desenvolvimento guiado pelo currículo e o descrevem como uma dinâmica que pode se alimentar sozinha: a vaga pede a moda porque acha que a pessoa quer, e a pessoa aprende a moda porque a vaga pede. Os dois lados dizem valorizar mais a experiência com tecnologia estabelecida [@fritzsch2023, p. 4].

::: limite O que esses números permitem dizer
Cerca de 90% das respostas vieram da Alemanha, 102 eram de estudantes, e a pesquisa mostra associações, e não causas. Só 43% disseram que a equipe escolhe a tecnologia com liberdade, o que muda o sentido das outras respostas [@fritzsch2021, p. 7-8].
:::

A leitura útil para a sala de reunião não é "o Caio quer enfeitar o currículo". É que o interesse da carreira existe, é legítimo e precisa de um lugar próprio. Uma equipe que só aprende coisa nova quando a contrabandeia para dentro de um projeto vai contrabandear. Um orçamento de aprendizado, separado da escolha, tira o motivo.

## Quem escolhe uma peça pequena olha dezenas de coisas, sem método
Enrique Larios Vargas e colegas entrevistaram 16 pessoas de 11 empresas e depois ouviram outras 115 sobre como escolhem bibliotecas de código. Encontraram 26 fatores, técnicos, humanos e econômicos, usados de modo improvisado [@larios2020]. A licença pesa muito para 45% das pessoas. A opinião de outras equipes da organização, para 4%. A do cliente, para 7% [@larios2020, p. 7-8].

São escolhas menores que as da fase D, e a pista serve. Quem escolhe perto do código enxerga o que dói na segunda-feira. Quase ninguém ali está pensando em quem vai operar oito tecnologias diferentes daqui a três anos. Essa conta não aparece porque não é de ninguém. A fase D existe para que seja de alguém.

## Três palpites para anotar antes de seguir
Escreva a sua resposta e confira depois.

1. O banco trocou "em média até 5 minutos" por "95% em até 5 minutos". Quanto a mais de capacidade isso exige: 5%, 20% ou perto de 50%?
2. O lote descumpre os 5 minutos. É verdade para **qualquer** lote?
3. Projetos obrigados a seguir a arquitetura da empresa começam mais depressa ou mais devagar que os outros?

As duas primeiras respostas estão na parte seguinte. A terceira está em "O que se mediu sobre padronizar", na parte sobre o que dá errado.

# rodar
## "Em até 5 minutos" são quatro requisitos diferentes
Iara leu o requisito em voz alta, e a sala entendeu que tinha entendido. Cada pessoa ouviu uma coisa: em média, quase sempre, sempre, ou "quando não for dia de pagamento". Vamos pôr números.

No pico chegam 40 pedidos por hora. A fila entrega ao sistema central, que trata um pedido por vez. Quanto ele precisa tratar por hora?

A resposta usa o modelo de fila mais antigo que existe, com chegadas ao acaso, tempo de tratamento variável e um atendente só. Chame de $\lambda$ a taxa de chegada e de $\mu$ a de tratamento. Nesse modelo, o tempo total de um pedido, da entrada à saída, passa de $t$ com probabilidade

$$ \Pr[T > t] = e^{-(\mu - \lambda)t} $$

Para que uma fração $p$ dos pedidos termine até $t$, é preciso $1 - e^{-(\mu-\lambda)t} \ge p$. Isolando $\mu$:

$$ \mu \ge \lambda + \frac{\ln\frac{1}{1-p}}{t} $$

Com $\lambda = 40$ por hora e $t = 5$ minutos, que é um doze avos de hora:

| O que a sala combinou | Capacidade necessária | Fração do tempo ocupado |
|---|---|---|
| Em média até 5 minutos | 52 por hora | 77% |
| 90 de cada 100 até 5 minutos | 68 por hora | 59% |
| 95 de cada 100 até 5 minutos | 76 por hora | 53% |
| 99 de cada 100 até 5 minutos | 95 por hora | 42% |
| Todos, sem exceção | nenhuma capacidade garante | |

Entre "em média" e "95 em 100", a capacidade sobe de 52 para 76, perto de 46%. É a resposta do primeiro palpite. A última linha merece uma pausa: nesse modelo, a chance de atraso nunca chega a zero. Quem escreve "sempre" escreve um requisito que nenhuma tecnologia cumpre, e o fornecedor que promete cumprir está vendendo outra coisa.

```svg alt="Três barras: 52 por hora para a média, 76 para 95 em 100 e 95 para 99 em 100, com uma linha tracejada em 40, o que chega" legenda="A linha tracejada é o que chega. A distância dela até o fim da barra é a folga. O requisito mais rigoroso compra folga, e não rapidez."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#b9c5d2">pedidos por hora que a fila precisa tratar</text><text x="98" y="69" font-size="15" text-anchor="end" fill="#e6edf3">em média</text><rect x="108" y="46" width="124.8" height="34" rx="5" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="242.8" y="69" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">52</text><text x="98" y="119" font-size="15" text-anchor="end" fill="#e6edf3">95 em 100</text><rect x="108" y="96" width="182.16" height="34" rx="5" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="300.15999999999997" y="119" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">76</text><text x="98" y="169" font-size="15" text-anchor="end" fill="#e6edf3">99 em 100</text><rect x="108" y="146" width="228.72" height="34" rx="5" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="346.72" y="169" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">95</text><path d="M204.0 38V200" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="6 5"/><text x="204.0" y="220" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">chegam 40</text><text x="200" y="242" font-size="15" text-anchor="middle" fill="#e6edf3">O que passa da linha é folga paga.</text></svg>
```

A coluna da direita costuma assustar quem paga. Uma máquina ocupada 53% do tempo parece desperdício. É o preço do prazo. Cortar "o que está ocioso" sem reler o requisito é uma forma discreta de mudar o requisito.

::: limite Até onde vai essa conta
Ela supõe chegadas independentes. Dia de salário, campanha e queda de outro sistema fazem os pedidos chegarem juntos, e aí a folga necessária é maior. Use a conta para saber a ordem de grandeza e que perguntas fazer. Para contratar, meça uma semana de verdade. A relação entre fila, tempo e quantidade em andamento está em [aula:littleproc].
:::

## O prazo elimina um intervalo, e não uma família inteira
Davi perdeu o lote na primeira passada. Vamos refazer a conta que ninguém fez. No lote de hora em hora, um pedido que chega ao acaso espera entre 0 e 60 minutos. A chance de esperar até 5 é $5/60$, cerca de 8%. A espera média é 30 minutos, e 5 em cada 100 esperam mais de 57. Eliminado, sem discussão.

Agora suponha um lote **a cada 4 minutos**, que leva 30 segundos para rodar. O pior caso é chegar logo depois da partida: 4 minutos de espera e meio minuto de tratamento, 4 minutos e meio. Cumpre. E cumpre sempre, com uma garantia que a fila aleatória não dá, desde que tudo caiba nos 30 segundos.

O que o requisito eliminou foi "de hora em hora". A sala eliminou "lote". Davi tinha razão em parte, e ninguém percebeu, nem ele.

Isso muda a decisão? Talvez não. Um lote de 4 em 4 minutos roda 360 vezes por dia, cada partida pode falhar, e uma partida lenta atropela a seguinte. A equipe conhece o lote noturno, e não este. A nota 3 em operação cairia. O ponto é outro: **a opção precisa ser eliminada pelo motivo certo**. Quando o motivo errado fica na ata, a próxima equipe aprende que "lote não serve", e a regra se espalha para lugares em que ele serviria muito bem.

::: exemplo Uma pergunta que recupera opções
Para cada opção que o portão barrou, pergunte: "que **ajuste** a faria passar, e quanto custa esse ajuste?". Se a resposta for "nenhum" ou "caro demais", a eliminação está firme. Se for "mudar um número na configuração", você ia eliminar a configuração.
:::

## Duas semanas de teste provam quanto?
Na decisão da primeira passada, uma das saídas era testar as opções com pedidos de mentira, desligando coisas de propósito. É uma ótima ideia, e convém saber o tamanho da prova que ela dá.

Suponha que a equipe derrube a fila 20 vezes e que nas 20 o serviço volte dentro do prazo. A vontade é escrever "funciona". O que se sabe é menos. Se a chance verdadeira de falhar fosse $q$, a chance de ver 20 acertos seguidos seria $(1-q)^{20}$. Os valores de $q$ que ainda deixam esse resultado razoável, com o corte usual de 5%, vão até:

$$ q = 1 - 0{,}05^{1/20} \approx 0{,}139 $$

Vinte acertos em vinte são compatíveis com uma falha a cada sete quedas. Para afirmar, com 95% de confiança, que a recuperação falha em menos de 5% das vezes, são necessários 59 testes sem nenhuma falha. Para menos de 1%, 299.

| Testes sem falha | Falha que ainda não dá para descartar |
|---|---|
| 5 | até 45% |
| 20 | até 14% |
| 59 | até 5% |
| 299 | até 1% |

Existe um atalho para lembrar: divida 3 pelo número de testes. Ele é bom a partir de umas 30 repetições.

A conclusão não é desistir do teste. Vinte quedas ensinam onde o alarme não toca, qual instrução está desatualizada e quem não tem a senha. São descobertas que nenhuma nota de 0 a 3 traria. A conclusão é escrever na ata o que foi visto: "20 quedas, 20 retornos", e não "a recuperação é confiável".

## Quanto custa ter um padrão, e quanto custa não ter
Suba um andar. O banco não tem um sistema trocando avisos, tem oito. E tem quatro maneiras de trocá-los: arquivo agendado, fila gerenciada, plataforma de eventos e uma tabela dividida no banco de dados.

Cada tecnologia em uso tem um custo que não depende de quantos sistemas a usam: alguém a atualiza, vigia, conhece e atende de madrugada. Chame de **custo de manter**. E cada sistema tem um custo de trabalhar com uma tecnologia que não é a ideal para ele: adaptar, esperar, contornar. Chame de **desajuste**. Os números são inventados, em milhares por ano.

| Sistema | Arquivo | Fila | Eventos | Tabela |
|---|---|---|---|---|
| *Manter a tecnologia* | *60* | *120* | *300* | *80* |
| Proposta | 90 | 0 | 10 | 60 |
| Cadastro | 40 | 10 | 20 | 30 |
| Risco | 80 | 10 | 0 | 70 |
| Cartões | 70 | 10 | 20 | 50 |
| Cobrança | 20 | 20 | 40 | 40 |
| Avisos ao cliente | 60 | 0 | 10 | 50 |
| Contábil | 0 | 40 | 60 | 30 |
| Fraude | 140 | 90 | 0 | 120 |

São 15 combinações possíveis de tecnologias mantidas. Cada sistema fica com a menos ruim entre as mantidas. As contas que importam:

| O que manter | Manter | Desajuste | Total |
|---|---|---|---|
| Só a fila | 120 | 180 | **300** |
| Fila e arquivo | 180 | 140 | 320 |
| Só a plataforma de eventos | 300 | 160 | 460 |
| Fila e eventos | 420 | 80 | 500 |
| Cada sistema com a sua favorita | 480 | 40 | 520 |

A liberdade total custa 520. O padrão único custa 300. Os 220 de diferença são **o custo de não ter padrão**, e ninguém recebe essa conta, porque ela se espalha em oito orçamentos e em algumas noites mal dormidas.

Olhe agora o outro lado. Dentro dos 300, há 180 de desajuste. Com liberdade seriam 40. Os 140 a mais são **o custo de ter padrão**, e ele cai quase todo em dois lugares: 90 na Fraude e 40 no Contábil. O ganho é de todos. A dor é de duas equipes. Se a reunião só mostra o total, essas duas equipes parecem teimosas. Estão pagando a conta dos outros.

```svg alt="Barras empilhadas de custo de manter e desajuste: só fila 300, fila e arquivo 320, só eventos 460, fila e eventos 500, cada um o seu 520" legenda="A parte lisa é o que se gasta para manter as tecnologias. A tracejada é o que as equipes pagam por não usar a ideal. Descer na figura troca uma pela outra."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="120" y="12" width="18" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="144" y="26" font-size="15" text-anchor="start" fill="#b9c5d2">manter</text><rect x="262" y="12" width="18" height="16" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/><text x="286" y="26" font-size="15" text-anchor="start" fill="#b9c5d2">desajuste</text><text x="112" y="66" font-size="15" text-anchor="end" fill="#e6edf3">só fila</text><rect x="120" y="44" width="50.4" height="32" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="170.4" y="44" width="75.6" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/><text x="254.0" y="66" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">300</text><text x="112" y="116" font-size="15" text-anchor="end" fill="#e6edf3">fila e arquivo</text><rect x="120" y="94" width="75.6" height="32" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="195.6" y="94" width="58.8" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/><text x="262.4" y="116" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">320</text><text x="112" y="166" font-size="15" text-anchor="end" fill="#e6edf3">só eventos</text><rect x="120" y="144" width="126.0" height="32" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="246.0" y="144" width="67.2" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/><text x="321.2" y="166" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">460</text><text x="112" y="216" font-size="15" text-anchor="end" fill="#e6edf3">fila e eventos</text><rect x="120" y="194" width="176.4" height="32" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="296.4" y="194" width="33.6" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/><text x="338.0" y="216" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">500</text><text x="112" y="266" font-size="15" text-anchor="end" fill="#e6edf3">cada um o seu</text><rect x="120" y="244" width="201.6" height="32" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><rect x="321.6" y="244" width="16.8" height="32" rx="4" fill="#3f2529" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="4 3"/><text x="346.4" y="266" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">520</text><text x="200" y="316" font-size="15" text-anchor="middle" fill="#b9c5d2">Mil por ano, números inventados.</text></svg>
```

Esse problema tem nome e história. Quem planeja depósitos enfrenta a mesma conta: abrir um depósito custa, e cada cliente longe dele também custa. Gérard Cornuéjols, George Nemhauser e Laurence Wolsey estudaram a versão em que se escolhe um número fixo de locais e provaram que não existe atalho garantido. Um método que só consulta o valor das combinações não consegue assegurar a melhor sem um número de consultas que explode com o tamanho do problema [@cornuejols1980]. Com 4 tecnologias, são 15 combinações e cabe em uma folha. Com 30, passam de um bilhão. Comece por família de requisito, e não pelo catálogo inteiro.

## A exceção tem um preço, e a conta cabe em uma linha
A equipe da Fraude pede a plataforma de eventos. O padrão é a fila. O que decidir?

::: teorema Quando uma tecnologia a mais se paga
Seja $S$ o conjunto de tecnologias mantidas, $c_i(S)$ o desajuste do sistema $i$ com a melhor delas e $F_j$ o custo de manter a tecnologia $j$, que está fora de $S$. Acrescentar $j$ reduz o custo total se, e só se,

$$ \sum_i \max\{0,\ c_i(S) - c_{ij}\} > F_j $$

Além disso, a soma da esquerda nunca aumenta quando $S$ cresce.
:::

::: demonstracao
Ao acrescentar $j$, cada sistema fica com o menor valor entre $c_i(S)$ e $c_{ij}$. O desajuste dele cai em $\max\{0, c_i(S) - c_{ij}\}$. O custo de manter sobe em $F_j$. O total cai exatamente quando a soma das quedas supera $F_j$.

Para a segunda parte, tome $S \subseteq S'$. Com mais opções, o melhor desajuste não piora: $c_i(S') \le c_i(S)$. Logo cada termo $\max\{0, c_i(S') - c_{ij}\}$ é menor ou igual ao de antes, e a soma também.
:::

Na conta do banco, a plataforma de eventos economiza 90 na Fraude e 10 no Risco. São 100, contra 300 para mantê-la. O pedido, como **novo padrão**, não se paga. O que faria mudar? Cada sistema novo parecido com a Fraude acrescenta 90 à soma. Com um a mais, 190. Com dois, 280. Com três, 370, e aí passa dos 300.

Está aí um gatilho escrito com número: *a plataforma volta à mesa quando houver mais três sistemas que precisem reler a história dos avisos*. Compare com "reavaliar quando necessário".

A segunda parte do teorema explica uma briga frequente. Quem pede a quinta exceção se queixa de que a primeira foi mais bem recebida. É verdade, e é justo: quanto mais tecnologias a casa mantém, menos cada nova acrescenta.

E a Fraude? Ela paga 90 por ano por uma regra que beneficia os outros. Há três respostas honestas. Dar a exceção com data. Manter a regra e pôr parte dos 90 no orçamento comum. Ou contratar a plataforma já operada por outra empresa, o que troca o $F_j$ de 300 por uma mensalidade menor e uma dependência. A resposta desonesta é "todo mundo usa a fila" e nada mais.

::: limite O que a tabela esconde
Desajuste em reais por ano é estimativa de quem quer a exceção ou de quem quer negá-la. Peça a conta às duas pontas e mostre a faixa. A tabela também supõe que manter duas tecnologias custa a soma das duas. Quase sempre custa mais, porque a mesma pessoa não está de plantão em duas coisas ao mesmo tempo.
:::

## Exceções abertas se acumulam como água em uma pia
O banco concede 12 exceções por ano, uma por mês. Quantas estarão abertas daqui a cinco anos? Depende só de quanto cada uma dura.

A cada seis meses entram 6 novas. Se as antigas vencem em seis meses e uma fração $r$ é renovada, o número de abertas segue $x_{n+1} = 6 + r\,x_n$, e se estabiliza em $6/(1-r)$.

| Regra na prática | Abertas em 5 anos | Para onde vai |
|---|---|---|
| Vence em 6 meses e acaba | 6 | 6 |
| Vence em 6 meses, metade é renovada | 12 | 12 |
| Vence em 6 meses, 90% são renovadas | 39 | 60 |
| Sem data | 60 | cresce sem parar |

```svg alt="Curvas de exceções abertas em cinco anos: sem data sobe em linha reta até 60; com 90 por cento de renovação chega a 39; com metade renovada fica perto de 12" legenda="As três linhas têm as mesmas 12 exceções novas por ano. O que muda é o que acontece no vencimento. Perto do começo, a data parece resolver sozinha."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M50 30V210H290" fill="none" stroke="#64748b" stroke-width="2"/><text x="42" y="161.0" font-size="15" text-anchor="end" fill="#b9c5d2">20</text><path d="M50 156.0H280" stroke="#22303f" stroke-width="1.5"/><text x="42" y="107.0" font-size="15" text-anchor="end" fill="#b9c5d2">40</text><path d="M50 102.0H280" stroke="#22303f" stroke-width="1.5"/><text x="42" y="53.0" font-size="15" text-anchor="end" fill="#b9c5d2">60</text><path d="M50 48.0H280" stroke="#22303f" stroke-width="1.5"/><polyline points="50,210 73,194 96,178 119,161 142,145 165,129 188,113 211,97 234,80 257,64 280,48" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><text x="286" y="53.0" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">sem data</text><polyline points="50,210 73,194 96,179 119,166 142,154 165,144 188,134 211,125 234,118 257,111 280,104" fill="none" stroke="#facc15" stroke-width="3.5" stroke-dasharray="9 5"/><text x="286" y="109.48590729619998" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">renova 90%</text><polyline points="50,210 73,194 96,186 119,182 142,180 165,179 188,178 211,178 234,178 257,178 280,178" fill="none" stroke="#34d399" stroke-width="3.5" stroke-dasharray="3 5"/><text x="286" y="182.631640625" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">renova 50%</text><text x="50" y="232" font-size="15" text-anchor="middle" fill="#b9c5d2">hoje</text><text x="280" y="232" font-size="15" text-anchor="middle" fill="#b9c5d2">5 anos</text><text x="200" y="258" font-size="15" text-anchor="middle" fill="#e6edf3">Exceções abertas, com 12 novas por ano.</text></svg>
```

A terceira linha é a que engana. Existe data. Existe revisão. E existe um botão de renovar que quase todo mundo aperta. O resultado vai na direção do caso sem data, só que mais devagar e com mais reuniões. **A data não fecha exceção nenhuma. Quem fecha é uma pessoa com verba e um caminho de volta.** Por isso a taxa de renovação é o número a vigiar, mais que o total de abertas.

# linhas
## Linha 1: o requisito em uma ficha que duas pessoas leem igual
O documento da oficina de Carnegie Mellon separa um cenário em seis partes: a fonte do estímulo, o estímulo, o ambiente, a parte do sistema atingida, a resposta e a medida da resposta [@barbacci2003, p. 11]. A ficha abaixo usa as seis e acrescenta quatro campos nossos, que fazem falta meses depois. O caso é fictício.

| Campo | Preenchido |
|---|---|
| Fonte | A pessoa que pediu a conta |
| Estímulo | Conclui o envio dos documentos |
| Ambiente | Dia útil, das 10h às 12h, até 40 pedidos por hora |
| Parte atingida | A passagem da análise ao sistema central |
| Resposta | O pedido chega ao sistema central, uma vez só |
| Medida | 95 de cada 100 em até 5 minutos, contados por semana |
| De onde veio | Fase B: o lote noturno somava dois dias à espera |
| Se não cumprir | A promessa de abertura em 24 horas cai |
| Quem pode mudar | Davi, operações, com a diretora de contas |
| Como conferir | Relógio na entrada e na saída; relatório toda segunda |

Três campos fazem o trabalho pesado. **De onde veio** permite discutir o número sem discutir a pessoa. **Se não cumprir** separa o obrigatório do desejável: se a resposta for "nada acontece", o requisito não é obrigatório. **Quem pode mudar** impede que a tecnologia afrouxe o prazo sozinha, em silêncio, quando ele fica caro.

Repare em "uma vez só". Ninguém tinha dito isso na reunião. A fila gerenciada pode entregar o mesmo aviso duas vezes, e um pedido repetido abre duas contas. Escrever a ficha fez aparecer um requisito que a nota 3 da fila escondia.

## Linha 2: um requisito pode ser de ninguém, e é preciso dizer de quem ele é
"Guardar a evidência" ganhou nota 2 na fila e 3 na plataforma. A nota finge que a evidência é uma qualidade da tecnologia. Não precisa ser. A equipe combinou um arquivo à parte, e o requisito passou a ser cumprido pela **dupla** fila e arquivo.

Esse movimento se chama alocação: distribuir cada requisito entre as partes, de modo que a soma o cumpra. Ele muda a comparação. A plataforma sozinha deve ser comparada com a fila **mais** o arquivo **mais** a rotina que confere se os dois batem.

| Requisito | Fila sozinha | Fila e arquivo | Plataforma |
|---|---|---|---|
| 95% em 5 minutos | Fila | Fila | Plataforma |
| Uma vez só | Ninguém | Sistema central, que recusa repetido | Sistema central, que recusa repetido |
| Evidência por 5 anos | Ninguém | Arquivo | Plataforma, se a retenção for contratada |
| Conferir se nada sumiu | Ninguém | Rotina diária, Davi | Rotina diária, sem dono |
| Quem atende de madrugada | Equipe | Equipe | Ninguém |

Leia as colunas procurando "ninguém" e "sem dono". São esses os furos. Uma coluna sem furo e com custo maior costuma ser melhor que uma barata com dois. E repare na segunda linha: a plataforma tampouco resolve a repetição. Um requisito que falha em todas as opções não ajuda a escolher, e precisa ser resolvido do mesmo jeito.

O prazo de 5 anos é do caso. Prazo de guarda verdadeiro depende da norma que rege o documento, e quem responde é o jurídico.

## Linha 3: saber operar também se mede
"A equipe saber operar" foi a nota mais discutida, e a menos definida. Quatro perguntas a transformam em fato:

1. Quantas pessoas já recuperaram essa tecnologia de uma queda, de verdade ou em treino?
2. Quantas são necessárias para que ninguém fique de plantão mais de uma semana por mês?
3. Existe instrução escrita, e alguém que não a escreveu conseguiu segui-la?
4. Se a pessoa que mais sabe sair, em quanto tempo a próxima chega ao mesmo ponto?

Na primeira pergunta a plataforma tem zero. A nota 0 não era pessimismo de Davi. Era contagem.

Aqui mora a melhor defesa de um padrão. Oito sistemas na mesma fila significam que as mesmas quatro pessoas veem a falha acontecer em oito lugares, aprendem uma vez e respondem mais depressa. É um raciocínio de escala, e a parte seguinte mostra que a prova disso, nas pesquisas, é mais modesta do que o raciocínio.

## Linha 4: o custo tem uma parte que não aparece na proposta
O fornecedor mostra a mensalidade. Faltam o tempo de quem opera, o arquivo à parte, a rotina de conferência, a atualização de versão e a saída. Contas assim, por anos, são assunto de [aula:tco]. Para a fase D, uma regra: **compare opções que cumprem os mesmos requisitos**. Somar o arquivo à fila antes de comparar com a plataforma é obrigação, e não detalhe.

## Linhas 5 a 7: do requisito ao padrão, em cinco passos
As três últimas linhas são opções. De onde elas vieram? Na reunião, da cabeça das pessoas. Um caminho mais seguro desce em cinco passos e anota cada um.

| Passo | Pergunta | No banco |
|---|---|---|
| 1. Medir | Que número, em que condição? | 95% em 5 minutos, 40 por hora |
| 2. Traduzir | O que isso exige de qualquer solução? | Capacidade de 76 por hora, partida a cada poucos minutos, guarda de aviso não entregue |
| 3. Agrupar | Que outros sistemas têm exigência parecida? | Proposta, Cadastro, Risco, Cartões, Cobrança e Avisos |
| 4. Escolher a classe | Que tipo de tecnologia atende ao grupo com menor custo total? | Fila gerenciada |
| 5. Escolher o produto | Quem fornece, por quanto, com que saída? | Fase E |

O passo 3 é o que transforma uma escolha em padrão. Sem ele, cada projeto acerta sozinho e o conjunto erra. O passo 2 é o mais pulado. Nele, a frase do negócio vira exigência técnica, ainda sem nome de tecnologia. É o melhor lugar para discordar, porque ninguém tem favorita entre "76 por hora" e "80 por hora".

Mohamed Soliman e colegas estudaram decisões de tecnologia em um grande fórum de programação e lembram que elas estão entre as decisões de arquitetura mais frequentes, com efeito difícil de desfazer depois [@soliman2016]. Lemos só o resumo. Frequentes e difíceis de desfazer: é a combinação que justifica decidir uma vez por família, e não uma vez por projeto.

## O padrão inteiro cabe em uma página
Esta é a ficha do padrão que sai da reunião. Os três primeiros campos correspondem ao que a lei brasileira pede a um órgão público: estudo, decisão assinada e síntese publicada [@lei14133, art. 43]. O caso é fictício.

| Campo | Preenchido |
|---|---|
| Por que existe | Oito sistemas trocam avisos de quatro maneiras; manter as quatro custa mais que padronizar. Estudo anexo, com a tabela de custos |
| O que decide | Aviso de um sistema para outro, com prazo de minutos, usa fila gerenciada |
| Quem decidiu, e quando | Diretoria de tecnologia, 12/01/2027 |
| Onde vale | Avisos entre dois sistemas internos, até 500 por hora |
| Onde **não** vale | Consulta com resposta na hora; carga para análise; mais de três leitores do mesmo aviso |
| Que requisitos cumpre | 95% em 5 minutos; aviso guardado até 4 dias se o destino cair |
| Que requisitos **não** cumpre | Evidência de longo prazo; entrega única. Ver o complemento obrigatório |
| Complemento obrigatório | Arquivo de evidência; destino que recusa aviso repetido |
| Produto de hoje | Escolhido na fase E; pode mudar sem mudar o padrão |
| Quem ajuda | Equipe de integração, canal e horário |
| Como sair dele | Ficha de exceção, resposta em 5 dias úteis |
| Quem paga o desajuste | Orçamento comum cobre metade, até o limite aprovado |
| Quando rever | 12/01/2028, ou quando houver mais três sistemas como a Fraude, ou com três exceções pelo mesmo motivo |

Os campos com **não** são os mais valiosos, e quase todo documento de padrão os esquece. Um padrão sem fronteira vira resposta para tudo. As exceções que ele gera são, na maioria, casos em que ele nunca deveria ter valido.

## A exceção também cabe em uma página
Uma exceção boa é um contrato pequeno. Quem pede ganha liberdade; em troca, deixa escrito o risco, a data e o caminho de volta.

| Campo | Exceção boa | Exceção ruim |
|---|---|---|
| Que regra | Padrão de avisos, versão 1 | "O padrão de TI" |
| Que requisito o padrão não cumpre | Reler 90 dias de avisos para investigar uma fraude | "Não atende" |
| O que foi tentado | Fila com arquivo; a busca levou 6 horas | Em branco |
| O que será usado | Plataforma de eventos operada por terceiro, só para a Fraude | "Uma solução moderna" |
| Risco, e quem o aceita | Uma pessoa só sabe operar; a diretora de risco aceita até dezembro | "Baixo" |
| O que reduz o risco | Contrato com atendimento 24 horas; duas pessoas em treino | Em branco |
| Vence em | 15/12/2027 | "Quando possível" |
| O que acontece no vencimento | Ou vira padrão, com estudo, ou a Fraude volta à fila; a verba da volta está reservada | "Reavaliar" |
| Quem responde | Nome, cargo e substituta | "A área" |
| Quantas vezes foi renovada | 0. A segunda renovação sobe um nível de alçada | Não consta |

O que acontece no vencimento e a contagem de renovações são os campos que mudam a curva da pia, vista em "Exceções abertas se acumulam". Renovar precisa custar um pouco mais que resolver.

David Barron e Todd Rakoff, de Harvard, defendem algo que ajuda a tirar a culpa da palavra exceção. Eles estudaram leis em que o Congresso dos Estados Unidos escreve a regra e já autoriza a agência a dispensá-la. A regra detalhada serve de **linha de base**: quem se afasta dela precisa mostrar em relação a quê, e o resultado pode ser comparado. Eles reconhecem o perigo do outro lado, o de o legislador posar de rigoroso com uma regra que sabe que ninguém vai cumprir [@barron2013, p. 269-270]. A transposição para uma empresa é nossa, e cabe bem: um padrão com exceções registradas informa mais que um padrão "sem exceções" que todos contornam calados.

## A exceção que chega já anunciada
Uma emissora fictícia de rádio e televisão tem a ficha acima, com resposta em 5 dias úteis. Faltam cinco semanas para a cobertura da eleição. O presidente, Anselmo, volta de uma feira e diz na reunião de segunda: "vamos usar a ferramenta de transcrição que eu vi. Já falei com o fornecedor". Ela está fora do padrão. Não há ficha.

Berenice, a arquiteta principal, tem outra folha na gaveta. Em março, o arquivo de imagens, uma equipe de três pessoas, pediu uma ferramenta parecida para transcrever fitas antigas. Mandou a ficha completa. Recebeu um não em cinco dias: "existe padrão".

**O que o presidente vê.** Uma eleição se cobre uma vez a cada dois anos. A redação perdeu a anterior para uma concorrente mais rápida. Cinco dias parecem uma eternidade a quem responde pela audiência.

**O que Lourdes, do arquivo, vai ver.** Que a regra existe para quem não encontra o presidente no elevador.

Berenice foi olhar o registro do ano antes de falar com qualquer um dos dois.

| Quem pediu | Pedidos | Aprovados | Espera média |
|---|---|---|---|
| Diretorias | 7 | 6 (86%) | 2 dias |
| Equipes | 17 | 5 (29%) | 19 dias |

A tabela não prova favor. Diretorias podem trazer casos melhores ou mais urgentes. Ela prova que alguém precisa olhar.

### Tratar igual não é responder igual
David De Cremer testou, em três experimentos, o que acontece quando quem lidera aplica os procedimentos ora de um jeito, ora de outro. A liderança inconsistente foi julgada menos justa. E deixou as pessoas inseguras sobre o próprio valor, sobretudo as que já se sentiam pouco apreciadas [@decremer2003]. O estrago não fica no pedido recusado.

A lição apressada seria tirar o julgamento da mesa: uma regra cega, igual para todos. Esther Duflo e colegas têm um dado que incomoda essa saída. Com o órgão ambiental de um estado da Índia, dobraram as inspeções em um grupo de fábricas e exigiram que as visitas a mais fossem sorteadas. As fábricas melhoraram pouco. Pelo modelo dos autores, uma inspeção escolhida pelo próprio órgão reduzia três vezes mais poluição que uma sorteada, porque ele sabia onde procurar os casos graves. E isso com uma informação que os próprios autores chamam de ruim [@duflo2018]. Critério humano com informação valia mais que igualdade mecânica.

Lemos os dois resumos. O primeiro é de laboratório, e o segundo fala de fábricas. Juntos, sugerem um desenho que é nosso: **a mesma ficha, o mesmo prazo e as mesmas perguntas para todos; e respostas diferentes quando os casos são diferentes, com o motivo escrito.**

### O que Berenice diz ao presidente
Assinar depois do fato resolve a segunda-feira e enterra a ficha. Recusar em nome da regra ignora que o caso talvez seja bom. Ela escolhe a porta de sempre, mais depressa do que de costume:

"A resposta sai em cinco dias úteis, como para todo mundo. Preciso de três coisas que só o senhor tem: o que a redação não consegue fazer com o padrão, quem aceita o risco e o que acontece com o contrato depois da eleição. Sento com alguém da redação hoje à tarde para preencher. E vou reabrir o pedido do arquivo, porque o motivo é parecido. Se eu aprovar o seu e não reler o deles, a próxima ficha não chega."

Anselmo não gostou do prazo. A exceção foi aprovada no quarto dia, até 30 de novembro, para a eleição. A do arquivo, relida, recebeu outro não, desta vez com o motivo: as fitas têm vozes de pessoas que não autorizaram o envio a um fornecedor de fora. Lourdes ganhou uma razão que dá para discutir e uma alternativa em teste.

**O preço.** A redação perdeu quatro dias de treino em um calendário de vinte e cinco. Berenice gastou um crédito com o presidente que não vai recuperar neste ano. E um não bem explicado continua sendo um não: Lourdes segue transcrevendo fita à mão.

::: exercicio O pedido do corredor
Uma diretora encontra você no café: "preciso daquela ferramenta até sexta, depois a gente regulariza". Na fila há dois pedidos de equipes, com oito dias de espera. Escreva o que responde ali, em até quatro frases, e o que faz com a fila.
:::
::: solucao
Uma versão: "Consigo resposta em cinco dias se a ficha chegar hoje, e ajudo a preencher. Se sexta é o limite de verdade, me diga o que acontece na sexta. Há dois pedidos na frente, há oito dias, e eles serão respondidos antes ou junto". Com a fila: responder às duas equipes até amanhã, mesmo que a resposta seja uma pergunta. O prazo que você defende diante da diretora já foi descumprido com elas.

**Correção, de 0 a 5.** Mesma ficha e mesmo prazo, sem sermão (1). Pergunta pelo dano real da data (1). Percebe que a fila atrasada enfraquece a própria regra, e a conserta (2). Oferece ajuda para preencher (1).
:::

**Um degrau acima.** Uma principal publica a tabela por origem do pedido a cada semestre, antes que alguém a monte por ela. Anselmo pode fazer mais que isso em uma frase, na segunda-feira seguinte: "preenchi a ficha, demorou vinte minutos, e o campo sobre a saída me fez mudar o contrato". Ele tinha ensinado, sem querer, que a regra era para os outros. Só ele consegue desensinar.

## O que a lei brasileira ensina sobre nomear marca
Uma empresa privada pode escrever o nome do produto no padrão sem dar satisfação. Um órgão público, não. Pela Lei 14.133, indicar marca ou modelo na compra de bens é excepcional e exige justificativa formal. As hipóteses incluem a necessidade de padronizar, a de manter compatibilidade com o que já existe e o caso em que só aquela marca, vendida por mais de um fornecedor, atende à necessidade [@lei14133, art. 41, I]. A mesma lei permite pedir amostra ou prova de conceito, se o edital previr [@lei14133, art. 41, II].

Leia as hipóteses como perguntas para qualquer comitê: a marca está aqui porque padroniza, porque combina com o que temos ou porque só ela serve? Uma quarta resposta, "porque gostamos", a lei não prevê. Isto não é aconselhamento jurídico; em compra pública, quem decide a redação é a assessoria do órgão.

# quebre
## O padrão obrigatório que quase todos descumpriram
Em 2013, o Conselho Nacional de Justiça instituiu o Processo Judicial Eletrônico, o PJe, como sistema dos tribunais brasileiros. A regra tinha cronograma, com 100% de implantação entre 2016 e 2018, conforme o porte. Proibia criar ou contratar outro sistema. E trazia uma porta de saída: o Plenário do Conselho podia dispensar um tribunal, a pedido dele, por circunstâncias locais [@cnj185, art. 34, 44 e 45].

No papel, é um padrão com exceção bem desenhada. O Tribunal de Contas da União foi ver, em auditoria julgada em julho de 2019.

- Os tribunais usavam **155 sistemas** ligados à tramitação de processos, sem contar o Supremo, em setembro de 2017 [@tcu2019, p. 9].
- Havia **quatro sistemas diferentes chamados PJe**, com arquiteturas e modelos de dados distintos [@tcu2019, p. 12].
- Entre os tribunais que usavam outra coisa, **um** tinha a dispensa do Plenário, o da 4ª Região [@tcu2019, p. 13].
- O desperdício por duplicidade e falta de integração foi estimado em pelo menos R\$ 374 milhões entre 2013 e 2017, só na esfera federal [@tcu2019, p. 28].

Uma exceção registrada e muitas de fato. A leitura apressada é "faltou punir". O relatório conta uma história mais incômoda. Em 2018, a Justiça Federal perguntou a 10.598 usuários o que achavam dos sistemas. O índice de satisfação do PJe foi de 37,9%. O do e-Proc, mantido justamente pelo tribunal que tinha a dispensa, foi de 78,3% [@tcu2019, p. 21-22]. O próprio Conselho da Justiça Federal alegou problemas técnicos do PJe ao adotar o e-Proc em um dos seus órgãos [@tcu2019, p. 21].

Quem saiu do padrão saiu, em parte, porque o padrão não cumpria o requisito.

A auditoria aponta causas que servem a qualquer empresa. O comitê que cuidaria do padrão se reunia cada vez menos. Mais de 80% das contribuições da consulta pública foram desconsideradas, sem que o motivo ficasse registrado. E as metas mediam a **entrega do produto**, e não se o problema tinha melhorado [@tcu2019, p. 24-26].

::: limite O que esse caso não prova
A pesquisa de satisfação ouviu usuários da Justiça Federal, e não uma amostra de todo o país. Na Justiça do Trabalho, que usa uma versão própria do PJe, a satisfação de quem trabalha nos tribunais foi de cerca de 72% em 2017, e a de quem usa de fora, de 61% [@tcu2019, p. 23]. O Conselho Nacional de Justiça disse que não reconhecia a pesquisa da Justiça Federal e pediu que ela saísse do relatório; o tribunal de contas recusou o pedido [@tcu2019, p. 30, 44]. Logo, "o PJe é ruim" não é conclusão. E a estimativa de R\$ 374 milhões é da equipe de auditoria, com os sistemas que ela conseguiu identificar.
:::

## Como se declara conformidade sem conformar
Dentro do mesmo relatório há uma aula sobre medir adesão. Além do sistema único, existia um padrão de **troca de informações** entre sistemas, com seis operações. A meta da Justiça Federal era ter 80% dos sistemas aderentes até 2018. Houve dúvida sobre o que era aderir. A resposta aprovada: conta como aderente quem usa **uma operação, de qualquer versão** [@tcu2019, p. 15].

Com essa régua, dá para bater a meta e não conversar. A Advocacia-Geral da União trocava dados com 45 órgãos judiciais. Todos permitiam consultar. Um terço, 15 deles, permitia intimar e peticionar [@tcu2019, p. 14]. Para quem usa, os outros 30 cumpriam o padrão no relatório e não no trabalho.

A regra que fica: defina a conformidade pelo que o usuário consegue fazer. "Implementa o padrão" é frase de fornecedor. "A advogada peticiona sem sair do sistema dela" é teste.

## O padrão mudou de lugar: do produto para o encaixe
Em setembro de 2020, a política mudou. Uma nova resolução criou a Plataforma Digital do Poder Judiciário e manteve o PJe como sistema **prioritário**. O restante da regra mudou de natureza: a plataforma funciona como modelo de convergência, com um repositório de soluções à disposição de todos os sistemas de processo eletrônico, e define padrões de desenvolvimento, comunicação e autenticação [@cnj335, art. 1º a 4º]. Os artigos que impunham o sistema único foram revogados [@cnj185]. Ficou proibido contratar sistema privado que crie dependência do fornecedor e não possa ser compartilhado [@cnj335, art. 5º].

```svg alt="Dois quadros. À esquerda, 2013: um produto, o PJe nacional, e variantes e outros sistemas fora da regra. À direita, 2020: PJe, eProc e SAJ ligados a serviços comuns" legenda="À esquerda, a regra diz que programa usar. À direita, diz como os programas se encaixam. Muda também o que a auditoria conta."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><text x="100" y="26" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">2013: um produto</text><text x="300" y="26" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">2020: um encaixe</text><path d="M200 12V226" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 5"/><rect x="24" y="44" width="152" height="44" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="100" y="71" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">PJe nacional</text><rect x="24" y="124" width="72" height="44" rx="8" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 4"/><text x="60" y="151" font-size="15" text-anchor="middle" fill="#e6edf3">variantes</text><rect x="104" y="124" width="72" height="44" rx="8" fill="#2a3139" stroke="#94a3b8" stroke-width="2" stroke-dasharray="6 4"/><text x="140" y="151" font-size="15" text-anchor="middle" fill="#e6edf3">outros</text><text x="100" y="196" font-size="15" text-anchor="middle" fill="#b9c5d2">quem difere</text><text x="100" y="216" font-size="15" text-anchor="middle" fill="#b9c5d2">está fora da regra</text><rect x="212" y="44" width="54" height="44" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="239" y="71" font-size="15" text-anchor="middle" fill="#e6edf3">PJe</text><path d="M239 88V122" stroke="#a9bdd3" stroke-width="2.5"/><rect x="272" y="44" width="54" height="44" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="299" y="71" font-size="15" text-anchor="middle" fill="#e6edf3">eProc</text><path d="M299 88V122" stroke="#a9bdd3" stroke-width="2.5"/><rect x="332" y="44" width="54" height="44" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="359" y="71" font-size="15" text-anchor="middle" fill="#e6edf3">SAJ</text><path d="M359 88V122" stroke="#a9bdd3" stroke-width="2.5"/><rect x="212" y="124" width="174" height="44" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="299" y="151" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">serviços comuns</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M299 88V122"/></circle><text x="300" y="196" font-size="15" text-anchor="middle" fill="#b9c5d2">quem difere</text><text x="300" y="216" font-size="15" text-anchor="middle" fill="#b9c5d2">precisa encaixar</text><text x="200" y="264" font-size="15" text-anchor="middle" fill="#e6edf3">A auditoria mudou junto: antes contava</text><text x="200" y="286" font-size="15" text-anchor="middle" fill="#e6edf3">sistemas, depois mediu integrações.</text></svg>
```

O padrão deixou de dizer **que programa** usar e passou a dizer **como os programas se encaixam**. É a troca que a fase D pode fazer antes, em vez de depois de sete anos.

Funcionou? A auditoria do próprio Conselho, com 90 tribunais em 2022 e 2023, dá um retrato misto. Cinquenta e três deles, 59%, tinham todos os serviços comuns integrados. Vinte e sete, 30%, também vigiavam se um deles, o de extração de dados, estava no ar. Cinco não tinham integrado nenhum [@cnjaca, p. 9-10]. Já nos 117 projetos de módulos novos, o atendimento aos critérios de desenvolvimento compartilhado ficou em 30,5% [@cnjaca, p. 31].

A integração andou. O compartilhamento, bem menos. Padronizar a tomada resolve a conversa entre aparelhos, e não convence ninguém a construir junto. É outra promessa, com outros incentivos.

## Mais de três mil dispensas, e uma em cada três sem leitura há dez anos
O ônibus espacial Columbia se desfez em fevereiro de 2003, com sete pessoas. A comissão que investigou o acidente dedicou páginas às dispensas de requisito. A lista de itens críticos tinha 5.396 perigos; 4.222 estavam na categoria mais grave. Desses, **3.233 tinham dispensa**, concedida quando não dava para redesenhar ou trocar a peça. Mais de 36% dessas dispensas não eram revistas havia dez anos [@caib2003, p. 188-189].

Faça as contas. São 77% dos itens mais graves com dispensa, e pelo menos 1.164 papéis que ninguém relia desde o começo dos anos 1990. A comissão conclui que um sistema com milhares de itens e dispensas é muito difícil de administrar, e que o risco crescera sem esforço vigoroso para reduzi-lo [@caib2003, p. 189].

A recomendação não foi "acabem com as dispensas". Foi mudar **quem as concede**: uma autoridade técnica independente, dona dos requisitos e de todas as dispensas a eles, fora da linha que responde pelo prazo de lançamento [@caib2003, p. 193].

::: limite Não leve o exemplo longe demais
A comissão não disse que uma dispensa vencida derrubou a nave. O número de dispensas aparece como sinal de um sistema de segurança que perdia a capacidade de enxergar. Comparar isso com a fila de um banco seria desrespeito. O que se transfere é o mecanismo: quem tem pressa não pode ser a única pessoa a dispensar a regra, e uma dispensa que ninguém relê deixa de ser decisão.
:::

## A data venceu, e o equipamento continuou ligado
O Windows XP perdeu o suporte do fabricante. O governo britânico deu ao serviço de saúde um tempo a mais, com ajuda temporária até abril de 2015, e avisou por escrito que era essencial ter planos sólidos de migração. É uma exceção com data.

Em 12 de maio de 2017, dia do ataque WannaCry, cerca de 5% dos equipamentos do serviço ainda usavam o XP. Parte da explicação é técnica: o sistema vinha embutido em aparelhos como os de ressonância magnética, que o hospital não podia atualizar sozinho [@nao2018, p. 18]. O Ministério não tinha um mecanismo formal para saber se as organizações haviam seguido o aviso [@nao2018, p. 6].

O ataque atingiu pelo menos 80 dos 236 grupos hospitalares da Inglaterra, e estima-se que mais de 19 mil consultas tenham sido canceladas [@nao2018, p. 6-7]. Agora o detalhe que muda a lição: **a maioria das máquinas infectadas não usava XP**. Usava o Windows 7, que tinha suporte, e estava sem a correção instalada [@nao2018, p. 10].

O caso derruba duas ideias confortáveis. A primeira: "tem data, então está resolvido". A data venceu dois anos antes. A segunda: "está no padrão, então está seguro". A versão certa, sem cuidado, caiu junto. Um padrão diz o que instalar. Ele não instala a atualização de terça-feira.

O catálogo de controles do NIST trata disso com sobriedade. O controle sobre componentes sem suporte manda trocar **ou** arranjar outra fonte de suporte. O texto admite que há casos em que trocar não é possível, e sugere reduzir o risco isolando o componente de redes públicas [@nist80053, SA-22]. Exceção boa tem isso: o que se faz enquanto a troca não vem.

## A opção mais barata, com mais ganhos e mais arriscada
O Reino Unido decidiu trocar o rádio de policiais, bombeiros e ambulâncias, uma rede dedicada, por uma rede comercial de celular 4G. O plano comparou três caminhos: ficar no rádio, o de menor risco; construir um 4G só para o serviço público, o mais caro; ou usar a rede comercial, o mais barato, com mais benefícios, **e o mais arriscado** [@nao2016, p. 44].

Olhe com os olhos desta aula. O requisito existia, e era vago. Os serviços poderiam ficar no rádio até que a nova rede fosse "pelo menos tão boa". O órgão de auditoria avisou em 2016 que definir isso era complexo e abria espaço para desacordo [@nao2016, p. 9]. E a tecnologia que cumpriria os itens mais duros ainda não existia para comprar:

- em julho de 2016 não havia **nenhum aparelho** que funcionasse na nova rede, porque os padrões de software mal tinham chegado ao mercado [@nao2016, p. 23];
- falar direto de aparelho a aparelho, sem rede, usado em operações sigilosas, não estaria disponível por algum tempo [@nao2016, p. 26];
- nenhum país havia feito aquilo em escala nacional [@nao2016, p. 13].

A mesma página que traz as opções mostra que outro país preferiu usar o 4G comercial primeiro para dados e deixar a voz para quando a tecnologia amadurecesse. O programa britânico avaliou algo parecido e descartou. E **não estudou** um calendário mais lento [@nao2016, p. 45].

O plano previa a rede em operação em 2020. Em março de 2023, o mesmo órgão contava cerca de 2 bilhões de libras gastos na rede nova e 2,9 bilhões para manter a antiga desde 2015, sem data segura para desligá-la. A empresa contratada para o programa de conversa em grupo saiu, e nada do que ela entregou seria usado [@nao2023, p. 6]. A auditoria não atribuiu culpa, e seguimos o exemplo.

O que a fase D poderia perguntar, com o que se sabia em 2016:

| Pergunta | Resposta em 2016 |
|---|---|
| O obrigatório está escrito com número? | Em parte; "tão boa quanto" ficou aberto |
| Existe em operação, em algum lugar, com este tamanho? | Não |
| O que ainda precisa ser inventado? | Aparelhos, prioridade na rede, conversa em grupo adaptada |
| Dá para entregar parte do valor sem a parte imatura? | Outro país achou que sim, com dados antes da voz |
| Quanto custa esperar? | Não foi estudado como opção |

"Mais barata" era verdade no plano. O custo do que não existe não cabe na coluna do preço. Cabe na coluna do risco, e a soma com pesos tende a escondê-lo, como o zero do lote na primeira passada.

## O que se mediu sobre padronizar
Depois de casos ruins, é justo perguntar se padrões funcionam. Três pesquisas, com métodos diferentes.

| Estudo | O que fez | O que achou |
|---|---|---|
| Boh e Yellin (2006) | Levantamento em empresas, sobre uso de padrões de arquitetura | O uso ajuda a administrar infraestrutura, aplicações e dados entre unidades [@boh2006] |
| Foorthuis e outros (2010) | 293 respostas, sobretudo da Holanda | Ajuda a padronizar e integrar; poucos veem controle de custo [@foorthuis2010] |
| Beese e outros (2022) | 249 gestores, sobretudo de grandes empresas europeias | Mais gestão de arquitetura vai com menos complexidade técnica [@beese2022] |

A de Foorthuis é a mais útil para quem vai defender um padrão amanhã, porque traz os números bons e os ruins. Para 55,6%, a arquitetura é um bom instrumento para padronizar e integrar. Para controlar custos, só 13,4% dizem o mesmo [@foorthuis2010, p. 9]. E a resposta do terceiro palpite: 51,3% afirmam que projetos obrigados a seguir a arquitetura começam **mais devagar**, e 10,4%, mais depressa [@foorthuis2010, p. 10].

Quem escreve o padrão e quem o cumpre também não veem a mesma coisa. Entre criadores, 64,6% acham que ele ajuda a padronizar; entre usuários, 47,6% [@foorthuis2010, p. 11]. Não apresente ao comitê só a opinião de quem escreveu.

O que faz um projeto seguir? Três práticas se destacaram na análise: conferir a conformidade dos projetos, a direção falar do assunto e **oferecer ajuda** [@foorthuis2010, p. 1]. Multa e prêmio em dinheiro eram raros, e 83,5% disseram que nunca ou quase nunca eram usados [@foorthuis2010, p. 8].

Na de Beese, a complexidade da organização puxa a da tecnologia, e a força dessa puxada depende da gestão de arquitetura: com pouca gestão, a ligação é clara; com muita, some [@beese2022, p. 12]. Quer dizer que o padrão segura parte da bagunça que a reorganização cria. Não quer dizer que ele cure a reorganização.

::: limite As três medem percepção, em um dia só
São questionários. Quem responde trabalha com o assunto, e quem tem boa gestão talvez tenha também dinheiro, tempo e calma. Nenhuma sorteou empresas para ter ou não ter padrão. "Vai com" é o verbo certo; "causa", não. E de Boh e Yellin só lemos o resumo.
:::

## A saúde padronizou antes, e mediu o que a tecnologia só opina
Hospitais e sistemas de saúde têm listas de remédios padronizados há décadas. A lógica é a da fase D: comprar menos variedade, negociar melhor, treinar uma vez e abrir exceção quando o padrão não serve. Com uma diferença preciosa: ali se registra o que aconteceu com cada pessoa.

Em julho de 2021, o serviço de saúde dos veteranos dos Estados Unidos trocou o inalador padrão. O novo tinha outro remédio, parecido, e **outro jeito de usar**. Alexander Rabin e colegas acompanharam cerca de 260 mil pacientes, comparando cada um consigo mesmo, em períodos com um e com outro. Entre quem trocou, o período com o novo padrão teve 10% mais internações por causa respiratória e 5% mais idas à emergência. Em uma segunda comparação, entre quem trocou e quem não trocou, a mortalidade foi a mesma [@rabin2025]. O estudo é observacional, e quase todos eram homens idosos.

Por que uma troca razoável no papel saiu cara? Um segundo estudo, com parte da mesma equipe, ouviu 26 profissionais e 12 pacientes. As respostas parecem ata de projeto de tecnologia. A decisão pareceu vir de cima e pelo custo. A explicação de como usar chegou depois do problema, e não antes. Pessoas com pouca força nas mãos ou no sopro não conseguiam usar o aparelho. E os pedidos de exceção davam muito trabalho e, no relato de alguns, eram decididos sem critério claro: em um lugar, ora sim, ora não; em outro, sempre não [@takamine2026].

| O que falhou na troca do inalador | A pergunta para um padrão de tecnologia |
|---|---|
| O jeito de usar mudou junto com o remédio | O que muda nas mãos de quem usa, além do nome? |
| Treino depois do problema | Quem é treinado antes, e com que tempo? |
| Exceção sem critério | Duas pessoas com o mesmo caso recebem a mesma resposta? |
| Meta de conversão por unidade | A meta conta trocas feitas ou resultado bom? |

Seria um erro concluir que padronizar faz mal. Uma revisão de 62 estudos americanos sobre trocas de remédio por motivo não médico encontrou efeito neutro em 64,1% das medidas, negativo em 22,8% e positivo em 13,1%. Os estudos feitos por quem implantou a troca relataram menos efeitos ruins [@arbanas2026]. Guarde o outro lado do mesmo cuidado: a revisão foi paga pela associação da indústria farmacêutica, que perde com as trocas.

O Brasil mostra o que acontece quando a porta da exceção fica fora da casa. Yonara Oliveira e colegas examinaram 987 ações judiciais que pediam remédios ao estado do Rio Grande do Norte, de 2013 a 2017. Dos 1.517 itens pedidos, 60,7% estavam fora da lista nacional, e em 75% dos casos havia alternativa no serviço público [@oliveira2020]. O grupo conclui que as decisões judiciais atrapalham a gestão. Quem defende o paciente diria que a ação existe porque a via administrativa não respondeu. O estudo não mede isso.

Para a fase D, fica uma regra: **se a sua organização não oferece um caminho de exceção rápido e com critério, as pessoas vão achar outro**. Será o cartão corporativo, a diretora amiga ou o projeto que "não é de TI".

## Todos iguais, e a falha também
Existe um argumento contra o padrão que não depende de gosto. Se todos usam a mesma fila, a falha da fila para todos.

Faça a conta com cuidado, porque ela tem uma armadilha. Suponha que cada tecnologia pare 10 horas por ano. Com oito sistemas na mesma fila, são 80 horas de sistema parado. Com oito tecnologias diferentes, cada uma parando 10 horas, também são 80. **A média não muda.** Muda a forma: no primeiro caso, tudo para junto; no segundo, para um pouco de cada vez. Se a sua operação aguenta um sistema fora e não aguenta oito, a forma importa mais que a média.

Só que as 10 horas não são iguais nos dois casos. Com uma tecnologia, a equipe a conhece bem e volta antes. Com oito, cada queda é a primeira.

Na segurança, a discussão é antiga. A intuição diz que um parque todo igual é presa fácil. Ken Birman e Fred Schneider defendem que isso simplifica demais. Olhando como o atacante reage, concluem que um parque uniforme **combinado com diversidade automática** é uma defesa bem sensata [@birman2009]. Só lemos o resumo, e é um artigo de opinião técnica, e não uma medição.

::: debate Um padrão só, dois, ou nenhum?
**Um só:** menor custo de manter, equipe que conhece, integração mais simples. Risco: todos param juntos, e a casa demora a notar que há algo melhor.

**Dois, de propósito:** uma saída testada e comparação permanente. Risco: paga-se o custo de manter duas vezes, e a segunda opção apodrece se ninguém a usa de verdade.

**Nenhum, só regras de encaixe:** cada equipe escolhe, desde que cumpra os testes de fronteira. Risco: o custo de manter se espalha e some das contas. Pede equipes que respondem de verdade pelo que operam.

**Onde cada um tem razão:** a conta do teorema decide o primeiro caso. A pergunta "aguentamos tudo parado junto?" decide o segundo. A pergunta "quem atende de madrugada?" decide o terceiro. A aula fica com um padrão por família de requisito, escrito como encaixe sempre que der, e com a segunda opção só onde a parada conjunta for insuportável.
:::

## Quem perde quando a tecnologia é padronizada
**Quem domina a que saiu.** Uma pessoa com quinze anos na tecnologia aposentada recebe a notícia em um comunicado. Ela sabe por que certas rotinas rodam às 3h, e é a primeira que o projeto vai procurar em segredo. Converse com ela antes, e ponha tempo de aprendizado no plano, com verba.

**A equipe pequena com necessidade rara.** O padrão é feito para o caso comum. Quem atende poucas pessoas, em uma língua menos falada ou com um equipamento antigo, cai sempre no desajuste. A tabela de custos mostra quem são: leia a coluna do padrão procurando os maiores números, e pergunte quem está por trás deles.

**Quem usa tecnologia de apoio.** Um padrão de interface que não funciona com leitor de tela fecha a porta em todos os sistemas de uma vez. Acessibilidade entra na lista do que elimina, e não na do que soma pontos.

**Quem compra de fora do grande centro.** Exigir uma tecnologia certificada por dois fornecedores do país reduz a concorrência a dois. Às vezes é necessário. Precisa estar escrito, com o motivo.

Poder também muda de mãos. Quem escreve o padrão decide que conhecimento vale um emprego nos próximos anos. É mais uma razão para publicar o estudo, ouvir quem opera e registrar por que uma objeção foi recusada, que foi exatamente o que faltou na consulta do PJe.

# agora
## Um roteiro de duas semanas para a sua fase D
1. **Dia 1.** Junte de cinco a dez requisitos das fases anteriores. Preencha a ficha da linha 1 para cada um. O que não tiver medida volta para quem pediu.
2. **Dia 2.** Marque os obrigatórios. Para cada um, escreva o que acontece se não for cumprido. Se nada acontecer, ele passa a desejável.
3. **Dias 3 e 4.** Traduza cada obrigatório em exigência técnica, sem nome de tecnologia. Faça a conta de capacidade com o percentil, e não com a média.
4. **Dia 5.** Procure o padrão que já existe. Se ele cumpre, use e registre em uma linha. Metade das fases D deveria acabar aqui.
5. **Dias 6 e 7.** Se não cumpre, liste os outros sistemas com a mesma necessidade. Um só: é caso de exceção. Três ou mais: é caso de rever o padrão.
6. **Dias 8 e 9.** Monte a tabela de manter e desajuste. Peça os números a quem defende e a quem se opõe.
7. **Dia 10.** Teste a parte mais arriscada, e escreva o que foi visto, com o número de tentativas.
8. **No fim.** Publique uma página: ou o padrão, ou a exceção, ou "seguimos o padrão que existe".

O "metade" do passo 4 e o "três ou mais" do passo 5 são palpites de prática desta aula, e não resultado de pesquisa. A tabela do passo 6 é que decide.

## Exercícios, do reconhecimento à prova
::: exercicio 1. Requisito, padrão ou produto?
Classifique e reescreva o que estiver no lugar errado: (a) "Usar a nuvem do fornecedor X em todos os projetos"; (b) "O extrato abre em até 2 segundos para 95 de cada 100 pessoas, em celular simples e rede 3G"; (c) "Mensagens entre sistemas usam formato aberto e documentado"; (d) "O sistema precisa ser moderno"; (e) "Banco de dados relacional para dados que mudam e precisam bater".
:::

::: solucao
(a) Produto escrito como padrão. Reescreva pela necessidade: "hospedagem com dados no país, saída documentada e atendimento 24 horas"; a marca vai para o anexo. (b) Requisito medido, e bom: tem número, condição e público. (c) Padrão, escrito como encaixe. (d) Nenhum dos três. Pergunte o que a pessoa não consegue fazer hoje. (e) Padrão, por classe. Falta a fronteira: a partir de que volume, ou para que tipo de consulta, ele deixa de valer?
:::

::: exercicio 2. Do desejo ao cenário
Uma escola escreve: "a matrícula on-line tem que ser rápida". Escreva o cenário com as seis partes e o campo "se não cumprir".
:::

::: solucao
Fonte: família de estudante. Estímulo: envia o formulário com dois anexos. Ambiente: primeira manhã do período, com 300 famílias ao mesmo tempo, parte delas em celular. Parte atingida: recepção de matrículas. Resposta: a família recebe número de protocolo. Medida: 95 de cada 100 em até 20 segundos, e nenhuma perde o que digitou se a rede cair. Se não cumprir: a família vai à fila presencial, e quem trabalha no horário da escola perde a vaga.

A última frase muda a prioridade. Também revela um requisito escondido: não perder o que foi digitado pesa mais que os 20 segundos. Os números são inventados; os seus saem de uma conversa com a secretaria e com as famílias.
:::

::: exercicio 3. A folga
Um posto recebe 20 exames por hora no pico, e o resultado precisa entrar no prontuário em até 10 minutos em 90 de cada 100 casos. Pelo modelo da aula, qual é a capacidade necessária e qual a ocupação? Um gestor propõe cortar um terço da capacidade, "que fica ociosa". O que você responde?
:::

::: solucao
$t = 1/6$ de hora e $\ln\frac{1}{0{,}1} \approx 2{,}30$. Logo $\mu \ge 20 + 6 \times 2{,}30 \approx 33{,}8$ exames por hora, com ocupação de 59%. Cortar um terço deixa 22,5 por hora. Então $\mu - \lambda = 2{,}5$, e a chance de passar de 10 minutos é $e^{-2{,}5/6} \approx 0{,}66$. Dois em cada três exames atrasariam.

A resposta ao gestor: "dá para cortar, se mudarmos o requisito, e quem muda o requisito é a direção clínica, sabendo desse número". O modelo é grosseiro, e a conclusão resiste a ele, porque a diferença é enorme.
:::

::: exercicio 4. A exceção se paga?
Uma cooperativa mantém uma tecnologia de relatórios que custa 70 por ano. O setor de campo pede outra, que custa 50 para manter. O desajuste hoje é: campo 30, vendas 12, finanças 0. Com a nova, seria: campo 2, vendas 5, finanças 25. (a) A nova se paga como acréscimo? (b) E como **substituta** da atual?
:::

::: solucao
(a) As quedas são 28 no campo, 7 em vendas e 0 em finanças, que fica na atual. Somam 35, menos que 50. Não se paga.

(b) Hoje: 70 de manter mais 42 de desajuste, 112. Com a nova no lugar da atual: 50 mais 32, 82. A troca economiza 30 por ano.

A lição está no contraste. O pedido foi recusado como exceção e seria aceito como novo padrão. Quem só julga pedidos de acréscimo nunca faz a segunda conta. Falta somar o custo da passagem, que aparece uma vez: se ele for de 90, a troca se paga em três anos, sem contar juros.
:::

::: exercicio 5. O caminho passo a passo pode errar
Uma equipe escolhe padrões assim: pega a melhor tecnologia sozinha e vai acrescentando a que mais ajuda, até não melhorar. Mostre um caso em que ela não chega ao melhor conjunto. Dica: três tecnologias com o mesmo custo de manter, 12, e quatro sistemas.
:::

::: solucao
Desajustes: A = (10, 10, 10, 10); B = (0, 0, 40, 40); C = (40, 40, 0, 0). Sozinhas, A custa 12 + 40 = 52; B e C, 92 cada. A equipe começa por A. Acrescentar B dá 24 + 20 = 44. Acrescentar C dá 36 + 0 = 36. Para aí, com as três.

O melhor é {B, C}: 24 + 0 = 24. A foi a melhor primeira escolha e sobrou no fim. O método só acrescenta, e nunca pergunta "o que dá para tirar?". O conserto é barato: depois de cada acréscimo, teste a retirada de cada tecnologia que já estava. Nesse caso resolve. Não há garantia de que resolva sempre.

A história é comum: a tecnologia de uso geral chegou primeiro, as especializadas vieram depois, e ninguém desligou a geral, porque ela tinha sido uma boa decisão.
:::

::: exercicio 6. O que dá para escrever na ata
A equipe fez 40 trocas de servidor e nenhuma perdeu aviso. O diretor quer escrever "não perde avisos". Que frase você assina? E se uma das 40 tivesse perdido?
:::

::: solucao
Com 40 acertos em 40, ainda é compatível uma perda em até 7% das trocas, porque $1 - 0{,}05^{1/40} \approx 0{,}072$. Assine: "em 40 trocas provocadas, nenhuma perdeu aviso; o teste não descarta perdas raras, e por isso a rotina diária de conferência continua".

Se uma perdeu, a conta de estatística importa menos. Alguém precisa saber **por que** ela perdeu. Uma falha entendida e corrigida vale mais que vinte acertos novos.
:::

## Questão de qualificação: a curva de 90 dias
::: exercicio 7. O padrão da Rede Umbuzeiro
A Rede Umbuzeiro, fictícia, cuida de pacientes em casa. O padrão de dados é um banco relacional, usado por 14 sistemas. A equipe de monitoramento pede uma tecnologia especializada em séries de medidas. O comitê se reúne em dez dias. Estes são os documentos:

- **Pedido da equipe.** "O padrão não aguenta o volume." São 1.200 aparelhos, com uma leitura a cada 10 segundos.
- **Teste da operação.** O padrão recebeu 900 leituras por segundo durante uma semana, sem atraso. A curva de 90 dias de um paciente levou 41 segundos para abrir.
- **Requisito escrito pela enfermagem.** "A curva de 90 dias abre em até 3 segundos, em 95 de cada 100 vezes."
- **Registro de uso.** Em 96% das aberturas, a enfermeira olha 7 dias ou menos.
- **Demonstração do fornecedor.** A curva de 90 dias abriu em 0,4 segundo. A base tinha um dia de dados.
- **Finanças.** Manter a tecnologia nova custa 210 mil por ano. O desajuste do monitoramento foi estimado em 60 mil pela operação e em 190 mil pela própria equipe. Mais um sistema, o de pesquisa, ganharia 25 mil.
- **Lista de exceções.** Há cinco abertas contra o padrão. Três estão vencidas, e as três dizem "consulta longa demora".
- **Plano de crescimento.** De 1.200 para 6.000 aparelhos em 18 meses.

Escreva a recomendação em uma página, com o que ainda precisa ser descoberto e o que faria você mudar de posição.
:::

::: solucao
**O que os documentos dizem quando se cruzam.** O volume não é o problema. São 1.200 aparelhos divididos por 10 segundos, 120 leituras por segundo, contra 900 testadas. Com 6.000 aparelhos, serão 600, ainda abaixo. O argumento da equipe está errado, e a queixa dela está certa: 41 segundos contra 3.

A demonstração não prova nada sobre 90 dias, porque a base tinha um. O registro de uso mostra que o caso comum é de 7 dias. **Isso não autoriza jogar fora os 4%.** Quem abre 90 dias pode estar diante do caso difícil.

A conta: na estimativa mais alta, 190 + 25 = 215 mil contra 210 mil. Na mais baixa, 85 contra 210. A decisão depende inteiramente de uma estimativa que varia três vezes. Não dá para apoiá-la em cima disso.

**Resposta A: consertar dentro do padrão.** Ninguém enxerga 777.600 pontos em uma tela, que é o que 90 dias de um paciente somam. Guardar um resumo por hora reduz a curva a 2.160 pontos. A equipe testa em duas semanas, com 90 dias de dados verdadeiros. Se abrir em 3 segundos, o pedido se resolve, e três exceções vencidas talvez se resolvam junto. Precisa de aval clínico: um resumo por hora pode apagar um pico de dois minutos que importa. Guardar também o mínimo e o máximo de cada hora ajuda, e quem diz se é suficiente é a enfermagem.

**Resposta B: exceção com data.** Defensável se o teste de A falhar ou se a clínica recusar o resumo. Uma exceção só para o monitoramento, por 12 meses, com quem aceita o risco, o plano de volta e o número que decidiria a virada.

**Resposta C: rever o padrão.** Três exceções vencidas pelo mesmo motivo são o aviso de que a fronteira do padrão está errada. A mudança pode ser modesta: escrever que ele não vale para curvas longas e oferecer um complemento. Adotar já a tecnologia nova como segundo padrão, com esses números, é o que menos se sustenta.

**O que descobrir antes.** O que a enfermeira faz nos 4%; o tempo da tecnologia nova com 90 dias e muitos pacientes ao mesmo tempo; o motivo real das três exceções vencidas; quem sabe operar a novidade.

**Critérios de correção.** Uma boa resposta (1) faz a divisão e separa volume de tempo de consulta; (2) recusa a demonstração sem acusar o fornecedor de má-fé; (3) trata os 4% como pessoas, e não como resto; (4) mostra que a conta não decide; (5) liga as três exceções vencidas ao padrão; (6) põe data, responsável e condição de mudança. Perde ponto quem escolhe a tecnologia primeiro e arruma os números depois, em qualquer direção.
:::

## Uma pesquisa que cabe em um semestre
**Pergunta.** Exceções a padrões de tecnologia com campo "o que acontece no vencimento" preenchido duram menos que as sem esse campo?

**Método.** Acompanhar o registro de exceções de três a cinco organizações, desde a abertura. Medir o tempo até o encerramento, com análise de sobrevivência, porque muitas ainda estarão abertas no fim do estudo. Comparar pelo campo, separando por tamanho do sistema e por quem concedeu.

**Dado.** A lista de exceções, com datas de abertura, renovação e fim. Sem nomes de pessoas.

**Ameaças à validade.** Quem preenche melhor o campo talvez já fosse encerrar antes; o campo seria sintoma, e não causa. Uma saída é introduzir o campo em datas sorteadas, uma organização por vez. Exceção encerrada no papel pode seguir viva na máquina: confira uma amostra.

**O que mudaria a conclusão.** Se o tempo cair igual nas organizações que ainda não receberam o campo, a causa é outra, como uma auditoria no mesmo período.

# lembrar
## O que está firme e o que é aposta
**Firme, por raciocínio.** Média e percentil exigem capacidades diferentes. Uma tecnologia a mais se paga quando a soma do que ela economiza passa do custo de mantê-la. Vinte acertos seguidos não provam que a falha é rara.

**Firme, por documento.** No caso do PJe, um padrão obrigatório conviveu com 155 sistemas e uma única dispensa formal, e a regra depois mudou de produto para plataforma. No caso Columbia, mais de um terço das dispensas graves não era revisto havia dez anos.

**Razoável, com prova fraca.** Padrões andam junto com menos complexidade e melhor integração, na percepção de quem respondeu. Que eles **causem** isso, as pesquisas que lemos não mostram.

**Aposta desta aula.** O imposto pequeno sobre a renovação, o orçamento comum para o desajuste e o gatilho de três exceções pelo mesmo motivo. Fazem sentido, e não achamos estudo que os teste.

## Três discussões abertas
**Medir o efeito de um padrão, e não a opinião sobre ele.** Os três levantamentos citados perguntam a pessoas. *Como investigar:* comparar, na mesma organização, o tempo de recuperação de quedas antes e depois de cada tecnologia virar padrão, tendo como controle as que ainda não viraram. *Ameaça:* a que vira padrão costuma ser a que já ia bem.

**Quando padronizar o encaixe é melhor que padronizar o produto.** O caso dos tribunais sugere que a integração anda e o compartilhamento não. É um caso só, em um setor com autonomia garantida por lei. *Como investigar:* casos comparados em empresas e governos, com o mesmo roteiro. *O que mudaria a conclusão:* encontrar encaixes que falham onde o produto único funcionou, por exemplo quando a segurança depende de atualizar tudo no mesmo dia.

**O que acontece quando programas de inteligência artificial sugerem a tecnologia.** Se a sugestão puxa para o que é mais popular nos textos que alimentaram o modelo, ela empurra todos na mesma direção. Isto é hipótese da aula; não procuramos estudos sobre o ponto. *Como começar:* pedir a mesma escolha com requisitos diferentes e ver se a resposta muda com eles.

## O que faria esta aula mudar de conselho
Um estudo com comparação honesta mostrando que empresas com liberdade total de tecnologia recuperam falhas tão depressa quanto as padronizadas. Ou um que mostrasse exceções com data e verba durando tanto quanto as sem data. Nos dois casos, boa parte do trabalho de um comitê de padrões seria teatro, e seria melhor gastar o tempo ajudando projetos.

## Para a segunda-feira
1. Escolha um requisito do seu projeto e escreva o percentil. Se ninguém souber responder "quantos em cada cem?", você achou a primeira conversa da semana.
2. Abra a lista de exceções. Conte quantas venceram e quantas têm o mesmo motivo.
3. Pegue um padrão e procure a frase "não vale para". Se não existir, escreva uma e mostre a quem o usa.
4. Pergunte a quem paga o desajuste: "o que esta regra custa a você?". Anote o número, mesmo grosseiro.
5. Descubra se quem concede exceções também responde pelo prazo do projeto. Se for a mesma pessoa, sugira uma segunda assinatura.

E quando **não** fazer nada disto? Quando há um sistema, uma equipe e uma tecnologia que todos conhecem. Padrão é ferramenta para quem decide a mesma coisa muitas vezes. Quem decide uma vez precisa só de um bom requisito.
