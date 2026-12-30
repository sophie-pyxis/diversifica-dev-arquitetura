# ideia
## O roteiro é um orçamento, e o que ele compra é evidência
Uma entrevista de desenho de sistema dura quarenta e cinco minutos porque a sala, a agenda e a atenção das pessoas têm limite. Dentro desse limite, a pessoa que avalia precisa sair com respostas para algumas perguntas: ela entende o problema antes de resolver? Sabe onde o sistema aperta? Escolhe com motivo? Percebe o que pode dar errado? Cada pergunta só se responde se houver um momento da conversa em que a resposta possa aparecer.

::: definicao Roteiro de entrevista
Um roteiro é uma divisão $(t_1, \dots, t_n)$ do tempo total $T$, com $\sum t_i = T$, acompanhada de duas coisas: o que cada parte deve deixar demonstrado e uma regra que diz de onde sai o tempo quando alguma parte atrasa.
:::

A definição é desta aula. A parte que costuma faltar é a última. Quase todo mundo que se prepara decora uma divisão de minutos. Pouca gente decide com antecedência o que corta. Sem a regra, o corte acontece do mesmo jeito, e quem corta é o relógio: ele sempre tira do fim.

Repare no que a definição deixa de fora. Ela não diz que as partes acontecem em fila, nem que a pessoa candidata manda na ordem. Diz quanto de cada coisa precisa ter acontecido quando a porta abrir.

## Quarenta e cinco minutos é um costume, e não uma medida
De onde vem esse número? Mahnaz Behroozi, Chris Parnin e Titus Barik descrevem a etapa presencial da entrevista técnica como uma série de conversas individuais, cada uma de quarenta e cinco minutos a uma hora [@behroozi2019, p. 1]. Denae Ford e colegas, ao montar entrevistas simuladas com gente de nove empresas, usaram sessões de cerca de quarenta e cinco minutos: trinta de entrevista e quinze de reflexão, com espaço para devolutiva [@ford2017, p. 2]. O formato aparece como fato da agenda. Nenhum dos dois textos o justifica.

Seria razoável supor que conversas mais longas avaliam melhor. Todd Thorsteinson reuniu os estudos que informavam a duração da entrevista de emprego e não encontrou relação entre duração e validade, nem entre duração e confiabilidade [@thorsteinson2018]. A leitura é do resumo, e o estudo trata de entrevistas em geral, sem separar as de desenho de sistema. Mesmo assim ele corrige uma intuição: dez minutos a mais não compram, sozinhos, uma avaliação melhor. O que se faz com os minutos pesa mais do que quantos são.

::: limite O que não encontramos
Procuramos pesquisa empírica sobre a entrevista de **desenho de sistema**: como se divide o tempo, o que prevê a nota, se a nota prevê o trabalho. Não encontramos nesta busca. O que existe mede entrevista de **código**, no quadro ou na tela, ou observa profissionais projetando fora de uma seleção. Esta aula junta as duas linhas e avisa quando a ponte entre elas é inferência nossa.
:::

## O que se sabe sobre quem projeta bem, e sobre o começo
A ordem escopo, conta, desenho, detalhe parece bom senso. Há evidência sobre a primeira parte dela.

Cynthia Atman e colegas deram a mesma tarefa, projetar um parque infantil, a 19 profissionais experientes de engenharia, e compararam com 26 estudantes do primeiro ano e 24 do último. Todas as pessoas falavam o que pensavam. As experientes gastaram mais tempo na tarefa inteira, mais tempo delimitando o problema e reuniram mais informação, de mais categorias [@atman2007]. A autoria conclui que delimitar o problema e juntar informação são diferenças importantes entre quem começa e quem tem estrada.

Dois cuidados antes de transformar isso em regra. Primeiro, é uma comparação entre grupos: ela mostra que gente experiente delimita mais, e não que delimitar mais transforme alguém em experiente. Segundo, ali o tempo não era curto como o seu. Quem dobra o escopo em uma sala de quarenta e cinco minutos tira a outra metade de algum lugar.

## A ordem do roteiro não é a ordem do pensamento
Mary Shaw e Marian Petre reuniram, em 2024, o que se sabe sobre como projetistas de software percorrem alternativas. Um dos padrões vem do estudo de Kees Dorst e Nigel Cross com nove profissionais que projetavam uma lixeira para trens: a pessoa explora o problema, arrisca uma solução parcial, e a solução parcial mostra coisas novas sobre o problema [@shaw2024, p. 5]. As duas coisas evoluem juntas. No mesmo texto aparece o resultado de Raymonde Guindon: projetistas saltam entre níveis de abstração, mesmo quando foram treinados para ir de cima para baixo [@shaw2024, p. 5].

Isso cria uma tensão honesta com o roteiro. Se o pensamento salta, por que combinar uma fila de partes?

Porque o roteiro serve a quem escuta. Quem avalia não vê o seu pensamento; vê o que você põe na mesa. Uma conversa que salta sem aviso parece perdida, mesmo quando o raciocínio está certo. A saída que propomos é permitir o salto e **anunciá-lo**: "isto que apareceu no desenho me faz voltar ao escopo; preciso de uma resposta". O salto vira evidência de que você aprende com o próprio desenho.

::: debate Fila ou vaivém?
**A fila** protege contra o erro mais caro, que é desenhar bem a coisa errada. O dado de Atman e colegas a favorece: quem tem experiência investe no começo [@atman2007].

**O vaivém** descreve melhor o trabalho real. O dado reunido por Shaw e Petre o favorece: problema e solução se ajustam mutuamente [@shaw2024, p. 5]. O roteiro de desenho publicado pela equipe de confiabilidade do Google tem cinco perguntas em ordem aproximada, e avisa que, na prática, se salta entre elas [@google2018].

As duas posições falam de coisas diferentes. Uma fala de *quanto* tempo o começo recebe; a outra, de *quantas vezes* se volta a ele. Um roteiro pode reservar oito minutos ao escopo e gastar cinco no início e três depois, quando o desenho fizer a pergunta que ninguém tinha feito. É assim que lemos: o roteiro controla totais, e não a ordem de cada frase.
:::

## O que fica com as aulas vizinhas
A conversa inteira cabe aqui; os pedaços têm aula própria.

- Os cinco primeiros minutos, com o que perguntar e a conta que vem em seguida, estão em [aula:abrircaso].
- Transformar o enunciado em fatos e pistas está em [aula:decodificar] e [aula:pistas].
- A conta com faixa de erro e a prova de como os erros se somam estão em [aula:ordemgrandeza].
- Por que entrevista estruturada prevê melhor, quanto prevê e o que a lei brasileira exige estão em [aula:contratar]. Os vieses de quem dá nota estão em [aula:viesavaliar], e a escala de notas, em [aula:rubrica].
- Um caso de negócio de trinta minutos, sem sistema para desenhar, está em [aula:cases30].

# imagine
## O relógio da rádio acerta no fim e engana no meio
A apresentadora protege o encerramento, e nisso a imagem ensina o principal: há partes que não podem ser as últimas a receber tempo. Ela também mostra que o ajuste se faz na hora, e não no fim.

A imagem engana em um ponto. No rádio, a apresentadora conhece a entrevista e o ouvinte não interrompe. Na sua sala há outra pessoa com um objetivo próprio, e ela pode mudar a pauta com uma pergunta. O roteiro da rádio é uma ordem; o seu é uma proposta que se combina no primeiro minuto e se recombina quando preciso.

Ela esconde ainda uma diferença de poder. A apresentadora decide o que cortar. Você decide menos: quem conduz pode querer mais do que você ia cortar. Por isso a frase de corte termina em pergunta.

# preveja
## "Eu vou perceber quando estiver atrasando"
A maioria de nós prevê mal o próprio tempo. Roger Buehler, Dale Griffin e Michael Ross pediram a pessoas que previssem quando terminariam tarefas acadêmicas e do dia a dia. As previsões foram otimistas demais. Falando em voz alta enquanto previam, elas imaginavam o futuro correndo bem e pouco consultavam o que já tinha acontecido em casos parecidos. Quando o experimento as levou a ligar a previsão à própria experiência, o otimismo sumiu [@buehler1994].

A consequência para o treino é direta, e é inferência nossa: não pergunte a si mesma "em quanto tempo eu faço o desenho?". Cronometre três desenhos e use a média. Se ela der treze minutos, o seu plano tem treze, e não dez.

Há um segundo motivo para não confiar na sensação. Andar atrasado e estar empolgado parecem a mesma coisa por dentro. O minuto 18 do desenho geral é agradável justamente porque o desenho está saindo.

## "Eu paro para pensar quando precisar"
A tese de mestrado de Courtney Schriek, em Utrecht, testou um jogo de cartas que obriga quem projeta a parar e perguntar por suposições, riscos e trocas. Ela marcou três paradas obrigatórias em uma sessão de duas horas: aos 15, aos 45 e aos 105 minutos [@schriek2016, p. 24]. Dos seis grupos de estudantes que usaram as cartas, quatro mudaram de linguagem de forma marcada quando a primeira parada começou, e só então passaram a falar de riscos e suposições [@schriek2016, p. 42].

Maryam Razavian e colegas chegaram perto do mesmo lugar por outro caminho. Em sessões de uma hora, com 12 grupos de estudantes, docentes faziam perguntas que desafiavam o raciocínio de alguns grupos. Das 22 vezes em que estudantes questionaram o próprio raciocínio, 16 vieram logo depois de uma pergunta de fora [@razavian2016]. O estudo é exploratório e avisa que o ganho depende de conhecer o assunto.

O detalhe que interessa é que as pessoas do primeiro estudo tinham as cartas na mesa desde o início. O que faltava era a hora marcada. A ponte para uma entrevista é nossa, e sugere uma prática barata: **escolha com antecedência o minuto em que vai parar para olhar o todo**. No plano da primeira passada, esse minuto é o 23, quando o desenho geral termina e faltam vinte e dois. A pergunta da parada é uma só: "com o que falta, o que esta pessoa ainda precisa ouvir de mim?".

## "Se eu falar o tempo todo, mostro raciocínio"
Falar e mostrar raciocínio são coisas diferentes. No estudo de Behroozi, Parnin e Brown, de 2022, a qualidade da fala foi medida também pela taxa de palavras com conteúdo, descontados os "então", "tá", "ok" [@behroozi2022, p. 297-298]. Quem fala para preencher silêncio produz som, e não informação. A seção "Linha a linha" separa os tipos de fala e diz qual deles atrapalha quem pensa.

