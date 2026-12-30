# ideia
## Uma tarefa se entende sozinha para alguém, e nunca para todo mundo
A primeira passada deu três perguntas e um teste com uma pessoa de fora. Falta dizer o que "sozinha" significa, porque a palavra promete demais. Nenhum texto carrega tudo. "2 caixas de 55 reais, com frete de 20" só funciona porque Téo sabe o que é frete, onde fica a tela de pedidos e que a cooperativa entrega por caixa. Uma pessoa contratada hoje, em outro país, precisaria de mais. Quem escreveu precisaria de menos.

::: definicao Tarefa autônoma, nesta aula
Uma tarefa é autônoma para uma **leitora** $L$ e um conjunto de **decisões** $D$ quando $L$, com o que já sabe e com o que o texto traz ou aponta, consegue tomar cada decisão de $D$ do mesmo modo que quem pediu tomaria, sem perguntar. As decisões que nos interessam são quatro: começar ou não, escolher entre dois caminhos, saber que terminou e julgar se ainda vale a pena.
:::

A definição é nossa e tem três consequências práticas. A autonomia depende de quem lê, e por isso não se mede só pelo texto. Ela depende das decisões: um cartão pode servir para começar e falhar na hora de terminar, como o "melhorar a tela". E ela admite apontar: um cartão com uma ligação para a regra de frete continua autônomo, desde que a leitora consiga abrir a ligação.

Repare também no que a definição **não** pede. Ela não exige que a leitora faça o que o autor faria. Exige que ela decida do mesmo modo **o que foi decidido** e fique livre no resto. O resultado é combinado, e o caminho é de quem faz.

```svg alt="Quatro barras, uma para cada leitora: quem estava na conversa, quem é do time, quem chega daqui a um ano e quem é de fora; a parte que o cartão precisa trazer cresce de uma para a outra" legenda="Cada barra é tudo o que a leitora precisa para decidir. A parte azul ela já sabe. A amarela tem de estar no cartão ou a um clique dele. Proporções ilustrativas."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><text x="20" y="22" font-size="15" fill="#e6edf3" text-anchor="start">quem estava na conversa</text><rect x="20" y="30" width="360" height="26" rx="6" fill="#facc15"/><rect x="20" y="30" width="270" height="26" rx="6" fill="#6aaeff"/><text x="20" y="84" font-size="15" fill="#e6edf3" text-anchor="start">quem é do time</text><rect x="20" y="92" width="360" height="26" rx="6" fill="#facc15"/><rect x="20" y="92" width="200" height="26" rx="6" fill="#6aaeff"/><text x="20" y="146" font-size="15" fill="#e6edf3" text-anchor="start">quem chega daqui a um ano</text><rect x="20" y="154" width="360" height="26" rx="6" fill="#facc15"/><rect x="20" y="154" width="120" height="26" rx="6" fill="#6aaeff"/><text x="20" y="208" font-size="15" fill="#e6edf3" text-anchor="start">quem é de fora</text><rect x="20" y="216" width="360" height="26" rx="6" fill="#facc15"/><rect x="20" y="216" width="60" height="26" rx="6" fill="#6aaeff"/><rect x="20" y="272" width="16" height="16" rx="3" fill="#6aaeff"/><text x="44" y="286" font-size="15" fill="#e6edf3" text-anchor="start">já sabe</text><rect x="190" y="272" width="16" height="16" rx="3" fill="#facc15"/><text x="214" y="286" font-size="15" fill="#e6edf3" text-anchor="start">precisa ler</text></svg>
```

## Os inventores do cartão queriam um texto incompleto
O título desta aula contraria uma tradição respeitável, e é bom saber disso cedo. Em agosto de 2001, Ron Jeffries descreveu a história de usuário, a tarefa curta da Programação Extrema, com três partes: **cartão, conversa e confirmação**. O cartão não contém toda a informação. Traz o bastante para identificar o pedido e lembrar as pessoas do que se trata. O pedido em si passa pela conversa. E a confirmação, o teste de aceite, dá a certeza que nem conversa nem documento dão [@jeffries2001].

Nessa tradição, um cartão que dispensa a conversa é um defeito. Ele convida cada pessoa a trabalhar calada, com a cliente longe. A outra tradição vem de quem recebe o cartão. Juliana Medeiros coletou dados durante dez meses em seis empresas, três delas no Brasil, e fez 59 entrevistas para a tese que defendeu na Universidade Federal de Pernambuco. As pessoas que programavam reclamavam de duas coisas ao mesmo tempo: o texto era longo demais e insuficiente. Era escrito para a cliente aprovar, com palavras que não ajudavam, e deixava de fora regras de validação, restrições técnicas e critérios de aceite [@medeiros2017, p. 72-73].

| | Cartão como lembrete | Cartão como instrução |
|---|---|---|
| Onde mora o pedido | Na conversa | No texto |
| O que o cartão faz | Lembra que a conversa precisa acontecer | Substitui a conversa que não vai acontecer |
| Supõe | A pessoa que pediu está por perto e disponível | A leitora está longe, no espaço ou no tempo |
| Falha típica | A conversa aconteceu e ninguém anotou | O texto fechou cedo uma decisão que ninguém tinha entendido |

As duas tradições concordam em um ponto que quase ninguém nota: **a confirmação é escrita**. Jeffries, que confia na conversa para quase tudo, não confia nela para dizer quando acabou. É por isso que esta aula trata a prova como a última parte a ser cortada.

A saída que propomos é de sequência. A conversa produz o entendimento; o cartão guarda o que a conversa decidiu. "Escreva para quem não estava lá" não quer dizer "não converse". Quer dizer que a conversa de sexta precisa sobreviver até segunda, e até a segunda de outro ano.

## A conversa tem reparo barato; o texto não tem
Por que um pedido claro na boca vira um cartão obscuro? Herbert Clark e Susan Brennan explicaram o mecanismo em 1991. Conversar é construir **terreno comum**: a cada fala, as pessoas buscam sinais de que foram entendidas o bastante para o propósito daquele momento. Um aceno, um "ahã", uma cara de dúvida. O meio muda o preço desses sinais [@clark1991].

Eles listam custos, e a lista cabe inteira em um cartão. Formular e produzir são pagos por quem fala. Receber e entender são pagos por quem ouve. Os demais, como o da demora e o do reparo, são pagos pelos dois [@clark1991, p. 142]. Em uma conversa, o reparo custa um segundo: "que total?". Em mensagem escrita, o reparo iniciado por outra pessoa fica caro, e por isso compensa revisar antes de enviar.

A escrita tem duas vantagens que a fala não tem. Quem escreve pode revisar antes. Quem lê pode voltar ao texto depois. Um bom cartão explora as duas. O mau cartão fica com o pior dos dois mundos: foi escrito com a pressa da fala e será lido sem o reparo da fala.

## Quem escreve acha que foi claro, e isso não é descuido
Dalva não foi preguiçosa ao escrever "arrumar o total". Para ela, a frase estava completa. Justin Kruger e colegas fizeram cinco experimentos sobre mensagens eletrônicas e encontraram um padrão: as pessoas acreditam que se comunicam por escrito melhor do que de fato se comunicam. Os dois últimos experimentos ligam o excesso de confiança à dificuldade de sair do próprio ponto de vista. Quem escreve "ouve" a frase com a entonação que quis dar, e a leitora recebe só as letras [@kruger2005]. O estudo tratou de tom e emoção; levar a conclusão para tarefas é uma extensão nossa. A aula [aula:visoes] traz outros experimentos dessa família.

O mesmo acontece onde a consequência é maior e o treino é longo. Lawrence Shattuck estudou quatro batalhões do Exército dos Estados Unidos. Cada comandante escreveu uma ordem com a sua intenção. Depois, um imprevisto mudava o cenário, e o pesquisador comparava o que cada subordinado faria com o que o comandante esperava. Em 32 episódios, os próprios comandantes julgaram que a resposta batia com a intenção em 17. Tirando três acertos por coincidência e três que só pareciam iguais, sobraram 11, ou 34% [@shattuck2000].

O tempo de convivência não mostrou ligação com o acerto: havia gente com uma semana e gente com 21 meses de trabalho em comum [@shattuck2000]. Com 32 episódios, a faixa de incerteza é larga (de 20% a 52%, pela nossa conta, que ainda finge que os episódios são independentes). A lição que cabe é modesta: nem a forma padronizada nem a convivência garantem que a intenção chegou. É preciso conferir.

## Cinco vizinhos que o cartão costuma engolir
| Nome | Responde a | Onde estudar |
|---|---|---|
| Tarefa | O que muda agora, para quem, e como saber | Esta aula |
| Definição de pronto | O que vale para **todos** os itens | [aula:dod] |
| Decisão de arquitetura | Por que este caminho, e o que foi recusado | [aula:adr] |
| Rastro | Que commit atendeu a este pedido | [aula:rastrearmudanca] |
| Estimativa | De que tamanho parece ser | [aula:estimativa] |

A confusão mais cara é com a segunda linha. Se o time copia "testes passando, código revisado, sem falha de segurança" em cada cartão, a prova própria do cartão some no meio do texto igual. O que vale para todos mora em um lugar só. O cartão fica com o que é dele: **2 caixas dão 130**.

A definição de "preparado para começar", que alguns times usam como porta de entrada, também está na aula de definição de pronto. Aqui fica um aviso, que a parte sobre falhas retoma: porta de entrada confere se há letras no campo.

# imagine
## O bilhete da vizinha acerta na prova e esconde quem escolhe a planta
**Onde acerta.** "Se a terra grudar no dedo, está boa" é uma prova de verdade. A vizinha confere sozinha, com o que tem à mão, e a resposta é sim ou não. O bilhete também diz o motivo, "seca em dois dias", e o motivo resolve o caso que você não previu. Se fizer muito calor, ela entende que pode adiantar o copo.

**Onde engana.** Você conhece a sua samambaia há anos. O bilhete sai certo na primeira tentativa porque o problema já está entendido. Em um time, a metade difícil costuma vir antes do bilhete: ninguém sabe ainda por que a planta seca. Escrever bem uma causa errada produz uma vizinha eficiente regando a planta que precisava de sombra.

**O que esconde.** A vizinha aceitou por gentileza, e pode dizer "esta semana não posso". Quem recebe um cartão no quadro raramente tem a mesma liberdade. E há uma terceira interessada que não escreve bilhete: a planta. No quadro da cooperativa, ela é a cliente que paga dois fretes e não sabe que existe um cartão sobre isso.

# preveja
## Quem relata sabe o que falta, e mesmo assim não escreve
Diante de um cartão ruim, a previsão comum é: "essa pessoa não sabe o que o time precisa". A melhor pesquisa sobre o assunto mostra que, em geral, ela sabe.

Thomas Zimmermann e colegas perguntaram a quem conserta e a quem relata defeitos nos projetos Apache, Eclipse e Mozilla. Depois de descartar respostas inconsistentes, ficaram 130 pessoas de um lado e 215 do outro. Compararam três ordens de importância, com uma correlação que vai de $-1$ (ordens opostas) a $1$ (ordens iguais) [@zimmermann2010, p. 620-622]:

| Comparação | Correlação |
|---|---|
| O que ajuda quem conserta e o que quem relata **acha** que ajuda | 0,839 |
| O que quem conserta usa e o que quem relata fornece | 0,321 |
| O que mais ajuda quem conserta e o que quem relata fornece | 0,035 |

A primeira linha é quase um acordo. A última é quase nada. A distância entre as duas não é de conhecimento. É de **custo**: os itens mais úteis, como o caso de teste, são também os mais difíceis de produzir [@zimmermann2010, p. 621-622].

Isso muda o remédio. Um curso de "como escrever um bom chamado" ataca a primeira linha, que já está boa. O que move a última é baixar o preço: um botão que copia a versão e o aparelho, um exemplo para adaptar, dez minutos de alguém do time ao lado de quem relata.

::: limite Quem respondeu a essa pesquisa
Só gente experiente foi convidada: quem conserta tinha ao menos 50 defeitos atribuídos, e quem relata tinha enviado ao menos 25 [@zimmermann2010, p. 619]. São projetos abertos, com participação voluntária. Uma atendente que relata o primeiro problema da vida pode, sim, não saber o que ajuda.
:::

## "Depois eu pergunto" falha perto da metade das vezes no primeiro dia
A segunda previsão otimista é a de que o buraco se fecha com uma pergunta. Silvia Breu e colegas leram 600 relatos de defeito do Mozilla e do Eclipse e separaram as perguntas feitas dentro deles. Sobraram 940 para analisar. Mais de uma em cada quatro pedia informação que faltava (143) ou o esclarecimento de algo confuso (114) [@breu2010, p. 3].

Do total, 67,7% receberam alguma resposta. Entre as respondidas, 79,4% tiveram resposta no mesmo dia [@breu2010, p. 5]. Multiplique as duas: cerca de 54% das perguntas estavam respondidas em um dia. As outras 46% esperavam mais, ou para sempre.

$$ 0{,}677 \times 0{,}794 \approx 0{,}54 $$

Agora encadeie. Se um cartão precisa de duas idas e voltas em sequência, e cada uma tem 54% de chance de fechar em um dia, as duas fecham em dois dias, cada uma no seu, em 29% dos casos. A conta supõe perguntas independentes, o que é discutível, e projetos abertos não são o seu time. O formato, porém, é geral: perguntas em fila multiplicam o atraso. Por isso vale fazer todas de uma vez, por escrito, no próprio cartão.

## Mais texto não é o que falta
A terceira previsão é a da pessoa que já sofreu: "então vamos escrever tudo". Três resultados pedem calma.

Lloyd Montgomery e colegas mostraram a 26 profissionais uma lista de 31 "maus cheiros" de sistemas de tarefas, tirados da literatura, e perguntaram se cada um era de fato um problema. Em 98 de 290 respostas, a pessoa disse "não" ou "depende" [@montgomery2026, p. 12]. Descrição curta ou vazia foi defendida por 6 das 17 que opinaram: às vezes o título é suficiente, ou o item maior já explica [@montgomery2026, p. 14].

Um estudo com 3.180 mudanças feitas por um agente de programação achou que as aceitas vinham de tarefas mais **curtas** e bem delimitadas [@sayagh2025, p. 1 e 3].

E a tese de Medeiros encontrou texto longo e insuficiente ao mesmo tempo, no mesmo documento [@medeiros2017, p. 73]. Comprimento e autonomia são coisas diferentes. A pergunta certa é qual frase, retirada, faria a leitora decidir errado.

# rodar
## O preço do que falta depende de quem percebe a falta
Na segunda-feira da cooperativa, o cartão 1 provocou perguntas. Parece o pior caso. Há um pior: Nilo **não** pergunta, supõe que são os centavos e trabalha meio dia na direção errada. Um modelo pequeno separa as duas situações.

Pegue uma parte do cartão, como a prova. Chame de:

- $w$ o tempo de escrevê-la agora;
- $q$ a chance de que ela faça falta;
- $s$ a chance de que, fazendo falta, ninguém perceba e a leitora siga com uma suposição errada;
- $A$ o custo de uma pergunta, somando quem pergunta, quem responde e a interrupção;
- $R$ o custo de refazer.

O custo esperado de **deixar em branco** é

$$ C = q\,\big[(1-s)\,A + s\,R\big] $$

e escrever compensa quando $w < C$.

::: teorema A falta silenciosa pesa mais que a falta frequente
Se $R > A$, o custo $C$ cresce com $s$, e cada ponto a mais em $s$ vale $q(R-A)$. Para $w > qA$, existe um limiar
$$ s^{*} = \frac{w/q - A}{R - A} $$
acima do qual escrever compensa, desde que $w < qR$.
:::

::: demonstracao
Escreva $C = q\,[A + s(R-A)]$. Como $R > A$ e $q > 0$, $C$ é uma reta crescente em $s$ com inclinação $q(R-A)$. Em $s=0$ ela vale $qA$, e em $s=1$ vale $qR$. Se $qA < w < qR$, a reta cruza o valor $w$ em um único ponto. Resolver $q[A + s(R-A)] = w$ dá $s = (w/q - A)/(R-A)$. À direita desse ponto, $C > w$.
:::

Com números inventados para a aula: escrever a prova leva 6 minutos; a pergunta custa 25 minutos, somando as duas pessoas; refazer custa 240 minutos, meio dia de trabalho.

| Chance de fazer falta | Ninguém percebe em 0% | em 20% | em 40% |
|---|---|---|---|
| 10% | 2,5 min | 6,8 min | 11,1 min |
| 30% | 7,5 min | 20,4 min | 33,3 min |

Compare cada valor com os 6 minutos de escrita. Se toda falta fosse percebida, escrever só compensaria quando a chance de fazer falta passasse de 24%. Com 20% de faltas silenciosas, o limite cai para 9%. Na linha de cima, a chance é de 10% e o ponto de virada é $s^{*} \approx 16\%$.

```svg alt="Gráfico de barras: com a chance de fazer falta em dez por cento, deixar em branco custa 2,5 minutos se toda falta é percebida, 6,8 se vinte por cento passam em silêncio e 11,1 se quarenta por cento passam; uma linha tracejada marca os 6 minutos de escrever" legenda="Compare cada barra com a linha tracejada. Na primeira, perguntar sai mais barato que escrever. Nas outras, não. Só mudou quantas faltas ninguém percebe. Números inventados."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Deixar a prova em branco, em minutos</text><rect x="60" y="177.5" width="70" height="32.5" rx="5" fill="#34d399"/><text x="95" y="169.5" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2,5</text><text x="95" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">0%</text><rect x="168" y="121.60000000000001" width="70" height="88.39999999999999" rx="5" fill="#fb8b8b"/><text x="203" y="113.60000000000001" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">6,8</text><text x="203" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">20%</text><rect x="276" y="65.70000000000002" width="70" height="144.29999999999998" rx="5" fill="#fb8b8b"/><text x="311" y="57.70000000000002" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">11,1</text><text x="311" y="232" font-size="15" fill="#e6edf3" text-anchor="middle">40%</text><path d="M36 210H384" stroke="#94a3b8" stroke-width="2"/><path d="M36 132H384" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><text x="40" y="124" font-size="15" fill="#facc15" text-anchor="start">escrever: 6</text><text x="200" y="256" font-size="15" fill="#a9b7c6" text-anchor="middle">faltas que ninguém percebe</text></svg>
```

O modelo ensina a pergunta que vale fazer diante de um campo vazio. "Isto pode faltar?" é a pergunta fraca, porque quase tudo pode. A forte é: **"se faltar, alguém vai notar antes de gastar o dia?"** O título "melhorar a tela" é tão vago que todo mundo pergunta. O título "arrumar o total" é mais perigoso, porque parece claro.

::: limite O que ficou fora da conta
A espera entra em $A$ como um número médio, e na vida ela varia muito. O modelo ignora que uma pergunta também ensina, e que responder cria convivência. Ele supõe uma leitora só; com três leitoras ao longo do tempo, multiplique $q$ pelo número de vezes em que o cartão será lido por alguém novo. E $s$ ninguém mede bem. Estime olhando para trás: dos últimos dez retrabalhos, em quantos a pessoa só descobriu no fim que tinha entendido outra coisa?
:::

## Quem paga pelo texto não é quem ganha com ele
O modelo soma os minutos como se fossem de uma pessoa só. Não são. Quem escreve gasta os 6 minutos. Quem lê economiza os 33. Dane Bertram encontrou essa tensão em quatro times norte-americanos, com 15 entrevistas: a queixa número um de quem usava um sistema com campos configuráveis era o excesso deles. A equipe de qualidade via valor em cada campo, porque depois filtrava por ele. Quem registrava via uma lista sem fim. Bertram recorre a uma frase de Jonathan Grudin para nomear o problema: a distância entre quem faz o trabalho e quem recebe o benefício [@bertram2009, p. 65-66].

Dewatripont e Tirole levaram a ideia para a economia. Eles modelam a comunicação como um problema de **equipe com risco moral**: quem envia e quem recebe escolhem, cada um, quanto esforço pôr na mensagem, e nenhum dos dois recebe sozinho o resultado [@dewatripont2005]. Lemos o resumo do artigo; a versão abaixo é uma simplificação nossa, para ver o tamanho do efeito.

Suponha que gastar $x$ minutos no cartão renda ao time um benefício $2a\sqrt{x}$, em minutos poupados. Os primeiros minutos rendem muito, os seguintes rendem menos. Quem escreve sente uma fração $\beta$ desse benefício, entre 0 e 1.

::: teorema Meia preocupação produz um quarto do texto
O melhor para o time é $x = a^2$. Quem escreve pensando só na própria parte escolhe $x = \beta^2 a^2$, e o time fica com a fração $2\beta - \beta^2$ do ganho possível.
:::

::: demonstracao
O ganho do time é $G(x) = 2a\sqrt{x} - x$. A derivada $a/\sqrt{x} - 1$ é zero em $\sqrt{x} = a$, e a segunda derivada é negativa, então $x=a^2$ é o máximo e $G = 2a^2 - a^2 = a^2$. Quem escreve maximiza $2\beta a\sqrt{x} - x$, e a mesma conta dá $\sqrt{x} = \beta a$, ou seja, $x = \beta^2a^2$. Pondo esse valor em $G$: $2a\cdot\beta a - \beta^2 a^2 = a^2(2\beta - \beta^2)$. Dividindo por $a^2$, sai a fração.
:::

Se o ideal são 12 minutos e a pessoa sente metade do benefício, ela gasta 3. Se sente um quarto, gasta 45 segundos. E vem a parte animadora: com 3 minutos dos 12, o time já fica com 75% do ganho. Os primeiros minutos são os que importam, e por isso três linhas boas vencem uma página obrigatória.

O teorema também organiza os remédios. Dá para subir $\beta$: alternar quem escreve e quem executa, ou chamar quem relatou para ver o resultado. Ou dá para baratear o minuto: um exemplo para adaptar, um botão que preenche o aparelho e a versão. O que **não** mexe em nenhum dos dois é um campo obrigatório. Ele obriga a gastar algum $x$, e a pessoa cumpre com "funcionar direito".

## O exemplo que falha hoje ainda deixa três interpretações vivas
O desafio desta aula escolheu a prova "duas caixas dão 130" porque ela falha hoje e passa depois. Essa condição é necessária. Vamos ver por que ela não é suficiente.

