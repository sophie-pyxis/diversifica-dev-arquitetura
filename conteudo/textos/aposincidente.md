# ideia
## Um relato é uma escolha, e não uma cópia do que aconteceu
A biblioteca de Rute teve um incidente. Teve também uma reunião, com a tela aberta e uma confissão sobre janeiro. E terá um texto, que Osvaldo assina e leva ao conselho. São três coisas diferentes, e a terceira é a única que a maioria das pessoas vai conhecer.

Entre a reunião e o texto, alguém decidiu onde a história começa, quais fatos entram, que verbo descreve o que houve com a configuração e qual frase vem primeiro. Nenhuma dessas decisões está nos registros do sistema. Elas mudam o que o leitor conclui, e esta aula mostra quanto.

::: definicao Relato de incidente, nesta aula
Um texto para quem não estava lá, escrito depois que o serviço voltou, que afirma quatro coisas: o que as pessoas viveram, por quanto tempo, que condições permitiram, e o que vai mudar, com dono e data. Ele carrega três obrigações: ser **exato** no que afirma, **útil** para quem lê e **justo** com quem aparece nele.
:::

A definição é da aula. As três obrigações entram em conflito com frequência, e boa parte do que segue é sobre isso. O texto mais exato pode expor alguém. O mais protetor pode esconder a organização atrás de uma frase sem sujeito. O mais útil para quem repara o sistema costuma ser ilegível para quem ficou sem reservar o livro.

Conduzir a investigação é assunto de [aula:posmortem]. Decidir o que registrar como problema, de [aula:itil]. A força de cada ação corretiva e o hábito de fechar a volta, de [aula:retro]. Aqui, a pergunta é outra: **depois de entender, como contar?**

## Três modelos de documento, três ideias sobre para que ele serve
Paul Reed, em dissertação de mestrado na Universidade de Lund, perguntou a 307 pessoas da indústria de software como registravam seus incidentes e recolheu os modelos que usavam. Encontrou três tipos [@reed2018, p. 30, 54-57].

O **arquivo** guarda: resumo, linha do tempo, ações. Prova que a análise existiu. Reed nota que, em algumas organizações, esse registro é mínimo; e provar que houve análise não é o mesmo que provar que alguém aprendeu. O **condutor** faz perguntas: o próprio documento ajuda o grupo a pensar. A **placa** aponta: um resumo curto, com um gráfico que chama a atenção, e ligações para o resto.

Os itens mais comuns nesses documentos eram a lista de correções, citada por 90,5%, e a linha do tempo, por 85,3%. A descrição do impacto em clientes vinha bem atrás: 60,8% no texto da dissertação [@reed2018, p. 31] e 68,1% na tabela do apêndice dela. O próprio trabalho não explica a diferença. Em qualquer das duas contas, cerca de um terço ou mais das pessoas não citou o que o público sentiu entre o que costuma registrar. As respostas vieram sobretudo por redes sociais e por comunidades da área, e não representam a indústria inteira.

O modelo influencia o resultado. Quem preenche um arquivo procura datas. Quem responde a um condutor procura explicações. Se o seu formulário tem um campo chamado "causa", no singular, alguém vai achar uma.

## "A causa" é mais uma pergunta sobre nós do que sobre o sistema
Há um teste antigo para saber se algo foi causa: retire-o e veja se o resultado some. A filosofia e o direito o chamam de teste **contrafactual**. "Se não fosse por X, teria acontecido?" Aplique-o aos 55 minutos da biblioteca.

- Se Beto não tivesse apagado a configuração, não haveria parada. Passou no teste.
- Se a tela pedisse confirmação, provavelmente não haveria parada. Passou.
- Se houvesse alerta, não seriam 55 minutos. Passou.
- Se a volta fosse automática, não seriam 55 minutos. Passou.

::: teorema O teste contrafactual não escolhe entre condições necessárias
Suponha que um resultado $R$ só ocorra quando todas as condições $C_1, \dots, C_n$ estão presentes. Então cada uma delas, sozinha, passa no teste contrafactual, e o teste não distingue nenhuma das outras.
:::

::: demonstracao
O resultado equivale a $R = C_1 \wedge C_2 \wedge \dots \wedge C_n$, em que $\wedge$ quer dizer "e". Retire $C_i$ e mantenha as demais. A conjunção fica falsa, e $R$ não ocorre. Logo, $C_i$ passa. O argumento não usou nada de especial sobre $i$: vale para todas.
:::

O teorema é quase trivial, e a consequência incomoda. Quando um relato diz "a causa foi o erro de um funcionário", a frase pode ser verdadeira, e é uma escolha entre várias verdades. O que decidiu a escolha não foi a lógica.

Christopher Hitchcock e Joshua Knobe explicam o que foi. Em um experimento que eles discutem, uma secretaria deixa canetas na mesa. Assistentes podem pegar; professores, não. Um dia, um professor e uma assistente pegam as duas últimas, e falta caneta para anotar um recado. As duas retiradas foram igualmente necessárias. As pessoas disseram que o professor causou o problema (média 5,2) e discordaram de que a assistente tivesse causado (2,8) [@hitchcock2009, p. 12-13 do manuscrito]. A leitura dos autores: chamamos de causa o fator que **quebrou uma norma**, porque é nele que parece mais adequado intervir.

O hábito é útil no dia a dia e traiçoeiro em um relato. Se a norma que todos têm na cabeça é "funcionário deve prestar atenção", Beto será a causa. Se a norma é "tela que apaga deve perguntar antes", a tela será a causa. O fato é o mesmo. **Mudar a pergunta de "quem?" para "o que permitiu?" é trocar a norma com que se lê o caso, e é honesto dizer que se fez isso.**

```svg alt="Quatro caixas necessárias, alguém apaga, a tela não pergunta, nenhum alerta e volta à mão, ligadas a 55 minutos parados. Um tracejado amarelo na primeira marca a norma da pessoa atenta; um verde na segunda, a da tela segura" legenda="As quatro setas têm a mesma força lógica. O tracejado é a lente, e a lente é a norma de quem lê. Trocar a lente troca o que se chama de causa, sem mudar nenhum fato."
<svg viewBox="0 0 400 316" font-family="system-ui"><rect width="400" height="316" fill="#0f1419"/><rect x="14" y="52" width="150" height="40" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="89" y="77" font-size="15" text-anchor="middle" fill="#e6edf3">alguém apaga</text><rect x="14" y="112" width="150" height="40" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="89" y="137" font-size="15" text-anchor="middle" fill="#e6edf3">tela não pergunta</text><rect x="14" y="172" width="150" height="40" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="89" y="197" font-size="15" text-anchor="middle" fill="#e6edf3">nenhum alerta</text><rect x="14" y="232" width="150" height="40" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="89" y="257" font-size="15" text-anchor="middle" fill="#e6edf3">volta à mão</text><rect x="290" y="132" width="98" height="60" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="339" y="158" font-size="16" font-weight="700" text-anchor="middle" fill="#e6edf3">55 min</text><text x="339" y="178" font-size="15" text-anchor="middle" fill="#b9c5d2">parados</text><path d="M164 72L284 146M164 132L284 158M164 192L284 168M164 252L284 180" stroke="#94a3b8" stroke-width="2.5" fill="none"/><path d="M290 150l-13 -2l6 -10zM290 159l-12 4l1 -11zM290 167l-12 6l-1 -11zM290 176l-6 11l-7 -10z" fill="#94a3b8"/><rect x="6" y="44" width="166" height="56" rx="14" fill="none" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><rect x="6" y="104" width="166" height="56" rx="14" fill="none" stroke="#34d399" stroke-width="3" stroke-dasharray="3 5"/><path d="M14 294H44" stroke="#facc15" stroke-width="3" stroke-dasharray="8 5"/><text x="52" y="299" font-size="15" fill="#facc15">norma: pessoa atenta</text><path d="M214 294H244" stroke="#34d399" stroke-width="3" stroke-dasharray="3 5"/><text x="252" y="299" font-size="15" fill="#34d399">norma: tela segura</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3.2s" repeatCount="indefinite" path="M164 72L284 146"/></circle><text x="14" y="26" font-size="15" fill="#a9b7c6">todas necessárias, nenhuma sozinha</text></svg>
```

## Pôr a culpa em alguém também é uma estratégia
Hitchcock e Knobe explicam por que o leitor sincero escolhe uma causa. A ciência política explica por que o autor interessado escolhe outra. Kent Weaver argumentou, em 1986, que quem governa se move mais pelo desejo de **evitar culpa** do que pelo de receber crédito, porque as pessoas sentem mais as perdas do que os ganhos. Daí saem estratégias que ele cataloga: tirar o assunto da pauta, passar o problema adiante, achar um bode expiatório [@weaver1986, resumo].

Weaver falava de políticos. Troque a palavra e leia o rascunho da biblioteca. "Beto terá mais cuidado" é o bode expiatório. "O fornecedor foi notificado" passa adiante. "Falha pontual, já sanada" tira da pauta. As três frases fazem o mesmo serviço: deixam a decisão de 2024 fora do texto.

Isso muda o que se espera de uma boa intenção. Rute não precisa supor que Osvaldo seja covarde. Ele tem um conselho, um mandato e medo, como quase todo mundo que assina. **A defesa contra a fuga da culpa é um formato que faça a pergunta incômoda a todos, sempre, antes de haver um caso.** Um campo obrigatório com o texto "que decisão nossa, anterior ao dia, pesou aqui?" constrange menos do que Rute perguntando isso só a Osvaldo.

## Setenta e um laudos e um culpado quase sempre igual
O Brasil tem um estudo que mostra essa escolha feita em série. Rodolfo Vilela, Aparecida Iguti e Ildeberto Almeida leram 71 laudos oficiais de acidentes de trabalho graves e fatais, produzidos entre 1998 e 2000 pela polícia técnica na região de Piracicaba, no interior de São Paulo. Em 80,3% deles, a causa apurada foi "ato inseguro", do trabalhador ou de quem o orientava. Falta de segurança no local explicava 15,5% [@vilela2004, p. 575].

O detalhe mais forte está no texto dos laudos. Um deles lista a falta de proteção lateral, a prancha estreita, o apoio instável e o piso irregular de um andaime. Na linha seguinte, conclui que o acidente ocorreu por ato inseguro da vítima, com negligência e imprudência, "potencializado" pela falta de critérios de segurança [@vilela2004, p. 576-577]. As condições estavam escritas. A conclusão passou por cima delas.

