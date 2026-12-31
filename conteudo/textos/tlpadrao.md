# ideia
## O fim de semana em que Jandira escreveu 41 regras
Um padrão técnico é o pequeno conjunto de escolhas que o time combinou não discutir de novo a cada mudança. Esta aula conta como uma tech lead recém-chegada escreveu regras demais, viu ninguém segui-las e recomeçou com seis.

Tudo aqui é inventado. A **Rede Maré Alta** leva livros a cidades do litoral em 14 ônibus. O sistema que registra os empréstimos é cuidado por seis pessoas: **Jandira**, sênior até outro dia e agora tech lead; **Cosme**, o mais antigo; **Aurora**, sênior; **Teodoro**, pleno; **Lívia**, júnior; **Benjamim**, estagiário. **Zuleica** é a gerente. **Otoniel** cuida de produto.

Na segunda-feira, 15 de março de 2027, às 18h30, 37 leitores receberam a mensagem "seu livro está atrasado". Não estava. O prazo ia até as 21h30 daquela noite, e muitos vinham a caminho do ônibus com o livro na mochila. O computador do ônibus gravava a hora da parede, sem dizer de que lugar era aquela hora. O computador central lia o mesmo número como hora universal, três horas à frente. A diferença virou acusação.

Jandira levou aquilo para casa. No sábado e no domingo, escreveu o documento que, na cabeça dela, impediria o próximo erro: 41 regras, da hora com fuso até o tamanho das linhas. Ficou bonito. Na segunda, avisou o time.

```svg alt="Linha do tempo de março a junho de 2027: avisos falsos, 41 regras, novos avisos falsos, encontro, verificação e lista zerada" legenda="A regra existia no papel em 12 de abril. O erro parou quando ela ganhou motivo, tamanho e verificação. Leia de cima para baixo."
<svg viewBox="0 0 400 354" font-family="system-ui"><rect width="400" height="354" fill="#0f1419"/><path d="M124 30V320" stroke="#64748b" stroke-width="3"/><text x="104" y="35" font-size="15" text-anchor="end" fill="#b9c5d2">15/03</text><circle cx="124" cy="30" r="7" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><g transform="translate(142 18) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v10a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-10" /><path d="M3 7l9 6l9 -6" /></g><text x="174" y="28" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">37 avisos falsos</text><text x="174" y="48" font-size="15" text-anchor="start" fill="#b9c5d2">o erro da hora sem fuso</text><text x="104" y="93" font-size="15" text-anchor="end" fill="#b9c5d2">22/03</text><circle cx="124" cy="88" r="7" fill="#b9c5d2" stroke="#0f1419" stroke-width="2"/><g transform="translate(142 76) scale(1)" fill="none" stroke="#b9c5d2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="174" y="86" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">41 regras anunciadas</text><text x="174" y="106" font-size="15" text-anchor="start" fill="#b9c5d2">escritas por uma pessoa</text><text x="104" y="151" font-size="15" text-anchor="end" fill="#b9c5d2">12/04</text><circle cx="124" cy="146" r="7" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><g transform="translate(142 134) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v10a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-10" /><path d="M3 7l9 6l9 -6" /></g><text x="174" y="144" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">12 avisos falsos</text><text x="174" y="164" font-size="15" text-anchor="start" fill="#b9c5d2">o mesmo erro, outro arquivo</text><text x="104" y="209" font-size="15" text-anchor="end" fill="#b9c5d2">14/04</text><circle cx="124" cy="204" r="7" fill="#facc15" stroke="#0f1419" stroke-width="2"/><g transform="translate(142 192) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="174" y="202" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">Encontro das cicatrizes</text><text x="174" y="222" font-size="15" text-anchor="start" fill="#b9c5d2">41 viram 6</text><text x="104" y="267" font-size="15" text-anchor="end" fill="#b9c5d2">10/05</text><circle cx="124" cy="262" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><g transform="translate(142 250) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="174" y="260" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">A máquina começa a barrar</text><text x="174" y="280" font-size="15" text-anchor="start" fill="#b9c5d2">27 faltas antigas na lista</text><text x="104" y="325" font-size="15" text-anchor="end" fill="#b9c5d2">28/06</text><circle cx="124" cy="320" r="7" fill="#34d399" stroke="#0f1419" stroke-width="2"/><g transform="translate(142 308) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="174" y="318" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">Lista antiga em zero</text><text x="174" y="338" font-size="15" text-anchor="start" fill="#b9c5d2">sete semanas depois</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="6.6000000000000005s" begin="-0s" repeatCount="indefinite" path="M124 30L124 320"/></circle></svg>
```

Três semanas depois, o mesmo erro voltou, em outro arquivo, e mandou mais 12 avisos falsos. A regra que o impediria era a de número 17.

**Em uma frase.** Escrever a regra e ter a regra são dois trabalhos diferentes.

## Um padrão tem quatro partes, e o documento dela tinha uma
Uma regra de time precisa caber em quatro linhas: o que se faz, por que se faz, quando se pode fazer diferente e como se descobre que alguém não fez.

::: definicao Regra de time, nesta aula
Um combinado curto com **regra** (o gesto que se espera), **motivo** (o estrago que ela evita, de preferência um que já aconteceu), **exceção** (a situação em que sair dela é certo, e o que se escreve ao sair) e **verificação** (quem ou o que percebe a falta, e quando). Se faltar a verificação, é um conselho. Se faltar o motivo, é uma ordem.
:::

```svg alt="Quatro cartões da regra R1: regra, motivo, exceção e verificação" legenda="As quatro partes de uma regra. Tire a verificação e sobra um conselho; tire o motivo e sobra uma ordem. O contorno acende na ordem de leitura."
<svg viewBox="0 0 400 332" font-family="system-ui"><rect width="400" height="332" fill="#0f1419"/><rect x="8" y="8" width="384" height="61" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(20 20) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="60" y="35" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">Regra</text><text x="60" y="57" font-size="15" text-anchor="start" fill="#e6edf3">Todo instante é gravado com fuso.</text><rect class="move" x="8" y="8" width="384" height="61" rx="9" fill="none" stroke="#6aaeff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6.4s" repeatCount="indefinite" keyTimes="0;0.125;0.25;1" values="0;1;0;0"/></rect><rect x="8" y="79" width="384" height="82" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><g transform="translate(20 91) scale(1.17)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 7a2 2 0 0 1 2 -2h14a2 2 0 0 1 2 2v10a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-10" /><path d="M3 7l9 6l9 -6" /></g><text x="60" y="106" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">Motivo</text><text x="60" y="128" font-size="15" text-anchor="start" fill="#e6edf3">49 leitores avisados três horas</text><text x="60" y="149" font-size="15" text-anchor="start" fill="#e6edf3">antes do prazo.</text><rect class="move" x="8" y="79" width="384" height="82" rx="9" fill="none" stroke="#fb8b8b" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6.4s" repeatCount="indefinite" keyTimes="0;0.25;0.375;0.5;1" values="0;0;1;0;0"/></rect><rect x="8" y="171" width="384" height="82" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(20 183) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 18a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M5 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M15 6a2 2 0 1 0 4 0a2 2 0 1 0 -4 0" /><path d="M7 8l0 8" /><path d="M9 18h6a2 2 0 0 0 2 -2v-5" /><path d="M14 14l3 -3l3 3" /></g><text x="60" y="198" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">Exceção</text><text x="60" y="220" font-size="15" text-anchor="start" fill="#e6edf3">Data sem hora. Aparelho antigo, com</text><text x="60" y="241" font-size="15" text-anchor="start" fill="#e6edf3">nota ao lado e dia para acabar.</text><rect class="move" x="8" y="171" width="384" height="82" rx="9" fill="none" stroke="#facc15" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6.4s" repeatCount="indefinite" keyTimes="0;0.5;0.625;0.75;1" values="0;0;1;0;0"/></rect><rect x="8" y="263" width="384" height="61" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(20 275) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11.46 20.846a12 12 0 0 1 -7.96 -14.846a12 12 0 0 0 8.5 -3a12 12 0 0 0 8.5 3a12 12 0 0 1 -.09 7.06" /><path d="M15 19l2 2l4 -4" /></g><text x="60" y="290" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">Verificação</text><text x="60" y="312" font-size="15" text-anchor="start" fill="#e6edf3">A máquina barra e diz o que fazer.</text><rect class="move" x="8" y="263" width="384" height="61" rx="9" fill="none" stroke="#34d399" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="6.4s" repeatCount="indefinite" keyTimes="0;0.75;0.875;1" values="0;0;1;0"/></rect></svg>
```

