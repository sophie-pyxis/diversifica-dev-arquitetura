# ideia
## Prever é dizer uma distribuição, e o pote é uma
Uma previsão completa não é uma data. É uma lista de datas possíveis, cada uma com a sua chance. Tilmann Gneiting, Fadoua Balabdaoui e Adrian Raftery abrem um artigo muito citado com essa exigência: previsões reduzem a incerteza e quase nunca a eliminam, então deveriam ter a forma de uma distribuição de probabilidade sobre o que pode acontecer [@gneiting2007, p. 243]. A meteorologia fala assim há décadas. Quem planeja trabalho ainda responde com um dia.

O pote de Caetano é a maneira mais curta de chegar a essa lista. Ele supõe que cada semana futura será igual a uma das oito passadas, todas com a mesma chance. Com isso, a pergunta "quando acaba?" vira uma conta sobre somas.

::: definicao Previsão por vazão, nesta aula
Dado o histórico $x_1, \dots, x_n$ de itens terminados por semana e uma lista com $N$ itens por fazer, o prazo é o menor número de semanas $T$ em que a soma das semanas futuras chega a $N$:
$$ T = \min \{\, k : X_1 + X_2 + \dots + X_k \ge N \,\} $$
A previsão é a distribuição de $T$, calculada como se cada $X$ fosse sorteado do histórico, com reposição.
:::

A mesma conta responde a duas perguntas da primeira passada. "Em quantas semanas?" fixa $N$ e procura $k$. "Quantos itens até a feira?" fixa $k$ e procura $N$. As duas leem a mesma tabela por lados diferentes, porque terminar até a semana $k$ é o mesmo que somar ao menos $N$ em $k$ semanas.

## Efron queria saber outra coisa
A técnica de sortear os próprios dados com reposição tem nome, **bootstrap**, e o artigo que a apresentou é de Bradley Efron, em 1979 [@efron1979]. Vale notar a diferença entre o uso dele e o nosso, porque ela explica um erro comum.

| | O bootstrap de Efron | O pote de Caetano |
|---|---|---|
| Pergunta | Quanto a minha média mudaria se eu tivesse colhido outros dados? | Quando a lista acaba? |
| O que varia | O histórico | O futuro |
| O que se sorteia | $n$ papéis, o mesmo tamanho da amostra | Quantos forem precisos para chegar a $N$ |
| O que ele ignora | O futuro | A dúvida sobre o histórico |

A última linha é a que interessa. O pote trata as oito semanas como se fossem a verdade completa sobre o time. O bootstrap de Efron existe porque elas não são. Mais adiante, os dois serão usados juntos, e a chance prometida a Dulce vai diminuir.

## O sorteio nasceu de um jogo de paciência
Usar o acaso para fazer contas também tem uma história com cartas. Roger Eckhardt recuperou anotações do matemático Stanislaw Ulam, que contou de onde tirou a ideia. Em 1946, recuperando-se de uma doença, ele jogava paciência e quis saber a chance de uma partida dar certo. Tentou calcular por combinações e desistiu. Perguntou-se então se não seria mais prático distribuir as cartas umas cem vezes e contar os sucessos [@eckhardt1987]. A conversa com John von Neumann levou o método aos primeiros computadores, e ele ganhou o nome do cassino de Monte Carlo.

A diferença entre as cartas de Ulam e os papéis de Caetano é a alma desta aula. O baralho tem 52 cartas, conhecidas uma a uma. Quem embaralha direito sorteia do mundo verdadeiro, e mais partidas significam mais verdade. O pote de Caetano é uma amostra de um baralho que ninguém viu inteiro. Mais sorteios significam mais verdade sobre a amostra.

## O histórico é uma visão de fora
Há duas maneiras de prever um trabalho. Na **visão de dentro**, olha-se para ele: as tarefas, as pessoas, os riscos, e monta-se uma história de como vai ser. Na **visão de fora**, olha-se para trabalhos parecidos e pergunta-se quanto levaram. Bent Flyvbjerg descreve a segunda em três passos: escolher uma classe de casos semelhantes, montar a distribuição do que aconteceu com eles e situar o caso atual nessa distribuição [@flyvbjerg2006, p. 7].

Ele conta uma história de Daniel Kahneman que mostra as duas em uma tarde. Uma equipe escrevia um currículo escolar. Cada pessoa anotou em um papel quantos meses faltavam, e as respostas foram de 18 a 30. Então alguém pediu ao especialista do grupo que lembrasse de equipes parecidas. Cerca de 40% delas nunca tinham terminado. As outras tinham levado de sete a dez anos. Ele mesmo não tinha usado essa lembrança ao dar o seu palpite. O grupo ouviu, seguiu em frente e terminou oito anos depois [@flyvbjerg2006, p. 7-8].

O pote é uma visão de fora feita com o próprio time. A classe de casos semelhantes são as suas semanas. Isso tem uma vantagem, porque ninguém é mais parecido com o time do que ele mesmo, e uma fraqueza: a classe tem oito membros e nenhum deles é uma catástrofe. O pote de Caetano não sabe que 40% dos currículos nunca terminam.

## Vizinhos que se confundem com ele
| Ideia | De onde vêm os números | Para que serve melhor |
|---|---|---|
| Previsão por vazão | Itens terminados, contados | Uma lista de itens parecidos, com um time que já tem ritmo |
| PERT e três pontos | Opinião sobre cada tarefa | Trabalho sem histórico; veja [aula:pert] |
| Faixa com confiança | Qualquer origem | O jeito de dizer o resultado; veja [aula:faixa] |
| Velocidade em pontos | Tamanho estimado do que terminou | Planejar com itens desiguais; veja [aula:pontos] |
| Lei de Little | Médias de fila, chegada e saída | Tempo médio de um item, e não de uma lista; veja [aula:littleproc] |

Uma simulação de Monte Carlo pode rodar com qualquer uma das duas primeiras linhas. O nome descreve o sorteio, e não a origem dos números. Um dos casos desta aula mostra o que acontece quando essa diferença some da apresentação.

## As condições cabem em uma palavra difícil
A primeira passada listou condições: itens parecidos, o mesmo time, lista que não cresce, semanas futuras como as passadas. A estatística junta quase todas em uma ideia, a **permutabilidade**. As semanas são permutáveis quando a ordem delas não carrega informação: se alguém embaralhasse as passadas e as futuras, você não saberia dizer quais são quais.

Pense em como isso pode falhar. Se o time está melhorando, as recentes são maiores, e a ordem conta. Se uma semana ruim puxa outra, a vizinhança conta. Se em janeiro metade das pessoas viaja, o calendário conta. Cada falha tem um conserto diferente, e a parte sobre o funcionamento por dentro passa por eles.

# imagine
## O que o pote do pescador acerta e o que ele esconde
**Onde acerta.** O pescador não tenta explicar o mar. Ele não precisa saber por que uma semana rendeu 3 quilos e outra, 7. O pote carrega as causas sem as nomear: vento, preço do gelo, dor nas costas. É uma força do método, porque ninguém é obrigado a listar os motivos de atraso para que eles entrem na conta.

**Onde engana.** O pote não tem estações. Os papéis do verão e os do inverno se misturam, e um sorteio pode dar oito semanas de verão em julho. Devolver o papel também apaga a memória: no mar, uma semana de temporal costuma vir seguida de outra.

**O que esconde.** Em que semanas ele escreveu um papel? Se só escreveu quando foi ao mar, o pote não contém as semanas em que o barco ficou no conserto. O papel que falta é sempre o mais importante, e o pote não tem como avisar que ele falta.

# preveja
## Por que a conta com a média fica no meio
Quase todo mundo faz 40 ÷ 5 e entende o 8 como prazo seguro. A média divide os futuros mais ou menos ao meio, e ficar no meio quer dizer falhar em quase metade deles. O engano não é de aritmética. É de pergunta: a conta responde "quando, se tudo for médio?", e o ouvido escuta "quando, com certeza?".

A pequena sobra acima da metade, 55 e não 50, também tem explicação. O trabalho acaba quando a soma **passa** de 40, e a última semana quase sempre termina itens a mais do que faltavam. Se a pergunta fosse chegar a 41, a chance em 8 semanas cairia para 44 em 100. Um item muda onze pontos. Guarde esse número: ele mostra que discutir se a previsão é de 55 ou de 57 é discutir menos do que o tamanho de um item.

## Dez mil sorteios parecem saber mais do que oito semanas
Quando a tela mostra "93,3%", a casa decimal passa autoridade. Ela é verdadeira sobre o pote e quase nada diz sobre o mundo. Tim Hesterberg, estatístico que escreveu um guia longo sobre reamostragem para quem ensina, separa as duas coisas: mais sorteios reduzem o ruído do sorteio, e não mudam o centro, a largura nem a forma do que se está sorteando [@hesterberg2015, p. 28]. E é direto sobre amostras muito pequenas: o método não supera a fraqueza delas.

O ruído do sorteio, aliás, cabe em uma linha de conta. Com 10.000 repetições e uma chance perto de 55%, ele é da ordem de meio ponto para cada lado: $\sqrt{0{,}55 \times 0{,}45 / 10000} \approx 0{,}005$. A incerteza que vem de só ter oito semanas é mais de dez vezes maior, como veremos. Dobrar os sorteios é polir a parte que já brilha.

## Um erro da máquina pesa mais que um erro da pessoa
Suponha que Dulce aceite as 9 semanas e o time leve 10. O que ela conclui? Que o método não presta. Se Igor tivesse chutado 8, e o time levasse 10, ela diria que ele foi otimista e perguntaria de novo a ele na próxima vez.

Berkeley Dietvorst, Joseph Simmons e Cade Massey estudaram essa reação, em tarefas de previsão com prêmio por acerto. As pessoas costumam abandonar um modelo depois de vê-lo errar, mesmo quando ele acerta mais que elas. O remédio que encontraram é curioso: deixar que mexam um pouco no resultado. Quando podiam ajustar a previsão, mesmo dentro de limites apertados, muito mais gente escolhia usá-la, e saía com previsões melhores. O tamanho do ajuste permitido quase não importava [@dietvorst2018].