Os autores chamam isso de modelo centrado na pessoa: o acidente como fato simples, de causa única, que se resolve com atenção. E apontam a quem ele serve, porque laudos assim alimentam processos em que o patrão se defende [@vilela2004, p. 577]. São laudos de uma região, de mais de vinte anos atrás. O mecanismo que eles expõem é atual em qualquer lugar onde quem escreve o relato depende de quem deveria mudar alguma coisa.

A biblioteca não teve feridos. A forma do erro é a mesma: ver a tela, o alerta e o manual, anotar os três, e terminar a frase com o nome de Beto.

## Os vizinhos
| Texto | Pergunta que responde | Para quem | Onde está no curso |
|---|---|---|---|
| Relato de incidente | O que houve e o que muda? | Quem não estava lá | Esta aula |
| Mensagem da primeira hora | O que sei agora, e quando volto? | Quem está esperando | [aula:primeirahora] |
| Análise interna | O que permitiu? | Quem vai consertar | [aula:posmortem] |
| Registro de problema | A causa acabou? | Quem opera o serviço | [aula:itil] |
| Aviso legal | O que a lei manda dizer? | Autoridade e titulares | [aula:lgpdregistro] |
| Pós-mortem de um dado | Quem usou o número errado? | Quem decidiu com ele | [aula:posmortemdado] |

# imagine
## A lâmpada explica muito, e ninguém no teatro pediu o relatório
**Onde acerta.** O gerente que pergunta por que o degrau estava escuro encontra algo que pode mudar. O que manda prestar atenção não encontra nada. A luz no dia seguinte é visível: qualquer pessoa confere se a ação foi feita. Um bom relato deixa ao leitor esse poder.

**Onde engana.** Um degrau escuro é uma condição só, e a lâmpada resolve. Na biblioteca há quatro condições, e o teste contrafactual aprova todas. O teatro também não precisa explicar a ninguém por que escolheu a lâmpada e não o corrimão.

**O que esconde.** A história não diz o que o gerente contou à pessoa que caiu. Trocar a lâmpada em silêncio melhora a escada e deixa alguém com o tornozelo inchado, achando que a culpa foi sua. Consertar é metade. A outra metade é dizer a quem se machucou o que estava errado e o que mudou.

# preveja
## O tamanho do dano muda o julgamento sobre a pessoa
Preveja: se a mesma configuração tivesse sido apagada às três da manhã, sem nenhum leitor afetado, Osvaldo teria perguntado "quem fez isso?". Provavelmente não. A ação de Beto seria idêntica.

William Lea e colegas testaram isso com incidentes hospitalares imaginários. As 212 pessoas do estudo leram três casos, cada um com o resultado da investigação pronto. O caso não mudava. Mudava o que acontecia com o paciente: nada, dano grave ou morte. Quanto pior o desfecho, maior a responsabilidade atribuída à equipe, em uma escala de 1 a 5: 2,99, 3,16 e 3,25 [@lea2025].

A diferença parece pequena até chegar às recomendações. A parcela que escolheu pelo menos uma medida **punitiva** foi assim:

| Quem avaliou | Paciente sem dano | Dano grave | Morte |
|---|---|---|---|
| Público (100 pessoas) | 25,0% | 27,0% | 34,0% |
| Profissionais de saúde (71) | 12,7% | 12,7% | 25,4% |
| Especialistas em segurança (41) | 14,6% | 12,2% | 24,4% |

Leia a última linha. Treinamento ajuda e não imuniza. Os grupos são pequenos, recrutados em rede social, e o cenário era de papel. A direção, porém, repete um resultado antigo. Jonathan Baron e John Hershey mostraram em 1988 que as pessoas julgam pior uma decisão quando ela termina mal, mesmo dizendo que o resultado não deveria contar [@baron1988]. O experimento original tinha 20 pessoas. Uma réplica registrada antes, com 692, encontrou o efeito, e bem maior: de 0,77 a 1,1 desvio-padrão [@aiyer2023].

Para quem escreve, a consequência é de ordem. Se o relato abre com o dano e em seguida narra o que a pessoa fez, o leitor julga a pessoa pelo dano. A aula recomenda abrir pelo impacto, porque é o que o público viveu. **Então, entre o impacto e a ação humana, ponha as condições.**

## O verbo distribui culpa, em inglês. Em português, ninguém sabe
Compare: "Beto apagou a configuração" e "a configuração foi apagada". Caitlin Fausey e Lera Boroditsky deram a pessoas descrições de acidentes com essa diferença. A versão com agente rendeu mais culpa e multas maiores, até quando o participante via o vídeo do que tinha acontecido [@fausey2010]. Lemos o resumo.

A lição costuma ser repetida em treinamentos como lei universal. Mirjana Tonković, Denis Vlašiček e Francesca Dumančić foram conferir. Com falantes de inglês, o resultado se repetiu. Com estudantes croatas, em croata, os resultados foram mistos: um efeito menor sobre a culpa, nenhum sobre o valor da multa [@tonkovic2022]. Também é o resumo que conhecemos.

O português tem recursos que o inglês não tem: "apagou-se", "apagaram", "sumiu a configuração". Não encontramos, nesta busca, a mesma experiência em português. Trate a regra do verbo como boa hipótese, e não como fato medido aqui. A razão mais forte para deixar Beto fora da frase não depende dela. O nome dele **não ajuda o leitor a fazer nada**.

## A forma do relato muda o que o leitor manda fazer
Derek Heraghty, Sidney Dekker e Andrew Rae foram além do verbo. Pegaram um acidente real em uma obra e escreveram três relatos. O primeiro era o original da empresa, linear, com foco no erro. O segundo examinava o sistema: ferramentas, ambiente, reunião da manhã. O terceiro trazia o depoimento de cada envolvido, mesmo quando se contradiziam. Noventa e três profissionais de construtoras leram um dos três, por sorteio, e propuseram três ações cada um [@heraghty2018, p. 3-4].

| Relato lido | Ações voltadas a pessoas ou culpa |
|---|---|
| Linear, tradicional | 27,6% |
| Do sistema | 8,0% |
| Várias vozes | 5,2% |

Quatro respostas pediram punição. As quatro vieram de quem leu o relato tradicional [@heraghty2018, p. 5-6].

::: limite O que esta experiência não separa
Os três relatos diferiam no estilo **e** nas informações, o que os autores reconhecem. Quem não leu sobre a reunião da manhã não podia propor mudá-la. E a conta estatística trata as três respostas de cada pessoa como independentes, o que elas não são; esta observação é da aula. O resultado sustenta "o relato muda a recomendação". Não sustenta "o tom, sozinho, muda a recomendação".
:::

A primeira ressalva é, no fundo, a melhor notícia. **O relato tradicional não mente. Ele deixa de fora, sem avisar, o que levaria o leitor a pensar em outra coisa.**

# rodar
## O mesmo dia, contado três vezes
Volte à biblioteca. Os três parágrafos abaixo usam os mesmos registros, e nenhum contém mentira. Leia cada um e anote a primeira ação que lhe vem à cabeça.

**Versão A.** "Na quinta-feira, um funcionário apagou por engano a configuração do sistema de reservas, que ficou fora do ar por 55 minutos. O funcionário foi orientado. Reforçamos a importância da atenção aos procedimentos."

**Versão B.** "Na quinta-feira, em razão de uma falha pontual de configuração, o sistema de reservas apresentou indisponibilidade temporária. O serviço foi restabelecido. Medidas corretivas estão sendo implementadas."

**Versão C.** "Na quinta-feira, os leitores ficaram 55 minutos sem reservar livros. Durante 38 deles, nós não sabíamos: quem nos avisou foi uma leitora, no balcão. A nossa tela permite apagar a configuração sem pedir confirmação, e ninguém recebia alerta quando as reservas paravam. O alerta entra no ar até 15 de março; a confirmação, até 20 de março. No dia 21, dizemos aqui se as duas funcionam."

A versão A faz pensar em treinamento. A versão B não faz pensar em nada, e foi escrita para isso. A versão C faz perguntar por que ainda não havia alerta, que é a pergunta certa e a mais desconfortável para quem assina.

Repare no que mudou de sujeito. Em A, age o funcionário. Em B, ninguém. Em C, age **nós**. A passagem de A para B protege Beto e protege também a biblioteca. A passagem de B para C protege Beto e expõe a biblioteca. Tirar a pessoa da frase é metade do trabalho. **A outra metade é pôr a organização no lugar dela.**

```svg alt="Três frases com o sujeito em destaque. Na versão A age um funcionário; na B, ninguém; na C, nós, a biblioteca. Ao lado, quem fica protegido em cada uma" legenda="Leia a coluna do meio, quem age. De A para B some a pessoa. De B para C aparece a organização. Só na C alguém pode ser cobrado pela mudança."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="34" y="30" font-size="15" text-anchor="middle" fill="#a9b7c6">versão</text><text x="146" y="30" font-size="15" text-anchor="middle" fill="#a9b7c6">quem age</text><text x="322" y="30" font-size="15" text-anchor="middle" fill="#a9b7c6">quem fica exposto</text><text x="34" y="78" font-size="20" font-weight="700" text-anchor="middle" fill="#e6edf3">A</text><rect x="70" y="48" width="152" height="48" rx="10" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="146" y="77" font-size="16" text-anchor="middle" fill="#e6edf3">um funcionário</text><text x="322" y="77" font-size="15" text-anchor="middle" fill="#e6edf3">a pessoa</text><text x="34" y="144" font-size="20" font-weight="700" text-anchor="middle" fill="#e6edf3">B</text><rect x="70" y="114" width="152" height="48" rx="10" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-dasharray="6 5"/><text x="146" y="143" font-size="16" text-anchor="middle" fill="#a9b7c6">ninguém</text><text x="322" y="143" font-size="15" text-anchor="middle" fill="#e6edf3">ninguém</text><text x="34" y="210" font-size="20" font-weight="700" text-anchor="middle" fill="#e6edf3">C</text><rect x="70" y="180" width="152" height="48" rx="10" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="146" y="209" font-size="16" text-anchor="middle" fill="#e6edf3">nós</text><text x="322" y="209" font-size="15" text-anchor="middle" fill="#e6edf3">a organização</text><path d="M226 72H246M226 138H246M226 204H246" stroke="#94a3b8" stroke-width="2.5"/><path d="M254 72l-10 -5v10zM254 138l-10 -5v10zM254 204l-10 -5v10z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M146 98V112M146 164V178"/></circle></svg>
```