O documento das 41 tinha a primeira linha de cada uma e mais nada. "Use sempre hora com fuso." Quem lesse não saberia dos 37 leitores. Não saberia se vale para data de nascimento, que não tem hora. E ninguém ficaria sabendo se a regra fosse quebrada.

A distinção entre obrigação e conselho é antiga na engenharia da internet. Desde 1997, um documento curto fixa o sentido das palavras "tem de", "deveria" e "pode" nas especificações. *Deveria* ganhou uma definição precisa: pode haver motivo válido para não fazer, mas a pessoa precisa entender e pesar as consequências antes. O mesmo texto pede que as palavras fortes sejam usadas com cuidado e parcimônia, só onde são necessárias para as partes se entenderem ou para limitar um dano [@bradner1997, seções 3 e 6]. Um padrão em que tudo é obrigatório gasta essa força no espaço depois da vírgula.

## Vizinhas que não são a mesma coisa
Quatro papéis se confundem com o padrão do time, e a confusão enche o documento.

- **Guia.** Explica um jeito bom de trabalhar. Não obriga. "O mercado faz assim" mora aqui, com fonte e data.
- **Decisão.** Registra uma escolha entre opções, com o que se perdeu. O registro é assunto de [aula:adr].
- **Formato.** Espaço, aspas, ordem das importações. Um programa arruma sozinho, e ninguém precisa decorar.
- **Lei e contrato.** O time cumpre e não vota.

Separar boa prática de decisão da casa é **prática da autora**. Um conselho de fornecedor não obriga quem nunca concordou com ele. Se virou regra aqui, alguém escreve a decisão, com nome e dia.

O guia de estilo da linguagem Python traz a mesma ideia por outro caminho. A coerência dentro de um projeto pesa mais do que a coerência com o guia geral, e é preciso saber quando ser incoerente, porque às vezes a recomendação não se aplica [@pep8, introdução]. O documento que muita gente usa para encerrar discussões começa dando licença para sair dele.

**Em uma frase.** Regra é o que se verifica; o resto é guia, decisão, formato ou lei.

## O que é da tech lead, aqui
A tech lead responde por o time **ter** um padrão que funciona. Não responde por ser a autora dele.

São três trabalhos. Ela **convoca**: ninguém mais tem o hábito de parar o time por uma hora para falar de regra. Ela **corta**: toda conversa sobre padrão tende a crescer, e alguém precisa perguntar o que sai. E ela **se submete**: a regra vale para ela primeiro.

O terceiro é o que mais ensina. Em maio, numa sexta-feira, às 17h10, a verificação barrou uma mudança da própria Jandira. Faltava o fuso em uma linha. Otoniel tinha uma demonstração às 17h30 com a prefeitura de uma das cidades. Ela tinha permissão para passar por cima, com um clique que só ela via.

Não passou. Avisou Otoniel que atrasaria, consertou, esperou a verificação rodar outra vez. A demonstração começou às 17h50, com a prefeitura olhando o relógio. Otoniel ficou irritado, e com razão.

Na segunda, Teodoro comentou: "Eu vi no histórico que barrou você". Não disse mais nada. A partir daquela semana, parou de pedir a ela que liberasse as dele.

O preço foi de vinte minutos de um cliente e de um colega contrariado. Em uma emergência de verdade, com leitor na porta do ônibus, ela usaria a exceção escrita, com o nome dela. Uma demonstração não era isso.

**Em uma frase.** O padrão vale o que vale para quem poderia escapar dele.

# imagine
## A cozinha do restaurante tem seis regras na parede
Pense na cozinha de um restaurante de praia. Na parede há um cartaz curto: faca suja não volta para a bancada; frango cru tem tábua própria; panela quente se anuncia em voz alta. Cada linha lembra um corte, uma intoxicação, uma queimadura.

O jeito de picar cebola não está na parede. Quem chega aprende olhando, e a chefe corrige na hora.

A imagem acerta no tamanho e na origem: poucas linhas, cada uma paga por um acidente. Ela engana em um ponto. Na cozinha, todo mundo vê a faca suja. No código, a hora sem fuso fica quieta por três semanas e aparece no telefone de um leitor. Por isso o time de software precisa de uma quarta parte, a verificação, que a cozinha tem de graça.

# preveja
## Quantas regras cabem na cabeça de quem tem pressa?
Antes de ver os números, arrisque: das 41 regras, quantas o time cumpriu sem ser cobrado?

Jandira contou. Nas três semanas seguintes ao aviso, chegaram 26 mudanças. A página do padrão foi aberta por três pessoas. Dezessete mudanças quebravam ao menos uma regra. Uma delas, de Teodoro, recebeu dela 23 comentários em uma tarde.

Vinte e um eram sobre forma: nome, espaço, ordem. Dois eram sobre a hora sem fuso, a única coisa ali que podia machucar um leitor. Teodoro consertou dezenove, respondeu "ok" ao resto e juntou o código. Entre os que passaram batidos estavam os dois que importavam. Na segunda-feira, 12 de abril, saíram os 12 avisos falsos.

Jandira tinha escrito a regra, apontado a falta e perdido. O que matou o aviso certo foi a companhia dos outros vinte e um.

## Cada regra cobra aluguel, mesmo quando ninguém a lê
A intuição diz que regra a mais não faz mal: na pior hipótese, sobra. Quem mantém guias de estilo há muitos anos discorda. O livro de engenharia de software do Google lista, entre os princípios das suas regras, que cada uma precisa valer o próprio peso. Pedir que todas as pessoas aprendam e se adaptem a uma regra nova tem custo. Com regras demais, fica difícil lembrar as que importam, e quem chega aprende mais devagar. Por isso eles deixam de fora o que se espera que seja evidente [@schwartz2020].

É relato de uma empresa sobre si mesma, e não medição. Uma medição de outro tipo aponta na mesma direção. Cathal Boogerd e Leon Moonen compararam, em um programa industrial, onde um padrão de 72 regras era violado e onde os defeitos apareceram. **Nove** regras apontavam linhas com defeito melhor do que um sorteio. **Vinte e nove** não acertaram nenhuma. E, como todo conserto tem chance de introduzir erro, cobrar as regras inúteis pode deixar o programa pior [@boogerd2008, p. 14, 17]. Foi um projeto só, em C. A lição que viaja é a pergunta: esta regra, aqui, já pegou alguma coisa?

## O silêncio depois do anúncio parece acordo
Quando Jandira anunciou as 41, perguntou se havia dúvidas. Ninguém falou. Ela anotou: "time de acordo".

Quatro pessoas tinham um motivo diferente para calar. Cosme já tinha visto dois padrões nascerem e morrerem. Aurora achou que criticar soaria como despeito. Teodoro não leu. Lívia leu tudo e ficou com medo.

Há perguntas que não deixam o silêncio passar por sim. "Qual destas você **não** vai conseguir cumprir na semana que vem?" pede uma resposta com nome de regra. "Se você tivesse de tirar dez, quais seriam?" dá licença para criticar. "Alguma dúvida?" não faz nenhuma das duas coisas.

## "A revisão pega" é a previsão mais cara
A outra aposta comum é a de que a revisão humana faz o padrão valer. DongGyun Han e colegas olharam 16.442 revisões de quatro projetos abertos. As violações de estilo **se acumulavam** conforme o código crescia, apesar de tudo passar por revisão. Em 1.268 revisões em que alguma violação sumiu, eles leram caso a caso: só uma minoria tinha sumido porque alguém a apontou. E quando alguém apontava, a mediana de espera pelo comentário passava de 24 horas [@han2020, p. 1, 7].

Repare no que isso faz com a semana de uma pessoa. Quem escreveu espera um dia para ouvir que falta uma chave. A máquina diria em segundos, sem ironia e sem plateia.