## "Já fiz este caso, então vou bem"
Refazer o mesmo caso ajuda, e engana. Uma dissertação da Unifenas comparou duas formas de prova prática com 21 estudantes de medicina, que repetiram a avaliação três semanas depois. O formato da prova não mudou a nota. A segunda vez, sim: as notas subiram, nos dois formatos, o que a autora liga ao próprio efeito de ter sido testado [@matos2018].

Quem treina dez vezes a venda de ingressos melhora na venda de ingressos. Para saber se melhorou em desenhar, troque o caso e mantenha o relógio.

# rodar
## Um caso inteiro, com o que cada pessoa disse
Lívia mostrou como se anda no relógio. Falta ver uma conversa completa, com conteúdo, para que as partes deixem de ser rótulos. O caso, as pessoas e todos os números abaixo são inventados. Yara é a candidata, para uma vaga de nível principal. Otávio conduz.

**Enunciado, lido por Otávio:** "Desenhe a venda de ingressos com lugar marcado para a rede de teatros Cortina Aberta."

### Minutos 0 a 8: escopo
**Yara:** "Antes de começar, combino o tempo com você. Pensei em oito minutos de perguntas, cinco de conta, dez para um desenho geral, dois pontos a fundo e os últimos oito para riscos e fecho. Quer mudar algo?"

**Otávio:** "Pode ser. Talvez eu interrompa."

**Yara:** "Ótimo, interrompa. A primeira pergunta: hoje eles já vendem ingresso de algum jeito? O que dói?"

**Otávio:** "Vendem pelo site. Funciona no dia comum. No dia em que abre a venda do festival de inverno, o site cai, e no ano passado duas famílias chegaram com ingresso para a mesma cadeira."

**Yara:** "Então são duas dores diferentes: cair e vender a mesma cadeira duas vezes. Se eu só pudesse resolver uma, qual seria?"

**Otávio:** "A cadeira. O site lento irrita. Cadeira repetida vira briga na porta."

**Yara:** "Anotei: *nunca vender o mesmo lugar duas vezes* vale mais do que responder rápido. Agora tamanho. Quantos teatros e quantos lugares?"

**Otávio:** "Sessenta teatros, quatrocentos lugares em média, cinco sessões por semana. Costuma encher setenta por cento."

**Yara:** "E no festival?"

**Otávio:** "Vinte mil lugares abrem às dez da manhã. Esperam cento e cinquenta mil pessoas nos dez primeiros minutos."

**Yara:** "Quanto tempo a pessoa tem para pagar depois de escolher a cadeira?"

**Otávio:** "Hoje são oito minutos. Por quê?"

**Yara:** "Porque a cadeira fica presa enquanto isso. Acho que esse número vai aparecer de novo. Última: o que fica de fora? Suponho que revenda entre pessoas, programa de fidelidade e escolha de preço não entram."

**Otávio:** "Não entram."

**Yara:** "Fico com duas perguntas em aberto e uma suposição para cada. Suponho que o pagamento é de um serviço externo, e suponho que a regra de meia-entrada é validada na porta. Se alguma estiver errada, me avise."

*O que ficou na mesa:* a ordem entre as duas dores, dita por quem pediu; o volume comum e o do pior dia; o prazo de pagamento, que ninguém tinha oferecido; e duas suposições com nome de suposição.

### Minutos 8 a 13: conta
**Yara:** "No dia comum: sessenta vezes quatrocentos vezes cinco dá cento e vinte mil lugares por semana. Setenta por cento, oitenta e quatro mil. Doze mil por dia. Em um dia de oitenta e seis mil segundos, isso é um ingresso a cada sete segundos. O dia comum não pede nada."

**Yara:** "No festival: cento e cinquenta mil pessoas, umas oito telas cada uma, em seiscentos segundos. Dá dois mil pedidos por segundo, quase tudo leitura. A escrita é menor: vinte mil lugares, uns dois e meio por compra, oito mil compras em dez minutos, treze por segundo."

**Otávio:** "Então qual é o problema?"

**Yara:** "Duas coisas. Leitura alta em um pedaço pequeno do dado: vinte mil cadeiras cabem na memória de qualquer máquina. E a cadeira presa. Se tudo vende em dez minutos, são trinta e três lugares por segundo. Com oito minutos de prazo, quatrocentos e oitenta segundos, trinta e três vezes quatrocentos e oitenta dá dezesseis mil. **Oitenta por cento da casa pode ficar presa por gente que ainda não pagou.** Com três minutos, seriam seis mil, trinta por cento."

**Otávio:** "Interessante. E se metade desistir?"

**Yara:** "Então metade dos dezesseis mil volta para a venda oito minutos depois, para quem já foi embora achando que esgotou. O prazo de pagamento é a decisão mais importante deste sistema, e hoje ele provavelmente é um valor que alguém digitou uma vez."

*O que ficou na mesa:* a conta não parou no volume. Ela achou o que aperta, e o que aperta é uma regra de negócio.

### Minutos 13 a 23: desenho geral
Yara desenha seis caixas e numera as setas enquanto fala.

**Yara:** "Um: a pessoa entra por uma sala de espera, que deixa passar um ritmo que o resto aguenta. Dois: ela vê o mapa de lugares em uma cópia em memória, que pode estar uns dois segundos atrasada. Três: ao escolher, o pedido vai à reserva, que é a dona da verdade sobre a cadeira, em um banco relacional. Quatro: o pagamento, externo. Cinco: a emissão do ingresso, que só acontece depois do pagamento confirmado."

**Otávio:** "O mapa atrasado não vai mostrar cadeira ocupada como livre?"

**Yara:** "Vai. A tela pode errar; a reserva, não. Se a pessoa clica em uma cadeira que acabou de sair, ela ouve isso na hora e escolhe outra. Eu aceito esse incômodo em troca de não ler do banco dois mil vezes por segundo."

**Yara:** "Vou percorrer uma compra inteira para ver se falta algo. Entro, espero, vejo o mapa, escolho a F12, a reserva prende por três minutos, pago, o ingresso sai. E se eu fechar o navegador depois de pagar? Falta uma seta: a emissão avisa por e-mail, então o ingresso não depende da tela aberta. Acrescento."

*O que ficou na mesa:* poucas caixas, um dono para o dado que importa e um defeito que ela mesma achou ao simular o uso.

```svg alt="Seis caixas em duas linhas. Em cima, pessoa, sala de espera e mapa em memória. Embaixo, reserva no banco, pagamento externo e emissão. Setas numeradas de um a cinco seguem a compra. A reserva está destacada em amarelo como dona da cadeira." legenda="Siga os números. A caixa amarela é a única que pode dizer que a cadeira é sua. O mapa pode estar atrasado sem causar venda dupla."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">leitura: 2.000 por segundo</text><text x="200" y="262" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">gravação: 33 por segundo</text><rect x="8" y="44" width="92" height="54" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="54.0" y="76" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Pessoa</text><rect x="140" y="44" width="118" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="199.0" y="68" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Espera</text><text x="199.0" y="87" font-size="15" text-anchor="middle" fill="#a9b7c6">aos poucos</text><rect x="292" y="44" width="100" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="342.0" y="68" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Mapa</text><text x="342.0" y="87" font-size="15" text-anchor="middle" fill="#a9b7c6">até 2 s atrás</text><rect x="276" y="178" width="118" height="54" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="335.0" y="202" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Reserva</text><text x="335.0" y="221" font-size="15" text-anchor="middle" fill="#a9b7c6">tem a cadeira</text><rect x="142" y="178" width="98" height="54" rx="8" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><text x="191.0" y="202" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Pagamento</text><text x="191.0" y="221" font-size="15" text-anchor="middle" fill="#a9b7c6">externo</text><rect x="6" y="178" width="98" height="54" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="55.0" y="202" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">Ingresso</text><text x="55.0" y="221" font-size="15" text-anchor="middle" fill="#a9b7c6">por e-mail</text><path d="M100 71L139 71" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="139.0,71.0 130.0,66.0 130.0,76.0" fill="#94a3b8"/><circle cx="119" cy="53" r="11" fill="#c084fc"/><text x="119" y="58" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">1</text><path d="M258 71L291 71" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="291.0,71.0 282.0,66.0 282.0,76.0" fill="#94a3b8"/><circle cx="274" cy="53" r="11" fill="#c084fc"/><text x="274" y="58" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">2</text><path d="M342 98L342 177" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="342.0,177.0 337.0,168.0 347.0,168.0" fill="#94a3b8"/><circle cx="342" cy="136" r="11" fill="#c084fc"/><text x="342" y="141" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">3</text><path d="M276 205L241 205" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="241.0,205.0 250.0,210.0 250.0,200.0" fill="#94a3b8"/><circle cx="259" cy="187" r="11" fill="#c084fc"/><text x="259" y="192" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">4</text><path d="M142 205L105 205" stroke="#94a3b8" stroke-width="2" fill="none"/><polygon points="105.0,205.0 114.0,210.0 114.0,200.0" fill="#94a3b8"/><circle cx="124" cy="187" r="11" fill="#c084fc"/><text x="124" y="192" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">5</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M100 71H342V205H105"/></circle></svg>
```

### Minutos 23 a 37: dois pontos a fundo
**Yara:** "Tenho catorze minutos para dois pontos. O primeiro que eu escolheria é a disputa pela mesma cadeira, porque é a dor número um. O segundo é o pagamento que não responde. Troca algum?"

**Otávio:** "Não. Vá na cadeira."

**Yara:** "Cada cadeira de cada sessão é uma linha, com três estados: livre, presa e vendida. Presa tem um dono e uma hora para vencer. Para prender, eu faço uma gravação só, com condição: *mude para presa se estiver livre, ou se o prazo de quem prendeu já venceu*. Se duas pessoas pedem a F12 no mesmo instante, o banco atende uma de cada vez naquela linha. A segunda encontra a condição falsa e recebe um não."

**Otávio:** "E três cadeiras juntas?"

**Yara:** "Tudo ou nada, na mesma transação, sempre pedindo as linhas na mesma ordem. Se cada pessoa pedisse em uma ordem diferente, duas compras poderiam ficar esperando uma pela outra."