São experimentos com participantes avaliando casos como notas de estudantes, e não diretoras com uma data para o cartaz. A sugestão para a reunião é inferência desta aula, e tem duas metades. Antes: diga que 9 semanas falham em cerca de 7 de cada 100 futuros sorteados, para que uma falha não pareça mentira. Durante: aceite um ajuste pequeno, com o motivo escrito. "Dulce soma uma semana por causa do carnaval" é uma previsão melhor, e agora é dela.

## Pedir palpites não dá a mesma coisa mais barato
Igor perguntou se cada um deveria dar um palpite por item. Magne Jørgensen e colegas mediram o que acontece quando se pede a profissionais um mínimo e um máximo com 90% de confiança. Em três projetos reais, o resultado caiu dentro da faixa em 33%, 44% e 21% das atividades [@jorgensen2004, p. 8]. A aula [aula:faixa] trata desse excesso de confiança por inteiro. Aqui ele serve de contraste: contar o que terminou não pede a ninguém que avalie a própria certeza. É menos trabalho e tira da sala uma fonte conhecida de erro. Ela não some de vez, porque alguém ainda escolhe o que entra no pote.

# rodar
## A tabela inteira, sem sortear nada
O pote tem oito papéis, e as somas possíveis são poucas. Dá para calcular a chance exata em vez de sorteá-la. O programa guarda a chance de cada soma e, a cada semana, espalha essa chance pelos oito papéis.

```python rodar
pote = [4, 6, 5, 3, 7, 5, 6, 4]


def somas(pote, semanas):
    chance = {0: 1.0}
    for _ in range(semanas):
        nova = {}
        for soma, p in chance.items():
            for papel in pote:
                total = soma + papel
                nova[total] = nova.get(total, 0) + p / len(pote)
        chance = nova
    return chance


def pronto(pote, itens, semanas):
    todas = somas(pote, semanas).items()
    return sum(p for soma, p in todas if soma >= itens)


for semanas in (7, 8, 9, 10):
    chance = 100 * pronto(pote, 40, semanas)
    print(f"até {semanas} semanas: {chance:.1f} em 100")
```

A primeira passada anunciou 55 para a semana 8, e a conta exata dá 55,7. A diferença é o ruído de 10.000 sorteios, do tamanho previsto. Nenhum dos dois números está errado, e nenhum merece a casa decimal em uma reunião. Troque a lista `pote` pelo histórico do seu time e o 40 pelo tamanho da sua lista.

Sortear continua sendo útil quando as regras ficam complicadas: a lista cresce, uma pessoa sai em maio, dois times dependem um do outro. A conta exata serve para conferir o sorteio no caso simples.

## Metade da dúvida está onde o sorteio não olha
O pote responde a uma pergunta: dado que o time é **este**, quanto a sorte das próximas semanas pode variar? Falta a outra: o time é mesmo este? Oito semanas deram média 5. Outras oito poderiam ter dado 4,6 ou 5,4.

::: teorema As duas fontes de incerteza de uma soma futura
Suponha semanas independentes, com a mesma média $\mu$ e a mesma variância $\sigma^2$. Observamos $n$ e prevemos a soma das próximas $K$ por $K\bar x$. A variância do erro é
$$ \mathrm{Var}\Big( \sum_{j=1}^{K} X_j - K \bar x \Big) = K\sigma^2 + \frac{K^2 \sigma^2}{n} = K \sigma^2 \Big( 1 + \frac{K}{n} \Big) $$
:::

::: demonstracao
A soma futura e a média passada usam semanas diferentes, logo são independentes, e as variâncias se somam. A soma de $K$ semanas independentes tem variância $K\sigma^2$. A média de $n$ semanas tem variância $\sigma^2/n$, e multiplicá-la por $K$ multiplica a variância por $K^2$. Somando, $K\sigma^2 + K^2\sigma^2/n$.
:::

O primeiro termo é a sorte do futuro. O segundo é a ignorância sobre o time, e o pote o esquece. A razão entre eles é $K/n$, e disso sai uma regra que cabe em um bolso: **quando você prevê mais semanas do que as que observou, a maior parte da incerteza está no que você não sabe sobre o time, e não na sorte**. Com oito semanas de histórico e nove de previsão, a parte esquecida é 53% do total.

Quanto isso muda a promessa? Há duas maneiras de incluir o segundo termo. A primeira usa uma fórmula clássica, com a curva t. A segunda é um **pote de potes**, que qualquer pessoa faz com papel: antes de cada futuro, sorteie oito papéis com reposição para montar um pote novo; depois sorteie as semanas dele. É o bootstrap de Efron dentro da previsão.

| Prazo | Pote simples | Pote de potes | Fórmula com a curva t |
|---|---|---|---|
| 8 semanas | 56 em 100 | 54 em 100 | 54 em 100 |
| 9 semanas | 93 em 100 | 85 em 100 | 82 em 100 |
| 10 semanas | mais de 99 | 97 em 100 | 93 em 100 |

O prazo do meio quase não se move. A ponta segura, que é a que se promete, perde de 8 a 11 pontos. O pote de potes ainda fica um pouco estreito, e o motivo é conhecido: a variância calculada dentro de uma amostra de $n$ é menor que a verdadeira por um fator $(n-1)/n$ [@hesterberg2015, p. 22]. Com $n = 8$, faltam 12,5% da variância.

::: exemplo O que dizer a Dulce
"Com o que vimos até agora, 9 semanas cumprem entre 80 e 85 vezes em 100, e 10 semanas, bem mais de 90. Em três semanas eu saberei melhor." A frase é menos bonita que "93,3%". É a que o histórico sustenta.
:::

```svg alt="Barras duplas para 8, 9 e 10 semanas: pote simples 56, 93 e 99; pote de potes 54, 85 e 97" legenda="A barra cheia trata as oito semanas como certeza. A barra listrada admite que elas são uma amostra. A diferença aparece no prazo seguro, e não no do meio."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><text x="200" y="24" font-size="15" fill="#a9b7c6" text-anchor="middle">chance em cada 100</text><rect x="60" y="38" width="18" height="18" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="86" y="53" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">pote simples</text><rect x="214" y="38" width="18" height="18" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="240" y="53" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">pote de potes</text><path d="M24 224H384" stroke="#94a3b8" stroke-width="2"/><rect x="36" y="151.2" width="38" height="72.8" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="55" y="144.2" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">56</text><rect x="80" y="153.8" width="38" height="70.2" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="99" y="146.8" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">54</text><path d="M82 175l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M82 189l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M82 203l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M82 217l34 -14" stroke="#facc15" stroke-width="1.5"/><text x="77" y="246" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">8 semanas</text><rect x="160" y="103.1" width="38" height="120.9" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="179" y="96.1" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">93</text><rect x="204" y="113.5" width="38" height="110.5" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="223" y="106.5" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">85</text><path d="M206 135l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M206 149l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M206 163l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M206 177l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M206 191l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M206 205l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M206 219l34 -14" stroke="#facc15" stroke-width="1.5"/><text x="201" y="246" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">9 semanas</text><rect x="284" y="95.29999999999998" width="38" height="128.70000000000002" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="303" y="88.29999999999998" font-size="16" fill="#6aaeff" text-anchor="middle" font-weight="700">99</text><rect x="328" y="97.89999999999999" width="38" height="126.10000000000001" rx="3" fill="#332c12" stroke="#facc15" stroke-width="2"/><text x="347" y="90.89999999999999" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">97</text><path d="M330 119l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M330 133l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M330 147l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M330 161l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M330 175l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M330 189l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M330 203l34 -14" stroke="#facc15" stroke-width="1.5"/><path d="M330 217l34 -14" stroke="#facc15" stroke-width="1.5"/><text x="325" y="246" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">10 semanas</text></svg>
```

## A lista cresce, e o prazo foge mais do que ela
A condição "a lista não cresce" é a que mais falha, e o seu efeito tem uma forma traiçoeira. Suponha que, a cada semana, entrem itens novos. O time precisa terminar os 40 e mais tudo o que chegar.

| Entram por semana | Saldo médio | Prazo do meio | Prazo com ao menos 85 em 100 |
|---|---|---|---|
| 0 | 5 | 8 semanas | 9 semanas |
| 1 | 4 | 10 semanas | 11 semanas |
| 2 | 3 | 14 semanas | 15 semanas |
| 5 | 0 | nunca | nunca |

O prazo é a lista dividida pelo **saldo**, e o saldo está no denominador. O primeiro item por semana custa duas semanas. O segundo custa quatro. Perto do ponto em que entra tanto quanto sai, um pedido a mais por semana vale meses.

Por isso, conte duas coisas e não uma: itens terminados e itens que entraram. O pote de papéis pode trazer os dois números no mesmo papel, "terminou 5, entrou 1", e o sorteio respeita as semanas em que as duas coisas aconteceram juntas. Quem leva a previsão a uma reunião ganha um argumento concreto: "cada pedido novo por semana custa duas semanas de prazo, e o seguinte custa mais". A conversa sobre o que cortar está em [aula:renegociar].

## Cada item da lista tem a sua própria chance
"Terminamos os 40 até a feira?" trata a lista como um bloco. Se ela estiver em ordem de importância, a mesma tabela responde a uma pergunta melhor: qual é a chance de **este** item estar pronto na semana 8? O item de posição $j$ entra quando a soma das oito semanas chega a $j$.

| Posição na lista | Chance de estar pronto na semana 8 | Como falar dele |
|---|---|---|
| até o 34º | 97 em 100 ou mais | conte com ele |
| 36º | 90 em 100 | provável |
| 38º | 76 em 100 | provável, sem promessa |
| 40º | 56 em 100 | cara ou coroa |
| 42º | 33 em 100 | se sobrar tempo |
| 44º | 16 em 100 | não anuncie |

A faixa de dúvida é estreita: dez posições separam o quase certo do improvável. Trinta e quatro dos quarenta itens nem precisam de debate. A reunião pode gastar o seu tempo nos seis do fim, que é onde a ordem muda o resultado. E um item essencial na posição 40 é um problema de ordenação, e não de velocidade: suba-o, e a chance dele muda na hora, sem que ninguém trabalhe mais.