Quatro pessoas leram "um frete por pedido" e imaginaram quatro regras, todas honestas:

- **Hoje**: soma o frete em cada caixa.
- **Pedido**: um frete por pedido, para qualquer endereço. É o que Jussara quer.
- **Endereço**: um frete para cada endereço de entrega.
- **Desconto**: tira um frete quando há duas caixas ou mais. Três caixas pagam dois.

Aplique as quatro a exemplos diferentes, com caixa de 55 e frete de 20:

| Exemplo | Hoje | Pedido | Endereço | Desconto |
|---|---|---|---|---|
| 1 caixa | 75 | 75 | 75 | 75 |
| 2 caixas, um endereço | 150 | **130** | 130 | 130 |
| 2 caixas, dois endereços | 150 | **130** | 150 | 130 |
| 3 caixas, um endereço | 225 | **185** | 185 | 205 |

A segunda linha é a prova do cartão. Ela elimina "Hoje" e deixa de pé três regras. Alguém pode programar "Desconto", passar na prova, encerrar a tarefa e cobrar errado no primeiro pedido de três caixas. Todo mundo terá cumprido o combinado.

```svg alt="Grade com quatro leituras nas linhas e três exemplos nas colunas: duas caixas em um endereço elimina só a regra de hoje; dois endereços elimina hoje e endereço; três caixas elimina hoje e desconto" legenda="Leia uma coluna por vez. O xis marca a leitura que o exemplo elimina; o círculo, a que sobrevive. A primeira coluna deixa três de pé. As duas últimas, juntas, deixam só a pretendida."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="178" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2 caixas</text><text x="178" y="44" font-size="15" fill="#a9b7c6" text-anchor="middle">1 lugar</text><text x="258" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">2 caixas</text><text x="258" y="44" font-size="15" fill="#a9b7c6" text-anchor="middle">2 lugares</text><text x="338" y="24" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">3 caixas</text><text x="338" y="44" font-size="15" fill="#a9b7c6" text-anchor="middle">1 lugar</text><text x="18" y="85" font-size="15" fill="#e6edf3" text-anchor="start">Hoje</text><path d="M169 70l18 18m0 -18l-18 18" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M249 70l18 18m0 -18l-18 18" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M329 70l18 18m0 -18l-18 18" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><rect x="8" y="106" width="384" height="42" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="18" y="133" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Pedido</text><circle cx="178" cy="127" r="9" fill="none" stroke="#6aaeff" stroke-width="3.5"/><circle cx="258" cy="127" r="9" fill="none" stroke="#6aaeff" stroke-width="3.5"/><circle cx="338" cy="127" r="9" fill="none" stroke="#6aaeff" stroke-width="3.5"/><text x="18" y="181" font-size="15" fill="#e6edf3" text-anchor="start">Endereço</text><circle cx="178" cy="175" r="9" fill="none" stroke="#6aaeff" stroke-width="3.5"/><path d="M249 166l18 18m0 -18l-18 18" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><circle cx="338" cy="175" r="9" fill="none" stroke="#6aaeff" stroke-width="3.5"/><text x="18" y="229" font-size="15" fill="#e6edf3" text-anchor="start">Desconto</text><circle cx="178" cy="223" r="9" fill="none" stroke="#6aaeff" stroke-width="3.5"/><circle cx="258" cy="223" r="9" fill="none" stroke="#6aaeff" stroke-width="3.5"/><path d="M329 214l18 18m0 -18l-18 18" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round"/><path d="M222 254V262H374V254" fill="none" stroke="#facc15" stroke-width="2.5"/><text x="298" y="284" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">juntas: só Pedido</text><text x="140" y="284" font-size="15" fill="#a9b7c6" text-anchor="middle">sozinha: três</text></svg>
```

Sally Goldman e Michael Kearns estudaram essa situação em 1995, no terreno do aprendizado de máquina. Imagine uma professora que conhece a regra certa e um aluno que tem um conjunto de regras possíveis na cabeça. Ela só pode mostrar exemplos com a resposta. Uma **sequência de ensino** é uma lista de exemplos que deixa uma única regra compatível. A **dimensão de ensino** é quantos exemplos são necessários no caso mais difícil do conjunto [@goldman1995]. Quem escreve a prova de um cartão está no lugar da professora.

::: teorema Quando os exemplos fixam o pedido
Seja $h^{*}$ a regra pretendida e $H$ o conjunto finito de interpretações que a leitora considera. Os exemplos $E$ fixam $h^{*}$ se, e somente se, para cada rival $h \in H$, $h \ne h^{*}$, existe em $E$ um exemplo $x$ com $h(x) \ne h^{*}(x)$. Se cada rival difere de $h^{*}$ em algum exemplo possível, então $\lvert H\rvert - 1$ exemplos são suficientes.
:::

::: demonstracao
Uma regra $h$ sobrevive aos exemplos quando dá, em todos eles, a mesma resposta que $h^{*}$. Se cada rival difere em ao menos um exemplo de $E$, nenhuma sobrevive, e resta $h^{*}$. Na outra direção, se algum rival não difere em nenhum exemplo de $E$, ele sobrevive ao lado de $h^{*}$, e o pedido não está fixado. Para o limite, escolha para cada rival um exemplo em que ele difira; são no máximo $\lvert H\rvert - 1$ escolhas.
:::

No caso da cooperativa há três rivais, e dois exemplos resolvem: dois endereços e três caixas. A prova original é dispensável, e "falha hoje" vem de graça, porque os dois também falham hoje. Encontrar o **menor** conjunto é equivalente ao problema de cobertura de conjuntos, como os próprios autores mostram [@goldman1995], um problema para o qual não se conhece método rápido em geral. Em um cartão isso não assusta: há três ou quatro rivais, e se resolve no olho.

O ponto difícil é outro. O teorema supõe que você **conhece** $H$. Dalva não sabia que alguém pensaria em dois endereços. As interpretações rivais moram na cabeça de quem lê. É por isso que o teste com a pessoa de fora continua insubstituível: ele não confere só o texto, ele revela uma interpretação que ninguém listou.

::: experimento Descubra as suas interpretações rivais em quinze minutos
1. Escolha um cartão que vai começar esta semana. Esconda a prova.
2. Peça a três pessoas, separadas, que escrevam dois exemplos com a resposta esperada.
3. Junte os seis exemplos e peça que cada uma responda aos das outras.
4. Onde as respostas divergirem, há um rival. Leve **esse** exemplo para o cartão, com a resposta que o time escolher.

Se as três concordarem em tudo, você gastou quinze minutos e ganhou uma boa razão para confiar.
:::

## Um exemplo ajudou mais que o texto, em um experimento pequeno
A teoria diz que exemplos eliminam interpretações. Alguém mediu com pessoas?

Filippo Ricca e colegas deram a 15 estudantes de mestrado, em Trento, seis requisitos de uma biblioteca com ambiguidades plantadas de propósito, tiradas de casos reais. Cada pessoa recebeu três só em texto e três em texto com tabelas de exemplos, e respondeu a uma pergunta por requisito [@ricca2007, p. 3-5].

| | Acertos | Erros | Taxa |
|---|---|---|---|
| Texto com exemplos | 27 | 18 | 60% |
| Só texto | 8 | 37 | 18% |

A diferença é grande, e o tempo médio por questão foi parecido: 8 minutos e 23 segundos contra 7 minutos e 48 segundos, sem diferença estatística [@ricca2007, p. 5-6]. O ganho não veio igual em toda parte. Em duas das seis questões, os exemplos não ajudaram [@ricca2007, p. 5]. É o que o teorema prevê: um exemplo só ajuda quando separa as interpretações que aquela pessoa tinha.

::: limite Quinze pessoas, um exercício
O teste estatístico tratou as 90 respostas como independentes, e cada pessoa deu seis. As ambiguidades foram plantadas, e os exemplos as resolviam. São estudantes, em duas horas de laboratório. O estudo mostra que o mecanismo existe. Não diz de quanto ele é no seu time.
:::

## Quem lê de fora vale mais que dois que estavam na sala
Último cálculo, curto. Chame de $d$ a chance de uma leitora notar uma lacuna do cartão. Se $m$ leitoras notam de forma independente, a chance de alguma notar é $1-(1-d)^m$.

Suponha que quem estava na conversa note 20% das lacunas, porque completa o resto de memória, e que quem não estava note 60%. Os números são inventados; a ordem entre eles é o que a pesquisa sobre excesso de confiança sugere. Duas pessoas de dentro chegam a 36%. Uma de fora, sozinha, chega a 60%. Seriam precisas **cinco** de dentro para passar disso ($1-0{,}8^5 \approx 67\%$; quatro dão 59%).

E a conta foi generosa com as de dentro. Elas ouviram a mesma conversa e completam as mesmas lacunas do mesmo jeito, então não são independentes. Convidar mais gente da mesma sala rende menos do que a fórmula promete.

# linhas
## O problema: um fato, alguém e uma consequência
"Um pedido com 2 caixas paga 2 fretes" é um bom fato. Para ficar completo, faltam duas peças que a parte curta deixou de fora: **quem** sente e **o que acontece** por causa disso. "A cliente vê um total maior que o anunciado e desiste; foram 9 conversas no atendimento nesta semana." Com isso, qualquer pessoa consegue comparar o cartão com outro e decidir qual vem antes.

A forma mais popular de escrever pedidos tem um lugar para essas peças: "como *papel*, quero *objetivo*, para *benefício*". Garm Lucassen e colegas ouviram 182 profissionais que usam histórias de usuário. O modelo com o benefício é usado por 59%. Outros 10% usam o mesmo modelo **sem** o benefício [@lucassen2016, p. 5]. E é justamente a parte cortada que as pessoas entrevistadas chamaram de essencial: o porquê desfaz confusão entre as partes, encurta discussão e dá autonomia a quem programa. Elas também disseram que ele é difícil de achar, e que a resposta certa costuma vir depois de perguntar "por quê?" mais algumas vezes [@lucassen2016, p. 9].

O mesmo estudo traz um aviso sobre o abuso. Um programador contou que, na experiência dele, gente de negócio usava o modelo para vestir a solução já decidida [@lucassen2016, p. 9]. "Como cliente, quero um botão azul, para clicar no botão azul" tem as três partes e nenhuma informação.

Três testes rápidos para a linha do problema:

1. **Dá para ver acontecer?** Se ninguém consegue repetir o caso na tela ou no papel, é opinião ou suspeita. Pode entrar, com o nome certo: "suspeitamos que".
2. **O problema contém a solução?** "Falta um filtro de cor" já decidiu. "Quem procura uma cor abre em média 14 páginas" deixa a decisão aberta.
3. **Some se ninguém fizer nada?** Alguns problemas somem. Escreva desde quando acontece.

## O resultado: o que não pode mudar também é resultado
"Um frete por pedido" descreve o destino. A leitora ainda pode chegar a ele quebrando outra coisa, e com razão, porque ninguém avisou. Duas linhas evitam isso.

A primeira é **o que fica igual**. "Pedidos com uma caixa continuam em 75." É a conta que o desafio desta aula separou: não prova a mudança, e protege o que já funciona. A segunda é **o que fica de fora**. "Este cartão não trata de entrega no exterior." Sem ela, uma pessoa cuidadosa gasta uma tarde resolvendo o que ninguém pediu, e uma pessoa apressada deixa de avisar.