::: debate Então a revisão não serve para o padrão?
Serve para a parte que pede julgamento. Han e colegas concluem que gente não é eficaz nem constante para impedir violações de forma [@han2020]. Isso não diz nada sobre a regra "o cálculo do prazo mora em um lugar só", que exige entender o que é um cálculo de prazo.

A divisão desta aula: o que uma máquina enxerga sem erro fica com a máquina; o que pede leitura fica com gente, em pouca quantidade. O que fazer com a revisão que sobra está em [aula:tlrevisao].
:::

**Em uma frase.** Uma regra a mais esconde a que importava.

# rodar
## Quarta-feira, 14 de abril: cada pessoa traz uma cicatriz
Dois dias depois do segundo aviso falso, Jandira fechou o documento das 41 e marcou uma hora com o time. Mandou uma mensagem curta: "Errei no tamanho. Tragam, cada um, **uma** coisa que já deu problema aqui e que vocês não querem ver de novo. Sem nome de culpado."

Ela abriu com a conta dela, e não com a dos outros: "Escrevi 41 regras. Gastei dois dos meus comentários no que importava e vinte e um no que não importava. Quero refazer com vocês."

As cicatrizes vieram. Teodoro trouxe a noite em que o ônibus 3 ficou dois dias sem enviar nada, porque um erro era engolido em silêncio. Aurora trouxe o prazo calculado de um jeito na tela e de outro no servidor. Benjamim, com vergonha, contou que não sabia desfazer uma mudança de tabela e tinha pedido ajuda por fora.

Cosme esperou todo mundo falar. "O fuso está no meu caderno desde 2023", disse. "Ninguém perguntou."

Houve silêncio. Jandira respondeu o que conseguiu: "Eu devia ter perguntado antes de escrever. Posso ver o caderno?".

E Lívia, já no fim: "Eu achei que era para decorar as 41. Parei de mandar mudança pequena, para não errar". Ela não tinha mandado nenhuma em duas semanas. Ninguém tinha notado.

Aquela frase custou mais a Jandira do que os 12 avisos. O padrão que devia dar segurança a quem começa tinha feito a pessoa mais nova sumir.

## Para onde foram as 41
Elas não foram para o lixo. Foram para quatro lugares, e cada um tem um custo diferente.

```svg alt="Barras: 22 regras viraram formato, 8 foram apagadas, 5 viraram guia e 6 ficaram" legenda="Para onde foram as 41 regras. Mais da metade era trabalho de máquina. Compare os comprimentos e leia a nota à direita."
<svg viewBox="0 0 400 274" font-family="system-ui"><rect width="400" height="274" fill="#0f1419"/><text x="8" y="25" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Formato</text><text x="392" y="25" font-size="15" text-anchor="end" fill="#b9c5d2">um programa arruma</text><rect x="8" y="34" width="254" height="24" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="270" y="52" font-size="16" text-anchor="start" fill="#6aaeff" font-weight="700">22</text><circle class="pulso" r="4" fill="#6aaeff"><animateMotion dur="2.6s" begin="-0.0s" repeatCount="indefinite" path="M12 46L254 46"/></circle><text x="8" y="91" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Apagadas</text><text x="392" y="91" font-size="15" text-anchor="end" fill="#b9c5d2">ninguém achou o motivo</text><rect x="8" y="100" width="92" height="24" rx="5" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="108" y="118" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">8</text><circle class="pulso" r="4" fill="#fb8b8b"><animateMotion dur="2.6s" begin="-0.4s" repeatCount="indefinite" path="M12 112L92 112"/></circle><text x="8" y="157" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Guia</text><text x="392" y="157" font-size="15" text-anchor="end" fill="#b9c5d2">conselho, sem obrigação</text><rect x="8" y="166" width="58" height="24" rx="5" fill="#2a2140" stroke="#c084fc" stroke-width="2"/><text x="74" y="184" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">5</text><circle class="pulso" r="4" fill="#c084fc"><animateMotion dur="2.6s" begin="-0.8s" repeatCount="indefinite" path="M12 178L58 178"/></circle><text x="8" y="223" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Regras</text><text x="392" y="223" font-size="15" text-anchor="end" fill="#b9c5d2">ficam na parede</text><rect x="8" y="232" width="69" height="24" rx="5" fill="#12302a" stroke="#34d399" stroke-width="2"/><text x="85" y="250" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">6</text><circle class="pulso" r="4" fill="#34d399"><animateMotion dur="2.6s" begin="-1.2000000000000002s" repeatCount="indefinite" path="M12 244L69 244"/></circle></svg>
```

**Vinte e duas** eram formato. Um programa passou a arrumar o texto ao salvar, e o assunto acabou. **Oito** foram apagadas: ninguém na sala soube dizer que problema evitavam. **Cinco** viraram guia, uma página que se lê quando se quer. **Seis** ficaram.

Aurora fez a pergunta que cortou mais: "Se alguém quebrar esta, quem liga reclamando?". Se a resposta fosse "ninguém", a regra saía da parede.

## As seis que ficaram
O cartaz da Maré Alta cabe em uma tela:

| Regra | Motivo | Exceção | Quem percebe |
|---|---|---|---|
| **R1** Hora é gravada com fuso | 49 avisos falsos em março e abril | data sem hora, como a de nascimento | máquina, barra |
| **R2** Erro nunca é engolido | o ônibus 3 ficou dois dias mudo | nenhuma na sincronia; na tela, só com mensagem | máquina, barra |
| **R3** Prazo se calcula em `dominio`, que não conhece tela nem banco | duas contas, dois prazos | nenhuma até hoje | máquina, barra |
| **R4** Mudança em regra de empréstimo traz um teste que falhava antes | conserto que desfez outro conserto | urgência em noite de parada: o teste vem em até 2 dias úteis | gente, na revisão |
| **R5** Nome e telefone de leitor não vão para o registro de execução | a lei e a confiança do leitor | nenhuma, e o time não muda esta sozinho | máquina, avisa |
| **R6** Tabela nova tem caminho de volta | Benjamim preso em uma sexta-feira | acrescentar coluna vazia | máquina, barra |

A tabela mostra o formato de **prática da autora**: poucas regras, cada uma com o motivo e a exceção escrita ao lado. Regra sem exceção escrita é quebrada em segredo. Com ela, a pessoa sabe quando está fora e o que precisa dizer. O sinal de alerta também é prático: com mais de duas exceções para a mesma regra, provavelmente a regra está errada.

## A conversa com Cosme, no dia seguinte
O caderno de Cosme era uma conta em aberto. Jandira o procurou sozinha, na quinta de manhã, com um café e uma pergunta só.

"Você sabia do fuso em 2023. O que teria feito você me contar?"

Ele demorou. "Em 2023 eu contei. Para quem estava no seu lugar. Ele disse que ia ver."

Ela não se defendeu nem defendeu o antecessor. "E o que mais está nesse caderno?"

Havia onze anotações. Sete eram sobre coisas que o sistema novo já tinha resolvido. Quatro ainda valiam. Uma delas virou a R2. Cosme aceitou que o caderno fosse copiado para o repositório, com uma condição: que as anotações ficassem com a data original. "Não quero que pareça que lembrei agora."

A pergunta "o que teria feito você me contar?" funciona porque trata o silêncio como defeito do caminho, e não da pessoa. "Por que você não falou?" pede uma desculpa. Espalhar o que mora em uma cabeça só é um trabalho maior, e está em [aula:tlsozinho].

## A regra R1 em código, para rodar
Uma regra que a máquina enxerga vira um programa pequeno. O de baixo lê um arquivo como árvore, e não como texto, e procura dois gestos: pedir a hora sem dizer o fuso e apanhar um erro para não fazer nada.

```python rodar
import ast

ARQUIVO = """
from datetime import datetime, timezone

def registrar(livro):
    return livro, datetime.now()

def enviar(lote):
    try:
        lote.mandar()
    except Exception:
        pass

def carimbo():
    return datetime.now(timezone.utc)
"""


def r1(no):
    return (
        isinstance(no, ast.Call)
        and ast.unparse(no.func) == "datetime.now"
        and not no.args
        and not no.keywords
    )


def r2(no):
    return isinstance(no, ast.ExceptHandler) and all(isinstance(x, ast.Pass) for x in no.body)


REGRAS = [
    ("R1", r1, "instante sem fuso; use timezone.utc"),
    ("R2", r2, "erro engolido; registre ou deixe subir"),
]


def conferir(texto):
    achados = []
    for no in ast.walk(ast.parse(texto)):
        for nome, teste, conselho in REGRAS:
            if teste(no):
                achados.append((no.lineno, nome, conselho))
    return sorted(achados)


for linha, nome, conselho in conferir(ARQUIVO):
    print(f"linha {linha}: {nome}, {conselho}")
```