Pelo pote de potes, a faixa se alarga para os dois lados. Leia as posições como regiões, e não como fronteiras.

## Contar itens funciona quando a mistura se repete
"Itens de tamanho parecido" soa como se todos precisassem ser iguais. A exigência é mais fraca e mais fácil de violar sem perceber: a **mistura** que falta precisa parecer com a mistura que passou. Se o histórico tem um item grande a cada quatro, o pote já inclui o peso deles. O problema surge quando o time terminou primeiro os pequenos.

Suponha que os 40 itens restantes sejam, em média, uma vez e meia maiores que os terminados. A lista vale 60 dos antigos. O prazo do meio passa de 8 para 12 semanas, e o de 85 em 100, de 9 para 13. Nenhum número do histórico avisa. Avisa uma pergunta feita ao time: "o que falta é mais difícil do que o que já saiu?". Se a resposta for sim, separe os tipos, conte a vazão de cada um ou fatie os grandes antes de prever.

::: limite Itens contam tão bem quanto pontos?
É uma afirmação frequente em textos de quem defende o método. A experiência da Siemens, que veremos adiante, relata que os pontos não tinham relação com o tempo que cada item levava [@vacanti2014, p. 12]. É um relato de uma empresa. Não encontramos, nesta busca, estudo controlado que compare as duas contagens na previsão de datas. Se o seu time já registra as duas, compare você mesmo, com o teste da próxima parte.
:::

## Três coisas que se podem pôr em um papel
Caetano escreveu "itens por semana". Não é a única escolha, e as outras levam a potes com defeitos diferentes.

| No papel | Como se sorteia | Onde falha |
|---|---|---|
| Itens terminados na semana | Tira semanas até a soma chegar à lista | Com poucos itens por semana, quase tudo é 0 ou 1 |
| Dias entre um término e o seguinte | Tira um intervalo para cada item que falta | Términos registrados em lote viram intervalos de zero |
| Dias que cada item levou | Tira uma duração para cada item | É preciso supor quantos andam ao mesmo tempo |

A terceira parece a mais natural, e é a mais traiçoeira. Um item que levou dez dias passou parte deles parado, enquanto outros andavam. Somar durações conta a mesma espera várias vezes. Miranda testou as três ideias e chegou a essa conclusão: a duração foi a pior, com faixas tão largas que não serviam, e o intervalo entre términos funcionou melhor para conjuntos de itens [@miranda2020, p. 63]. A primeira linha da tabela é prima da segunda: contar quantos terminam por semana e medir o tempo entre términos são dois jeitos de olhar o mesmo portão de saída.

O portão é a chave. Quem mede na saída já inclui a fila, as pausas e o trabalho em paralelo, sem precisar entendê-los. Quem mede cada item por dentro precisa de um modelo de como eles convivem.

Falta escolher o tamanho do período. Dias trazem muitos papéis com zero e a memória de segunda-feira. Meses trazem três papéis por trimestre. A semana costuma ser um bom meio, porque engole o ritmo dos dias. Se o seu time fecha tudo no fim de um ciclo de duas semanas, use o ciclo: um pote de semanas teria um papel cheio para cada papel vazio, e o sorteio poderia tirar três cheios seguidos, coisa que nunca acontece.

E o calendário? Se as próximas nove semanas têm dois feriados e uma semana de férias coletivas, o pote não sabe. Marque as semanas curtas antes de sortear. Um jeito honesto é prever em semanas **de trabalho** e só depois pôr as datas no calendário de verdade, pulando as que não existem. O prazo de nove semanas pode virar onze na parede.

## A data deve balançar, e não deve fugir
Refazer a previsão toda sexta incomoda quem queria uma data firme. "Semana passada eram 90 em 100, agora são 79?" Vale mostrar como uma previsão saudável se comporta. Pegue o segundo futuro da primeira passada, o que Heloísa sorteou: 4, 5, 3, 6, 4, 5, 4 e 6, com fim na semana 9. A cada sexta, a tabela refaz a conta com o que falta e com o mesmo pote.

| Depois da semana | Terminou | Faltam | Chance de acabar até a 8 | Chance de acabar até a 9 |
|---|---|---|---|---|
| início | | 40 | 56 | 93 |
| 1 | 4 | 36 | 44 | 90 |
| 2 | 5 | 31 | 43 | 92 |
| 3 | 3 | 28 | 18 | 79 |
| 4 | 6 | 22 | 27 | 90 |
| 5 | 4 | 18 | 12 | 84 |
| 6 | 5 | 13 | 8 | 88 |
| 7 | 4 | 9 | 0 | 80 |

A chance da semana 9 sobe e desce entre 79 e 92, e isso é informação chegando. A da semana 8 cai cedo: na terceira sexta já é de 18 em 100. Quem tinha prometido 8 semanas soube cinco semanas antes que precisava conversar. Uma data só teria ficado verde até a véspera.

::: teorema Uma previsão coerente não tem direção prevista
Seja $p_t$ a chance de terminar até o prazo, calculada com tudo o que se sabe na semana $t$. Então $E[p_{t+1} \mid \text{o que se sabe em } t] = p_t$.
:::

::: demonstracao
Chame de $A$ o fato de terminar no prazo. Temos $p_t = P(A \mid I_t)$, em que $I_t$ é a informação da semana $t$. Na semana seguinte sabe-se tudo isso e mais o papel sorteado. A lei da esperança total diz que a média de $P(A \mid I_{t+1})$, tomada sobre os papéis possíveis e pesada pela chance de cada um, é $P(A \mid I_t)$. Essa média é $p_t$.
:::

A prova é curta, e a consequência serve de alarme. Se a data anda para trás **toda** sexta-feira, sempre um pouco, não é azar. Uma previsão honesta se corrige para os dois lados. Um deslize sempre na mesma direção denuncia algo fora do pote: itens entrando sem registro, um "pronto" que volta, ou um histórico de um time que já mudou. Anote a data prevista a cada semana. Quatro recuos seguidos merecem a pergunta "o que o pote não sabe?".

## Saber em um mês se a previsão ainda vale
Uma previsão que ninguém confere vira enfeite. O próprio pote diz quando desconfiar. Em quatro semanas, a soma esperada é 20. A chance de ficar em 15 ou menos, se nada mudou, é de 3 em 100. Então combine antes: "se em quatro semanas terminarmos 15 ou menos, paramos para conversar".

O combinado tem duas utilidades. Ele evita o alarme por uma semana ruim, porque semanas de 3 acontecem em um de cada oito papéis. E evita o silêncio, porque o limite foi escrito quando ninguém estava com medo. Ultrapassá-lo não prova que o time piorou: em 3 de cada 100 vezes ele dispara sozinho. Prova que vale perguntar.

::: experimento Faça com papel, em vinte minutos
Escreva as últimas dez semanas do seu time em papéis, com zeros e tudo. Em cada rodada, monte um pote novo sorteando dez papéis com reposição, e depois tire semanas até acabar a lista. Faça vinte rodadas e ponha os prazos em ordem. O décimo sétimo da fila é a sua promessa de 85 em 100, em rascunho. Depois compare com o que o time teria dito antes de começar. A diferença entre os dois números é o assunto da reunião.
:::

# linhas
## O papel que não está no pote
A linha 1 da folha traz oito números, de 3 a 7. O pote nunca sorteia um 2, nem um 0, nem um 9. Qual é a chance de o futuro trazer uma semana pior do que todas as que já vimos? Não é preciso conhecer a distribuição para responder.

::: teorema A pior semana pode estar à frente
Suponha que as $n$ semanas passadas e as $K$ futuras sejam permutáveis e que não haja empates. A chance de a pior de todas estar entre as futuras é $K/(n+K)$.
:::

::: demonstracao
São $n+K$ semanas. Sem empates, exatamente uma delas é a pior. Como a ordem não carrega informação, cada posição tem a mesma chance de abrigá-la: $1/(n+K)$. As futuras ocupam $K$ posições, e a chance é $K/(n+K)$.
:::

Com 8 semanas de histórico e 9 de previsão, dá $9/17$, cerca de 53%. É **mais provável do que não** que o projeto passe por uma semana pior do que qualquer uma que esteja no pote. Com contagens inteiras há empates, e a chance de uma semana estritamente pior é menor; a ordem de grandeza continua valendo.

Isso não derruba a previsão, porque uma semana ruim entre nove move pouco a soma. Derruba a leitura de "mais de 99 em 100". Chances muito altas moram na cauda, e a cauda é feita do que o histórico curto não mostrou. Uma regra prática desta aula: com menos de vinte semanas, não diga nenhuma chance acima de 90.

## Semanas que se puxam
O sorteio é independente: a semana 3 não sabe o que houve na 2. No trabalho real, uma falha grave ocupa duas semanas seguidas, uma pessoa adoece por um mês, um cliente some e depois volta com tudo. Quando semanas ruins vêm em grupo, as somas variam mais do que o pote imagina.

O programa abaixo mede o tamanho do problema. Ele cria mundos em que a média é sempre 5, com e sem memória entre semanas. Em cada um, monta o pote com o que viu, promete o prazo de 85 em 100 e confere se o futuro cumpriu.

```python rodar
import random


def mundo(sorte, memoria):
    """Semanas de média 5. Com memória, uma puxa a seguinte."""
    humor = 0
    while True:
        puxao = sorte.gauss(0, 2) * (1 - memoria**2) ** 0.5
        humor = memoria * humor + puxao
        yield max(0, round(5 + humor))


def semanas_ate(itens, tirar):
    soma = semanas = 0
    while soma < itens:
        soma += tirar()
        semanas += 1
    return semanas


def cumpridas(historico, memoria, provas=800):
    sorte, acertos = random.Random(17), 0
    for _ in range(provas):
        futuro = mundo(sorte, memoria)
        for _ in range(30):
            next(futuro)
        pote = [next(futuro) for _ in range(historico)]
        sorteios = sorted(semanas_ate(40, lambda: sorte.choice(pote)) for _ in range(200))
        prazo = sorteios[169]
        acertos += semanas_ate(40, lambda: next(futuro)) <= prazo
    return 100 * acertos / provas


for memoria in (0, 0.7):
    for historico in (8, 16, 30):
        nota = cumpridas(historico, memoria)
        print(f"memória {memoria}, {historico} semanas: {nota:.0f}")
```