**Otávio:** "Por que não uma trava distribuída em memória? É mais rápido."

**Yara:** "Seria mais rápido e me daria dois lugares para discordar sobre quem é a dona da cadeira. São trinta e três gravações por segundo, espalhadas em vinte mil linhas. O banco dá conta com folga, então não compro velocidade de que não preciso com um risco que o cliente disse ser o pior."

**Otávio:** "E se a máquina de uma pessoa estiver com o relógio errado?"

**Yara:** "O vencimento é comparado com a hora do banco, a mesma para todo mundo. A tela mostra uma contagem para ajudar, mas não decide."

*Minuto 30.* **Yara:** "Sete minutos para o pagamento. Eu mando cobrar e a resposta não vem. Três coisas podem ter acontecido: não chegou, chegou e falhou, chegou e deu certo. Não sei qual. Se eu liberar a cadeira, posso vender para outra pessoa algo já pago. Então criei um quarto estado: *em verificação*. A cadeira continua presa e o sistema pergunta ao serviço de pagamento, usando o mesmo número de pedido, o que aconteceu com aquele pedido."

**Otávio:** "E se ele nunca responder?"

**Yara:** "Tem limite. Depois de quinze minutos eu solto a cadeira, marco o pedido para estorno automático e aviso a pessoa. Isso cria um caso ruim, alguém que pagou e ficou sem lugar, e eu o prefiro a duas famílias na mesma cadeira. Mas essa preferência não é minha: é uma pergunta para quem cuida do atendimento."

*O que ficou na mesa:* mecanismo, alternativa recusada com número, limite de tempo e uma decisão devolvida a quem deve tomá-la. A teoria está em [aula:falhaparcial] e [aula:lockdist].

### Minutos 37 a 42: riscos e escolhas
**Yara:** "Paro aqui, mesmo com assunto. O que me preocupa. Primeiro, justiça: a sala de espera pode atender por ordem de chegada ou por sorteio entre quem chegou até as dez. Ordem de chegada premia quem tem internet melhor. Eu levaria essa escolha para a rede, com as duas opções escritas. Segundo, compra automática por robôs, que não tratei. Terceiro, o prazo: baixar de oito para três minutos pode expulsar quem paga devagar. Eu testaria em uma sessão comum antes do festival."

**Otávio:** "O que você recusou?"

**Yara:** "Separar estoque, reserva e pagamento em serviços com bancos próprios. A rede tem uma equipe pequena, o volume de escrita é baixo, e eu perderia a transação que garante a cadeira. Eu revisaria isso se outra empresa precisasse vender os mesmos lugares."

### Minutos 42 a 45: fecho
**Yara:** "Três frases. A cadeira tem um dono só, o banco da reserva, e tudo mais pode estar atrasado. O que me preocupa é o prazo de pagamento, porque ele prende até oitenta por cento da casa. Eu começaria medindo, na próxima venda grande, quanto tempo as pessoas levam para pagar de verdade."

**Yara:** "E uma pergunta minha: do que eu disse, o que você teria questionado mais?"

## O que Otávio escreveu
Dez minutos depois, com a sala vazia, Otávio preenche a ficha. Ela é o único pedaço da conversa que as outras pessoas da decisão vão ler.

- **Entende o problema.** "Separou *cair* de *vender duas vezes* e perguntou qual vinha primeiro. Perguntou o prazo de pagamento sem eu dar pista."
- **Acha o que aperta.** "Descartou o dia comum em uma frase. Chegou às dezesseis mil cadeiras presas. Não disse de onde tirou as oito telas por pessoa."
- **Desenho.** "Seis caixas. Simulou uma compra e corrigiu a emissão sozinha."
- **Profundidade.** "Gravação com condição, compra de várias cadeiras, relógio do banco. No pagamento, criou estado *em verificação* e pôs limite de quinze minutos."
- **Julgamento.** "Recusou a trava em memória e os serviços separados, os dois com o número de gravações. Devolveu três decisões à rede."
- **Dúvida.** "Não sei se ela conhece venda no balcão. Pergunto na próxima etapa."

Compare com a ficha que ele escreveria se ela tivesse feito o mesmo desenho sem dizer os motivos: "seis caixas, banco relacional, sala de espera, pareceu segura". O sistema seria igual. A prova, não.

Dois traços dessa ficha merecem imitação de quem avalia. Ela registra **o que foi dito**, e não adjetivos. E separa a dúvida da nota, em vez de descontar em silêncio.

## O que cada parte deixou como prova
Ouvir a conversa engana, porque ela flui. Leia agora como quem precisa preencher uma ficha de avaliação depois.

| Parte | Pergunta de quem avalia | Prova que ficou | O que a enfraqueceria |
|---|---|---|---|
| Escopo | entende antes de resolver? | ordenou duas dores com uma pergunta | lista de perguntas decorada, sem usar as respostas |
| Conta | acha o que aperta? | 16 mil cadeiras presas | parar em "dois mil por segundo" |
| Desenho | organiza e confere? | simulou uma compra e achou uma seta a menos | doze caixas com nomes de produto |
| A fundo | conhece o mecanismo e o motivo? | gravação com condição, e por que não a trava | dizer o nome da técnica sem o caso de falha |
| Riscos | julga? | recusou uma opção com número e gatilho | "não vejo grandes riscos" |
| Fecho | resume e prioriza? | três frases e um primeiro passo | repetir o desenho inteiro |

Três detalhes merecem uma segunda leitura.

**A melhor prova custou uma pergunta de dez segundos.** "Quanto tempo a pessoa tem para pagar?" não está em lista nenhuma de perguntas famosas. Ela apareceu porque Yara imaginou a cadeira entre o clique e o pagamento.

**As decisões voltaram três vezes para quem devia tomá-las**: a ordem da fila, a pessoa que pagou e ficou sem lugar, o prazo. Isso não é fugir da resposta. Ela deu a própria preferência e disse de quem é a palavra final.

**Ela não disse nome de produto.** Otávio pode perguntar qual banco, e ela deve saber responder. O nome vem depois do motivo.

## Onde Yara perdeu tempo, porque ninguém faz tudo certo
A conversa acima é boa, e não é perfeita. Uma avaliadora atenta anotaria:

- Ela não perguntou como a rede vende na bilheteria. Se houver venda no balcão pelo mesmo estoque, o desenho precisa atender os dois.
- Os robôs apareceram como frase, no fim. Em uma venda com cento e cinquenta mil pessoas, mereciam uma pergunta no escopo.
- O número de oito telas por pessoa saiu do nada e não foi dito como suposição. A conta de leitura depende dele por inteiro.
- Ela falou em medir "na próxima venda grande" sem dizer o que faria com o resultado. Uma frase resolveria: "se nove em cada dez pagam em até dois minutos, o prazo de três serve".

Guarde o formato dessa lista. Ao treinar, escreva sempre as duas colunas: o que ficou provado e o que ficou devendo. A segunda é a que muda a próxima conversa.

# linhas
## Quanto tempo dar a cada parte, visto como conta
A primeira passada propôs 8, 5, 10, 14, 5 e 3 e avisou que é uma convenção. Dá para dizer mais: existe um raciocínio que explica por que ninguém deveria dar o mesmo tempo a tudo, e por que uma parte encolhe mais que as outras quando falta tempo.

A ideia é que cada minuto rende menos que o anterior. O primeiro minuto de escopo pode mudar o desenho inteiro; o décimo quinto quase nunca muda. Toda parte tem um rendimento que diminui. Se diminui, há um ponto em que o próximo minuto vale mais em outro lugar.

::: teorema Repartição do tempo
Sejam $v_1, \dots, v_n$ funções do tempo, cada uma crescente, com derivada contínua e estritamente decrescente em $t \ge 0$. Entre todas as divisões $t_i \ge 0$ com $\sum t_i = T$, uma divisão maximiza $\sum v_i(t_i)$ se, e somente se, existe um número $\lambda$ tal que
$$ v_i'(t_i) = \lambda \ \text{ quando } t_i > 0, \qquad v_i'(0) \le \lambda \ \text{ quando } t_i = 0 $$
:::
::: demonstracao
*Se vale a condição, é máximo.* Seja $s$ outra divisão qualquer. Como cada $v_i$ é côncava, ela fica abaixo da sua tangente: $v_i(s_i) \le v_i(t_i) + v_i'(t_i)(s_i - t_i)$. Se $t_i > 0$, o último termo é $\lambda (s_i - t_i)$. Se $t_i = 0$, é $v_i'(0)\, s_i \le \lambda s_i = \lambda(s_i - t_i)$. Somando em $i$, $\sum v_i(s_i) \le \sum v_i(t_i) + \lambda \left(\sum s_i - \sum t_i\right)$, e o parêntese é $T - T = 0$.

*Se é máximo, vale a condição.* Suponha $t_i > 0$ e $v_i'(t_i) < v_j'(t_j)$ para algum $j$. Passar uma quantidade pequena $\varepsilon$ de $i$ para $j$ muda a soma em $\varepsilon\,(v_j'(t_j) - v_i'(t_i)) + o(\varepsilon)$, positivo para $\varepsilon$ pequeno, e a divisão não seria máxima. Logo toda parte com tempo positivo tem derivada maior ou igual à de todas as outras. Entre duas partes com tempo positivo, as derivadas são iguais; chame esse valor de $\lambda$. Uma parte com tempo zero tem derivada no máximo $\lambda$. $\blacksquare$
:::

O problema é um exemplo clássico de otimização convexa; o livro de Boyd e Vandenberghe resolve um caso irmão, a divisão de potência entre canais de comunicação, com as mesmas condições [@boyd2004, p. 245]. Aqui $\lambda$ tem uma leitura simples de dizer: é o **preço do minuto**. Quando todas as partes estão bem servidas, um minuto a mais vale o mesmo em qualquer uma.

Para ver números, dê a cada parte um peso $w$, o máximo que ela pode render, e um ritmo $\tau$, o tempo em que ela já entregou perto de dois terços disso: $v(t) = w\,(1 - e^{-t/\tau})$. A derivada é $\frac{w}{\tau} e^{-t/\tau}$, e igualar a $\lambda$ dá $t = \tau \ln \frac{w}{\tau \lambda}$.