Olhe a mensagem. Ela traz o lugar, o nome da regra e o que fazer. Quem lê às onze da noite não precisa abrir o cartaz.

O programa também erra, e vale saber onde. Se alguém escrever `from datetime import datetime as d` e chamar `d.now()`, ele não vê. Ele pega o descuido, e não a esperteza. Para um time de seis pessoas de boa-fé, isso resolve quase tudo.

## A R3 não precisa de programa seu
Para "o domínio não conhece tela nem banco" já existe ferramenta pronta. O Import Linter lê uma lista de camadas, de cima para baixo, e recusa a importação que sobe, inclusive a que passa por um módulo intermediário [@importlinter]. O trecho abaixo é só para leitura e não foi executado aqui:

```ini
[importlinter]
root_package = mare

[importlinter:contract:camadas]
name = R3 prazo mora no dominio
type = layers
layers =
    mare.tela
    mare.servicos
    mare.dominio
```

O nome do contrato é o nome da regra. Quando ele falha, a pessoa lê "R3" e sabe em que linha do cartaz está o motivo. O porquê de separar camadas é de [aula:camadas]; quando transformar arquitetura em teste, de [aula:fitness].

**Em uma frase.** A regra boa nasce de um estrago contado em voz alta e termina em uma mensagem que diz o que fazer.

# linhas
## A máquina barra, avisa ou se cala
Nem toda verificação merece a mesma força. São três, e a escolha depende de quanto a máquina erra e de quanto custa o erro que escapa.

```svg alt="Grade com as seis regras: R1, R2, R3 e R6 barram; R5 avisa; R4 é lida por gente" legenda="Quem percebe cada falta. Só uma das seis depende de alguém lembrar de olhar. Leia uma linha por vez."
<svg viewBox="0 0 400 370" font-family="system-ui"><rect width="400" height="370" fill="#0f1419"/><g transform="translate(186 8) scale(1)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 13a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v6a2 2 0 0 1 -2 2h-10a2 2 0 0 1 -2 -2v-6" /><path d="M11 16a1 1 0 1 0 2 0a1 1 0 0 0 -2 0" /><path d="M8 11v-4a4 4 0 1 1 8 0v4" /></g><text x="198" y="52" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">barra</text><g transform="translate(263 8) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="275" y="52" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">avisa</text><g transform="translate(340 8) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 12a2 2 0 1 0 4 0a2 2 0 0 0 -4 0" /><path d="M21 12c-2.4 4 -5.4 6 -9 6c-3.6 0 -6.6 -2 -9 -6c2.4 -4 5.4 -6 9 -6c3.6 0 6.6 2 9 6" /></g><text x="352" y="52" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">gente lê</text><text x="8" y="83" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">R1</text><text x="8" y="102" font-size="15" text-anchor="start" fill="#b9c5d2">hora com fuso</text><rect x="163" y="64" width="71" height="44" rx="7" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="198" y="92" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">sim</text><rect x="240" y="64" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="275" y="92" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect x="317" y="64" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="352" y="92" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect class="move" x="161" y="62" width="230" height="48" rx="8" fill="none" stroke="#ffffff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="9.0s" repeatCount="indefinite" keyTimes="0;0.083;0.167;1" values="0;1;0;0"/></rect><text x="8" y="133" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">R2</text><text x="8" y="152" font-size="15" text-anchor="start" fill="#b9c5d2">erro engolido</text><rect x="163" y="114" width="71" height="44" rx="7" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="198" y="142" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">sim</text><rect x="240" y="114" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="275" y="142" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect x="317" y="114" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="352" y="142" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect class="move" x="161" y="112" width="230" height="48" rx="8" fill="none" stroke="#ffffff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="9.0s" repeatCount="indefinite" keyTimes="0;0.167;0.25;0.333;1" values="0;0;1;0;0"/></rect><text x="8" y="183" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">R3</text><text x="8" y="202" font-size="15" text-anchor="start" fill="#b9c5d2">prazo no domínio</text><rect x="163" y="164" width="71" height="44" rx="7" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="198" y="192" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">sim</text><rect x="240" y="164" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="275" y="192" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect x="317" y="164" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="352" y="192" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect class="move" x="161" y="162" width="230" height="48" rx="8" fill="none" stroke="#ffffff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="9.0s" repeatCount="indefinite" keyTimes="0;0.333;0.417;0.5;1" values="0;0;1;0;0"/></rect><text x="8" y="233" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">R4</text><text x="8" y="252" font-size="15" text-anchor="start" fill="#b9c5d2">teste no conserto</text><rect x="163" y="214" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="198" y="242" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect x="240" y="214" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="275" y="242" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect x="317" y="214" width="71" height="44" rx="7" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="352" y="242" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">sim</text><rect class="move" x="161" y="212" width="230" height="48" rx="8" fill="none" stroke="#ffffff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="9.0s" repeatCount="indefinite" keyTimes="0;0.5;0.583;0.667;1" values="0;0;1;0;0"/></rect><text x="8" y="283" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">R5</text><text x="8" y="302" font-size="15" text-anchor="start" fill="#b9c5d2">dado no registro</text><rect x="163" y="264" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="198" y="292" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect x="240" y="264" width="71" height="44" rx="7" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="275" y="292" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">sim</text><rect x="317" y="264" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="352" y="292" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect class="move" x="161" y="262" width="230" height="48" rx="8" fill="none" stroke="#ffffff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="9.0s" repeatCount="indefinite" keyTimes="0;0.667;0.75;0.833;1" values="0;0;1;0;0"/></rect><text x="8" y="333" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">R6</text><text x="8" y="352" font-size="15" text-anchor="start" fill="#b9c5d2">tabela com volta</text><rect x="163" y="314" width="71" height="44" rx="7" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="198" y="342" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">sim</text><rect x="240" y="314" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="275" y="342" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect x="317" y="314" width="71" height="44" rx="7" fill="#1c2530" stroke="#b9c5d2" stroke-width="2"/><text x="352" y="342" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">·</text><rect class="move" x="161" y="312" width="230" height="48" rx="8" fill="none" stroke="#ffffff" stroke-width="3" opacity="0"><animate attributeName="opacity" dur="9.0s" repeatCount="indefinite" keyTimes="0;0.833;0.917;1" values="0;0;1;0"/></rect></svg>
```

**Barra.** A mudança não entra. Só serve quando a máquina praticamente nunca acusa um inocente. R1, R2, R3 e R6 estão aqui.

**Avisa.** A mudança entra, com um comentário automático ao lado da linha. Serve quando há engano possível. R5 mora aqui: a palavra "nome" aparece em nome de arquivo, nome de cidade, nome de ônibus.

**Gente lê.** R4 depende de alguém entender se aquele teste prova alguma coisa. Uma pessoa consegue cuidar de uma ou duas regras assim por revisão. De onze, não.

As equipes que fazem isso em grande escala chegaram a uma medida útil. Um aviso é **engano efetivo** quando a pessoa não fez nada de bom depois dele, mesmo que ele estivesse tecnicamente certo. No Google, uma verificação nova só entra na revisão se menos de 10% dos avisos forem enganos desse tipo [@sadowski2020]. Para o que interrompe a compilação, o teto é zero [@sadowski2018, p. 62]. Quem julga é quem recebe o aviso, e não quem escreveu a regra.

Jandira mediu a R5 durante três semanas, calada: 14 avisos, dos quais 6 levaram a um conserto. Engano efetivo de 8 em 14, ou 57%. Ligada assim, em um mês ninguém mais olharia. Ela trocou a lista de palavras por dois campos exatos, `leitor.nome` e `leitor.telefone`. Na medição seguinte, 5 avisos e 5 consertos. São números inventados e pequenos. O método é copiável: três semanas em silêncio, conte, e só então ligue.