Leia as três primeiras linhas: sem memória, o pote promete 85 e entrega 79 com 8 semanas de histórico, 86 com 16 e 88 com 30. É a ignorância sobre a média diminuindo. Ele passa um pouco de 85 porque prazos são semanas inteiras, e o arredondamento joga a favor.

Agora as três últimas. Com memória, ele promete 85 e entrega perto de 70. **Trinta semanas de histórico quase não ajudam**, porque o erro não está na quantidade de dados. Está na suposição de que as semanas não se conhecem. São mundos inventados, com uma memória forte. O seu time pode ter menos.

A estatística tem um conserto: sortear **blocos** de semanas vizinhas em vez de semanas soltas. Hans Künsch mostrou em 1989 que, sob certas condições, reamostrar blocos de observações consecutivas funciona para dados que têm dependência, desde que o bloco cresça com a amostra e continue pequeno diante dela [@kunsch1989]. Com papel: cole as semanas de duas em duas e sorteie pares. Com oito semanas, há blocos de menos para confiar no resultado. Serve para ver se o prazo muda muito. Se mudar, você descobriu que a memória importa.

## Que semanas entram no pote
Mais histórico diminui a ignorância sobre a média. Histórico velho traz um time que não existe mais. As duas frases são verdadeiras e puxam para lados opostos.

Imagine um time com 16 semanas: 6, 7, 5, 6, 8, 6, 5, 7, 6, 6 e, depois da saída de duas pessoas, 4, 3, 5, 4, 4, 4. Faltam 40 itens. Os números são inventados.

| Pote | Média | Prazo do meio | Prazo com ao menos 85 em 100 |
|---|---|---|---|
| As 16 semanas | 5,4 | 8 semanas | 9 semanas |
| As 6 últimas | 4,0 | 10 semanas | 11 semanas |

Duas semanas de diferença, e o pote maior é o errado. Nenhuma regra de "use sempre as últimas doze" resolve, porque a escolha depende de um fato que está fora dos números: duas pessoas saíram. A ordem certa das perguntas é esta:

1. O que mudou no time, no trabalho ou no jeito de contar? Corte o histórico ali, e escreva o motivo.
2. Sobraram menos de seis semanas? Então a previsão é um rascunho. Diga isso e marque quando refazer.
3. Nada mudou? Use tudo.

O perigo está em inverter a ordem: olhar os números, achar um trecho que dá um prazo bonito e só então procurar o motivo. Quem corta o histórico depois de ver o resultado escolheu o resultado. Decida o corte antes de fazer a conta, e peça a outra pessoa que confira.

## Um pote feito com o trabalho dos outros
E quando o time não tem histórico nenhum? A visão de fora aceita vizinhos. Este é um pote de verdade: os 14 pregões que Alessandro de Almeida e Hironobu Sano mediram na Base Aérea de Natal, em 2014 [@almeida2018, p. 98]. Somando as fases da tabela publicada, as durações em dias foram:

82, 85, 90, 98, 99, 115, 115, 116, 131, 139, 140, 162, 177 e 191.

Alguém vai abrir o décimo quinto, parecido com esses. Que prazo prometer? Com poucos casos, há uma regra que não precisa de sorteio nem de curva.

::: teorema A regra da fila
Se o próximo caso for permutável com os $n$ já vistos, e não houver empates, a chance de ele ficar abaixo do $k$-ésimo menor é $k/(n+1)$.
:::

::: demonstracao
Ponha o caso novo na fila dos antigos, do menor para o maior. São $n+1$ lugares, todos com a mesma chance. Ele fica abaixo do $k$-ésimo menor dos antigos quando cai em um dos $k$ primeiros lugares. A chance é $k/(n+1)$.
:::

| Prazo | Posição | Quantos dos 14 couberam | Chance para o próximo |
|---|---|---|---|
| 116 dias | 8º | 57% | $8/15 = 53\%$ |
| 162 dias | 12º | 86% | $12/15 = 80\%$ |
| 177 dias | 13º | 93% | $13/15 = 87\%$ |
| 191 dias | 14º | 100% | $14/15 = 93\%$ |

Quem lê a terceira coluna promete 162 dias e acredita ter 86%. A quarta diz 80%, e quem quer 85 em 100 deve prometer 177. Nem o pior caso já visto garante tudo: um em cada quinze processos novos passa de 191, se nada tiver mudado. A regra é grosseira e honesta. Ela só vale se o décimo quinto pregão for mesmo parecido, e isso é uma opinião que ninguém deve esconder dentro do número.

```svg alt="Quatorze pontos em uma linha de 80 a 200 dias, com marcas em 116, 162 e 177 dias e as chances 53, 80 e 87 por cento" legenda="Cada ponto é um pregão medido em 2014. As marcas mostram a chance de o próximo ficar abaixo daquele prazo, se ele for parecido com estes. Depois do último ponto ainda sobra 1 chance em 15."
<svg viewBox="0 0 400 240" font-family="system-ui"><rect width="400" height="240" fill="#0f1419"/><text x="200" y="26" font-size="16" fill="#facc15" text-anchor="middle" font-weight="700">o próximo fica abaixo de…</text><path d="M20 178H384" stroke="#94a3b8" stroke-width="2"/><circle cx="44" cy="168" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="53" cy="152" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="68" cy="168" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="91" cy="168" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="94" cy="152" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="140" cy="168" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="140" cy="152" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="143" cy="136" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="186" cy="168" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="210" cy="168" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="212" cy="152" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="276" cy="168" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="320" cy="168" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><circle cx="360" cy="168" r="7" fill="#6aaeff" stroke="#0f1419" stroke-width="1.5"/><path d="M152 68V178" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="152" y="60" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">53%</text><path d="M285 68V178" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="285" y="60" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">80%</text><path d="M329 96V178" stroke="#facc15" stroke-width="2" stroke-dasharray="5 4"/><text x="329" y="88" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">87%</text><text x="44" y="200" font-size="15" fill="#e6edf3" text-anchor="middle">82</text><text x="143" y="200" font-size="15" fill="#e6edf3" text-anchor="middle">116</text><text x="210" y="200" font-size="15" fill="#e6edf3" text-anchor="middle">139</text><text x="276" y="200" font-size="15" fill="#e6edf3" text-anchor="middle">162</text><text x="360" y="200" font-size="15" fill="#e6edf3" text-anchor="middle">191</text><text x="200" y="226" font-size="15" fill="#a9b7c6" text-anchor="middle">dias de cada pregão</text></svg>
```

## Pedir histórico emprestado, e devolver aos poucos
Um time novo terminou 7 itens na primeira semana e 7 na segunda. O pote dele tem dois papéis iguais e promete 40 itens em 6 semanas, com certeza absoluta. Os times vizinhos, em começos parecidos, ficaram perto de 4 por semana. Quem tem razão? Nenhum dos dois, e há uma conta que pesa um contra o outro.

::: definicao Média com empréstimo
Trate a experiência dos vizinhos como $b$ semanas imaginárias com média $m$. Depois de observar $n$ semanas com média $\bar x$, a estimativa é
$$ \hat\mu = \frac{b\, m + n\, \bar x}{b + n} $$
:::

A fórmula é uma média ponderada, e o seu peso conta a história. No começo, $n$ é pequeno e os vizinhos mandam. Com o tempo, $n$ cresce e eles somem, sem que ninguém precise decidir o dia da troca. Ela é também o resultado exato de um modelo clássico, em que as contagens seguem a distribuição de Poisson e a dúvida sobre a média segue a distribuição gama.

::: demonstracao
Se a média tem densidade proporcional a $\mu^{bm-1}e^{-b\mu}$ e cada semana é Poisson com média $\mu$, a chance de observar contagens com soma $S = n\bar x$ é proporcional a $\mu^{S} e^{-n\mu}$. O produto é proporcional a $\mu^{bm+S-1}e^{-(b+n)\mu}$, que é outra gama. A média dela é $(bm+S)/(b+n)$.
:::

No exemplo, com vizinhos valendo 4 semanas: $(4 \times 4 + 2 \times 7)/(4+2) = 5$ itens por semana. O mesmo modelo dá a previsão completa, já com a dúvida sobre a média: 8 semanas têm 50 chances em 100, e só 11 semanas chegam a 90. É bem longe das 6 do pote de dois papéis.

O número delicado é o $b$. Quantas semanas valem os vizinhos? Se eles são muito parecidos entre si e com o time novo, muitas. Se cada um é de um jeito, poucas. Não há como escapar de um julgamento aqui. A vantagem é que ele fica escrito, tem unidade de medida e perde força a cada sexta-feira. Um palpite comum não faz nenhuma das três coisas.

## Os casos que nunca terminaram também entram
A fila dos pregões só tem quem chegou ao fim. E os que foram cancelados? Se eles ficam fora sem aviso, a previsão responde a outra pergunta: "quanto leva, **para os que terminam**?". Na história do currículo, a conta ficaria assim: 60% terminam, em sete a dez anos. O prazo do meio entre os que terminaram seria perto de oito e meio. Mas a chance de terminar em até dez anos, olhando de hoje, é de 60%, e nenhum prazo chega a 85.

A regra é curta de escrever e desconfortável de usar. Ponha os casos abandonados na fila, no fim dela, com prazo infinito. Se a posição de 85 em 100 cair sobre um deles, a resposta honesta é "não há prazo com essa segurança". O time que só guarda projetos entregues está estudando os sobreviventes.

## Dois times, uma data
O aplicativo da biblioteca pode depender de outro time, que prepara o cadastro de leitores. Suponha que, até a semana 9, o de Caetano termine em 93 de cada 100 futuros, e o outro, em 75. Se um não influencia o outro, os dois terminam em $0{,}93 \times 0{,}75 \approx 0{,}70$: 70 de cada 100. A semana 10 sobe para 87.