```python rodar
from math import exp, log

partes = {
    "escopo": (20, 4.0),
    "conta": (10, 2.5),
    "desenho": (20, 5.0),
    "dois pontos": (40, 9.0),
    "riscos": (15, 2.5),
    "fecho": (8, 1.5),
}


def minutos(preco):
    return {
        nome: max(0.0, ritmo * log(peso / (ritmo * preco)))
        for nome, (peso, ritmo) in partes.items()
    }


def repartir(total):
    baixo, alto = 1e-9, 100.0
    for _ in range(80):
        meio = (baixo + alto) / 2
        if sum(minutos(meio).values()) > total:
            baixo = meio
        else:
            alto = meio
    return minutos(alto), alto


for total in (45, 30, 14):
    plano, preco = repartir(total)
    print(f"{total} minutos, preço {preco:.2f} por minuto")
    print("  " + ", ".join(f"{n} {t:.0f}" for n, t in plano.items()))
```

Os pesos e ritmos são inventados, e foram escolhidos para que os 45 minutos dessem algo próximo do plano da aula. Por isso a primeira linha não prova nada. As outras duas ensinam.

- **Com 30 minutos, tudo encolhe, mas não por igual.** Os dois pontos a fundo perdem cinco minutos; o fecho perde um.
- **Com 14 minutos, a parte longa cai de 16 para 5**, e o fecho ainda fica com um. Partes curtas e de rendimento rápido resistem; a parte longa absorve.
- **O preço do minuto sobe** de 0,73 para 2,58. Uma digressão de dois minutos custa três vezes e meia mais em uma conversa de quatorze do que em uma de quarenta e cinco.

```svg alt="Três barras empilhadas. Com 45 minutos, 8, 4, 9, 16, 5 e 3. Com 30 minutos, 5, 3, 5, 11, 4 e 2. Com 14 minutos, 3, 1, 2, 5, 2 e 1." legenda="A mesma pessoa, com três durações. Siga a faixa rosa: ela é a maior sempre e é a que mais encolhe em minutos."
<svg viewBox="0 0 400 256" font-family="system-ui"><rect width="400" height="256" fill="#0f1419"/><text x="14" y="26" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">45 minutos</text><rect x="14.0" y="34" width="65.6" height="28" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><text x="46.8" y="53" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">8</text><rect x="79.6" y="34" width="32.8" height="28" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="96.0" y="53" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">4</text><rect x="112.4" y="34" width="73.8" height="28" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="149.3" y="53" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">9</text><rect x="186.2" y="34" width="131.2" height="28" fill="#f472b6" stroke="#0f1419" stroke-width="2"/><text x="251.8" y="53" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">16</text><rect x="317.4" y="34" width="41.0" height="28" fill="#c084fc" stroke="#0f1419" stroke-width="2"/><text x="337.9" y="53" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">5</text><rect x="358.4" y="34" width="24.6" height="28" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="370.7" y="53" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">3</text><text x="14" y="88" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">30 minutos</text><rect x="14.0" y="96" width="41.0" height="28" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><text x="34.5" y="115" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">5</text><rect x="55.0" y="96" width="24.6" height="28" fill="#facc15" stroke="#0f1419" stroke-width="2"/><text x="67.3" y="115" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">3</text><rect x="79.6" y="96" width="41.0" height="28" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="100.1" y="115" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">5</text><rect x="120.6" y="96" width="90.2" height="28" fill="#f472b6" stroke="#0f1419" stroke-width="2"/><text x="165.7" y="115" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">11</text><rect x="210.8" y="96" width="32.8" height="28" fill="#c084fc" stroke="#0f1419" stroke-width="2"/><text x="227.2" y="115" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">4</text><rect x="243.6" y="96" width="16.4" height="28" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><text x="251.8" y="115" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">2</text><text x="14" y="150" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">14 minutos</text><rect x="14.0" y="158" width="24.6" height="28" fill="#6aaeff" stroke="#0f1419" stroke-width="2"/><text x="26.3" y="177" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">3</text><rect x="38.6" y="158" width="8.2" height="28" fill="#facc15" stroke="#0f1419" stroke-width="2"/><rect x="46.8" y="158" width="16.4" height="28" fill="#34d399" stroke="#0f1419" stroke-width="2"/><text x="55.0" y="177" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">2</text><rect x="63.2" y="158" width="41.0" height="28" fill="#f472b6" stroke="#0f1419" stroke-width="2"/><text x="83.7" y="177" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">5</text><rect x="104.2" y="158" width="16.4" height="28" fill="#c084fc" stroke="#0f1419" stroke-width="2"/><text x="112.4" y="177" font-size="15" text-anchor="middle" fill="#14181d" font-weight="700">2</text><rect x="120.6" y="158" width="8.2" height="28" fill="#fb8b8b" stroke="#0f1419" stroke-width="2"/><rect x="14" y="208" width="14" height="14" rx="3" fill="#6aaeff"/><text x="34" y="221" font-size="15" text-anchor="start" fill="#e6edf3">escopo</text><rect x="144" y="208" width="14" height="14" rx="3" fill="#facc15"/><text x="164" y="221" font-size="15" text-anchor="start" fill="#e6edf3">conta</text><rect x="274" y="208" width="14" height="14" rx="3" fill="#34d399"/><text x="294" y="221" font-size="15" text-anchor="start" fill="#e6edf3">desenho</text><rect x="14" y="232" width="14" height="14" rx="3" fill="#f472b6"/><text x="34" y="245" font-size="15" text-anchor="start" fill="#e6edf3">dois pontos</text><rect x="144" y="232" width="14" height="14" rx="3" fill="#c084fc"/><text x="164" y="245" font-size="15" text-anchor="start" fill="#e6edf3">riscos</text><rect x="274" y="232" width="14" height="14" rx="3" fill="#fb8b8b"/><text x="294" y="245" font-size="15" text-anchor="start" fill="#e6edf3">fecho</text></svg>
```

A segunda leitura justifica a regra da primeira passada, "o meio absorve". E ela muda se os pesos mudarem. Se quem conduz disser que quer ver profundidade, o peso dos dois pontos sobe e outra parte paga. A pergunta "prefere mais tempo onde?" no minuto zero é um jeito de perguntar o peso.

## Reservar o fim vale mais que correr
O modelo acima supõe que você controla cada minuto. Você não controla. O escopo rende uma conversa boa, a conta empaca, o desenho pede correção. O que acontece com o fecho?

::: teorema O bloco que estica
Suponha que as partes antes do detalhe atrasem, somadas, $D$ minutos em relação ao plano, que o detalhe tenha $e$ minutos planejados e possa encolher até zero, e que riscos e fecho gastem o planejado. Se o detalhe absorve o atraso, o fim fica intacto exatamente quando $D \le e$. Se o detalhe mantém seus $e$ minutos, o fim fica intacto exatamente quando $D \le 0$.
:::
::: demonstracao
O detalhe começa $D$ minutos depois do planejado. No primeiro caso ele dura $\max(0, e - D)$ e termina no horário planejado se $e - D \ge 0$; se $D > e$, ele começa depois do horário em que deveria acabar, e o fim perde $D - e$. No segundo caso ele dura $e$ e termina $D$ depois do planejado, o que preserva o fim só quando $D \le 0$. $\blacksquare$
:::

O enunciado é curto e o efeito é grande, porque atraso é o caso comum. O programa sorteia conversas em que cada parte gasta, em média, 16% mais que o previsto.

```python rodar
from random import Random

PLANO = (8, 5, 10, 14, 5, 3)
SORTEIOS = 20_000


def conversa(sorteio, protege_fim):
    relogio = 0.0
    for parte, plano in enumerate(PLANO):
        if parte == 5:
            return 45 - relogio
        gasto = plano * sorteio.lognormvariate(0.1, 0.3)
        if protege_fim and parte == 3:
            gasto = min(gasto, max(0.0, 37 - relogio))
        relogio += gasto


def medir(protege_fim):
    sorteio = Random(45)
    sobras = [conversa(sorteio, protege_fim) for _ in range(SORTEIOS)]
    inteiro = sum(s >= 3 for s in sobras) / SORTEIOS
    nenhum = sum(s <= 0 for s in sobras) / SORTEIOS
    return inteiro, nenhum


for nome, protege in (
    ("segue o plano", False),
    ("reserva o fim", True),
):
    inteiro, nenhum = medir(protege)
    print(f"{nome}: fecho inteiro {inteiro:.0%}, sem fecho {nenhum:.0%}")
```

Sem regra, dois terços das conversas terminam sem fecho nenhum. Com a regra de encerrar o detalhe no minuto 37, isso cai para um décimo. O sorteio supõe atrasos independentes e uma média inventada, então leia a direção e não a casa decimal.

Um detalhe do resultado incomoda: mesmo com a reserva, só 44% das conversas têm os três minutos de fecho inteiros. O motivo é que a parte de riscos também se alonga. A proteção precisa de **duas paradas**, uma no 37 e outra no 42. O terceiro exercício mede quanto essa segunda parada compra.

```svg alt="Barras com a parcela de conversas que terminam sem fecho. Seguindo o plano, 67 em cada 100. Reservando o fim, 10 em cada 100." legenda="Cada barra conta conversas sorteadas. As duas pessoas atrasam igual; muda só o que fazem no minuto 37."
<svg viewBox="0 0 400 214" font-family="system-ui"><rect width="400" height="214" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">de cada 100 conversas, quantas</text><text x="14" y="48" font-size="15" text-anchor="start" fill="#a9b7c6">terminam sem fecho</text><text x="14" y="82" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">segue o plano</text><rect x="14" y="92" width="330" height="24" rx="6" fill="#17202c"/><rect x="14" y="92" width="221" height="24" rx="6" fill="#fb8b8b"/><text x="388" y="110" font-size="18" text-anchor="end" fill="#fb8b8b" font-weight="700">67</text><text x="14" y="152" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">reserva o fim no minuto 37</text><rect x="14" y="162" width="330" height="24" rx="6" fill="#17202c"/><rect x="14" y="162" width="33" height="24" rx="6" fill="#34d399"/><text x="388" y="180" font-size="18" text-anchor="end" fill="#34d399" font-weight="700">10</text></svg>
```

## Pensar em voz alta são três coisas diferentes
Quase todo conselho sobre entrevista técnica manda "pensar em voz alta". A psicologia usa a expressão com um sentido estreito, e a diferença decide se falar ajuda ou atrapalha.

