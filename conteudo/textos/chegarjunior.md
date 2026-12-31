# ideia
## Três palavras que o cargo muda: responder, conferir, avisar
**Júnior** é o nome que o mercado costuma dar ao primeiro degrau contratado de uma profissão. Não existe uma lista oficial do que ele faz. Cada empresa escreve a sua, e muitas nem escrevem. Nesta aula, usamos uma definição que cabe em uma frase e que você pode conferir no seu dia.

::: definicao Responder por uma tarefa
Você **responde** por uma tarefa quando três perguntas chegam primeiro a você: "está certa?", "como você sabe?" e "o que está parado?". Responder não quer dizer fazer sozinha, nem saber tudo, nem levar a culpa. Quer dizer que a resposta é sua, inclusive quando ela é "ainda não sei, vou ver até as 10h".
:::

Repare no que ficou de fora. Quem responde pela tarefa não escolheu o caminho, não decidiu que ela era importante e não prometeu a data a outra área. Isso continua com outras pessoas. Um engenheiro ouvido em um estudo recente separou os degraus assim: quem é júnior entrega sozinho tarefas claras, quem está no degrau do meio lida com o que é complicado e orienta outros, e quem é sênior resolve problemas difíceis com soluções mais curtas [@feng2026, seção 4.2.2]. É a opinião de uma pessoa, e outras da mesma pesquisa avisaram que o título importa menos do que parece.

A palavra que carrega o peso, então, é **clara**. Uma tarefa de júnior vem com o caminho combinado. O seu trabalho é percorrê-lo bem, e avisar quando o mapa não bate com o chão.

## O que passa a ser seu, e o que continua dos outros

| Assunto | No estágio | Agora | Continua com outra pessoa |
|---|---|---|---|
| Conferir | alguém confere junto | você confere antes de mostrar | a segunda conferência |
| Testar | você aprende a testar | a tarefa só acaba com o teste | dizer quais testes a casa exige |
| Travar | avisa quem está ao lado | avisa o time, no mesmo dia, com o que tentou | destravar o que depende de acesso ou de decisão |
| Errar | conta a quem orienta | conta também a quem usa o que saiu errado | decidir como a empresa conserta o estrago |
| Prazo | ninguém espera uma data sua | você diz cedo quando a data ficou em risco | prometer a data a outra área |
| Desenho | você pergunta o porquê | você dá opinião | escolher |

A última coluna protege você. Muita gente chega ao cargo novo achando que precisa saber tudo o que está na mesa. Metade da mesa ainda é de outras pessoas, e isso está certo.

## Quatro pesquisas ouviram quem estava chegando
Existe pouca pesquisa sobre júnior em software, e ela é feita de estudos pequenos. Vale conhecer o tamanho de cada um antes de acreditar no resultado.

- **Observar.** Andrew Begel e Beth Simon passaram 85 horas sentados atrás de oito pessoas recém-formadas, nos primeiros seis meses em uma empresa muito grande. Viram cinco tipos de dificuldade: comunicação, trabalho em grupo, técnica, organização do que se aprende e orientação, que é saber onde as coisas estão [@begelsimon2008a].
- **Entrevistar.** Michelle Craig e colegas conversaram com 20 pessoas de um a cinco anos de carreira, em 15 empresas de quatro estados americanos. O choque mais citado foi trabalhar em programas antigos, escritos por gente que já saiu [@craig2018, p. 142 e 143].
- **Perguntar por questionário.** Xin Zhao e Narissa Tsuboi reuniram 91 respostas de gente com até cinco anos de profissão. Cerca de 38% não sabiam bem em que deviam trabalhar, e 18 pessoas não sabiam a quem respondiam [@zhao2024, seções 5.2 e 5.3].
- **Perguntar em outro país.** Jacqueline Whalley e colegas ouviram 30 pessoas formadas na Nova Zelândia. Só 14 tiveram alguém indicado para orientá-las no primeiro emprego [@whalley2024, seção 4.3].

Nenhum desses grupos foi sorteado. Quem responde a um questionário sobre começo difícil talvez tenha tido um começo mais difícil. Por isso não dá para dizer "38% dos juniores do mundo". Dá para dizer algo menor e útil: quatro grupos, em pelo menos dois países, com métodos diferentes, contaram histórias parecidas. O código raramente foi a pior parte.

## O que fica com as aulas vizinhas
A semana de trabalho, hora a hora, está em [aula:semanajunior]. O plano dos primeiros três meses está em [aula:diasjunior]. Escrever um bom teste é assunto de [aula:teste] e [aula:casos]. Como a empresa deveria receber quem chega está em [aula:integrar]. Aqui ficamos com uma pergunta só: o que muda dentro da sua cabeça e na sua mesa no dia em que o cargo muda.

# imagine
## Onde o pão ensina, e o que ele esconde
A imagem da padaria acerta em duas coisas. Provar vem antes de encher a cesta. E a chefe continua passando, porque a segunda conferência existe para proteger o cliente, e não para humilhar quem fez.

