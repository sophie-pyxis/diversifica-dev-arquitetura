# ideia
## A mesma palavra esconde pelo menos sete números
A primeira passada separou três conversas. A pesquisa mostra que a confusão começa antes, dentro da própria palavra "estimativa".

Stein Grimstad, Magne Jørgensen e Kjetil Moløkken-Østvold foram procurar a definição. Leram três livros-texto muito usados de engenharia de software, onze levantamentos sobre estimativas e três artigos com recomendações. Nenhum dos livros definia o termo com precisão. Entre os levantamentos, só um tentava definir [@grimstad2006, p. 4-5]. O resto falava de "estimativa" como se todo mundo soubesse do que se trata.

Eles também acompanharam 32 projetos de uma empresa norueguesa e pediram, em cada um, a estimativa do esforço **mais provável**. O que chegou foi outra coisa. Em 17 projetos, o número já trazia uma folga ou era o preço combinado. Só 6 traziam o que foi pedido, e 9 não puderam ser classificados. Os 6 gastaram em média 11% a mais que o estimado. Os 17 gastaram 8% a menos. Retirada a folga declarada, a precisão dos dois grupos ficou quase igual [@grimstad2006, p. 3]. A diferença estava no significado do número, e não na habilidade de quem estimou.

| Número | Pergunta que ele responde | Quem costuma ser dono |
|---|---|---|
| Mais provável | O que acontece com mais frequência? | Quem faz o trabalho |
| Meio a meio | Que valor tem a mesma chance de sobrar e de faltar? | Quem faz o trabalho |
| Média | Quanto daria, na média, se repetíssemos muitas vezes? | Quem soma vários projetos |
| Plano | Com que número vamos trabalhar no dia a dia? | Quem coordena |
| Orçamento | Quanto está reservado, com folga? | Quem paga |
| Preço | Quanto o cliente aceita pagar? | Quem vende |
| Meta | De que alguém precisa, e quando? | Quem espera o resultado |

As três primeiras linhas são estimativas. As outras quatro são decisões que usam uma estimativa. Misturar as sete em uma coluna da planilha chamada "prazo" é o defeito que esta aula combate.

::: definicao Estimativa, meta e compromisso, nesta aula
**Estimativa** é uma afirmação sobre a incerteza: dado um escopo e o que se sabe hoje, que durações são possíveis e com que chance. Quando ela vira um número só, precisa dizer qual resumo foi usado.

**Meta** é um valor desejado, com um motivo e uma dona. Ela existe mesmo que ninguém saiba se é alcançável.

**Compromisso** é uma promessa aceita. Tem quem promete, a quem, o quê, até quando, em que condições e o que acontece se falhar.
:::

A definição é da aula. A primeira parte segue a visão probabilística que Grimstad e colegas recomendam: "mais provável", "planejado" e "orçado" são pontos da mesma curva, com chances diferentes de serem ultrapassados [@grimstad2006, p. 6].

```svg alt="Curva inclinada para a direita com quatro linhas: mais provável 162 horas, mediana 209, média 236 e 80 por cento em 317" legenda="A curva mostra quanto trabalho o mesmo projeto poderia pedir. As quatro linhas são respostas honestas à pergunta: quanto vai dar?"
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M24 190L38 190L44 190L51 188L58 182L65 173L72 161L78 146L85 130L92 115L99 101L106 90L112 81L119 75L126 71L133 70L140 71L146 73L153 76L160 80L167 85L174 90L180 96L187 102L194 108L201 113L208 119L214 124L221 129L228 134L235 138L242 142L248 146L255 150L262 153L269 156L276 159L282 162L289 164L296 166L303 168L310 170L316 172L323 174L330 175L337 176L344 178L350 179L357 180L364 180L371 181L378 182L384 183L391 183L391 190Z" fill="#16283d" stroke="#6aaeff" stroke-width="3"/><path d="M134 30V190" stroke="#facc15" stroke-width="2.5" stroke-dasharray="none"/><text x="141" y="34" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">mais provável</text><text x="126" y="210" font-size="15" fill="#facc15" text-anchor="middle">162</text><path d="M166 52V190" stroke="#34d399" stroke-width="2.5" stroke-dasharray="7 4"/><text x="173" y="56" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">metade: 50%</text><text x="166" y="228" font-size="15" fill="#34d399" text-anchor="middle">209</text><path d="M184 74V190" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="3 4"/><text x="191" y="78" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">média</text><text x="192" y="210" font-size="15" fill="#f472b6" text-anchor="middle">236</text><path d="M240 116V190" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="9 3"/><text x="247" y="120" font-size="15" fill="#c084fc" text-anchor="start" font-weight="700">80% cabem</text><text x="240" y="210" font-size="15" fill="#c084fc" text-anchor="middle">317</text><text x="200" y="252" font-size="15" fill="#a9b7c6" text-anchor="middle">horas de trabalho; exemplo de Jørgensen</text></svg>
```

## Uma prevê o mundo, a outra pede que o mundo mude
Por que não tratar as três como números da mesma família? Porque são **atos** diferentes. A filosofia da linguagem estuda isso desde J. L. Austin, que notou que falar pode ser agir. Quem diz "prometo" não descreve uma promessa: faz uma.

Um exemplo de Elizabeth Anscombe, contado na enciclopédia de Stanford, separa os casos. Um homem vai ao mercado com uma lista de compras. Um detetive o segue e anota tudo o que ele põe no carrinho. No caixa, as duas listas são idênticas. Mesmo assim, têm funções opostas. A do detetive precisa se ajustar ao carrinho. O carrinho é que precisa se ajustar à lista de compras [@green2020].

A estimativa é a lista do detetive. Se ela não bate com o que aconteceu, o erro está na lista. A meta é a lista de compras. Se não bate, falta trabalho, dinheiro ou tempo. Corrigir a meta no lugar da estimativa, ou o contrário, equivale a mandar o detetive comprar leite.

O compromisso tem uma exigência a mais. Austin chama de **comissivos** os atos em que alguém se obriga a um curso de ação, como prometer e apostar. E alguns atos falham se o outro lado não os acolhe: não existe aposta se ninguém aceita apostar [@green2020]. Aplicado à nossa ata, "o time se comprometeu" pede duas presenças: alguém que se obriga e alguém que aceita aquilo como promessa. A frase "vamos tentar" ficou no meio do caminho. Davi não se obrigou, e Cláudia acolheu mesmo assim.

::: exemplo A mesma frase, três atos
"Doze semanas" pode ser previsão ("acho que leva doze"), pedido ("preciso em doze") ou promessa ("conte com doze"). O número não ajuda a distinguir. O verbo ajuda. Por isso a ata da Escola Jatobá melhora mais com um verbo do que com uma casa decimal.
:::

## Por que uma promessa obriga: quatro respostas
Se a diferença entre prever e prometer é que a promessa obriga, vale perguntar de onde vem a obrigação. Os filósofos discordam, e a discordância tem efeito prático.

- **Convenção.** Para David Hume, prometer é uma invenção humana, útil porque permite cooperar. John Rawls segue a linha: a prática existe, você se beneficia dela, então quebrá-la é pegar carona no esforço dos outros [@habib2022].
- **Expectativa.** Thomas Scanlon objeta que essa conta erra a vítima. Quando uma promessa cai, quem sofre é a pessoa que confiou, e não a instituição de prometer. A obrigação nasce de ter levado alguém a contar com aquilo [@habib2022].
- **Confiança.** Daniel Friedrich e Nicholas Southwood pedem mais: prometer é convidar o outro a confiar em você [@habib2022].
- **Poder de se obrigar.** Para uma linha mais antiga, retomada por autores atuais, a pessoa cria a obrigação ao declará-la, por um poder que é dela [@habib2022].

Leve as quatro para a reunião. Pela última, Davi não deve nada: nunca declarou compromisso. Pela da expectativa, a situação aperta. Ele **sabia** que Cláudia escreveria às famílias e ficou calado ao ler a ata. Deixar alguém contar com um número que você sabe ser frágil já cria um dever, mesmo sem a palavra "prometo". Esta aplicação é da aula, e dela sai uma regra: corrigir a ata no mesmo dia faz parte do trabalho de quem estima.

## O direito brasileiro já distingue as três conversas
A lei trata o assunto com mais cuidado do que muitas atas.

| Situação | O que a norma diz | Tradução para a aula |
|---|---|---|
| Orçamento de serviço ao consumidor | O fornecedor entrega orçamento prévio com valores e com as datas de início e de término. Aprovado pelo consumidor, ele obriga os dois lados e só muda por negociação [@cdc1990, art. 40] | A estimativa vira compromisso no ato de **aprovar** |
| Anúncio com informação precisa | Obriga quem anunciou e entra no contrato [@cdc1990, art. 30] | Divulgar uma meta com data pode criar obrigação |
| Proposta de contrato | Obriga quem propõe, salvo se o contrário resultar dos termos, do negócio ou das circunstâncias [@codigocivil2002, art. 427] | Escrever "previsão, sujeita a revisão" muda o efeito do papel |
| Promessa descumprida | Quem não cumpre responde por perdas e danos [@codigocivil2002, art. 389] | O compromisso tem preço, e a estimativa não |

Repare no artigo 40: o orçamento de consumo já traz a data de término. Uma oficina que escreve "pronto dia 20" e recebe a assinatura do cliente fez uma promessa, ainda que por dentro pensasse em uma previsão. Contratos entre empresas e contratos públicos têm regras próprias. Esta seção explica conceitos e não é aconselhamento jurídico; diante de um contrato real, consulte uma advogada ou um advogado.

A contratação pública brasileira mostra as três conversas em sequência, cada uma no seu documento. O estudo técnico preliminar traz a **estimativa** de valor, acompanhada da memória de cálculo [@lei14133, art. 18]. O edital pode trazer uma matriz que diz quem responde por cada risco [@lei14133, art. 22]. O contrato traz o **compromisso**, e o atraso sem justificativa gera multa [@lei14133, art. 162].

A mesma lei reconhece que a promessa pode falhar sem culpa. Se a administração manda parar o trabalho, o cronograma é prorrogado pelo tempo correspondente [@lei14133, art. 115]. Quando o contrato é para entregar um escopo definido e o objeto não ficou pronto, a vigência se prorroga de forma automática. Se a culpa for de quem foi contratado, vêm as sanções [@lei14133, art. 111]. O texto legal distingue o que atrasou por um motivo do que atrasou por outro. Muita reunião de projeto não chega a esse ponto.