| O que o leitor consegue fazer | A | B | C |
|---|---|---|---|
| Saber quanto durou | Sim | Não | Sim |
| Saber que houve demora em perceber | Não | Não | Sim |
| Conferir depois se mudou | Não | Não | Sim |
| Identificar quem apagou | Quase | Não | Não |

## As economias prometidas não se somam
O exercício da primeira passada comparou ações por minutos poupados: o alerta tirava 33, o botão tirava 7. Ali as contas se somavam, porque cada ação mexia em um trecho diferente do mesmo incidente. Relatos costumam prometer mais: menos incidentes **e** incidentes mais curtos. Aí a soma engana.

Suponha, com números inventados, que a configuração seja apagada 4 vezes por ano e que cada vez custe 55 minutos. São 220 minutos por ano. A confirmação na tela reduziria as ocorrências para 1 por ano. O alerta reduziria a duração para 22 minutos.

| Ação | Vezes por ano | Minutos cada | Total | Economia |
|---|---|---|---|---|
| Nenhuma | 4 | 55 | 220 | |
| Só a confirmação | 1 | 55 | 55 | 165 |
| Só o alerta | 4 | 22 | 88 | 132 |
| As duas | 1 | 22 | 22 | 198 |

Um relatório que apresente as duas ações, cada uma com a sua economia, promete 165 mais 132: **297 minutos poupados em um ano que perdeu 220**. Ninguém mentiu em nenhuma linha.

::: teorema Duas melhorias que se multiplicam poupam menos que a soma
Seja a perda $L = p \times d$, com frequência $p$ e duração $d$. Uma ação multiplica $p$ por $a$ e outra multiplica $d$ por $b$, com $0 \le a < 1$ e $0 \le b < 1$. A soma das economias isoladas supera a economia conjunta em exatamente $L(1-a)(1-b)$.
:::

::: demonstracao
As economias isoladas são $L(1-a)$ e $L(1-b)$. A conjunta é $L(1 - ab)$. A diferença é
$$ L\left[(1-a) + (1-b) - (1-ab)\right] = L\left[1 - a - b + ab\right] = L(1-a)(1-b) $$
Como $a < 1$ e $b < 1$, o valor é positivo.
:::

No exemplo, $a = 0{,}25$ e $b = 0{,}4$, e a sobra é $220 \times 0{,}75 \times 0{,}6 = 99$. De fato, $297 - 198 = 99$. Quem lê o relatório na diretoria vai somar. Escreva a linha "as duas juntas" antes que alguém o faça errado. Ela também mostra a segunda ação pelo que ela acrescenta: depois da confirmação, o alerta poupa 33 minutos por ano, e não 132. Pode continuar valendo, sobretudo porque protege contra falhas que a tela não evita. É outro argumento, e merece ser dito com outras palavras.

```svg alt="Quatro barras: nenhuma ação, 220 minutos; confirmação, 55; alerta, 88; as duas, 22. Abaixo, uma faixa de 297 de economia prometida ultrapassa a de 220 perdida" legenda="Compare as duas faixas de baixo. A economia somada passa do que havia para perder. É o sinal de que duas ações contaram os mesmos minutos."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="14" y="38" font-size="15" fill="#e6edf3">nenhuma</text><rect x="116" y="20" width="198" height="26" rx="4" fill="#fb8b8b"/><text x="322" y="39" font-size="15" fill="#e6edf3">220</text><text x="14" y="74" font-size="15" fill="#e6edf3">confirmação</text><rect x="116" y="56" width="50" height="26" rx="4" fill="#6aaeff"/><text x="174" y="75" font-size="15" fill="#e6edf3">55</text><text x="14" y="110" font-size="15" fill="#e6edf3">alerta</text><rect x="116" y="92" width="79" height="26" rx="4" fill="#6aaeff"/><text x="203" y="111" font-size="15" fill="#e6edf3">88</text><text x="14" y="146" font-size="15" fill="#e6edf3">as duas</text><rect x="116" y="128" width="20" height="26" rx="4" fill="#34d399"/><text x="144" y="147" font-size="15" fill="#e6edf3">22 minutos por ano</text><path d="M14 172H386" stroke="#475569" stroke-width="2"/><text x="14" y="198" font-size="15" fill="#a9b7c6">perdido no ano: 220</text><rect x="14" y="206" width="242" height="18" rx="4" fill="#fb8b8b"/><text x="14" y="248" font-size="15" fill="#facc15">prometido na soma: 297</text><rect x="14" y="256" width="182" height="18" rx="4" fill="#facc15"/><rect x="196" y="256" width="145" height="18" rx="4" fill="#3a3216" stroke="#facc15" stroke-width="2"/><text x="105" y="270" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">165</text><text x="268" y="270" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">132</text><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="3s" repeatCount="indefinite" path="M14 265H341"/></circle></svg>
```

## Por que alguém contaria o que ninguém descobriu?
Publicar um relato franco parece ir contra o próprio interesse. A economia tem um argumento para o contrário, e ele é elegante. Paul Milgrom o formulou em 1981 para vendedores que sabem a qualidade do que vendem [@milgrom1981]. Vamos trazê-lo para cá.

Imagine várias organizações que tiveram incidentes. Cada uma sabe quanto demorou para perceber o seu. O dado pode ser provado, e publicá-lo não custa nada. O público sabe que o dado existe e, diante do silêncio, supõe a média de quem se calou.

::: teorema O silêncio se desfaz de cima para baixo
Nessas condições, em equilíbrio, só fica calado quem tem o pior dado possível.
:::

::: demonstracao
Suponha que um grupo com dados diferentes fique calado. O público atribui a todos a média do grupo. Quem tem o melhor dado do grupo está acima da média e ganharia ao falar. Logo, isso não é equilíbrio: os calados têm todos o mesmo dado. Suponha que esse dado não seja o pior possível. Então quem tem o pior, e está falando, preferiria calar e ser confundido com eles. Também não é equilíbrio. Resta o pior.
:::

A conclusão é que o silêncio **já é** uma confissão, desde que o leitor pense até o fim. Por que, então, há tanto silêncio? Três suposições podem falhar, e cada uma tem um estudo ao lado.

**O público não sabe se você sabe.** Se existe a chance de a organização não ter o dado, o silêncio pode vir de ignorância, e a informação ruim se esconde ali. O caso é clássico na teoria e vem de um artigo de Ronald Dye, de 1985; Jeremy Bertomeu e colegas o retomam assim: não há como provar que não se tem uma informação [@bertomeu2026, p. 25]. É a situação da biblioteca antes da leitora no balcão. Uma organização sem alerta pode dizer com sinceridade que não sabe quanto durou.

O programa mostra o tamanho desse esconderijo. Cinco organizações demoraram 5, 15, 30, 60 e 120 minutos para perceber as suas falhas. Outras não têm o dado, e o leitor supõe para elas a média das cinco, 46 minutos. A cada rodada, quem está melhor do que a suposição do leitor fala. Os números são inventados.

```python rodar
def quem_cala(minutos, sem_dado):
    normal = sum(minutos) / len(minutos)
    calados = sorted(minutos)
    while True:
        soma = sum(calados) + sem_dado * normal
        suposto = soma / (len(calados) + sem_dado)
        ficam = [m for m in calados if m >= suposto]
        if ficam == calados:
            return calados, round(suposto, 1)
        calados = ficam


demora = [5, 15, 30, 60, 120]
for sem_dado in (0, 5, 20):
    calados, suposto = quem_cala(demora, sem_dado)
    print(f"{sem_dado:>2} sem o dado: calam {calados}, o leitor supõe {suposto}")
```

Quando todas têm o dado, só a de 120 minutos se cala, como diz o teorema. Com cinco organizações sem dado no meio, a de 60 também se cala: o silêncio a faz parecer uma casa de 58,6 minutos, um pouco melhor do que ela é. Com vinte, a de 120 passa por 50. **Cada organização que não mede protege as que mediram e não gostaram.** É um argumento para exigir a medida antes de exigir a publicação.

**O público não desconfia o suficiente.** Ginger Jin, Michael Luca e Daniel Martin puseram o jogo em laboratório. Quem tinha notícia boa contava; quem tinha notícia ruim calava, e quem recebia o silêncio desconfiava **menos** do que deveria, a não ser que fosse informado do resultado repetidas vezes [@jin2021, resumo]. Volker Benndorf encontrou algo parecido em outro laboratório: muita gente revelou, menos do que a teoria previa, e quem revelava chegava a receber ofertas menos disputadas do que quem escondia [@benndorf2018, resumo, p. 16]. Calar funciona, por um tempo, com público novo.

**Falar tem custo.** Processo, multa, manchete. A teoria supôs custo zero.

Existe também um dado a favor de quem assume. Fiona Lee, Christopher Peterson e Larissa Tiedens analisaram as explicações que 14 empresas deram em seus relatórios anuais ao longo de 21 anos. As que atribuíam o ano ruim a causas internas e controláveis, isto é, a si mesmas, tinham ações mais valorizadas um ano depois [@lee2004, resumo]. A interpretação das autoras e do autor é que assumir faz a organização parecer no controle. É uma correlação em poucas empresas: talvez as mais bem dirigidas sejam também as mais francas.

A leitura prática é desta aula. A franqueza não se sustenta por ser sempre lucrativa. Ela fica mais fácil de defender quando o público volta, compara e aprende, como o conselho de uma biblioteca que ouve o mesmo diretor todo ano.

## O que os relatos públicos deixam de fora
Existe uma medida, quase acidental, do que as organizações contam. Jonathan Sillito e Esdras Kutomi queriam estudar respostas a incidentes em relatos publicados por empresas. Passaram os olhos por 584. A maioria tinha a causa e o conserto. A maioria **não** tinha como o problema foi percebido nem como foi investigado, e por isso não servia ao estudo. A explicação deles é seca: o objetivo do relato costuma ser tranquilizar o usuário de que acabou e não volta [@sillito2020, p. 2-3].

Olhe de novo para os 38 minutos. O trecho que dominou o incidente da biblioteca é justamente o que os relatos públicos costumam omitir.

Haryadi Gunawi e colegas fizeram outra leitura em massa: 597 paradas de 32 serviços de internet, entre 2009 e 2015, contadas por notícias e relatos públicos. A duração aparecia em 69% delas. A causa era desconhecida em 355, ou 59% [@gunawi2016, p. 2, 6]. Eles também avisam que serviços mais populares e mais transparentes aparecem com **mais** paradas, porque contam mais, e que comparar empresas por esses números seria injusto [@gunawi2016, p. 3-4].

A última frase tem uma consequência para quem decide. Se o conselho premiar o setor com menos relatos, receberá menos relatos.