Nenhum dos dois relatórios, lido sozinho, mostra 70. E o erro oposto é somar as listas em um pote só, como se quem terminasse antes pudesse ajudar quem está atrasado. Um pote por time, um sorteio para cada, e a data é a do último. A conta de quem espera por quem está em [aula:dependencia].

## Uma promessa sozinha e uma carteira de promessas
A chance adequada também depende de quantas apostas você faz. Quem financia muitos projetos pode aceitar 50 em 100 em cada um, porque o que sobra em uns paga o que falta em outros. Flyvbjerg recomenda a metade nesse caso e deixa os 80 ou 90 para o projeto isolado, sem reserva a que recorrer [@flyvbjerg2006, p. 13].

O argumento tem uma condição escondida: que os erros sejam independentes e se compensem. Isso funciona com dinheiro, que passa de um projeto a outro. Com datas, funciona mal. Uma escola que abre duas semanas antes não devolve as duas semanas à que abriu depois. E quando os projetos dividem as mesmas pessoas, um atraso empurra os outros. Se você tem dez datas prometidas a 50 em 100, espere cumprir cinco, e saiba de antemão que as pessoas prejudicadas nas outras cinco não verão a compensação.

## O último item não é a entrega
O pote conta itens terminados. O público espera o aplicativo no ar. Entre um e outro pode haver um teste geral, uma aprovação, uma publicação na loja, um treinamento. Essas etapas não são sorteadas do histórico de itens, porque não são itens, e ficam fora da previsão sem que ninguém perceba.

Trate-as como um trecho à parte, com a sua própria espera. Se o fim da lista tem um prazo de 10 semanas e a aprovação costuma levar de uma a três, a data é a soma, e a chance é a dos dois juntos. Um bom teste é perguntar: "no dia em que o último item ficar pronto, o que ainda impede uma pessoa de usar?". A resposta costuma ter mais linhas do que o esperado, e a primeira parte de [aula:dependencia] ensina a escrevê-las.

## A chance certa sai do custo de errar
A linha 5 diz que quem arca com o atraso escolhe a chance. Dá para ser mais preciso. Se cada semana de atraso custa $a$ e cada semana de espera com o aplicativo pronto custa $e$, o prazo que custa menos em média é aquele cumprido com chance $a/(a+e)$. Gneiting trata do caso geral: quando errar para um lado e para o outro tem preços diferentes, a melhor resposta única é um ponto da distribuição definido por essa proporção [@gneiting2011]. A demonstração aparece na próxima parte, e um exemplo completo está em [aula:pert].

Para o cartaz de Dulce, a consequência cabe em uma frase. Reimprimir custa pouco: se atrasar custa o mesmo que esperar, a chance certa é 50%, e 8 semanas estão ótimas. Com convidados viajando, se atrasar custa nove vezes mais, ela é 90%, e o prazo é de 10 semanas. "85 em 100" é um hábito do setor, e não uma lei. Pergunte o preço antes de escolher o número.

## O teste que quase ninguém faz: prever o passado
Você não precisa esperar três meses para saber se o pote serve ao seu time. Finja que está no passado.

1. Escolha um dia de seis meses atrás. Esconda tudo o que veio depois.
2. Monte o pote com o que se sabia naquele dia e pergunte: "em quantas semanas terminaríamos 20 itens?". Anote o prazo de 50 e o de 85 em 100.
3. Abra o que aconteceu. Coube?
4. Avance uma semana e repita, até chegar a hoje.
5. Conte. O prazo de 85 deveria ter sido cumprido em cerca de 85% das vezes, e o de 50, em cerca de metade.

O acerto que se procura é o da contagem, e não o de cada previsão. Gneiting e colegas chamam isso de **calibração**, e acrescentam a segunda exigência: entre previsões calibradas, prefira a mais **concentrada** [@gneiting2007, p. 243]. Prometer sempre "entre 1 e 40 semanas" é calibrado e inútil. O mesmo artigo mostra que a primeira exigência sozinha engana: quatro previsores muito diferentes, um deles ideal e três com defeitos, passam no teste mais usado de calibração [@gneiting2007, p. 244-245]. Quantos acertos bastam para desconfiar de um "85" está em [aula:faixa].

Um cuidado: previsões feitas em semanas vizinhas compartilham quase os mesmos dados. Vinte previsões seguidas valem por muito menos que vinte testes independentes. Se o teste reprovar o pote, acredite. Se aprovar, comemore baixo.

## A folha que acompanha a previsão
A frase "93 chances em 100" perde as condições no caminho entre a sala e o corredor. Entregue sempre com esta folha, preenchida aqui para a biblioteca.

| Campo | Exemplo |
|---|---|
| Pergunta | Quando terminam os 40 itens da primeira versão? |
| Contamos como terminado | Publicado e testado por alguém da biblioteca |
| Histórico usado | 8 semanas, de 3 a 7 itens; nenhuma retirada |
| Entradas por semana | 0 supostas; nas 8 semanas entraram 3 no total |
| O que sabemos que vai mudar | Nada até a semana 6; na 7, Igor sai de férias |
| Prazo do meio | 8 semanas |
| Prazo que prometemos | 10 semanas, com chance acima de 90 em 100 |
| Quem escolheu a chance | Dulce, porque a festa tem convidados |
| O que faria mudar | 15 itens ou menos em 4 semanas; mais de 1 entrada por semana |
| Refazemos em | Toda sexta-feira |

Duas linhas mostram problemas à vista. As entradas supostas são zero, e o histórico diz três em oito semanas: ou alguém fecha a porta, ou a suposição está errada. E as férias de Igor são um fato conhecido que o pote desconhece. Escrever as duas ao lado do número é metade do trabalho de prever.

# quebre
## O que as duas semanas apagadas custavam
A primeira passada comparou os prazos do meio: 8 semanas com o histórico limpo, 10 com o completo. O prazo seguro foge mais. Com os dois zeros no pote, chegar a 85 em 100 pede **12 semanas**, e não 9. Quem apagou as semanas ruins tirou três semanas da promessa sem escrever uma linha.

Há um caso intermediário, e ele aparece sempre. O feriado prolongado já passou e não há outro no período. A queda do sistema pode voltar. O conserto é separar o que se sabe do que se sorteia:

- **Fato conhecido** entra no calendário. Se a semana 5 tem feriado, ela é uma semana de zero marcada, e não um papel sorteado.
- **Azar que se repete** fica no pote. Quedas, doenças e urgências não avisam a data.
- **Fato que não volta** pode sair, com o motivo escrito e a assinatura de quem decidiu.

O erro oposto também existe: deixar no pote o zero do feriado **e** marcar o feriado no calendário. Aí a mesma semana é descontada duas vezes, e o plano fica pessimista por engano.

## Noventa por cento de certeza, e a conta foi outra
Edimburgo quis um bonde. O plano de negócio final, de dezembro de 2007, estimou 498,1 milhões de libras, com uma reserva de 15% calculada por simulação de Monte Carlo. Dizia que a chance de a reserva bastar era de 90 em 100 [@flyvbjerg2018, p. 20]. O inquérito público, encerrado em 2023, estimou o custo total em 835,7 milhões, para uma linha mais curta que a planejada, aberta em 2014 e não em 2011 [@railway2023].

A máquina de sortear estava certa. O pote é que era feito de opiniões. A simulação sorteava os riscos listados pela própria equipe, com chances e valores dados por ela. Os relatórios oficiais tinham outro pote à disposição: o que tinha acontecido em projetos de trilhos já construídos. Naquela lista, para cobrir 80 em 100 era preciso acrescentar 57%, e para cobrir 90, 68% [@flyvbjerg2018, p. 23].

| Documento | Reserva | Certeza declarada |
|---|---|---|
| Versão de 2005 | 24% | Folga suficiente em mais de 95 de cada 100 casos |
| Versão de 2006 | 12% | 90 em 100 |
| Versão final de 2007 | 15% | 90 em 100 |
| Histórico de projetos sobre trilhos | 68% | 90 em 100 |

Leia a coluna do meio de cima para baixo. De 2005 a 2007, a equipe estudou melhor os seus riscos, e a reserva ficou menor do que a primeira. A avaliação encomendada pelo inquérito conclui que a análise de risco, em vez de reduzir o otimismo, parece tê-lo aumentado, e que declarar uma certeza alta ajudou a mantê-lo [@flyvbjerg2018, p. 4]. Houve quem avisasse na época: a agência de transportes da Escócia achou a reserva de 12% otimista e escreveu isso. A resposta explicou o processo de gestão de riscos [@flyvbjerg2018, p. 21].

```svg alt="Quatro barras de reserva: 24, 12, 15 e 68 por cento. As três primeiras são da equipe do projeto; a última, do histórico de projetos sobre trilhos" legenda="As três primeiras barras vieram da lista de riscos da equipe. A última veio do que aconteceu em outros projetos. Todas foram apresentadas como números de alta certeza."
<svg viewBox="0 0 400 244" font-family="system-ui"><rect width="400" height="244" fill="#0f1419"/><text x="16" y="26" font-size="15" fill="#a9b7c6" text-anchor="start">reserva sobre o custo</text><text x="16" y="58" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">2005, equipe</text><rect x="16" y="64" width="110.39999999999999" height="16" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="136.39999999999998" y="78" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">24%</text><text x="16" y="106" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">2006, equipe</text><rect x="16" y="112" width="55.199999999999996" height="16" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="81.19999999999999" y="126" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">12%</text><text x="16" y="154" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">2007, equipe</text><rect x="16" y="160" width="69.0" height="16" rx="3" fill="#6aaeff" stroke="none" stroke-width="2"/><text x="95.0" y="174" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">15%</text><text x="16" y="202" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">histórico de trilhos</text><rect x="16" y="208" width="312.79999999999995" height="16" rx="3" fill="#fb8b8b" stroke="none" stroke-width="2"/><text x="338.79999999999995" y="222" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">68%</text></svg>
```