## O Scrum trocou uma palavra em 2011
Os métodos ágeis viveram a mesma confusão. O histórico oficial do Guia do Scrum registra a mudança de 2010 para 2011: o time deixou de se comprometer a concluir tudo o que foi planejado para o Sprint. Passou a fazer uma **previsão**, que muda conforme se aprende [@scrumrev].

A palavra voltou em 2020, em outro lugar. Cada artefato ganhou um compromisso: a lista do produto tem o Objetivo do Produto, a do Sprint tem o Objetivo do Sprint e o incremento tem a Definição de Pronto [@scrumrev]. O time prevê **itens** e se compromete com um **propósito** e com um padrão de qualidade. É uma boa resposta à pergunta "com o que faz sentido se comprometer quando o trabalho é incerto?". O [aula:scrum] trata do resto.

## Compromisso também quer dizer vínculo, e isso atrapalha
Existe ainda outro sentido, vindo da psicologia das organizações. Ali, compromisso não é uma promessa com data. É o **vínculo** de uma pessoa com um projeto, uma equipe ou uma profissão. Pekka Abrahamsson, que levou essa literatura para a engenharia de software, resume as formas mais citadas: a pessoa fica porque acredita, porque já investiu demais para sair ou porque se sente em dívida com os outros [@abrahamsson2002, p. 3-4]. Ele critica a ideia de que existam receitas para fazer alguém se comprometer [@abrahamsson2002, p. 5].

Os dois sentidos se misturam em uma frase comum: "falta compromisso nesse time". Ela pode querer dizer "não cumpriram a data" ou "não se importam". São acusações muito diferentes. Uma equipe pode se importar muito e recusar uma promessa que considera falsa. Outra pode aceitar qualquer data justamente porque não se importa. Quem ouvir a frase deve perguntar de qual dos dois se trata. Medir vínculo pela disposição de prometer pune a pessoa mais cuidadosa da sala.

## Vizinhos que se confundem com as três
- **Prazo-limite.** Data imposta de fora, como a de uma lei. Funciona como meta sem dona presente. A conversa passa a ser sobre escopo.
- **Plano.** A sequência de ações que alguém escolheu. Um plano pode mirar um valor melhor que a estimativa, desde que isso esteja escrito.
- **Confiança.** A chance que acompanha uma faixa. É o assunto de [aula:faixa].
- **Erro de previsão.** A distância entre o estimado e o ocorrido. Só faz sentido para estimativas. Uma meta não "erra".

# imagine
## O que o almoço da avó mostra e o que esconde
**Onde acerta.** As três frases têm donos diferentes. O meio-dia é da família, as duas a quatro horas são da estrada, e "às duas" é de quem telefona. A avó não precisa conhecer o trânsito para planejar o almoço.

**Onde engana.** Na viagem, ninguém ganha nada dizendo um número falso. No trabalho, ganha. Quem quer aprovar o projeto diz menos. Quem teme cobrança diz mais. Boa parte desta aula trata dessa diferença, que a estrada não tem.

**O que esconde.** A avó aparece esperando, e o custo dela some da conta. Se o carro chega às quatro, quem requenta a comida, segura as crianças e desmarca a tarde é ela. Toda promessa de prazo tem uma avó: alguém que organiza a própria vida em torno do número e não estava na reunião.

# preveja
## A expectativa entra na estimativa sem pedir licença
Muita gente prevê que uma pessoa experiente, avisada de que o desejo do cliente não vale como dado, consegue ignorá-lo. Foi testado, e ela não consegue por inteiro.

Jørgensen e Grimstad contrataram 46 empresas de software de vários países para estimar os mesmos cinco projetos. As empresas foram pagas pelo trabalho e não sabiam que participavam de um experimento. Um sorteio decidiu quais receberiam uma informação a mais [@jorgensen2011]. As medianas abaixo estão na apresentação do próprio autor sobre o estudo [@jorgensen2008, p. 8-9].

| O que foi acrescentado ao pedido | Sem a frase | Com a frase | Diferença |
|---|---|---|---|
| "O orçamento preliminar é de 10 mil dólares", com o aviso de que o valor não tinha base e poderia crescer | 956 horas | 724 horas | 24% menos |
| "O cliente espera ter tudo pronto em três semanas" | 214 horas | 142 horas | 34% menos |

A segunda linha é a mais estranha. Um prazo apertado deveria, se muda algo, **aumentar** o esforço, porque obriga mais gente a trabalhar junta. A estimativa caiu. O desejo do cliente puxou o número para perto de si.

O efeito é maior no laboratório. Em outro experimento relatado na mesma apresentação, quem viu antes o número 1.000 estimou em média 555 horas. Quem não viu número nenhum estimou 456. Quem viu o número 50 estimou 99. Quase ninguém achou que tinha sido influenciado [@jorgensen2008, p. 5]. O nome disso é **ancoragem**.

::: limite O que muda do laboratório para o trabalho real
O resumo dos autores faz a ressalva certa. Em campo, informação totalmente irrelevante quase não pesou. O que pesou foi a informação **relevante para o projeto e enganosa para a estimativa**, como orçamento e prazo desejado [@jorgensen2008b]. Esse é justamente o tipo de número que uma meta contém.
:::

A consequência é de ordem, e não de caráter: quem estima não deveria conhecer a meta antes de escrever a sua faixa. Na reunião da Escola Jatobá, Cláudia disse 12 antes de Davi abrir o arquivo. Mesmo que ele fosse o mais honesto dos profissionais, a ordem já trabalhava contra ele.

## Três em dez no passado não garante 30% no futuro
A primeira passada contou: 12 semanas bastaram em 3 de 10 entregas, e 17 bastaram em 8 de 10. É correto como descrição do passado. A previsão apressada é transformar isso em "temos 80% de chance de cumprir 17".

Dá para saber quanto essa leitura exagera, com uma única suposição: a próxima entrega é parecida com as anteriores, a ponto de a ordem em que elas aconteceram não importar. O nome técnico é **permutabilidade**.

::: teorema A chance de a próxima caber no k-ésimo valor
Sejam $n$ durações passadas e a próxima, permutáveis e sem empates. Seja $Y_{(k)}$ a $k$-ésima menor das passadas. Então a chance de a próxima ser menor que $Y_{(k)}$ é $k/(n+1)$.
:::

::: demonstracao
Ponha as $n+1$ durações em fila, da menor para a maior. Como nenhuma ordem é mais provável que outra, a próxima ocupa cada uma das $n+1$ posições com a mesma chance, $1/(n+1)$. Ela é menor que $Y_{(k)}$ exatamente quando ocupa uma das posições $1$ a $k$: se ocupa a posição $j \le k$, há só $j-1 \le k-1$ passadas abaixo dela, e a $k$-ésima está acima. Se ocupa uma posição maior que $k$, pelo menos $k$ passadas estão abaixo. São $k$ posições favoráveis em $n+1$.
:::

Com $n = 10$ e $k = 8$, a chance é $8/11$, cerca de 73%. Com $k = 3$, é 27%. Nem prometer a maior duração da lista chega a 100%: dá $10/11$, ou 91%. Sempre existe a possibilidade de a próxima ser a pior de todas. Empates, como as duas entregas de 14 semanas, só podem aumentar a chance de caber.

Esse resultado é a semente de uma família de métodos chamada **predição conforme**, que dá garantias sem supor o formato da curva [@angelopoulos2022]. A mesma teoria avisa que a garantia é uma média sobre históricos possíveis. Para **este** histórico de dez casos, a chance verdadeira segue uma distribuição Beta [@angelopoulos2022, p. 14]; aqui, com parâmetros 8 e 3, ela fica entre 49% e 91% em nove de cada dez históricos. Dez casos informam, e não dão precisão.

A frase honesta para Cláudia fica assim: "nas dez que temos, 17 semanas bastaram em oito; para a próxima, conte com algo perto de sete em dez, se ela for parecida". Prever com histórico maior é assunto de [aula:previsao].

## "A média resolve" é outra previsão que falha
Se dez tarefas têm, cada uma, um valor mais provável de 162 horas, quanto levam as dez? A resposta que sai da planilha é 1.620. A próxima parte mostra por que esse total quase nunca acontece.

# rodar
## O mesmo projeto tem várias estimativas honestas
Na reunião da Jatobá, a lista de dez durações virou uma faixa. Se alguém exigir um número só, qual é o certo? A estatística responde: depende da pergunta, e a pergunta precisa vir junto com o pedido.

Tilmann Gneiting mostrou por que isso não é preciosismo. Pedir "uma previsão" e depois julgá-la com uma régua qualquer pode levar a conclusões grosseiramente erradas. Há duas saídas: dizer antes como o número será julgado, ou dizer qual resumo da distribuição se quer, como a média ou um certo quantil [@gneiting2011, p. 1]. Jørgensen levou o argumento para o software. O exemplo dele é um projeto cujo esforço segue uma curva inclinada para a direita, como costuma acontecer com trabalho: há um limite para terminar cedo e quase nenhum para terminar tarde [@jorgensen2022, p. 6-7].

| Resumo pedido | Valor, em horas | Chance de o trabalho caber |
|---|---|---|
| Mais provável | 162 | cerca de 31% |
| Mediana | 209 | 50% |
| Média | 236 | cerca de 60% |
| O que cobre 80% | 317 | 80% |

Os três primeiros valores são do artigo. A última linha e as chances são conta desta aula, com a mesma curva. Quatro pessoas competentes, olhando a mesma incerteza, podem dizer 162, 209, 236 e 317 sem que nenhuma esteja errada. A discussão "você está sendo pessimista" costuma ser, no fundo, uma discussão entre a primeira linha e a quarta.

O valor mais provável merece atenção, porque é o que muita gente entende quando ouve "quanto leva?". Nesta curva, ele falha em sete de cada dez vezes. A pessoa que o promete não é otimista nem mentirosa. Ela respondeu a uma pergunta e foi cobrada por outra.

## Somar os valores mais prováveis promete o improvável
O problema cresce quando se somam tarefas. Tome dez tarefas independentes, todas com a curva acima. A soma dos mais prováveis dá $10 \times 162 = 1.620$ horas. A soma das médias dá 2.360.