Ela engana em outras duas. Um pão ruim aparece na primeira mordida. Um erro de programa pode ficar semanas calado, como o do dia 30, até alguém precisar daquele dia. E quem prova pão usa a própria boca. Quem confere um programa precisa imaginar a boca dos outros: a atendente com pressa, o lote sem data, a farmácia com a internet lenta.

# preveja
## Prevemos que o difícil será o código
Quase todo mundo que chega se prepara para a parte técnica. Dos cinco tipos de dificuldade que Begel e Simon viram, só um era técnico [@begelsimon2008a]. As próprias pessoas observadas diziam que a preparação em programação tinha sido mais do que suficiente. O que faltava era saber a quem perguntar, quando e com que palavras.

Isso não quer dizer que o código seja leve. Entre as mesmas pessoas, quase todas se enrolaram com o programa que guarda as versões do código, e três mandaram trabalho para revisão sem um teste de verdade, porque não tinham o ambiente para rodá-lo [@begelsimon2008a]. Guarde esse detalhe. "Não consegui testar" é uma informação que a revisão precisa receber. Aquelas três pessoas conferiram com os olhos e seguiram.

## Prevemos que vamos perceber quando travarmos
Parece óbvio que quem está parado sabe que está parado. O estudo encontrou o contrário, a ponto de os autores listarem isso como um engano comum: "eu sei quando estou travado" [@begelsimon2008a]. Um dos observados disse que muitas vezes não percebia, e que por isso insistia até o fim [@begelsimon2008b, seção 5.2].

O caso da pessoa que eles chamam de T mostra como acontece. Ela precisava repetir um defeito em cinco passos e não conseguia fazer o primeiro. Tentou sozinha por 45 minutos. Pediu ajuda a um colega, que viu na hora: os arquivos copiados eram os errados. Ela tentou mais 12 minutos, voltou, ouviu a explicação inteira, tentou mais 25. No fim, o primeiro passo ainda não tinha saído [@begelsimon2008b, seção 3.4].

```svg alt="Uma barra de 45 minutos sozinho, uma conversa, 12 minutos sozinho, outra conversa e 25 minutos sozinho" legenda="O tamanho de cada faixa azul são os minutos. As conversas têm largura fixa, porque o estudo não diz quanto duraram. Dados da pessoa T, de Begel e Simon."
<svg viewBox="0 0 400 216" font-family="system-ui"><rect width="400" height="216" fill="#0f1419"/><text x="20" y="28" font-size="16" text-anchor="start" fill="#a9b7c6" font-weight="600">minutos de um recém-formado em um defeito</text><rect x="20" y="52" width="162" height="44" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="101" y="80" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">45</text><rect x="185" y="44" width="16" height="60" rx="5" fill="#3d3517" stroke="#facc15" stroke-width="2"/><rect x="204" y="52" width="43.2" height="44" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="225.6" y="80" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">12</text><rect x="250.2" y="44" width="16" height="60" rx="5" fill="#3d3517" stroke="#facc15" stroke-width="2"/><rect x="269.2" y="52" width="90" height="44" rx="5" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="314.2" y="80" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">25</text><rect x="20" y="126" width="18" height="16" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="48" y="140" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">tentando sozinho</text><rect x="20" y="154" width="18" height="16" rx="3" fill="#3d3517" stroke="#facc15" stroke-width="2"/><text x="48" y="168" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">conversa com um colega</text><text x="20" y="200" font-size="15" text-anchor="start" fill="#facc15" font-weight="600">82 minutos sozinho, e o 1º passo não saiu</text></svg>
```

Não leia essa história como preguiça nem como falta de talento. T tinha doutorado. Quem está travado está ocupado, e a ocupação esconde a parada. Por isso o aviso não pode depender de uma sensação. Ele precisa de um relógio, e a próxima parte da aula mostra um.

## Prevemos que perguntar vai revelar que não servimos
Os autores resumem o primeiro engano de quem chega em uma frase: preciso fazer tudo sozinho para parecer bem diante da chefia [@begelsimon2008a]. Esperar para perguntar era a forma de esconder o que a pessoa achava que "já deveria saber". O efeito foi o oposto do planejado: mais horas perdidas e mais confusão.

O medo tem um pedaço verdadeiro. Existem lugares em que perguntar custa caro. No questionário de Zhao e Tsuboi, há gente que preferia gastar as próprias noites a parecer incômoda [@zhao2024, seção 7.1]. A conclusão honesta é dupla. Perguntar cedo costuma ser melhor para você. E, quando não é, o problema é do lugar, e não um defeito seu.

# rodar
## A lista de conferência de uma tarefa pequena
Antes de escrever "terminei", Iraê passou a preencher uma folha de cinco linhas. A coluna do meio obriga a decidir **antes** de rodar. Sem ela, a tentação é olhar o que o programa mostrou e concordar.