Em 1980, Anders Ericsson e Herbert Simon propuseram que uma pessoa pode falar o que está pensando sem mudar o acerto, e que ele muda quando a instrução pede algo a mais, como explicar ou descrever. Mark Fox, Ericsson e Ryan Best testaram essa proposta em uma metanálise de 94 estudos, com quase 3.500 participantes. Falar o pensamento teve efeito indistinguível de zero, $r = -\text{0,03}$. Pedir explicação é outro procedimento, e aí a previsão é de mudança no desempenho [@fox2011].

Jonathan Schooler, Stellan Ohlsson e Kevin Brooks acrescentam uma ressalva. Em quatro experimentos, verbalizar prejudicou problemas que dependem de um estalo, e não prejudicou os que se resolvem passo a passo [@schooler1993].

Com isso, separe:

| Tipo de fala | Exemplo | O que se espera |
|---|---|---|
| Soltar o que já está na cabeça | "trinta e três vezes quatrocentos e oitenta…" | pouco efeito sobre o acerto |
| Explicar para alguém | "escolho o banco porque o volume de escrita é baixo" | muda o pensamento, e pede tempo |
| Narrar para parecer ocupada | "então, tá, agora eu vou pensar aqui na parte…" | não informa |

A primeira linha descreve laboratório. A segunda é a que a entrevista de desenho pede, quase sempre sem dizer. **Explicar é trabalho a mais**, e trabalho a mais precisa de tempo no roteiro. É por isso que quatorze minutos servem a dois assuntos, e não a cinco. A ligação entre a metanálise e a divisão do tempo é inferência desta aula.

::: exemplo Pedir silêncio sem perder a sala
"Preciso de um minuto quieta para ordenar três opções. Volto e conto as três."

A frase faz quatro coisas: pede, diz quanto, diz para quê e promete o que vem depois. Depois do minuto, comece pelas opções, e não pelo caminho até elas: "são três; fico com a segunda, por causa do volume de escrita".
:::

## O que o quadro mostra e o que ele perde
Nicolas Mangano e colegas analisaram mais de catorze horas de desenho feito por oito duplas de profissionais em frente a um quadro branco. As sessões duraram em média uma hora e quarenta e sete minutos, sobre um mesmo enunciado de duas páginas [@mangano2015, p. 4 do manuscrito]. Três números deles servem ao seu roteiro.

- **As duplas paravam para revisar o que tinham feito a cada 9 minutos, em média, por 49 segundos** [@mangano2015, p. 16 do manuscrito]. Transporte com cuidado para a entrevista: quatro ou cinco paradas de um minuto em quarenta e cinco. No caso de Yara, elas são as passagens entre partes.
- **Elas simulavam o uso cerca de 18 vezes por sessão**, falando como o dado ou a pessoa andaria pelo desenho. Isso servia para propor, refinar, avaliar e descobrir consequências [@mangano2015, p. 15-16 do manuscrito]. Foi assim que Yara achou a seta que faltava.
- **Em 76% das vezes em que uma alternativa foi discutida, nada dela ficou no quadro** [@mangano2015, p. 17 do manuscrito].

O terceiro é o mais útil. Duas pessoas que trabalham juntas não precisam registrar a alternativa recusada, porque ambas estavam lá. Quem avalia você também estava, mas vai escrever a ficha depois, olhando para o quadro ou para uma foto dele. **Se a opção recusada não estiver escrita, ela pode não ter existido.** Reserve um canto com duas colunas, "escolhi" e "recusei porque", e uma linha para cada decisão. Custa dez segundos por linha. O conselho é nosso; o dado é deles.

As duplas usavam muito mais listas e desenhos livres do que notação formal [@mangano2015, p. 10 do manuscrito]. Você também pode. Uma caixa precisa de nome, dono e seta com verbo. Os níveis de detalhe estão em [aula:c4cont].

Em chamada de vídeo o quadro muda de natureza. A pessoa desenha em uma ferramenta que talvez nunca tenha aberto, e quem conduz vê uma tela, sem as mãos. Combine antes qual ferramenta será, e tenha um plano que não dependa dela: caixas em texto, uma por linha, com as setas escritas como "mapa lê de reserva". Um desenho em texto feito com calma informa mais do que um diagrama brigando com o cursor.

## Quatro saídas do plano, e quanto cada uma custa
O plano serve para ser refeito. Quatro situações respondem pela maior parte das mudanças que vemos em treino; a lista é experiência docente, e não estudo.

**A mudança de escala.** No minuto 30: "e se fossem dez festivais no mesmo dia?". Volte à conta em voz alta, por um ou dois minutos, e diga o que fica igual antes de dizer o que muda. No caso de Yara, as gravações passam de 33 para cerca de 330 por segundo, espalhadas em dez vezes mais cadeiras. A reserva continua servindo. A sala de espera e a cópia do mapa, que recebem vinte mil leituras por segundo, precisam de mais máquinas. Custo: três a cinco minutos, tirados do segundo ponto a fundo.

**A pergunta que abre um assunto novo.** "Como você faria a detecção de robôs?" Pergunte se a pessoa quer isso no lugar do que estava combinado. Se sim, troque. Se for curiosidade, responda em uma frase com a primeira medida que tentaria e volte. Custo: trinta segundos ou catorze minutos, e quem decide é a outra pessoa.

**A discordância.** "Eu não usaria banco relacional aqui." Antes de defender, peça o motivo. Pode ser um teste, uma preferência ou um dado que faltava. "O que você está vendo que eu não vi?" é uma pergunta honesta e compra tempo para pensar. Se o motivo mudar a conta, mude de opinião em voz alta. Se não mudar, diga o que teria de ser verdade para você concordar. Custo: dois minutos bem gastos, porque essa é a cena que mais se parece com o trabalho.

**O erro descoberto tarde.** No minuto 33 você percebe que a conta do escopo estava dez vezes menor. Diga na hora: "errei por dez; são trezentas e trinta, e não trinta e três. O banco ainda aguenta, o prazo de pagamento não muda, e a sala de espera precisa ser maior". Custo: um minuto. Esconder custa mais, porque quem conduz talvez já tenha notado.

O que as quatro têm em comum: a pessoa diz o que muda, o que fica e de onde sai o tempo.

## Falas para as passagens
O que mais se perde na hora é a frase que muda de assunto. Escreva as suas; estas servem de molde.

| Momento | O que dizer |
|---|---|
| Abertura | "Pensei em dividir assim. Prefere mais tempo em alguma parte?" |
| Fechar o escopo | "Tenho mais duas dúvidas. Vou supor isto e isto, e sigo." |
| Largar a conta | "120 ou 130 dá o mesmo desenho. Paro aqui." |
| Voltar ao escopo | "O desenho me trouxe uma pergunta que muda tudo: a bilheteria vende do mesmo estoque?" |
| Escolher o detalhe | "Eu iria na cadeira, porque é a maior dor. Prefere outro ponto?" |
| Ser interrompida | "Boa pergunta. Respondo agora em uma frase, ou guardo para os riscos?" |
| Cortar a si mesma | "Isso rende mais dez minutos. Paro para falar do que pode dar errado." |
| Não saber | "Não sei esse limite. Eu descobriria medindo assim." |

A última tem aula própria, [aula:naosei].

## O que muda quando a vaga é de principal
Títulos mudam de sentido entre empresas, e nenhuma régua pública define "principal". Dá para usar uma régua de responsabilidade. A SFIA, quadro internacional de competências digitais, descreve sete níveis. No quinto, a pessoa trabalha sob direção ampla, influencia decisões críticas do seu domínio e avalia várias soluções [@sfia5]. No sexto, tem autoridade definida sobre uma área significativa, incluindo aspectos técnicos, financeiros e de qualidade, influencia a formação da estratégia e fala com públicos de objetivos divergentes [@sfia6]. Tratar "sênior" como perto do quinto e "principal" como perto do sexto é leitura desta aula, e não da SFIA.

O contraste ajuda porque mostra o que **não** muda: a exigência técnica. O sexto nível acrescenta; não substitui. A pesquisa de Sabine Sonnentag aponta na mesma direção. Em 29 projetos de software, as 33 pessoas apontadas por colegas como excelentes, entre 200, não gastavam mais tempo que as outras em desenhar, programar ou testar. Participavam mais de reuniões de revisão e de consultas [@sonnentag1995]. É um estudo antigo, por indicação de colegas, e descreve trabalho, não entrevista.

Há também um aviso de quem ouviu muita gente nesses cargos. Will Larson conta que as empresas costumam ter processos fracos para o topo da carreira técnica, e que um erro comum é procurar alguém igual a quem é sênior, só que melhor em tudo [@larson2020, capítulo "Designing a Staff-plus interview loop"]. Ele descreve quatro jeitos diferentes de exercer o cargo: quem guia um time, quem cuida da direção de uma área, quem entra em problemas difíceis e quem estende o alcance de alguém da direção [@larson2020, capítulo "Staff engineer archetypes"]. É a leitura de um profissional a partir de conversas, e não um estudo. A utilidade para o seu roteiro é uma pergunta, feita antes do dia da entrevista: **que tipo de trabalho esta vaga faz, e o que a conversa de desenho quer ver?** Uma vaga que cuida da direção de uma área pesa a transição. Uma que entra em problemas difíceis pesa o segundo ponto a fundo.

Em termos de conversa, cinco coisas passam a ser esperadas.

| Assunto | Resposta sólida | O que se espera a mais de principal |
|---|---|---|
| Problema | pergunta volume e prazo | pergunta qual dor vale mais e quem perde se ela ficar |
| Opções | compara duas técnicas | inclui "não construir" e "comprar" entre as opções |
| Decisão | diz a escolha e o motivo | diz de quem é a decisão e o que a faria mudar |
| Transição | desenha o destino | diz como sair do sistema atual sem parar a venda |
| Depois | cita monitoramento | diz qual medida, com que limite, muda o plano |

O orçamento de tempo acompanha. Uma divisão possível para essa vaga é escopo 9, conta 4, desenho 8, dois pontos 13, transição e riscos 8, fecho 3. Continua somando 45. O desenho perde dois minutos, porque caixas são a parte que mais gente sabe fazer, e o julgamento ganha três.

### Os mesmos temas, com o peso deslocado
Vale ver a divisão de principal minuto a minuto, ainda com a Cortina Aberta.