A média da soma é sempre a soma das médias. Com o valor mais provável isso não vale. Sorteamos esse projeto de dez tarefas 200 mil vezes, em uma simulação desta aula. O total coube em 1.620 horas em cerca de 1,5% dos sorteios. No total das medianas, 2.090, coube em cerca de 25%.

Leia de novo o primeiro número. Cada tarefa tinha 31% de chance de caber no seu valor. O plano inteiro, feito só desses valores, tinha menos de 2%. Ninguém errou nenhuma linha, e a soma ficou impossível. As tarefas de verdade ainda dependem umas das outras, o que muda a conta. [aula:pert] calcula a soma com cuidado, e [aula:dependencia] trata do que as liga.

::: exemplo A regra que cabe em um bilhete
Some médias, nunca valores mais prováveis. Se só houver o mais provável, escreva ao lado do total: "este total é otimista por construção".
:::

## Que data prometer depende de quem paga por errar
Cláudia mudou a pergunta na terceira cena: "que prazo teria servido para 8 das 10?". Por que oito, e não cinco ou dez? Ela escolheu por instinto. Existe uma conta por trás, e ela mostra que a data prometida mistura duas informações: a incerteza do trabalho e o custo do erro.

Suponha que cada semana prometida a mais do que o necessário custe $a$. É o preço de esperar: a escola perde matrículas, a sala fica vazia. Suponha que cada semana de atraso custe $b$: família que faltou ao trabalho à toa, fila, confiança perdida.

::: teorema A promessa mais barata é um quantil
Se a duração tem distribuição $F$, o custo médio de prometer a data $q$ é o menor possível quando $q$ é o menor valor com
$$ F(q) \ge \frac{b}{a+b} $$
:::

::: demonstracao
Aumente a promessa de $q$ para um pouco mais, $q + \delta$. Se o trabalho já cabia em $q$, a espera cresce $\delta$ e o custo sobe $a\delta$. Isso acontece com chance $F(q)$. Se o trabalho não cabia, o atraso encolhe $\delta$ e o custo desce $b\delta$, com chance $1 - F(q)$. A mudança média, por unidade, é
$$ a\,F(q) - b\,(1 - F(q)) = (a+b)\,F(q) - b $$
Enquanto $F(q)$ é menor que $b/(a+b)$, essa mudança é negativa: vale a pena adiar a promessa. Quando $F(q)$ alcança $b/(a+b)$, ela deixa de ser negativa e, como $F$ só cresce, não volta a ser. O primeiro ponto em que isso ocorre é o mínimo.
:::

O resultado é clássico na teoria da decisão. Gneiting o apresenta pelo outro lado: a régua que cobra $a$ por um lado e $b$ pelo outro é a que recompensa quem informa exatamente esse quantil [@gneiting2011, p. 21].

Para a Jatobá, use as dez durações como se fossem a distribuição. Os custos por semana são inventados.

| Data prometida | Atraso e espera custam igual | Atraso custa 4 vezes mais | Espera custa 4 vezes mais |
|---|---|---|---|
| 12 semanas | 3,3 | 12,0 | **4,5** |
| 14 semanas | **2,7** | 7,5 | 6,0 |
| 17 semanas | 3,7 | **5,5** | 13,0 |
| 22 semanas | 7,5 | 7,5 | 30,0 |

```svg alt="Barras do custo médio por data prometida: 12 semanas custa 12, 14 custa 7,5, 17 custa 5,5 e 22 custa 7,5" legenda="Cada barra é o custo médio de prometer aquela data, quando atrasar uma semana custa quatro vezes o que custa esperar uma semana. O ponto mais baixo fica em 17."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="34" y="46.0" width="58" height="132.0" rx="5" fill="#6aaeff"/><text x="63" y="38.0" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">12,0</text><text x="63" y="199" font-size="15" fill="#e6edf3" text-anchor="middle">12</text><rect x="126" y="95.5" width="58" height="82.5" rx="5" fill="#6aaeff"/><text x="155" y="87.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">7,5</text><text x="155" y="199" font-size="15" fill="#e6edf3" text-anchor="middle">14</text><rect x="218" y="117.5" width="58" height="60.5" rx="5" fill="#34d399"/><text x="247" y="109.5" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">5,5</text><text x="247" y="199" font-size="15" fill="#e6edf3" text-anchor="middle">17</text><rect x="310" y="95.5" width="58" height="82.5" rx="5" fill="#6aaeff"/><text x="339" y="87.5" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">7,5</text><text x="339" y="199" font-size="15" fill="#e6edf3" text-anchor="middle">22</text><path d="M20 178H384" stroke="#94a3b8" stroke-width="2"/><text x="200" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">data prometida, em semanas</text><text x="200" y="242" font-size="15" fill="#34d399" text-anchor="middle">17 é a promessa mais barata aqui</text></svg>
```

A mesma lista de dez entregas justifica três promessas diferentes. Se atrasar custa quatro vezes mais, o quantil é $4/5$, e a resposta é 17. Cláudia estava certa em pedir oito em dez, **desde que** o atraso custe umas quatro vezes a espera. Se fosse uma feira de ciências, em que perder o dia arruína tudo e adiar não custa nada, o número subiria. Se fosse um teste interno, em que errar sai barato, 12 semanas seriam uma aposta razoável.

A conta separa os papéis. Davi conhece $F$. Cláudia conhece $a$ e $b$. Nenhum dos dois consegue calcular a promessa sozinho. É por isso que o compromisso se negocia, e é também o motivo pelo qual uma ordem ("são 12") e uma recusa técnica ("são 17 e pronto") falham pela mesma razão: cada uma usa metade da informação.

::: limite O que a conta deixa de fora
Ela supõe que o custo cresce em linha reta, que alguém consegue estimar $a$ e $b$ e que a promessa não muda o trabalho. A terceira suposição é a mais frágil. Quem recebe folga pode usá-la, e quem recebe aperto pode cortar qualidade. A parte sobre o que dá errado volta a isso. E há perdas que não se somam a dinheiro: uma data que protege pessoas não entra nesta tabela.
:::

## A estimativa mexe no trabalho que ela mede
A previsão do tempo não muda a chuva. A estimativa de um projeto muda o projeto. Quem sabe que tem 17 semanas trabalha de um jeito; quem sabe que tem 12, de outro. Isso cria um problema para quem quer aprender com o histórico.

Jørgensen relata que estimativas baixas demais levaram equipes a investir pouco em projeto e em interação com quem usa, na tentativa de caber no número [@jorgensen2006, p. 18-19]. No sentido contrário, folga demais pode ser consumida: uma gerência ouvida por Magazinius e Feldt contou que a sobra vira enfeite no produto [@magazinius2011, p. 6].

Agora imagine alguém comparando estimado e realizado. Nos dois casos, a distância é pequena. O relatório conclui que as estimativas eram boas. Eram? No primeiro, o trabalho encolheu até caber. No segundo, cresceu até preencher. A concordância foi fabricada.

Há três cuidados possíveis, e nenhum resolve por completo:

- registre, junto com o tempo, o que saiu do escopo e que testes não foram feitos;
- pergunte à equipe, no fim, "o que teríamos feito com duas semanas a mais?";
- de vez em quando, guarde uma estimativa sem contá-la a quem executa, e compare depois. Avise antes que isso será feito, porque esconder números da equipe corrói a confiança.

As dez durações da Jatobá carregam essa história. A entrega de 9 semanas pode ter sido um trabalho pequeno ou um trabalho apressado. Antes de usá-la como prova de que "dá para fazer em 9", pergunte a quem estava lá.

## A reunião da Jatobá, em 45 minutos
Este roteiro junta o que se viu até aqui. Os tempos são sugestão da aula. A ordem tem motivo.

1. **Antes, sem a meta (15 min, só quem faz).** O time reúne casos parecidos e escreve a faixa. Ninguém informa a data desejada. É a defesa contra a ancoragem.
2. **A meta, com motivo (5 min).** Quem precisa diz a data e a razão. "12 semanas" vira "12 semanas, porque o período de matrículas abre".
3. **A distância, no quadro (5 min).** As duas linhas ficam lado a lado. Ninguém propõe solução ainda.
4. **O custo de errar (5 min).** Pergunte: "se atrasar uma semana, quem sofre e quanto? E se prometermos uma semana a mais que o necessário?".
5. **O que pode mudar (10 min).** Escopo, data, gente, risco aceito. O trabalho previsto só muda se um desses mudar.
6. **A promessa, com verbo (5 min).** Quem promete diz em voz alta: o quê, até quando, em que condições. Quem recebe repete com as próprias palavras.

O passo 6 parece formal demais e é o mais barato. Ele obriga os dois atos que o compromisso exige: declarar e aceitar.

# linhas
## Quando os interesses se afastam, a estimativa perde detalhe
A linha 4 da folha dizia "Vamos tentar", e a primeira passada explicou que a frase cabe em duas leituras. A economia oferece uma explicação menos inocente: às vezes a resposta vaga é o máximo que a relação permite.

Em 1982, Vincent Crawford e Joel Sobel estudaram uma situação simples. Uma pessoa sabe algo e fala. Outra ouve e decide. Falar não custa nada e não é verificável na hora. As duas têm interesses parecidos, e não iguais [@crawford1982]. É a posição de quem estima diante de quem aprova. Vale refazer aqui a menor versão do modelo.

O tamanho verdadeiro do trabalho é $t$, um valor entre 0 e 1, todos com a mesma chance. Quem decide quer reservar exatamente $t$. Quem estima prefere $t + d$, um pouco mais, para ter folga. As duas perdas crescem com o quadrado da distância. O número $d$ mede o **desalinhamento**.

::: teorema Com muito desalinhamento, nem "grande" e "pequeno" sobrevivem
No modelo acima, uma conversa em que "pequeno" e "grande" significam coisas diferentes só se sustenta se $d < 1/4$. Nesse caso, a fronteira entre as duas palavras fica em $x = \tfrac{1}{2} - 2d$.
:::