::: experimento Meça os seus últimos dez relatos
(1) Separe os dez mais recentes. (2) Para cada um, marque sim ou não: diz a duração sentida pelo público? diz quanto demorou para perceber? diz quem percebeu? tem ação com dono e data? alguém voltou depois para dizer se foi feita? (3) Peça a uma pessoa de fora que faça o mesmo sem ver as suas marcas. (4) Compare as discordâncias. (5) Some as colunas. A coluna com menos "sim" mostra o que a sua organização prefere não contar. Não use a contagem para avaliar quem escreveu.
:::

# linhas
## A gramática da responsabilidade
A folha de Rute dizia, no minuto 47, "uma configuração foi apagada". A frase protege Beto. Se todas as frases do relato forem assim, ela passa a proteger outra coisa. Uma boa revisão olha para o sujeito de cada verbo e aplica uma regra diferente a cada tipo de frase.

| Tipo de frase | Quem deve ser o sujeito | Exemplo |
|---|---|---|
| O que o público viveu | O público | "Os leitores ficaram 55 minutos sem reservar" |
| O ato na ponta | O sistema, ou o papel, se for necessário | "A tela permitiu apagar a configuração com um clique" |
| A condição que já existia | A organização | "Nós não tínhamos alerta para reservas" |
| A decisão anterior | A organização, com o motivo da época | "Em 2024 decidimos adiar o alerta para trocar o catálogo" |
| A mudança | Uma pessoa, com data | "Rute cria o alerta até 15 de março" |

A quarta linha é a mais rara. Quase toda condição foi, um dia, uma escolha razoável de alguém com poder. Contá-la é o teste de um relato que não procura culpado: se ele só evita nomear quem está embaixo, não é isento, é hierárquico.

Duas palavras merecem busca automática no rascunho. **"Deveria"**: descreve um mundo que não existiu e quase sempre acusa. Troque por "o que estava na tela era". **"Humano"**, em "erro humano": encerra a investigação no ponto em que ela ficaria interessante. Toda tela, regra e escala também foi feita por gente.

## Um relato de verdade, lido devagar
Em outubro de 2023, um ataque cibernético tirou do ar a maior parte dos sistemas da Biblioteca Britânica. Em março de 2024, ela publicou 18 páginas sobre o que aconteceu, com o propósito declarado de ajudar outras instituições a aprender [@bl2024, p. 1]. Vale ler como quem estuda um método. O que segue separa o que o texto faz e o que ele custa.

**Diz o que não sabe.** Sobre a entrada dos invasores, a investigação concluiu que não é possível ter certeza do ponto exato, porque os servidores foram destruídos e os rastros, apagados. O texto então aponta o que considera provável, um servidor de acesso remoto, e separa as duas coisas [@bl2024, p. 6]. Muitos relatos teriam promovido o provável a causa.

**Conta a decisão, com o motivo da época.** Aquele servidor não exigia a segunda verificação de identidade. O relato diz por quê: em 2020, por praticidade, custo e efeito sobre outros programas, decidiu-se deixar essa parte de fora até a renovação da infraestrutura. Diz também que o risco foi levantado na hora e que as consequências talvez tenham sido subestimadas [@bl2024, p. 6]. Nenhum nome. Nenhuma frase sem dono.

**Admite o que já se sabia.** O aumento de fornecedores com acesso à rede tinha sido anotado por um grupo interno no fim de 2022, e uma revisão estava prevista para 2024. O ataque chegou antes [@bl2024, p. 6].

**Marca o próprio viés.** A seção de lições avisa que, com o benefício do olhar para trás, há muito que gostariam de ter entendido ou priorizado de outro modo [@bl2024, p. 17].

**Conta o custo do silêncio.** O controle rígido da informação nas primeiras semanas, recomendado para não ajudar os invasores, frustrou pesquisadores e abalou a equipe. O texto registra isso [@bl2024, p. 3]. E registra um cuidado que se copia sem gastar nada: a equipe lia os comunicados externos **antes** do público [@bl2024, p. 12].

Agora a leitura desconfiada. A instituição escreve sobre si mesma. A lição 8 pede investimento regular, e a 9, prioridade para os sistemas antigos [@bl2024, p. 18]: são conclusões razoáveis e também convenientes para quem depende de verba. O texto se adianta a essa suspeita e diz que, até ali, não tinha pedido dinheiro extra ao governo [@bl2024, p. 9]. As 16 lições não têm dono nem data. E o texto não informa quanto custou aos pesquisadores que perderam meses. É um relato muito bom, e não é completo. Nenhum é.

## Duas edições, um só conjunto de fatos
A biblioteca de Rute precisa de um texto para o conselho e para os leitores, e de outro para quem mantém o sistema. Podem diferir no detalhe. Não podem diferir no fato.

| Item | Edição pública | Edição interna |
|---|---|---|
| Impacto e duração | Sim, na primeira frase | Sim |
| Minutos sem perceber | Sim | Sim, com o motivo |
| Condições | Em linguagem comum | Com telas, registros e versões |
| Incerteza | O que ainda não se sabe | O que se sabe, como se sabe |
| Quem apagou | Não | Papel, se ajudar a entender; nome, não |
| Falha de segurança aberta | "Há um ponto em correção" | Descrição, com acesso restrito |
| Ações | Dono por área, data e como conferir | Dono por nome, data e prova |
| Quase erro de janeiro | Só com o acordo de quem contou | Sim, sem nome |

Um teste simples separa edição de maquiagem: **se a versão interna vazar amanhã, alguém se sentirá enganado?** Se a pública omite um detalhe técnico, ninguém. Se ela diz "falha pontual" e a interna diz "terceira vez no semestre", todos.

## O texto que Osvaldo assina
Este é o relato da biblioteca, pronto. O caso é fictício.

::: exemplo Reservas paradas em 6 de março
**O que os leitores viveram.** Na quinta-feira, 6 de março, ninguém conseguiu reservar livros entre 10h02 e 10h57. Foram 55 minutos. Vinte e três pessoas tentaram, pelos registros. Quem desistiu de tentar não aparece nessa conta.

**Quando percebemos.** Às 10h40, porque uma leitora nos contou no balcão. Por 38 minutos, nós não sabíamos. Agradecemos a ela.

**O que permitiu.** A tela de administração apaga a configuração com um clique, sem perguntar. Não havia alerta para reservas. O manual de recuperação descrevia uma versão antiga. Em 2024, escolhemos renovar o catálogo antes de criar alertas; essa escolha pesou aqui.

**O que ainda não sabemos.** Se alguma reserva feita às 10h01 se perdeu. Se você reservou nesse horário, fale conosco; seu lugar na fila será mantido.

**O que muda.** Até 15 de março, um alerta avisa a equipe em até 5 minutos. Responde a área de sistemas. Até 20 de março, a tela pede confirmação. Responde a área de sistemas. Até 30 de março, o manual é refeito e testado por quem não o escreveu. Responde a coordenação.

**Quando voltamos a este assunto.** Em 21 de março e em 1º de abril, nesta página, dizendo o que foi feito e o que não foi.

Osvaldo, direção.
:::

Compare com as três obrigações. **Exato:** diz quantas pessoas, de onde veio o número e quem ele não conta. **Útil:** quem perdeu uma reserva sabe o que fazer. **Justo:** Beto não aparece, a decisão de 2024 aparece, e quem assina é quem a tomou.

A frase sobre 2024 foi a mais difícil de aprovar. Osvaldo pediu para tirar. Rute perguntou o que o conselho pensaria se descobrisse por outra pessoa. Ele deixou.

## A linha do tempo também tem margem de erro
"Às 10h40" parece um fato sem discussão. De onde veio? No relato da biblioteca há três relógios. O começo e o fim saíram dos registros do sistema. O minuto 38 saiu da lembrança de quem estava no balcão, arredondada. E o minuto 47, "a causa é encontrada", é um julgamento: foi quando alguém desconfiou, quando confirmou ou quando avisou os outros?

O cuidado custa uma coluna.

| Momento | Hora | De onde veio | Folga |
|---|---|---|---|
| As reservas param | 10h02 | Última reserva gravada | Pode ter sido um pouco depois |
| Alguém percebe | 10h40 | Lembrança do balcão | Uns cinco minutos |
| A causa é confirmada | 10h49 | Mensagem no grupo da equipe | Exata, para a mensagem |
| As reservas voltam | 10h57 | Primeira reserva gravada | Pode ter sido um pouco antes |

Com cinco minutos de folga, perceber levou de 33 a 43 minutos. O argumento resiste: nos dois extremos, é o maior trecho. Escreva a folga quando ela for maior do que a diferença que você quer mostrar. Se a dúvida fosse entre "achar a causa, 9" e "consertar, 8", a margem engoliria a conclusão, e o honesto seria dizer que os dois empataram.

## Quatro leituras do rascunho, cada uma com uma pergunta
Um rascunho relido quatro vezes do mesmo jeito é lido uma vez. Divida as leituras. A sequência é proposta desta aula.

1. **Quem foi prejudicado** lê a primeira frase. *Isto descreve o que me aconteceu?* Se não houver como perguntar a uma dessas pessoas, peça a quem as atende.
2. **Quem estava no teclado** lê tudo. *Há aqui algo errado, ou algo que só eu sei?* Foi assim que apareceu o quase erro de janeiro. Essa pessoa pode corrigir fatos e pedir que uma frase saia. Não precisa aprovar a conclusão.
3. **Alguém de outra área**, que não conhece o sistema, lê os nomes e os verbos. *Quem age em cada frase? Quem some?*
4. **Quem vai cobrar** lê as ações. *Como saberei, no dia 21, se isto foi feito?* Ação que não passa por essa pergunta volta para o rascunho.

O jurídico, quando houver, lê ao mesmo tempo que a segunda leitura, e não depois da quarta. Texto cortado no fim costuma perder a frase mais útil, porque já não há tempo de achar outra redação.

## A promessa precisa de um segundo encontro
No relato acima há uma linha que quase ninguém escreve: a data em que o texto será **continuado**. Ela custa pouco e muda a natureza da promessa. Mohammad Farhad Peerally e colegas, ao revisar o que se sabe da análise de causa raiz na saúde, citam estimativas de que entre 45% e 70% das ações recomendadas são de fato implantadas, com poucos incentivos para conferir [@peerally2017]. Do lado de fora, o leitor não tem como saber em qual metade está.

Um retorno curto resolve: três linhas, no mesmo endereço do relato original. "O alerta funciona desde o dia 14. A confirmação atrasou para 2 de abril, porque a primeira versão irritava quem usa a tela o dia todo. O manual está pronto." Um atraso contado com motivo aumenta a credibilidade do que está pronto. Esta última frase é juízo da aula.

