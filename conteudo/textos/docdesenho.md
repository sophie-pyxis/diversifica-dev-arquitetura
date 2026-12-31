# ideia
## O documento trabalha antes de existir obra
Um texto que descreve um sistema pronto é manual. Um texto que registra uma escolha feita é ata, relatório ou ADR. O documento de design ocupa um lugar mais estreito e mais estranho: ele descreve algo que **ainda não existe**, para pessoas que ainda podem impedir que exista.

::: definicao Documento de design (definição de trabalho desta aula)
Um texto datado e com autoria que (1) descreve um problema e uma solução **ainda não construída**, com detalhe suficiente para que alguém consiga discordar dela; (2) mostra as opções deixadas de lado e o que ainda não se sabe; e (3) circula entre pessoas com poder ou conhecimento para mudá-lo, até um ponto em que se decide construir, refazer ou desistir.
:::

A terceira parte é a que mais se esquece. Um arquivo perfeito, que ninguém leu antes da obra, cumpre as duas primeiras e não faz o trabalho. **O documento de design é metade texto e metade leitura.** Boa parte desta aula trata da segunda metade, porque é nela que a pesquisa tem mais a dizer.

O texto faz três serviços, e eles puxam para lados diferentes:

| serviço | para quem | o que o texto precisa ter | o que atrapalha |
|---|---|---|---|
| pensar | quem escreve | perguntas, contas, tentativas | vergonha de mostrar o que não se sabe |
| discordar | quem lê antes da obra | opções, limites, pontos fracos | prosa de venda |
| lembrar | quem chega depois | o que foi aprovado e por quê | rascunhos misturados com a decisão |

Quem quer só *lembrar* escreve bonito e tarde. Quem quer só *pensar* deixa anotações que ninguém mais entende. O documento que vale o trabalho é escrito para o serviço do meio, e os outros dois vêm junto. O registro de cada escolha, com data e motivo, é assunto de [aula:adr].

## Um gênero, e não um modelo
JoAnne Yates e Wanda Orlikowski propuseram, em 1992, olhar para textos de trabalho como **gêneros**: o memorando, a proposta e a reunião são formas reconhecíveis, com substância e forma parecidas, que uma comunidade usa diante de situações que se repetem. Os gêneros mudam na convivência entre o costume e o que cada pessoa faz [@yates1992].

A ideia parece acadêmica e resolve uma dúvida bem prática: por que copiar o modelo de documento de outra empresa costuma dar errado? Porque o modelo é a casca do gênero. O que faz o texto funcionar é o acordo em volta dele: todos sabem que aquilo é uma proposta, que comentar é esperado, que "não sei" é uma resposta aceita e que alguém vai decidir numa data. Uma equipe pode importar os títulos das seções em cinco minutos. O acordo leva meses, e nenhum arquivo o contém.

Quatro comunidades desenvolveram versões desse gênero sem combinar.

| tradição | quem lê | o que o texto obriga | falha típica |
|---|---|---|---|
| documento de design, em empresas de software [@ubl2020] | colegas e pessoas experientes | trocas entre opções | virar manual de implementação |
| memorando narrativo da Amazon [@bezos2017] | quem está na sala, em silêncio, no começo | raciocínio em frases completas | premiar quem escreve bem |
| proposta pública de protocolo ou linguagem | qualquer pessoa afetada | resposta às objeções | discussão sem fim |
| estudo técnico preliminar, na contratação pública brasileira [@lei14133, art. 18] | controle, jurídico, fornecedores | problema, estimativas e conclusão | preencher para cumprir |

A terceira linha foi tratada em [aula:adr]. A quarta merece uma pausa. A lei de licitações pede que o estudo evidencie o problema a ser resolvido e a melhor solução, de modo a permitir avaliar se a contratação é viável [@lei14133, art. 18, § 1º]. É a definição desta aula em linguagem jurídica, com uma diferença: ali o documento é obrigatório, e por isso o Brasil virou um bom lugar para observar o que acontece com um gênero quando ele deixa de ser escolha. A parte sobre o que dá errado volta a isso.

Malte Ubl, que descreveu a prática do Google, resume a regra número um assim: escreva na forma que fizer mais sentido para aquele projeto [@ubl2020]. Tom Manshreck, no livro de engenharia da mesma empresa, acrescenta o critério: um documento de design pode precisar **persuadir quem decide**, enquanto um tutorial precisa instruir quem nunca viu o sistema [@manshreck2020]. O público define a forma. Um modelo único para todos os casos define só o preenchimento.

## Ele funciona porque está incompleto
Boris Ewenstein e Jennifer Whyte acompanharam um escritório de arquitetura, a que projeta prédios, durante o projeto conceitual de um edifício. Queriam entender o que os desenhos **fazem** nas reuniões. Partiram de duas ideias da sociologia da ciência [@ewenstein2009, p. 7-11 do manuscrito].

A primeira é o **objeto de fronteira**: algo estável o bastante para que grupos diferentes trabalhem juntos sem precisar pensar igual. A planta que a engenheira, o bombeiro e a cliente leem cada um a seu modo é um exemplo.

A segunda é o **objeto epistêmico**, uma coisa que ainda está sendo descoberta. Ele se define tanto pelo que é quanto pelo que falta. A incompletude dele levanta perguntas, a resposta muda o objeto, e a mudança abre perguntas novas. Os autores viram os desenhos daquele projeto se comportarem assim: um esboço rabiscado mostrava a própria lacuna e devolvia a questão a quem desenhava [@ewenstein2009, p. 24 e 30 do manuscrito].

O documento de design precisa ser as duas coisas, **em momentos diferentes**. No começo, ele é uma pergunta em forma de texto, e o melhor sinal de saúde é que mude toda semana. No fim, ele é um acordo, e precisa parar de mexer para que cinco equipes possam se apoiar nele. Boa parte das brigas sobre documentos nasce de não dizer em que momento se está. Uma pessoa trata o rascunho como contrato e cobra coerência. Outra trata o contrato como rascunho e muda o que já estava combinado.

Um campo de uma palavra resolve: **rascunho**, **em discussão**, **aprovado** ou **abandonado**, com data. O que fazer quando um texto aprovado precisa mudar é a aula [aula:versaodesign].

A seção "questões abertas", que a primeira passada apresentou como lista de dúvidas, ganha aqui outro peso. Ela é o motor. **Um documento sem nenhuma pergunta não está completo: está parado, ou está escondendo onde ainda se move.**

## Vizinhos que ocupam o mesmo arquivo
- **Requisito** diz o que o mundo precisa. O design diz como atender. Quando os dois se misturam, a solução preferida entra disfarçada de necessidade: "o sistema deve usar uma fila".
- **Especificação** é o texto a que a implementação tem de obedecer. O documento de design pode gerar uma, e ela costuma ser mais longa e mais seca.
- **Plano** diz em que ordem fazer e como provar cada pedaço. É a aula seguinte, [aula:partesplano].
- **Memorando de decisão** pede um sim ou um não a quem tem o dinheiro. A escrita para esse público está em [aula:escrever].
- **Manual de implementação** conta os passos. Ubl dá o teste: se o texto diz "vamos fazer assim", sem trocas, sem alternativas e sem explicar a escolha, provavelmente teria sido melhor escrever logo o programa [@ubl2020].

O último vizinho é o impostor mais comum, porque dá trabalho, fica comprido e parece sério. Para reconhecê-lo, procure uma frase com a qual uma pessoa competente poderia discordar. Se não houver nenhuma, não há design ali.

# imagine
## O que o esboço mostra e o que ele esconde
**Onde acerta.** No papel, a porta de emergência esquecida custa uma borracha. O esboço é barato de corrigir porque nada se apoia nele ainda. É a mesma razão pela qual um documento de design vale mais na segunda semana do que na décima.

**Onde engana.** Na reunião da escola, qualquer pessoa vê a porta. Ela tem forma, tamanho e lugar. A maior parte dos defeitos de um sistema não tem forma: "o que acontece quando a rede cai no meio da venda" não aparece no desenho como um retângulo coberto de tinta. Quem lê um documento de design precisa **procurar**, e procurar é um trabalho diferente de olhar. Por isso a leitura precisa de perguntas, e não de um convite para "dar uma olhada".

Engana também em outro ponto. O esboço do mural já parece um mural. Um documento bem diagramado, com desenhos bonitos, parece um sistema. O acabamento passa a sensação de que a hora de mexer acabou.

**O que esconde.** A história não diz quem foi à reunião de pais. A pessoa que sabia da porta estava lá por sorte. Se a zeladora, que confere a saída de emergência toda semana, não foi chamada, o mural tapa a porta com a aprovação de todos os presentes. **O esboço só é corrigido por quem o vê.**

# preveja
## Todo mundo acha que sabe explicar o próprio sistema
Peça a alguém da equipe uma nota de 1 a 7 para o quanto entende o sistema que vai construir. Depois peça que escreva, passo a passo, o que acontece quando duas pessoas compram o mesmo horário. Pergunte a nota de novo. A previsão segura é que ela caia.

Leonid Rozenblit e Frank Keil fizeram isso com objetos do dia a dia: zíper, descarga, fechadura, relógio de quartzo. Dezesseis pessoas da pós-graduação de Yale deram a nota, tentaram escrever uma explicação causal detalhada e deram outra nota. Quase todas baixaram a própria avaliação, e várias se disseram surpresas com o pouco que sabiam. O efeito se repetiu com estudantes de graduação, em outra universidade menos seletiva e com outros objetos [@rozenblit2002]. Os autores chamaram isso de **ilusão de profundidade explicativa**.

O detalhe que mais interessa está nas comparações. A queda foi grande para o funcionamento das coisas, bem menor para fatos e histórias, e não apareceu para procedimentos, como o passo a passo de uma receita [@rozenblit2002]. A explicação proposta combina quatro motivos. Vemos as peças e confundimos ver com saber. Entendemos o andar de cima, "o freio para o carro", e supomos que entendemos o de baixo. Uma explicação não tem um fim claro, então é difícil conferir se está completa. E quase nunca somos obrigados a dar uma.

Troque "fechadura" por "sincronização entre o site e a portaria" e os quatro motivos continuam de pé. Daí sai a primeira previsão desta aula: **o maior beneficiado por um documento de design costuma ser quem o escreve, e o benefício aparece na frase que não sai.** Foi o que aconteceu com Lia no primeiro dia, na parte "Veja acontecer".

::: limite Até onde isso vai
São objetos físicos, notas dadas pela própria pessoa e grupos pequenos por estudo. Ninguém ali projetou software. O salto para documentos de design é inferência desta aula. Ele tem um consolo: dá para testar na sua equipe em vinte minutos, com o exercício 2.
:::

Há um corolário incômodo. A ilusão não apareceu para procedimentos. Quem escreve um manual de implementação, "primeiro cria a tabela, depois a rota", pode terminar com a mesma confiança com que começou, porque lista passos e nunca precisa explicar por que aquilo funciona. **Se o texto não abalou nenhuma certeza de quem escreveu, talvez ele tenha descrito o que fazer e pulado o como funciona.**

## Escrever faz pensar, com efeito modesto
"Escrever é pensar" é frase de cartaz. Existe medida? Existe uma vizinha. Steve Graham, Sharlene Kiuhara e Meade MacKay reuniram 56 experimentos em que estudantes do ensino básico escreviam sobre o conteúdo de ciências, estudos sociais e matemática. Quem escreveu aprendeu mais, com tamanho de efeito de 0,30, parecido nas três matérias e em todas as idades [@graham2020].

Um efeito de 0,30 é real e é pequeno. Traduzido, assumindo curvas normais: a pessoa mediana do grupo que escreveu ficou acima de cerca de 62% do outro grupo. Não é uma revelação. É um empurrão que compensa quando o custo é baixo e o erro é caro. Também são crianças e adolescentes aprendendo matéria já conhecida, e não profissionais decidindo o que ninguém sabe. Use o número como sinal de direção.

## Mais leitores não quer dizer mais problemas achados
A segunda previsão que falha é sobre quantidade. Parece óbvio que quatro pessoas acham mais do que duas. Adam Porter, Harvey Siy, Carol Toman e Lawrence Votta puseram a ideia à prova dentro de um projeto de verdade, na Lucent, por 18 meses. Cada trecho de código foi sorteado para equipes de uma, duas ou quatro pessoas, em uma ou duas sessões, com revisores também sorteados entre 11 profissionais experientes [@porter1997, p. 329].

O resultado contrariou os manuais da época. Uma pessoa achou menos do que duas. **Duas acharam tanto quanto quatro.** Dividir um grupo de quatro em dois de dois também não ajudou [@porter1997, p. 338 e 342]. Por quê? A equipe foi olhar por dentro. Os achados individuais quase não se repetiam, como se esperava. Mas o ganho da reunião não crescia com o grupo, e grupos maiores **descartavam** mais observações na conversa, algumas possivelmente verdadeiras [@porter1997, p. 339].

Outro número do mesmo estudo merece ir para a parede. De tudo o que as pessoas anotavam na leitura individual, cerca de metade era alarme falso, entre 35% e 40% era estilo e manutenção, e só 13% eram defeitos que comprometeriam o funcionamento [@porter1997, p. 342].

O estudo é sobre código, em um projeto só, de uma empresa só, e os autores pedem que outros o repitam [@porter1997, p. 343]. Um documento de design tem uma razão a mais para chamar gente: ele atravessa equipes. A própria Lucent, em outra unidade, dizia isso na sua regra. Para documentos que afetam vários times, chamava representantes de todos, mesmo sabendo que não seriam necessários para achar defeitos, porque ali o objetivo era também alinhar [@laitenberger2001, p. 2].

As duas coisas cabem juntas, desde que se separe o motivo do convite:

| por que a pessoa está na lista | quantas | o que se espera dela |
|---|---|---|
| achar problemas | duas ou três, com conhecimentos diferentes | perguntas por escrito, com prazo |
| ser afetada pela mudança | uma por time afetado | dizer o que quebra do lado dela |
| ficar sabendo | quantas quiserem | nada |

A terceira linha evita um engano comum: contar dezoito nomes na lista de distribuição e concluir que dezoito pessoas revisaram.

## A primeira solução escrita ocupa o espaço das outras
Um rascunho traz uma proposta. A partir dali, quem lê comenta **aquela** proposta. O que se perde?

Ut Na Sio, Kenneth Kotovsky e Jonathan Cagan reuniram 43 estudos sobre o que acontece quando alguém recebe um exemplo antes de projetar. O resumo da metanálise traz um resultado de dois gumes. Com o exemplo na frente, as pessoas produziram mais ideias parecidas com ele e exploraram menos categorias. As ideias, porém, foram mais originais, e o benefício cresceu quando os exemplos eram poucos e incomuns [@sio2015].

Leve isso para a ordem de leitura. Se a pessoa que mais entende de operação recebe primeiro a proposta pronta, ela vai melhorá-la, e não oferecer outra. Quando a opção que falta importa mais do que o acabamento da que existe, mande primeiro só o problema e o "hoje", peça uma solução em cinco linhas, e mostre a proposta depois. Custa um dia. É barato no começo e inútil no fim.

A inferência é nossa: os estudos tratam de tarefas curtas de projeto, com exemplos dados por quem pesquisa, e não de documentos em uma empresa.

## O que falta tem um padrão
A terceira previsão é sobre o tipo de defeito. Pergunte a uma equipe onde o documento dela é fraco, e ouvirá "faltam detalhes técnicos". Antony Tang e Man Lau examinaram o projeto de três sistemas reais: um de manufatura, em teste; um de gestão de conhecimento em engenharia, em construção; e um de viagens, já em operação havia anos. Dois dos três já tinham passado por revisão de arquitetura. Eles ligaram cada requisito a cada problema e a cada solução, e perguntaram se a ligação fazia sentido. Os arquitetos confirmaram 31 problemas novos [@tang2014, p. 96-98].

Cada problema podia vir de mais de uma falha de raciocínio. Foram 90 ocorrências, em oito tipos [@tang2014, p. 98].