::: demonstracao
Suponha que "pequeno" queira dizer que $t$ está entre 0 e $x$, e "grande", entre $x$ e 1. Quem decide responde com o meio de cada pedaço: $x/2$ e $(1+x)/2$. Para que ninguém queira trocar de palavra, a pessoa que está bem na fronteira, com $t = x$, precisa ser indiferente entre as duas respostas. Ela deseja $x + d$. Com perda quadrática, indiferença é estar à mesma distância das duas, ou seja, no ponto médio delas:
$$ x + d = \frac{1}{2}\left(\frac{x}{2} + \frac{1+x}{2}\right) = \frac{1 + 2x}{4} $$
Daí $x = \tfrac{1}{2} - 2d$. Para existir um pedaço "pequeno", é preciso $x > 0$, isto é, $d < 1/4$. Falta conferir os outros valores. Quem tem $t < x$ deseja $t + d$, abaixo do ponto médio, e por isso prefere a resposta menor, "pequeno". Quem tem $t > x$ prefere a maior. Ninguém ganha trocando de palavra.
:::

Leia o que isso diz de uma reunião. Com interesses iguais, $d = 0$, a fronteira fica no meio e a palavra informa bem. Com $d = 0{,}2$, a fronteira cai para 0,1: quase tudo é anunciado como "grande", e a palavra quase não informa. A partir de $0{,}25$, quem ouve faz melhor em ignorar o que é dito. A conversa continua acontecendo, só que vazia.

| Desalinhamento $d$ | Fronteira | Erro que sobra para quem decide |
|---|---|---|
| 0 | 0,50 | 0,021 |
| 0,10 | 0,30 | 0,031 |
| 0,20 | 0,10 | 0,061 |
| 0,25 ou mais | não existe | 0,083, igual a não ouvir nada |

O modelo é um brinquedo. Ele não prevê a sua empresa. Mostra, porém, que a imprecisão pode ser equilíbrio, e não incompetência. Treinar quem estima não resolve o caso em que as pessoas têm motivo para não falar. O remédio que o modelo sugere é diminuir $d$: fazer com que dizer a verdade não custe caro a quem diz.

## Pagar por cumprir a meta compra números errados
O economista Michael Jensen deu ao argumento um título sem rodeios: pagar às pessoas para mentir. Quando o bônus depende da distância entre o resultado e o alvo, chefia e equipe distorcem a **formação** do alvo e depois manipulam o **cumprimento** dele. Com isso, somem as informações que o orçamento deveria carregar entre as áreas [@jensen2003]. A proposta dele é radical: tirar alvos e orçamentos das fórmulas de pagamento e remunerar em linha reta, sem degrau no ponto da meta [@jensen2003]. O próprio resumo admite que a evidência sobre os custos não é extensa. Trate como argumento forte com medição fraca.

Há uma versão miúda desse problema, sem bônus nenhum: a planilha de "acerto das estimativas". A medida mais comum divide a diferença pelo valor real:

$$ \frac{\text{real} - \text{estimado}}{\text{real}} $$

Jørgensen mostrou que ela premia quem estima baixo. O exemplo é um jogo: lance dois dados e multiplique os resultados. A média é 12,25 e a mediana é 10. Se você for julgada pela média dessa medida, o palpite que dá viés zero é 6 [@jorgensen2022, p. 1-2]. Refizemos a conta com as 36 combinações: 6 zera a medida, e a média verdadeira, 12,25, aparece como um exagero de 104%.

Quem estima bem a média é acusada de inflar. Quem estima pela metade recebe elogio. Ninguém precisou mentir: a régua ensinou. O conserto é dividir pelo **estimado**, se o que se pediu foi a média, ou usar a mediana dos desvios, se o que se pediu foi a mediana [@jorgensen2022, p. 4-5]. Para o valor mais provável, ele conclui que não existe medida prática de viés [@jorgensen2022, p. 6]. É mais um motivo para não pedir esse valor quando se pretende cobrar.

## A proposta vencedora tende a ser a estimativa mais errada
Até aqui, uma pessoa estimou e outra decidiu. Muitas vezes, porém, a data e o preço vêm de uma concorrência. Nela, um erro aparece mesmo que todo mundo seja competente e honesto.

Imagine um trabalho que custa 100. Cada empresa erra um pouco, para cima ou para baixo, e na média acerta. O cliente escolhe a menor proposta. A tabela é uma simulação desta aula, com erro típico de 25% e 200 mil concorrências sorteadas em cada linha.

| Empresas na disputa | Menor proposta, em média | Vezes em que ela fica abaixo do custo real |
|---|---|---|
| 1 | 100 | 55% |
| 3 | 80 | 91% |
| 5 | 74 | 98% |
| 10 | 67 | mais de 99% |

Ninguém mentiu. A escolha pelo menor valor separa, com eficiência, quem mais errou para baixo. O nome é **maldição do vencedor**. Jørgensen lista as condições que a favorecem em software: muitos concorrentes, muita incerteza, preço fixo e foco no preço [@jorgensen2006, p. 17].

::: demonstracao Por que o mínimo desce mesmo sem viés
Sejam $X_1, \dots, X_n$ propostas independentes, com a mesma distribuição e média $\mu$. O mínimo $M$ satisfaz $M \le X_1$ sempre, e portanto sua média é no máximo $\mu$. Se as propostas variam de verdade e $n \ge 2$, há chance positiva de $X_2 < X_1$, e nesses casos $M < X_1$. A média de $M$ fica então estritamente abaixo de $\mu$. Acrescentar uma proposta só pode manter ou reduzir o mínimo, e a queda cresce com $n$.
:::

O mesmo estudo traz um experimento com trinta empresas. Umas orçaram primeiro a versão completa e depois a reduzida. Outras fizeram o caminho contrário. Quem começou pela completa pediu, em média, menos pelas duas versões [@jorgensen2006, p. 9]. As diferenças de média são imprecisas, porque as propostas variaram demais, de 2 mil a 37 mil dólares para o mesmo pedido [@jorgensen2006, p. 11]. O autor desaconselha usar a ordem para arrancar preço: a economia volta como atalho, rigidez e retrabalho [@jorgensen2006, p. 18-19].

Isso vale para concorrências sem contrato. Quando uma diretora pergunta a três equipes "quem consegue mais rápido?" e entrega o projeto à resposta mais curta, montou um leilão de prazo. A defesa é cobrar a **base** de cada número antes de comparar os números, e desconfiar da proposta que se afasta das outras sem explicar por quê.

## A Noruega escreve dois números e dá um dono a cada um
A separação funciona em escala grande? Existe um caso de mais de vinte anos. Desde 2000, os maiores projetos públicos noruegueses passam por um controle externo antes da decisão do Parlamento [@volden2026, p. 2]. A circular em vigor, traduzida pelo próprio governo, pede uma análise de risco e tira dela dois valores [@noruega2025, p. 14]:

- o **alvo**, em geral no ponto em que há 50% de chance de caber (P50). É o custo pelo qual se espera que a agência entregue;
- o **teto**, em geral no ponto em que há 85% de chance (P85), descontados os cortes que já ficaram listados. É o valor que o Parlamento aprova.

```svg alt="Uma barra dividida em duas partes: até P50 é o alvo da agência; de P50 a P85 é a reserva; P85 é o teto aprovado pelo Parlamento" legenda="Leia da esquerda para a direita. Um mesmo cálculo gera dois números, e cada número tem um dono diferente."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><rect x="20" y="96" width="230" height="44" fill="#12302a" stroke="#34d399" stroke-width="2.5"/><rect x="250" y="96" width="110" height="44" fill="#332c12" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 4"/><text x="135" y="124" font-size="15" fill="#e6edf3" text-anchor="middle">trabalho previsto</text><text x="305" y="124" font-size="15" fill="#facc15" text-anchor="middle">reserva</text><path d="M250 72V150M360 72V150" stroke="#e6edf3" stroke-width="2.5"/><text x="250" y="40" font-size="18" fill="#34d399" text-anchor="middle" font-weight="700">P50</text><text x="250" y="62" font-size="15" fill="#e6edf3" text-anchor="middle">alvo</text><text x="350" y="40" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">P85</text><text x="350" y="62" font-size="15" fill="#e6edf3" text-anchor="middle">teto</text><text x="135" y="172" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">agência executora</text><text x="135" y="192" font-size="15" fill="#a9b7c6" text-anchor="middle">trabalha para este</text><text x="310" y="172" font-size="15" fill="#facc15" text-anchor="middle" font-weight="700">Parlamento</text><text x="310" y="192" font-size="15" fill="#a9b7c6" text-anchor="middle">aprova este teto</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M24 146H356"/></circle><text x="200" y="224" font-size="15" fill="#e6edf3" text-anchor="middle">Está escrito quem pode liberar a reserva.</text></svg>
```

A diferença entre os dois tem nome, provisão para incerteza, e a proposta precisa dizer quem pode autorizar o uso dela [@noruega2025, p. 16]. A folga existe, está à vista e não se confunde com o alvo de trabalho. Compare com a nossa escola. A estimativa é a curva inteira. O alvo é a meta de trabalho. O teto é o compromisso com a sociedade. São três coisas, uma só incerteza e donos conhecidos.

Os resultados publicados são bons. Em uma amostra de 96 projetos concluídos, o custo final ficou em média 4% abaixo do orçamento, e 73% terminaram dentro dele [@volden2026, p. 3]. Outro estudo, com 111 projetos, encontrou média de 5% abaixo. Também encontrou o que as apresentações omitem: no **prazo**, o desempenho é pior, com término em média dez meses depois do planejado, e só cerca de um terço dos projetos cumpriu as duas metas [@welde2024].

::: debate O esquema funciona ou mudou o ponto de partida?
**A favor.** Terminar dentro do orçamento em três de cada quatro casos é raro na literatura sobre obras públicas.

**Contra.** Os mesmos autores informam que os custos subiam em média 40% entre a primeira avaliação e a segunda, antes da decisão final [@volden2026, p. 3]. Parte do otimismo pode ter ido morar na fase em que ninguém estava medindo.

**O que se fez.** Em 2019, o governo passou a exigir um alvo de custo já na entrada do pré-projeto e um registro de cada mudança. O primeiro estudo depois disso encontrou variação média perto de zero nessa fase [@volden2026, p. 3].

**Como ler.** Quem conta a história são pesquisadores de um programa financiado pelo ministério que criou o esquema. Isso lhes dá acesso a dados raros e um motivo para querer que dê certo. O país também é rico, pequeno e transparente. A ideia de dois números viaja bem; o resultado, não se sabe.
:::