| Caso | O que deve aparecer | Quem disse que deve ser assim |
|---|---|---|
| faltam 31 dias | nada | a tarefa |
| faltam 30 dias | o lote na lista | a tarefa: "ou menos" |
| falta 0 dia, vence hoje | o lote na lista | a tarefa, mas vale confirmar |
| venceu ontem | não sei | perguntar a Conceição |
| o lote não tem data | não sei | perguntar a quem cuida do cadastro |

O valor da folha está nas duas últimas linhas. Um caso com "não sei" na coluna do meio não se resolve com código. Ele se resolve com uma conversa, e a terceira coluna já diz com quem. Muitas perguntas que chegam tarde demais estavam ali, paradas em um "não sei" que ninguém escreveu.

A folha leva cinco minutos e tem outro uso. Copiada na mensagem de entrega, ela mostra à pessoa que revisa o que já foi pensado, e deixa livre a atenção dela para o sexto caso, aquele que você não imaginou. É esse o melhor serviço que uma segunda pessoa presta. Como escolher bem os casos está em [aula:casos]; aqui importa que a lista exista antes da resposta, e que seja sua.

## O segundo erro era dela, e ninguém tinha visto
A história de Iraê não terminou na terça. Na quinta à tarde, a tela já estava em uso nas 38 lojas. Ela olhava a lista por curiosidade e viu um remédio que vencia em "06/2027" marcado com o dia 1º de junho.

Muitas caixas de remédio trazem só mês e ano. No Brasil, a regra de rótulos da Anvisa, a agência que cuida de medicamentos, aceita as duas formas: mês e ano, ou dia, mês e ano [@anvisa768, art. 83]. O programa precisava de um dia. Como ninguém tinha dito qual, a conta que já existia no sistema pôs o dia 1º.

```svg alt="A caixa traz 06/2027. Lida como 1º de junho, sai da venda 29 dias antes do que se for lida como 30 de junho" legenda="O mesmo rótulo, duas leituras. O programa escolheu a da esquerda sozinho. A distância entre os círculos são os dias em que um remédio bom ficaria fora da venda."
<svg viewBox="0 0 400 218" font-family="system-ui"><rect width="400" height="218" fill="#0f1419"/><text x="200" y="28" font-size="16" text-anchor="middle" fill="#a9b7c6" font-weight="600">o que está impresso na caixa</text><rect x="120" y="40" width="160" height="44" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="69" font-size="22" text-anchor="middle" fill="#facc15" font-weight="700">06/2027</text><path d="M40 136H360" fill="none" stroke="#475569" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="70" cy="136" r="19" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="70" y="142" font-size="17" text-anchor="middle" fill="#fb8b8b" font-weight="700">1</text><circle cx="330" cy="136" r="19" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="330" y="142" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">30</text><text x="200" y="126" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="600">29 dias de diferença</text><text x="24" y="180" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">lido como dia 1º</text><text x="24" y="201" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="400">sai da venda cedo</text><text x="376" y="180" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">lido como dia 30</text><text x="376" y="201" font-size="15" text-anchor="end" fill="#e6edf3" font-weight="400">a regra da rede</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M90 136H310"/></circle></svg>
```

Um remédio válido até o fim de junho sairia da venda 29 dias antes. Ninguém corre risco com isso, porque o erro é para o lado cuidadoso. Mas a farmácia joga fora caixas boas, ou pior: a atendente percebe que a tela erra e deixa de olhar para ela.

Quem deveria ter visto? A conta era antiga. O caminho foi combinado por Otoniel. Iraê usou o que mandaram usar. Ela poderia dizer tudo isso, e seria verdade. Só que a tela é a tarefa dela, e naquela tarde ela era a única pessoa que sabia.

## Três saídas, e o preço de cada uma

| O que ela pode fazer | O que ganha | O que custa |
|---|---|---|
| Consertar calada na sexta | ninguém fica sabendo do erro | as lojas já separaram caixas, e ninguém vai devolvê-las à prateleira |
| Escolher o último dia do mês, avisar e seguir | resolve rápido | ela decide uma regra de remédio que não é dela |
| Avisar hoje quem usa, perguntar a regra a quem responde por ela, e consertar depois da resposta | as caixas voltam, e a regra fica com dona | todo mundo sabe que a tela errou no segundo dia |

A segunda saída é a mais tentadora, porque o palpite está certo. Na rede, a regra é mesmo essa. Iraê só não tinha como saber. Uma regra sobre validade pertence a Conceição, a farmacêutica. Nesta aula nós também não afirmamos que "vale até o último dia" seja a lei em todo caso: a norma que lemos diz como a data é impressa, e a leitura do dia é uma pergunta para a pessoa habilitada.

Ela escolheu a terceira. Esta foi a mensagem, às 15h20:

"**A tela do balcão está tirando remédios da lista cedo demais.** Quando a caixa traz só mês e ano, ela usa o dia 1º. Um remédio de 06/2027 aparece como vencido 29 dias antes. Começou ontem, às 14h, nas 38 lojas. Nenhum remédio vencido ficou à venda por causa disso: o erro é para o outro lado. Peço que as lojas não descartem nada separado desde ontem. Conceição, que dia vale quando a caixa não traz o dia? Com a sua resposta, conserto e testo ainda hoje."