```svg alt="Barras com oito tipos de falha de raciocínio: contexto 18, consequência 13, necessidade e solução 12, problema 12, soluções 10, necessidade 9, alternativa 9, necessidades em conflito 7" legenda="Ocorrências em três sistemas reais, segundo Tang e Lau. Em amarelo, a mais comum. Em vermelho, as três que mais detalhe técnico não conserta."
<svg viewBox="0 0 400 380" font-family="system-ui"><rect width="400" height="380" fill="#0f1419"/><text x="14" y="27" font-size="15" text-anchor="start" fill="#e6edf3">contexto ausente ou ambíguo</text><rect x="14" y="33" width="324" height="14" rx="3" fill="#facc15"/><text x="346" y="46" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">18</text><text x="14" y="70" font-size="15" text-anchor="start" fill="#e6edf3">consequência ignorada</text><rect x="14" y="76" width="234" height="14" rx="3" fill="#fb8b8b"/><text x="256" y="89" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">13</text><text x="14" y="113" font-size="15" text-anchor="start" fill="#e6edf3">necessidade em conflito com a solução</text><rect x="14" y="119" width="216" height="14" rx="3" fill="#6aaeff"/><text x="238" y="132" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">12</text><text x="14" y="156" font-size="15" text-anchor="start" fill="#e6edf3">problema ausente ou ambíguo</text><rect x="14" y="162" width="216" height="14" rx="3" fill="#fb8b8b"/><text x="238" y="175" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">12</text><text x="14" y="199" font-size="15" text-anchor="start" fill="#e6edf3">soluções em conflito</text><rect x="14" y="205" width="180" height="14" rx="3" fill="#6aaeff"/><text x="202" y="218" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">10</text><text x="14" y="242" font-size="15" text-anchor="start" fill="#e6edf3">necessidade ausente ou ambígua</text><rect x="14" y="248" width="162" height="14" rx="3" fill="#6aaeff"/><text x="184" y="261" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">9</text><text x="14" y="285" font-size="15" text-anchor="start" fill="#e6edf3">falta de alternativa</text><rect x="14" y="291" width="162" height="14" rx="3" fill="#fb8b8b"/><text x="184" y="304" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">9</text><text x="14" y="328" font-size="15" text-anchor="start" fill="#e6edf3">necessidades em conflito</text><rect x="14" y="334" width="126" height="14" rx="3" fill="#6aaeff"/><text x="148" y="347" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">7</text><text x="386" y="370" font-size="15" text-anchor="end" fill="#fb8b8b">vermelho: 34 das 90</text></svg>
```

A primeira posição é do **contexto que faltou ou ficou ambíguo**, com um quinto de tudo. Um exemplo do estudo: a tela tinha uma lista de escolha com mais de 300 itens, e ninguém havia anotado que o componente do pacote usado mostrava só 20 por vez. A informação era conhecida por alguém. Não estava ao lado da decisão que dependia dela [@tang2014, p. 96-97].

Repare também nas três barras vermelhas. Solução sem problema claro, falta de alternativa e consequência ignorada somam 34 das 90, mais de um terço. **Nenhuma delas se conserta com mais detalhe técnico.** Consertam-se com três perguntas: que problema isto resolve, o que mais dava para fazer, e o que piora.

::: limite Como ler esses números
São três sistemas, e quem procurou os defeitos foi a mesma equipe que criou o método. No caso de engenharia, parte das suspeitas nem pôde ser confirmada, porque os arquitetos deixaram a empresa. O estudo não compara o método com outro jeito de revisar [@tang2014, p. 96 e 99]. Leia as proporções como um mapa de onde olhar primeiro.
:::

Um resultado secundário consola quem está começando. Quem achou os problemas conhecia menos o domínio do que os arquitetos dos sistemas [@tang2014, p. 98]. Perguntar "por que isto está aqui?" com método rendeu mais do que saber a resposta de antemão.

# rodar
## Quando uma dúvida deve segurar a obra
O caso do museu separa dúvidas que impedem das que não impedem, e parece uma questão de bom senso. Dá para fazer melhor: escrever a conta que o bom senso está fazendo, e descobrir em que ponto ele erra.

Uma dúvida vai levar $T$ dias para ser respondida. Há duas condutas. **Esperar** custa $v$ por dia de atraso. **Começar já** arrisca. Com probabilidade $p$, a resposta vai contra o que a equipe supôs. Nesse caso, perde-se uma fração $f$ do trabalho feito nesses dias, que custa $c$ por dia, e paga-se um valor fixo $K$ para desfazer o que já saiu da mesa: dados gravados, contratos, telas impressas.

::: teorema O limite de espera de uma dúvida
Se só o custo esperado importa, começar já é melhor quando
$$ p\,(f\,c\,T + K) \;<\; v\,T. $$
Quando $v > p f c$, isso equivale a $T > T^*$, com
$$ T^* = \frac{p\,K}{v - p\,f\,c}. $$
Quando $v \le p f c$ e $K > 0$, esperar é sempre melhor.
:::

::: demonstracao
Esperar custa $vT$ com certeza. Começar custa, em média, $p(fcT + K)$, porque a perda só acontece com probabilidade $p$. A primeira desigualdade compara os dois. Passando os termos com $T$ para um lado, $pK < (v - pfc)\,T$. Se $v - pfc > 0$, dividir por ele mantém o sentido e dá $T > T^*$. Se $v - pfc \le 0$, o lado direito nunca é positivo e $pK > 0$, então a desigualdade nunca vale.
:::

Leia o resultado devagar, porque ele contraria um costume. Segurar a obra faz sentido para as dúvidas **rápidas** de responder. Quando a resposta demora, o atraso passa a custar mais do que o risco. Muitas equipes fazem o contrário: tocam em frente nas dúvidas que um telefonema resolveria, "para não parar", e ficam semanas esperando um comitê por algo que se desfaria em uma tarde.

A fórmula também diz que **$K$ é o termo que manda**. Sem custo fixo de desfazer, $T^* = 0$, e quase nenhuma dúvida segura nada. O que transforma uma dúvida em impedimento é ter consequência que sai do controle da equipe.

Volte às dúvidas do museu, com valores inventados em dias de trabalho. Um dia de atraso custa 1, e um dia de trabalho também: $v = c = 1$. Em cada dúvida, a chance de a resposta contrariar a equipe é de 50%.

Nome de crianças: a resposta leva 5 dias, 60% do trabalho se perderia, e desfazer custa 12 dias fixos. Esperar custa 5. Começar custa, em média, 0,5 × (0,6 × 5 + 12) = 7,5. O limite é 0,5 × 12 ÷ (1 − 0,5 × 0,6) = 6 ÷ 0,7 = 8,6 dias. As três dúvidas, com a mesma conta:

| dúvida | resposta em | parte perdida | custo fixo | esperar custa | começar custa | limite | conduta |
|---|---|---|---|---|---|---|---|
| nome de crianças | 5 dias | 60% | 12 | 5 | 7,50 | 8,6 dias | segura |
| acesso à rede | 3 dias | 90% | 5 | 3 | 3,85 | 4,5 dias | segura |
| cancelar grupos | 10 dias | 10% | 1 | 10 | 1,00 | 0,5 dia | segue |

A tabela devolve a classificação da primeira passada. Refaça a segunda linha no papel para conferir. A coluna do limite traz a novidade. Se Davi dissesse que a resposta sobre os nomes só sai em três semanas, a dúvida cruzaria o limite de 8,6 dias, e a conta mandaria começar.

```svg alt="Duas retas: o custo de esperar cresce um por dia; o de começar parte de 6 e cresce devagar; elas se cruzam em 8,6 dias" legenda="Caso do nome de crianças. Suba a partir do prazo da resposta e veja qual reta está mais baixa. À esquerda do ponto verde, esperar custa menos."
<svg viewBox="0 0 400 284" font-family="system-ui"><rect width="400" height="284" fill="#0f1419"/><path d="M52 24V212H388" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M52 212L377.5 41.5" stroke="#facc15" stroke-width="4"/><path d="M52 146L388 93" stroke="#6aaeff" stroke-width="4"/><path d="M232 118V212" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5 5"/><circle cx="232" cy="118" r="7" fill="#34d399"/><text x="350.2" y="45.5" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">esperar</text><text x="388" y="117.19999999999999" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">começar já</text><text x="134" y="204" font-size="15" text-anchor="middle" fill="#e6edf3">segure</text><text x="312" y="204" font-size="15" text-anchor="middle" fill="#e6edf3">siga</text><text x="52" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="157" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="262" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="367" y="232" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="231.99099999999999" y="250" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">8,6</text><text x="220" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">dias até a resposta</text></svg>
```

Aqui é preciso parar e discordar da própria fórmula. Guardar nome de criança sem saber se pode não é um prejuízo em dias. É um dano possível a outra pessoa, e a conta não tem coluna para isso. **Quando a perda cai em quem não está na mesa, a dúvida segura, qualquer que seja o limite.** Nesse caso existe ainda uma terceira conduta, que a fórmula não enxerga e que é quase sempre a melhor: mudar o desenho para que a dúvida deixe de importar. Foi o que o museu fez. Quem guarda só o número de crianças pode começar sem esperar resposta nenhuma sobre os nomes.

## As três saídas de uma dúvida
O parágrafo anterior vale como regra de trabalho. Diante de cada questão aberta que segura o começo, tente nesta ordem.

1. **Contornar.** Existe um desenho em que a resposta não faz diferença?
2. **Baratear a volta.** Dá para começar pela parte que continua válida nos dois casos, ou deixar o pedaço duvidoso atrás de uma peça fácil de trocar? É o mesmo que diminuir $K$ e $f$. A aula [aula:reversivel] trata disso.
3. **Apressar a resposta.** Quem responde sabe que a obra depende dele? Às vezes $T$ é grande só porque ninguém contou.

Esperar parado é a quarta saída. Ela é legítima, e deve ser uma escolha escrita, com data.

## Cada rodada em fila cobra calendário
Um documento passa por leituras. A ordem delas parece detalhe de organização, e é o que mais pesa no prazo.

No experimento da Lucent, a mediana entre o pedido e a reunião era de cerca de dez dias. Em um dos arranjos testados, a segunda equipe só lia depois que os defeitos da primeira estivessem corrigidos. O intervalo mediano dobrou, para vinte dias, sem ganho claro em defeitos achados. Foram só quatro casos, e o arranjo foi abandonado cedo por ser demorado [@porter1997, p. 338 e 342]. Os autores tiram uma lição maior: mudanças pequenas no processo podem ter efeito grande no prazo, e não existe um jeito confiável de prever qual.

A leitura prática para um documento de design é preferir rodadas **em paralelo**. Segurança, dados, operação e atendimento leem na mesma semana, cada um com as próprias perguntas. Uma rodada em fila só se justifica quando a resposta de uma pessoa muda o texto que a outra vai ler. Nesse caso, a primeira pergunta deve ser justamente a que mais muda o texto.

## O modelo que prometia mais do que a realidade deu
Por que quatro pessoas acharam tanto quanto duas? Um modelo simples prevê o contrário, e vale ver onde ele quebra.

Suponha que cada leitora ache cada problema com probabilidade $q$, sem influência das outras. Um problema só escapa se escapar de todas, o que tem chance $(1-q)^n$. A parte achada por $n$ pessoas é $1 - (1-q)^n$. Com $q = 0{,}3$, um número inventado:

| leitoras | parte achada | ganho da última |
|---|---|---|
| 1 | 30% | 30 pontos |
| 2 | 51% | 21 pontos |
| 3 | 66% | 15 pontos |
| 4 | 76% | 10 pontos |
| 8 | 94% | 2 pontos |

O modelo já ensina que cada pessoa a mais rende menos. Mesmo assim, promete um salto de 51% para 76% entre duas e quatro. Porter e colegas não viram salto nenhum. As anotações individuais quase não se repetiam, então o começo da conta estava certo. A perda veio depois, na reunião, em que grupos maiores descartavam mais [@porter1997, p. 339].

A consequência muda o que se conserta. **Se a perda acontece na hora de juntar, mais gente não resolve: o que resolve é não perder o que já foi achado.** Junte as anotações por escrito antes de conversar, e exija um motivo escrito para descartar qualquer uma. O modelo errado foi mais útil do que um certo teria sido, porque mostrou em que etapa olhar.

## Dá para estimar o que ninguém achou?
Duas pessoas leram o documento do museu sem conversar. Iara anotou 8 problemas. Beto anotou 6. Quatro aparecem nas duas listas. Os números são inventados. Sobraram quantos?

A técnica de captura e recaptura, criada para contar animais, dá um palpite. Se Beto achou 4 dos 8 problemas de Iara, ele acha cerca de metade. Se os 6 dele são metade, o total é perto de $8 \times 6 / 4 = 12$. Juntas, as listas têm 10 problemas diferentes. Faltariam uns 2. A conta e seus cuidados estão em [aula:mamensageiro].

A engenharia de software experimentou essa ideia durante anos nas inspeções. Vale a franqueza de quem tentou na prática: Porter e colegas relatam que os métodos estatísticos para estimar quantos defeitos havia no original **não funcionaram** no projeto deles [@porter1997, p. 341]. As premissas são duras. As leituras precisam ser independentes, e todos os problemas, igualmente visíveis. Em um documento, dois colegas de equipe deixam de ver as mesmas coisas pelo mesmo motivo.

Use, portanto, a sobreposição, e não o total. **Listas quase iguais sugerem que as duas pessoas olharam para o mesmo lugar.** Listas sem nada em comum sugerem que há muito por achar, ou que cada uma leu com uma pergunta diferente, que é o que se quer. Nos dois casos, a próxima leitora deve ser alguém que não se pareça com as anteriores.

# linhas
## O resumo é um pedido
A linha 1 tem o que se quer e até quando. Falta nela uma palavra que muitos documentos esquecem: **o que se espera de quem lê**. "Peço a aprovação da agenda única", "peço que alguém ache o erro na seção de rede" e "é só para informar" produzem três leituras diferentes do mesmo texto.

Uma boa abertura cabe em quatro frases: o problema, com número; a proposta; o que ela custa ou piora; o pedido, com data. Escreva-a no fim, quando já souber a resposta. Quem só lê o começo, e será muita gente, terá lido uma versão honesta.

## O sistema de hoje precisa de uma medida e de uma testemunha
A linha 2 traz "fila de 40 minutos aos sábados". O número faz dois trabalhos. Ele justifica a obra e, depois, permite dizer se ela funcionou. Um documento que começa com "o processo atual é ineficiente" não faz nenhum dos dois.

Um número de hoje pede três companheiros: como foi medido, em que período e por quem. "Quarenta minutos, medidos pela portaria em quatro sábados de março" pode ser contestado. "Quarenta minutos" só pode ser repetido.

Existe um segundo risco nessa parte, mais traiçoeiro: descrever o sistema como ele deveria ser. O caderno da portaria, no papel, tem uma linha por grupo. Na prática, tem setas, rabiscos e um código de cores que só duas pessoas entendem. Quem descreve a versão oficial projeta para um mundo que não existe. Peça a quem usa o sistema que leia essa seção antes de todas, com uma pergunta: "o que está escrito aqui que não acontece?".

## A proposta se escreve no nível em que alguém pode recusar
"Uma agenda única para o site e a portaria" é uma frase com a qual se pode discordar. É esse o tamanho certo para começar. Daí para baixo, cada detalhe só entra se ajudar alguém a dizer não.

Ubl dá exemplos do que costuma sobrar: definições completas de interface e de banco copiadas para dentro do texto são longas, trazem detalhe desnecessário e envelhecem depressa. O que interessa é a parte ligada às trocas do projeto. Código quase nunca entra, salvo quando o algoritmo é novo. Um protótipo entra como link, porque "experimentei e funciona" está entre os melhores argumentos a favor de um desenho [@ubl2020].

Três perguntas ajudam a acertar o nível:

1. **O que muda para quem?** Uma linha para cada público: quem compra, quem atende na portaria, quem mantém.
2. **O que acontece quando dá errado?** Rede fora, duas pessoas no mesmo segundo, grupo que não aparece. A parte "Preveja" explicou por que esta é a seção em que a escrita emperra.
3. **O que a proposta torna impossível ou mais caro?** Toda escolha fecha uma porta. Dizer qual evita que alguém a descubra sozinho.

Uma figura com as pessoas, o sistema e os vizinhos dele economiza uma página de texto. Como desenhá-la é a aula [aula:c4ctx].