## O que responder quando a data vem de cima
A teoria é bonita até a pessoa que decide o seu salário dizer "preciso de um sim". A saída não é coragem abstrata. É ter frases prontas, que respondem à necessidade sem falsificar a previsão. As frases abaixo são proposta da aula.

| Quem manda diz | Resposta que entrega a distância | Resposta que a esconde |
|---|---|---|
| "Consegue em 12?" | "Em 12 cabem formulário e vagas. Tudo, só em 3 de cada 10 vezes." | "Vamos tentar." |
| "O outro time disse que faz em 10." | "Ótimo, pode ser um caminho. Que base eles usaram, e os testes estão incluídos?" | "Então fazemos em 9." |
| "Não me traga problemas." | "Trago duas opções, com o preço de cada uma. Preciso que você escolha." | Silêncio |
| "A data já foi anunciada." | "Então a data está dada. Vamos decidir hoje o que entra nela." | "Damos um jeito." |
| "Por que tanto?" | "Estas dez entregas levaram isto. Qual delas você acha diferente da nossa?" | "Posso cortar um pouco." |

As respostas da coluna do meio têm a mesma estrutura: aceitam a meta como legítima, mostram a base e devolvem uma escolha. Nenhuma delas diz "não". Repare na última linha. Cortar "um pouco" sem mudar nada no trabalho ensina a quem pede que sempre havia gordura. Na próxima vez, o corte pedido será maior.

O poder não é igual dos dois lados. Quem está em contrato temporário, em experiência ou em minoria na sala corre mais risco ao falar. Por isso a responsabilidade maior é de quem manda: pedir a base antes de pedir o sim, agradecer em público o primeiro número incômodo e não punir quem o trouxe.

## Dizer a incerteza é dever profissional
Existe um código de ética para a engenharia de software, escrito em conjunto por duas grandes associações da área, a IEEE Computer Society e a ACM. Ele inclui a estimativa entre os deveres. Pede números realistas de custo, prazo, pessoal e qualidade **e** uma avaliação da incerteza deles [@codigoetica, item 3.09]. O dever se repete para quem gerencia [@codigoetica, item 5.05].

A redação ajuda em uma discussão comum. Alguém diz: "passei o número que me pediram; o resto é problema da gestão". Pelo código, informar 12 sem dizer que 12 bastou em 3 de 10 casos deixa metade do dever por cumprir. E a gestora que recebe a faixa e publica só a ponta de baixo falha no mesmo item. Um código profissional não tem a força de uma lei. Ele serve para outra coisa: transforma "sou pessimista" em "estou fazendo o que se espera de alguém da minha profissão".

## A ata que evita a briga de março
Junte tudo em uma folha. O modelo abaixo está preenchido com o caso fictício da Jatobá. Cada campo existe por causa de uma falha descrita nesta aula.

| Campo | Preenchido | Para que serve |
|---|---|---|
| Escopo estimado | Formulário, vagas, pagamento e testes | Sem ele, ninguém sabe o que o número mede |
| Estimativa | 11 a 18 semanas; 17 bastaram em 8 de 10 | A faixa e o resumo usado, sempre juntos |
| Base | Dez entregas de 2023 a 2026, lista em anexo | Outra pessoa consegue refazer |
| Conhecia a meta ao estimar? | Sim, foi dita antes | Marca o risco de ancoragem |
| Meta | 12 semanas | O desejo, com o nome certo |
| Motivo e dona da meta | Abertura das matrículas; Cláudia | Sem motivo, não há o que negociar |
| Distância | 5 semanas em relação a 17 | A linha que o slide apagava |
| Custo de atrasar e de esperar | Atraso: famílias perdem o dia. Espera: secretaria em dobro | Justifica o ponto escolhido |
| Compromisso | Formulário e vagas em 12; matrícula completa em 17 | O quê e quando |
| Quem promete, a quem | Nair, pela equipe; a Cláudia | Os dois atos, com nomes |
| Condições | Uma pessoa a menos ou mudança de regra reabre o acordo | O que torna justo rever |
| Próxima revisão | Na semana 4, com a faixa refeita | Evita descobrir tarde |

O quarto campo é o menos usual e o mais instrutivo. Ele não acusa ninguém. Registra uma condição do experimento, como um laboratório anotaria a temperatura.

::: limite A ata não substitui a relação
Uma folha perfeita, em um lugar onde dizer 17 custa a carreira, vai conter 12 em todos os campos. O registro ajuda quando as pessoas podem falar. [aula:segpsico] estuda essa condição.
:::

# quebre
## O plano que coube no orçamento e pagou errado
A planilha da primeira passada encolheu cada tarefa até a soma dar 12. Parece caricatura. O governo do Canadá fez algo parecido com o sistema que paga os seus servidores, o Phoenix, e o caso foi examinado pelo auditor-geral e por uma comissão da Câmara dos Comuns.

Os números vêm do relatório da comissão, que se apoia na auditoria [@pacp2018]:

1. Em 2009, foi aprovado um orçamento de 155 milhões de dólares canadenses para construir e implantar o sistema.
2. Em 2012, a IBM informou que custaria 274 milhões.
3. Diante da diferença, a direção do projeto decidiu reduzir as funções do sistema.
4. O departamento tinha listado 984 funções necessárias. A auditoria examinou 111. Dessas, 30 não estavam lá quando o sistema entrou em uso.
5. Das 81 restantes, 20% não tinham passado no teste antes da entrada, e não foram testadas de novo.
6. O piloto foi cancelado por causa de defeitos graves. A escolha registrada foi seguir sem piloto, e não adiar.
7. Em junho de 2017 havia 494.500 pedidos de pagamento pendentes e 520 milhões de dólares em erros, para mais e para menos.

Uma comissão do Senado calculou cerca de 2,2 bilhões em gastos não planejados, no lugar de uma economia anual de 70 milhões [@pacp2018].

Ponha os fatos na folha de três linhas. A meta, 155, tinha dono e motivo. A estimativa de quem ia construir, 274, chegou e foi ouvida. A distância, 119 milhões, existia no papel. Ela era a informação mais valiosa do projeto. Foi tratada como um defeito a corrigir, e não como uma pergunta a fazer. Cortar escopo, por si, é uma resposta legítima: a Jatobá fez isso. A diferença está em quem soube. A escola escreveu o que ficaria de fora e contou às famílias.

::: limite O que o caso não prova
Relatórios de auditoria são escritos depois do desastre e procuram causas. Nada garante que gastar 274 teria evitado o problema. O próprio relatório aponta outras falhas, como a de governança e a dispensa de quem sabia pagar as pessoas. O caso mostra um mecanismo. Não mede com que frequência ele termina assim.
:::

## Quem muda o número de propósito, e para que lado
Quando uma estimativa sai errada, a explicação habitual é otimismo. Ana Magazinius, Sofia Börjesson e Robert Feldt perguntaram outra coisa: e quando a mudança é intencional? Entrevistaram 15 pessoas em seis grandes empresas na Suécia, a maioria gerentes. Treze relataram algum tipo de distorção [@magazinius2012, p. 18].

| Direção | Motivo relatado | Quantas pessoas |
|---|---|---|
| Para cima | Esconder outras atividades dentro do número | 6 |
| Para cima | Não correr o risco de estourar | 4 |
| Para cima | Garantir vagas na equipe | 4 |
| Para baixo | Pressão da gestão | 7 |
| Para baixo | Vender a ideia do projeto | 6 |
| Para os dois lados | Negociação | 6 |
| Para os dois lados | Copiar o orçamento como se fosse estimativa | 3 |

Os dados são da tabela 6 do estudo [@magazinius2012, p. 17]. Uma pessoa contou que gerentes experientes perguntavam qual era o orçamento e o devolviam como estimativa [@magazinius2012, p. 22-23]. É a planilha da Jatobá, sem a planilha. Outras duas diziam ser óbvio que um número único não é promessa. Perguntadas depois sobre o que acontecia na prática, admitiram que as primeiras estimativas eram, sim, vistas como promessas [@magazinius2012, p. 22].

Em um segundo estudo, 48 profissionais de oito empresas disseram com que frequência viam cada comportamento, de 1, nunca, a 5, sempre. O mais comum de todos foi esperar que a primeira estimativa coincidisse com o resultado final, com média 3,7 [@magazinius2011, p. 4]. O detalhe incômodo vem na comparação: nas empresas que se diziam **ágeis**, esse item teve média 4,0; nas de planejamento tradicional, 3,2 [@magazinius2011, p. 4]. Trocar o método não trocou a expectativa.

::: limite Quanto pesam esses dois estudos
O primeiro é exploratório e tem 15 vozes de um país. No segundo, 29 das 48 respostas vieram de uma única empresa, em que só 17% dos convidados responderam [@magazinius2011, p. 3]. As médias falam do que as pessoas **percebem**. Os estudos servem para saber que o fenômeno existe e que formas ele assume. Não servem para dizer qual porcentagem das estimativas é distorcida.
:::

Repare que inflar e encolher se alimentam. Quem sabe que vai sofrer corte acrescenta antes. Quem sabe que há acréscimo corta mais. Cada lado age com sensatez diante do outro, e o número final não informa nada a ninguém. É o modelo da parte anterior funcionando com gente de verdade. A tese de doutorado de Magazinius soma um efeito tardio: se o número registrado já nasceu torto, a comparação feita no fim do projeto ensina a lição errada para o próximo [@magazinius2012t].

## Erro ou mentira? Um debate que ainda não terminou
Bent Flyvbjerg, Mette Skamris Holm e Søren Buhl reuniram 258 obras de transporte, espalhadas por 20 países [@flyvbjerg2002, p. 22]. O custo foi subestimado em 86% delas, e a obra média custou 28% a mais [@flyvbjerg2002, p. 8]. O argumento decisivo é sobre o formato do erro. Se fosse falta de técnica, haveria enganos para os dois lados e melhora com o tempo. Não houve nem uma coisa nem outra em 70 anos. Os autores concluem que a melhor explicação é a distorção estratégica, isto é, mentira [@flyvbjerg2002, p. 14-22]. Também avisam que não oferecem prova final, porque isso exigiria ouvir as pessoas envolvidas [@flyvbjerg2002, p. 4].

Peter Love e Dominic Ahiaga-Dagbui contestam o método, a análise e a conclusão. Para eles, "erro ou mentira" é uma escolha falsa, que não corresponde ao modo como grandes obras são contratadas [@love2018]. O tom é duro dos dois lados.