Leia o que ela **não** escreveu. Não disse "usei a função que me mandaram usar". Também não disse "me desculpem, sou nova". A primeira frase abriria uma briga sobre a origem. A segunda pediria consolo. As duas atrasariam a única coisa urgente, que é não jogar caixas fora. As peças de um aviso assim estão explicadas, uma a uma, em [aula:projeto3].

Conceição respondeu em dez minutos. Zuleide, que cuida das compras, respondeu mal: "então o que eu separei de manhã foi à toa". Ela estava certa. Tinha perdido duas horas por causa da tela. Iraê escreveu: "foi, e a causa foi a tela. Mando a lista do que pode voltar em meia hora". Mandou em vinte e cinco minutos.

## Achar, avaliar, contar: onde o aviso costuma morrer
Bin Zhao e Fernando Olivera descrevem o aviso de um erro em três fases: perceber que houve um erro, avaliar a situação e escolher o que fazer [@zhaoolivera2006, resumo]. A divisão serve para olhar a tarde de Iraê, porque cada fase tem um jeito próprio de falhar.

- **Perceber.** Ela só viu porque voltou à tela depois de entregue. Quem fecha a tarefa e nunca mais olha não chega a esta fase. Cinco minutos no dia seguinte, olhando o que você entregou em uso, são baratos.
- **Avaliar.** Aqui mora a conversa consigo mesma. "É grave?" "Foi culpa minha?" "Alguém já deve ter visto." As três perguntas parecem prudência e servem para adiar. Só uma ajuda: **quem está agindo agora com base no número errado?** Se a resposta é "ninguém", dá para esperar a manhã seguinte. Se são 38 lojas separando caixas, não dá.
- **Escolher.** Quem chegou até aqui já sabe que vai falar. Falta decidir a quem, e em que ordem. Primeiro quem pode parar o estrago, que eram as lojas. Depois quem responde pela regra. Por último quem precisa saber para o futuro, que é o time.

O modelo é uma proposta de dois autores, e não um resultado medido. Ele vale como lista de conferência.

# linhas
## A revisão: cinco comentários, cinco respostas diferentes
Na semana seguinte, Otoniel deixou cinco comentários no código de Iraê. Quem está chegando costuma ler os cinco com o mesmo peso, e o corpo aperta igual em todos. Separar é metade do trabalho.

| Comentário | Que tipo é | O que fazer |
|---|---|---|
| "Se a lista vier vazia, isto quebra" | um fato que se confere | rodar o caso. Se quebrar, teste e conserto. Se não, responder com o teste |
| "Aqui a gente escreve os nomes das funções em português" | regra da casa | mudar. Pedir o endereço da regra, para não errar de novo |
| "Eu faria com duas funções" | preferência, talvez com motivo | perguntar: "é por causa do teste ou é gosto?" |
| "Por que você guardou a data como texto?" | pergunta de verdade | contar o motivo. "Não pensei nisso" é um motivo aceito |
| "De novo isso?" | fala sobre a pessoa | responder ao que se confere e, se repetir, conversar fora do código |

O quarto tipo engana. "Por que você fez assim?" soa como acusação para quem tem medo, e muitas vezes é só curiosidade. Na dúvida, responda como se fosse curiosidade. Se era, você ganhou um colega. Se não era, você não perdeu nada.

A terceira linha merece um dado. Um pesquisador de Campina Grande, José Aldo da Costa, pôs 32 iniciantes para ler código em Java com um aparelho que segue os olhos. Quando um pedaço da conta foi separado em um método com nome, o tempo caiu entre 70% e 78,8% em duas das tarefas, e os olhos voltavam bem menos ao mesmo ponto [@costa2022, resumo]. Então "eu faria com duas funções" pode ter um bom motivo. Repare que a redução forte apareceu em duas tarefas, e não em todas. Dividir ajuda às vezes. Pergunte qual é a vez.

## Receber bem é um conjunto de gestos, e eles se treinam
Uma equipe inglesa juntou 195 trabalhos publicados entre 1985 e 2014 sobre o que as pessoas fazem com um retorno depois de recebê-lo. A conclusão muda a cadeira em que nos sentamos: quem recebe também age. Os autores agruparam o que se tenta desenvolver em quatro processos: olhar para o próprio trabalho com medida, entender o que conta como bom, escolher uma meta e estar disposta a usar o que ouviu [@winstone2016, p. 23 a 25 do manuscrito]. E avisam que mexer só no jeito de falar pode não funcionar, porque a responsabilidade é dividida entre quem dá e quem recebe [@winstone2016, p. 42 do manuscrito].

O limite precisa vir junto. Quase metade dos trabalhos veio do Reino Unido, e a grande maioria estudou universidade. A ponte até o primeiro emprego é desta aula. Ela pede cuidado: um professor comenta para você aprender, e uma revisora comenta também porque o código vai para o ar hoje.