## As recusas ainda estão vivas
As linhas 4 e 5 recusam duas opções com motivo. A anatomia de uma boa recusa está em [aula:adr]. Há uma diferença de momento que muda o tom. No ADR, a opção recusada é história. No documento de design, ela **ainda pode ganhar**. Quem lê tem de poder defendê-la, e para isso precisa encontrar a melhor versão dela, com o que tem de bom.

Ubl trata essa seção como uma das mais importantes, porque mostra por que a escolhida atende melhor aos objetivos e responde às opções que a pessoa leitora estava prestes a sugerir [@ubl2020].

Duas opções quase sempre faltam, e valem uma linha cada:

- **Não fazer nada.** Quanto custa mais um ano de caderno? Se ninguém souber responder, talvez a obra não seja urgente.
- **Fazer menos.** Uma senha com horário, distribuída às 9 h, resolve metade da fila? Uma opção pequena que resolve boa parte do problema é a concorrente mais forte de qualquer projeto.

O objetivo e o que fica de fora também moram aqui, com método próprio em [aula:naoescopo].

## O que atravessa todas as seções
Alguns assuntos não têm uma seção natural e por isso somem. No Google, segundo Manshreck, os modelos de documento obrigam quem escreve a considerar pontos como segurança, internacionalização, armazenamento e privacidade, e partes assim costumam ser lidas por gente especializada em cada tema [@manshreck2020]. Ubl conta que os projetos precisam de um documento próprio de privacidade, com revisões dedicadas [@ubl2020].

Uma lista curta, com uma linha por item, já evita o silêncio:

| assunto | a pergunta | no museu |
|---|---|---|
| dados pessoais | o que guardamos, para quê e por quanto tempo? | nome de quem reserva; só o número de crianças |
| segurança | quem poderia abusar disto, e como? | alguém reserva 200 lugares e revende |
| acessibilidade | quem não consegue usar? | quem não tem celular; quem usa leitor de tela |
| operação | quem é acordado quando para, e o que faz? | portaria usa a lista impressa; Caio reinicia |
| custo | quanto por mês, e o que faz crescer? | a definir, com dono e data |
| retirada | como se desliga isto daqui a cinco anos? | exportar a agenda em planilha |

O caso das crianças é um bom exemplo de assunto que não pertence a nenhuma seção técnica. A lei brasileira de proteção de dados tem um artigo só para dados de crianças e adolescentes, que manda tratá-los no melhor interesse deles [@lgpd, art. 14]. Quem pergunta "que campos a tabela tem?" não chega lá. Quem pergunta "o que guardamos, e para quê?" chega. Como levar isso ao desenho está em [aula:lgpd], e a dúvida concreta é para quem cuida de proteção de dados na organização.

## A questão aberta tem seis partes
A primeira passada pediu quatro: a pergunta, a pessoa, o prazo e se impede o começo. Para dúvidas caras, faltam duas.

| parte | exemplo |
|---|---|
| pergunta que admite resposta | podemos guardar o nome de crianças em visita escolar? |
| por que importa | muda a forma da reserva e o que se imprime na portaria |
| quem responde | Davi, uma pessoa, e não "o jurídico" |
| até quando | dia 15 |
| o que ela impede | o começo, a estreia ou nada |
| **o que faremos se ninguém responder** | guardar só o número de crianças |

A última linha muda a conversa. Uma dúvida sem resposta padrão transforma o silêncio em bloqueio. Com resposta padrão, o silêncio vira uma decisão conhecida de antemão, e quem não gostar dela tem um motivo para responder a tempo. Escolha como padrão a opção que mais protege quem não está na sala, e não a mais cômoda para a equipe.

A quinta linha também ganhou um grau. "Impede a estreia, e não o começo" é a situação mais comum, e quem só conhece sim e não acaba classificando tudo como sim.

## Numere as escolhas e diga de onde veio cada uma
O rascunho do museu voltou com uma frase de Ivo, da portaria: "não gostei, isso não vai funcionar". Lia não consegue responder, porque não sabe do que ele fala.

Na prática da autora, cada escolha do documento ganha um **número curto** e uma **marca de origem**. As marcas são três: *confirmado*, com a fonte; *deduzido*, com o caminho; e *decidido aqui*. A terceira é a que mais falta. Sem ela, uma escolha de quem escreveu circula como se fosse um fato do mundo, e ninguém percebe que podia discordar.

| nº | o que o texto afirma | origem |
|---|---|---|
| 1 | metade do público compra na porta | confirmado: vendas de fevereiro |
| 2 | quem compra na porta aceita escolher horário | deduzido: muita gente já volta mais tarde |
| 3 | a reserva segura a vaga por 10 minutos | decidido aqui |
| 4 | o caderno sai de uso na estreia | decidido aqui |

Lia manda a tabela e pergunta: "qual número?". Ivo responde: "o 4". As outras três linhas seguem adiante, e a conversa passa a caber em uma linha.

### A objeção do Ivo tem duas metades
"Se a luz acabar, a tela não serve", diz ele. A lista impressa já responde a isso. Lia poderia parar aí e vencer. Em vez disso, pergunta: "o que o caderno faz que a lista não faz?". Ivo mostra uma seta verde: grupo que precisa da rampa. Está em toda página, e o documento não tem nenhuma linha sobre rampa. Era um fato, e só ele o tinha.

A outra metade sai no fim: "hoje todo mundo me pergunta. Depois eu vou apertar botão". Repare no que cada um protege. Ivo quer continuar decidindo a porta. Lia quer acabar com os dois controles separados, que são a causa da fila. Nenhum dos dois quer atrapalhar. Seria um erro ouvir só o medo e descartar a rampa. Também seria um erro fingir que o assunto é só a rampa.

Três respostas eram razoáveis:

- **Manter o 4 e registrar a objeção.** A obra começa já. A rampa vira surpresa em maio.
- **Deixar o caderno ao lado da tela por um mês.** Ivo fica tranquilo. Voltam os dois controles e a chance de vender a mesma vaga duas vezes.
- **Levar as marcas do caderno para a agenda.** O 4 continua. A agenda ganha um campo de avisos, e Ivo decide quais avisos existem.

Lia propôs a terceira. Custa uma semana, e o documento diz: "avisos da portaria: lista definida por Ivo". Ela também disse a parte ruim em voz alta: "o caderno acaba, e isso muda o seu dia". Esconder a perda para ganhar o sim teria sido manipulação.

A comunidade que escreve os padrões da internet tem um texto sobre esse tipo de conversa. A objeção precisa ser **respondida**, e nem sempre atendida. E quem diz "façam o que quiserem", por cansaço, não concordou: a objeção continua aberta [@rfc7282, seções 2 e 3]. É a experiência de uma comunidade técnica, e não um experimento. O texto não mede se ela decide melhor assim.

### O retrato com data e os dias fora do comum
Duas partes pequenas completam o documento, também na prática da autora. A primeira vem logo depois do pedido e mostra a situação em três listas. "**Retrato de 9 de março.** *Pronto:* medida da fila. *Esperando outra pessoa:* Marlene, sobre as vagas para falta de rede; segura só a estreia. *Próximo passo:* ensaio de sábado na porta." O retrato é refeito quando um fato muda. A data avisa se ele envelheceu.

A segunda é uma tabela do que acontece fora do dia comum, com uma pessoa em cada linha.

| acontece | resposta | quem age |
|---|---|---|
| a rede cai no sábado | vale a lista impressa | Ivo |
| duas escolas chegam para o mesmo horário | a segunda entra no seguinte | Marlene |
| a impressora falha às 8h | ? | ? |

A última linha é o motivo da tabela. Caio não trabalha aos sábados, e ninguém tinha notado. O modelo de proposta do projeto Kubernetes pede algo parecido: para cada falha conhecida, como percebê-la, como conter o estrago, que registros ajudam e se existe teste [@kep, seção Troubleshooting].

::: exercicio Responda por escrito a um comentário vago
Uma pessoa respeitada escreve no seu documento: "esse desenho é ingênuo". Responda em até três frases. Depois diga o que faria se ela não respondesse.
:::
::: solucao
Uma resposta possível: "Obrigada por ler. Qual das escolhas você mudaria, pelo número? Se for algo que falta, me conte o caso em que ele aparece". Se vier silêncio, procure a pessoa uma vez, em particular, e registre: "comentário de 9 de março sem escolha apontada; perguntei no dia 11".

**Correção, de 0 a 5.** Não se defende nem devolve a ironia (1). Pede uma escolha determinada (2). Abre espaço para algo que falta, e não só para o que está escrito (1). Diz o que o silêncio significará (1).
:::

**Um degrau acima.** Quem é principal olha o conjunto: três objeções da mesma área, em números diferentes, costumam falar de uma perda só. Uma diretora perguntaria quem contou à portaria que o trabalho dela vai mudar, e se foi alguém com poder para negociar essa mudança.

## Doze casas e um documento: o que muda quando quem escreve é principal
O museu tinha uma portaria e uma autora. Agora o documento atravessa casas que não obedecem a quem escreve. O caso é fictício, com números inventados, e vai do pedido ao resultado nesta aula. Ele continua em [aula:visoesconjunto], com os desenhos, e em [aula:versaodesign], com as versões.

A Rede Barro Bom tem doze laboratórios que analisam solo. A agricultora entrega um pacote de terra no balcão. A bancada mede. A casa emite um **laudo**, a folha assinada que diz o que falta naquela terra. Cada laboratório tem a sua planilha e recomeça a numeração do 1. O laudo leva 19 dias. Em um ano, sete saíram com a terra de outra pessoa.

Cremilda, diretora de operações, pede a Otacília, principal: "quero as doze casas em um sistema só, e quero anunciar na feira". Otacília não manda em nenhuma casa. Odilon, gerente do programa, tem quatro pessoas para construir. Aparício cuida da bancada da casa 7, na serra, e ainda não foi ouvido.

```svg alt="Fluxo de cima para baixo: balcão, registro da amostra, laudo e produtora; a bancada, ao lado, cria o código e envia a medida ao registro" legenda="O todo em uma página. Leia de cima para baixo. A caixa verde é a única peça nova; as outras já existem."
<svg viewBox="0 0 400 374" font-family="system-ui"><rect width="400" height="374" fill="#0f1419"/><rect x="14" y="14" width="270" height="62" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(26 31.0) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="64" y="41.0" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Balcão</text><text x="64" y="61.0" font-size="15" text-anchor="start" fill="#d3dde8">recebe a terra, anota o nome</text><rect x="14" y="108" width="270" height="62" rx="10" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(26 125.0) scale(1.17)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6a8 3 0 1 0 16 0a8 3 0 1 0 -16 0" /><path d="M4 6v6a8 3 0 0 0 16 0v-6" /><path d="M4 12v6a8 3 0 0 0 16 0v-6" /></g><text x="64" y="135.0" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Registro da amostra</text><text x="64" y="155.0" font-size="15" text-anchor="start" fill="#d3dde8">um só para as doze casas</text><rect x="14" y="202" width="270" height="62" rx="10" fill="#3a3214" stroke="#facc15" stroke-width="2"/><g transform="translate(26 219.0) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M5 8v-3a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2h-5" /><path d="M3 14a3 3 0 1 0 6 0a3 3 0 1 0 -6 0" /><path d="M4.5 17l-1.5 5l3 -1.5l3 1.5l-1.5 -5" /></g><text x="64" y="229.0" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Laudo</text><text x="64" y="249.0" font-size="15" text-anchor="start" fill="#d3dde8">sai do registro, assinado</text><rect x="14" y="296" width="270" height="62" rx="10" fill="#3d2036" stroke="#f472b6" stroke-width="2"/><g transform="translate(26 313.0) scale(1.17)" fill="none" stroke="#f472b6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="64" y="323.0" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Produtora</text><text x="64" y="343.0" font-size="15" text-anchor="start" fill="#d3dde8">decide o que plantar</text><path d="M150 76V98" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M150 108l-6 -11h12z" fill="#94a3b8"/><text x="164" y="97" font-size="15" text-anchor="start" fill="#a9b7c6">entrega</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-0.0s" repeatCount="indefinite" path="M150 76V108"/></circle><path d="M150 170V192" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M150 202l-6 -11h12z" fill="#94a3b8"/><text x="164" y="191" font-size="15" text-anchor="start" fill="#a9b7c6">alimenta</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-0.5s" repeatCount="indefinite" path="M150 170V202"/></circle><path d="M150 264V286" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M150 296l-6 -11h12z" fill="#94a3b8"/><text x="164" y="285" font-size="15" text-anchor="start" fill="#a9b7c6">chega a</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-1.0s" repeatCount="indefinite" path="M150 264V296"/></circle><rect x="306" y="108" width="82" height="62" rx="10" fill="#322a46" stroke="#c084fc" stroke-width="2"/><g transform="translate(335 113) scale(1.05)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="347" y="160" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Bancada</text><path d="M306 139H295" fill="none" stroke="#94a3b8" stroke-width="2.5"/><path d="M284 139l11 -6v12z" fill="#94a3b8"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-1.2s" repeatCount="indefinite" path="M306 139H284"/></circle><text x="347" y="190" font-size="15" text-anchor="middle" fill="#a9b7c6">cria código,</text><text x="347" y="208" font-size="15" text-anchor="middle" fill="#a9b7c6">envia medida</text></svg>
```

Repare no tamanho do pedido e no tamanho da novidade. "Um sistema só" soa como trocar tudo. O desenho mostra **uma** peça nova. Dizer isso cedo muda a conversa com quem tem medo de perder a bancada.

**Em uma frase:** no degrau de principal, o documento precisa convencer gente que pode dizer não, e a primeira coisa que ele deve mostrar é o que continua igual.

## A primeira tela libera quem não precisa ler
Doze pessoas recebem o documento. Se todas acharem que precisam revisar tudo, onze farão uma leitura rasa, e a parte difícil ficará sem ninguém.

Na prática da autora, a página abre com uma **ficha de leitura** de seis linhas: para que serve, quem escreveu, quem revisa **o quê**, em que estado está, onde se discorda e o que querem dizer as marcas. A linha que mais se esquece vem logo abaixo: **a quem nada se pede**.

| papel | o que se pede | até |
|---|---|---|
| diretora de operações | escolher as quatro decisões da página 4 | 16 de março |
| bancada da serra | dizer o que a página 2 conta errado | 13 de março |
| dados pessoais | conferir quem vê o nome da agricultora | 13 de março |
| compras, comunicação, outras dez casas | **nada agora**; comente só se a página 3 tocar o seu trabalho | sem prazo |

**Por que funciona.** "Nada agora" é um presente para quem está ocupada. Também prova que alguém pensou nela. A norma internacional de descrição de arquitetura pede coisa parecida: identificar as pessoas interessadas e as preocupações de cada uma. Ela aparece como lista de conferência na dissertação de Ademir Costa Júnior [@costajunior2020, p. 50-51]. A linha do "nada" é acréscimo da autora.

**O preço.** São linhas antes da novidade. Passou de uma tela, virou formulário.

**Quando não usar.** Em um texto para três colegas da mesma mesa. Diga em voz alta.

Um cuidado: "nada se pede" não é "não pode falar". Uma casa esquecida na última linha da tabela pode ser justamente a que sabe do problema. Por isso a frase termina com um convite, e não com um ponto final.

A ficha fala em **papéis**. Uma linha só, no fim da página, diz quem ocupa cada papel hoje. Quando Odilon mudar de área, muda uma linha, e ninguém passa dois anos cobrando quem já saiu. A aula [aula:papeis] trata disso com calma.

## Quatro pilhas, e a sala discute uma
O rascunho de Otacília tem 18 escolhas numeradas. Se as 18 entrarem na reunião com o mesmo peso, a primeira meia hora vai para a cor do aplicativo.

A prática é separar as escolhas em quatro pilhas antes de marcar a sala.