## O passado não se conserta em um dia: a catraca
Na segunda-feira, 10 de maio, a primeira varredura achou 27 faltas antigas: 19 de R1 e 8 de R2. Havia dois caminhos ruins. Barrar tudo pararia o time até alguém limpar o código inteiro. Perdoar o antigo para sempre ensinaria que a regra é decorativa.

O terceiro caminho se chama **catraca**. A lista do que já estava errado é guardada em um arquivo. Falta nova é barrada. Falta antiga é tolerada. E a lista só pode **diminuir**: quando alguém conserta uma, a vaga dela desaparece.

```python rodar
from collections import Counter

BASE = {("sincronia.py", "R1"): 3, ("telas.py", "R1"): 2}


def catraca(base, achados):
    hoje = Counter(achados)
    novos = {c: n for c, n in hoje.items() if n > base.get(c, 0)}
    if novos:
        return "barra", novos, base
    menor = {c: hoje[c] for c in base if hoje[c]}
    return "passa", {}, menor


dia1 = [("sincronia.py", "R1")] * 3 + [("reserva.py", "R1")]
dia2 = [("sincronia.py", "R1")] * 1 + [("telas.py", "R1")] * 2
dia3 = [("sincronia.py", "R1")] * 2 + [("telas.py", "R1")] * 2

base = BASE
for nome, achados in [("dia 1", dia1), ("dia 2", dia2), ("dia 3", dia3)]:
    resposta, novos, base = catraca(base, achados)
    print(nome, resposta, novos, "| base:", sum(base.values()))
```

Leia o terceiro dia com calma. Há duas faltas em `sincronia.py`, menos do que as três do começo. Mesmo assim ele barra, porque no segundo dia só restava uma. Quem limpou não limpou à toa.

```svg alt="Colunas semanais: 27, 24, 24, 17, 11, 6, 2 e 0 faltas antigas" legenda="A lista só pode descer. A terceira coluna repete a segunda: semana parada é aceita; subida, não. O ponto branco desce os degraus."
<svg viewBox="0 0 400 248" font-family="system-ui"><rect width="400" height="248" fill="#0f1419"/><rect x="20" y="40" width="38" height="150" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="39" y="32" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">27</text><text x="39" y="212" font-size="15" text-anchor="middle" fill="#b9c5d2">10/5</text><rect x="66" y="57" width="38" height="133" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="85" y="49" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">24</text><text x="85" y="212" font-size="15" text-anchor="middle" fill="#b9c5d2">17/5</text><rect x="112" y="57" width="38" height="133" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="131" y="49" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">24</text><text x="131" y="212" font-size="15" text-anchor="middle" fill="#b9c5d2">24/5</text><rect x="158" y="96" width="38" height="94" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="177" y="88" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">17</text><text x="177" y="212" font-size="15" text-anchor="middle" fill="#b9c5d2">31/5</text><rect x="204" y="129" width="38" height="61" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="223" y="121" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">11</text><text x="223" y="212" font-size="15" text-anchor="middle" fill="#b9c5d2">7/6</text><rect x="250" y="157" width="38" height="33" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="269" y="149" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">6</text><text x="269" y="212" font-size="15" text-anchor="middle" fill="#b9c5d2">14/6</text><rect x="296" y="179" width="38" height="11" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="315" y="171" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">2</text><text x="315" y="212" font-size="15" text-anchor="middle" fill="#b9c5d2">21/6</text><rect x="342" y="190" width="38" height="2" rx="4" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="361" y="182" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">0</text><text x="361" y="212" font-size="15" text-anchor="middle" fill="#b9c5d2">28/6</text><path d="M12 191H392" stroke="#b9c5d2" stroke-width="2"/><text x="200" y="236" font-size="15" text-anchor="middle" fill="#b9c5d2">faltas antigas, por semana de 2027</text><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="7s" begin="-0s" repeatCount="indefinite" path="M20 40L58 40L66 57L104 57L112 57L150 57L158 96L196 96L204 129L242 129L250 157L288 157L296 179L334 179L342 190L380 190"/></circle></svg>
```

A lista levou sete semanas para chegar a zero. Repare na semana parada, de 24 para 24: foi a entrega de Otoniel, e ninguém mexeu nos arquivos velhos. A catraca aceita semana parada. Não aceita subida.

O preço existe. Quem abre um arquivo velho para mudar uma linha encontra faltas que não são suas. O combinado da Maré Alta: quem toca no arquivo conserta as faltas **da função em que mexeu**, e não as do arquivo inteiro. Sem esse limite, mudança pequena vira faxina, e todo mundo foge dos arquivos velhos.

## Quanto custa a R4, em horas
Uma regra que depende de gente tem preço por mês, e ele pode ser calculado. A R4 pede um teste em cada mudança de regra de empréstimo.

Foram **8** mudanças desse tipo em abril. Teodoro mediu o próprio relógio e disse que o teste custa cerca de 1 hora. Quem revisa gasta mais 10 minutos para entender se ele prova algo. A conta do mês: $8 \times (60 + 10) = 560$ minutos, ou pouco mais de 9 horas.

Do outro lado, o conserto que desfez outro conserto, em fevereiro, tomou dois dias de Aurora: 16 horas. Quantos desses a regra precisa evitar para se pagar? $560 / 960 \approx 0{,}58$ por mês, ou sete por ano.

Sete por ano é bastante. Escrita assim, a conta fica honesta e um pouco incômoda. Em um ano calmo, a R4 **não** se paga em horas de programação. Ela se paga se o leitor entrar na conta: um prazo errado manda mensagem a dezenas de pessoas.

Jandira levou os dois números à conversa quinzenal, sem escolher por eles. O time manteve a R4 e escreveu ao lado: "vale pelo leitor, e não pelas nossas horas". Quem sabe por que cumpre uma regra cara reclama menos dela, e reclama melhor.

## A exceção se escreve no lugar em que acontece
Uma pessoa que sai da regra deixa três coisas ao lado da linha: a regra, o motivo e o que faria a exceção acabar.

```python
# excecao R1: o leitor de cartao antigo so aceita hora local.
# acaba quando o onibus 9 trocar o leitor (previsto: 30/06/2027).
# aceita por: Aurora, 17/05/2027
hora = datetime.now()
```

"Por enquanto" não é motivo. É prazo sem data. O campo que mais falta é o do fim.

Existe pesquisa sobre o que as pessoas calam. Georgios Liargkovas e colegas classificaram à mão avisos silenciados em projetos Java. Alarme falso foi a menor parte, de 4% a 5%. Entre um quarto e um terço eram problemas reais, deixados para depois. O maior grupo, acima de 60%, era de avisos que não pediam ação naquele lugar, como em código de teste [@liargkovas2023, p. 7]. Para quem lidera, a leitura é dupla. Silenciar costuma ser razoável. E uma parte do que foi silenciado é dívida que ninguém anotou.

John Banja descreveu, em hospitais, as frases com que gente séria abandona uma regra: ela é boba e atrasa; eu não sabia dela; estou fazendo pelo bem do paciente; comigo não acontece; ninguém teve coragem de falar [@banja2010]. Nenhuma é má-fé. Todas aparecem em time de software com outra roupa. A exceção escrita dá a essas frases um lugar honesto para morar.

## Toda semana, a máquina lê as exceções em voz alta
Uma nota com data só serve se alguém voltar a ela. Ninguém volta por boa vontade. Um programa curto faz a ronda às segundas:

```python rodar
import re
from datetime import date

NOTAS = """
excecao R1: leitor de cartao antigo | acaba 2027-06-30 | Aurora
excecao R4: noite de parada | acaba 2027-05-21 | Teodoro
excecao R6: tabela de teste | por enquanto | Benjamim
"""

FORMA = re.compile(r"excecao (R\d): (.+?) \| acaba (\d{4}-\d\d-\d\d) \| (\w+)")


def revisar(notas, hoje):
    for linha in notas.strip().splitlines():
        achou = FORMA.fullmatch(linha)
        if not achou:
            print("sem fim ou sem nome ->", linha)
            continue
        regra, motivo, fim, pessoa = achou.groups()
        falta = (date.fromisoformat(fim) - hoje).days
        estado = "vencida" if falta < 0 else f"faltam {falta} dias"
        print(f"{regra}: {estado}; falar com {pessoa}")


revisar(NOTAS, date(2027, 6, 7))
```