## Pedir desculpas é um texto dentro do texto
Osvaldo não escreveu "pedimos desculpas". Deveria? Depende do que a desculpa faz. Peter Kim, Donald Ferrin e colegas acharam, em laboratório, que pedir desculpas recupera mais confiança quando a falha é de **competência**, e que, se a acusação é de desonestidade, negar funcionou melhor. Com uma condição que costuma ser esquecida: quando depois aparecia prova de culpa, quem tinha se desculpado saía melhor; quem tinha negado só saía melhor se a prova fosse de inocência [@kim2004, resumo]. Não é um manual para negar. É mais um motivo para não negar o que é verdade.

A biblioteca falhou por competência. A desculpa cabe. Que desculpa? Corey Adams e colegas ouviram 80 moradores do estado de Vitória, na Austrália, sobre a lei que obriga hospitais a contar eventos graves e a se desculpar. Quem passou pela experiência distinguia duas coisas. A desculpa sincera vinha com escuta, explicação clara e reconhecimento da responsabilidade da organização. A formal, lida de um roteiro, era ouvida como autoproteção e corroía ainda mais a confiança. Só 26% dos que tiveram reunião ficaram satisfeitos [@adams2026].

Uma desculpa que presta tem quatro partes, na leitura desta aula: o que fizemos, a quem isso atingiu, o que mudou e o que oferecemos. "Pedimos desculpas por eventuais transtornos" não tem nenhuma. "Eventuais" ainda sugere que talvez ninguém tenha sido atingido.

# quebre
## A frase que serve para qualquer caso
O Banco Central do Brasil publica um aviso quando dados ligados a chaves Pix são expostos por uma instituição participante. A existência do aviso é um avanço, e o texto invoca o princípio da transparência. Lemos três deles, sobre três instituições e datas diferentes [@bcb5; @bcb10; @bcb16].

Os três explicam a causa com as mesmas palavras: houve falhas pontuais em sistemas da instituição. Os três listam os dados obtidos e o que **não** foi obtido. Os três avisam que ninguém fará contato por telefone ou mensagem. O mais recente informa o período do acesso indevido; os outros dois, não.

Pelas quatro perguntas da aula, o resultado é desigual. O que as pessoas podem sofrer está bem dito, e o alerta contra golpes é útil: muda o que o leitor faz. Um dos avisos diz que as falhas já foram corrigidas; os outros dois, que a correção está em andamento. Nenhum diz o que foi corrigido. A condição que permitiu está vazia: com "falhas pontuais", quem lê os três não consegue saber se foi o mesmo defeito ou se foram três diferentes.

Há motivos defensáveis para isso. Detalhar a falha pode ensinar quem ataca, e um regulador que comunica em série precisa de texto padronizado. O problema é o que a repetição ensina. Um modelo de aviso com um campo "o que permitiu, em uma frase que não sirva para outro caso" custaria pouco. Não sabemos o que foi exigido das instituições por outros caminhos; o aviso não conta.

::: limite O que três avisos permitem dizer
Eles foram escolhidos por estarem abertos na busca, e não por sorteio. A página do Banco Central tem outros. A leitura é sobre o texto, e não sobre a apuração, que pode ter sido rigorosa.
:::

## O nome que entrou por gentileza
Em 31 de janeiro de 2017, um engenheiro da GitLab apagou, por engano, a base de dados de produção. A empresa fez uma coisa rara: abriu ao público o documento de trabalho e transmitiu a recuperação em vídeo, com cerca de 5 mil pessoas assistindo ao mesmo tempo. O relato final estima a perda de pelo menos 5 mil projetos, 5 mil comentários e 700 usuários, e conta que as cópias de segurança previstas falharam uma após a outra [@gitlab2017].

O documento aberto continha o nome do engenheiro. Ele mesmo o tinha escrito e não se importava. No relato, a empresa registra a decisão que tomou depois: em casos futuros, vai cobrir os nomes, porque outra pessoa pode não se sentir à vontade [@gitlab2017].

É um raciocínio que merece ser copiado inteiro. O consentimento de Beto não resolve a questão, por duas razões. A internet não esquece, e ele não sabe hoje quem vai procurar seu nome daqui a dez anos. E o próximo, mais novo na equipe, verá que a regra da casa é aparecer.

O relato do alerta falso do Havaí mostra o caminho oposto. A agência federal não publicou o nome de quem enviou a mensagem. Uma nota de rodapé, porém, reproduz do relatório estadual que colegas tinham preocupações com o desempenho daquela pessoa havia mais de dez anos [@fcc2018, p. 14]. O dado pode ser relevante, porque leva à pergunta "por que alguém assim estava sozinho naquela tela?". No texto, ele está ligado ao erro da pessoa, e não à escolha de quem a escalou. A mesma informação, com outro sujeito, seria uma condição da organização.

## Quem investiga também aparece no texto
A aviação civil é o exemplo que todos citam de relato sem culpa. Vale a pena ver o que acontece quando alguém lê dezenas desses relatos em seguida. Rafael Hespanhol, em dissertação de mestrado na Universidade de Brasília, classificou relatórios finais de acidentes da aviação geral brasileira entre 2005 e 2013, dos quais 71 tinham dados completos sobre a experiência do piloto. O objetivo dele era achar padrões com aprendizado de máquina. No caminho, anotou problemas de redação [@hespanhol2016, p. 61-64].

Ele encontrou um relatório em que o número de ocupantes do histórico não batia com o do quadro de danos. Encontrou a mesma categoria de pessoa, o paraquedista, contada como passageiro em um texto e como terceiro em outro. E encontrou algo mais delicado: dois casos em que o piloto vinha da mesma força que mantém o órgão investigador, e em que o texto, na opinião dele, tratava com brandura o que outros relatórios anotariam. Em um, a origem militar aparecia como sinal de experiência suficiente, sem as horas de voo.

É a leitura de um pesquisador, sobre poucos documentos, e o órgão não foi ouvido na dissertação. Ela aponta duas coisas que se conferem em qualquer casa. A primeira: **um número que não bate, mesmo sem importância, contamina todos os outros.** A segunda: o relato mostra de quem o autor é próximo, sobretudo quando ele não percebe. Hespanhol sugere que, nesses casos, alguém de fora assine. O mesmo vale para o diretor que tomou a decisão de 2024 e agora escreve sobre ela.

No meio das críticas ele registra uma boa prática. Um dos relatórios ouviu o dono, o piloto **e** quem abasteceu o avião, e disse que tinha feito isso. Quando a lista de pessoas ouvidas aparece, o leitor vê quem faltou.

## Doze páginas exatas, e ninguém dentro
Em 19 de julho de 2024, uma atualização de segurança da CrowdStrike derrubou computadores com Windows no mundo inteiro. Em 6 de agosto, a empresa publicou a análise técnica: 12 páginas. Como engenharia do relato, há muito o que admirar. A causa é descrita como **confluência** de três condições, e não como uma só: o código esperava 21 entradas e recebia 20, faltava uma verificação de limites, e nenhum teste cobria aquele caso. Cada achado vem com a correção e a data em que entrou no ar [@crowdstrike2024, p. 2-3].

Faça agora a primeira das quatro perguntas: o que as pessoas viveram? O documento informa que 99% dos sensores estavam de volta em 29 de julho [@crowdstrike2024, p. 1]. Sensores. Procuramos nas 12 páginas e não encontramos menção a quem ficou sem voo, sem consulta ou sem caixa. O texto trata de uma parte técnica e remete a um relatório anterior, então a ausência não prova descaso. Ela mostra um risco de gênero: **quanto melhor a explicação da máquina, mais fácil esquecer de dizer quem estava do outro lado.**

O conserto é pequeno. Uma frase no início, com sujeito humano, e um número que fale de gente.

## Quanto durou? Depende de quem fecha a conta
Em 12 de junho de 2025, uma mudança automática em um sistema que confere cotas derrubou chamadas a dezenas de produtos do Google no mundo inteiro. O relato público tem qualidades raras. Começa pelo pedido de desculpas e diz que o defeito teria sido apanhado nos testes se a mudança tivesse a proteção habitual da casa. Tem uma seção inteira chamada "como nos comunicamos", e ela não é um elogio: o primeiro aviso saiu cerca de uma hora depois do início, porque a página de avisos tinha caído junto [@gcp2025].

Agora procure a duração. No mesmo endereço há três.

| Onde está escrito | Do início até | Duração |
|---|---|---|
| Relatório completo, região mais lenta | O sistema de cotas voltar | Até cerca de 2h40 |
| Relatório preliminar | "Fim do incidente", 13h49 | 3 horas |
| Atualização do mesmo dia | O último produto voltar, 18h18 | Cerca de 7h30 |

```svg alt="Uma linha de tempo das 10h49 às 18h18 com três barras: sistema de cotas, cerca de 2h40; incidente declarado, 3 horas; último produto de volta, cerca de 7h30" legenda="As três barras começam no mesmo ponto. Pergunte sempre qual delas o relato está citando quando diz quanto durou."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="16" y="32" font-size="15" fill="#e6edf3">o defeito, na região mais lenta</text><rect x="16" y="42" width="131" height="24" rx="4" fill="#34d399"/><text x="156" y="60" font-size="15" fill="#e6edf3">2h40</text><text x="16" y="98" font-size="15" fill="#e6edf3">o incidente declarado</text><rect x="16" y="108" width="147" height="24" rx="4" fill="#facc15"/><text x="172" y="126" font-size="15" fill="#e6edf3">3h</text><text x="16" y="164" font-size="15" fill="#e6edf3">o último produto a voltar</text><rect x="16" y="174" width="368" height="24" rx="4" fill="#fb8b8b"/><text x="200" y="192" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">7h30</text><text x="16" y="226" font-size="15" fill="#a9b7c6">10h49</text><text x="384" y="226" font-size="15" text-anchor="end" fill="#a9b7c6">18h18</text><circle class="pulso" r="5" fill="#e6edf3"><animateMotion dur="4s" repeatCount="indefinite" path="M16 205H384"/></circle></svg>
```

As três podem estar certas. Cada uma mede uma coisa: o defeito, o incidente declarado, a volta do último serviço. O leitor que cita só a primeira fala de um episódio com menos da metade da duração do que outro cliente viveu.