```svg alt="Quatro pilhas: 5 escolhas já decididas, 6 por regra, 4 deste desenho e 3 postas de lado" legenda="Cada barrinha é uma escolha numerada do documento. Só a faixa amarela gasta o tempo da reunião."
<svg viewBox="0 0 400 346" font-family="system-ui"><rect width="400" height="346" fill="#0f1419"/><rect x="12" y="12" width="376" height="66" rx="10" fill="#2a3139" stroke="#94a3b8" stroke-width="2"/><g transform="translate(24 31) scale(1.17)" fill="none" stroke="#94a3b8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="64" y="40" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">já decidido</text><text x="64" y="61" font-size="15" text-anchor="start" fill="#d3dde8">por quem, em que dia</text><rect x="252" y="29" width="12" height="32" rx="3" fill="#94a3b8"/><rect x="269" y="29" width="12" height="32" rx="3" fill="#94a3b8"/><rect x="286" y="29" width="12" height="32" rx="3" fill="#94a3b8"/><rect x="303" y="29" width="12" height="32" rx="3" fill="#94a3b8"/><rect x="320" y="29" width="12" height="32" rx="3" fill="#94a3b8"/><text x="378" y="52" font-size="20" text-anchor="end" fill="#94a3b8" font-weight="700">5</text><rect x="12" y="88" width="376" height="66" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(24 107) scale(1.17)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 21h-9a3 3 0 0 1 -3 -3v-1h10v2a2 2 0 0 0 4 0v-14a2 2 0 1 1 2 2h-2m2 -4h-11a3 3 0 0 0 -3 3v11" /><path d="M9 7l4 0" /><path d="M9 11l4 0" /></g><text x="64" y="116" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">uma regra decide</text><text x="64" y="137" font-size="15" text-anchor="start" fill="#d3dde8">qual regra</text><rect x="252" y="105" width="12" height="32" rx="3" fill="#6aaeff"/><rect x="269" y="105" width="12" height="32" rx="3" fill="#6aaeff"/><rect x="286" y="105" width="12" height="32" rx="3" fill="#6aaeff"/><rect x="303" y="105" width="12" height="32" rx="3" fill="#6aaeff"/><rect x="320" y="105" width="12" height="32" rx="3" fill="#6aaeff"/><rect x="337" y="105" width="12" height="32" rx="3" fill="#6aaeff"/><text x="378" y="128" font-size="20" text-anchor="end" fill="#6aaeff" font-weight="700">6</text><rect x="12" y="164" width="376" height="66" rx="10" fill="#3a3214" stroke="#facc15" stroke-width="2"/><g transform="translate(24 183) scale(1.17)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M18 4a3 3 0 0 1 3 3v8a3 3 0 0 1 -3 3h-5l-5 3v-3h-2a3 3 0 0 1 -3 -3v-8a3 3 0 0 1 3 -3h12" /><path d="M9.5 9h.01" /><path d="M14.5 9h.01" /><path d="M9.5 13a3.5 3.5 0 0 0 5 0" /></g><text x="64" y="192" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">este desenho decide</text><text x="64" y="213" font-size="15" text-anchor="start" fill="#d3dde8">a sala discute só isto</text><rect x="252" y="181" width="12" height="32" rx="3" fill="#facc15"/><rect x="269" y="181" width="12" height="32" rx="3" fill="#facc15"/><rect x="286" y="181" width="12" height="32" rx="3" fill="#facc15"/><rect x="303" y="181" width="12" height="32" rx="3" fill="#facc15"/><text x="378" y="204" font-size="20" text-anchor="end" fill="#facc15" font-weight="700">4</text><rect x="12" y="240" width="376" height="66" rx="10" fill="#322a46" stroke="#c084fc" stroke-width="2" stroke-dasharray="7 5"/><g transform="translate(24 259) scale(1.17)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2" /></g><text x="64" y="268" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">posto de lado</text><text x="64" y="289" font-size="15" text-anchor="start" fill="#d3dde8">o que traria de volta</text><rect x="252" y="257" width="12" height="32" rx="3" fill="#c084fc"/><rect x="269" y="257" width="12" height="32" rx="3" fill="#c084fc"/><rect x="286" y="257" width="12" height="32" rx="3" fill="#c084fc"/><text x="378" y="280" font-size="20" text-anchor="end" fill="#c084fc" font-weight="700">3</text><rect class="move" x="8" y="160" width="384" height="74" rx="12" fill="none" stroke="#facc15" stroke-width="3"><animate attributeName="stroke-opacity" values="0.15;1;0.15" dur="4s" repeatCount="indefinite"/></rect><text x="200" y="334" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">18 escolhas, 4 em discussão</text></svg>
```

| pilha | exemplo na rede | o que precisa estar escrito |
|---|---|---|
| já decidido | cada casa mantém os aparelhos que tem | por quem e em que dia |
| uma regra decide | só a pessoa habilitada assina o laudo | qual regra |
| este desenho decide | o código da amostra nasce na bancada | as opções e o que cada uma piora |
| posto de lado | recomendação automática de adubo | o que a traria de volta |

**Por que funciona.** A pilha amarela diz onde a sala tem poder. A marca de origem que você viu no museu, *confirmado*, *deduzido* ou *decidido aqui*, fala de um **fato** por vez. A pilha fala da **reunião**: quais escolhas ainda podem mudar hoje.

**O preço.** Dá trabalho achar a data e a autora das cinco já decididas. É também o ponto fraco da prática. Pôr algo na pilha cinza é dizer "isto não está em discussão", e quem monta as pilhas ganha esse poder. A cena da sala, na parte sobre o que dá errado, mostra o que acontece quando a pilha está errada.

**Quando não usar.** Em um desenho com três escolhas. A lista numerada resolve.

**Em uma frase:** se todas as escolhas parecem abertas, a sala reabre as erradas.

## Vinte e três perguntas entraram, e vinte e três têm destino
Entre o primeiro rascunho e a versão que vai à sala, as dúvidas somem. Algumas foram respondidas. Outras só foram apagadas junto com um parágrafo, e voltam na véspera da estreia.

A autora fecha cada pergunta em um de quatro lugares.

1. **O registro responde.** Já estava escrito em algum lugar. Cole a fonte ao lado.
2. **Uma regra resolve.** A casa já decidiu para todo mundo. Diga qual regra.
3. **Virou insumo.** Falta algo que outra pessoa entrega. Escreva quem, até quando e o que vale até chegar.
4. **É de outro desenho.** Dê o endereço, e avise quem cuida dele.

No fim, some os quatro e compare com o total. Otacília anotou 23 perguntas em duas semanas de conversa.

```svg alt="Faixas que ligam a origem das 23 perguntas ao destino: 9 respondidas pelo registro, 6 por regra, 5 viraram insumo e 3 são de outro desenho" legenda="A largura é a quantidade. Repare na bancada: é dela que saem três dos cinco insumos e todas as perguntas de outro desenho."
<svg viewBox="0 0 400 324" font-family="system-ui"><rect width="400" height="324" fill="#0f1419"/><path d="M96 44C160 44 160 44 214 44V80C160 80 160 80 96 80Z" fill="#34d399" fill-opacity="0.34"/><path d="M96 80C160 80 160 143 214 143V161C160 161 160 98 96 98Z" fill="#6aaeff" fill-opacity="0.34"/><path d="M96 98C160 98 160 215 214 215V224C160 224 160 107 96 107Z" fill="#fb8b8b" fill-opacity="0.34"/><path d="M96 125C160 125 160 80 214 80V107C160 107 160 152 96 152Z" fill="#34d399" fill-opacity="0.34"/><path d="M96 152C160 152 160 161 214 161V170C160 170 160 161 96 161Z" fill="#6aaeff" fill-opacity="0.34"/><path d="M96 161C160 161 160 224 214 224V251C160 251 160 188 96 188Z" fill="#fb8b8b" fill-opacity="0.34"/><path d="M96 188C160 188 160 278 214 278V305C160 305 160 215 96 215Z" fill="#94a3b8" fill-opacity="0.34"/><path d="M96 233C160 233 160 107 214 107V125C160 125 160 251 96 251Z" fill="#34d399" fill-opacity="0.34"/><path d="M96 251C160 251 160 170 214 170V197C160 197 160 278 96 278Z" fill="#6aaeff" fill-opacity="0.34"/><path d="M96 278C160 278 160 251 214 251V260C160 260 160 287 96 287Z" fill="#fb8b8b" fill-opacity="0.34"/><rect x="88" y="44" width="10" height="63" fill="#6aaeff"/><g transform="translate(14 49.5) scale(1.0)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="4" y="91.5" font-size="15" text-anchor="start" fill="#e6edf3">balcão 7</text><rect x="88" y="125" width="10" height="90" fill="#c084fc"/><g transform="translate(14 144.0) scale(1.0)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065" /><path d="M9 12a3 3 0 1 0 6 0a3 3 0 0 0 -6 0" /></g><text x="4" y="186.0" font-size="15" text-anchor="start" fill="#e6edf3">bancada 10</text><rect x="88" y="233" width="10" height="54" fill="#facc15"/><g transform="translate(14 234.0) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M5 8v-3a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2h-5" /><path d="M3 14a3 3 0 1 0 6 0a3 3 0 1 0 -6 0" /><path d="M4.5 17l-1.5 5l3 -1.5l3 1.5l-1.5 -5" /></g><text x="4" y="276.0" font-size="15" text-anchor="start" fill="#e6edf3">laudo 6</text><rect x="212" y="44" width="10" height="81" fill="#34d399"/><text x="230" y="83.5" font-size="18" text-anchor="start" fill="#34d399" font-weight="700">9</text><text x="230" y="101.5" font-size="15" text-anchor="start" fill="#e6edf3">o registro responde</text><rect x="212" y="143" width="10" height="54" fill="#6aaeff"/><text x="230" y="169.0" font-size="18" text-anchor="start" fill="#6aaeff" font-weight="700">6</text><text x="230" y="187.0" font-size="15" text-anchor="start" fill="#e6edf3">uma regra resolve</text><rect x="212" y="215" width="10" height="45" fill="#fb8b8b"/><text x="230" y="236.5" font-size="18" text-anchor="start" fill="#fb8b8b" font-weight="700">5</text><text x="230" y="254.5" font-size="15" text-anchor="start" fill="#e6edf3">virou insumo</text><rect x="212" y="278" width="10" height="27" fill="#94a3b8"/><text x="230" y="290.5" font-size="18" text-anchor="start" fill="#94a3b8" font-weight="700">3</text><text x="230" y="308.5" font-size="15" text-anchor="start" fill="#e6edf3">é de outro desenho</text><text x="10" y="26" font-size="16" text-anchor="start" fill="#facc15" font-weight="700">23 perguntas</text><text x="390" y="26" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">23 destinos</text><circle class="pulso" r="5" fill="#34d399"><animateMotion dur="3s" begin="0s" repeatCount="indefinite" path="M96 62C160 62 160 62 214 62"/></circle><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="3s" begin="-1s" repeatCount="indefinite" path="M96 165C160 165 160 240 214 240"/></circle></svg>
```

A soma fecha: 9 mais 6 mais 5 mais 3. O desenho mostra outra coisa, que a lista não mostrava. A bancada responde por 10 das 23 perguntas e por 3 dos 5 insumos. O balcão, por um. **O assunto que falta conhecer mora na bancada**, e ninguém da bancada tinha sido chamado. Otacília foi à serra na mesma semana.

**O limite.** Fechar no papel não é saber. O insumo continua faltando; ele só ganhou nome e data. Enquanto não chega, escolha um provisório que **proteja**, e não um que apresse: "sem a lista de aparelhos, a casa 7 não entra na primeira leva". O palpite que permite seguir é mais cômodo e, quando erra, cai em alguém.

**Quando não usar.** Com menos de dez perguntas, uma tabela serve melhor do que a figura.

A parte sobre as seis linhas de uma questão aberta, logo acima, diz como escrever cada uma. Aqui o assunto é a conta do conjunto. Dúvida sem dono é tema de [aula:resolvidorisco].

## Um desenho bom pode ficar em espera
Aparício mandou a Otacília um desenho dele: o sistema leria a medida e escreveria sozinho a recomendação de adubo. Eram duas páginas claras. O problema é que ninguém tinha pedido. A agrônoma de cada casa faz essa conta à mão, em minutos.

Há duas respostas ruins. Aprovar por entusiasmo cria uma peça sem dono. Arquivar em silêncio ensina Aparício a não mandar o próximo. A terceira é escrever **em espera** na primeira linha, com a data, o motivo, **o fato que acorda o desenho** e o que será contado até lá.

```svg alt="Barras de março a junho com 11, 9, 12 e 9 recomendações à mão, todas longe da linha de 30 que acorda o desenho" legenda="Quatro meses contados: 41 pedidos, nenhum mês perto do limite. A espera estava certa até aqui, e agora há prova."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="12" y="14" width="376" height="60" rx="10" fill="#322a46" stroke="#c084fc" stroke-width="2"/><g transform="translate(24 30.0) scale(1.17)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l3 3h7a2 2 0 0 1 2 2v8a2 2 0 0 1 -2 2h-14a2 2 0 0 1 -2 -2v-11a2 2 0 0 1 2 -2" /></g><text x="62" y="40.0" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Em espera desde 9 de março</text><text x="62" y="60.0" font-size="15" text-anchor="start" fill="#d3dde8">o desenho está bom; falta a necessidade</text><text x="12" y="104" font-size="15" text-anchor="start" fill="#a9b7c6">Recomendações feitas à mão, por mês</text><path d="M12 136.0H388" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="388" y="128.0" font-size="15" text-anchor="end" fill="#fb8b8b">30 em um mês acorda o desenho</text><rect x="34" y="215.8" width="52" height="46.2" rx="4" fill="#c084fc"/><text x="60" y="207.8" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">11</text><text x="60" y="283" font-size="15" text-anchor="middle" fill="#e6edf3">mar</text><rect x="126" y="224.2" width="52" height="37.800000000000004" rx="4" fill="#c084fc"/><text x="152" y="216.2" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">9</text><text x="152" y="283" font-size="15" text-anchor="middle" fill="#e6edf3">abr</text><rect x="218" y="211.6" width="52" height="50.400000000000006" rx="4" fill="#c084fc"/><text x="244" y="203.6" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">12</text><text x="244" y="283" font-size="15" text-anchor="middle" fill="#e6edf3">mai</text><rect x="310" y="224.2" width="52" height="37.800000000000004" rx="4" fill="#c084fc"/><text x="336" y="216.2" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">9</text><text x="336" y="283" font-size="15" text-anchor="middle" fill="#e6edf3">jun</text><path d="M12 262H388" stroke="#94a3b8" stroke-width="2"/><g transform="translate(12 294) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0a7 7 0 0 1 4 6v3a4 4 0 0 0 2 3h-16a4 4 0 0 0 2 -3v-3a7 7 0 0 1 4 -6" /><path d="M9 17v1a3 3 0 0 0 6 0v-1" /></g><text x="44" y="312" font-size="15" text-anchor="start" fill="#facc15">ou um laudo errado por conta feita à mão</text><circle class="move" cx="24" cy="306" r="17" fill="none" stroke="#facc15" stroke-width="2"><animate attributeName="stroke-opacity" values="0;0.9;0" dur="4s" repeatCount="indefinite"/></circle></svg>
```

**Por que funciona.** Enquanto espera, o desenho junta prova. Se o caso aparecer, os números já estão ali. Se não aparecer, a espera estava certa e ninguém precisou vencer a discussão.

**O preço.** Alguém precisa contar. Se ninguém contar, "em espera" é só um "não" sem coragem.

**Quando não usar.** Quando a resposta honesta é não. Dizer "em espera" a uma ideia que fere uma regra dá esperança falsa.

Otacília telefonou antes de escrever a frase. "O seu desenho está bom, e hoje não há necessidade que o pague. Quero que você cuide da contagem, porque você é quem vai perceber primeiro." Aparício não gostou. Aceitou contar.

## Que tamanho o texto deve ter
O tamanho certo é o que a pessoa leitora consegue terminar com atenção. Três referências ajudam, e nenhuma é uma lei.

- Ubl sugere de 10 a 20 páginas para um projeto grande e de 1 a 3 para uma melhoria. Passando muito disso, convém dividir o problema [@ubl2020].
- Na unidade da Lucent estudada em 2001, os documentos de design revisados tinham mediana de 22,5 páginas. A revisão inteira consumia de 4 a 14 horas somadas de todas as pessoas, das quais 2 a 8 na preparação, e achava em média 0,58 defeito por página [@laitenberger2001, p. 8-9].
- Na Amazon, o memorando tem até seis páginas. A carta de 2017 da empresa a acionistas diz que um bom memorando provavelmente leva uma semana ou mais para ficar pronto, e que quem espera fazê-lo em um ou dois dias se frustra [@bezos2017].