Quem avalia agentes de programação chegou à mesma dupla. No SWE-bench, cada problema vem com dois grupos de testes: os que falham antes do conserto e passam depois, e os que passam antes e depois, para mostrar que nada mais quebrou [@openai2024]. São a prova e o "continua igual" desta aula, escritos por máquina.

## Quanto dizer sobre o caminho: a pergunta que divide as fontes
A aula responde "só quando houver uma restrição real". É uma boa regra, e as fontes discordam o bastante para ela merecer defesa.

**A favor de calar o caminho.** Quem está perto do trabalho enxerga opções que quem pediu não vê. O caminho escrito cedo costuma virar obrigação, mesmo quando era palpite.

**A favor de falar mais.** As pessoas que Medeiros entrevistou queriam mais informação técnica, e não menos: restrições de desenho, regras de validação, requisitos de qualidade. A autora conclui que a especificação deve ser escrita para o time, perto do que será construído [@medeiros2017, p. 73 e 95]. Em outra pesquisa brasileira, a dissertação de Lauriane Moraes na PUCRS, com 24 entrevistas, uma pessoa relata que quem desenvolve sente falta de informação de arquitetura nos cenários [@moraes2016, p. 71]. No estudo com 3.180 mudanças feitas por agente, sugerir uma direção de solução andou com 6 pontos percentuais a mais de aceitação, e apontar os arquivos certos, também com 6 [@sayagh2025, p. 6-7].

As duas posições falam de coisas diferentes que o quadro mistura. Vale separar em três:

| Tipo de informação | Exemplo | Como escrever |
|---|---|---|
| Restrição | "O valor do frete vem da transportadora; não calculamos" | Afirmação, com a fonte |
| Pista | "O total é somado em `carrinho`; vi lá na sexta" | Fato, com quem viu e quando |
| Palpite | "Acho que dá para somar no fim" | Marcado como palpite, para discordar à vontade |

O que prejudica é o palpite vestido de restrição. A leitora obedece, e a decisão mais importante da tarefa terá sido tomada por quem menos pensou nela. A palavra "acho" no começo da frase resolve boa parte do problema.

## A prova: quatro perguntas para cada linha
Uma prova boa responde sim às quatro:

1. **Falha hoje?** Rode ou refaça a conta antes de começar. Se já passa, ou a prova não mostra a mudança, ou alguém já consertou.
2. **Outra pessoa chega à mesma resposta?** "Funcionar direito", não. "2 × 55 + 20 = 130", sim.
3. **Elimina a interpretação errada mais provável?** É o papel do segundo exemplo, com três caixas ou dois endereços.
4. **Aceita qualquer solução correta?** Se a prova exige um caminho, ela virou especificação escondida.

A quarta é a menos conhecida e tem o melhor dado. Em fevereiro de 2026, a OpenAI publicou uma auditoria de 138 problemas do SWE-bench que um dos seus modelos errava com frequência. Ao menos seis pessoas experientes olharam cada um. Em 35,5% dos casos, o teste exigia um detalhe que o pedido não mencionava, como o nome exato de uma função, e reprovava soluções corretas. Em 18,8%, o teste conferia coisas que o pedido nem citava [@openai2026].

```svg alt="Dois desenhos: na prova estreita, um círculo pequeno da prova fica dentro do círculo do pedido; na prova larga, o círculo da prova é maior que o do pedido e passa para fora dele" legenda="Azul é o que o cartão pediu. Amarelo é, à esquerda, o que a prova aceita e, à direita, o que ela cobra. Nos dois casos, uma solução correta pode ser reprovada."
<svg viewBox="0 0 400 258" font-family="system-ui"><rect width="400" height="258" fill="#0f1419"/><text x="102" y="26" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">prova estreita</text><text x="298" y="26" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">prova larga</text><circle cx="102" cy="122" r="76" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><circle cx="102" cy="136" r="34" fill="#facc15"/><text x="102" y="141" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">prova</text><text x="102" y="78" font-size="15" fill="#e6edf3" text-anchor="middle">o pedido</text><circle cx="298" cy="122" r="76" fill="#facc15"/><circle cx="298" cy="136" r="46" fill="#1b2f4a" stroke="#6aaeff" stroke-width="3"/><text x="298" y="141" font-size="15" fill="#e6edf3" text-anchor="middle">o pedido</text><text x="298" y="74" font-size="15" fill="#0f1419" text-anchor="middle" font-weight="700">a prova</text><text x="102" y="222" font-size="15" fill="#fb8b8b" text-anchor="middle">reprova outro</text><text x="102" y="242" font-size="15" fill="#fb8b8b" text-anchor="middle">jeito correto</text><text x="298" y="222" font-size="15" fill="#fb8b8b" text-anchor="middle">cobra o que</text><text x="298" y="242" font-size="15" fill="#fb8b8b" text-anchor="middle">ninguém pediu</text></svg>
```

São defeitos de quem escreveu a prova depois de ver uma solução. No cartão eles aparecem assim: "o total está na variável `total_final`" (estreita) e "o total dá 130 **e** a página abre em um segundo" quando ninguém pediu velocidade (larga). Um serve de critério de um jeito de fazer. O outro é um segundo cartão escondido.

::: limite De quem são esses números
A empresa audita o próprio material e recomenda outro teste no lugar. A amostra é dos problemas difíceis para o modelo dela, e não do conjunto inteiro. As porcentagens servem para mostrar que os dois defeitos existem até em um conjunto que gente experiente já tinha revisado, e não para estimar quantos cartões seus têm o problema.
:::

## Quando a prova não é uma conta
Nem tudo dá 130. Quatro situações comuns, com um jeito honesto de escrever a prova em cada uma:

| Situação | Prova fraca | Prova que alguém consegue conferir |
|---|---|---|
| Texto ou desenho | "Ficou claro" | "Três pessoas que nunca viram a tela dizem quanto vão pagar, sem ajuda" |
| Investigação | "Entender o problema" | "Uma página que responde: em que passo as pessoas param? Com três observações, até quinta" |
| Limpeza interna | "Código melhor" | "Nada muda para quem compra; a regra do frete aparece em um lugar só, e não em três" |
| Incerteza real | "Aumentar as vendas" | "Metade das visitas vê a tela nova por duas semanas; decidimos com o resultado, qualquer que seja" |

A última linha separa duas coisas que o quadro confunde. O **trabalho** termina quando a tela nova está no ar para metade das visitas. O **efeito** pode não aparecer, e isso também é um resultado. Um cartão que só fecha se a venda subir põe nas costas de quem fez uma coisa que depende do mundo.

## Um cartão para o time e para quem chega depois
Um cartão tem leitoras em tempos diferentes. Bertram ouviu isso com clareza: o histórico de comentários foi descrito como indispensável, porque ali se via como a decisão tinha sido tomada [@bertram2009, p. 54]. O mesmo registro servia de lista de afazeres para quem programava e de memória para quem cuidava da cliente.

Três hábitos ajudam a leitora de depois, e custam pouco:

- **Reescreva o topo.** Se a conversa mudou o pedido, mude o pedido. A leitora de amanhã não deveria montar a verdade a partir de vinte comentários. Entre as cinco pessoas que opinaram sobre mudar critérios de aceite no meio da sprint, na pesquisa de Montgomery, as cinco discordaram de que fosse um problema: pior é deixar o critério errado escrito [@montgomery2026, p. 15].
- **Anote o que mudou e quem decidiu.** Uma linha com data. "15/3: vale também para dois endereços. Jussara, depois de falar com o atendimento."
- **Feche com o que aconteceu.** O que foi feito, o que ficou de fora, para onde foi a sobra.

O terceiro é o mais esquecido. A ligação entre o cartão e o código está em [aula:rastrearmudanca].

## O título diz o quê, e os campos dizem o resto
O quadro da cooperativa cresceu. Agora três grupos o usam: a loja virtual, o corte e as entregas. Jussara quer responder à assembleia, em cinco minutos, o que está parado e por quê.

Ela abre o quadro e lê três títulos: "NILO frete URGENTE sexta", "Ajustar molde (com a Dalva)" e "Entregas: teste, falta aprovar". O primeiro já mudou de mãos. A sexta-feira foi a do mês passado. O terceiro foi aprovado ontem. Cada título era verdade no dia em que nasceu.

Nilo tem uma solução pronta. Passou o domingo montando um modelo com doze campos, e ele é bom. Mostra ao grupo do corte e ouve: "bonito, mas a gente não trabalha assim". Nilo ouve descaso. O corte ouve que o jeito dele, que funciona há dois anos, foi julgado por alguém que nunca o viu.

| Saída | A favor | Contra |
|---|---|---|
| Adotar o modelo de Nilo nos três | Chega pronto, e hoje | Dois grupos obedecem no papel |
| Cada grupo com o seu | Ninguém perde o hábito | A assembleia continua sem resposta |
| Ler os cartões dos três e juntar o que já funciona | O padrão nasce conhecido | Leva duas semanas, e o modelo de Nilo encolhe |

Jussara escolheu a terceira e pediu a Nilo que conduzisse. Ele leu dez cartões de cada grupo **com alguém de lá ao lado**, perguntando "por que vocês escrevem isto?". O corte punha no título a peça e a etapa: "Bolsa de feira: molde". As entregas tinham um campo de data que ninguém esquecia, porque o caminhão sai de verdade. A loja tinha a prova que falha hoje. O combinado ficou em uma frase, que é prática da autora: **o título traz o assunto e a etapa; o que muda fica em campo**.

| Antes, no título | Agora |
|---|---|
| NILO | Campo *quem*. Vazio de propósito é escrito: "sem responsável até dia 24, quando o grupo escolhe" |
| URGENTE | Campo *o que piora se esperar* |
| sexta | Campo *data*, com dia e mês |
| falta aprovar | A coluna do quadro |
| frete | Título: "Frete por pedido: ajuste" |

A regra tem o mesmo motivo de guardar cada dado em um lugar só: quando a pessoa muda, muda um campo, e não vinte títulos. E o relato de Jussara sai de um filtro, e não da memória dela.

Por que não funcionou mostrar o modelo bom? Gabriel Szulanski estudou 122 tentativas de levar uma boa prática de um lugar a outro dentro de oito empresas. Os maiores obstáculos não eram de motivação, como se costuma dizer. Eram a falta de base de quem recebia para aproveitar a novidade, a dúvida sobre **por que** a prática funcionava e uma relação difícil entre os dois lados [@szulanski1996]. O domingo de Nilo tropeçou nos três. Sentar ao lado e perguntar ataca o segundo e o terceiro. Lemos o resumo. São empresas grandes, a relação é estatística, e nenhuma delas era uma cooperativa de costura.

**O preço da escolha.** Dos doze campos de Nilo, ficaram quatro. Ele perdeu um domingo e uma parte do orgulho. Jussara disse na assembleia de onde veio cada peça: a data, das entregas; a etapa, do corte; a prova, da loja; e a costura das três, do Nilo. É a verdade, e é também o que fará alguém montar o próximo rascunho.