Na prática, os quatro processos viram quatro gestos curtos.

1. **Antes de abrir a revisão**, escreva em uma linha o que você acha que vão apontar. Depois compare. Com o tempo, a lista de surpresas encolhe, e você vê isso acontecer.
2. **Na primeira leitura, só classifique.** Fato, regra, preferência, pergunta, pessoa. Não responda ainda.
3. **Escolha um comentário para virar hábito.** Um por semana. "Testar com lista vazia" entra na sua lista de conferência e fica.
4. **Diga o que fez com cada um.** "Feito", "não fiz porque", "não entendi". Comentário sem resposta deixa quem revisou sem saber se foi lido.

## A segunda conferência também erra
Há um motivo a mais para você conferir primeiro: quem revisa deixa passar muita coisa. Justin Middleton e colegas mostraram mudanças de código a 44 estudantes que já programavam havia quatro anos, em média, e que conheciam aquele sistema. A pergunta era uma só: esta mudança altera o que o programa faz?

| A mudança, de verdade | Quantos acertaram |
|---|---|
| três que **não** alteravam nada | de 75,6% a 94,4% |
| três que alteravam | de 8,3% a 16,7% |

Quando a mudança alterava o programa em silêncio, quase ninguém viu [@middleton2024, tabela 1]. As porcentagens deixam de fora quem respondeu "não sei". O pedido apresentava cada uma como uma possível arrumação do código, e isso empurra o olhar. É assim que acontece na vida: você escreve "só organizei a função", e quem revisa lê procurando organização.

São estudantes, e com meia hora de prazo. Otoniel erraria menos. Ainda assim a direção do erro interessa. Quem revisa tende a confiar no que você escreveu sobre a sua mudança. Se você não testou o dia 30, diga. Essa frase muda o lugar para onde a outra pessoa olha.

## O tamanho do que você entrega
Pessoas seniores ouvidas em outro estudo reclamaram de um hábito de quem começa: mandar uma mudança enorme de uma vez [@feng2026, seção 4.2.2]. Elas elogiaram o contrário, pedaços pequenos, cada um com o seu teste [@feng2026, seção 4.4.1]. O motivo é de gente, e não de estética. Uma mudança de 60 linhas é lida entre duas reuniões. Uma de 900 espera uma tarde livre, e a tarde livre não vem.

Para Iraê, a tarefa da validade virou três entregas: a lista sem filtro, o filtro dos 30 dias com os testes, e a cor de aviso. Se a segunda estiver errada, a primeira já serve à loja.

## O relógio que decide por você
Como travar não avisa, combine um tempo antes de começar. O nome disso em inglês é *time-box*, uma caixa de tempo. Uma das pessoas do questionário de Zhao e Tsuboi descreveu o começo de carreira assim: um equilíbrio entre pôr limite no esforço sozinha e buscar os colegas para a tarefa sair [@zhao2024, seção 7.1].

De quantos minutos? Não encontramos um estudo que diga. A aula [aula:integrar] explica por que o número certo depende de quanto custa a hora de quem ajuda e de quanto você aprende tentando. Para esta semana, serve uma regra da casa, combinada em voz alta. No time de Iraê ela é: 40 minutos sem uma ideia nova, e a pergunta sai. "Sem uma ideia nova" importa mais do que os 40. Quem ainda tem o que testar está trabalhando. Quem está repetindo o mesmo teste com esperança está travado.

E a mensagem tem quatro partes: o que eu queria, o que aconteceu, o que já tentei, o que acho. A última parte é a que dá mais vergonha e a que mais ajuda. Um palpite errado mostra à outra pessoa exatamente onde o seu mapa difere do chão.

# quebre
## A perda que ninguém conta
Parabéns costumam vir sem a parte difícil. No estágio, você tinha licença para não saber, e alguém tinha a tarefa de ficar ao seu lado. No dia da mudança, a licença encolhe e a pessoa ao lado vai cuidar de outra pessoa.

Iraê sentiu isso na segunda semana. Otoniel passou a almoçar com a estagiária nova. Ela percebeu que sentia falta de uma coisa pequena: ouvir "está certo" várias vezes por dia. Como júnior, passava dias sem ouvir nada, porque silêncio, ali, queria dizer que estava tudo bem. Ninguém tinha contado a ela.

A pesquisa mostra os dois lados. Na Nova Zelândia, todas as 14 pessoas que tiveram orientação falaram bem dela. Entre as que não tiveram, algumas sentiram falta, e uma disse que ganhou mais aprendendo com várias pessoas do que ganharia com uma só [@whalley2024, seção 4.3]. O que se perde, então, tem conserto: troque uma pessoa por três. Uma para dúvida de código, uma para dúvida do negócio, uma para saber como as coisas funcionam ali.

E peça o retorno que antes vinha de graça. "Esta semana entreguei duas coisas. O que você mudaria na segunda?" cabe em uma mensagem.