Junte os três e aparece um orçamento. Um documento de 20 páginas revisado a sério custa de meio dia a quase dois dias de trabalho somado. É barato diante de uma obra de meses. É caro diante de uma tarefa de três dias, e nesse caso o documento de uma página, ou nenhum, é a resposta certa.

## Texto corrido ou modelo com seções?
A pergunta divide equipes, e há um experimento. Neil Ernst e Martin Robillard deram a 65 participantes uma de duas versões da documentação de arquitetura do mesmo programa: um ensaio em prosa ou um documento estruturado em visões. Depois, pediram que respondessem a perguntas de entendimento [@ernst2023, p. 1].

A conclusão dos autores é que o formato não teve associação relevante com a qualidade das respostas. O que mais pesou foi **já conhecer o programa por dentro** [@ernst2023, p. 16]. Nas perguntas que pediam aplicar ou criar algo, as pessoas foram buscar resposta no código, e não no documento [@ernst2023, p. 17].

Vale abrir as tabelas, porque elas contam uma história menos redonda. Em duas das três perguntas analisadas, o intervalo do efeito do documento estruturado fica todo abaixo de zero: de −1,78 a −0,30 em uma e de −1,84 a −0,31 na outra [@ernst2023, p. 15]. Lido ao pé da letra, quem recebeu a estrutura foi um pouco **pior** nelas. Ao mesmo tempo, mais gente achou o documento estruturado fácil de navegar, 80% contra 55% [@ernst2023, p. 18]. Os autores tratam o conjunto como ausência de padrão consistente. Nossa leitura é mais modesta que qualquer slogan: gostar de um formato e entender melhor com ele são coisas separadas.

No Brasil, Leonardo Barreto comparou dois modos de documentar arquitetura em contexto ágil, o 4+1 e o C4, em uma dissertação da Universidade Federal do Amazonas. O resumo informa que não houve diferença significativa na correção da documentação, e que algumas visões, como a de contexto, foram mais úteis no começo do desenvolvimento [@barreto2024].

Dois estudos, duas comparações de formato, nenhum vencedor. **Pare de discutir o modelo e gaste a energia em quem lê, com que pergunta.** A frase é da aula. O que os estudos dizem é que trocar o formato, sozinho, não mostrou ganho.

## Peça uma resposta, e não uma opinião
"Alguma observação?" é a pior pergunta que se pode fazer a uma leitora. Ela deixa o silêncio parecer concordância. David Parnas descreve o problema sem rodeios em uma aula sobre inspeção de documentos: é mais fácil dizer "ok" do que procurar e relatar um erro sutil, e em grupo as pessoas relaxam, sabendo que outras também estão olhando [@parnas2005, p. 7].

A saída dele tem o nome de **revisão ativa**, desenvolvida nos anos 1980 com David Weiss. Quem escreve lista as propriedades que o documento deveria ter e prepara, para cada pessoa, perguntas que a obrigam a **usar** o texto para responder. Especialistas recebem perguntas da sua especialidade [@parnas2005, p. 6 e 10]. A dificuldade muda de lado: passa a ser de quem pede a revisão, que precisa pensar no que quer saber.

Funciona melhor? O experimento da Lucent dá uma pista indireta. Dividir revisores em equipes pequenas, sozinho, não melhorou nada. Os autores concluem que, se métodos como a revisão ativa forem mais eficazes, a melhora não virá de reorganizar as pessoas, e sim da **técnica de detecção** que elas usam [@porter1997, p. 342]. Em outras palavras: o ganho, se existe, está na pergunta.

| em vez de pedir | peça |
|---|---|
| "veja se a parte de rede está boa" | "a rede cai às 10h05, com 30 pessoas na fila. Escreva o que a portaria faz, usando só o texto" |
| "confira a segurança" | "tente reservar todos os horários de julho sem pagar. O que no documento impede você?" |
| "alguma dúvida sobre os dados?" | "liste os campos que guardaremos de uma visita escolar" |
| "o que acha da alternativa?" | "defenda o aplicativo próprio em três frases" |

Se a pessoa não consegue responder com o texto na mão, o defeito é do texto. Ninguém precisou opinar, e a autora recebeu um fato.

## O que de fato acontece na reunião de revisão
Há duas pesquisas que gravaram, transcreveram e contaram falas.

Patrick D'Astous e colegas filmaram sete reuniões de revisão de documentos de design detalhado em um projeto de 19 semanas, com quatro engenheiros. O método da equipe mandava apontar defeitos e **proibia** discutir soluções. Contaram as trocas sobre o artefato [@dastous2004, p. 21-22 e 33-34 do manuscrito].

```svg alt="Barra dividida em três: 41% entender a mesma coisa, 38% avaliar, 21% criar alternativas" legenda="Trocas de fala sobre o artefato em sete reuniões, segundo D'Astous e colegas. A avaliação, motivo do encontro, ficou em segundo lugar."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><rect x="16.0" y="16" width="147.9" height="52" rx="6" fill="#facc15"/><text x="91" y="49" font-size="18" text-anchor="middle" fill="#0f1419" font-weight="700">41%</text><rect x="166.9" y="16" width="136.8" height="52" rx="6" fill="#6aaeff"/><text x="237" y="49" font-size="18" text-anchor="middle" fill="#0f1419" font-weight="700">38%</text><rect x="306.7" y="16" width="74.3" height="52" rx="6" fill="#c084fc"/><text x="345" y="49" font-size="18" text-anchor="middle" fill="#0f1419" font-weight="700">21%</text><rect x="16" y="87" width="16" height="16" rx="3" fill="#facc15"/><text x="42" y="100" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">entender a mesma coisa</text><text x="42" y="118" font-size="15" text-anchor="start" fill="#b9c5d2">informar, supor, confirmar</text><rect x="16" y="123" width="16" height="16" rx="3" fill="#6aaeff"/><text x="42" y="136" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">avaliar o que está escrito</text><text x="42" y="154" font-size="15" text-anchor="start" fill="#b9c5d2">o motivo oficial da reunião</text><rect x="16" y="159" width="16" height="16" rx="3" fill="#c084fc"/><text x="42" y="172" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">criar alternativas</text><text x="42" y="190" font-size="15" text-anchor="start" fill="#b9c5d2">proibido pelo método da equipe</text></svg>
```

A maior fatia foi gasta em descobrir se todos entendiam a mesma coisa. Os autores chamam isso de **sincronização cognitiva**, e mostram que ela costuma vir antes da avaliação: sem uma imagem comum do que está escrito, não há o que julgar. E a proibição não funcionou. Um quinto das trocas foi para elaborar alternativas, porque dizer "isto é melhor assim" é um jeito de justificar por que algo está ruim. Eles consideram insustentável mandar que revisores não projetem [@dastous2004, p. 34 e 39-40 do manuscrito].

Judith Olson e colegas analisaram dez reuniões de design, em quatro projetos de duas organizações. Só 40% do tempo foi conversa direta sobre o design. Esclarecer ideias, atividade que se mistura às outras, tomou um terço [@olson1992].

As amostras são pequenas e antigas: um projeto em um estudo, quatro no outro. Como dizem a mesma coisa por caminhos separados, dá para tirar três regras práticas:

1. **Sincronize antes.** Leitura em silêncio no começo, ou comentários entregues na véspera. O que se gasta esclarecendo em voz alta com oito pessoas custa oito vezes.
2. **Abra pela compreensão.** A primeira pessoa a falar é uma leitora, contando em um minuto o que entendeu. Se ela errar, o primeiro defeito está achado.
3. **Deixe a alternativa aparecer e corte cedo.** Anote-a, dê a ela uma dona e siga.

## A reunião é necessária?
Votta estudou inspeções no mesmo ambiente industrial e concluiu, em 1993, que as reuniões de coleta de defeitos rendiam menos do que gestores e desenvolvedores acreditavam e custavam muito mais em prazo. Propôs trocá-las por conversas de duas ou três pessoas ou por comentários escritos [@votta1993]. Em um estudo posterior do mesmo grupo, quase um terço dos defeitos apareceu na reunião. Os autores registram o conflito com os 5% do trabalho anterior e levantam uma explicação: Votta olhou para revisões de design, em que as pessoas talvez se preparem mais [@porter1997, p. 342].

Na Lucent alemã, observadores viram poucos defeitos novos surgirem em reunião, embora as pessoas entrevistadas pusessem a busca deles no alto da lista de importância [@laitenberger2001, p. 3 e 7]. A empresa criou uma revisão só por escrito e a restringiu a mudanças pequenas e não críticas em documentos já conhecidos. O motivo é instrutivo: para o resto, ela precisava também do **alinhamento** entre as pessoas [@laitenberger2001, p. 11].

Reunião serve mal para achar e serve bem para combinar. Ache por escrito, combine em voz alta, e marque a reunião só com os pontos em que as respostas escritas discordaram.

# quebre
## Duas histórias de um mesmo tipo de documento
A dúvida escondida na prosa é um defeito do texto. Há um defeito mais fundo, em que o texto está certo, a pessoa certa lê, a objeção certa é feita, e mesmo assim nada muda. Dois padrões de criptografia mostram os dois finais possíveis.

**Primeiro final.** O gerador de números aleatórios chamado Dual EC entrou em uma recomendação do NIST, o órgão de padrões dos Estados Unidos. Esse tipo de gerador é a fonte das chaves secretas: quem prevê a saída dele quebra o resto. Em 2005, pesquisadores apontaram que, se alguém escolhesse de propósito dois parâmetros do algoritmo, poderia prever tudo o que ele gerasse. Em 2006, outros mostraram que a saída tinha um viés e falhava em testes de aleatoriedade [@felten2014, p. 32-33 do PDF].

As duas objeções chegaram a tempo. O padrão foi publicado em 2006. Os parâmetros tinham sido fornecidos pela agência de inteligência do mesmo governo. Em 2013, depois de documentos vazados levantarem a suspeita de uma porta dos fundos, o NIST recomendou não usar mais o algoritmo [@felten2014, p. 32 do PDF].

O órgão pediu uma revisão externa do próprio processo. Edward Felten, professor de Princeton, relata o que ouviu de uma pessoa da casa: eles tinham feito a **pergunta errada**. Perguntaram "achamos que existe uma porta dos fundos?". Deviam ter perguntado "devemos incluir em um padrão algo que **poderia** ter uma?" [@felten2014, p. 33 do PDF]. O relatório lista outras causas: falta de gente, nenhuma pessoa da equipe com especialidade naquele tipo de curva, confiança excessiva em quem tinha a especialidade e um segundo comitê cujo texto foi tomado como pronto [@felten2014, p. 34-35 do PDF].

**Segundo final.** O protocolo TLS protege a conexão entre o navegador e o site. As versões antigas foram desenhadas, publicadas, quebradas e remendadas, muitas vezes. Para a versão 1.3, o grupo responsável adotou outra ordem: analisar **antes** de pôr em uso [@cremers2016, p. 1 do preprint]. Os rascunhos eram públicos e numerados. Cas Cremers, Marko Horvat, Sam Scott e Thyla van der Merwe pegaram o rascunho 10 e o passaram por uma ferramenta de verificação. O núcleo resistiu. Mas uma função prevista para o rascunho seguinte permitiria a um atacante se passar por um cliente. Eles avisaram o grupo, que confirmou não saber que certo campo era indispensável para impedir o ataque [@cremers2016, p. 2 e 14 do preprint]. O padrão final saiu em agosto de 2018, com esse trabalho entre as referências [@rfc8446].

```svg alt="Duas colunas com quatro passos. Dual EC: texto circula, objeção chega, não há prova, retirado em 2013. TLS 1.3: texto circula, objeção chega, grupo confirma e muda, publicado em 2018" legenda="Leia cada coluna de cima para baixo. Os dois primeiros passos são iguais. A diferença nasce no terceiro, na resposta à objeção."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><text x="102" y="26" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">Dual EC</text><rect x="12" y="42" width="180" height="50" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="102" y="63" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">texto circula</text><text x="102" y="83" font-size="15" text-anchor="middle" fill="#b9c5d2">2005</text><path d="M102 93V102" stroke="#94a3b8" stroke-width="2.5"/><path d="M95 101h14l-7 10z" fill="#94a3b8"/><rect x="12" y="112" width="180" height="50" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="102" y="133" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">objeção chega</text><text x="102" y="153" font-size="15" text-anchor="middle" fill="#b9c5d2">dentro do prazo</text><path d="M102 163V172" stroke="#94a3b8" stroke-width="2.5"/><path d="M95 171h14l-7 10z" fill="#94a3b8"/><rect x="12" y="182" width="180" height="50" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="102" y="203" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">“não há prova”</text><text x="102" y="223" font-size="15" text-anchor="middle" fill="#b9c5d2">segue igual</text><path d="M102 233V242" stroke="#94a3b8" stroke-width="2.5"/><path d="M95 241h14l-7 10z" fill="#94a3b8"/><rect x="12" y="252" width="180" height="50" rx="9" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="102" y="273" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">retirado do uso</text><text x="102" y="293" font-size="15" text-anchor="middle" fill="#b9c5d2">2013</text><text x="298" y="26" font-size="16" text-anchor="middle" fill="#34d399" font-weight="700">TLS 1.3</text><rect x="208" y="42" width="180" height="50" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="298" y="63" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">texto circula</text><text x="298" y="83" font-size="15" text-anchor="middle" fill="#b9c5d2">rascunho 10</text><path d="M298 93V102" stroke="#94a3b8" stroke-width="2.5"/><path d="M291 101h14l-7 10z" fill="#94a3b8"/><rect x="208" y="112" width="180" height="50" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="298" y="133" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">objeção chega</text><text x="298" y="153" font-size="15" text-anchor="middle" fill="#b9c5d2">ataque possível</text><path d="M298 163V172" stroke="#94a3b8" stroke-width="2.5"/><path d="M291 171h14l-7 10z" fill="#94a3b8"/><rect x="208" y="182" width="180" height="50" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="298" y="203" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">grupo confirma</text><text x="298" y="223" font-size="15" text-anchor="middle" fill="#b9c5d2">muda o texto</text><path d="M298 233V242" stroke="#94a3b8" stroke-width="2.5"/><path d="M291 241h14l-7 10z" fill="#94a3b8"/><rect x="208" y="252" width="180" height="50" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="298" y="273" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">publicado</text><text x="298" y="293" font-size="15" text-anchor="middle" fill="#b9c5d2">2018</text></svg>
```

| | Dual EC | TLS 1.3 |
|---|---|---|
| a objeção veio antes da publicação? | sim | sim |
| havia quem a entendesse dentro do grupo? | não | sim |
| quem propunha podia vetar a objeção? | na prática, sim | não |
| o que se perguntou | "temos prova de que é ruim?" | "temos prova de que é bom?" |
| quanto custou corrigir | recomendação retirada, confiança perdida | um rascunho novo |

A terceira e a quarta linhas são as que se levam para qualquer equipe. **Um documento de design aberto a comentários, sem alguém obrigado a responder a eles, é uma caixa de sugestões.** E a pergunta com que se julga uma objeção decide o resultado. "Prove que vai dar errado" protege a proposta. "Mostre por que isto não pode acontecer" protege quem vai usar.

::: limite O que estes casos não provam
São casos escolhidos por serem conhecidos. Criptografia tem uma comunidade enorme que quebra coisas de graça, e o seu documento não terá. A leitura das causas do primeiro caso é de um especialista, em relatório individual, com acesso a pessoas e papéis do órgão. E uma análise formal prova propriedades de um modelo do protocolo, e não de cada programa que o implementa.
:::

## Quando o documento vira obrigação: o ETP
O estudo técnico preliminar tem quase tudo o que esta aula pede. O que acontece com ele na prática?