::: limite Quem conta esta história
O relatório de 2018 foi escrito por Bent Flyvbjerg e Alexander Budzier para o inquérito. Flyvbjerg é o autor do método e da base de dados que o relatório recomenda. Ele tinha interesse em que a lição fosse essa, e os fatos citados vêm de documentos públicos do projeto. O próprio texto admite que, mesmo com a análise correta, o bonde poderia ter caído nos 10 piores casos em 100: um resultado ruim, sozinho, não condena uma previsão [@flyvbjerg2018, p. 24]. O inquérito apontou muitas outras causas, de contrato e de gestão. Os valores de 2007 e de 2023 também não medem exatamente a mesma obra.
:::

A pergunta que este caso deixa vale para qualquer gráfico de simulação: **de onde vieram os papéis?** Se a resposta for "das pessoas que querem o projeto", o sorteio repetiu a opinião delas dez mil vezes.

O mesmo cuidado serve para trabalhos sérios. Helena Vilela, na Universidade Federal de Itajubá, juntou simulação de Monte Carlo aos indicadores de custo e prazo de uma obra real. Os cenários otimista, provável e pessimista e as ligações entre as atividades foram dados por um especialista [@vilela2013, p. 7]. É um uso legítimo quando não há histórico, e ela o declara. O resultado deve ser lido como "o que este especialista acredita, com as contas feitas", e não como "o que costuma acontecer".

## O pote brasileiro que para em 25%
O Tribunal de Contas da União também quis um pote para obras. Em 2023, com a cooperação alemã, publicou um guia de previsão por classe de referência para transportes. Os números de prazo impressionam: em 193 contratos de rodovias, metade atrasou 76% ou mais sobre o prazo contratado, e um em cada cinco passou de 147%. Em 249 projetos europeus, a metade ficou em 15% [@tcu2023, p. 19].

O achado mais instrutivo está nos custos. Nos contratos brasileiros de rodovias, todos pareciam ter sobrecusto de até 25%, com um acúmulo em cima desse valor. Não é uma lei da natureza. É uma lei: acima desse limite, pode ser preciso fazer um novo contrato, e ele não precisa mencionar o preço nem o prazo do primeiro [@tcu2023, p. 11]. O estouro não desaparece. Ele muda de contrato, e o histórico o perde de vista. Reagrupar os contratos em obras inteiras só foi possível nas ferrovias, e lá sobraram três casos [@tcu2023, p. 8 e 12].

É o papel que falta do pescador, em escala nacional. Quem sorteasse desse pote nunca tiraria um estouro de 60%, e concluiria que ele não acontece.

O guia avisa que comparar contratos daqui com projetos de lá não dá conclusão robusta, e que os dados devem ser lidos com cautela [@tcu2023, p. 1]. Foi preparado por uma consultoria que vende o método. As duas ressalvas não apagam a lição, que cabe em qualquer time: **procure a regra que faz os casos ruins trocarem de nome**. O item cancelado e reaberto com outro número. O defeito registrado como pedido novo. A versão 1.1 que contém metade da 1.0. Cada um deixa o pote mais bonito.

## Uma empresa que largou as estimativas
O relato mais citado a favor da previsão pelo histórico vem da Siemens Health Services, que fazia sistemas para hospitais. Daniel Vacanti, consultor, e Bennet Vallet, da empresa, contam que os times limitaram o trabalho em andamento, estabilizaram o tempo por item e passaram a simular datas de entrega com o histórico. A prática virou prometer a data mais próxima de 85 em 100 [@vacanti2014, p. 11]. Segundo eles, o modelo se mostrou muito preditivo, e a empresa abandonou a estimativa em pontos [@vacanti2014, p. 12].

Leia com atenção ao que está escrito e ao que falta.

- **A ordem dos fatos importa.** Antes do limite, 85% dos itens terminavam em até 71 dias; depois, em até 43 [@vacanti2014, p. 8]. Só então o histórico serviu de previsão. O pote funciona em um sistema estável, e a estabilidade foi conquistada antes.
- **Não há número de acerto.** O texto diz que as previsões foram muito mais precisas, e não mostra quantas datas foram prometidas nem quantas se cumpriram.
- **Quem escreve vende o método.** Um dos autores presta consultoria nele, e o outro conduziu a mudança.
- **Tudo mudou junto.** Limite, medida e previsão chegaram no mesmo período. O ganho não pode ser atribuído a um só.

O relato mostra que é possível trabalhar assim em 15 times espalhados por três cidades. Não mede quanto a previsão melhorou.

## Uma dissertação que mediu, e o que a medida esconde
Pedro Miranda, na Universidade do Porto, comparou o sorteio do histórico com as estimativas das pessoas, em dados de projetos do instituto Fraunhofer. Em cinco conjuntos de itens, a simulação errou 20% em média, e as estimativas, 134% [@miranda2020, p. 61]. É uma vantagem enorme, e por isso merece exame.

Refizemos a tabela. Um dos erros publicados não confere: o projeto com previsão de 95 horas e resultado de 59 errou 61%, e não 31%. A média quase não muda, porque outro erro era menor do que o impresso. A segunda observação pesa mais: a faixa anunciada como de 95% conteve o resultado em **três dos cinco** casos. Cinco casos são poucos para condenar o método. São suficientes para não repetir "95%".

A terceira é a decisiva, e o próprio autor a registra entre as ameaças. As horas verdadeiras não tinham sido anotadas. O "real" foi **calculado** com as mesmas suposições que alimentam a simulação, como oito horas por dia divididas entre os itens abertos. As pessoas estimavam outra coisa. O estudo comparou uma régua com ela mesma, de um lado, e com uma régua diferente, do outro. A dissertação é útil justamente por mostrar isso às claras. A pergunta para o seu time é: a coisa que prevemos é a coisa que medimos?

## Quando a vazão vira meta
No dia em que alguém disser "quero ver 6 por semana", o pote começa a estragar. As pessoas não precisam mentir. Podem dividir um item em dois, terminar primeiro os fáceis, deixar o difícil parado no fim da lista. A contagem sobe, o valor entregue não, e a previsão passa a prometer com números que não descrevem mais o trabalho. Esse encadeamento é inferência da aula, e o efeito geral de uma medida que vira alvo está em [aula:medirea].

Três proteções custam pouco. Conte pelo time, nunca por pessoa: a vazão individual mede quem pega item pequeno e pune quem ajuda. Mostre, junto com a vazão, a idade do item mais velho, para que o difícil não suma. E deixe escrito que o pote existe para escolher datas. Se ele aparecer em uma avaliação de desempenho, a próxima leva de papéis já virá diferente.

## Quando a previsão entra no contrato
Suponha que Dulce, animada, escreva no contrato do próximo projeto: "o fornecedor informará o prazo de 85 em 100 e pagará multa por semana de atraso". Parece rigor. Veja o que o fornecedor faz.

Se a multa só pune o atraso, a melhor resposta para ele é o prazo mais longo que Dulce aceitar. Se o contrato vai para quem oferece o menor prazo, a melhor resposta é o mais curto que ele consegue defender. Em nenhum dos dois casos o número dito é o de 85 em 100, e nenhum dos dois exige mentira: há sempre um histórico que combina com a resposta conveniente.

::: teorema O preço dos dois erros decide a resposta
Quem perde $a$ por semana de atraso e $e$ por semana prometida a mais escolhe, para gastar menos em média, o prazo cumprido com chance $a/(a+e)$. Com $e = 0$, essa chance é 1, e o prazo escolhido é o maior possível.
:::

::: demonstracao
Aumente o prazo em uma semana. Se o trabalho acabaria depois do prazo, com chance $1-F$, poupa-se $a$. Se já teria acabado, com chance $F$, perde-se $e$. Vale aumentar enquanto $(1-F)a > Fe$, ou seja, enquanto $F < a/(a+e)$. O melhor prazo é o primeiro em que $F$ alcança esse valor. Com $e = 0$, o valor é 1.
:::

Para receber o prazo de 85 em 100, os dois erros precisam custar, na proporção de 85 para 15. Gneiting relaciona esse resultado a formas de remuneração que tornam vantajoso dizer a verdade [@gneiting2011]. Dentro de uma empresa há um caminho mais barato: separar quem prevê de quem é cobrado, guardar as previsões e mostrar a todos quantas se cumpriram. Contrato é assunto para a assessoria jurídica; a conta mostra só para onde cada cláusula empurra.

## Quem paga pela semana que o pote não viu
Uma previsão bem feita distribui risco. Quando Dulce escolhe 8 semanas sabendo que são 55 em 100, ela assume 45. O que costuma acontecer é diferente: a escolha é dela, e a conta aparece para o time, em noites e sábados. O histórico, então, passa a incluir as semanas de hora extra, a média sobe, e a próxima previsão já conta com o sábado como se fosse normal.

Pergunte ao pote de onde vieram as semanas de 7. Se vieram de esforço que ninguém quer repetir, elas são um tipo de dado que precisa de nota, tanto quanto o feriado. Há gente que não pode doar o sábado: quem cuida de alguém, quem estuda à noite, quem está se tratando. Um plano que só fecha com a semana de 7 escolhe, sem dizer, quem consegue ficar no time.

A folha com "quem escolheu a chance" existe por isso. Ela põe um nome ao lado do risco antes que ele aconteça.

## "Não me mande isso por escrito"
Uma companhia de saneamento, fictícia, prepara o aplicativo em que moradores avisam de vazamentos. Faltam 60 itens. As oito últimas semanas renderam 3, 5, 6, 4, 7, 5, 2 e 6. Abílio, superintendente, disse a quatro câmaras municipais que o aplicativo sairia em 11 semanas.

Thaís faz a conta exata do pote. Chance de terminar em 11 semanas: 8 em 100. Em 12, 33. Em 14, 88. Ela liga para contar. Abílio ouve, fica em silêncio e diz: "Entendi. Não me mande isso por escrito".

### Por que alguém prefere não receber
A leitura apressada é que Abílio quer enganar as câmaras. Há outras, e elas vêm antes. A companhia responde a pedidos de informação, e um rascunho com "8 em 100" pode virar manchete sem a frase que o explica. Ele acabou de herdar a promessa de um antecessor. E talvez queira pensar por um dia antes que o assunto tenha dono.