O Brasil tem dados para essa conversa. Alan de Oliveira Lopes analisou 429 contratos de construção e restauração de rodovias do DNIT, assinados entre 1993 e 2017. Atrasaram 78,79%. O atraso mediano foi de 1,02 vez o prazo previsto: metade dos contratos levou o dobro do tempo, ou mais [@lopes2023, p. 101]. A tese parte de uma suspeita que já conhecemos, a de que especialistas envolvidos podem ter interesses opostos, e por isso constrói a previsão com dados objetivos da licitação [@lopes2023, p. vii].

Onde cada posição tem razão? O padrão de Flyvbjerg é sólido: os erros têm lado. A palavra "mentira" depende da intenção, e intenção não aparece em uma planilha de custos. Para quem coordena um projeto, a decisão prática não precisa esperar o veredito. As duas explicações pedem o mesmo remédio: comparar com casos passados, separar quem estima de quem ganha com a aprovação e deixar a distância à vista. [aula:atraso] trata do otimismo.

## A cauda longa estraga promessas que pareciam prudentes
Uma defesa comum contra o erro é somar 20% e prometer. Ela funciona se os erros tiverem um tamanho típico. Em tecnologia, há indícios de que não têm.

Flyvbjerg, Alexander Budzier e outros autores reuniram 5.392 projetos de tecnologia concluídos entre 2002 e 2014. Tinham custo estimado e realizado para 4.677 deles [@flyvbjerg2022, p. 615]. O que encontraram foi uma **lei de potência**: muitos projetos com estouro pequeno e alguns poucos com estouro enorme, bem mais do que uma curva em forma de sino prevê [@flyvbjerg2022]. A explicação proposta é a dependência entre componentes, em que um problema puxa outro. Os autores admitem que esse mecanismo foi simulado, e não testado em campo [@flyvbjerg2022, p. 633].

Para quem promete, a consequência é direta. Com cauda longa, a média do passado é pouco confiável, porque um único caso extremo a desloca. Uma folga percentual protege contra o atraso comum e não protege contra o raro. O que protege contra o raro é outra coisa: poder parar, entregar uma parte, ter um caminho manual. Foi o que salvou a promessa da Jatobá. A secretaria podia continuar recebendo o pagamento. Todo compromisso sério deveria responder à pergunta "e se for o caso extremo?" com um plano, e não com um número maior.

## A meta empurra, e também tapa os olhos
Seria confortável concluir que metas atrapalham. A pesquisa não deixa. Metas específicas e difíceis elevam o desempenho, e isso foi repetido em centenas de experimentos, como reconhecem até as pessoas que mais as criticam [@ordonez2009, p. 3].

Lisa Ordóñez, Maurice Schweitzer, Adam Galinsky e Max Bazerman listam os efeitos colaterais: foco estreito, mais risco, mais trapaça, menos aprendizado e menos cooperação [@ordonez2009, p. 2]. A comparação que fazem é com um remédio que exige receita e acompanhamento. Edwin Locke e Gary Latham, autores da teoria, responderam em defesa das metas. Segundo a réplica do grupo, eles acusam a crítica de se apoiar quase só em poucas anedotas [@ordonez2009b]. Lemos apenas o resumo dessa réplica, e não o texto de Locke e Latham.

E o prazo apertado, em software? A revisão de Miikka Kuutila e colegas reuniu 102 trabalhos. O efeito predominante da pressão de tempo é aumentar a eficiência e **reduzir a qualidade** [@kuutila2020, p. 49]. Pressão pequena ou moderada pode ajudar. Pressão muito alta não traz ganho a mais [@kuutila2020, p. 50]. A causa mais citada dela é, justamente, a estimativa errada [@kuutila2020, p. 1]. Um estudo recente com oito projetos de código aberto encontrou resultado misto: em alguns, a dívida técnica cresceu com a chegada da data; em outros, ficou igual [@edbert2025].

Juntando, a meta de 12 semanas da Jatobá pode ter feito bem. Ela concentrou o time no formulário e nas vagas. O dano começa quando ela é escrita no lugar da estimativa, porque aí o esforço extra e o corte de testes passam a ser invisíveis. Grimstad e colegas contam o próprio caso: um projeto que "entregou no prazo" depois de cortar os testes. Em qualquer levantamento, apareceria como estimativa certeira [@grimstad2006, p. 1-2].

## A tradição que começa pela meta de propósito
Há uma objeção séria a esta aula. A indústria conhece um método que faz o contrário do que se recomenda aqui: parte do desejo e obriga o projeto a caber nele. É o **custo-meta**, ou custo-alvo. O ponto de partida é o preço que o mercado aceitaria. Dele se tira o lucro desejado. O que sobra é o custo permitido. Joilson Magalhães, que estudou em tese na Universidade Federal de Santa Catarina os fornecedores instalados na fábrica da Ford em Camaçari, resume a inversão a partir de Cooper e Slagmulder: o custo passa a ser um dado de entrada do desenho do produto, e não o resultado dele [@magalhaes2007, p. 53].

Isso não é a planilha da Jatobá com sotaque de fábrica? A diferença está no que muda. No custo-meta, muda o **produto**: outra peça, outro material, outra função. A disciplina recai sobre o desenho, no início, quando ainda dá para mexer nele. Na planilha, mudaram os números, e o formulário, as vagas e os testes continuaram idênticos.

Daí sai um teste rápido para qualquer plano que "agora cabe": aponte o que ficou diferente no trabalho. Se alguém consegue mostrar, a meta fez o seu serviço. Se só a planilha mudou, ela foi escrita por cima da estimativa. O exercício da primeira passada, que escolheu as partes que cabem em 12 semanas, é um pequeno custo-meta de prazo. A comparação é desta aula. A tese trata de automóveis, em que o produto se repete aos milhares e o custo é bem conhecido. Um software feito pela primeira vez não tem essa vantagem, e a estimativa continua necessária para saber se o desenho novo cabe mesmo.

## O número muda na hora de falar
A medicina oferece o experimento que a engenharia não fez. Elizabeth Lamont e Nicholas Christakis pediram a médicas e médicos de Chicago duas respostas sobre pacientes com câncer que entravam em cuidados paliativos. A primeira: quanto tempo você acha que esta pessoa vai viver? A segunda: o que você diria, se ela insistisse em saber? [@lamont2001].

```svg alt="Três barras: sobrevida real 26 dias, prognóstico formulado 75 dias, prognóstico que seria comunicado 90 dias" legenda="Há dois degraus. O primeiro, de 26 para 75, é erro de previsão. O segundo, de 75 para 90, nasce na hora de falar."
<svg viewBox="0 0 400 226" font-family="system-ui"><rect width="400" height="226" fill="#0f1419"/><text x="20" y="32" font-size="15" fill="#e6edf3" text-anchor="start">o que aconteceu</text><rect x="20" y="40" width="83" height="26" rx="5" fill="#94a3b8"/><text x="111" y="59" font-size="16" fill="#94a3b8" text-anchor="start" font-weight="700">26 dias</text><text x="20" y="94" font-size="15" fill="#e6edf3" text-anchor="start">o que a pessoa médica previu</text><rect x="20" y="102" width="240" height="26" rx="5" fill="#facc15"/><text x="268" y="121" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">75 dias</text><text x="20" y="156" font-size="15" fill="#e6edf3" text-anchor="start">o que diria a quem perguntasse</text><rect x="20" y="164" width="288" height="26" rx="5" fill="#fb8b8b"/><text x="316" y="183" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">90 dias</text><text x="200" y="214" font-size="15" fill="#a9b7c6" text-anchor="middle">medianas de sobrevida</text></svg>
```

A mediana prevista foi de 75 dias. A que seria dita, 90. A real, 26 [@lamont2001, p. 1100]. Em 37% dos casos, a pessoa diria exatamente o que pensava. Em 40%, diria outro número, e em sete de cada dez dessas vezes seria um número mais otimista. Em 23%, não daria número nenhum [@lamont2001].

O segundo degrau não tem nada a ver com falta de técnica. Quem falava sabia o que pensava, e trocou o número por cuidado, por medo ou por hábito. Quem recebeu ficou duas vezes longe da realidade, sem saber. Um projeto de software não se compara a uma vida, e o motivo da gentileza é outro. O mecanismo ajuda a olhar para as nossas reuniões: pergunte sempre "este é o número em que você acredita ou o que dá para dizer aqui?". Se a resposta for a segunda, a conversa importante ainda não aconteceu.

## Três frases que parecem uma: "está previsto", "fica pronto", "vamos tentar"
A ata da Jatobá separa previsão, desejo e promessa. No corredor ninguém carrega a ata. O que circula é uma frase, e uma palavra trocada desfaz a folha inteira.

Duas semanas depois do acordo, Cláudia fala com as famílias no portão: "a matrícula completa fica pronta em 17 semanas". A frase perdeu a linha das condições. E apareceu uma nova: o pagamento passa pela conferência do financeiro, com Ivo, que ainda não marcou o dia. Até ele responder, a semana 17 voltou a ser uma previsão. E Davi, animado, tinha dito no café: "vamos tentar colocar tudo já na semana 12".

| Frase | O que ela afirma | O que precisa vir junto |
|---|---|---|
| "Está previsto para a semana 17" | Uma previsão | A dependência: "depois da conferência do financeiro" |
| "Fica pronto na semana 17" | Uma promessa | Quem prometeu e em que condições |
| "Vamos tentar na semana 12" | Um esforço | A chance, e o que **não** depende disso |
| "Em breve" | Nada | O dia em que haverá uma data |

Na prática da autora, a data que espera o sim de outra equipe sai com a dependência **na mesma frase**. Em duas frases, a segunda se perde.

### O que o ouvinte faz com "pode"
Karl Halvor Teigen e Petra Filkuková mostraram às pessoas a variação de um produto e pediram frases com *will* ("vai") ou *can* ("pode"). Se a bateria de um computador dura de 1,5 a 3,5 horas, as pessoas escreviam que ela **vai** durar 1,5 ou 2,5 horas e **pode** durar 3,5. "Pode" foi para o valor mais alto. Em outro experimento, quem lia frases com "pode" entendia que o resultado era provável [@teigen2011].