## A mesa ao lado ficou vazia
Eram duas estagiárias. A vaga era uma. Naiara saiu na sexta em que Iraê foi efetivada, e na segunda o computador dela já estava com outra pessoa. No grupo do time, só parabéns.

Iraê passou dias sem saber o que fazer com isso. Pensou em escrever e teve medo de parecer que se exibia. Pensou em perguntar a Guiomar, que chefia o time, por que não eram duas vagas, e achou que não tinha direito.

Os lados ali têm razão em algo. Guiomar tinha dinheiro para uma pessoa e escolheu. Naiara trabalhou tão bem quanto Iraê em quase tudo, e tem motivo para sentir que foi injusto. Iraê não tirou nada de ninguém, e mesmo assim ganhou algo que a outra perdeu.

Duas saídas são defensáveis. Calar poupa um momento ruim e deixa Naiara concluir que ninguém ligou. Escrever abre uma conversa que pode doer. Iraê escreveu três linhas, sem falar da vaga: "Aprendi a depurar com você. Se precisar de alguém que conte como você trabalha, conte comigo. Quer tomar um café na semana que vem?". A resposta demorou onze dias, e veio.

Não prometa o que não é seu: "vou falar com a Guiomar para te chamarem" é uma promessa de vaga feita por quem não contrata. Oferecer um depoimento honesto sobre o trabalho da pessoa é seu, e vale muito para quem está procurando emprego.

## O erro típico: fazer com capricho o trabalho do degrau antigo
A parte curta mostrou uma forma dele: pedir licença a cada passo. Existem outras duas, e parecem qualidades.

**Esperar a próxima tarefa.** Quem estagia recebe tarefas. Quem é júnior também, mas pergunta pela próxima antes de acabar a atual e, se a lista estiver escrita, já olha para ela.

**Consertar tudo o que vê.** Begel e Simon chamam isso de um dos enganos mais comuns: achar que todo defeito encontrado precisa ser resolvido por quem o encontrou, na hora e do jeito certo [@begelsimon2008a]. A escola ensina assim, porque o trabalho é seu do começo ao fim. Em uma empresa, o defeito tem dono, tem fila e às vezes tem motivo. Avisar bem vale mais do que consertar escondido.

Os autores observaram também a versão oposta, que quase não se comenta: colegas empurrando trabalho para quem acabou de chegar, porque a pessoa não sabia que podia negociar [@begelsimon2008a]. Uma delas parou o que fazia para corrigir o relatório de outra. Mais tarde, aprendeu a negociar quanto aceitava e quando. Na boca de Iraê, isso fica assim: "posso, e então a minha tarefa fica para amanhã. Pode ser?".

## Quando uma máquina escreve o código, conferir vira quase todo o trabalho
Muita gente que chega hoje escreve código com ajuda de inteligência artificial. Entre 75 pessoas de até dois anos de profissão ouvidas em vários países, 77,3% usavam a ferramenta todos os dias [@alencar2026, seção V.B]. Só entrou no estudo quem já usava, então o número não fala de todos os juniores.

Dois pesquisadores do Recife, Pedro Bastos e Danilo Ribeiro, entrevistaram treze estagiários e juniores brasileiros. O que decidia entre usar ou não a ferramenta era uma pergunta: consigo conferir o resultado? Um participante deixou a máquina escrever uma regra de dinheiro que ele não dominava. O cliente percebeu o erro, e o time precisou desfazer operações [@bastos2026, seção 4.1]. É a história da validade, com outra roupa.

Eles deram nome ao problema que sobra. Aprender depressa e raso atrapalha justamente a capacidade de julgar, que é o que passou a ser cobrado de quem começa [@bastos2026, seção 5.5]. São treze pessoas, quase todas de uma mesma região, falando de si mesmas. Ainda assim a consequência prática é direta: **código que você não consegue explicar não está conferido**, tenha sido escrito por você, por um colega ou por uma máquina.

Há também um efeito fora da sua mesa. Um estudo com currículos de 62 milhões de trabalhadores nos Estados Unidos viu o emprego de juniores cair nas empresas que adotaram essas ferramentas, em comparação com as que não adotaram, e atribui a maior parte a contratações que deixaram de acontecer [@lichtinger2025, resumo]. Lemos só o resumo, e outros pesquisadores discutem quanto disso vem da inteligência artificial e quanto vem da economia. Se a sua procura pelo primeiro emprego está difícil, parte da dificuldade não é sua.

## "Aqui a gente joga na água para ver se nada"
Existe empresa que chama de autonomia o que é abandono. Zhao e Tsuboi descrevem esse ambiente como aquele em que o sucesso ou o fracasso de quem chega depende quase só do próprio esforço, sem ajuda organizada, e contam o que as pessoas sentiram: perdidas, ansiosas, falhando [@zhao2024, seções 5.2 e 7.4]. Das 35 que não sabiam o que fazer, 32 foram perguntar à chefia ou ao time. Elas reagiram. O lugar é que não estava pronto.