O relato da Amazon sobre a parada de 19 e 20 de outubro de 2025, na região da Virgínia, resolve isso de outro modo. Logo no primeiro parágrafo ele separa três períodos, cada um com início e fim. O serviço de banco de dados onde tudo começou teve erros por menos de três horas. O evento inteiro foi das 23h48 às 14h20 do dia seguinte, mais de quatorze [@aws2025]. Quem lê a causa primeiro pode sair com o número menor. Quem lê o começo sai com os dois.

Nenhum dos dois relatos diz quantos clientes foram atingidos. As mudanças prometidas são concretas e não trazem data de entrega nem quem responde. Pela régua desta aula, faltam duas das quatro respostas a textos escritos por equipes excelentes. **É mais provável que falte o que ninguém perguntou do que o que ninguém sabe.**

## O fim que só um lado declarou
A aula anterior contou a falha do controle aéreo britânico de agosto de 2023. O que interessa aqui é o depois. O painel independente ouviu a mesma queixa de quase todos: a comunicação formal terminou quando as restrições foram levantadas, enquanto companhias e aeroportos seguiram dias com aviões e tripulações no lugar errado. Nas semanas seguintes, as companhias esperavam uma conversa com a direção para entender a causa e o que mudaria. Até serem entrevistadas pelo painel, não tinha havido nenhuma [@caa2024, p. 20-21].

O serviço voltou para quem o opera. Não voltou para quem depende dele. Os 55 minutos da biblioteca acabam no minuto 55 para o sistema. Para quem precisava do livro na sexta-feira e perdeu a vez, acabam quando alguém resolver a vez dela. **Pergunte a quem sofreu quando o incidente terminou, e use essa hora no relato.**

## A segunda lente
Um hospital fez tudo o que se pede. Em uma cirurgia de catarata, foi implantada a lente errada; perceberam logo e corrigiram. A análise apontou que havia duas lentes na sala e que a dupla conferência falhou. Vieram um protocolo sobre a responsabilidade individual do cirurgião, treinamento, documentação e um cartaz. Um ano depois, no mesmo hospital, outro cirurgião implantou a lente errada em outra pessoa [@peerally2017].

O caso abre o artigo de Peerally e colegas sobre os problemas da análise de causa raiz. Eles começam pelo nome: "raiz", no singular, promete uma causa única e empurra o texto para uma narrativa em linha reta. Apontam também o que chamam de sequestro político: relatórios que param na **causa de conveniência mútua**, aquela que ninguém na mesa precisa contestar, e que deixa de fora o que estaria acima da alçada do grupo. O resultado, dizem, pode virar uma lápide: serve para lembrar que algo foi feito [@peerally2017].

A primeira passada propunha três ações. Submeta cada uma à lente. "Reforçar a atenção" é cartaz. "Pedir confirmação" muda a tela, e pode virar um segundo clique automático em duas semanas. "Criar alerta" não evita nada e encurta tudo. Diga no relato o que cada ação **não** resolve. É a frase que o leitor técnico procura primeiro, e a que protege você quando a segunda lente aparecer.

## Desculpar-se traz processo?
O jurídico costuma pedir para cortar a desculpa. Existe evidência dos dois lados, e ela é boa o bastante para uma conversa adulta.

**A favor da franqueza.** O sistema de saúde da Universidade de Michigan passou a contar os erros aos pacientes e a oferecer compensação. Allen Kachalia e colegas compararam antes e depois, entre 1995 e 2007. Os processos caíram de 2,13 para 0,75 por mês a cada 100 mil atendimentos, e o tempo para resolver encurtou. Eles mesmos avisam: o desenho não prova causa, e as reclamações já vinham caindo no estado [@kachalia2010, resumo].

**Contra a ideia de que "sinto muito" é suficiente.** Muitos estados americanos aprovaram leis para que a desculpa do médico não pudesse ser usada como prova. Benjamin McMichael, Lawrence Van Horn e Kip Viscusi examinaram dados de uma seguradora, com quase 75 mil observações de médicos por ano em uma especialidade. Para quem opera, a lei quase não mudou nada. Para quem não opera, a chance de processo **subiu** 1,2 ponto percentual, cerca de 46% sobre a média. A explicação proposta: o paciente às vezes só descobre o erro por causa da desculpa [@mcmichael2019, p. 342, 377].

Os dois resultados podem caber juntos, na leitura desta aula. Michigan mudou um **programa**: contar, investigar, pagar. As leis protegiam uma **frase**, e a maioria delas só a parte da solidariedade, sem a admissão da falha. O estudo reconhece que o seu resultado, à primeira vista, não combina com o dos programas, e sugere por quê: eles rodam em hospitais universitários, junto com outros esforços, e não isolam o efeito da desculpa [@mcmichael2019, p. 348]. Desculpa sem reparação informa a pessoa de que ela foi prejudicada e a deixa sozinha com isso.

No Brasil, Thiago Romano e colegas consultaram 995 profissionais de saúde. Diante de um caso imaginário, 77,9% concordaram plenamente que o ocorrido deve ser contado, tanto na morte quanto no caso sem dano permanente. E 92,7% concordaram, no todo ou em parte, que um processo era possível quando o desfecho era a morte [@romano2022]. As pessoas sabem o que é certo e têm medo, ao mesmo tempo. A amostra foi de conveniência, por formulário na internet.

Há um segundo receio, sobre as **ações**: publicar que a tela agora pede confirmação não confessa que antes era defeituosa? O direito americano respondeu com uma regra de prova: a melhoria feita depois não pode ser usada para demonstrar culpa. Uma das razões oficiais é social, não desencorajar ninguém de consertar. A outra vem de um juiz do século 19: o mundo ficar mais sábio com a idade não quer dizer que antes foi tolo [@fre407]. A regra vale lá, e tem exceções. Como a aviação brasileira trata o assunto está em [aula:itil]. Para a sua empresa, a resposta é de quem advoga por ela. A pergunta a levar é melhor do que "posso publicar?": **"que parte deste texto o senhor cortaria, e o que o leitor deixaria de poder fazer?"**.

## Sem culpa pode virar sem resposta
A palavra "blameless", sem culpa, pegou na indústria. Na empresa que Reed estudou por dentro, ela aparecia em toda entrevista. Ele registra, citando David Woods, uma confusão: muitas organizações que se dizem sem culpa são, na verdade, sem **sanção**, e mesmo isso é difícil de manter sempre [@reed2018, p. 79-80]. São ideias diferentes. Uma fala de como se explica; a outra, do que acontece depois.

Peerally e colegas vão ao ponto. A grande maioria dos erros vem de defeitos do sistema. Quando há transgressão evidente ou negligência, porém, é errado apagar a responsabilidade do quadro. E o "sem culpa" pregado no cartaz convive com processos disciplinares que todos conhecem [@peerally2017]. A incoerência ensina mais do que o cartaz.

E a alternativa, a cultura justa? Uma revisão de 2026 reuniu 36 intervenções na saúde, de treinamentos a políticas restaurativas. Encontrou relatos de melhora no clima e nos registros. Encontrou também dificuldade para identificar **qual** atividade produziu o quê [@brown2026]. É um campo com boas razões e medida fraca.

O que dizer no relato, então? A primeira passada já tem a frase certa: má-fé e violação de regra seguem outro caminho. Acrescente que esse caminho existe, que é separado e que não será contado ali. Prometer "ninguém será responsabilizado" é prometer o que quem escreve não controla.

## Há mais de uma pessoa ferida
Beto dormiu mal. A saúde tem um nome para quem erra e adoece com isso, segunda vítima. Uma metanálise com profissionais de terapia intensiva encontrou cinco estudos. Neles, 58% relatavam a experiência, com culpa e ansiedade frequentes, e cerca de 20% levaram mais de um ano para se recuperar ou não se recuperaram [@naya2023]. São questionários respondidos por quem quis, em um trabalho em que erro pode matar, e o cálculo conjunto usa dados de um país só, a Alemanha. Não transporte o número para um time de software. Transporte a pergunta: alguém falou com a pessoa antes de o texto sair?

O termo também é contestável. Chamar de vítima quem causou o dano pode soar mal a quem o sofreu. No estudo de Vitória, metade das pessoas que viveram um evento grave disse que a equipe **não** foi aberta com elas, e mais da metade não teve reunião nenhuma [@adams2026]. Um relato que cuida de Beto e esquece a leitora do balcão trocou de injustiça.

A ordem que esta aula sugere cabe em um bilhete. Primeiro, quem foi prejudicado recebe a notícia, e não a descobre na página. Depois, quem estava no teclado lê o rascunho e pode corrigir o que está errado. Só então o texto sai.

## O relato que ninguém relê
Suponha que tudo tenha sido bem escrito. O texto vai para uma pasta. E depois?

Dharun Anandayuvaraj e colegas entrevistaram dez pessoas que escrevem programas em um centro nacional de pesquisa espacial, e mais cinco em organizações parecidas, todas de lugares onde falhar custa muito. O aprendizado com falhas era informal e dependia da memória de cada um. Todas contaram ter enfrentado os mesmos tipos de problema mais de uma vez. Uma resumiu o mecanismo: a lição só serve se quem consertou ainda trabalha ali [@anandayuvaraj2026, p. 1, 7, 8]. São poucas entrevistas, escolhidas em um tipo de casa.

Jonathan Sillito e Matt Pope começam o seu estudo com uma cena que explica a outra metade. Depois de uma falha que atingiu milhões de pessoas, uma equipe escreveu no relatório a lição: configuração é código. Em um almoço, engenheiros da equipe discutiam o que a frase queria dizer, frustrados porque mudanças de configuração continuavam a causar incidentes. Problemas pontuais tinham sido consertados. Ninguém sabia dizer se a lição tinha sido aprendida [@sillito2024, p. 1].

A biblioteca também pode acabar com uma frase bonita. "Toda tela perigosa deve pedir confirmação" é uma lição. Quem a aplica à tela do acervo, que não falhou? O remédio é dar à lição o mesmo tratamento das ações: uma pessoa, uma data e um lugar em que ela será **encontrada por quem não sabe que ela existe**. O melhor lugar raramente é a pasta dos relatos. É a lista que a equipe abre quando vai construir a próxima tela.

## Quando não publicar um relato assim
- **O incidente segue aberto.** Use as mensagens de [aula:primeirahora]. Relato antes da hora vira desmentido.
- **Há investigação policial ou de autoridade.** O que e quando dizer é decisão conjunta. Publique que há investigação e a data em que volta ao assunto.
- **O texto exporia quem foi prejudicado.** Em grupo pequeno, "uma leitora de 80 anos" é um nome.
- **Foram três minutos, sem ninguém prejudicado.** Uma linha no histórico resolve. Relato demais também esconde.
- **A decisão de não mudar nada já foi tomada.** Então escreva isso: "conhecemos o risco e escolhemos conviver com ele até dezembro". É curto, honesto e tem dono.