Renata Negrêdo comparou três rodadas de contratação de limpeza do Governo do Distrito Federal, em dissertação no IDP: 2011, sem o estudo; 2017, com o estudo, por boa prática; e 2024, já sob a lei nova [@negredo2025, p. 56]. Do começo do planejamento ao fim da licitação, foram quase 36 meses na primeira, cerca de 27 na segunda e cerca de 15 na terceira. Os ajustes de contrato por erro de dimensionamento, frequentes na primeira, diminuíram [@negredo2025, p. 106-108]. A autora partiu da hipótese de que o documento seria mera formalidade. Concluiu que, em grande parte, a hipótese caiu [@negredo2025, p. 110].

O detalhe fica escondido no meio. Em 2017, o documento já existia e estava mais robusto. A avaliação de alternativas **não estava lá**. Contratar uma empresa foi tomado como única saída possível, sem que se cogitasse fazer com equipe própria, dividir o serviço ou misturar os modelos [@negredo2025, p. 89]. O gênero trouxe levantamento de dados, medida de área, prazo menor. A seção que mais exige coragem foi a que mais demorou.

A própria lei ajuda a explicar. Ela lista treze elementos para o estudo. O quinto é a análise das alternativas possíveis. Logo depois, diz quais são indispensáveis: a necessidade, as quantidades, o valor, a justificativa para dividir ou não a contratação e a conclusão. A análise de alternativas ficou **fora do mínimo**, e pode faltar se houver justificativa [@lei14133, art. 18, §§ 1º e 2º]. Para tecnologia no Executivo federal, a regra é mais exigente. A análise comparativa de soluções é tarefa mínima do estudo, e deve olhar o que outros órgãos fizeram, os modelos de prestação e os custos ao longo da vida útil [@in94, art. 11].

Três rodadas em um governo não provam que o documento causou a melhora. A lei, a equipe e os sistemas também mudaram no período, e os contratos de 2024 mal tinham começado quando a pesquisa terminou [@negredo2025, p. 111-112]. O que o caso permite dizer é útil do mesmo jeito: **um modelo obrigatório melhora primeiro o que se confere de relance.** A frase é nossa. Se você criar um modelo na sua empresa, ponha as alternativas entre os campos que não podem faltar.

## A sala em que uma das pilhas estava errada
Dia 16 de março, quarenta minutos marcados. Na mesa, as sete páginas da rede. Cremilda abre: "li a folha, gostei, podemos aprovar?".

Otacília pergunta: "quem abriu a página 4?". Três mãos em nove. Ela projeta as pilhas e propõe discutir só a amarela. Odilon concorda, aliviado.

Aparício, por vídeo, interrompe. "O número 3 diz que está decidido: cada casa mantém os aparelhos que tem. Decidido por quem? O da serra não conversa com nada. Se eu ficar com ele, vou digitar tudo à mão."

Silêncio. A escolha 3 tinha saído de uma reunião de diretoria. A serra soube agora.

### O que estava em jogo
**Cremilda** tinha prometido às casas que ninguém perderia aparelho. Reabrir parecia quebrar a palavra. **Odilon** via o prazo escorregar: ligar um aparelho antigo não estava na conta das quatro pessoas dele. **Aparício** queria uma coisa pequena e disse uma grande, "decidido por quem?", porque era a primeira vez que alguém o escutava. **Otacília** tinha posto na pilha cinza uma escolha que valia para onze casas e não para doze.

### Três saídas, cada uma com um preço
- **Aprovar as quatro e resolver a serra depois.** A feira ganha o anúncio. A casa 7 entra digitando à mão, que é como as trocas acontecem.
- **Parar tudo até ver os aparelhos das doze casas.** É justo com a serra. Onze casas esperam por uma.
- **Aprovar as quatro para onze casas e abrir uma pergunta sobre a sétima.** Ninguém para. A serra fica por último, e isso precisa ser dito em voz alta.

Escolheram a terceira. O registro da reunião coube em quatro linhas:

*Aprovadas as escolhas 7, 11, 12 e 15 para onze casas. A escolha 3 sai de "já decidido": não valia para a serra. Insumo 6: como ligar o aparelho da casa 7. Entrega: Aparício e Odilon, até 30 de março. Até lá, a casa 7 segue como hoje.*

**Quem ganhou.** As agricultoras das onze casas, com laudo mais cedo. **Quem perdeu.** A serra, que espera, e as agricultoras dela, que não estavam na sala. Também perderam as casas que tinham numeração própria e a sabiam de cor. **O que ninguém previu.** Ao visitar a serra, Odilon viu que cinco das sete trocas do ano tinham acontecido **antes** da bancada, com o pacote ainda sem código. A escolha 7, aprovada naquela sala, estava errada. O que se fez com ela está em [aula:versaodesign].

Repare no que a prática fez e no que não fez. As pilhas não impediram o erro. Elas o deixaram com número, à vista, e por isso Aparício conseguiu apontar para ele em uma frase. No rascunho em prosa, ele teria dito "não gostei".

**Em uma frase:** a pilha não garante que você acertou; ela garante que alguém consegue dizer onde você errou.

## Comentário não é voto, e silêncio não é acordo
Quando um documento fica aberto, quem aparece? A agência de vigilância sanitária brasileira abre suas propostas de norma a consulta pública há mais de vinte anos, e isso permite responder com dados.

Sandra Alves comparou, em 11 consultas da Anvisa sobre serviços de saúde, entre 2000 e 2006, o texto proposto, cada sugestão recebida e a norma final. Pessoas físicas enviaram o maior número de sugestões, 437, e tiveram 29% aceitas. Empresas sujeitas à regulação enviaram 135 e tiveram 19% [@alves2008, p. 215 e 221]. Visto assim, o processo parece aberto a quem não tem poder.

Telma Caldeira, em tese também na Universidade de Brasília, reuniu a pesquisa posterior, e o quadro muda conforme o assunto. Na norma sobre propaganda de medicamentos, ela relata o achado de Nascimento e Paula: indústria, publicitários e varejo influenciaram mais, enquanto entidades científicas, de ensino e de profissionais de saúde não viram nenhuma proposta contemplada [@caldeira2024, p. 129-130].

Os dois retratos podem ser verdadeiros. Consulta técnica sobre banco de tecidos atrai quem trabalha com isso. Consulta que mexe com o faturamento de um setor atrai o setor. **A pergunta útil é "quem tinha mais a perder, e essa pessoa respondeu?"**, e não "quantos comentaram?".

Há um caso que mostra o risco de contar cabeças. Em 2015, a agência propôs banir um agrotóxico. Até o penúltimo dia, 1.663 participações, 82% contra o banimento. Nas últimas horas, uma apresentadora pediu aos seguidores que votassem. O total foi a 13.114, e 82% passaram a ser **a favor** [@caldeira2024, p. 104]. O risco do produto para a saúde era o mesmo na véspera e no dia seguinte. Se a decisão fosse por contagem, teria virado duas vezes por motivos que não estavam no documento.

Daí saem três regras para qualquer documento aberto, na empresa ou na praça:

1. **Diga antes que comentário não é voto.** Decide uma pessoa nomeada, com base nos motivos.
2. **Responda por escrito a cada objeção**, com "aceita", "recusada porque" ou "vira questão aberta". A Anvisa padronizou relatórios de análise das contribuições a partir de 2008, e a cobrança por respostas aparece em toda a literatura que Caldeira revisa [@caldeira2024, p. 96 e 106].
3. **Procure quem não apareceu.** Silêncio de quem será afetado é um dado que falta, e não uma aprovação.

O regulamento do Pix é um exemplo brasileiro em que dá para ver as respostas. A minuta foi a consulta pública em abril de 2020. O voto que aprovou o texto final, em agosto, conta o que mudou e por quê. A proposta obrigava os bancos a oferecer o Pix por celular também para empresas. As contribuições disseram que, para esse público, o celular é ruim de usar. A regra passou a pedir o principal canal digital de cada instituição [@bcb217, p. 1 e 3]. O mesmo documento registra acréscimos sobre risco de fraude e sobre solução de disputas, vindos de contribuições [@bcb217, p. 8]. Qualquer pessoa pode ler a proposta, a objeção e a decisão. É um padrão alto e copiável.

## Uma revisão aprovada não é uma prova
Na Lucent de Nuremberg, uma análise de causas encontrou deficiências de revisão ligadas a 66% dos defeitos examinados e a 73% do esforço de correção [@laitenberger2001, p. 1]. Havia processo, moderadores, atas e gente experiente. O que faltava eram coisas de execução: revisão incompleta, preparo insuficiente.

O dado merece um cuidado. Ele olha os defeitos que **escaparam**. Todo defeito que escapa passou, por definição, por uma revisão que não o pegou. O percentual não diz quantos foram pegos a tempo.

Existe na ciência uma versão desse problema, com uma solução elegante. Um artigo costuma ser avaliado depois que o estudo terminou, quando já não dá para mudar o método. Algumas revistas criaram o **relato registrado**: a revisão acontece sobre o plano, antes dos dados, e a decisão de publicar vale qualquer que seja o resultado. Anne Scheel, Mitchell Schijen e Daniël Lakens compararam 71 desses relatos com 152 artigos comuns de psicologia. A primeira hipótese deu certo em 96% dos comuns e em 44% dos registrados [@scheel2021]. Os autores são cautelosos sobre a causa e apontam como explicação plausível a redução de vieses.

A semelhança com o documento de design é direta. **Rever antes só vale se o resultado da revisão puder ser "não".** Uma equipe que nunca abandonou um documento, em dezenas, tem um processo do tipo 96%. Ou só escreve o que já decidiu, ou ninguém tem coragem de dizer. O número saudável não é conhecido. Zero não é.

## Uma máquina lê e escreve o documento
Três estudos recentes ajudam a separar promessa de uso.

**Avaliar.** No Instituto Fraunhofer, modelos de linguagem deram notas a 25 afirmações sobre a documentação de arquitetura de dois projetos, e as notas foram comparadas às de dois arquitetos. No projeto bem documentado, o desvio médio foi de 27%. No mal documentado, de 43%, sem relação aparente com as notas humanas, e com respostas que mudavam de uma execução para outra [@elberzhager2026, p. 10 e 13-14]. O estudo é minúsculo. O alerta é lógico: **a ferramenta foi pior justamente onde a ajuda faria mais falta.**

**Conferir.** Takasaburo Fukuda e colegas organizaram onze perspectivas de revisão de documentos de design e separaram as que um modelo de uso geral consegue assumir das que exigem conhecimento especializado. Nos testes com documentos de um processo real, o modelo ajudou a achar inconsistências entre itens e descrições de documentos diferentes [@fukuda2025]. É um trabalho cansativo, em que gente erra, e sobra atenção humana para o resto.

**Construir a partir dele.** Cezar Sas e colegas inverteram a pergunta. Recuperaram, com modelos, a intenção, os requisitos e a arquitetura de bibliotecas existentes. Depois pediram a um agente que reconstruísse 29 delas, às vezes só com a intenção, às vezes com tudo. Ter os requisitos e a arquitetura não mudou de forma significativa os testes aprovados: 33,7% contra 35,8%. Mudou a **forma**: a estrutura de módulos ficou mais parecida com a original, de 0,54 para 0,63 em uma medida que vai até 1 [@sas2026, p. 1 e 7]. O documento carregava desenho que os testes não enxergam. Outro achado do mesmo estudo serve a quem escreve à mão: segundo o avaliador automático usado, o gerador mais conciso fez os melhores documentos [@sas2026, p. 7].

O que nenhum dos três mede é o serviço de pensar. Se a ilusão de profundidade só cai quando a pessoa tenta explicar, um documento escrito pela máquina e aprovado por alguém deixa a ilusão de pé, agora com formatação impecável. Isso é inferência da aula, e um dos problemas em aberto da última parte.

Um uso evita o problema: escreva você o rascunho e peça à máquina que **pergunte**. "Que situação de erro este texto não cobre?" "Que afirmação aqui não tem número?" Quem responde continua sendo quem vai manter o sistema.

## Quem perde quando o texto manda
Uma cultura de documentos distribui poder, e convém olhar para quem fica sem.

**Quem escreve com dificuldade.** Pessoas que trabalham em uma língua que não é a sua, com dislexia, ou formadas fora do ambiente em que aquele gênero é comum, pagam mais caro por página. A carta da Amazon oferece um atenuante curioso: a habilidade de escrever pode estar **na equipe**, e não em cada pessoa [@bezos2017]. Aceite rascunho em tópicos, áudio transcrito, desenho comentado e escrita em dupla. Avalie a ideia, e não a frase.

**Quem fala pouco.** Aqui a cultura do texto costuma ajudar. O comentário escrito dá o mesmo espaço a quem pensa devagar e a quem interrompe. A ajuda some se a decisão continuar saindo na reunião, para quem estava nela.

**Quem está embaixo.** Parnas lista, entre as razões por que revisões comuns falham, que a presença da chefia silencia a crítica e que qualquer pessoa evita constrangimento ficando calada [@parnas2005, p. 6]. Um comentário por escrito, com nome, em um arquivo que a diretora lê, pode intimidar tanto quanto a reunião. Permita objeções entregues por meio de outra pessoa.

**Quem usa e não lê.** Caldeira aponta, no caso das consultas, a fragilidade em reduzir a assimetria entre os participantes, a começar pela linguagem [@caldeira2024, p. i-ii]. A equipe da portaria não vai comentar um documento de 15 páginas com três diagramas. A página que ela precisa ler é outra: "assim será o seu sábado". Se ninguém a escreveu, a portaria não foi consultada.

## Quando não escrever
- **Não há escolha.** A lei, o contrato ou a física já decidiram. Registre em uma linha.
- **Voltar é barato.** Se desfazer custa um dia, faça e olhe. A régua está em [aula:decisao].
- **O que falta saber só se aprende construindo.** Barry Boehm, Terence Gray e Thomas Seewaldt deram o mesmo produto pequeno a sete equipes. Quatro especificaram antes, três fizeram protótipo. As de protótipo chegaram a um desempenho parecido, com cerca de 40% menos código e 45% menos esforço, e produtos mais agradáveis de usar. As que especificaram fizeram um software mais coerente e mais fácil de integrar [@boehm1984]. Se a dúvida é de uso, o protótipo responde melhor. Se é de encaixe entre partes, o texto.
- **A decisão já foi tomada em outro lugar.** Um documento feito para legitimar gasta a boa vontade de quem revisa, e a próxima revisão será pior.
- **Para avaliar pessoas.** Contar documentos por pessoa produz documentos.

# agora
## O documento do museu, completo
**Agenda única de visitas. Documento de design.** Autoria: Lia. Situação: em discussão, versão de 8 de março. Decide: Rosa, coordenação de visitas, em 15 de março.

**Pedido.** Peço a aprovação para construir uma agenda única, usada pelo site e pela portaria, até 10 de maio. Custa seis semanas de duas pessoas. Piora: a portaria deixa o caderno e passa a depender de rede.

**Hoje.** Aos sábados, a espera chega a 40 minutos, medidos pela portaria em quatro sábados de fevereiro. O site mostra horários e não vende. A portaria controla os grupos em um caderno, e só Marlene e Ivo leem as cores. Metade do público compra na porta.

**Objetivo.** Espera abaixo de 15 minutos aos sábados, medida do mesmo jeito em junho. **Fora:** venda de lembranças; cadastro de visitantes.

**Proposta.** Uma lista de horários com vagas. Site e portaria consultam e reservam na mesma lista. Uma reserva segura a vaga por 10 minutos, até o pagamento. Toda manhã, às 8h, a portaria recebe impressa a lista do dia.

**Quando dá errado.** *Rede fora:* a portaria usa a lista impressa e aceita só quem está nela, mais 10 pessoas por horário, reservadas para isso. *Dois pedidos para a última vaga:* o segundo recebe "esgotou" e a sugestão do horário seguinte. *Grupo que não vem:* a vaga é liberada depois de 15 minutos.

**Recusadas.** *Agenda só no site.* Pronta em três semanas. Recusada porque metade do público compra na porta. *Aplicativo próprio.* Permitiria lembretes. Recusada porque a visita é anual; volta à mesa se houver assinatura mensal. *Senha com horário às 9h.* Custa quase nada. Recusada como solução, e adotada como plano B se a estreia atrasar. *Não fazer nada.* Mantém a fila e a dependência de duas pessoas.