Junte as duas metades. Quem fala escolhe "pode" para o melhor caso, que é raro. Quem ouve entende algo com boa chance. Lemos o resumo, e o estudo trata de frases em inglês sobre produtos. Que o mesmo aconteça com "dá para tentar na 12", em português, é inferência da aula. O caso da primeira passada mostra o mesmo tropeço: Davi disse "vamos tentar", e Cláudia ouviu um sim.

### Onde pôr uma tentativa
Tentar é legítimo. O erro é apoiar outras datas na tentativa. A lista de dez entregas ajuda: em 12 semanas, tudo ficou pronto em 3 de 10. Se a secretaria dispensar o reforço de atendimento na semana 12 contando com isso, o plano dela falha em 7 de cada 10 vezes.

A autora põe a tentativa no plano com o nome certo e com uma regra: **ela não entra na conta de nenhuma outra data**. Se acontecer, ótimo. Se não, nada quebra.

Olhe quem perde com essa honestidade. Cláudia queria dar uma boa notícia às famílias, que esperam desde o ano passado. Davi queria mostrar ambição, e ouvir "não conte com isso" esfria a equipe. Ivo descobre que o nome dele está em uma folha que ele não viu. Nair tem duas saídas razoáveis.

| Caminho | Ganha | Perde |
|---|---|---|
| Não falar da tentativa a ninguém | Nenhuma expectativa falsa | Se der certo, ninguém se preparou; a equipe sente que esconde |
| Contar com o nome certo, e dizer o que não muda | Confiança, e o ânimo de Davi fica no lugar | Alguém vai ouvir "semana 12" assim mesmo, e será preciso corrigir |

Ela escolhe a segunda e liga antes para Ivo: "seu dia de conferência decide a semana 17. Que data posso escrever?". Depois combina a frase com Cláudia: "O formulário e as vagas saem na semana 12. O pagamento está previsto para a 17, depois da conferência do financeiro. Vamos tentar antes, e a secretaria continua atendendo até lá".

Cláudia corrige no portão, uma semana depois. É desconfortável por um minuto. Uma correção na semana 3 custa uma frase. Na semana 17, custaria uma fila.

::: exercicio Conserte as frases
Reescreva para que a frase diga o que se sabe. (a) "O sistema novo entra em maio." Falta a aprovação da segurança, sem data. (b) "Acho que dá para adiantar a mudança." A chance é de 2 em 10, e o caminhão já está marcado para depois. (c) "Em breve teremos novidades."
:::
::: solucao
(a) "O sistema novo está previsto para maio, se a segurança aprovar até o fim de abril. Pergunto hoje a data a eles." (b) "Vamos tentar adiantar. A chance é pequena, 2 em 10, e o caminhão continua marcado para o dia combinado." (c) "Ainda não há data. Na segunda, dia 8, digo quando haverá."

**Correção, de 0 a 5.** Em (a), dependência e data na mesma frase (1), e alguém vai perguntar à segurança (1). Em (b), a chance aparece (1) e nada passa a depender da tentativa (1). Em (c), há um dia para a data (1).
:::

**Um degrau acima.** Quem é principal ouve a reunião pelos verbos e conserta na hora, sem constranger: "previsto ou prometido?". Uma diretora sabe que a frase dela muda de verbo ao descer e ao subir. Quando ela repete "previsto", todos ouvem "vai". Por isso escreve a condição mesmo quando parece fraqueza. E protege quem usou o verbo certo: se a equipe que disse "vamos tentar" for cobrada como se tivesse prometido, ninguém mais contará o que gostaria de tentar.

## A palavra errada chega ao Parlamento
Em 2003, um levantamento norueguês encontrou, nos projetos do governo, distância maior entre o esforço mais provável e o real. O maior jornal matutino do país publicou na capa que havia estouros anuais de 6 bilhões de coroas. O assunto foi ao Parlamento. O estudo não falava de orçamento estourado. Media a distância até o valor **mais provável**, que costuma ficar abaixo do orçado [@grimstad2006, p. 1]. O levantamento virou parte da tese de Moløkken-Østvold: nos projetos públicos, o excesso médio foi de 67%, contra 21% nos privados [@molokken2004, p. II].

A diferença existe e pede explicação. A manchete, porém, trocou uma estimativa por um compromisso, e o debate público girou em torno de acreditar ou não no número, em vez de discutir como contratar melhor. Quando ler que "projetos estouram X%", pergunte: em relação a qual dos sete números?

## Quando separar as três atrapalha
- **Trabalho pequeno e reversível.** Para uma tarefa de meio dia, três linhas custam mais do que o erro que evitam.
- **Exploração.** Se ninguém sabe se o caminho existe, uma faixa de prazo tem precisão falsa. Prometa uma data para **decidir**, e não para entregar.
- **Data de lei.** A meta não se negocia. Escreva a estimativa assim mesmo, porque ela diz quanto escopo precisa sair.
- **Teatro.** Se a decisão já foi tomada, pedir a estimativa só empresta aparência de método. Quem estima tem o direito de perguntar: "o que mudaria se o número fosse outro?".

Há ainda quem perca com a clareza. Um gerente que sobrevivia de ambiguidade fica exposto. Uma equipe que escondia manutenção dentro das estimativas deixa de ter onde pôr esse trabalho. Se a organização não abrir uma linha honesta para manutenção, a folha de três linhas vai tirar da equipe a única defesa que ela tinha. Quem introduz a prática deve abrir essa linha antes.

# agora
## Exercícios, da frase ao contrato
::: exercicio 1. Que ato é este?
Classifique cada frase como estimativa, meta, compromisso ou "não dá para saber", e reescreva as que deixam dúvida: (a) "O posto de saúde precisa abrir antes do inverno." (b) "Obras assim levaram de 5 a 15 meses." (c) "Fica pronto em agosto." (d) "Pode avisar os pacientes: a sala 2 atende a partir de 3 de agosto." (e) "Vou fazer o possível para agosto." (f) "O orçamento prevê agosto."
:::

::: solucao
(a) Meta, com motivo e sem dona declarada. (b) Estimativa, com base em histórico. (c) Não dá para saber: pode ser previsão, desejo ou promessa. Reescreva com verbo: "prevejo agosto, com metade das obras parecidas terminando até lá" ou "eu me comprometo com agosto". (d) Compromisso. Autoriza outra pessoa a agir com base na data. (e) Não dá para saber, e é a frase mais perigosa da lista. Quem fala quer dizer "sem garantia", e quem ouve guarda "agosto". (f) Não dá para saber: "prevê" sugere estimativa, e orçamento é decisão. Pergunte se o valor já inclui folga.

O critério que resolve os casos duvidosos: alguém pode reorganizar a vida com base nesta frase, e quem falou sabe disso? Se sim, trate como promessa e confirme.
:::

::: exercicio 2. A chance da próxima
O posto tem nove obras parecidas: 5, 6, 6, 7, 8, 9, 9, 11 e 15 meses. (a) Em quantas a obra coube em 9 meses? (b) Que chance você daria à próxima, sob permutabilidade? (c) Alguém propõe prometer 15 meses "para ter certeza". Comente.
:::

::: solucao
(a) Sete: 5, 6, 6, 7, 8, 9 e 9. No passado, 78%. (b) Pelo teorema, $7/(9+1) = 70\%$; o empate em 9 pode aumentar um pouco a chance de caber em até 9. (c) A maior das nove dá $9/10 = 90\%$, e não certeza. A próxima pode ser a pior de todas. Além disso, 15 meses têm um custo: seis meses de sala fechada em relação à promessa de 9. A certeza não está à venda. O que se compra é menos risco, a um preço.
:::

::: exercicio 3. A promessa mais barata
No mesmo posto, cada mês de atraso custa 6 (pacientes deslocados para outra cidade) e cada mês prometido a mais custa 2 (contrato da sala alugada). Use os nove casos como distribuição. (a) Que data minimiza o custo médio? (b) E se os dois custos forem iguais a 3? (c) Quem deveria fornecer cada número da conta?
:::

::: solucao
(a) O quantil é $6/(2+6) = 0{,}75$. A menor data com pelo menos 75% dos casos é 9, com $7/9 \approx 78\%$. O custo médio é 8,22. Para comparar: 8 meses custam 9,78 e 11 meses custam 8,67. (b) O quantil passa a 0,5, e a resposta é 8 meses, com custo 6,67. (c) As durações vêm de quem conhece as obras. O custo de atrasar vem de quem atende os pacientes, com participação deles. O custo de esperar vem de quem paga o aluguel. Se uma só pessoa preencheu as três colunas, desconfie.

A diferença entre 9 e 11 meses é pequena, 0,45. A conta não é precisa a ponto de decidir entre as duas. Ela afasta com clareza os extremos: 5 meses custariam 20,67, e 15 custariam 13,11.
:::

::: exercicio 4. A régua que ensina a errar
Uma empresa premia equipes pela média de (real − estimado) ÷ real, e quanto mais perto de zero, melhor. Um item pode levar 2 ou 6 dias, com a mesma chance. (a) Que estimativa dá média zero? (b) Qual é a média verdadeira? (c) O que acontece com o planejamento se todas as equipes aprenderem a jogar?
:::

::: solucao
(a) A média da medida é $1 - e \cdot \tfrac{1}{2}\left(\tfrac{1}{2} + \tfrac{1}{6}\right) = 1 - e/3$. Ela zera com $e = 3$. (b) A média é 4. (c) Todas passam a informar 3 no lugar de 4. A soma de cem itens promete 300 dias e consome perto de 400. O relatório de acerto fica perfeito e o portfólio atrasa um terço. A correção é dividir pelo estimado: a média de $(real - e)/e$ é $(4 - e)/e$, que zera em 4.
:::

::: exercicio 5. O valor de não informar
No modelo de conversa da parte anterior, o desalinhamento é $d = 0{,}15$. (a) Onde fica a fronteira? (b) Que fração dos casos é chamada de "grande"? (c) Cite duas mudanças em uma organização que reduziriam $d$ e uma que aumentaria.
:::

::: solucao
(a) $x = 0{,}5 - 2 \times 0{,}15 = 0{,}2$. (b) 80%. (c) Reduzem: garantir que a folga devolvida não seja cortada do próximo orçamento; avaliar a pessoa pela qualidade da base usada, e não pela distância até a meta. Aumenta: anunciar que o primeiro número informado será o teto. Outras respostas valem se explicarem por que mudam o que a pessoa **ganha** com a resposta. "Fazer um treinamento de estimativas" não muda $d$.
:::