- **0 a 9, escopo.** Além de volume e prazo: quem assina a mudança do prazo de pagamento? O que aconteceu no ano passado depois da cadeira repetida? A rede já tentou resolver? As respostas dizem se o problema é técnico ou se alguém já sabia e não pôde agir.
- **9 a 13, conta.** A mesma, com uma linha a mais: quantos dias por ano são de festival? Se forem três, pagar o ano inteiro por capacidade de festival é uma decisão, e merece ser dita. Falar de custo tem aula própria, [aula:custo60].
- **13 a 21, desenho.** As mesmas caixas, com uma marca em cada uma: já existe, compra, constrói.
- **21 a 34, dois pontos.** Um deles pode deixar de ser mecanismo e passar a ser fronteira: quem é a dona da cadeira quando a bilheteria e o site vendem do mesmo estoque?
- **34 a 42, transição e riscos.** Como se sai do sistema atual, com critério de parada e de volta.
- **42 a 45, fecho.** O que se decide, quem decide, quando se revê.

### Três perguntas que testam essa altura
Quem conduz costuma subir o nível com perguntas curtas. Reconheça o que cada uma procura.

1. **"E se você não puder contratar ninguém?"** Procura saber se o desenho depende de uma equipe que não existe. Uma boa resposta corta peças, e diz qual capacidade se perde.
2. **"Quem vai ser contra?"** Procura saber se você vê gente no sistema. Na Cortina Aberta, o prazo menor pode irritar quem atende ao telefone e ajuda pessoas que pagam devagar. Uma boa resposta nomeia a perda real desse grupo, e não a sua resistência.
3. **"O que faria você desistir desta ideia?"** Procura um limite. "Se o tempo mediano de pagamento passar de dois minutos, o prazo de três não serve, e eu voltaria à sala de espera como controle principal."

Nenhuma das três pede mais tecnologia. As três pedem que você tenha pensado no dia seguinte ao desenho.

### A mesma pergunta, duas respostas
**Otávio:** "Como você troca o site atual por esse?"

**Resposta sólida:** "Eu desenvolveria a reserva nova, testaria em paralelo e viraria em uma madrugada."

**Resposta de principal:** "A primeira coisa a mudar nem é o sistema: é o prazo de oito minutos, que é uma configuração, e já reduz a parte da casa que fica presa. Depois eu passaria um teatro pequeno para a reserva nova, com a antiga desligada só para ele, porque dois donos da mesma cadeira é o que queremos evitar. Se em quatro sessões não houver cadeira repetida nem reclamação de prazo, passam mais dez. Se houver, aquele teatro volta em um dia, e eu preciso que a rede aceite, antes, que essa volta pode acontecer. O festival fica para o segundo ano, a não ser que a rede queira correr o risco, e aí eu mostro o que falta testar."

A segunda não é mais técnica. Tem ordem, critério de parada, caminho de volta e uma conversa com quem paga. Também é mais comprida, e isso é um perigo: quem ouve pode ter perdido o fio na metade. Treine a versão de duas frases: "Mudo o prazo amanhã, porque é configuração. Depois troco teatro por teatro, cada um com um dono só, e com volta em um dia."

# quebre
## O que o experimento com 48 estudantes mostra, e o que ele não mostra
O estudo mais citado sobre entrevista técnica e pressão é de 2020. Behroozi, Shirolkar, Barik e Parnin sortearam estudantes para resolver o mesmo problema de programação em um quadro. Um grupo ficou sozinho em uma sala. O outro resolveu falando em voz alta diante de uma pessoa que observava.

| Medida | Em particular | Observado |
|---|---|---|
| Participantes na análise | 22 | 26 |
| Não resolveu a tarefa | 36,3% | 61,5% |
| Mediana de testes corretos, de 3 | 3 | 1 |
| Média de testes corretos, de 3 | 2,29 | 1,58 |

A diferença nas notas é significativa, com efeito de $d = \text{0,57}$ [@behroozi2020, p. 484-486]. Note o que muda conforme o número escolhido. O resumo diz que o desempenho cai a menos da metade, e isso é a **mediana**, de 3 para 1. Pela **média**, a queda é de cerca de 31%. As duas contas estão certas. Quem repete "metade" sem dizer de quê promete mais do que o dado entrega.

```svg alt="Dois pares de barras. Mediana: 3 testes certos sozinha e 1 observada. Média: 2,29 sozinha e 1,58 observada." legenda="Os mesmos dois grupos, resumidos de dois jeitos. A mediana salta porque a pessoa do meio de um grupo acertou tudo, e a do outro acertou um."
<svg viewBox="0 0 400 232" font-family="system-ui"><rect width="400" height="232" fill="#0f1419"/><text x="14" y="28" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">mediana de testes certos</text><text x="96" y="54" font-size="15" text-anchor="end" fill="#a9b7c6">sozinha</text><rect x="104" y="38" width="270" height="20" rx="4" fill="#34d399"/><text x="96" y="80" font-size="15" text-anchor="end" fill="#a9b7c6">observada</text><rect x="104" y="64" width="90" height="20" rx="4" fill="#fb8b8b"/><text x="104" y="106" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">de 3 para 1: cai 67%</text><text x="14" y="140" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">média de testes certos</text><text x="96" y="166" font-size="15" text-anchor="end" fill="#a9b7c6">sozinha</text><rect x="104" y="150" width="206" height="20" rx="4" fill="#34d399"/><text x="96" y="192" font-size="15" text-anchor="end" fill="#a9b7c6">observada</text><rect x="104" y="176" width="142" height="20" rx="4" fill="#fb8b8b"/><text x="104" y="218" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">de 2,29 para 1,58: cai 31%</text></svg>
```

Há três limites que mudam o uso do resultado nesta aula.

**Duas coisas mudaram juntas.** Quem estava observado também falava em voz alta. O experimento não separa o peso de cada uma. A metanálise de Fox, Ericsson e Best, com falas em condições de laboratório, encontrou efeito perto de zero para pensar em voz alta [@fox2011]. Se ela vale aqui, o suspeito principal é a plateia, e não a fala. A autoria de 2020 lembra outros trabalhos em que falar durante a tarefa aumentou erros [@behroozi2020, p. 489]. A questão está aberta.

**Quem observava não conversava.** A pessoa respondia "faça o melhor que puder" e mais nada [@behroozi2020, p. 483]. A autoria diz não saber se alguém que interage ajudaria ou atrapalharia [@behroozi2020, p. 488]. Uma entrevista de desenho é conversa. O resultado não se transporta inteiro para ela.

**São estudantes, em um problema de código.** Ninguém ali tinha uma vaga em jogo.

O que dá para levar é uma prudência: ser observada custa atenção, sobretudo no começo, que muitas pessoas do estudo descreveram como a parte mais difícil [@behroozi2020, p. 485]. É um bom motivo para que os primeiros minutos do seu roteiro sejam de perguntas, que você pode levar preparadas, e não de um desenho que precisa inventar.

## O segundo estudo tem um grupo de comparação frágil
Dois anos depois, Behroozi, Parnin e Brown compararam entrevistas gravadas, sem ninguém na sala, com as do quadro. As gravadas tiveram mais palavras com conteúdo por minuto (75,5 contra 63,7), e a fala foi considerada eficaz em 83% delas, contra 54% [@behroozi2022, p. 299]. Parece encerrar o assunto.

Leia o método antes. O grupo do quadro não foi sorteado junto: são os dados do estudo de 2020. O problema dele era outro. O limite de tempo era de 30 minutos, e o das gravações, de uma hora. Um grupo escrevia no quadro, o outro em um editor [@behroozi2022, p. 296-297]. A própria autoria avisa que as diferenças limitam a comparação de acerto [@behroozi2022, p. 300]. Quatro coisas mudaram ao mesmo tempo, e só uma delas era a presença de alguém.

Isso não torna o estudo inútil. Ele mostra que é possível avaliar bem sem plateia, o que interessa a quem desenha processos. Mas não serve para dizer a uma candidata "você perde tantos por cento por falar ao vivo".

## Um caso só mede pouco, mesmo bem conduzido
A medicina passou por este problema antes. Em 1975, Ronald Harden e colegas trocaram o exame clínico tradicional por uma série de estações curtas, cada uma com tarefa e lista de pontos definidas, para ter mais controle sobre o que se avaliava [@harden1975]. O formato se espalhou, e décadas de dados permitem perguntar o que o tornou confiável.

Michael Brannick, Habibe Erol-Korkmaz e Matthew Prewett reuniram 188 coeficientes de confiabilidade de 39 estudos. A média entre estações ficou em 0,66, com intervalo de 0,62 a 0,70, e subia com mais estações e com mais pessoas avaliando em cada uma. Habilidades de relação entre pessoas saíam menos confiáveis entre estações do que as clínicas [@brannick2011]. Cees van der Vleuten e Lambert Schuwirth resumem a tese mais forte da área: a confiabilidade depende menos de padronizar e mais de **amostrar**, isto é, de juntar várias observações, de várias pessoas, em vários contextos [@vandervleuten2005].

Traga isso para a sua sala. Uma conversa de quarenta e cinco minutos sobre venda de ingressos é **uma** observação. A pessoa pode ter ido mal porque nunca comprou ingresso na vida, e bem porque trabalhou em uma bilheteria. Duas consequências, que são inferência nossa:

- **Para quem avalia:** dois casos curtos, com duas pessoas, dizem mais do que um caso longo com uma. A conta de como a média de notas melhora está em [aula:rubrica].
- **Para quem é avaliada:** uma recusa depois de um caso é uma medida ruidosa. Aprenda com a devolutiva, e não conclua dela quem você é.

O conselho parece brigar com o que os defensores da estrutura dizem em [aula:contratar]. A briga é menor do que parece. Estrutura garante que as observações falem da mesma coisa; amostra garante que sejam suficientes. Um caso muito bem estruturado continua sendo um caso.

## Quem avalia não vê a mesma coisa que você
Ford, Barik, Rand-Pickett e Parnin analisaram 70 avaliações de entrevistas simuladas, feitas por gente de nove empresas. O critério se chamava "resolver problemas". Uma parte de quem avaliava lia aquilo como conhecimento de algoritmos; outra, como saber conversar enquanto resolve [@ford2017, p. 4]. Houve diferença entre empresas em cinco dos seis critérios, e, nos pares em que a análise localizou a diferença, uma mesma empresa aparecia sempre [@ford2017, p. 3].