O programa não fecha exceção nem cobra ninguém. Ele diz com quem falar. A conversa que segue tem duas saídas: renovar, com outra data e outro motivo, ou consertar. Renovar pela terceira vez é sinal de que a regra precisa mudar, e aí o assunto deixa de ser da pessoa e passa a ser do time.

A nota de Benjamim aparece porque diz "por enquanto". Jandira não corrigiu por ele. Mandou a linha e perguntou: "Que dia você apaga essa tabela?". Ele respondeu "sexta", e apagou na quinta.

## Quem pode mudar a regra
Um padrão que só a líder pode mudar é a opinião dela com moldura. Um padrão que qualquer um muda quando quer não é padrão.

```svg alt="Sequência: quem propõe leva um caso ao time, o time responde em cinco dias, decide na quinzenal e só chama Jandira se travar" legenda="O caminho de uma mudança de regra. A tech lead entra no quarto passo, e só quando o time não fecha. Siga o ponto branco."
<svg viewBox="0 0 400 364" font-family="system-ui"><rect width="400" height="364" fill="#0f1419"/><path d="M66 70V354" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 5"/><path d="M200 70V354" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 5"/><path d="M333 70V354" stroke="#475569" stroke-width="1.5" stroke-dasharray="4 5"/><rect x="10" y="8" width="112" height="60" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(54 13) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="66" y="60" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Quem propõe</text><rect x="144" y="8" width="112" height="60" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(188 13) scale(1)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="200" y="60" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Time</text><rect x="277" y="8" width="112" height="60" rx="9" fill="#332c12" stroke="#facc15" stroke-width="2"/><g transform="translate(321 13) scale(1)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 5a5 5 0 0 1 7 0a5 5 0 0 0 7 0v9a5 5 0 0 1 -7 0a5 5 0 0 0 -7 0v-9" /><path d="M5 21v-7" /></g><text x="333" y="60" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Jandira</text><rect x="7" y="89" width="252" height="21" fill="#0f1419"/><text x="133" y="105" font-size="15" text-anchor="middle" fill="#e6edf3">1. regra, troca e um caso real</text><path d="M69 116L188 116" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M197 116L186 110L186 122z" fill="#6aaeff"/><rect x="4" y="141" width="277" height="21" fill="#0f1419"/><text x="142" y="157" font-size="15" text-anchor="middle" fill="#e6edf3">2. cinco dias: e se quebrar aqui?</text><path d="M197 168L78 168" fill="none" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M69 168L80 174L80 162z" fill="#34d399"/><rect x="15" y="193" width="236" height="21" fill="#0f1419"/><text x="133" y="209" font-size="15" text-anchor="middle" fill="#e6edf3">3. ajusta e leva à quinzenal</text><path d="M69 220L188 220" fill="none" stroke="#6aaeff" stroke-width="2.5"/><path d="M197 220L186 214L186 226z" fill="#6aaeff"/><rect x="145" y="245" width="244" height="21" fill="#0f1419"/><text x="266" y="261" font-size="15" text-anchor="middle" fill="#e6edf3">4. só se travar em 20 minutos</text><path d="M203 272L321 272" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M330 272L319 266L319 278z" fill="#34d399"/><rect x="149" y="297" width="236" height="21" fill="#0f1419"/><text x="266" y="313" font-size="15" text-anchor="middle" fill="#e6edf3">5. decide e escreve o motivo</text><path d="M330 324L212 324" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><path d="M203 324L214 330L214 318z" fill="#facc15"/><circle class="pulso" r="5" fill="#ffffff"><animateMotion dur="7.5s" begin="-0s" repeatCount="indefinite" path="M66 80L66 116L200 116L200 168L66 168L66 220L200 220L200 272L333 272L333 324L200 324"/></circle></svg>
```

O combinado da Maré Alta tem cinco passos:

1. **Qualquer pessoa propõe**, inclusive quem está no estágio. Em três linhas: a regra de hoje, o que se faria no lugar, por quê, com um caso real.
2. A proposta fica **cinco dias úteis** aberta. Quem discorda escreve o caso em que a mudança machuca.
3. O time decide na conversa quinzenal, em até **20 minutos**. Acordo quer dizer "consigo cumprir", e não "prefiro".
4. Sem acordo, **Jandira decide** e escreve o motivo e o que a faria voltar atrás.
5. A R5 é diferente. Ela vem da lei. O time pode propor um jeito melhor de cumprir. Quem muda é Zuleica, com a pessoa que responde pela proteção de dados.

Elinor Ostrom estudou, durante décadas, grupos que cuidavam de água, pesca e floresta sem patrão nem mercado. Nos que duraram, a maior parte das pessoas afetadas pela regra podia ajudar a fazê-la e a mudá-la, as punições começavam pequenas e havia um lugar rápido e barato para resolver briga [@ostrom2009, p. 422]. Em um experimento que ela relata, moradores de vilas podiam conversar entre si ou recebiam uma regra pronta, com fiscalização rara. A regra de fora rendeu menos do que a conversa [@ostrom2009, p. 425-426].

Código não é floresta, e um time tem chefia. A ponte é inferência desta aula: **quem ajudou a escrever a regra tem mais motivo para segui-la quando ninguém olha**. O exemplo está na sala. A R6 existe porque Benjamim contou a sexta-feira dele. Foi a regra que ele mais defendeu.

O livro do Google acrescenta um filtro de porta de entrada: a proposta parte de um problema que existe no código, e não de um problema imaginado, e a decisão pesa ganhos e custos em vez de gosto [@schwartz2020]. Lá, um grupo pequeno de donos dá a palavra final. Na Maré Alta, com seis pessoas, a palavra final fica com o time e só sobe quando trava.

**Em uma frase.** Escolha a força pela taxa de engano, trate o passado com catraca e deixe escrito quem pode mudar o quê.

# quebre
## Cinco jeitos de um padrão morrer
**1. O padrão que é um retrato de quem escreveu.** As 41 regras descreviam como Jandira gostava de programar. Quando ela virou líder, o gosto virou norma, e ninguém contou a ela. O sinal: a palavra "prefiro" some das conversas e entra "o padrão manda".

**2. A regra dura no lugar errado.** Em junho, Aurora propôs "ninguém altera dado de produção à mão". Antes de proibir, vale perguntar **o que a regra protege e se outra coisa já protege**. Havia registro de tudo e cópia de hora em hora. A regra virou "de preferência, por programa revisado; à mão, com duas pessoas e uma nota". Proibição que atrapalha uma emergência é ignorada, e leva junto as que importavam. É **prática da autora**; não encontramos nesta busca um estudo que meça esse contágio em times de software.

**3. A regra que ninguém entende na hora em que ela acusa.** Vinte pessoas que programam contaram a Brittany Johnson e colegas por que não usavam ferramentas de análise. Todas as achavam úteis. Os alarmes falsos e o jeito como os avisos apareciam estavam entre as barreiras [@johnson2013]. Lemos só o resumo.

**4. A métrica do bem.** Alguém sugere um painel: faltas por pessoa. No dia seguinte, a exceção escrita desaparece, porque escrever é se entregar. Conte faltas por **regra**, nunca por gente.

**5. O padrão eterno.** A R3 pode deixar de fazer sentido quando o sistema mudar. Uma vez por semestre, cada regra responde a uma pergunta: o que ela pegou desde a última vez? Se não pegou nada, há duas leituras. Ou ninguém mais erra, e ela ensina quem chega. Ou ela olha para um perigo que acabou.

## A mensagem que acusa e a mensagem que ajuda
A mesma falta pode ser dita de vários jeitos, e o jeito decide se a pessoa conserta ou contorna.

| Mensagem | O que a pessoa faz | Por quê |
|---|---|---|
| "Violação da regra 17." | procura o documento, desiste | não diz onde nem como |
| "Hora incorreta. Leia o padrão." | desconfia da máquina | "incorreta" não aponta o defeito |
| "linha 5: R1, instante sem fuso; use timezone.utc" | conserta em um minuto | lugar, defeito e saída |
| "linha 5: R1... Se o aparelho só aceita hora local, escreva a exceção assim: ..." | conserta ou declara | mostra também a porta honesta |