## Um caso de qualificação: o aplicativo da vacina
::: exercicio 6. Três números, uma coletiva
A Secretaria de Saúde de Três Barras, cidade fictícia, quer um aplicativo de agendamento de vacinas. Os números são inventados. A coletiva de imprensa é amanhã. Você coordena o projeto e tem os seguintes fatos:

- **Prefeito:** "Vou anunciar que fica pronto em 10 semanas, antes da campanha de inverno." A campanha começa na semana 11, por decisão do ministério.
- **Fornecedora:** proposta assinada em 10 semanas. Na conversa, a gerente disse que "é apertado, mas a gente dá um jeito".
- **Equipe da secretaria:** estimou 14 semanas. Depois de ouvir a data do prefeito, mandou uma versão "revista" de 11, sem explicar o que mudou.
- **Histórico:** em 12 projetos da mesma fornecedora, a razão entre o prazo real e o prometido foi 0,9; 1,0; 1,0; 1,1; 1,1; 1,2; 1,3; 1,3; 1,5; 1,6; 1,8 e 2,4.
- **Agentes de saúde:** o aplicativo substitui a fila por senha de papel. 30% das pessoas idosas do bairro rural não têm celular.
- **Procuradoria:** o contrato tem multa por atraso, e ninguém discutiu o escopo dos testes.

Escreva, em até duas páginas: (1) o que é cada número; (2) uma estimativa, com o que ela vale; (3) o que o prefeito pode anunciar amanhã; (4) o acordo que você propõe à fornecedora; (5) o que faria você mudar de posição.
:::

::: solucao Uma resposta defensável, comentada
**(1) Cada número.** As 10 semanas do prefeito são meta, com motivo forte e data externa. As 10 da fornecedora são compromisso no papel e, pela fala da gerente, uma previsão frágil. É uma promessa feita com a meta na mão. As 14 da equipe são a única estimativa feita antes de ouvir a data. As 11 são suspeitas: nada mudou no trabalho, e o número andou na direção do desejo. Pergunte o que mudou. Se a resposta for "nada", volte a 14.

**(2) Estimativa.** Aplique as razões às 10 semanas prometidas: de 9 a 24 semanas, com mediana 12,5. Coube em 10 semanas em 3 dos 12 casos. Coube em 16 semanas em 10 dos 12. Para o próximo, sob permutabilidade, a chance de caber em 10 fica em torno de $3/13$, 23%, e em 16, $10/13$, 77%. As 14 da equipe caem dentro da faixa, o que dá algum apoio às duas fontes. Limites: são 12 casos, não sabemos se os projetos eram parecidos, e a razão pode refletir mudanças pedidas pelos clientes.

**(3) A coletiva.** O prefeito pode anunciar a **campanha** na data certa, porque ela não depende do aplicativo. Pode dizer que o agendamento digital chega em etapas, com a primeira em teste em uma unidade. Não deve anunciar "aplicativo pronto em 10 semanas". Uma informação precisa, dita em público por uma autoridade, faz famílias se organizarem. O agendamento por telefone e a senha de papel continuam, e isso precisa ser dito primeiro, por causa de quem não tem celular.

**(4) O acordo.** Trocar uma promessa única por duas: em 10 semanas, agendamento para uma vacina em uma unidade, com os testes descritos; o restante em 16, com revisão na semana 5. Escrever o que a multa cobre. Uma multa sobre um prazo que a própria fornecedora considera apertado compra corte de testes, e não velocidade. Peça à procuradoria que avalie a mudança. **Preço:** dois modos de agendar por seis semanas e uma notícia menos vistosa.

**(5) O que mudaria.** Se os três projetos que couberam no prazo forem justamente os aplicativos de agendamento, a chance de 10 semanas sobe muito. Se a fornecedora mostrar um produto pronto em uso em outra cidade, o trabalho é outro. Se o ministério adiar a campanha, a meta perde o motivo.

**Outra resposta também se sustenta:** cancelar o aplicativo nesta campanha e usar as 10 semanas para melhorar o telefone. É preferível se a fila atual funciona e se a equipe não consegue manter dois canais. **Não se sustenta** pedir "um esforço extra" sem dizer o que sai, nem publicar 24 semanas para se proteger, sem oferecer nada à campanha.
:::

| Critério de correção | Fraco | Bom | Excelente |
|---|---|---|---|
| Nomear os números | "Todos são estimativas" | Separa os três atos | Aponta que as 11 foram contaminadas e pede a base |
| Usar o histórico | Só a média das razões | Conta quantos couberam | Distingue passado de previsão e diz o limite dos 12 casos |
| Comunicar | Repete a meta ou despeja a faixa | Anuncia etapas | Parte do que a família vai fazer com a frase |
| Pessoas | Não aparecem | Cita quem não tem celular | Muda a decisão por causa delas |
| Reversão | Não diz | "Se houver novos dados" | Diz qual dado mudaria qual parte |

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Em contratos públicos de tecnologia no Brasil, o prazo que consta no edital funciona como estimativa ou como meta?

**Ideia de medida.** Previsões costumam gerar números variados. Desejos preferem números redondos: 6, 12 e 24 meses. Se os prazos se acumulam nesses pontos e os prazos realizados não, há sinal de que o edital registra um desejo.

**Dado.** De 150 a 300 contratos de desenvolvimento de software com prazo inicial e termos aditivos, em portais de transparência. Registre as datas de publicação, assinatura, cada aditivo e encerramento.

**Análise.** Compare a proporção de prazos redondos no edital e na execução, com intervalo. Depois, veja se contratos com prazo redondo têm mais aditivos, controlando valor e órgão. Separe as justificativas de prazo em "há estudo anexado" e "não há", com duas pessoas classificando sem conversar.

**Ameaças à validade.** Prazo redondo pode vir da regra do contrato anual, e não de desejo: compare com serviços contínuos. Contratos encerrados cedo somem da amostra. Aditivo de prazo pode ser mudança legítima de escopo. O estudo mostra associação, e não intenção.

**O que mudaria a conclusão.** Se os editais com estudo anexado tiverem a mesma concentração de números redondos e a mesma taxa de aditivos, o estudo prévio não está fazendo diferença. Isso seria um achado mais incômodo que o original.

# lembrar
## O debate que divide a área
::: debate Vale a pena estimar?
**Quem defende estimar** lembra que sempre há alguém esperando do outro lado. Uma escola não contrata, uma família não marca folga e um hospital não troca de sistema sem alguma ideia de quando. Recusar o número só transfere o risco para quem tem menos informação.

**Quem defende estimar menos** aponta o que esta aula mostrou. O número é contaminado pela meta, distorcido pelo interesse e lido como promessa. Melhor entregar em partes pequenas e deixar a decisão para quando houver algo pronto.

**Onde cada um tem razão.** Se a decisão muda com o número, estime. Se não muda, poupe o trabalho. Entregas pequenas diminuem o tamanho da aposta, e não eliminam a pergunta de quem espera. A posição da aula é que o defeito está menos em estimar do que em apagar a diferença entre prever, querer e prometer.
:::

## Problemas em aberto, e como atacar cada um
::: aberto O que as pessoas entendem quando se pede "uma estimativa"?
Jørgensen conclui que não se sabe interpretar o viés de boa parte dos estudos porque eles não dizem que tipo de número pediram [@jorgensen2022, p. 7-8]. **Pergunta:** diante de "quanto leva?", que quantil as pessoas informam, e isso muda com o cargo? **Método:** pedir a mesma tarefa com quatro redações sorteadas e comparar com o tempo real. **Dado:** tarefas curtas, que terminam em dias. **Ameaça:** tarefa curta pode não representar projeto longo. **Mudaria a conclusão:** se as quatro redações derem o mesmo número, a escolha das palavras importa menos do que esta aula supõe.
:::

::: aberto Separar os três números melhora alguma coisa?
O caso norueguês é o melhor indício que encontramos, e não tem grupo de comparação. **Pergunta:** equipes que registram estimativa, meta e compromisso em linhas separadas cortam menos testes e renegociam mais cedo? **Método:** introduzir a folha em momentos sorteados, equipe por equipe, dentro da mesma organização. **Dado:** semana da primeira renegociação e testes planejados que não foram feitos. **Ameaça:** as equipes conversam, e quem ainda não recebeu a folha pode copiá-la. **Mudaria a conclusão:** nenhuma diferença depois de dois ciclos. Não encontramos, nesta busca, um experimento assim. Isso não prova que ele não exista.
:::

::: aberto Que parte da distorção é intencional?
Magazinius e Feldt mediram percepção. Flyvbjerg e colegas inferiram intenção pelo formato do erro. Love e Ahiaga-Dagbui recusam a inferência. **Pergunta:** quanto o número muda quando muda só o interesse de quem estima? **Método:** pedir a mesma estimativa a dois grupos sorteados, um que ganha com a aprovação e outro que não ganha. **Dado:** diferença entre os grupos. **Ameaça:** em laboratório, o interesse é pequeno e a reputação não está em jogo. **Mudaria a conclusão:** se os dois grupos errarem igual, o otimismo explica mais que a estratégia.
:::

## O que faria esta aula mudar de opinião
- Se experimentos mostrarem que conhecer a meta **melhora** a precisão, a ordem "estimar antes" perde o motivo. Existe um caminho plausível: a meta também informa o tamanho que o cliente imagina.
- Se a evidência sobre metas difíceis em trabalho complexo se mostrar mais favorável do que parece, escrever uma meta ousada no plano, com transparência, pode compensar.
- Se organizações com ata detalhada renegociarem **menos**, por medo do que ficou assinado, a folha precisa ser mais leve.

## Leve isto para a segunda-feira
Na próxima vez em que uma data aparecer na conversa, faça cinco perguntas:

1. Este número é previsão, desejo ou promessa? Qual verbo cabe aqui?
2. De quem é, e o que essa pessoa perde se ele falhar?
3. Quem estimou conhecia a data desejada antes de estimar?
4. Qual é a distância entre o previsto e o desejado, e quem está encarregado dela?
5. Quem vai organizar a própria vida com base nesta data, e o que essa pessoa precisa ouvir?

E uma frase para guardar no bolso, para quando perguntarem "você consegue em 12?": "consigo dizer com que frequência 12 bastou e o que teria de sair para eu prometer 12. Qual das duas você quer primeiro?".