São entrevistas de treino, em uma universidade, e as empresas eram parceiras do departamento. Mesmo assim o achado tem uma consequência para os quarenta e cinco minutos: **o peso de cada parte não está escrito no enunciado**. Perguntar por ele no início não é fraqueza. É a informação que mais muda a divisão do tempo.

Um critério daquele formulário merece crítica. Ele incluía manter contato visual e não se curvar na cadeira [@ford2017, p. 2]. Isso mede uma forma de estar na sala, e não a de projetar sistemas. Pessoas pensam olhando para o quadro, para a mesa, para lugar nenhum. Quem monta a ficha pode tirar essa linha sem perder nada do que precisa saber. Quem está sendo avaliada pode avisar uma vez, se quiser: "eu olho para o desenho enquanto penso; estou ouvindo".

## A preparação tem um custo, e ele não cai igual
Este curso ensina a treinar para uma conversa de quarenta e cinco minutos. Convém dizer quem paga por isso.

Stephanie Lunn e colegas ouviram 740 estudantes de computação de três universidades da Flórida. As horas de emprego, dentro ou fora da área, se associaram a quando e quanto a pessoa se preparou, com ligação bem mais forte para quem já trabalhava na área. E o preparo se associou ao número de ofertas recebidas [@lunn2021, p. 14-16]. São associações, em dados declarados pelas próprias pessoas, e a autoria recusa ler causa nelas [@lunn2021, p. 19]. Ela combina com o que Behroozi, Parnin e Barik leram em comentários de um fórum de programação, onde o tempo de treino aparece como uma das seis queixas recorrentes [@behroozi2019, p. 3].

No Brasil encontramos pouco. Um trabalho de graduação da Universidade Federal do Ceará ouviu 18 pessoas que recrutam engenheiros de software, em seis grupos. Na etapa técnica, três problemas de quem começa a carreira apareceram: superficialidade nos termos, falta de alinhamento de expectativa com o teste e apresentar trabalho que não fez [@setubal2023, p. 46]. Repare que o segundo é, em parte, falha de quem aplica o teste: expectativa se alinha dizendo qual é.

A consequência prática para você: treine a conversa, e não centenas de casos. Três casos treinados com relógio e devolutiva, e revistos, ensinam o que vinte lidos não ensinam. Essa proporção é experiência docente, não medida; o plano com intervalos está em [aula:planotreino].

## Quando o roteiro vira teatro
O roteiro pode dar errado de um jeito que ninguém nota na hora. A pessoa cumpre os minutos, passa por todas as partes, usa as frases certas e não responde ao que foi perguntado. Alguns sinais:

- O escopo tem as mesmas oito perguntas em qualquer caso.
- A conta é feita e nunca mais é usada.
- O detalhe é o assunto que a pessoa sabe, e não o que a conta apontou.
- O corte é anunciado com elegância em um momento em que quem conduz queria seguir.

O critério para separar método de teatro é uma pergunta: **alguma decisão do seu desenho seria diferente se a resposta do escopo fosse outra?** No caso de Yara, sim. Se o prazo de pagamento fosse de um minuto, a conta não teria apontado para ele, e o segundo ponto a fundo seria outro. Se nada mudaria, o escopo foi decoração.

Há uma versão mais recente do mesmo problema: roteiro gerado e lido. Nathalia Gomez e colegas testaram um entrevistador simulado por inteligência artificial com 20 estudantes; várias pessoas relataram ganho de confiança e de clareza ao explicar decisões, e problemas com o ritmo da conversa [@gomez2025, p. 1]. É um estudo pequeno, sem grupo de comparação, e mede percepção. Usar para treinar em voz alta parece razoável. Levar a resposta pronta para a sala é outra coisa, e [aula:usoia] trata de como declarar o uso.

## Quando não usar esta divisão
- **Conversa de trinta minutos.** Um ponto a fundo, e não dois. Encolha o detalhe primeiro, como a conta de repartição mostrou.
- **Quem conduz já trouxe um desenho.** O exercício é de crítica. Troque "desenho geral" por "o que eu entendi" e gaste o tempo em riscos.
- **Tarefa em casa com defesa.** O escopo já foi feito por escrito. Comece pela decisão.
- **Quem conduz quer explorar um assunto só.** Siga. Diga em uma frase o que está deixando de fora, para que a ausência seja uma escolha dos dois.

## Se é você quem conduz
Tudo isto muda de lado quando você está na outra cadeira. A autoria de 2020 oferece orientações que ela mesma chama de hipóteses a testar: deixar a pessoa pensar sozinha por uns minutos e pedir a explicação depois, e não durante [@behroozi2020, p. 489]. Somamos o que decorre desta aula.

1. Diga no convite quanto tempo dura, quais são os critérios e se haverá quadro, papel ou tela. A autoria do estudo com o fórum de programação recomenda exatamente isso, entregar os critérios antes [@behroozi2019, p. 2].
2. Abra com o peso: "me interessa mais o detalhe do que o desenho bonito".
3. Ofereça dois minutos de silêncio depois do enunciado, a todo mundo, e não só a quem parece precisar.
4. Avise o tempo no meio e faltando dez minutos. Medir se a pessoa olha o relógio não vale a perda do que ela não chegou a dizer.
5. Escreva a prova, e não a impressão: "recusou a trava com o número de gravações por segundo", em vez de "parece madura".
6. Garanta que as últimas perguntas sejam dela.

O item 4 é discutível, e vale discutir. Se a função exige conduzir reuniões com hora para acabar, administrar o tempo faz parte do que se avalia. Então diga isso antes. O injusto é avaliar uma habilidade em segredo.

# agora
::: exercicio Aquecimento
O plano é 8, 5, 10, 14, 5 e 3. Você termina o desenho geral no minuto 27. Em que minuto encerra o detalhe, quantos pontos cabem e o que diz para quem conduz?
:::
::: solucao
O detalhe continua terminando no minuto 37, então sobram dez minutos em vez de catorze. Cabem um ponto bem tratado ou dois curtos. Um ponto que chega até a falha precisa de seis a sete minutos no caso de Yara; dois não cabem. A frase: "tenho dez minutos para detalhe; faço um ponto até o fim ou dois por cima?". A resposta de quem conduz também informa o que ela valoriza.
:::

::: exercicio A cadeira presa
Uma casa menor da mesma rede abre 3.000 lugares, e tudo sairia em cinco minutos. O prazo de pagamento é de oito minutos. Quantos lugares podem ficar presos ao mesmo tempo? Que prazo limitaria os presos à metade da casa?
:::
::: solucao
São $3.000 / 300 = 10$ lugares por segundo. Em $480$ segundos, dariam $4.800$, mais do que a casa tem. A resposta é 3.000: **a casa inteira pode estar presa sem um único ingresso pago**. Para limitar a 1.500, o prazo é $1.500 / 10 = 150$ segundos, dois minutos e meio.

A conta é a mesma relação entre chegada, permanência e quantidade presente que está em [aula:little]. Ela supõe que as pessoas demoram o prazo inteiro, então é um pior caso. Diga isso ao apresentar: "no pior caso, e eu mediria o tempo real".
:::

::: exercicio A segunda parada
A simulação de "Linha a linha" mostrou que reservar o fim no minuto 37 deixa o fecho inteiro em menos da metade das conversas. Mude o programa para parar também os riscos no minuto 42 e compare.
:::
::: solucao
```python rodar
from random import Random

PLANO = (8, 5, 10, 14, 5, 3)
SORTEIOS = 20_000


def sobra_para_o_fecho(sorteio, paradas):
    relogio = 0.0
    for parte, plano in enumerate(PLANO[:-1]):
        gasto = plano * sorteio.lognormvariate(0.1, 0.3)
        if parte in paradas:
            gasto = min(gasto, max(0.0, paradas[parte] - relogio))
        relogio += gasto
    return 45 - relogio


for nome, paradas in (
    ("nenhuma parada", {}),
    ("parada no 37", {3: 37}),
    ("paradas no 37 e no 42", {3: 37, 4: 42}),
):
    sorteio = Random(45)
    sobras = (sobra_para_o_fecho(sorteio, paradas) for _ in range(SORTEIOS))
    inteiros = sum(s >= 3 - 1e-9 for s in sobras)
    print(f"{nome}: fecho inteiro em {inteiros / SORTEIOS:.0%}")
```
Duas paradas levam o fecho inteiro de 44% para 99%. O preço aparece em outro lugar: algumas conversas terminam com riscos curtos. Isso é aceitável porque o risco mais importante vem primeiro. Se você só consegue lembrar de um número durante a conversa, lembre do 37; se consegue de dois, 37 e 42.
:::

::: exercicio Quem encolhe mais
No modelo da seção "Linha a linha", cada parte rende $w_i (1 - e^{-t_i/\tau_i})$. Suponha que todas recebam algum tempo antes e depois de o total cair de $T$ para $T - \Delta$. Mostre que a parte $i$ perde $\Delta\, \tau_i / \sum_j \tau_j$, sem depender dos pesos. Confira com a passagem de 45 para 30 minutos.
:::
::: solucao
No ótimo, $t_i = \tau_i \ln \frac{w_i}{\tau_i \lambda} = \tau_i\left(\ln \frac{w_i}{\tau_i} - \ln \lambda\right)$. Se o preço passa de $\lambda$ para $\lambda'$, a parte $i$ muda em $-\tau_i (\ln \lambda' - \ln \lambda)$. A soma das mudanças é $-\Delta$, logo $\ln \lambda' - \ln \lambda = \Delta / \sum_j \tau_j$. Substituindo, a perda é $\Delta\,\tau_i/\sum_j \tau_j$. $\blacksquare$

Os ritmos somam $4 + \text{2,5} + 5 + 9 + \text{2,5} + \text{1,5} = \text{24,5}$. Com $\Delta = 15$, os dois pontos a fundo perdem $15 \times 9 / \text{24,5} \approx \text{5,5}$ minutos e o fecho perde $15 \times \text{1,5}/\text{24,5} \approx \text{0,9}$. O programa mostrou, arredondado, 16 para 11 e 3 para 2.

A lição tira o assunto do gosto: quem cede não é a parte menos importante. É a **mais lenta de render**. O peso decide quanto ela recebe; o ritmo decide quanto ela devolve.
:::