# agora
## Exercícios, da frase à banca
::: exercicio 1. Quem age em cada frase?
Um posto de saúde fictício ficou uma manhã sem conseguir marcar consultas. Para cada frase do rascunho, diga quem age, quem some e o que você mudaria. (a) "A recepcionista esqueceu de renovar o certificado do sistema." (b) "O certificado expirou às 7h." (c) "Eventuais inconvenientes foram sanados." (d) "Em janeiro, decidimos adiar o aviso automático de vencimento." (e) "A equipe deveria ter percebido antes."
:::

::: solucao
(a) Age a recepcionista. Some quem deixou um prazo crítico na memória de uma pessoa. Troque por: "a renovação dependia de uma pessoa se lembrar da data". (b) Age o certificado. A frase é exata e serve para a linha do tempo, porque ali a pergunta é "quando". Só não pode ser a explicação inteira. (c) Ninguém age e ninguém sofre. "Eventuais" nega o que se sabe. Troque por quem ficou sem marcar, quantos e até que horas. (d) Age a organização, com data. É a frase mais valiosa do rascunho; falta o motivo da época. (e) "Deveria" acusa e não informa. Troque por o que estava na tela: "nenhum aviso apareceu entre 7h e 9h20".
:::

::: exercicio 2. Quando o teste contrafactual absolve todo mundo
Uma escola tem dois alarmes de incêndio independentes. Os dois estavam sem pilha. Houve fumaça, e nenhum tocou. Aplique o teste "se não fosse por X" a cada alarme, supondo que um só bastaria para avisar a todos. Depois explique o que isso ensina para um relato.
:::

::: solucao
Chame de $A$ e $B$ as falhas de cada alarme. O silêncio ocorre quando os dois falham: $S = A \wedge B$. Se o primeiro estivesse funcionando, haveria aviso: $A$ passa no teste. O mesmo vale para $B$. Até aqui, o teorema da aula.

Troque agora a pergunta. O dano, e não o silêncio: suponha que a porta de saída também estivesse trancada e que, sozinha, ela já causasse o atraso inteiro. O dano ocorre se houver silêncio **ou** porta trancada: $D = S \vee P$. Retire $P$: o dano continua, por causa de $S$. Retire $S$: o dano continua, por causa de $P$. Nenhum dos dois passa, e o teste diz que nada causou o dano.

O teste falha para mais quando há condições necessárias e falha para menos quando há condições suficientes em dobro. Em um relato, a frase perigosa é "mesmo com o alerta, o resultado teria sido o mesmo". Ela pode ser verdadeira para cada condição, uma de cada vez, e todas continuarão abertas. Pergunte pelo **conjunto**: o que aconteceria se as duas fossem fechadas?
:::

::: exercicio 3. A apresentação que promete mais do que existe
Um serviço para 6 vezes por ano, 40 minutos cada vez. Uma equipe propõe três ações: a primeira corta a frequência pela metade; a segunda corta a duração pela metade; a terceira reduz a duração em mais 20%, sobre o que restar. (a) Calcule a economia de cada uma, sozinha, e a soma. (b) Calcule a economia das três juntas. (c) Quanto a terceira acrescenta depois das outras duas? (d) Generalize.
:::

::: solucao
(a) A perda é $6 \times 40 = 240$ minutos. Sozinhas, elas poupam 120, 120 e 48. A soma é 288, mais do que os 240 que existem. (b) O que resta é $240 \times 0{,}5 \times 0{,}5 \times 0{,}8 = 48$. A economia é 192. (c) Antes da terceira, restavam 60; depois, 48. Ela acrescenta 12, e não 48.

(d) Se cada ação $i$ multiplica a perda por $m_i$, a economia conjunta é $L(1 - \prod_i m_i)$, e a soma das isoladas é $L\sum_i (1 - m_i)$. A primeira nunca passa da segunda, por indução: vale com uma ação; e, se vale para um conjunto com produto $M$, juntar mais uma com fator $m$ dá $1 - Mm = (1 - M) + M(1 - m) \le (1 - M) + (1 - m)$, porque $M \le 1$. A ordem importa para o quanto cada uma "acrescenta", e não para o total. Quem apresenta por último parece inútil. Mostre o total e o que acontece se cada uma for retirada.
:::

::: exercicio 4. Menos relatos, mais segurança?
Depois que os nomes passaram a constar dos relatos, uma empresa foi de 40 para 22 relatos por ano. O diretor comemora. Mostre dois mundos muito diferentes que produzem os mesmos números e diga que dado os separaria.
:::

::: solucao
O número de relatos é o de incidentes vezes a chance de cada um ser relatado: $R = I \times q$.

*Mundo bom:* 80 incidentes caem para 44, com a mesma chance de 50%. Dá 40 e 22. *Mundo ruim:* os 80 continuam, e a chance cai de 50% para 27,5%. Também dá 40 e 22. Os relatos, sozinhos, não distinguem os dois.

Separa quem tem uma medida que não depende da vontade de contar: reclamações de clientes, quedas registradas por máquina, chamados ao fornecedor. Se elas caíram na mesma proporção, o mundo bom ganha força. Outro sinal é a composição. Se sumiram os quase erros e ficaram os casos que o público viu, as pessoas pararam de contar o que podiam esconder. O artigo citado na primeira parte da aula parte da mesma preocupação: equipes diferem em quantos erros cometem **e** em quantos percebem [@edmondson1996, resumo].
:::

::: exercicio 5. Critique o estudo que sustenta a aula
No estudo dos três relatos, 27 de 98 ações propostas por leitores do relato tradicional visavam pessoas, contra 8 de 100 e 5 de 97 nos outros. Os autores fazem um teste estatístico com as 295 respostas. Aponte o problema, diga em que direção ele empurra a conclusão e proponha uma análise melhor.
:::

::: solucao
Cada pessoa deu cerca de três respostas, e as três se parecem: quem culpa em uma tende a culpar nas outras. O teste usado supõe 295 observações independentes, quando são 93 pessoas. Contar respostas parecidas como se fossem novas faz a incerteza parecer menor do que é.

A direção é conhecida, o tamanho não. Com três respostas por pessoa e semelhança $\rho$ entre elas, a variância cresce por um fator de $1 + (3-1)\rho$. Se $\rho = 0{,}5$, o fator é 2, e 295 respostas valem por cerca de 148. A diferença entre 28% e 8% ainda seria grande. A diferença entre 8% e 5%, que já era frágil, não sustenta nada.

Análise melhor: uma nota por pessoa (quantas das três visam gente) e comparação dos três grupos por essa nota, ou um modelo que trate a pessoa como fator. E, para saber se o que age é o tom ou a informação, um quarto relato: linear e culpador no tom, com todas as informações do segundo.
:::

::: exercicio 6. Reescreva
Uma empresa de ônibus fictícia publicou: "Na última sexta, devido a erro humano na carga de dados, passageiros podem ter sido cobrados em duplicidade. O colaborador foi orientado e o processo, reforçado. Os valores serão estornados em breve." Fatos: 1.840 pessoas cobradas duas vezes, entre 6h e 11h30; quem percebeu foi um passageiro, às 9h50; o arquivo do dia foi carregado duas vezes, e o sistema não reconhece arquivo repetido; todas as devoluções foram feitas no sábado. Escreva até 110 palavras.
:::

::: solucao
"Na sexta-feira, entre 6h e 11h30, **cobramos duas vezes a passagem de 1.840 pessoas**. O valor foi devolvido a todas no sábado, no mesmo cartão. Se você não recebeu, ligue para nós: resolvemos sem pedir comprovante.

Nós não percebemos. Um passageiro nos avisou às 9h50, e demoramos até as 11h30 para parar. O arquivo do dia entrou duas vezes, e o nosso sistema não reconhece arquivo repetido.

Até o dia 30, ele passa a recusar o segundo. Até o dia 15, um aviso toca quando houver cobrança em dobro. Responde a área de bilhetagem. No dia 1º, contamos aqui o que ficou pronto."

O "em breve" do original estava errado contra a própria empresa: a devolução já tinha sido feita. Repare também na 1h40 entre o aviso e o fim. O rascunho não a mencionava, e é a pergunta que um leitor atento fará. As datas das ações são inventadas aqui; na vida real, quem responde por elas precisa concordar antes.
:::

## Um caso de qualificação: o aviso de novembro
::: exercicio 7. Quatro pedidos sobre o mesmo parágrafo
Você escreve o relato de uma cooperativa de energia fictícia. Em 12 de fevereiro, um bairro ficou 6 horas sem luz depois de uma manobra errada em uma subestação. Fatos na mesa:

- A manobra foi feita por uma técnica com onze anos de casa. O diagrama na parede estava desatualizado desde outubro.
- Em 18 de novembro, ela escreveu à gerência: "o diagrama não bate com o campo; alguém vai errar". A resposta foi: "entra no orçamento do ano que vem".
- O registro da distribuidora diz 2.100 casas; a associação de moradores contou 2.600. Um morador que usa aparelho para respirar foi levado ao hospital e passa bem.
- O sindicato pede que o aviso de novembro seja citado, para proteger a técnica.
- O jurídico pede que ele **não** seja citado, porque há risco de processo.
- A gerente que respondeu em novembro pede para ser ouvida antes.
- A técnica diz: "pode pôr o meu nome. Eu avisei".

Escreva: (1) o parágrafo sobre o que permitiu; (2) o que você responde a cada um dos quatro; (3) como trata os dois números e o morador; (4) o que faria você mudar de decisão.
:::

::: solucao Uma resposta defensável, comentada
**(1) O parágrafo.** "O diagrama usado na manobra estava desatualizado desde outubro. A nossa equipe técnica avisou a gerência por escrito em 18 de novembro. Decidimos atualizar no orçamento do ano seguinte. Foi uma escolha nossa, e ela pesou aqui. O diagrama foi corrigido em 14 de fevereiro." Quem age é a cooperativa. O aviso aparece como ato da equipe, e a decisão como ato da casa.