Existe também um mecanismo humano que não exige má-fé. Linh Vu e colegas reuniram 33.603 decisões de 6.531 participantes em experimentos nos quais se podia saber, sem esforço, como a própria escolha afetaria outra pessoa. **Quatro em cada dez preferiram não olhar.** E, quando a informação podia ser evitada, as escolhas generosas caíram 15,6 pontos percentuais em relação a quando ela era mostrada [@vu2023, resumo]. As autorias encontram sinais compatíveis com a busca de uma desculpa que preserve a boa imagem de si.

São experimentos com dinheiro pequeno, em grande parte em laboratório e na internet. Escritório tem contrato, imprensa e carreira. O que se aproveita é a pergunta que Thaís se faz: **o que eu estou ajudando a não saber?** As equipes de manutenção vão ser escaladas para a semana 11. Moradores vão ouvir que podem jogar fora o número de telefone antigo.

### Três respostas, e o que cada uma protege
Thaís pode obedecer. Preserva a relação e deixa a escala de 30 pessoas apoiada em 8 chances em 100. No dia do atraso, dirão que a área técnica nunca avisou.

Pode mandar a folha assim mesmo, com cópia para a diretoria. Protege o próprio nome. Transforma um chefe hesitante em adversário, e a próxima previsão será pedida a outra pessoa.

Ou pode separar o que ele teme do que ela precisa registrar. É o que faz, no mesmo telefonema:

"Entendo o cuidado com o texto. Preciso registrar a previsão, porque a escala da manutenção depende dela. Posso mandar três linhas, com a condição na primeira, e você lê antes. O que você decidir fica na mesma folha, com o seu motivo. Se escolher manter 11 semanas, está escrito que foi uma escolha, e não um engano."

As três linhas: "Com o ritmo das últimas oito semanas e 60 itens, 11 semanas têm 8 chances em 100, e 14 têm 88. Com 45 itens, a conta muda, e podemos refazê-la amanhã. Decisão e motivo: ____".

Abílio respondeu dois dias depois. Pediu a conta com 45 itens e tirou das câmaras a palavra "completo". O que dizer a elas em seguida está em [aula:renegociar].

Há um limite que nenhuma habilidade de conversa apaga. Se alguém manda apagar um registro obrigatório, ou esconder um risco à saúde de quem usa o serviço, já não se trata de estilo. A aula não resolve isso: o caminho é a área jurídica, o controle interno ou a ouvidoria.

**O preço da escolha.** Abílio passou duas semanas falando com Thaís só o necessário. A palavra "completo" custou a ele uma sessão difícil em uma das câmaras. E ela ganhou a fama de quem "escreve tudo", que abre algumas portas e fecha outras.

::: exercicio O telefonema sem rastro
Quem recebe a sua previsão pede que ela não seja registrada. Escreva o que você diz na hora, em até quatro frases, e o registro de três linhas. Depois diga qual motivo legítimo a pessoa poderia ter e o que faria você procurar outro canal.
:::
::: solucao
Na hora: "Posso esperar até amanhã para você ler primeiro. Registrar eu preciso, porque há gente que vai se organizar por essa data. Você quer ajustar a forma comigo?". Registro: ritmo e lista, chance da data prometida e de uma alternativa, espaço para a decisão. Motivo legítimo: medo de que o número circule sem as condições. Outro canal: ordem para destruir registro exigido, ou risco a alguém que não foi avisado.

**Correção, de 0 a 5.** Reconhece um motivo possível sem acusar (1). Diz com clareza que vai registrar, e por causa de quem (1). Dá à pessoa tempo e influência sobre a forma, e não sobre o número (1). O registro tem condição, chance e lugar para a decisão (1). Sabe onde termina a conversa e começa outro canal (1).
:::

**Um degrau acima.** Quem é principal combina antes da crise que toda previsão tem registro curto e dona, para que escrever não pareça ataque. Uma diretora se pergunta por que um superintendente tem medo de um papel. Se a última pessoa que registrou um risco foi chamada para se explicar, e a que calou foi promovida, "não me mande por escrito" é a política da casa, só que dita em voz baixa.

## Quando a opinião vale mais do que o pote
A visão de fora não ganha sempre. Miranda lembra uma revisão de Jørgensen em que 10 de 16 estudos encontraram a opinião de especialistas mais precisa do que modelos formais [@miranda2020, p. 8]. As razões citadas ajudam a decidir: poucos dados, muitas variáveis de entrada e o que a pessoa sabe sobre o caso e o modelo não.

::: debate Modelo ou julgamento
**Pelo modelo.** Ele não se cansa, não quer agradar e não esquece as semanas ruins. A tradição de pesquisa que Dietvorst e colegas resumem encontra modelos superando pessoas em muitas áreas, de notas escolares a diagnósticos [@dietvorst2018].

**Pelo julgamento.** Ele sabe que Igor sai de férias, que o fornecedor faliu, que o item 31 é um projeto disfarçado. Nenhum pote contém o que acontece pela primeira vez.

**Onde cada um vence.** Trabalho que se repete, com contagem honesta: comece pelo pote. Trabalho novo ou time novo: comece pela opinião, em três pontos, e vá trocando por contagem a cada semana. Nos dois casos, use o outro como contestação. Quando pote e pessoa discordam muito, a discordância é a informação: alguém sabe algo que o outro não sabe.
:::

Se for ajustar o pote com julgamento, imponha três limites, por escrito e antes de ver o prazo: o motivo, o tamanho e quem propôs. Depois compare, em cada entrega, a previsão com ajuste e sem ajuste. Em alguns meses você saberá se os seus ajustes ajudam. É provável que alguns ajudem e outros só acalmem.

## Quando não prever assim
- **Lista curta.** Com três itens, pergunte a quem vai fazê-los. A soma de poucos itens depende demais de cada um.
- **Descoberta.** Se ainda não se sabe o que será feito, não há $N$. Preveja o fim da investigação, com um limite de tempo, e não o fim do produto.
- **Uma dependência manda.** Se tudo espera uma licença, o prazo é o da licença. O histórico do time não a apressa; veja [aula:dependencia].
- **A data não muda por causa da previsão.** Se a data está decidida e nada pode sair, a conta só serve para distribuir culpa. Pergunte antes o que se faria com um resultado ruim.

# agora
## Exercícios, do pote à banca
::: exercicio 1. Ler a tabela pelos dois lados
O histórico de um time é 3, 5, 2, 4, 6 e 4, e faltam 24 itens. A conta exata deu: 6 semanas em 56 de cada 100 futuros, 7 em 90 e 8 em 99. (a) Que prazo sai da conta com a média, e que chance ele tem? (b) Que prazo você promete para ao menos 85 em 100? (c) O histórico tem seis semanas e você prevê sete. O que diz a regra do $K/n$?
:::
::: solucao
(a) A média é $24/6 = 4$, e $24/4 = 6$ semanas, com 56 em 100. Mais uma vez, o prazo da média fica no meio.

(b) Pelo pote simples, 7 semanas.

(c) $K/n = 7/6$, maior que 1. A maior parte da incerteza está no que não se sabe sobre o time, e o pote simples não a conta. A chance real de 7 semanas é menor que 90. A resposta prudente promete 8 e marca uma nova conta para daqui a três semanas, quando o pote terá nove papéis.
:::

::: exercicio 2. A regra da fila
Uma escola mediu quanto levaram as últimas 9 reformas de sala, em dias: 20, 22, 25, 26, 30, 31, 35, 48 e 60. (a) Qual a chance de a próxima levar no máximo 48 dias? (b) É possível prometer um prazo com 95 em 100 usando só esses dados? (c) Uma décima reforma foi abandonada no meio. O que muda em (a)?
:::
::: solucao
(a) 48 é o oitavo menor de nove, e a chance é $8/10 = 80\%$.

(b) Não. O maior prazo já visto, 60 dias, dá $9/10 = 90\%$. Para chegar a 95 seriam precisos ao menos 19 casos, porque $19/20 = 95\%$. Qualquer número maior exige uma suposição sobre a forma da cauda, e ela deve ser dita.

(c) A reforma abandonada entra no fim da fila, com prazo infinito. São dez casos, 48 continua em oitavo, e a chance cai para $8/11 \approx 73\%$.
:::

::: exercicio 3. A lista que cresce
Um time termina 6 itens por semana em média e tem 60 na lista. (a) Sem entradas, qual o prazo médio? (b) E com 1, 2, 3 e 4 entradas por semana? (c) Mostre que cada entrada a mais custa mais que a anterior. (d) O que você diria a quem pede "só mais um por semana"?
:::
::: solucao
(a) $60/6 = 10$ semanas.

(b) O saldo é $6 - r$. Com 1, $60/5 = 12$. Com 2, $60/4 = 15$. Com 3, $60/3 = 20$. Com 4, $60/2 = 30$.

(c) Seja $f(r) = N/(m - r)$, com $r$ menor que $m$. O aumento ao passar de $r$ para $r+1$ é
$$ f(r+1) - f(r) = \frac{N}{(m-r-1)(m-r)} $$
Quando $r$ cresce, os dois fatores do denominador diminuem, e o aumento cresce. No exemplo: 2, 3, 5 e 10 semanas.

(d) "O primeiro custa duas semanas; o quarto, dez. Em qual estamos?" A resposta exige contar as entradas, e quase ninguém conta.
:::

::: exercicio 4. Descobrir a direção
Durante seis sextas-feiras, a data prevista de um projeto foi: 10 de maio, 14 de maio, 17 de maio, 23 de maio, 28 de maio e 2 de junho. A gestora diz: "a previsão está funcionando, ela se atualiza". Você concorda? Que três coisas procuraria primeiro?
:::
::: solucao
Não. Uma previsão coerente balança para os dois lados. Se cada revisão tivesse a mesma chance de avançar ou recuar, cinco recuos seguidos aconteceriam em $(1/2)^5$, cerca de 3 em 100. A conta é aproximada, porque uma revisão também pode não mudar a data, e serve para justificar a pergunta.