Alguns sinais separam uma chegada difícil de um lugar que não recebe ninguém: não há tarefa escrita, ninguém sabe dizer a quem você responde, as perguntas ficam dias sem resposta, e a cobrança vem mesmo assim. Um sinal em uma semana ruim é uma semana ruim. Os quatro, por um mês, pedem uma conversa com a chefia, com datas e exemplos. Se a conversa não mudar nada, procurar outro lugar é uma decisão profissional, e não uma derrota.

## Quem não quer subir
O degrau seguinte se chama pleno. Quase todo texto sobre carreira supõe que você já quer chegar lá, e depressa. Pode ser que não queira.

Genival, colega de Iraê em outro time, disse isso em um café: "eu faço bem o que me pedem, saio às cinco e estudo música. Está bom assim". É uma escolha legítima. Quem cuida de alguém em casa, estuda outra coisa ou acabou de aprender o ofício e quer firmar o pé tem motivos que não precisam de defesa.

Duas verdades precisam acompanhar essa escolha. Alguns lugares esperam que o júnior mude de degrau em um certo tempo, e quase nunca escrevem isso. Pergunte: "existe um prazo para sair deste nível? O que acontece com quem fica?". E ficar no degrau não é ficar parada: a tela muda, as regras mudam, e fazer bem o que foi pedido no ano que vem vai exigir coisas que hoje você não sabe. Não encontramos nesta busca um estudo que tenha seguido programadores que escolheram permanecer juniores. O que se sabe sobre carreiras que não sobem em linha reta está em [aula:carreira].

## Cinco sinais de que você já está no trabalho novo
Ninguém avisa quando a mudança se completou. Procure estes sinais na sua própria semana. Todos se veem em mensagens e em código, e não em como você se sente.

1. A sua mensagem de "terminei" diz o que **não** foi testado.
2. Quem revisa pergunta sobre o negócio, e não sobre o caso que você esqueceu.
3. Nos últimos dez dias, você avisou de pelo menos uma parada no mesmo dia em que ela aconteceu, ou não parou nenhuma vez.
4. Alguém de fora do time falou com você sobre a sua tarefa sem passar pela chefia.
5. Você recusou, ou empurrou para depois, uma coisa que não era sua.

Se o segundo não aparece, a lista de conferência está curta. Se o quinto nunca aparece, talvez você esteja carregando trabalho dos outros. Os sinais são uma proposta desta aula. Ninguém os mediu.

## Até onde lemos
Esta aula cita quatorze obras de pesquisa e uma norma. Seis foram lidas inteiras, seis em parte (a norma entre elas) e três só no resumo. Todas as pesquisas sobre quem começa em software usam grupos pequenos, que se ofereceram, em poucas empresas. As de 2008 são de antes do trabalho a distância e da inteligência artificial. O que se repete entre elas (demora para perguntar, orientação que falta, choque com código antigo) parece firme. As porcentagens, não.

# agora
## Exercícios
::: exercicio 1. De quem é?
Diga com quem fica cada item, em um time como o de Iraê: (a) rodar o caso da lista vazia; (b) escolher se a tela será refeita em outra tecnologia; (c) avisar que o prazo da sua tarefa corre risco; (d) prometer às lojas a data da próxima versão; (e) escrever o teste do defeito que você causou.
:::

::: solucao
São suas: (a), (c) e (e). Ficam com outras pessoas: (b) e (d). O item (c) confunde muita gente. Você não promete a data às lojas, mas é a primeira a saber que ela ficou apertada, e quem promete depende do seu aviso para não mentir sem querer.
:::

::: exercicio 2. O dia que falta
A tela deve avisar quando faltarem 30 dias **ou menos**. Um lote traz só "02/2028". A regra da rede é valer até o último dia do mês. Em que dia o aviso aparece pela primeira vez? E em que dia apareceria com o erro do dia 1º?
:::

::: solucao
2028 é ano bissexto, então fevereiro tem 29 dias e o lote vale até 29/02/2028. Trinta dias antes é 30/01/2028: é o primeiro dia do aviso. Com o erro, a validade seria 01/02/2028, e o aviso apareceria em 02/01/2028, 28 dias mais cedo. Este é um bom caso de teste, porque junta duas beiradas: o mês curto e o ano bissexto. Quem respondeu 28/02 esqueceu o bissexto, que é justamente o que o teste deveria lembrar.
:::

::: exercicio 3. Classifique e responda
Você recebeu três comentários: "este nome não diz nada", "isto falha com número negativo" e "no meu tempo a gente testava antes de mandar". Classifique cada um e escreva a resposta, em uma frase.
:::