**(2) As quatro respostas.** *Ao sindicato:* o aviso entra, porque explica o que permitiu. Ele protege a técnica melhor assim do que com o nome dela. *Ao jurídico:* a frase é verdadeira, está em um documento que outras pessoas têm, e o silêncio pode custar mais se aparecer depois. É uma pergunta, e não uma ordem: que redação reduz o risco sem apagar a decisão? Se a resposta for que a lei ou o processo impede, o relato sai dizendo que há um ponto que ainda não pode ser contado, e quando será. Quem decide isso é a direção, com aconselhamento profissional, e não quem redige. *À gerente:* sim, antes de publicar. Talvez ela tenha pedido a verba e ouvido um não mais acima. Nesse caso, a decisão sobe um andar, e o texto muda. *À técnica:* agradeça e não ponha. O consentimento de hoje não cobre a busca na internet daqui a dez anos, e o próximo a avisar pode não querer aparecer.

**(3) Os números e o morador.** "Entre 2.100 e 2.600 casas, conforme a contagem; estamos conferindo com a associação." Escolher o número menor em silêncio seria a primeira coisa que os moradores notariam. O morador só entra com a permissão dele, e mesmo assim sem o detalhe que o identifica: "uma pessoa precisou de atendimento e passa bem". Antes do texto, alguém o visita. A pergunta que ele levanta vira ação: quem depende de aparelho está em uma lista de prioridade?

**(4) O que mudaria a decisão.** Se o aviso de novembro tratasse de outro diagrama. Se a investigação de uma autoridade pedisse sigilo. Se a gerente mostrasse que o conserto foi aprovado e atrasou por outro motivo.

**Outra resposta se sustenta:** publicar já um texto curto, sem o aviso, com a frase "há um ponto sobre avisos anteriores que estamos apurando; voltamos no dia 1º". Ganha tempo para ouvir a gerente. O custo é a aparência de estar escondendo, e ela só se paga se o dia 1º for cumprido. O que não se sustenta é a versão em que o aviso some e ninguém fica sabendo que sumiu.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Quem age | "Falha operacional" | A cooperativa | Mostra a decisão, a data e o motivo da época |
| Aviso de novembro | Omite em silêncio | Cita | Cita sem transformar a gerente no novo culpado |
| Jurídico | Obedece ou ignora | Negocia a redação | Separa o que é parecer do que é decisão, e diz de quem é |
| Números | Escolhe um | Dá os dois | Dá os dois, com a origem, e diz quando fecha |
| Pessoas | Nome da técnica como homenagem | Sem nomes | Cuida do morador antes do texto e cria a lista de prioridade |

## Para segunda-feira: uma página e oito perguntas
Copie a página. Ela serve para um incidente de vinte minutos e para um de vinte horas.

1. **O que as pessoas viveram?** Quem, quantas, de que hora a que hora, com que fonte. Quem a conta não alcança.
2. **Quando soubemos, e por quem?**
3. **O que permitiu?** Pelo menos duas condições, com a organização como sujeito.
4. **Que decisão nossa, anterior ao dia, pesou?** Com o motivo da época. "Nenhuma" é resposta aceita, por escrito.
5. **O que ainda não sabemos?**
6. **O que muda?** Dono, data e como alguém de fora confere.
7. **O que essas mudanças não resolvem?**
8. **Em que dia voltamos a este assunto?**

A força da evidência por trás da página é desigual. Pôr a organização no lugar da pessoa tem experimentos a favor, com amostras pequenas. Admitir a causa interna tem uma correlação. Marcar o segundo encontro tem apoio indireto: sabe-se que muitas ações não são feitas, e não que a data publicada resolva. A pergunta 4 é proposta desta aula.

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em português brasileiro, a forma do verbo muda a culpa e a recomendação de quem lê um relato de incidente?

**Método.** Experimento com um caso fictício e quatro versões, sorteadas: "o funcionário apagou a configuração", "a configuração foi apagada", "apagou-se a configuração" e "nós permitíamos apagar a configuração sem confirmar". Mesmo impacto, mesmas condições, mesmo tamanho. Cada pessoa lê **uma** versão, dá uma nota de responsabilidade à pessoa e outra à organização, e escreve uma recomendação.

**Análise.** Registre antes a previsão e o tamanho mínimo de efeito que interessa. Duas pessoas classificam as recomendações sem saber a versão. Para enxergar, com 80% de chance, uma diferença de 0,3 desvio-padrão entre duas versões, são necessárias cerca de 175 pessoas por versão, ou 700 no total. Com 40 por versão, um resultado "sem diferença" não significaria nada.

**Ameaças à validade.** A quarta versão muda o verbo e a informação ao mesmo tempo; compare-a só com as outras como pacote. Quem responde pela internet não trabalha com quem errou. E uma frase isolada pesa mais em um texto curto do que em um relato de duas páginas.

**Ética.** Caso fictício, participação livre, sem coleta de nome. Diga ao fim que o caso era inventado.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Situação |
|---|---|
| O teste contrafactual não escolhe entre condições necessárias | Provado nesta aula |
| Economias de ações que se multiplicam não se somam | Provado nesta aula |
| Quem lê procura a norma quebrada e a chama de causa | Medido em experimento, com casos do cotidiano |
| O tamanho do dano muda o julgamento sobre a pessoa | Medido várias vezes, com réplica registrada |
| O relato muda a recomendação de quem lê | Um experimento, 93 pessoas; tom e informação misturados |
| O verbo com agente aumenta a culpa | Repetido em inglês; misto em croata; sem estudo em português nesta busca |
| Contar o erro e reparar reduz processos | Antes e depois em um hospital; sem prova de causa |
| Proteger por lei só a desculpa reduz processos | Os dados lidos apontam o contrário, em uma especialidade |
| Relato público sem culpados melhora a segurança | Não encontramos, nesta busca, estudo que meça isso |

A última linha merece ser dita em voz alta. Há bons motivos para contar sem culpar, de justiça e de informação. A prova de que isso, sozinho, reduz incidentes nós não achamos.

## O que está em disputa hoje
::: debate Sem nomes sempre?
**Sem nomes.** O leitor de fora não faz nada com o nome, a internet o guarda e o próximo a errar aprende a esconder. É a decisão que a GitLab tomou depois de viver o caso [@gitlab2017].

**Com nomes, de quem decide.** Tirar todos os nomes também protege quem tem poder. Os laudos de Piracicaba quase não tinham dúvida sobre o trabalhador, e a condição de trabalho, que alguém escolheu, ficava em segundo plano [@vilela2004, p. 575-577].

**Onde cada um tem razão.** A regra não precisa ser simétrica. Quem estava na ponta não é nomeado. Quem responde pela organização assina, com o cargo, e o texto diz que decisão foi dela. A assinatura de Osvaldo é o nome que faltava.
:::

::: debate O público deve ler o mesmo que a equipe?
**Sim.** Duas versões viram duas histórias, e a interna vaza. **Não.** Quem sabe que o texto será público escreve com menos franqueza, e o detalhe técnico pode ajudar quem ataca.

A Biblioteca Britânica escolheu um caminho do meio: publicou 18 páginas e explica que, durante a crise, segurou detalhes que poderiam ajudar os invasores [@bl2024, p. 12]. A regra desta aula é a do vazamento: a pública pode ter menos, nunca o contrário. Não encontramos estudo que compare a franqueza de equipes com e sem publicação. É uma pergunta aberta, e as opiniões são muito mais firmes do que os dados.
:::

::: debate Uma máquina pode escrever, ou ler, o relato?
**Ler, já dá.** Xiaoyu Chu e colegas reuniram mais de 3 mil relatos de três grandes provedores e pediram a seis modelos de linguagem que extraíssem serviço, horário, sintoma e causa. O acerto ficou entre 75% e 95%, conforme o conjunto [@chu2026, p. 1-2]. O artigo é um trabalho em andamento, e um campo errado em cada dez é muito para quem vai calcular duração.

**Escrever é outra coisa.** Um modelo produz com facilidade um texto calmo, bem dividido e sem sujeito, talvez porque haja muitos assim para imitar. É a versão B, com gramática perfeita. Um uso que esta aula defende: a máquina recebe o rascunho pronto e só aponta. Que frase não tem quem age? Que ação não tem data? Que número aparece com dois valores? Quem assina responde.
:::

## Perguntas abertas, e como investigar cada uma
::: aberto Uma equipe erra menos do que uma pessoa ao julgar?
Lea e colegas testaram indivíduos e pedem estudos com grupos, que podem atenuar o peso do desfecho ou acrescentar outros vieses; pedem também que se teste esconder o desfecho de quem investiga [@lea2025]. **Como investigar:** o mesmo caso para grupos de quatro, metade sem saber como terminou. **Dado:** recomendações, por tipo. **Ameaça:** no trabalho real todos sabem o desfecho, e a reunião começa por ele. **O que mudaria:** se esconder o desfecho funcionar, a primeira página do relato deveria chegar à equipe por último.
:::

::: aberto O efeito do verbo existe fora do inglês, e de que tamanho?
Tonković e colegas concluem que o efeito talvez exista em croata, com tamanho a determinar [@tonkovic2022]. O projeto da seção "Agora você" é uma resposta possível para o português. **O que mudaria:** se a voz do verbo não pesar aqui, a revisão de texto deve gastar o seu tempo com a informação que falta, e não com a gramática.
:::

::: aberto Que parte da cultura justa faz efeito?
A revisão de Brown e colegas não conseguiu separar quais atividades explicam as melhoras relatadas, e pede definições melhores [@brown2026]. **Como investigar:** introduzir uma prática por vez, em unidades sorteadas e em datas diferentes, por exemplo só a regra de não nomear. **Dado:** quase erros relatados e, à parte, falhas registradas por máquina. **Ameaça:** relatar mais pode parecer piorar, como no exercício 4.
:::

## O que faria esta aula mudar de conselho
Se um experimento em português mostrasse que nomear a organização como sujeito não muda o que o leitor recomenda, o conselho sobre a gramática cairia, e ficaria o da informação. Se equipes que publicam se mostrassem menos francas por dentro, a edição pública deveria nascer depois da interna, por outra mão. E se aparecesse um caso sério em que nomear a pessoa da ponta ajudou o público a se proteger, a regra ganharia uma exceção escrita.

## Leve isto para segunda-feira
- **Quando pedirem o nome:** "posso dar dois, com data: quem muda a tela e quem cria o alerta".
- **Quando o rascunho disser "erro humano":** "quem fez a tela também é gente. O que ela permitia?".
- **Quando a causa for uma só:** "se tirarmos esta, as outras portas continuam abertas?".
- **Quando prometerem economia:** "e as duas juntas, quanto dão?".
- **Quando acharem o texto pronto:** "em que dia contamos o que não ficou pronto?".

Volte ao degrau do teatro. O relato bom é o que permite a quem caiu voltar na semana seguinte, olhar para cima e conferir a lâmpada.