::: exercicio Cinco títulos para consertar
Reescreva: "Carla - ver planilha", "URGENTE!!! site", "Fase 2 (depois do dia 10)", "Reunião com o fornecedor sobre as caixas que vieram erradas", "Teste". Diga que informação foi para um campo. Depois escreva a primeira pergunta que faria a uma equipe vizinha antes de propor o seu padrão a ela.
:::
::: solucao
Por exemplo: "Planilha de custos: conferência" (quem: Carla); "Site fora do ar: diagnóstico" (o que piora: pedidos perdidos por hora); "Catálogo novo: segunda leva" (data: a partir do dia 10); "Caixas erradas: troca com o fornecedor". O quinto não tem conserto sem perguntar: teste de quê? Pergunta à equipe vizinha: "que parte do cartão de vocês nunca fica em branco, e por quê?".

**Correção, de 0 a 5.** Os títulos continuam verdadeiros se a pessoa ou a data mudar (2). Nenhuma informação se perdeu no caminho (1). Reconhece que o último exige conversa (1). A pergunta procura o motivo da prática vizinha, e não um defeito nela (1).
:::

**Um degrau acima.** Quem é principal propõe o menor padrão que permita ler os três grupos juntos, e deixa o resto em paz. Uma diretora olha o que faz com a leitura: se o filtro por pessoa virar lista de cobrança na assembleia, o campo *quem* será preenchido com o nome de quem reclama menos.

## Linguagem: escreva para a leitora com menos contexto
O estudo de Zimmermann traz duas observações incômodas. Uma pessoa contou ter visto relatos fechados na hora porque não estavam em inglês, sem que ninguém pedisse uma tradução. E várias disseram que relatos de gente conhecida recebem mais atenção, mesmo vagos [@zimmermann2010, p. 624]. O cartão chega acompanhado de um nome, e o nome pesa. Quem é nova, fala outra língua ou trabalha no atendimento precisa de um texto melhor para receber a mesma atenção. Isso é uma injustiça a corrigir em quem lê, e não um conselho para quem escreve.

A lei brasileira de linguagem simples, a Lei 15.263, de novembro de 2025, vale para a comunicação do poder público com a população, e não para o quadro do seu time. Mas a lista de técnicas dela é um bom guia: frases curtas em ordem direta, uma ideia por parágrafo, o mais importante primeiro, siglas por extenso na primeira vez, termos técnicos explicados. O último item da lista é o que mais interessa aqui: **testar com o público-alvo se a mensagem está compreensível** [@lei15263, art. 5º]. É o teste da pessoa de fora, escrito em lei.

Uma dúvida honesta fica para a parte seguinte: nem toda regra de boa escrita tem evidência por trás. A da voz passiva, por exemplo, tem menos do que parece.

## O setor público escreve as três perguntas em outra ordem
A Lei 14.133, de licitações, pede um estudo técnico preliminar que mostre o problema a resolver e a melhor solução. Entre os elementos estão a descrição da necessidade, sob a perspectiva do interesse público, e os resultados pretendidos [@lei14133, art. 18, § 1º]. As condições de recebimento, que são a prova, precisam estar definidas na fase de preparação, antes da compra [@lei14133, art. 18, III].

Problema, resultado e prova, portanto, também são exigência de lei quando o dinheiro é público. A diferença está no preço de errar. Um cartão mal escrito se conserta em uma conversa. Um edital mal escrito obriga a pagar pelo que foi pedido, ou a recomeçar meses depois. Quanto mais caro o reparo, mais cedo e mais completo o texto precisa ser. É a mesma conta do modelo, com um $R$ muito maior. Quem trabalha com contratos públicos deve partir do texto vigente e da orientação jurídica do órgão.

# quebre
## Os chamados do Horizon: a prova estava dentro do cartão, e o campo final dizia o contrário
O defeito da parte curta é um campo cheio e vazio de sentido. Existe um caso real em que esse defeito ajudou a arruinar pessoas, e os chamados foram lidos em voz alta em um tribunal.

As agências dos correios britânicos usavam um sistema de contabilidade chamado Horizon. Quando faltava dinheiro na conta de uma agência, quem a administrava respondia pela diferença. A história geral está em [aula:stake]. Aqui interessa uma peça: o sistema de chamados da fornecedora, a Fujitsu. Cada problema virava um registro, chamado PEAK, com o relato, as anotações da investigação e, no fim, um código de encerramento. Em 2019, a Alta Corte da Inglaterra examinou vários deles [@fraser2019].

**O chamado das vendas fantasmas, 2001.** Agências relatavam itens que apareciam na tela sem que ninguém os tivesse tocado. Engenheiros dos próprios correios foram a uma agência e escreveram, no próprio chamado, que tinham visto acontecer, e que já não era só a palavra de quem administrava a agência. A conclusão registrada foi que as vendas fantasmas não estavam provadas em condições que excluíssem erro de quem usa, com o código "sem falha no produto". O juiz considerou essa conclusão insustentável diante das anotações do mesmo chamado [@fraser2019, pars. 210-213].

**O chamado do dinheiro que some, 2013.** Uma pessoa relatava perdas que saltavam de 2 mil para 4 mil libras. O chamado registrava que uma equipe tinha ido à agência e descartado erro de uso. O texto final dizia não saber por que os valores divergiam e mandava a agência investigar. O código: "sem falha no produto", causa "usuário" [@fraser2019, pars. 490-493].

```svg alt="Um chamado com quatro faixas: o relato de que o dinheiro some, a anotação de que uma visita descartou erro de uso, o texto final que não sabe dizer a causa e o código que diz causa usuário; uma seta leva só o código ao relatório" legenda="Leia de cima para baixo. As três primeiras faixas são o que as pessoas escreveram. A última saiu de uma lista, e só ela segue para o relatório. Resumo da aula a partir da sentença, com as palavras da aula."
<svg viewBox="0 0 400 336" font-family="system-ui"><rect width="400" height="336" fill="#0f1419"/><rect x="10" y="8" width="380" height="236" rx="12" fill="#17202c" stroke="#94a3b8" stroke-width="2"/><rect x="22" y="18" width="356" height="48" rx="8" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2"/><text x="34" y="38" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">Relato</text><text x="34" y="57" font-size="15" fill="#e6edf3" text-anchor="start">o dinheiro da agência some</text><rect x="22" y="74" width="356" height="48" rx="8" fill="#173a30" stroke="#34d399" stroke-width="2"/><text x="34" y="94" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">Anotação</text><text x="34" y="113" font-size="15" fill="#e6edf3" text-anchor="start">visita descartou erro de uso</text><rect x="22" y="130" width="356" height="48" rx="8" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="34" y="150" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">Texto final</text><text x="34" y="169" font-size="15" fill="#e6edf3" text-anchor="start">não sabemos dizer a causa</text><rect x="22" y="186" width="356" height="48" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="34" y="206" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">Código escolhido na lista</text><text x="34" y="225" font-size="15" fill="#e6edf3" text-anchor="start">causa: usuário</text><path d="M200 244V272" stroke="#fb8b8b" stroke-width="3"/><path d="M200 282l-7 -12h14z" fill="#fb8b8b"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M200 234V272"/></circle><rect x="70" y="284" width="260" height="40" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="200" y="309" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">é isto que o relatório soma</text></svg>
```

A sentença descreve o padrão: erro de uso era atribuído de rotina, e não porque tivesse sido descoberto, e sim porque não se sabia explicar o ocorrido. Funcionava como resposta padrão [@fraser2019, par. 493]. Quando a defesa apresentou uma soma dos códigos como retrato do sistema, o juiz a rejeitou por não ser confiável.

Três lições servem a qualquer quadro.

1. **"Não sabemos" precisa ser uma opção da lista.** Se o sistema só fecha com uma causa, alguém escolherá uma. A causa escolhida sob pressão tende a ser a de quem não está na sala.
2. **O campo final é o que viaja.** Relatórios somam códigos, e ninguém relê o texto. Se o texto e o código discordam, vale o código, e o erro fica invisível.
3. **O encerramento também precisa de prova.** A pergunta "como confiro?" vale para "resolvido" e vale em dobro para "não era defeito". E quem relatou precisa poder discordar.

Há ainda um detalhe pequeno e muito humano. Em 2010, uma pessoa da equipe técnica pediu que um chamado **não** fosse fechado como duplicado, porque isso contava como uma marca negativa contra ela [@fraser2019, par. 353]. O código deixou de descrever o problema e passou a descrever a pessoa. A aula [aula:goodhart] trata desse mecanismo: medida que julga gente é preenchida para proteger gente.

::: limite O que a sentença não diz
O juiz escreveu que não cabia a ele decidir **por que** cada pessoa fechou chamados assim, e ouviu versões opostas sobre a influência de penalidades financeiras do contrato [@fraser2019, pars. 182 e 493]. A escolha dos chamados foi das partes do processo, e não uma amostra sorteada. Não trate os códigos ruins como causa do escândalo. Eles foram um dos lugares em que o sinal existia por escrito e foi desligado.
:::

## O formulário obrigatório reduz conversa e também reduz relatos
Depois de um cartão ruim, a reação natural é criar um formulário. Zhixing Li e colegas mediram o que acontece. Eles acompanharam, mês a mês, projetos abertos muito usados, doze meses antes e doze depois de adotarem um modelo de texto para relatos [@li2022, p. 5-9].

- O número de relatos novos por mês passou a **cair** aos poucos.
- Os comentários por relato diminuíram, o que combina com menos idas e voltas.
- O tempo para fechar um relato passou a **subir**, revertendo a queda de antes.

O terceiro resultado parece condenar o formulário. A explicação que os autores levantam é mais interessante: talvez os relatos inválidos, que fecham rápido, tenham deixado de chegar, e a média subiu porque sobrou o trabalho de verdade [@li2022, p. 9]. É uma hipótese, e o estudo não a prova. O mesmo vale para a queda dos relatos: pode ser menos ruído, pode ser gente que desistiu. Algumas pessoas disseram, na pesquisa que acompanhou os dados, que o modelo transforma um relato curto em uma tarefa enorme. As queixas mais frequentes foram informação irrelevante (15 menções) e campos demais (13) [@li2022, p. 9-10].

Pense em quem desiste primeiro. A pessoa com pouco tempo, a que escreve com dificuldade, a que usa leitor de tela em um formulário mal feito, a atendente com cliente na linha. O silêncio delas aparece no painel como melhora. No time de Bertram que vendia um sistema de chamados, a escolha foi não ter **nenhum** campo obrigatório para um defeito novo: melhor receber incompleto e perguntar depois. Outro time criou uma tela mínima para quem não era da área, e pessoas que nunca tinham relatado um defeito começaram a relatar [@bertram2009, p. 67-68].

Daí uma regra de projeto: **exija pouco para entrar e bastante para começar.** Entre os dois momentos, alguém do time completa o cartão, de preferência com quem relatou. O trabalho de completar é de quem ganha com ele.

## A evidência de que texto melhor acelera o trabalho é mais fraca do que se diz
Este é o ponto em que uma aula sobre escrever bem precisa ser honesta contra si mesma.