**Assuntos que atravessam.** *Dados:* nome e contato de quem reserva, apagados 30 dias depois da visita; de crianças, só o número. *Acessibilidade:* compra pelo teclado e com leitor de tela; quem não tem celular compra na porta. *Operação:* Caio cuida de segunda a sexta; aos sábados, vale a lista impressa. *Retirada:* a agenda sai em planilha a qualquer momento.

**Em aberto.** (1) Quem pode cancelar um grupo? Rosa, até dia 20. Não impede nada. Sem resposta: só a coordenação. (2) As 10 vagas de reserva para falta de rede são suficientes? Marlene, até dia 30. Impede a estreia. Sem resposta: 15.

São cerca de 370 palavras, com números inventados. Repare no que elas permitem: discordar de cada parágrafo sem precisar adivinhar o que a equipe pensou.

## O documento da rede, página por página
O documento do museu cabia em uma página. O da rede tem sete, e cada uma responde a uma pergunta. Leia só os títulos em negrito: eles contam o documento. Os números são inventados.

**Página 1. Peço quatro decisões até 16 de março, e a feira pode anunciar o laudo novo.** Um registro único da amostra para a rede. Custa quatro pessoas por onze semanas. Piora: cada casa perde a numeração própria. Ficha de leitura: escreveu a principal; decide a diretora de operações; revisam a bancada da serra (página 2) e a pessoa de dados pessoais (página 5); estado: em discussão. Nada se pede às outras dez casas agora.

**Página 2. O laudo leva 19 dias, e 11 deles são de espera entre mesas.** Medido em fevereiro, em 240 laudos das doze casas, pela equipe do programa. Sete trocas de amostra em doze meses, contadas nas reclamações. Trocas que ninguém percebeu não entram na conta.

**Página 3. Uma peça nova entre quatro que já existem.** A figura do todo. Continua igual: o balcão, os aparelhos, a assinatura do laudo e o papel que a agricultora leva para casa.

**Página 4. São 18 escolhas, e só quatro são deste desenho.** (7) O código da amostra nasce na bancada, com o número da casa na frente. (11) O laudo sai do registro, e não da planilha. (12) Laudos antigos ficam em papel, sem digitação. (15) As casas entram em duas levas. Cada uma traz a opção recusada e o que ela tinha de bom.

**Página 5. Das 23 perguntas, cinco ainda dependem de alguém.** A tabela traz quem entrega, até quando e o que vale até chegar. Exemplo: lista de aparelhos; as casas, até 20 de março; sem ela, a casa não entra na primeira leva.

**Página 6. Três coisas quebram, e cada uma tem quem aja.** Cai a rede; chega pacote sem nome; dois laudos saem para a mesma terra. Ao lado, a pessoa de cada casa que responde.

**Página 7. Fica em espera a recomendação automática.** Desde 9 de março. Acorda com 30 pedidos à mão em um mês, ou com um laudo errado por conta feita à mão.

*Quem ocupa cada papel hoje: principal, Otacília; diretora, Cremilda; gerente, Odilon; bancada da serra, Aparício; dados pessoais, Custódia.*

Não há prazo de tarefa em página nenhuma. As datas são de decisões, de retratos e de insumos. O calendário da obra mora no plano, com um caminho para ele. Assim, o atraso da terceira semana não envelhece o desenho. O preço é que quem pergunta "quando?" abre outra página.

Os títulos dizem o achado de propósito. Em aulas de geociências em que Michael Alley e colegas trocaram títulos curtos por frases completas, os acertos ficaram em 79%, contra 69% [@alley2006]. São slides de aula, e não documentos de arquitetura; as turmas comparadas eram de anos diferentes, e em duas das quinze perguntas a frase completa foi pior. O ganho que a autora vê é outro, e ela não o mediu: lidos em sequência, os títulos revelam quando duas páginas se contradizem.

## A folha executiva sai do documento, e nunca o contrário
Cremilda leva um celular para a feira. Ela precisa de uma folha. A tentação é escrever outra coisa, mais bonita. Em duas semanas haverá dois documentos.

```svg alt="Sete páginas do documento à esquerda; quatro delas mandam uma linha para a folha executiva à direita" legenda="Quatro páginas alimentam a folha, e três não. Todas as setas saem do documento. Nenhuma volta."
<svg viewBox="0 0 400 326" font-family="system-ui"><rect width="400" height="326" fill="#0f1419"/><rect x="12" y="14" width="170" height="268" rx="10" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><g transform="translate(24 24) scale(1.1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="60" y="43" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Documento</text><text x="200" y="312" font-size="15" text-anchor="middle" fill="#6aaeff">corrija sempre aqui, à esquerda</text><rect x="262" y="58" width="126" height="204" rx="10" fill="#3a3214" stroke="#facc15" stroke-width="2"/><g transform="translate(272 66) scale(1.0)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 5h-2a2 2 0 0 0 -2 2v12a2 2 0 0 0 2 2h5.697" /><path d="M18 14v4h4" /><path d="M18 11v-4a2 2 0 0 0 -2 -2h-2" /><path d="M8 5a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2" /><path d="M14 18a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M8 11h4" /><path d="M8 15h3" /></g><text x="302" y="84" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Folha</text><rect x="24" y="62" width="146" height="25" rx="5" fill="#24466f"/><text x="34" y="80" font-size="15" text-anchor="start" fill="#e6edf3">1 pedido</text><path d="M170 74H232V112H252" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M262 112l-11 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-0.0s" repeatCount="indefinite" path="M170 74H232V112H252"/></circle><text x="270" y="117" font-size="15" text-anchor="start" fill="#e6edf3">o que peço</text><rect x="24" y="93" width="146" height="25" rx="5" fill="#24466f"/><text x="34" y="111" font-size="15" text-anchor="start" fill="#e6edf3">2 hoje</text><path d="M170 105H220V150H252" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M262 150l-11 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-0.6s" repeatCount="indefinite" path="M170 105H220V150H252"/></circle><text x="270" y="155" font-size="15" text-anchor="start" fill="#e6edf3">19 dias</text><rect x="24" y="124" width="146" height="25" rx="5" fill="#22303f"/><text x="34" y="142" font-size="15" text-anchor="start" fill="#a9b7c6">3 o todo</text><rect x="24" y="155" width="146" height="25" rx="5" fill="#24466f"/><text x="34" y="173" font-size="15" text-anchor="start" fill="#e6edf3">4 escolhas</text><path d="M170 167H208V188H252" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M262 188l-11 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-1.2s" repeatCount="indefinite" path="M170 167H208V188H252"/></circle><text x="270" y="193" font-size="15" text-anchor="start" fill="#e6edf3">4 decisões</text><rect x="24" y="186" width="146" height="25" rx="5" fill="#22303f"/><text x="34" y="204" font-size="15" text-anchor="start" fill="#a9b7c6">5 perguntas</text><rect x="24" y="217" width="146" height="25" rx="5" fill="#24466f"/><text x="34" y="235" font-size="15" text-anchor="start" fill="#e6edf3">6 falhas</text><path d="M170 229H196V226H252" fill="none" stroke="#facc15" stroke-width="2.5"/><path d="M262 226l-11 -6v12z" fill="#facc15"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" begin="-1.7999999999999998s" repeatCount="indefinite" path="M170 229H196V226H252"/></circle><text x="270" y="231" font-size="15" text-anchor="start" fill="#e6edf3">o que piora</text><rect x="24" y="248" width="146" height="25" rx="5" fill="#22303f"/><text x="34" y="266" font-size="15" text-anchor="start" fill="#a9b7c6">7 em espera</text></svg>
```

A folha é um **recorte**. Cada linha tem endereço no documento.

| linha da folha | página |
|---|---|
| Peço quatro decisões até 16 de março. | 1 |
| Hoje o laudo leva 19 dias; em um ano, sete saíram com a terra de outra pessoa. | 2 |
| Decidir: código na bancada; laudo a partir do registro; antigos ficam em papel; duas levas. | 4 |
| Piora: as casas perdem a numeração própria; se a rede cai, a bancada para. | 1 e 6 |
| *Recorte da versão 1, de 9 de março. Se divergir, vale o documento.* | rodapé |

São menos de cem palavras. O método tem três passos. **Marque** no documento, com um sinal, as frases que mudariam a decisão da diretora. **Copie** as marcadas, sem reescrever o número. **Leia** a folha a alguém de fora e veja se a pessoa sabe dizer o que se pede.

O terceiro passo costuma mandar a autora de volta ao documento. Se a frase não funciona na folha, ela também não funcionava na página 2. **Conserte lá e copie de novo.** O que acontece quando alguém corrige só a folha está contado em [aula:doisdesenhos], com uma presidente que anunciou uma data errada.

**Quando não usar.** Se quem decide vai mesmo ler as sete páginas, a folha é trabalho dobrado. Pergunte.

## As mesmas sete páginas, em branco
Copie, preencha e apague o que não servir. Uma página vazia, com o motivo, é melhor do que uma página enfeitada.

```text
PÁGINA 1. Peço ______ até ______ , e isso permite ______ .
  Custa ______ . Piora ______ para ______ .
  Escreveu (papel): ______   Decide: ______   Estado: ______
  Revisa: ______ (página __ ), ______ (página __ )
  Nada se pede agora a: ______

PÁGINA 2. Hoje, ______ (número).
  Medido em ______ , por ______ . Não entra na conta: ______

PÁGINA 3. __ peças novas entre __ que já existem.
  [figura do todo]   Continua igual: ______

PÁGINA 4. São __ escolhas, e __ são deste desenho.
  Já decidido (quem, quando): ______
  Uma regra decide (qual): ______
  Decide-se aqui: nº __ . Opção recusada: ______ . Tinha de bom: ______
  Posto de lado: ______ . Voltaria se: ______

PÁGINA 5. Das __ perguntas, __ ainda dependem de alguém.
  Registro __ + regra __ + insumo __ + outro desenho __ = __
  Insumo: ______ | entrega: ______ | até: ______ | até lá vale: ______

PÁGINA 6. __ coisas quebram, e cada uma tem quem aja.
  Acontece: ______ | resposta: ______ | quem age: ______

PÁGINA 7. Em espera: ______ , desde ______ .
  Acorda se: ______ (número e período). Quem conta: ______

Papéis hoje: ______
```

## Três cadeiras diante da mesma página
A página 5 diz que cinco respostas dependem de outras pessoas. As três cadeiras leem a mesma linha e fazem coisas diferentes.

| cadeira | o que faz | o que não faz pela outra |
|---|---|---|
| **principal** (Otacília) | garante que a pergunta existe, tem dono e não some; vai ver a serra | não promete a data da obra, nem distribui as horas das pessoas de Odilon |
| **gerente** (Odilon) | põe os insumos no plano, protege as quatro pessoas, avisa cedo se um não vem | não troca uma escolha do desenho para caber no prazo sem levá-la de volta |
| **diretora** (Cremilda) | escolhe entre as opções, sustenta a perda diante das casas, cobra quem deve insumo | não reescreve a solução na sala, nem anuncia antes do sim |

A confusão mais comum desce um degrau. A diretora desenha, a principal gerencia tarefas, e a gerente decide arquitetura por falta de alguém que decida. Cada uma faz isso por boa vontade. No fim, ninguém faz o trabalho da própria cadeira.

**Um degrau acima.** Se a serra só soube da escolha 3 dentro da sala, o defeito não é da página. Uma diretora pergunta que caminho as decisões dela percorrem até a décima segunda casa.

## O que a IA faz neste documento, e o que ela não assina
Escreva você a primeira versão. A parte sobre a máquina que lê e escreve, mais acima, explica por quê. Depois disso, há quatro serviços bons.

| serviço | o pedido | como se confere |
|---|---|---|
| achar | "liste toda frase com *a definir*, *em breve* ou número sem fonte" | abra três da lista e procure uma que ela perdeu |
| comparar | "cada linha da folha existe no documento? mostre a frase dos dois lados" | leia os pares; o que não tem par sai da folha |
| rascunhar | "transforme as 23 notas em pergunta, dono, prazo e efeito; deixe em branco o que não está escrito" | conte: entraram 23, saíram 23? |
| contradizer | "aqui estão o problema, os limites e os fatos; desenhe do zero" | **não mostre a sua solução**; compare as duas depois |

O último é o que a autora mais usa em decisão cara. Todo mundo que leu o rascunho já está preso a ele, inclusive quem escreveu. Steven Dow e colegas viram algo próximo com pessoas: quem criou vários anúncios em paralelo, antes de ouvir crítica, chegou a resultados melhores e mais variados do que quem refinou um por vez [@dow2010]. Eram iniciantes, fazendo anúncios. A passagem para arquitetura é nossa. E dois modelos iguais podem errar juntos: coincidência entre eles não é prova.

Motivo escrito por máquina pede um cuidado próprio. Em cem problemas de arquitetura, cinco modelos geraram justificativas. A maior parte dos argumentos que especialistas não tinham citado era útil, e entre 1,6% e 3,2% podia enganar [@zhou2025]. É pouco, e vem com a mesma fluência do resto.

**O que a pessoa decide e assina:** em que pilha cada escolha fica, o que piora e para quem, quem não foi ouvido, e a frase do pedido. Nenhuma máquina sabia que a serra tinha ficado de fora. Aparício sabia.

## Um roteiro de quatro horas para a próxima semana
1. **Segunda, 45 minutos.** Escolha um documento seu em andamento. Numere as escolhas e ponha cada uma em uma pilha. Marque as "já decididas" cuja data você não acha.
2. **Terça, 60 minutos.** Junte as perguntas de mensagens e margens. Dê a cada uma um dos quatro destinos. Some.
3. **Terça, 15 minutos.** Escreva a linha "nada se pede agora a". Mande a essas pessoas.
4. **Quarta, 40 minutos.** Converse com quem mais aparece nas perguntas e ainda não foi chamado. Pergunte o que a página 2 conta errado.
5. **Quinta, 45 minutos.** Reescreva os títulos como achados. Leia só os títulos em voz alta.
6. **Sexta, 35 minutos.** Recorte a folha. Leia para alguém de fora e conserte **o documento**.

São quatro horas. Se só houver uma, faça a segunda-feira e a linha do item 3.

## Duas semanas, do rascunho à decisão
1. **Dia 1.** Escreva só as perguntas e o parágrafo "hoje". Se o "hoje" não sair, visite quem usa o sistema antes de propor qualquer coisa.
2. **Dias 2 e 3.** Escreva a proposta e tente explicar três situações de erro. Cada frase que travar vira questão aberta.
3. **Dia 3.** Mostre a uma pessoa de confiança, com os defeitos à vista. Conserte a estrutura, e não a prosa.
4. **Dia 4.** Escolha duas ou três leitoras com conhecimentos diferentes e uma pessoa por time afetado. Escreva uma pergunta para cada uma, que só se responda com o texto.
5. **Dias 5 a 8.** Leitura em paralelo, por escrito. Responda a cada comentário com "aceito", "recusado porque" ou "vira questão aberta".
6. **Dia 9.** Procure quem não respondeu. Pergunte o que quebraria no lugar dessa pessoa.
7. **Dia 10.** Reunião de 40 minutos, só com os pontos em que houve discordância. Os cinco primeiros são de uma leitora contando o que entendeu.
8. **Na data marcada.** A pessoa nomeada decide: construir, refazer ou abandonar. Os três são resultados bons.
9. **Depois.** Cada escolha cara vira um ADR. O plano sai das partes que restaram. Marque o dia de conferir o número prometido em "objetivo".

## A folha de quem lê
Os tipos de falha contados por Tang e Lau viram um roteiro de leitura. Leve esta folha para a próxima revisão. Ela cabe em um cartão.

| falha | pergunta para fazer ao texto |
|---|---|
| contexto ausente | que limite do que já usamos muda esta escolha? |
| consequência ignorada | o que piora, para quem, e quem descobre primeiro? |
| necessidade e solução em conflito | que situação prometida o desenho não atende? |
| problema ausente | se eu apagar esta peça, que problema volta? |
| soluções em conflito | duas partes deste texto podem ser verdade ao mesmo tempo? |
| necessidade ausente | que condição todos sabem e ninguém escreveu? |
| falta de alternativa | o que mais resolveria, pior e mais barato? |
| necessidades em conflito | que dois pedidos se atrapalham? |