::: solucao
**Uma resposta possível.** O primeiro é uma preferência com motivo provável: "Troquei `x` por `dias_restantes`. Ficou claro?". O segundo é um fato que se confere: "Falhava mesmo. Pus um teste com -1 e agora a tela mostra um erro". O terceiro fala da pessoa, com um pedaço de verdade dentro: "Mandei sem o teste do negativo, e agora ele está lá". **Correção, de 0 a 5.** Um ponto por classificar os três; um por responder ao fato com um fato; um por não se explicar além de uma frase; um por mostrar o que mudou no código; um por responder ao terceiro sem devolver a alfinetada nem engolir algo falso. Quem escreveu "desculpa, vou melhorar" nas três fica com 1: é educado e não informa nada.
:::

::: exercicio 4. O erro que é seu e de mais alguém
Você usou uma conta que já existia, combinada por um colega sênior, e ela estava errada. O resultado saiu na sua tela e atrapalhou outra área. Escreva o aviso, em até seis frases. Depois escreva, à parte, o que você diria ao colega.
:::

::: solucao
O aviso à área fala do efeito, de quem é atingido, do que não aconteceu, do que se deve parar de fazer agora e de quando você volta. A origem não entra, porque não ajuda a área a agir. Ao colega, em particular: "a conta de dias que a gente combinou põe o dia 1º quando falta o dia. Já avisei as lojas. Quem mais usa essa conta?". **Correção, de 0 a 5.** Um ponto para o efeito na primeira frase; um para dizer o que **não** aconteceu; um para o pedido de ação; um para a hora da próxima notícia; um para a conversa com o colega terminar em uma pergunta útil, e não em cobrança. A última pergunta é a mais valiosa: outras telas podem ter o mesmo defeito. Tirar pontos por citar o colega no aviso é justo. Esconder dele que foi a conta também tira.
:::

## Um estudo pequeno que cabe em dois meses
**Pergunta.** Combinar um tempo antes de começar muda a hora em que iniciantes pedem ajuda? **Método.** Peça a vinte pessoas de uma turma que anotem, em seis tarefas, a hora em que começaram, a hora da última ideia nova e a hora do pedido de ajuda. Em três tarefas sorteadas, elas dizem antes um limite de tempo. **Medida.** Os minutos entre a última ideia nova e o pedido. **Ameaças.** Anotar já faz a pessoa perceber que parou, então as tarefas sem limite também podem melhorar; a tarefa mais difícil pode cair sempre no mesmo grupo, e por isso o sorteio é por pessoa; e vinte pessoas só mostram diferenças grandes. **Ética.** Ninguém vê os tempos com nome, e nada disso vale nota.

# lembrar
## Um degrau acima
**Quem é pleno** lê a história da validade e vê uma parte inteira: a tela, a conta antiga, o cadastro e a regra. Pergunta quem mais usa aquela conta antes de consertar só a própria tela.

**Quem dirige** a rede deveria se deter em outra coisa. Uma pessoa com duas semanas de cargo avisou, por escrito, que a tela errou nas 38 lojas. O que acontece com ela em seguida ensina o time inteiro. Van Dyck e colegas perguntaram a gestores de 65 empresas holandesas como a casa lida com erros. Onde se falava deles, se corrigia depressa e se aprendia, o resultado da empresa também era melhor, e o mesmo apareceu em 47 empresas alemãs [@vandyck2005, resumo]. É uma ligação, contada por quem dirige, e não uma prova de causa. Mas a pergunta que ela deixa serve para segunda-feira: na última vez em que alguém avisou do próprio erro aqui, o que veio primeiro, o conserto ou o culpado? E a diretora precisa olhar ainda para a própria assinatura: foi a empresa que tirou de Iraê a pessoa ao lado sem dizer a ela o que o silêncio queria dizer.

## O que ainda está em aberto
::: aberto O que muda, de fato, na semana em que o cargo muda?
Os estudos que achamos observam quem **chega de fora**. Não encontramos um que siga a mesma pessoa do estágio ao cargo de júnior na mesma equipe. **Como investigar:** acompanhar perguntas, revisões e testes de vinte pessoas por três meses antes e três depois da mudança. **Dado:** registros do próprio trabalho, com consentimento. **Ameaça:** quem é efetivado já era diferente de quem não foi. **O que mudaria esta aula:** ver que as pessoas perguntam menos depois do cargo e, mesmo assim, erram menos.
:::

::: aberto Conferir se aprende sem ter escrito?
Os treze entrevistados do Recife temem perder a capacidade de julgar por escreverem menos [@bastos2026]. É uma preocupação bem descrita e ainda não medida nesse grupo. **Como investigar:** duas turmas parecidas, uma que escreve e outra que só confere código pronto, e a mesma prova de achar defeitos no fim. **Ameaça:** o tempo de estudo pode ser diferente entre as turmas.
:::

## Para a segunda-feira
- Ao escrever "acho que", pare. Vá ver, ou escreva "não testei".
- Combine com quem revisa: quanto tempo sozinha, antes de perguntar?
- Escreva, na mensagem de "terminei", o que ficou sem testar.
- Achou um defeito que não é seu? Cinco minutos de aviso, e volte para a sua tarefa.
- Pergunte à chefia o que o silêncio quer dizer ali.