Zimmermann e colegas examinaram 150 mil relatos. Os que tinham rastro de erro e os mais fáceis de ler foram resolvidos em menos tempo, nos três projetos [@zimmermann2010, p. 634]. Uma página adiante, compararam a **nota** que quem desenvolve deu aos relatos com o tempo até a solução. A correlação ficou entre 0,002 e 0,068: nenhuma, para efeitos práticos. Eles explicam que um relato ruim pode descrever um problema urgente, e um ótimo pode descrever um problema difícil [@zimmermann2010, p. 635].

As duas coisas são compatíveis. Com 150 mil casos, uma diferença minúscula fica estatisticamente visível. E "tempo até fechar" mede urgência, dificuldade e fila antes de medir clareza.

A pesquisa em requisitos tem um problema parecido. Entre 57 estudos que propõem critérios de qualidade de texto, 40 discutem o impacto e só 11 trazem alguma evidência empírica dele [@frattini2024, p. 2]. A voz passiva é o exemplo mais instrutivo. Muitos guias a proíbem. Um experimento tinha encontrado prejuízo. Julian Frattini e colegas refizeram a análise dos mesmos dados com um modelo causal explícito, e o efeito deixou de ser significativo: o que parecia culpa da voz passiva passava por outras variáveis [@frattini2024, p. 5-6].

| Conselho comum | O que encontramos sustentando |
|---|---|
| Dê um exemplo com números | Experimento pequeno, efeito grande [@ricca2007] |
| Diga o porquê | Percepção de profissionais entrevistados [@lucassen2016] |
| Traga passos para repetir o defeito | Pedido forte de quem conserta [@zimmermann2010] |
| Evite a voz passiva | Um experimento, enfraquecido na reanálise [@frattini2024] |
| Use sempre o modelo "como, quero, para" | Opinião favorável; nenhum modelo se mostrou melhor que outro [@lucassen2016, p. 8] |
| Preencha todos os campos | Contestado por quem usa [@montgomery2026] |

O que isso autoriza dizer? Que há um mecanismo bem apoiado para o exemplo que separa interpretações, e um apoio de opinião para o resto. Esta aula recomenda o resto porque custa pouco e a perda possível é grande, e não porque alguém provou que ele encurta prazos.

## O registro conta uma versão da história, e muitas vezes a errada
Mesmo um cartão bem cuidado omite. Jorge Aranda e Gina Venolia escolheram dez defeitos recém-fechados na Microsoft e reconstruíram cada história: primeiro com os dados do sistema, depois com mensagens e documentos, por fim entrevistando quem participou. O registro era incompleto nos dez e errado ou enganoso em sete [@aranda2009, p. 302].

Na pesquisa que fizeram em seguida, com 110 respostas, os passos para repetir estavam faltando ou errados em 18% dos casos, a causa em 26% e a correção feita em 35%. A pessoa marcada como dona conduzia de fato a solução em 34% das vezes [@aranda2009, p. 303]. Só 7,3% das pessoas convidadas responderam, então leia os números como ordem de grandeza.

O mais difícil de recuperar era o **porquê**: por que um defeito foi fechado sem conserto, por que o registro ficou semanas parado. E isso, dizem os autores, só aparecia nas entrevistas [@aranda2009, p. 304].

Duas consequências. Para quem lê um cartão antigo: ele é um depoimento, e não uma gravação; se a decisão é cara, procure quem estava lá. Para quem mede o time pelo quadro: datas, donos e estados são os campos menos confiáveis do registro, e um painel feito só deles descreve o quadro, e não o trabalho.

## O agente não levanta a sobrancelha
Quando quem executa é um agente de programação, a falta silenciosa ganha outro peso. Uma pessoa que lê "arrumar o total" pode franzir a testa. O agente recebe uma instrução e a cumpre.

Nicholas Edwards e Sebastian Schuster mediram o efeito com 500 tarefas reais de código aberto, em duas versões: a original e uma resumida, da qual tiraram detalhes. Um agente com o modelo Claude Sonnet 4.5 resolveu 70,8% com o texto completo e 54,8% com o resumido, sem poder perguntar. Quando um segundo agente ficou encarregado de perceber o que faltava e perguntar, o resultado voltou a 69,4%, perto do texto completo [@edwards2026, p. 4].

Lido junto com a primeira parte desta aula, o experimento repete o debate de 2001: a conversa recupera o que o cartão não trouxe. A diferença é que, com o agente, alguém precisa **montar** a conversa. No estudo, quem respondia era outro programa, sempre disponível e com a resposta à mão. Os autores avisam que pessoas de verdade são menos cooperativas do que isso [@edwards2026, p. 5-6].

O conjunto original de onde saíram essas tarefas conta a mesma história pelo outro lado. Em 2024, 93 pessoas que programam revisaram 1.699 tarefas. Em 38,3% o enunciado foi marcado como insuficiente, e em 61,1% os testes podiam reprovar uma solução correta [@openai2024]. Eram relatos reais, de projetos respeitados, escritos para gente que já conhecia o projeto. Eram autônomos para aquela leitora, e deixaram de ser para outra.

E o que ajuda um agente? No estudo das 3.180 mudanças, tarefas com nota alta em todos os critérios positivos foram aceitas em 77,1% dos casos; com nota baixa em todos, em 45,9%. O que mais se associou à aceitação foi o tamanho contido e o texto que se sustenta sozinho. Surpresa: bons passos de reprodução andaram com **menos** aceitação, 11,5 pontos a menos [@sayagh2025, p. 6-7].

::: limite Associação, e em um só agente
Defeito difícil costuma ter passos detalhados e também costuma ser recusado. A dificuldade pode explicar as duas coisas. A nota dos critérios foi dada por um modelo de linguagem, com conferência manual de uma parte, e o estudo só cobre um agente [@sayagh2025, p. 5-6 e 11]. "Escreva assim e será aceito" não é uma conclusão disponível.
:::

A regra prática é de responsabilidade. Um agente que não pergunta transforma toda lacuna em decisão tomada. Antes de entregar o cartão, peça a ele que **liste as suposições** que fará, e leia a lista. É o teste da pessoa de fora, adaptado. E a prova continua sendo conferida por alguém que não a escreveu.

## No Brasil, o cenário bem escrito que ninguém relê
Uma forma popular de escrever a prova é o cenário em linguagem comum: "dado que há duas caixas, quando fecho o pedido, então o total é 130". Ferramentas transformam esse texto em teste automático. A dissertação de Moraes ouviu 24 profissionais que trabalham assim, muitos em times brasileiros.

Eles relatam ganhos que conversam com esta aula: clareza do que fazer, menos "telefone sem fio" entre quem pede e quem faz, gente nova produzindo mais cedo [@moraes2016, p. 72]. Relatam também o que atrapalha: desenvolvimento mais lento no começo, dificuldade de mostrar o valor para a cliente e pouca participação dela na escrita [@moraes2016, p. 62 e 77]. Uma das pessoas foi direta: se ninguém vai olhar os cenários depois, não gaste tempo escrevendo [@moraes2016, p. 81].

São percepções de quem adotou a prática, e quem a abandonou não foi ouvido. O conselho, ainda assim, é bom e vale para qualquer formato. A forma "dado, quando, então" organiza a frase. Quem dá sentido a ela é a leitora do outro lado.

## O cartão como coleira
Um cartão autônomo dá liberdade a quem executa: a pessoa sabe o destino e escolhe o caminho. O mesmo cartão pode tirar essa liberdade. Três sinais mostram para que lado o quadro foi.

**O cartão diz cada passo.** Quem escreve pensa, quem executa obedece. É a separação entre concepção e execução que a administração científica defendia no começo do século XX, em versão digital. O time perde a pessoa que perceberia o erro do plano.

**O cartão vira ponto.** Bertram registrou os dois lados da posse. Ter um nome no cartão dava responsabilidade, e as pessoas valorizavam isso. Também dava à chefia um lugar para cobrar [@bertram2009, p. 71-72]. Quando a quantidade de cartões fechados vira nota, as pessoas fatiam o trabalho em cartões minúsculos e deixam de registrar o que não rende.

**O que não tem cartão não existe.** Ajudar uma colega, acalmar uma cliente, estudar. Esse trabalho costuma cair sobre as mesmas pessoas, e some do painel. Uma linha no combinado do time resolve metade: "nem todo trabalho precisa de cartão, e ninguém é avaliado pela contagem".

Os três sinais são leitura desta aula. Não procuramos, e por isso não citamos, uma medida do quanto eles são comuns.

## Os defeitos mais comuns, e a pergunta que os pega
| Defeito | Como aparece | Pergunta que o revela |
|---|---|---|
| Título que cabe em tudo | "Melhorias no carrinho" | Se eu trocar o título por outro do quadro, alguém nota? |
| Solução no lugar do problema | "Criar botão de recalcular" | O que acontece com a cliente se não existir botão? |
| Dois cartões em um | "Corrigir o frete **e** revisar os textos" | Dá para entregar só a primeira metade? |
| Prova que já passa | "Uma caixa dá 75" | O que essa prova mostra hoje? |
| Prova sem dono | "Validar com a área" | Quem, até quando, e o que essa pessoa vai olhar? |
| Anexo que some | "Ver mensagem de ontem no grupo" | Alguém de fora consegue abrir isso daqui a um ano? |
| Causa inventada | "Erro do usuário" | Que observação sustenta essa causa? |
| Urgência sem razão | "Urgente!!!" | O que piora, para quem, se ficar para segunda? |

A penúltima linha merece memória. É a mais curta da tabela e a que mais custou, no caso que abriu esta parte.

## Quando não escrever um cartão assim
- **A mudança custa menos que o texto.** Um acento errado: corrija e registre em uma frase.
- **As duas pessoas estão resolvendo juntas agora.** Escrevam depois, em três linhas, o que ficou decidido.
- **O sistema está fora do ar.** Primeiro o serviço volta. O registro da emergência tem outro formato, em [aula:itil].
- **Ninguém entende o problema ainda.** Um cartão completo daria uma aparência falsa de clareza. Abra uma investigação com pergunta e prazo.
- **A leitora é você, hoje.** Um lembrete em uma palavra serve. Reescreva se passar para outra pessoa ou para a semana que vem.

O critério por trás da lista é o do modelo: pouca chance de fazer falta, reparo barato ou leitora que já sabe. Quando os três falham ao mesmo tempo, escreva com cuidado.

# agora
## Para segunda-feira: um cartão inteiro, com o motivo de cada linha
Este é o cartão do frete depois de tudo o que a aula discutiu. É fictício e cabe em uma tela. A coluna da direita não vai para o quadro: explica por que a linha existe.

| Linha do cartão | Por que está aqui |
|---|---|
| **Cobrar um frete por pedido** | O título diz a mudança |
| **Hoje:** um pedido com 2 caixas paga 2 fretes. O total aparece maior que o anunciado, e 9 clientes escreveram ao atendimento na última semana. | Fato, quem sente, consequência |
| **Depois:** um frete por pedido, para qualquer quantidade de caixas e de endereços. | Destino, sem o caminho |
| **Continua igual:** 1 caixa dá 75. | Protege o que já funciona |
| **Fora:** entrega no exterior. | Evita trabalho que ninguém pediu |
| **Prova 1:** 2 caixas, dois endereços: 130. Hoje dá 150. | Falha hoje; elimina "um frete por endereço" |
| **Prova 2:** 3 caixas, um endereço: 185. Hoje dá 225. | Falha hoje; elimina "desconto de um frete" |
| **Restrição:** o valor do frete vem da transportadora. | Limite real, com fonte |
| **Palpite do Nilo:** o total parece ser somado em dois lugares. | Pista marcada como pista |
| **Quem responde dúvidas:** Dalva, até quarta; depois, Jussara. | A conversa continua possível |
| **Leu sem ajuda:** Téo, segunda. Perguntou dos dois endereços; virou a prova 1. | O teste e o que ele rendeu |