Procure: itens que entraram sem ser contados; itens dados como prontos que voltaram; e uma mudança no time ou no tipo de trabalho depois das semanas que estão no pote. A segunda se acha comparando a lista de terminados de hoje com a de um mês atrás. A atualização é boa. O que ela está dizendo é que falta algo no pote.
:::

::: exercicio 5. Por que acertar 85% ainda é pouco
Um previsor responde, para qualquer projeto, "85 em 100 de chance de acabar em até 3 anos". Ele acompanhou 200 projetos, e 170 acabaram em até 3 anos. (a) Ele é calibrado? (b) É útil? (c) Proponha um jeito de comparar dois previsores que valorize as duas coisas.
:::
::: solucao
(a) Sim: $170/200 = 85\%$.

(b) Quase nada. Ele diz o mesmo para um conserto de uma semana e para uma ponte. Não ajuda a escolher nem a priorizar.

(c) Primeiro, verifique se cada um é calibrado. Entre os que são, prefira o de prazos mais curtos ou faixas mais estreitas: é a ideia de concentração sujeita à calibração [@gneiting2007, p. 243]. Outra saída é uma pontuação que castiga os dois defeitos ao mesmo tempo, vista em [aula:faixa]. Não vale comparar previsores que avaliaram projetos diferentes, porque um pode ter ficado com os fáceis.
:::

## Uma questão de qualificação: o mesmo pote, três prazos
::: exercicio 6. A feira daqui a doze semanas
Um time fictício mantém o sistema de uma rede de museus. Faltam 60 itens, e a feira é em 12 semanas. A vazão das últimas doze foi 8, 7, 9, 6, 8, 2, 1, 7, 8, 4, 3 e 3. Você apura:

- As semanas de 2 e 1 foram de uma pane no provedor. O contrato é o mesmo, e nada foi feito para evitar outra.
- Antes das três últimas semanas, duas de sete pessoas foram para outro projeto. A diretora diz que "devem voltar em breve".
- Entra cerca de um item novo por semana. O relatório oficial não mostra isso.
- O gerente apresentou o pote sem as semanas da pane, "que foi um caso isolado", e concluiu: "98 em 100 de terminar tudo".

As contas, pelo pote simples:

| Pote | Média | Prazo do meio | 85 em 100 | Terminar os 60 em 12 semanas | O mesmo, com 1 entrada por semana |
|---|---|---|---|---|---|
| As 12 semanas | 5,5 | 11 | 13 | 76 em 100 | 28 em 100 |
| Sem a pane | 6,3 | 10 | 11 | 98 em 100 | 72 em 100 |
| As 3 últimas | 3,3 | 18 | 19 | 0 em 100 | 0 em 100 |

Escreva uma página para a diretora: qual pote você usa, o que recomenda para a feira e o que precisa ser decidido por ela. Diga o que a sua resposta não sabe.
:::
::: solucao
**O pote do gerente não se sustenta.** Tirar a pane exigiria que a causa tivesse sumido, e ela continua. E o número ignora as entradas: com elas, até o pote dele cai de 98 para 72.

**Os outros dois são defensáveis, e respondem a perguntas diferentes.** O das 12 semanas descreve o time **se as duas pessoas voltarem logo**. O das 3 últimas descreve o time **como está hoje**, com três papéis só, o que é muito pouco. A escolha entre os dois depende de uma decisão da diretora, e não de estatística.

**Uma página possível.** "Hoje o time termina perto de 3 itens por semana. Assim, a feira terá por volta de 40 itens antes de descontar os que entram. Se as duas pessoas voltarem nesta semana, o ritmo pode subir a 5 ou 6, e mesmo assim terminar os 60 é improvável enquanto continuar entrando um item por semana: cerca de 28 em 100. Recomendo três decisões até sexta: (1) uma data escrita para a volta das duas pessoas, ou a confirmação de que não voltam; (2) nenhuma entrada até a feira, salvo falha grave; (3) a escolha dos 35 itens que não podem faltar, feitos primeiro. Refaço a conta em três semanas."

**O que ela não sabe.** Se os itens que restam são maiores que os terminados. Quanto a volta das pessoas rende no começo, porque reaprender leva tempo; veja [aula:brooks]. Se haverá outra pane. E três semanas não bastam para distinguir um time mais lento de um mês ruim.

**Critérios de correção.** (i) Recusa o pote sem a pane e explica por quê: 20%. (ii) Liga a escolha entre os outros dois à decisão sobre as pessoas: 25%. (iii) Inclui as entradas: 15%. (iv) Transforma a previsão em itens essenciais e em decisões com dono e data: 25%. (v) Declara o que não sabe, inclusive o tamanho do histórico: 15%. **Perde pontos** quem apresenta um só número, quem faz a média entre os três potes e quem propõe hora extra para fechar a conta sem dizer quem a fará.
:::

## Um roteiro de meia hora para a primeira previsão
1. **Combine o que é terminado** (5 min). Uma frase que duas pessoas aplicariam do mesmo jeito.
2. **Conte as últimas dez a vinte semanas** (10 min). Pela data de conclusão. Zeros ficam. Anote também as entradas.
3. **Pergunte o que mudou** (5 min). Antes de fazer qualquer conta. Corte ali, com o motivo.
4. **Sorteie com um pote de potes** (5 min). Prazo do meio e prazo de 85 em 100.
5. **Preencha a folha** (5 min). Quem escolhe a chance assina.

Se só houver tempo para um dos passos, faça o segundo. Um histórico honesto sem simulação ajuda mais que uma simulação sem histórico honesto.

## Uma pesquisa pequena que você consegue fazer
**Pergunta.** No seu time, o pote prevê melhor que o palpite das pessoas?

**Método.** Durante doze semanas, toda segunda-feira, registre duas previsões para a mesma pergunta: "quantos itens terminaremos em quatro semanas, com 85 em 100 de chance de ser ao menos isso?". Uma vem do pote de potes. A outra, da média das respostas que cada pessoa escreveu em silêncio. Guarde as duas em um envelope, com data.

**Medida.** Para cada previsão, anote se foi cumprida e quantos itens sobraram entre o prometido e o entregue. O método melhor cumpre perto de 85 em 100 e deixa menos sobra.

**Ameaças à validade.** As janelas se sobrepõem, e doze previsões valem como três ou quatro independentes: trate o resultado como indício. As pessoas podem trabalhar para confirmar o próprio palpite: não mostre os envelopes antes do fim. Se alguém contar os itens sabendo o que foi previsto, a definição de terminado pode ceder: peça a contagem a quem não viu.

**O que publicar.** Os dois acertos, com as contagens, e os casos em que os métodos discordaram muito. É nesses casos que se aprende.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Situação |
|---|---|
| O prazo da média é cumprido em perto de metade dos futuros | Provado para o pote; vale para somas parecidas |
| O pote simples promete mais do que sabe | Demonstrado aqui, pelo termo $K/n$ |
| Mais sorteios não corrigem histórico curto | Provado, e aviso explícito na literatura |
| Semanas ruins em grupo quebram a promessa | Medido nesta aula, em mundos inventados |
| Contar itens prevê tão bem quanto somar pontos | Relato de empresa; não encontramos estudo controlado |
| O histórico prevê melhor que a opinião | Depende: há revisões e casos dos dois lados |
| Usar o histórico faz o projeto andar mais rápido | Ninguém deveria prometer isso; prever não é acelerar |

## O que ainda está em aberto
::: aberto Quanta memória têm as semanas de um time
O estrago medido aqui usou uma memória forte e inventada. Não encontramos, nesta busca, um levantamento de quanto uma semana de vazão puxa a seguinte em times reais. **Como investigar:** em um conjunto de times com dois anos de registro, medir a correlação entre semanas vizinhas depois de descontar feriados e mudanças de equipe. **Ameaça:** a data em que alguém fecha o item no sistema não é a data em que ele ficou pronto, e fechar tudo na sexta cria uma memória falsa.
:::

::: aberto O histórico de um time serve a outro
Kula e colegas mostram que o desempenho passado de um time ajuda a explicar o desvio das suas entregas, e sugerem modelos que aprendam com uma janela recente e esqueçam os dados velhos [@kula2022, p. 3584 e 3587]. Falta saber quanto se pode emprestar entre times quando um deles é novo. **Como investigar:** prever times novos com o pote dos vizinhos e trocar aos poucos pelo próprio. **Ameaça:** empresas criam times novos para trabalhos difíceis.
:::

::: aberto Que promessa as pessoas cumprem
Uma previsão muda o que ela prevê. Um prazo folgado pode fazer o trabalho ocupar a folga, e um apertado pode cortar qualidade. A previsão pelo histórico supõe que nada disso aconteça. **Como investigar:** sortear, entre itens parecidos, se o time fica sabendo da previsão. **Ameaça e ética:** ninguém deve ser enganado sobre um prazo que o afeta; o desenho precisa de consentimento e de um jeito de avisar depois.
:::

## O que mudaria a conclusão desta aula
A recomendação de começar pelo pote cairia se um teste com muitos times mostrasse que a opinião, bem colhida, acerta tanto quanto ele. Ela mudaria também se a contagem de itens se mostrasse tão fácil de inflar que nenhum histórico sobrevive a seis meses de uso. E a regra de incluir a ignorância sobre a média perderia importância em times com anos de registro estável, em que o $K/n$ é pequeno. Nesses, o pote simples de Caetano é suficiente.

## Leve isto para segunda-feira
- **Quando pedirem uma data:** "qual chance de falhar você aceita, e quem paga se falharmos?".
- **Quando mostrarem um gráfico de simulação:** "de onde vieram os papéis?".
- **Quando alguém disser 95 em 100:** "quantas semanas de histórico temos, e quantas estamos prevendo?".
- **Quando apagarem uma semana ruim:** "o que garante que ela não volta?".
- **Quando a data recuar de novo:** "o que está acontecendo que o pote não sabe?".

O pote não adivinha o mar. Ele também não faz o favor de dizer isso sozinho. Alguém precisa escrever ao lado do número o que ele supõe, e essa linha costuma ser a parte mais útil da previsão.