## Exercícios
::: exercicio 1. A nota antes e depois
Escolha um sistema que você ajudou a construir. Dê uma nota de 1 a 7 para o quanto entende o que acontece quando ele perde uma dependência importante. Escreva, em 15 minutos, a explicação passo a passo, sem consultar nada. Dê a nota de novo. O que fazer com a diferença?
:::

::: solucao
Se a nota caiu, você repetiu em casa o efeito de Rozenblit e Keil. O valor está nas frases que travaram: cada uma é uma questão aberta que já existia. Escreva-as com pessoa e prazo.

Se a nota não caiu, há duas leituras. Você entende mesmo, e outra pessoa consegue prever o comportamento lendo seu texto; peça a alguém que tente. Ou você escreveu procedimento, "primeiro reinicia, depois confere", e pulou a causa. Procure a palavra "porque". Se não houver nenhuma, refaça.

Uma pessoa e uma tentativa não provam nada sobre o efeito. O exercício serve para achar lacunas, e não para medir você.
:::

::: exercicio 2. Reescreva o pedido de revisão
Uma colega manda: "Pessoal, segue o documento do novo cadastro. Comentários até sexta!". O documento tem 18 páginas e foi para 14 pessoas. Reescreva o convite.
:::

::: solucao
Uma versão boa separa as pessoas pelo motivo e dá a cada uma uma tarefa que exige o texto:

"**Ana e Bruno**, por favor respondam por escrito até sexta. Ana: um usuário muda de sobrenome no meio de um pagamento; usando as páginas 6 a 9, diga que nome aparece no recibo. Bruno: liste as tabelas que o relatório de vendas deixa de encontrar. **Carla (atendimento) e Davi (cobrança)**: o que quebra do seu lado se o cadastro ficar uma hora fora? **Os outros dez**: é informação; não precisam responder. Decide a Elisa, na segunda. Silêncio da Ana ou do Bruno adia a decisão; silêncio dos demais não."

O convite ficou mais longo e o trabalho total, menor. Repare na última frase: ela diz o que o silêncio significa **antes** de ele acontecer.
:::

::: exercicio 3. Segura ou segue?
Use $v = 1$ e $c = 1$, em dias. Dúvida A: resposta em 2 dias, chance de 30% de contrariar, perde-se metade do trabalho, custo fixo de 4 dias. Dúvida B: resposta em 15 dias, chance de 60%, perde-se tudo o que foi feito, custo fixo de 2. Dúvida C: resposta em 15 dias, chance de 60%, perde-se um décimo, custo fixo de 20. Qual segura o começo? Que conduta melhor que "segurar" você tentaria em C?
:::

::: solucao
**A.** Começar custa $0{,}3 \times (0{,}5 \times 2 + 4) = 1{,}5$. Esperar custa 2. Segue, por pouco. O limite é $1{,}2 / 0{,}85 \approx 1{,}4$ dia.

**B.** Começar custa $0{,}6 \times (15 + 2) = 10{,}2$. Esperar custa 15. Segue, embora se perca tudo quando dá errado. O limite é $1{,}2 / 0{,}4 = 3$ dias. A intuição costuma protestar aqui, porque imagina a perda e esquece que ela só vem em 6 de cada 10 vezes, contra 15 dias certos.

**C.** Começar custa $0{,}6 \times (1{,}5 + 20) = 12{,}9$. Esperar custa 15. Segue também, com pequena vantagem. O limite é $12 / 0{,}94 \approx 12{,}8$ dias.

Nas três a conta manda seguir, e em C isso é desconfortável: 12 dos 12,9 vêm do custo fixo. É sinal de que a melhor conduta não é nenhuma das duas. Procure o que cria o valor fixo de 20 e adie só isso. Se são dados gravados em formato definitivo, grave em formato provisório até a resposta chegar. Se a perda cair em gente de fora, ignore a conta e segure.
:::

::: exercicio 4. Quem respondeu?
Um documento sobre mudar o horário de corte de pagamentos ficou aberto por dez dias. Vieram 22 comentários: 15 da engenharia, 6 de produto e 1 da operação noturna, que diz "isso muda nosso turno". A autora escreve: "ampla participação, maioria favorável". Critique em até cinco frases e diga o próximo passo.
:::

::: solucao
A contagem mede quem tem tempo e hábito de comentar, e não quem será afetado. O comentário da operação é um só e descreve a única consequência que cai sobre a vida de alguém. "Maioria favorável" trata comentário como voto, e ninguém combinou isso antes. O próximo passo é conversar com o turno da noite, com uma pergunta concreta: "conte o que muda às 23 h". A resposta entra no texto como consequência, com nome da área, e pode mudar a proposta, o prazo ou a compensação.

Erro comum: concluir que a mudança deve parar porque a operação reclamou. Não sabemos ainda. O defeito está em decidir sem saber.
:::

::: exercicio 5. Qualificação: o documento que todos aprovaram
**O caso, fictício.** A Rede Umbuzeiro tem 40 postos de saúde e quer um prontuário único. O documento de design tem 34 páginas. Você foi chamada para dizer à secretária, em uma página, se ele está pronto para virar obra. O que você recebeu:

1. O resumo pede "alinhamento com a visão de saúde digital".
2. A situação atual cita "retrabalho elevado". Um anexo, na página 31, traz a única medida: enfermeiras digitam os mesmos dados em dois sistemas, 50 minutos por dia, em **três** postos visitados.
3. Há uma alternativa recusada: "manter o papel, inviável".
4. "Em aberto: nenhuma questão pendente."
5. Vinte e seis pessoas aprovaram na ferramenta, em um intervalo de 40 minutos, na sexta-feira às 17h.
6. Um comentário marcado como resolvido, sem resposta: "e os 9 postos sem internet estável?".
7. Um fornecedor já fez uma apresentação do produto que o documento descreve, e o desenho da página 12 tem os nomes de tela dele.
8. A equipe técnica é boa, e as páginas 14 a 28, sobre integração, são sólidas.

Escreva a resposta à secretária. Há mais de uma conclusão defensável.
:::

::: solucao
**O que os dados permitem dizer.** O item 6 é o achado central. Nove de 40 postos, mais de um quinto, podem não conseguir usar o sistema. Alguém viu, e a objeção foi fechada sem motivo. É a história do Dual EC em escala pequena. O item 4 é desmentido pelo 6: existe ao menos uma questão aberta, sem dona.

**O que não permitem.** Vinte e seis aprovações em 40 minutos não mostram má-fé. Mostram que ninguém leu 34 páginas naquele intervalo. Pode ter havido leitura antes; é preciso perguntar. O item 7 é um sinal, e não uma prova: talvez o fornecedor só tenha cedido imagens. A pergunta honesta é "que outras soluções foram vistas, e onde está a comparação?". Em órgão público, a comparação tem regra própria, e a área de contratações e o jurídico entram aqui. Os 50 minutos vêm de três postos; podem valer para os 40, ou não.

**O que está bom.** As páginas 14 a 28 devem ser elogiadas e preservadas. Quem escreveu sabe o que faz. O defeito está antes delas: a equipe resolveu bem um problema que o texto ainda não provou ser o certo.

**Uma resposta possível.** "Secretária, recomendo não aprovar hoje e reapresentar em três semanas. A parte técnica é sólida. Faltam três coisas que mudam a decisão. Primeira: 9 dos 40 postos não têm internet estável, e o texto não diz como atenderão. Segunda: a medida do problema vem de três postos; peço uma semana para medir em dez, incluindo os de pior conexão. Terceira: só foi comparada a permanência no papel; precisamos de ao menos duas opções reais, entre elas ligar os dois sistemas que já existem, o que atacaria os 50 minutos de digitação dupla. Enquanto isso, a equipe pode avançar na integração, que serve a qualquer das opções."

**Outra resposta defensável** é aprovar por etapas: autorizar já a construção para os 31 postos com conexão, com a condição de que o desenho para os outros 9 seja aprovado antes da estreia em qualquer lugar. Ela ganha tempo e corre um risco sério: o caso difícil vira exceção eterna, e os nove postos costumam ser os que atendem quem mora mais longe.

**Correção, de 0 a 10.** Achar o comentário fechado sem resposta e pô-lo no centro (2). Não acusar as 26 pessoas nem o fornecedor sem prova (2). Notar que a medida vem de três postos (1). Exigir alternativas reais e citar ao menos uma (2). Reconhecer o que está bom e aproveitar o trabalho (1). Dar à secretária uma decisão, com prazo e condição (2). Quem escreve "o documento está fraco, refazer" acerta o diagnóstico e não ajuda ninguém a decidir.
:::

::: exercicio 6. Some os destinos
Um documento começou com 17 perguntas. A versão nova diz: "7 respondidas pelo registro, 4 resolvidas por regra, 3 viraram insumo". A lista de escolhas traz "já decidido: todas as filiais usam o mesmo formulário", sem data. A diretora quer aprovar hoje. (a) O que falta na conta? (b) O que você faz com a escolha sem data? (c) Escreva a frase que diria à diretora.
:::

::: solucao
(a) 7 + 4 + 3 = 14. Faltam três perguntas. Podem ser de outro desenho, e então precisam de endereço. Podem ter sido apagadas. Só a comparação com a lista antiga diz.

(b) Sem autora e sem data, ela não está na pilha certa. Procure quem decidiu. Se não achar, ela passa para a pilha em discussão, ou vira pergunta às filiais. Escrever "decidido" por parecer combinado é o erro da escolha 3.

(c) Uma versão: "Dá para aprovar hoje o que depende só desta mesa, que são as escolhas 2, 5 e 9. Três perguntas sumiram entre as versões, e uma decisão que chamamos de tomada não tem dono. Trago as quatro respostas na quinta. Se alguma mudar a 2, a 5 ou a 9, eu aviso no mesmo dia."

**Correção, de 0 a 5.** Faz a soma e não inventa o destino das três (2). Não trata a escolha sem data como regra (1). Oferece algo que pode ser aprovado já (1). Diz o que faria reabrir (1).
:::

## Um estudo pequeno que dá para fazer
**Pergunta.** Dar a cada pessoa uma pergunta específica faz aparecer mais problemas importantes do que pedir comentários livres?

**Método.** Tome quatro documentos reais e antigos, cujos problemas já são conhecidos porque o sistema foi construído. Trinta e duas pessoas leem dois documentos cada, um de cada modo, em ordem sorteada. Um grupo de juízas, sem saber o modo, classifica cada comentário: problema que de fato ocorreu, problema plausível, estilo, engano.

**Medidas.** Problemas que ocorreram e foram apontados, por hora de leitura. Proporção de comentários de estilo. Publique o plano antes de coletar.

**Ameaças.** Quem escreve as perguntas conhece os problemas e pode entregar a resposta; peça que as escreva quem não conhece o desfecho. Um documento antigo só revela os problemas do caminho que foi seguido. Trinta e duas pessoas só mostram diferença grande.

**O que mudaria a prática.** Se as perguntas acharem mais problemas dentro do que perguntam e **menos** fora, elas funcionam como antolhos. O certo seria combinar: uma pessoa com pergunta, outra livre.

# lembrar
## Escrever antes ou aprender fazendo
::: debate Quanto projetar no papel
**A favor de escrever.** Mudar uma frase custa menos do que mudar um sistema. O texto obriga a explicar o que parecia entendido [@rozenblit2002], permite que gente de fora ache o que falta [@tang2014] e deu, no experimento de Boehm e colegas, sistemas mais coerentes e mais fáceis de integrar [@boehm1984].

**A favor de construir.** Há coisas que nenhuma leitura revela. O mesmo experimento mostrou produtos mais fáceis de usar e quase metade do esforço do lado do protótipo [@boehm1984]. Um documento longo cria apego: quem o defendeu por três semanas defenderá também os defeitos.

**Em que condição cada lado tem razão.** Depende de onde mora a dúvida. Se ela mora no **encaixe** entre partes, times ou regras, escreva, porque um protótipo de uma pessoa só não encontra os outros times. Se ela mora no **uso** ou no comportamento de uma tecnologia, construa um pedaço, porque o texto só vai registrar palpites com letra bonita. A maioria dos projetos tem as duas, e o bom documento diz qual é qual, na lista de questões abertas. Esta conciliação é da aula. O experimento tem sete equipes, um produto pequeno e quarenta anos de idade.
:::

## O documento deve continuar vivo?
Ubl recomenda atualizar o texto enquanto o sistema não estreou, e reconhece que as pessoas são ruins em manter documentos [@ubl2020]. Manshreck vê no documento aprovado um registro histórico e uma medida: serve para conferir, na véspera do lançamento, se os objetivos ainda são os que estavam escritos [@manshreck2020].

As duas funções brigam. Um texto sempre atualizado não serve para conferir a promessa, porque a promessa foi reescrita junto. A saída que propomos é congelar a versão aprovada, registrar mudanças em versões com data e deixar que a descrição do sistema pronto viva em outro lugar, perto do código. O caminho entre versões é a aula [aula:versaodesign].

## O que está em aberto
::: aberto Documentos de design melhoram os sistemas?
**Pergunta.** Equipes que escrevem e revisam antes entregam sistemas melhores, ou equipes boas gostam de escrever? Nesta busca, não encontramos um estudo que compare as duas situações por tempo suficiente. A pesquisa sobre inspeção mede defeitos por hora de leitura, quase sempre em código.

**Como investigar.** Em uma empresa com dezenas de times, sortear a data em que cada um adota a revisão com perguntas, e acompanhar por um ano o retrabalho em decisões caras. **Ameaça.** O retrabalho registrado depende de alguém chamá-lo assim. **Mudaria a conclusão** um ganho igual em times que só ganharam duas horas semanais de conversa: o mérito seria do tempo, e não do texto.
:::

::: aberto Quem aprova o que a máquina escreveu entende o que aprovou?
**Pergunta.** Os estudos recentes medem se o modelo avalia como gente [@elberzhager2026], se acha inconsistências [@fukuda2025] ou se o documento guia uma reconstrução [@sas2026]. Nenhum dos que lemos mede o entendimento da pessoa que assina.

**Como investigar.** Dois grupos produzem o documento do mesmo sistema, um escrevendo e o outro revisando um texto gerado. Os dois dão nota ao próprio entendimento antes e depois, e respondem a perguntas sobre situações de erro. **Ameaça.** O grupo que revisa tem tempo sobrando e pode usá-lo bem; iguale o tempo total. **Mudaria a conclusão** um desempenho igual com metade do tempo. Nesse caso, boa parte do argumento a favor de escrever à mão cairia, e esta aula precisaria mudar.
:::

::: aberto Que objeções morrem sem resposta?
**Pergunta.** Em documentos abertos dentro das empresas, que comentários são fechados sem motivo, e de quem vêm? O caso do Dual EC mostra que uma objeção decisiva pode ser ouvida e deixada de lado. Alves e os autores reunidos por Caldeira discordam sobre quem é atendido nas consultas públicas, em parte porque olharam assuntos diferentes [@alves2008; @caldeira2024].

**Como investigar.** Reunir, com autorização, documentos encerrados de várias equipes e classificar cada comentário por origem, tipo e destino. Um ano depois, verificar quais previsões se cumpriram. **Ameaça.** Quem desistiu de comentar não aparece nos dados; entreviste também o silêncio. **Mudaria a prática** descobrir que as objeções mais certeiras vêm de quem está mais longe da decisão.
:::

## O que levar desta aula
**O documento é metade texto e metade leitura.** Sem leitora que possa dizer não, é um manual adiantado.

**Escreva até travar.** A frase que não sai é a parte mais valiosa do rascunho. Transforme-a em pergunta com pessoa, prazo, efeito e resposta padrão.

**Segure a obra pelas dúvidas rápidas e irreversíveis.** As lentas e baratas de desfazer podem correr junto. Se a perda cai em quem não está na mesa, a conta não vale: segure.

**Peça respostas, e não opiniões.** No experimento da Lucent, quatro leitoras não acharam mais do que duas. O que ainda não se esgotou é a qualidade da pergunta.

**Responda a cada objeção por escrito.** Um comentário fechado sem motivo é a versão pequena de um desastre conhecido.

**Procure quem não apareceu.** O sábado da portaria, o turno da noite e os nove postos sem internet raramente comentam documentos.

Aprovado o desenho, sobra a pergunta que ele não responde: por onde começar? É o assunto de [aula:partesplano].