A última é a melhor para quem chegou ontem. Ela ensina que sair da regra é permitido e tem forma. Lívia contou depois que foi essa mensagem, e não o encontro, que a fez voltar a mandar mudanças pequenas: "Se eu errar, ela me diz o que fazer e ninguém fica sabendo".

## O padrão copiado de uma empresa cem vezes maior
Teodoro trouxe o guia de estilo de uma empresa famosa: dezenas de páginas, bem escritas. "Por que não usar este? Já está pronto."

A pergunta é boa. Um guia público poupa trabalho no que é **formato**, e o time adotou o dele para isso, com o programa que arruma sozinho. O resto não viaja. Aquelas regras foram pagas pelos acidentes de outra gente, com milhares de pessoas no mesmo código. Uma proíbe um recurso da linguagem que a Maré Alta nem usa. Outra supõe uma equipe só para cuidar das ferramentas.

Use três perguntas antes de copiar uma regra de fora: *que acidente a criou?*, *ele pode acontecer aqui?*, *temos quem mantenha a verificação?* Duas respostas "não" mandam a regra para o guia.

## Muitos desvios da mesma regra: castigo ou aviso?
Em maio, três exceções à R4 em duas semanas. Teodoro assinou as três. A primeira leitura de Jandira foi "ele não gosta de teste".

Ela segurou a frase e abriu as três. Todas eram em noite de parada, com leitor na porta do ônibus. Todas eram dele porque ele estava de plantão nas três. E em todas o teste chegou depois, no segundo dia.