::: exercicio Conserte a fala
Reescreva em até três frases: "Então, eu usaria microsserviços, com Kafka e cache, porque escala melhor e é o que o mercado usa, e aí dá para crescer bastante."
:::
::: solucao
Uma versão, para o caso da Cortina Aberta: "Fico com um serviço só para a reserva, porque são trinta e três gravações por segundo e eu preciso de uma transação para garantir a cadeira. Separei a leitura do mapa em uma cópia em memória, que aguenta os dois mil pedidos por segundo e pode atrasar dois segundos. Eu separaria a reserva em outro serviço se uma segunda empresa passasse a vender os mesmos lugares."

O que mudou: cada escolha ganhou um número, uma troca e um gatilho. O nome dos produtos saiu, e ninguém sentiu falta. Outros erros com conserto estão em [aula:erros].
:::

::: exercicio Nível de qualificação: duas fichas, uma conversa
Uma empresa fictícia gravou, com consentimento, a entrevista de Ravi para uma vaga de principal. Duas pessoas avaliaram a mesma gravação sem conversar.

| Critério (1 a 5) | Avaliadora A | Avaliador B |
|---|---|---|
| Entende o problema | 5: "perguntou qual dor vinha primeiro" | 3: "gastou 14 minutos perguntando" |
| Desenho | 2: "ficou incompleto" | 2: "faltou a parte de pagamento" |
| Profundidade | 4: "um ponto, até a falha" | 2: "só cobriu um dos dois pontos" |
| Julgamento | 4: "recusou uma opção com número" | 4: "disse quando mudaria de ideia" |
| Comunicação | 5: "avisou cada corte" | 2: "ficou quieto duas vezes por um minuto" |

O convite dizia "45 minutos, desenho de sistema". Os critérios não foram enviados. Quem conduziu interrompeu no minuto 6 para contar uma história da empresa, por cinco minutos. (a) Onde as notas discordam sobre o fato e onde discordam sobre o valor do fato? (b) O que você recomenda para este caso? (c) O que muda no processo? Escreva até uma página.
:::
::: solucao
**Não há resposta única.** Esta é uma defensável, seguida dos critérios de correção.

*(a)* Em desenho e julgamento, os dois concordam. Nos outros três, **descrevem o mesmo fato e lhe dão valores diferentes**: quatorze minutos de perguntas, um ponto só, silêncio. Isso não se resolve revendo a gravação, porque ninguém viu errado. Resolve-se dizendo o que a vaga precisa. Há ainda um fato que nenhum dos dois registrou: cinco dos quatorze minutos de escopo foram de quem conduziu. Descontados, sobram nove, um a mais que a divisão comum.

*(b)* Eu não tiraria a média. A de A é 4,0; a de B, 2,6; o meio, 3,3, não descreve nenhuma leitura. Eu devolveria aos dois três perguntas por escrito, antes de conversarem: um ponto levado até a falha vale mais ou menos que dois por cima, para esta vaga? Um minuto de silêncio avisado é problema neste trabalho? A interrupção muda a sua nota de escopo? Se ainda houver dúvida, uma conversa curta sobre a parte que faltou, o pagamento, com vinte minutos e aviso prévio. A razão para dar essa chance é que a lacuna tem uma causa conhecida no processo, e não que Ravi "merece".

*(c)* Enviar os critérios no convite. Escrever, em cada critério, o que é nota 2 e o que é nota 4. Descontar do relógio o que quem conduz falar. Tirar "não ficou em silêncio" da comunicação, ou justificar por escrito por que a função precisa disso.

**Critérios de correção.** Uma boa resposta (1) separa fato de valor, em vez de dizer que alguém errou; (2) acha os cinco minutos escondidos; (3) recusa a média com um motivo; (4) propõe algo que valeria também para outras pessoas do mesmo processo; (5) admite o que não sabe, por exemplo se outras candidatas também foram interrompidas. Perde pontos quem decide por simpatia e quem transforma a solução em um processo novo de seis etapas.

**Outra resposta defensável:** manter a nota do processo como está e recusar, se as demais pessoas fizeram a mesma prova nas mesmas condições e a vaga exige amplitude. Ela só se sustenta se as condições foram mesmo iguais, e a interrupção põe isso em dúvida.
:::

## Uma pesquisa pequena que cabe em dois meses
**Pergunta.** Dizer à candidata o peso de cada parte muda como ela divide o tempo e melhora a concordância entre quem avalia?

**Desenho.** Vinte e quatro pessoas voluntárias, de uma comunidade ou de uma turma, em entrevistas simuladas de quarenta e cinco minutos com o mesmo caso fictício. Metade, sorteada, recebe os pesos no convite; a outra recebe só a duração. Quem conduz segue um roteiro fixo. Três pessoas dão nota às gravações sem saber o grupo.

**Medidas.** Minutos por parte, contados na gravação. Número de alternativas recusadas em voz alta. Concordância entre as três notas, por parte.

**Análise.** Diferença de médias com intervalo, e a lista completa dos resultados, mesmo os que não derem nada. Com doze por grupo, só uma diferença grande aparece: para uma diferença padronizada de 0,57, a do estudo de 2020 [@behroozi2020, p. 486], doze por grupo são poucas. Trate o resultado como piloto e use-o para calcular o tamanho do próximo.

**Ameaças.** Voluntária não é candidata, e não há vaga em jogo. Um caso só pode favorecer quem conhece venda de ingresso. Quem conduz pode adivinhar o grupo pela fala inicial. Grave com autorização, apague na data combinada e não use as gravações para avaliar ninguém de verdade; [aula:lgpd] explica o porquê.

# lembrar
## O que está firme e o que é costume
**Provado, dentro do modelo:** se cada minuto rende menos que o anterior, a melhor divisão iguala o valor do último minuto de cada parte; e, quando o tempo encolhe, cede mais quem rende mais devagar.

**Medido, com limites:** quem tem experiência em engenharia delimita mais o problema [@atman2007]. Profissionais ao quadro param para revisar a cada nove minutos, em média, e quase nunca deixam escrita a alternativa que recusaram [@mangano2015, p. 16-17 do manuscrito]. Ser observada enquanto fala reduziu o acerto de estudantes em um problema de código [@behroozi2020, p. 486].

**Costume, útil e discutível:** quarenta e cinco minutos, a ordem das partes, os números 8, 5, 10, 14, 5 e 3.

::: debate Explicar durante ou depois?
**Durante.** É o que a entrevista de desenho faz. Quem avalia vê o caminho, pode perguntar e pode ajudar. No trabalho, desenhar em conjunto também é assim.

**Depois.** A autoria do estudo de 2020 sugere que a pessoa resolva primeiro e explique em seguida, para separar a capacidade de resolver da reação à plateia [@behroozi2020, p. 489].

Um meio-termo cabe em quarenta e cinco minutos: dois ou três momentos de silêncio curto, avisados, cada um seguido de explicação. Quem escolhe "depois" ganha uma medida mais limpa do raciocínio e perde a conversa. Quem escolhe "durante" ganha a conversa e mede também o conforto com plateia. Se o trabalho tiver muita plateia, isso pode ser justo. O critério é declarar qual das duas coisas se quer medir.
:::

::: debate O relógio é seu ou de quem conduz?
Há quem defenda que administrar o tempo é parte do que se avalia em um nível alto, e que avisar estraga a medida. Há quem responda que uma regra escondida mede familiaridade com o jogo, e que familiaridade depende de quem já teve com quem treinar. O estudo com 740 estudantes dá peso ao segundo lado: preparo e condições de vida andam juntos [@lunn2021, p. 14-16].

Nossa posição: a habilidade pode ser avaliada, desde que seja anunciada. Diga "você administra os quarenta e cinco minutos". Quem lê isso no convite chega sabendo o que será visto.
:::

## Problemas em aberto
::: aberto Quem conduz ajuda ou atrapalha quando conversa?
No experimento de 2020, a pessoa que observava ficava calada, e a autoria diz não saber se alguém que interage melhoraria ou pioraria o desempenho [@behroozi2020, p. 488]. Para a entrevista de desenho, que é toda conversa, é a pergunta central. *Como investigar:* o mesmo caso, três condições sorteadas (silêncio, perguntas neutras em minutos fixos, conversa livre), com notas dadas por quem não sabe a condição. *Ameaça à validade:* "conversa livre" varia com quem conduz; seriam precisas várias pessoas conduzindo em todas as condições. *O que mudaria a conclusão:* se as perguntas neutras já recuperassem o que a plateia tirou, o problema seria o silêncio, e o conserto custaria quase nada.
:::

::: aberto O que vale para estudantes vale para profissionais?
Os dois experimentos usaram estudantes de uma universidade, e a autoria pede estudos com profissionais e com quem está de fato procurando emprego [@behroozi2022, p. 301]. A idade de carreira pode mudar tudo: mais prática em conversa técnica, mais a perder, menos treino recente de quadro. *Como investigar:* repetir o desenho com pessoas de cinco a vinte anos de experiência e um caso de arquitetura. *Ameaça:* quem aceita participar de estudo costuma ser quem se sente confortável com ele. *O que mudaria a conclusão:* efeito igual em profissionais indicaria que experiência não protege da plateia.
:::

## Para a segunda-feira
1. Escreva a sua divisão em um cartão, com as duas paradas marcadas: fim do detalhe e fim dos riscos.
2. Desenhe três casos com cronômetro. Anote quanto cada parte levou de verdade e corrija o cartão.
3. Grave um deles. Conte quantas alternativas recusadas aparecem **escritas**. Se for zero, comece por aí.
4. Treine três frases: a do minuto zero, a do corte e a do minuto de silêncio.
5. Peça a uma colega que mude a ordem no meio, e pratique dizer o que ficou para depois.

## O que levar para uma banca
Combine o relógio e pergunte o peso das partes. Faça a conta trabalhar: ela escolhe o que vai a fundo. Explique escolhas, em vez de narrar gestos. Deixe por escrito o que recusou. Pare duas vezes, uma para salvar os riscos e outra para salvar o fecho. Para uma vaga de principal, diga de quem é cada decisão, como se sai do que existe hoje e que medida faria você voltar atrás. E, se tudo sair da ordem, a pergunta que recompõe a conversa continua a mesma: o que esta pessoa ainda precisa ouvir de mim?