São onze linhas, e quase nenhum cartão precisa das onze. As quatro que raramente saem são: hoje, depois, uma prova que falha hoje e quem responde dúvidas. As outras entram quando a falta delas seria silenciosa.

## Doze minutos, do rascunho ao "pode começar"
1. **Minutos 1 a 3, sozinha.** Escreva hoje, depois e uma prova. Sem modelo, com frases suas.
2. **Minuto 4, sozinha.** Refaça a prova no sistema de agora. Ela falha? Se passa, pare: o problema é outro.
3. **Minutos 5 a 9, com alguém de fora da conversa.** A pessoa lê em silêncio e responde a três perguntas, em voz alta. Você não completa nem corrige. Anota.
4. **Minutos 10 a 12, sozinha.** Reescreva só onde a resposta saiu diferente da sua.

As três perguntas:

- "O que muda, e para quem?"
- "Que exemplo você testaria primeiro, e que resposta espera?"
- "O que você faria se descobrisse que *(invente um imprevisto)*?"

A terceira vem do estudo com os batalhões. As ordens pareciam claras até o imprevisto chegar. Um imprevisto inventado leva um minuto e mostra se a pessoa entendeu o motivo ou decorou a instrução.

A pergunta que **não** serve é "ficou claro?". Quase todo mundo responde que sim, por gentileza ou porque acha que entendeu.

## Para o time: um combinado de meia página
| Combinado | Texto de exemplo |
|---|---|
| Para entrar no quadro | Uma frase com o que aconteceu. Nada mais é obrigatório |
| Para começar | Hoje, depois, uma prova que falha agora, e uma leitora de fora |
| Quem completa | Quem vai começar, junto com quem relatou |
| Quando a dúvida aparece no meio | Pergunta no cartão, com prazo e com o que faremos se ninguém responder |
| Quando o pedido muda | Mudamos o topo do cartão e anotamos quem decidiu |
| Para encerrar | A prova foi conferida por quem não executou; o cartão diz o que ficou de fora |
| Códigos de encerramento | Existe "não descobrimos a causa". Quem relatou pode reabrir |
| Uso proibido | Contar cartões para comparar pessoas |

A linha do meio, "o que faremos se ninguém responder", transforma espera em decisão. "Sem resposta até quarta às 12h, seguimos com um frete por pedido, para qualquer endereço." Quem discorda tem um motivo para responder.

## Quatro objeções que vão aparecer, e o que responder
**"Ágil é conversa, não documento."** De acordo, e Jeffries pede a confirmação por escrito mesmo assim. O cartão não substitui a conversa: guarda o que ela decidiu. Pergunte quem vai lembrar da decisão em seis meses.

**"Não temos tempo para isso."** Três minutos rendem a maior parte do ganho, no modelo desta aula. Proponha um teste: duas semanas, só com "hoje, depois e prova", anotando retrabalho por mal-entendido antes e depois.

**"Então vamos tornar tudo obrigatório."** Mostre o resultado dos projetos abertos: menos relatos, e não dá para saber quais sumiram. Sugira obrigatório para começar, e livre para entrar.

**"A inteligência artificial escreve o cartão para nós."** Ela escreve bem o que já se sabe. O que falta no cartão costuma estar na cabeça de Dalva. Use a máquina para apontar lacunas e listar suposições, e gente para respondê-las. Um texto fluente sobre um fato que ninguém verificou é a falta silenciosa em sua melhor roupa.

## Exercícios
::: exercicio 1. Básico: fato, restrição, pista ou palpite?
Classifique cada frase de um cartão da biblioteca do bairro. (a) "Quem devolve com atraso acha a multa injusta." (b) "Na terça, 4 das 11 pessoas no balcão contestaram a multa." (c) "A multa máxima é definida por lei municipal." (d) "Vi na tela de devolução que a conta usa a data do carimbo." (e) "Deve ser o feriado que atrapalha."
:::
::: solucao
(a) **Palpite** com cara de fato: generaliza, sem dizer quem viu. (b) **Fato**: quem, quando, quantas. (c) **Restrição**, e falta o número da lei, para que alguém confira. (d) **Pista**: observação sobre o sistema, com quem viu; ainda não é a causa. (e) **Palpite**, e a palavra "deve" já avisa. Ele é bem-vindo, desde que fique marcado.
:::

::: exercicio 2. Básico: conserte sem inventar
"Como leitora, quero uma busca melhor, para achar livros melhor." Reescreva o que for possível e escreva as perguntas que precisam de resposta. Você não pode inventar fatos.
:::
::: solucao
Quase nada pode ser reescrito, e perceber isso é o exercício. O texto honesto é: "Suspeitamos que a busca não ajuda quem procura livros. Não sabemos em que caso." As perguntas: quem reclamou, e o que digitou? O que apareceu, e o que a pessoa esperava? Com que frequência? O que ela fez depois: desistiu, perguntou no balcão?

O cartão certo por enquanto é de investigação: "observar cinco buscas no balcão até quinta e anotar o que foi digitado e o que faltou". Quem escreveu "a busca não encontra nomes com acento" inventou um fato plausível, o tipo mais caro de erro nesta aula.
:::

::: exercicio 3. Intermediário: vale escrever a prova?
Escrever a prova custa 4 minutos. Uma pergunta custa 30 minutos, e refazer custa 180. (a) A prova fará falta em 20% dos casos. Quanto de falta silenciosa é preciso para que escrever compense? (b) E se fizer falta em 10%? (c) O que muda se três pessoas novas lerem o cartão ao longo do ano?
:::
::: solucao
(a) Mesmo com $s=0$, o custo de deixar em branco é $0{,}2 \times 30 = 6$ minutos, maior que 4. Escrever compensa sempre. A fórmula de $s^{*}$ daria um número negativo, $(20-30)/150$, e o teorema avisa: ela só vale quando $w > qA$.

(b) Agora $qA = 3 < 4$, e há limiar: $s^{*} = (4/0{,}1 - 30)/(180-30) = 10/150 \approx 6{,}7\%$. Se mais de uma falta em quinze passa sem ninguém notar, escreva.

(c) O texto é pago uma vez, e cada leitura nova traz a sua chance de falta. Com três leituras independentes, o custo esperado de deixar em branco triplica: em (b), com $s=0$, vai a 9 minutos, e escrever compensa sem falta silenciosa nenhuma.
:::

::: exercicio 4. Intermediário: quantos exemplos fixam a multa?
A biblioteca quer: "R\$ 2 por dia de atraso, contados só depois de três dias de tolerância". Quatro leituras possíveis, para $d$ dias de atraso: **P** (pretendida), $2(d-3)$ quando $d>3$; **T**, passou de três dias, cobra todos: $2d$; **M**, igual a P com teto de R\$ 20; **I**, a tolerância acaba no terceiro dia, que já é cobrado: $2(d-2)$ quando $d>2$. Você pode usar $d=3$, $d=5$ e $d=15$. Qual é o menor conjunto que fixa P? Ele é o que você poria no cartão?
:::
::: solucao
| $d$ | P | T | M | I |
|---|---|---|---|---|
| 3 | 0 | 0 | 0 | 2 |
| 5 | 4 | 10 | 4 | 6 |
| 15 | 24 | 30 | 20 | 26 |

Um exemplo é suficiente: com $d=15$, as quatro respostas são diferentes, e só P dá 24. No caso do frete eram necessários dois. O número depende das interpretações, e não do tamanho da regra.

No cartão, eu poria **dois**: 15 dias dão 24, e 3 dias dão 0. O primeiro fixa P **entre estas quatro**. O segundo fica na fronteira da tolerância, onde uma quinta leitura, que não listei, tem mais chance de aparecer. O teorema garante o resultado para o $H$ que você escreveu. O exemplo de fronteira é um seguro contra o $H$ que você não imaginou.
:::

::: exercicio 5. Avançado: o que o rodízio muda
Em um time de cinco pessoas, os cartões são sorteados: quem escreve tem uma chance em cinco de executar o próprio cartão. Use o modelo do benefício $2a\sqrt{x}$ com $a^2 = 12$ minutos e suponha que $\beta$ seja essa chance. (a) Quanto tempo a pessoa gasta e que fração do ganho o time recebe? (b) O que acontece se quem escreve sempre acompanhar a primeira meia hora da execução, e isso dobrar $\beta$? (c) Critique a hipótese sobre $\beta$.
:::
::: solucao
(a) $\beta = 0{,}2$. O tempo é $0{,}04 \times 12 = 0{,}48$ minuto, cerca de 29 segundos. A fração é $2(0{,}2) - 0{,}04 = 0{,}36$. O time recebe 36% do possível.

(b) $\beta = 0{,}4$: tempo de $0{,}16 \times 12 = 1{,}92$ minuto, quatro vezes mais, e fração $0{,}8 - 0{,}16 = 0{,}64$. Dobrar a parte que a pessoa sente quase dobra o ganho do time.

(c) As pessoas não são tão indiferentes: há cuidado com colegas, reputação e hábito, e tudo isso sobe $\beta$. Também pode descer, se quem escreve é cobrada pela quantidade de cartões. O modelo serve para comparar arranjos, e não para prever segundos. O uso honesto é a direção: aproximar quem escreve de quem executa melhora o texto sem nenhuma regra nova.
:::

::: exercicio 6. Avançado: leia o resultado como quem revisa um artigo
Um time leu que, depois de adotar modelos de texto, projetos abertos passaram a demorar mais para fechar relatos. Conclusão do time: "modelo atrasa o trabalho; vamos apagar o nosso". Liste três explicações alternativas, diga que dado separaria cada uma, e explique por que o caso do time pode ser diferente.
:::
::: solucao
**Mistura diferente.** Relatos inválidos, que fecham depressa, deixaram de chegar. Dado: comparar o tempo só entre relatos válidos, antes e depois. É a hipótese dos autores [@li2022, p. 9].

**Carga.** O projeto adotou o modelo **porque** estava sobrecarregado, e a sobrecarga continuou. Dado: o número de itens abertos, que o estudo controla em parte, e projetos parecidos que não adotaram nada, no mesmo período.

**Desistência seletiva.** Quem relata problema pequeno desistiu, e sobraram os difíceis. Dado: tamanho dos consertos antes e depois, e uma pesquisa com quem abriu e não enviou.

O desenho do estudo compara a tendência antes e depois da adoção em cada projeto. Ele percebe a mudança, e não prova a causa. O caso do time difere em pontos que importam: quem relata é colega, é obrigado a relatar e pode ser chamado para conversar. Uma boa decisão seria cortar o modelo pela metade e medir idas e voltas por cartão, e não o tempo total.
:::

::: exercicio 7. De qualificação: o posto que quer fila menor
**O caso, fictício.** O posto de saúde Jardim Aurora usa um sistema de marcação feito pela prefeitura. Chega à equipe este cartão, marcado como urgente:

"Reduzir faltas nas consultas. Problema: 31% das pessoas marcadas não vêm. Resultado: faltas abaixo de 15%. Prova: painel mostra menos de 15% por um mês. Fazer: mandar mensagem na véspera e bloquear por 60 dias quem faltar duas vezes."

Os fatos que a equipe levantou em dois dias:

- o painel conta como falta quem chegou atrasado e foi atendido por encaixe; a recepção estima que isso seja um terço das faltas;
- de 40 pessoas que faltaram, uma agente comunitária conseguiu falar com 22: 9 não sabiam da consulta, 7 não puderam sair do trabalho, 4 não tinham como ir, 2 melhoraram;
- um bairro sem sinal de celular estável tem 18% das marcações e 29% das faltas;
- a secretaria de saúde cobra o número e já anunciou a meta;
- uma médica defende o bloqueio: "a vaga perdida é de alguém que precisava";
- a empresa do sistema entrega a mensagem em uma semana e o bloqueio em dois dias.

Reescreva o pedido em um ou mais cartões e escreva um parecer de até uma página para quem o assinou. Trate o argumento da médica com justiça.
:::
::: solucao
**O que um bom parecer percebe.** O cartão original parece completo. Tem problema, resultado e prova com número. Ele falha em três lugares que esta aula ensinou a olhar.

**O problema mistura duas coisas.** "31%" vem de um campo que chama atraso de falta. Se a estimativa da recepção estiver certa, a falta verdadeira fica perto de 21%. É só uma estimativa, e precisa de conferência antes de virar base de decisão.

**A prova passa sem o problema sumir.** Dá para chegar a menos de 15% mudando a contagem, ou bloqueando quem falta: a pessoa bloqueada não aparece no painel, porque não consegue marcar. O número melhora, e ela fica sem consulta. A prova é larga demais em um sentido e cega no outro.

**O bloqueio é uma solução vestida de pedido.** Das 22 pessoas ouvidas, 20 deram motivos que um bloqueio não resolve: não sabiam, não puderam sair do trabalho, não tinham transporte. A amostra tem um defeito que precisa ser dito: as 18 que não atenderam podem ser justamente as mais difíceis de alcançar.

**Cartões defensáveis:**

1. *Contar falta e atraso em separado.* Hoje: quem chega atrasado e é atendido aparece como falta. Depois: duas contagens. Prova: a pessoa que chegou às 9h20 para as 9h e foi atendida aparece em "atraso", e não em "falta". Continua igual: o total de marcações.
2. *Avisar na véspera, por um caminho que chegue.* Hoje: 9 de 22 não sabiam da consulta. Depois: toda pessoa marcada recebe aviso, por mensagem ou, onde o sinal falha, pela agente comunitária. Prova: em uma lista de 30 marcadas, as 30 têm aviso registrado, incluindo as do bairro sem sinal. O efeito nas faltas é acompanhado à parte, por oito semanas.
3. *Investigar o horário.* Pergunta: quantas consultas poderiam ser à noite ou no sábado? Prazo: duas semanas. Entrega: uma página, com o custo de equipe.

**Sobre o bloqueio.** A médica tem razão no ponto central: a vaga perdida faz falta a alguém. Há respostas que protegem a vaga sem punir, como lista de encaixe e cancelamento por mensagem. O bloqueio atinge mais quem tem trabalho sem flexibilidade e quem mora onde o sinal falha, e pode ferir direitos de acesso à saúde. Isso é pergunta para a gestão e para o jurídico, e não para um cartão de sistema.

**Outra resposta defensável** aceita um bloqueio brando, só do agendamento pela internet, mantendo o balcão, por prazo curto e com revisão. Ela precisa mostrar como evita punir quem não foi avisado, e só pode começar depois do cartão 2.

**Resposta fraca.** Executar o pedido como veio porque "a secretaria mandou", ou recusar tudo sem oferecer o que fazer na segunda-feira.

**Critérios de correção, 10 pontos.** Percebe que o painel mistura atraso e falta e trata a proporção como estimativa (2). Mostra que a prova passa com o problema intacto (2). Separa trabalho entregue de efeito esperado (1). Escreve ao menos uma prova que falha hoje e que outra pessoa confere (2). Reconhece quem não foi ouvido: as 18 pessoas (1). Trata o argumento da médica com uma alternativa concreta (1). Diz o que não cabe à equipe decidir (1). Perde 2 pontos quem inventar fato que o caso não traz.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Acrescentar um segundo exemplo, escolhido para separar interpretações, reduz a execução errada mais do que acrescentar o mesmo tempo de texto?

**Método.** Prepare doze cartões curtos de um sistema de teste, cada um com três interpretações plausíveis descobertas antes, em um piloto com outras pessoas. Três versões de cada: só texto; texto mais um parágrafo; texto mais um exemplo que separa. Sessenta participantes, cada um com quatro cartões de cada tipo, em ordem sorteada. A tarefa é dizer a resposta do sistema em cinco casos novos.

**Medida.** Acerto nos casos novos, tempo, número de perguntas que a pessoa gostaria de fazer e a confiança dela. A combinação de confiança alta com erro é a falta silenciosa, medida diretamente.

**Análise.** Modelo que considera a pessoa e o cartão como fontes de variação, com o plano publicado antes da coleta. Os resultados de Ricca, com 15 pessoas, servem para planejar o tamanho, com cautela: efeitos de estudos pequenos costumam encolher quando são repetidos.

**Ameaças.** As interpretações saem de um piloto, e o exemplo pode funcionar só para elas: inclua casos em que nenhuma versão ajuda. Estudantes não são o time de ninguém: se possível, repita com dez profissionais. Quem participa pode aprender o truque no terceiro cartão: compare a primeira metade com a segunda. Veja com a sua instituição se é preciso passar pelo comitê de ética.

# lembrar
## O que está firme e o que balança
| Afirmação | Força | De onde vem |
|---|---|---|
| Quem relata sabe o que ajuda e, mesmo assim, não fornece | Pesquisa com 345 pessoas experientes de três projetos | [@zimmermann2010] |
| Perguntas dentro de relatos ficam muitas vezes sem resposta | Contagem em 600 relatos de dois projetos | [@breu2010] |
| Exemplos ajudam a entender um pedido ambíguo | Experimento com 15 estudantes | [@ricca2007] |
| Um exemplo só ajuda se separar interpretações | Demonstrado, para interpretações conhecidas | [@goldman1995] e conta desta aula |
| Formulários reduzem comentários e também reduzem relatos | Associação antes e depois, em projetos abertos | [@li2022] |
| O registro omite, e o porquê é o mais difícil de recuperar | Dez casos e 110 respostas em uma empresa | [@aranda2009] |
| Texto melhor encurta o prazo | Fraca e contraditória | [@zimmermann2010; @frattini2024] |
| A pessoa de fora vale mais que duas de dentro | Modelo com números inventados | Conta desta aula |

A penúltima linha é a que mais merece ser repetida em voz alta. Quem defende o cartão bem escrito prometendo velocidade vai perder a discussão na primeira medição. A promessa que se sustenta é outra: menos gente trabalhando com convicção na direção errada.

## O que está em disputa hoje
::: debate O cartão deve ser incompleto ou completo?
**Incompleto de propósito.** O texto detalhado mata a conversa, fecha decisões cedo e envelhece. O cartão é um lembrete [@jeffries2001].

**Completo para quem executa.** A conversa não chega a quem está longe, a quem entra depois nem a um agente. Quem executa pede mais informação técnica, e não menos [@medeiros2017, p. 95].

**Onde cada um tem razão.** Com cinco pessoas na mesma sala e reparo imediato, o lembrete é suficiente. Com distância, tempo ou máquina no meio, ele falha. O critério é o preço do reparo. O erro é decidir pelo gosto, ou pelo nome do método.
:::

::: debate Um agente deve perguntar ou supor?
**Perguntar.** O experimento de Edwards e Schuster mostra que perguntar recupera quase todo o desempenho perdido com um pedido vago [@edwards2026].

**Supor e mostrar.** Cada pergunta interrompe alguém. Se refazer é barato, uma primeira versão com as suposições escritas pode ensinar mais que uma lista de perguntas.

**O que decide** é, de novo, o custo de refazer e a chance de ninguém notar. Com um agente rápido, refazer ficou barato. **Conferir** não ficou, e é aí que a suposição silenciosa se esconde.
:::

## Três problemas em aberto, e como investigá-los
::: aberto Que critérios de qualidade do texto mudam alguma coisa?
**Por que está aberto:** só 11 de 57 estudos que propõem critérios trazem evidência empírica do impacto [@frattini2024, p. 2].
**Método:** experimentos pequenos e repetidos, um critério por vez, com o modelo causal declarado antes.
**Dado:** decisões erradas de quem lê, e não a nota que o texto recebe.
**Ameaça:** participantes estudantes, tarefas de brinquedo.
**O que mudaria a conclusão:** se só os exemplos resistirem, a maior parte dos guias de escrita de requisitos pode encolher para meia página.
:::

::: aberto Quem deixa de relatar quando o formulário cresce?
**Por que está aberto:** o estudo dos modelos vê a queda dos relatos e só pode especular sobre a causa [@li2022, p. 8].
**Método:** sortear, em um mesmo sistema, formulário curto ou longo por visita.
**Dado:** abandono por campo, valor dos relatos recebidos e, com autorização, uma conversa com quem desistiu.
**Ameaça:** quem desiste é, por definição, difícil de encontrar.
**O que mudaria a conclusão:** se os relatos perdidos forem todos ruído, o formulário longo está absolvido.
:::

::: aberto O que faz um cartão continuar útil para uma leitora de outro ano?
**Por que está aberto:** Aranda e Venolia mostraram o que falta no registro de defeitos recentes, em uma empresa, e pedem que o estudo seja repetido em outras [@aranda2009, p. 307]. Não encontramos, nesta busca, um acompanhamento de cartões antigos com leitoras novas.
**Método:** dar cartões de dois anos atrás a pessoas recém-chegadas e pedir decisões que o time já tomou.
**Dado:** acerto da decisão e que parte do cartão foi usada.
**Ameaça:** só sobrevivem os cartões de sistemas que sobreviveram.
**O que mudaria a conclusão:** se o porquê não ajudar a leitora tardia, a recomendação de escrevê-lo perde o argumento principal.
:::

## O que faria esta aula mudar de conclusão
- Um experimento maior em que exemplos não ajudassem a entender pedidos ambíguos.
- Uma medição em times profissionais mostrando que a leitura por alguém de fora não encontra lacunas que as de dentro perdem.
- Evidência de que o hábito de perguntar cedo, sem texto, dá o mesmo resultado com equipes distantes.
- Agentes que percebam a própria suposição tão bem quanto uma colega atenta. Nesse dia, parte do trabalho de escrever passa a ser trabalho de responder.

## Para guardar
Três frases cabem na borda do monitor.

1. Se isto faltar, alguém nota antes de gastar o dia?
2. Que exemplo separa o que eu quis dizer do que ela pode entender?
3. Quem não estava na conversa já leu, e o que perguntou?

A terceira é a que dá mais trabalho e a que mais ensina. O cartão melhora um pouco. Quem escreveu melhora mais.