Um monte de desvios da mesma regra pode dizer duas coisas opostas. O padrão pode ser um **destino distante**, ao qual o time ainda não chegou. Ou a **regra está errada** para aquele lugar. O projeto público [ADR Hub](https://github.com/sophie-pyxis/adr_hub), da autora, sugere desconfiar primeiro da regra. Pergunte onde os desvios acontecem, e não quem os assina.

A saída foi mudar o texto: a exceção de noite de parada passou a ser automática, com um lembrete para o dia seguinte. O número de desvios caiu a zero porque o que era desvio virou caminho previsto.

::: debate Padrão alto atrapalha quem é rápido?
**Teodoro** acha que sim. Ele entrega em um dia o que outros entregam em três, e a R4 custa a ele uma hora por mudança. É verdade, e a hora existe.

**Aurora** lembra que o conserto de fevereiro que desfez outro conserto tomou dela dois dias. Também é verdade.

Os dois estão certos sobre contas diferentes: ele vê o próprio dia, ela vê o do time. Quem lidera põe as duas contas na mesma mesa. Se em três meses a R4 não evitar nada, Teodoro ganha a discussão, e isso deve ficar escrito.
:::

## Quando o time trabalha com máquinas que escrevem código
Metade das mudanças do time já nasce com ajuda de um assistente. Ele escreve depressa e copia o que encontra. Se encontra 19 horas sem fuso, produz a vigésima, com boa redação.

Três combinados ajudaram:

- **O cartaz entra na instrução do assistente, inteiro.** Seis regras cabem. Quarenta e uma competiriam com a tarefa.
- **A verificação não confia na instrução.** Dizer a regra ao assistente reduz a falta, e só a barra garante. A mesma máquina que barra gente barra a máquina.
- **O assistente não assina exceção.** Ele pode propor o texto. Uma pessoa põe o nome.

A pesquisa sobre isso está começando. Pham The Phong e Phan Duy Hung compararam decisões de arquitetura dadas a um revisor automático em texto corrido e em forma de lista estruturada de restrições. A forma estruturada foi um pouco melhor, 0,746 contra 0,675 em uma escala até 1, com muita variação, em cinco tarefas de um projeto só. Sem nenhum dos dois, o revisor não apontou restrição alguma [@phong2026, p. 301, 306]. Os próprios autores chamam de piloto. A inferência da aula: regra com motivo, exceção e verificação separados serve também à máquina. O acordo sobre quem lê e quem assina é de [aula:tlagentes].

## Quem perde com o padrão
Todo padrão tira liberdade de alguém. Cosme escrevia a sincronia de um jeito próprio, bom e antigo, e a R2 o obrigou a mexer em oito lugares que nunca tinham falhado. Lívia e Benjamim ganharam mais do que ele.

Jandira disse isso a ele, sem enfeite: "Você paga mais e recebe menos nesta. Quero que saiba que eu sei". E pediu que a linha do motivo da R1 citasse o caderno dele, com a data de 2023. O crédito não devolve as horas. Diz de quem era o conhecimento.

**Um degrau acima.** Quem é staff olha o cartaz de cinco times e procura as duas regras que aparecem em todos: essas valem uma ferramenta comum. Quem dirige costuma perguntar por que o padrão não impediu o erro. A pergunta mais útil é outra: a pessoa que sabia do fuso desde 2023 tinha onde dizer? Se o conhecimento morou quatro anos em um caderno, a falta não era de regra. A empresa premiava quem apaga incêndio e não perguntava a quem tinha visto a fumaça.

**Em uma frase.** Leia o desvio como informação sobre a regra antes de ler como defeito da pessoa.

# agora
## O roteiro da hora em que o time escreve o próprio padrão
Copie as palavras e troque o que for seu. O encontro cabe em 60 minutos.

| Minutos | O que acontece | O que se diz |
|---|---|---|
| 0 a 5 | Jandira conta o próprio erro | "Vim com regra demais. Hoje quem traz são vocês." |
| 5 a 20 | uma cicatriz por pessoa, da mais nova à mais antiga | "O que já deu errado aqui e você não quer ver de novo?" |
| 20 a 35 | cada cicatriz passa por três perguntas | "Quem liga reclamando? Uma máquina percebe? Quando seria certo não cumprir?" |
| 35 a 50 | escolha de até seis, em voz alta | "Você consegue cumprir na semana que vem? O que atrapalha?" |
| 50 a 60 | quem escreve cada verificação e o dia da revisão | "Quem mais perde com esta?" |

Começar pela pessoa mais nova não é gentileza. Depois que Cosme fala, Lívia não acrescenta nada.

**O que não dizer.** "É só seguir." "Isso todo mundo sabe." "Depois a gente vê a exceção." A primeira esconde o custo, a segunda cala quem não sabia, a terceira nunca chega.

## A ficha da regra, preenchida e em branco
A R1 inteira, como está no repositório da Maré Alta:

- **Regra.** Todo instante é gravado com fuso, em hora universal. A tela converte para a hora do lugar.
- **Motivo.** Em 15 de março e 12 de abril de 2027, 49 leitores receberam aviso de atraso três horas antes do prazo. Cosme tinha anotado o risco em 2023.
- **Exceção.** Data sem hora. Aparelho que só aceita hora local, com nota ao lado da linha e data de fim.
- **Verificação.** Programa `confere_regras`, em toda mudança. Barra. Mensagem: "instante sem fuso; use timezone.utc".
- **Quem muda.** O time, na conversa quinzenal.
- **Rever em** outubro de 2027, ou antes, se houver três exceções.

```texto
Regra [código]: [quem] [faz o quê]
Motivo: em [dia], [o que aconteceu] com [quantas pessoas]
Exceção: [situação]; quem sai escreve [o quê] em [onde]
Verificação: máquina barra | máquina avisa | gente lê
  Mensagem: "[o que está errado]; [o que fazer]"
Engano medido em silêncio: [avisos] avisos, [úteis] úteis
Quem muda: [time | pessoa | lei]
Rever em: [dia], ou com [número] exceções
```

## Três cadeiras, três trabalhos
**Jandira faz:** convoca, corta, escreve a verificação das duas primeiras, decide quando o time trava e diz o motivo. **Zuleica faz:** reserva dois dias do time para a limpeza inicial, cuida da R5 com quem responde pela lei e não deixa ninguém usar contagem de faltas em avaliação. **O time faz:** traz as cicatrizes, propõe mudança e assina as próprias exceções.

**O que uma não faz pela outra.** Zuleica não escreve regra técnica, nem quando pedem. Jandira não promete os dois dias antes de falar com Zuleica. E nenhuma das duas assina a exceção de outra pessoa sem ler.

## A semana seguinte, em minutos
- **Segunda, 20 minutos.** Conte as regras que seu time tem escritas e as que uma máquina verifica. Anote os dois números.
- **Terça, 15 minutos.** Pergunte a uma pessoa nova quais regras ela lembra, sem olhar. O que ela não lembra não governa nada.
- **Quarta, 60 minutos.** O encontro das cicatrizes.
- **Quinta, 90 minutos.** Escreva a verificação de **uma** regra e deixe rodar calada.
- **Sexta, 10 minutos.** Conte os avisos. Quantos levariam a um conserto? Marque o dia de ligar.

## A conversa com quem fura a mesma regra três vezes
Às vezes o desvio é da pessoa, e não da regra. Antes de concluir isso, Jandira precisa ter visto os três casos. Se ainda assim for o caso, a conversa é a sós, curta, e abre pelo fato:

"Nas mudanças de 3, 11 e 18 de maio, a hora entrou sem fuso e a verificação foi desligada na linha, sem nota. Quero entender o que aconteceu ali."

Silêncio. Deixe a pessoa responder. Três respostas são comuns, e cada uma pede um gesto:

- **"Eu não sabia como fazer do jeito certo."** Sente ao lado por quinze minutos. Volte à mensagem da verificação: ela explicava?
- **"Dava muito trabalho naquele arquivo."** Pode ser verdade. Olhem o arquivo juntas. Talvez falte uma função pronta, e a regra esteja cobrando de cada um o que o time devia ter feito uma vez.
- **"Acho a regra errada."** Ótimo, e o caminho é propor a mudança. "Até ela mudar, preciso que você cumpra ou escreva a exceção. Posso contar com isso a partir de hoje?"

A última pergunta pede um sim. Se a quarta vez vier depois dele, o assunto deixou de ser padrão técnico. É combinado quebrado, e a conversa passa a ser com Zuleica informada. O roteiro para esse caso está em [aula:feedbackdificil].

## Exercícios
::: exercicio Básico: onde mora cada uma
Para cada frase, diga se é regra, guia, formato ou lei, e quem percebe a falta. (a) "Variável tem nome em português." (b) "Prefira função curta." (c) "O recibo do leitor é guardado por cinco anos." (d) "Consulta ao acervo tem limite de tempo de dois segundos, porque em janeiro uma consulta travou a fila de um ônibus."
:::
::: solucao
(a) Formato ou guia: uma máquina não sabe português com segurança; gente lê, se o time achar que vale. (b) Guia: "curta" não se verifica, e ninguém liga reclamando. (c) Lei ou contrato: o time cumpre, e muda só o jeito de cumprir. (d) Regra: tem gesto, motivo e número, e a máquina percebe. Falta a exceção: relatório noturno, por exemplo.

Quem pôs (b) como regra provavelmente a escreveria com um número, "até 20 linhas". Pergunte que problema o número 20 já evitou.
:::

::: exercicio Intermediário: ligar ou não ligar
Durante três semanas, uma verificação nova deu 30 avisos. Vinte e quatro levaram a conserto. Três estavam errados. Três estavam certos, e ninguém fez nada. Qual é a taxa de engano efetivo? Você a deixaria barrar, avisar ou nem ligar?
:::
::: solucao
Engano efetivo conta os errados e os certos que ninguém aproveitou: 6 em 30, ou 20%. Para barrar, o teto usado no Google é zero; para avisar, 10% [@sadowski2018, p. 62; @sadowski2020]. Nenhum dos dois serve hoje. Leia os três avisos certos e ignorados: se a mensagem não dizia o que fazer, conserte a mensagem antes da regra. Depois meça de novo.

O teto de 10% é escolha de uma empresa. Um time de seis pode aceitar 20% por um mês, desde que diga até quando.
:::

::: exercicio Intermediário: a conta da R4 com outros números
Em outro time, são 20 mudanças por mês, o teste custa 30 minutos e a revisão, 5. Cada conserto que desfaz outro toma 24 horas. Quantos a regra precisa evitar por mês para empatar em horas? O que essa conta deixa de fora?
:::
::: solucao
Custo: $20 \times 35 = 700$ minutos por mês. Um conserto evitado vale $24 \times 60 = 1440$ minutos. Empate em $700 / 1440 \approx 0{,}49$ por mês, ou seja, seis por ano.

Ficam de fora o dano a quem usa, o aprendizado de quem escreve o teste, a confiança de mexer no código depois e o fato de que o tempo de teste diminui com a prática. Também fica de fora um custo: teste ruim precisa de manutenção. A conta serve para saber de que lado está o ônus da prova, e não para decidir sozinha.
:::

::: exercicio Para defender em voz alta: o padrão de quem perdeu o cargo
Aurora também queria ser tech lead. Na conversa quinzenal, ela propõe trocar a R4: teste só para cálculo de prazo e multa, e não para toda regra de empréstimo. Teodoro apoia na hora. Cosme olha para a mesa. Você é Jandira. Escreva, em até 200 palavras, o que diz e o que faz até a próxima conversa.
:::
::: solucao
Uma resposta forte trata a proposta como proposta. "Quais mudanças do último mês ficariam sem teste?" Leva a lista das 26 mudanças, separa as que caem fora de prazo e multa e olha se alguma quebrou. Pergunta a Cosme, a sós ou por escrito, o que ele vê, porque o silêncio dele já custou caro uma vez. Se a lista não mostrar estrago, a proposta de Aurora passa, com o nome dela.

Uma resposta fraca lê a cena como disputa de lugar e defende a R4 para não perder. Pode até haver disputa. Isso se trata em outra conversa, e a proposta pode estar certa do mesmo jeito.

**Correção, de 0 a 5.** Um ponto para cada: responde ao mérito com um caso real; diz que evidência a faria mudar; busca a opinião de quem calou, sem expô-lo; marca dia e forma da decisão; dá o crédito a quem propôs. Nota zero para quem atribui a Aurora uma intenção que ela não disse.
:::

# lembrar
## O que está firme e o que é costume
| Afirmação | De onde vem | Confiança |
|---|---|---|
| Revisão humana deixa passar violação de forma | 16.442 revisões de quatro projetos abertos [@han2020] | boa, para estilo em Java |
| Poucas regras de um padrão grande apontam defeito | um projeto industrial em C [@boogerd2008] | média, em um caso |
| Aviso com muito engano é ignorado | relato de uma empresa [@sadowski2018] e 20 entrevistas [@johnson2013] | média |
| Quem é afetado cumpre melhor a regra que ajudou a fazer | recursos comuns [@ostrom2009] | boa lá, inferência aqui |
| Seis regras, 20 minutos, cinco dias | prática e caso inventado | costume; mude |

Não encontramos nesta busca um estudo que acompanhe times antes e depois de cortar o próprio padrão. A pesquisa mais próxima ouviu quem usa verificadores em JavaScript: 15 entrevistas, mais de 9.500 arquivos de configuração e 337 respostas, com uma lista das regras que as pessoas mais ligam e desligam [@tomasdottir2020]. Lemos o resumo. No ensino brasileiro, Francisco Pereira estudou analisadores de estilo sobre programas de estudantes, em uma dissertação da Universidade Estadual de Feira de Santana [@pereira2025]. Também só o resumo. Nenhum dos dois diz quantas regras um time aguenta.

## Uma pergunta em aberto que cabe em um trimestre
**Cortar regras muda o cumprimento das que ficam?** *Método:* dois times parecidos; um passa de muitas regras para poucas, o outro só automatiza. *Dado:* faltas por regra, tempo até o primeiro comentário, mudanças pequenas enviadas por quem é mais novo. *Ameaça:* o time que corta também conversou, e a conversa pode ser o que funcionou. *O que mudaria esta aula:* se o cumprimento subisse igual com 41 regras automáticas, o problema de Jandira nunca foi o número, e sim quem fazia a cobrança.

## O que Jandira aprendeu
Em julho, Lívia propôs uma regra nova e a saída da R6, porque o banco novo já recusava tabela sem volta. Trouxe a ficha preenchida. Jandira leu, não mudou uma vírgula e pôs em votação.

Na saída, contou a Zuleica que tinha sido a melhor quinzena do trimestre. "E o que você fez?", perguntou a gerente. "Nada. Foi por isso."

**Em uma frase.** O padrão está vivo quando a pessoa que tinha medo dele propõe a próxima mudança.
