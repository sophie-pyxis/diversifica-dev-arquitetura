# ideia
## Uma lacuna é uma comparação com três partes, e a terceira costuma sumir
"Falta" é uma palavra incompleta. Falta em relação a quê, e segundo quem? Uma lacuna precisa de três coisas: um retrato de hoje, um retrato do alvo e uma regra que diga quais diferenças importam. As duas primeiras aparecem nos desenhos. A terceira quase nunca é escrita, e é nela que mora a decisão.

Na pesquisa em arquitetura corporativa, a definição usual para nas duas primeiras. Philipp Diefenthaler e Bernhard Bauer descrevem a análise de lacunas, também chamada de análise de delta, como a comparação entre dois estados da arquitetura para esclarecer em que eles diferem. Os estados não precisam ser hoje e o alvo final: cabe comparar hoje com um estado planejado, ou dois planejados entre si [@diefenthaler2013, p. 212].

O NIST, instituto de padrões dos Estados Unidos, dá um passo a mais ao tratar de segurança cibernética. O guia dele pede um **perfil atual**, avaliado, e um **perfil-alvo**, desejado. As diferenças viram candidatas a melhoria, e o plano de ação decide considerando missão, benefícios, riscos e recursos [@nist2024, p. 2, 7]. Repare na palavra candidatas. Entre a diferença e a obra existe um julgamento, e o guia o põe em uma etapa separada.

::: definicao Lacuna, nesta aula
Uma diferença entre o estado atual e o estado-alvo que, segundo um critério escrito, prejudica alguém ou descumpre algo. Uma diferença que não passa no critério continua sendo diferença. Ela não é lacuna até que o critério, o alvo ou a evidência mudem.
:::

A definição é da aula. Ela muda a pergunta da reunião. Em vez de "quantas lacunas temos?", vira "por qual regra isto conta como lacuna?". Quem não aceita a regra discute a regra, e não o tamanho da lista.

## O direito já sabia que silêncio pode ser falta ou pode ser resposta
Juristas discutem lacunas há muito mais tempo que arquitetas. O problema deles é parecido: aparece um caso, e a lei não o menciona. Isso é um buraco ou uma permissão?

A lei brasileira tem uma regra para o primeiro caso. Se a lei for omissa, a juíza ou o juiz decide por analogia, pelos costumes e pelos princípios gerais de direito [@lindb, art. 4º]. Para saber se há omissão, porém, é preciso antes uma teoria sobre o silêncio. Matheus Barbosa, em dissertação na Universidade Federal de Goiás, estuda as **regras de fechamento**, que dizem o que vale quando nada foi dito. Existem duas clássicas: o que não está proibido está permitido, ou o que não está permitido está proibido [@barbosa2023]. O mesmo silêncio dá resultados opostos conforme a regra.

Juan Ruiz Manero, da Universidade de Alicante, parte do modelo de Carlos Alchourrón e Eugenio Bulygin e reconstrói dois conceitos que o vocabulário comum mistura, a **lacuna normativa** e a **lacuna axiológica**. Para isso, ele separa o nível das regras do nível dos princípios que estão por baixo delas [@manero2011]. A tradução para a arquitetura é desta aula, e não do artigo:

| Tipo de falta | No direito, em linhas gerais | Na arquitetura |
|---|---|---|
| Falta a resposta | O sistema não diz o que fazer com o caso | O alvo não diz para onde vai um componente que existe hoje |
| Há resposta, e ela parece ruim | A solução existe e ignora algo que deveria pesar | O alvo diz o que fazer, e a solução deixa alguém para trás |
| O silêncio é escolha | Quem escreveu quis deixar de fora | O componente saiu do alvo de propósito, e alguém assinou |

A primeira linha pede que se complete o alvo. A segunda pede que se **mude** o alvo. A terceira pede que se registre a escolha. Uma célula vazia em uma matriz não informa qual das três aconteceu. Por isso a matriz preenchida, mais adiante, proíbe célula vazia.

## A conta de conjuntos cabe em duas linhas e esconde uma escolha
Diefenthaler e Bauer formalizam a comparação com conjuntos: o que só existe hoje e o que só existe no alvo [@diefenthaler2013, p. 216]. Chame de $H$ o conjunto dos elementos de hoje e de $T$ o dos elementos do alvo.

$$ \text{sai} = H \setminus T \qquad \text{entra} = T \setminus H \qquad \text{fica} = H \cap T $$

```svg alt="Dois círculos que se cruzam. Só em hoje: sai, de propósito? Nos dois: fica, quem disse? Só no alvo: entra, quem opera?" legenda="Leia uma região por vez. A comparação separa as peças; a pergunta em cinza é o que a comparação não responde."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><circle cx="138" cy="146" r="108" fill="#16283d" fill-opacity="0.8" stroke="#6aaeff" stroke-width="2.5"/><circle cx="262" cy="146" r="108" fill="#12302a" fill-opacity="0.7" stroke="#34d399" stroke-width="2.5"/><text x="104" y="26" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">hoje</text><text x="296" y="26" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">alvo</text><text x="90" y="140" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">sai</text><text x="90" y="162" font-size="15" text-anchor="middle" fill="#a9b7c6">de propósito?</text><text x="200" y="140" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">fica</text><text x="200" y="162" font-size="15" text-anchor="middle" fill="#a9b7c6">quem disse?</text><text x="312" y="140" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">entra</text><text x="312" y="162" font-size="15" text-anchor="middle" fill="#a9b7c6">quem opera?</text><text x="200" y="282" font-size="15" text-anchor="middle" fill="#facc15">A conta acha as três regiões.</text><text x="200" y="304" font-size="15" text-anchor="middle" fill="#facc15">As perguntas são trabalho de gente.</text></svg>
```

A conta não erra. Quem erra é a lista que entrou nela. O exemplo dos próprios autores mostra isso: alguns processos de negócio mudaram de nome entre os dois modelos, e apareceram como diferença. Foi preciso ajustar os modelos à mão e repetir a comparação para que sumissem [@diefenthaler2013, p. 216]. A máquina compara rótulos. Dizer que dois rótulos falam da mesma coisa é trabalho de gente.

Disso sai um resultado que toda pessoa que apresenta "número de lacunas" deveria conhecer.

::: teorema A contagem de lacunas depende do nível de detalhe
Seja $\pi$ uma função que agrupa cada elemento detalhado em um bloco maior. Diga que um bloco difere quando algum elemento dentro dele difere. Então o número de blocos diferentes é menor ou igual ao número de elementos diferentes, e a razão entre os dois pode ser tão grande quanto se queira.
:::

::: demonstracao
Seja $D$ o conjunto dos elementos diferentes. Os blocos diferentes são os que contêm ao menos um elemento de $D$, ou seja, a imagem $\pi(D)$. A imagem de um conjunto finito nunca tem mais elementos que o conjunto: $\lvert \pi(D) \rvert \le \lvert D \rvert$. Para a segunda parte, ponha $n$ elementos diferentes no mesmo bloco. A razão é $n$, e $n$ é livre.
:::

Consequência prática: "fechamos 60% das lacunas" não quer dizer nada sem o nível de detalhe. Uma equipe dobra o percentual partindo as lacunas fáceis em pedaços. Ninguém mentiu, e o número perdeu o sentido. Combine o nível antes de contar, ou não conte.

## A ideia nasceu em vários lugares, com o mesmo vício
A arquitetura corporativa não inventou a comparação entre o que é e o que deveria ser. O mesmo desenho aparece na educação, na saúde, na economia do desenvolvimento e na segurança. Em todos, a tentação é a mesma: tratar o **tamanho** da diferença como **prioridade**.

William Easterly contou uma dessas histórias. Por mais de quarenta anos, economistas que trabalhavam com países em desenvolvimento calcularam o investimento necessário para uma meta de crescimento, subtraíram os recursos disponíveis e chamaram o resto de lacuna de financiamento. Muitas vezes, a ajuda externa entrava para preencher o buraco. Ele perguntou se o modelo sobrevivia por combinar com os quarenta anos de dados acumulados. A resposta do resumo é uma palavra: não [@easterly1999].

O caso ensina onde olhar. A lacuna tinha sido bem subtraída. O que falhava era a teoria que ligava preencher a lacuna a obter o resultado. Toda lista de lacunas carrega uma teoria assim: "se fecharmos isto, a conta abre em um dia". Escreva a teoria ao lado da lacuna. É ela que será testada, e não a subtração.

## Uma teoria rival: comece pelo que existe, e não pelo que falta
John McKnight e John Kretzmann, da Universidade Northwestern, atacaram a ideia de lacuna pela raiz. Escreviam em 1990 sobre bairros pobres de cidades americanas, submetidos a pesquisas de necessidades. O resultado de cada pesquisa era um mapa do que faltava: leitura, emprego, segurança. Para os autores, esse mapa ensina as pessoas a se verem como clientes de serviços trazidos de fora. A proposta deles é outro mapa, o das capacidades de pessoas, associações e instituições do lugar, como ponto de partida para reconstruir [@mcknight1990, p. 1-4].

O texto é um manifesto com exemplos, e não uma comparação medida entre os dois mapas. Ele também não foi escrito sobre empresas. A transposição é desta aula, e rende três perguntas que uma matriz de lacunas não faz:

- O que já funciona aqui e poderia ser usado no lugar da peça nova?
- Quem já resolve isto por conta própria, e com que resultado?
- A lista descreve um problema, ou descreve pessoas como problema?

No Alameda, a segunda pergunta levaria a Rosa. Ela liga para quem espera, sem que o processo mande. Uma leitura só de faltas vê "aviso automático inexistente". Uma leitura de capacidades vê alguém que já sabe o que a pessoa precisa ouvir, e que deveria escrever o texto do aviso.

As duas teorias se completam mal quando misturadas sem ordem. Fazer primeiro o inventário do que existe tem uma vantagem: a matriz, mais adiante, precisa dele de qualquer jeito.

## O que cabe às aulas vizinhas
A leitura do mapa de calor e a repartição de verba estão em [aula:mapacap]. Os destinos de cada sistema estão em [aula:racional]. O que fazer com um requisito que muda pertence a requisitos, e a ordem de execução, às fases de oportunidades e migração. Notas de maturidade, com o que provam e o que não provam, têm aula própria em [aula:maturdados]. Aqui ficam três perguntas: esta diferença é lacuna? Vale fechar? Como saberemos que fechou?

# imagine
## O que a visita à obra ensina e o que ela esconde
**Onde acerta.** A planta e o prédio são dois retratos do mesmo lugar, e a comparação é honesta. A pergunta "qual delas machuca alguém?" é a regra que transforma diferença em lacuna.

**Onde engana.** A planta de um prédio foi aprovada e não muda enquanto a obra anda. O alvo de uma arquitetura muda. É como visitar a obra com uma planta que alguém redesenha toda semana: parte das diferenças de hoje vai desaparecer sozinha, e outras vão nascer sem que ninguém tenha errado.

**O que esconde.** Na história, uma pessoa anda pelo prédio e vê tudo. Em uma organização, cada uma vê o próprio andar. A saída que abre para dentro pode ser conhecida há anos por quem limpa o corredor e nunca ter chegado a quem tem a planta. Uma lista de lacunas é também a lista de quem foi ouvido.

## A torneira diferente que protege
Há um caso que o jogo dos sete erros não prevê: a diferença que é **melhor** que a planta. Suponha que a marca da torneira mudou porque a original vazava, e quem instalou percebeu. Voltar à planta traria o vazamento de volta. Antes de fechar uma diferença, pergunte por que ela existe. Às vezes a resposta é descuido. Às vezes é um conserto que ninguém registrou, e o alvo é que está atrasado.

# preveja
## A diferença mais visível ganha voto antes da evidência
Na folha da previsão, as duas telas parecem óbvias. Quem visita a operação as vê. O lote da noite ninguém vê, porque nada acontece enquanto ele espera. A previsão erra na direção do que aparece, e a primeira passada mostrou o custo disso: 70 mil por nenhum dia a menos.

Existe um segundo motivo, menos discutido. Quem desenhou o alvo costuma ter opinião sobre ele. A tela única foi desenhada por alguém, e a diferença em relação a ela dói mais em quem a desenhou. Pergunte sempre quem perde se a lacuna ficar aberta. Se a resposta for só "o desenho", ela já foi dada.

## Lacuna grande não quer dizer ganho grande
O erro de previsão mais caro é o de ordem: começar pela maior. A economia da saúde passou por essa briga em público. Desde o começo dos anos 1990, países calculam a **carga de doença**: quanto adoecimento e quanta morte cada doença causa. Quem defende a conta espera que ela aponte onde agir primeiro. Quem critica responde que falta base para isso, porque o tamanho de um problema não tem relação com o quanto dá para reduzi-lo [@baltussen2006]. Saber que uma doença pesa muito não diz se existe tratamento, quanto custa e a quem chega.

Rob Baltussen e Louis Niessen, que contam essa disputa, acrescentam um aviso contra a solução oposta. Ordenar só por custo e efeito também engana. Alcançar pessoas em áreas remotas costuma custar mais, e uma régua única as deixaria para o fim [@baltussen2006]. Na folha do Alameda, se os pedidos mais difíceis forem de quem não tem comprovante de endereço, a correção deles perderá sempre para outra mais barata. Ordenar por ganho é o começo. Olhar quem sobra no fim da lista, trimestre após trimestre, é parte da conta.

::: exemplo Duas lacunas, e a menor vem primeiro
Uma agência tem 400 pedidos por mês com documento ilegível e 60 com endereço divergente. O primeiro problema é quase sete vezes maior. Para o ilegível, a única correção conhecida reduz os casos em 5%, por 100 mil: 20 pedidos. Para o endereço, uma mudança de formulário resolve 80%, por 10 mil: 48 pedidos. Os números são inventados. A ordem por tamanho manda gastar dez vezes mais para ajudar menos da metade das pessoas.
:::

A regra que sai daí é curta. **Ordene pelo que a correção entrega, e não pelo que a lacuna pesa.** Uma lacuna enorme sem correção conhecida é um tema de pesquisa, com verba de pesquisa.

## "Ninguém esperou" também é uma estimativa
A folha diz que as telas não atrasaram nenhum dos 120 pedidos. A tentação é prever zero para sempre. Com 120 casos e nenhum atraso, o que se pode dizer? Se a taxa verdadeira fosse $p$, a chance de não ver nenhum seria $(1-p)^{120}$. O maior $p$ que ainda deixa essa chance em 5% é

$$ p = 1 - 0{,}05^{1/120} \approx 2{,}5\% $$

Em 10 mil pedidos por ano, isso admite até perto de 250 atrasos. Por isso Iara escreve "observar", e não "não existe". A conta supõe que os 120 foram sorteados e que um não influencia o outro. Se a amostra veio de uma única semana calma, o limite real é maior.

O mesmo cuidado vale para o aviso: 30 em 120 são 25%, e com essa amostra o valor de fundo pode estar entre 17% e 33%. As lacunas do aviso e da verificação têm tamanhos incertos. A do lote, com 82 em 120, continua a maior em qualquer leitura.

# rodar
## A mesma folha dá três vencedoras, conforme a unidade
Na reunião, a régua foi custo por pedido atrasado: verificação 0,8 mil, lote 1,1 mil, aviso 1,3 mil. Rosa disse que os atrasos não são iguais. Vamos levar a frase dela a sério e trocar a unidade. O desenho da espera, na primeira passada, dá os tempos inventados: 14 horas no lote, 6 na segunda verificação, 8 no aviso.

| Correção | Pedidos | Horas por pedido | Horas ao todo | Custo (mil) | Horas por mil gastos |
|---|---|---|---|---|---|
| Lote | 82 | 14 | 1.148 | 90 | 12,8 |
| Verificação | 19 | 6 | 114 | 15 | 7,6 |
| Aviso | 30 | 8 | 240 | 40 | 6,0 |

Por pedido, a verificação vem primeiro. Por hora de espera, o lote passa à frente com folga. O aviso é o último nas duas, e Rosa acha que ele é o mais cruel, porque a pessoa pensa que foi recusada. As três afirmações são verdadeiras. A unidade é uma decisão sobre **o que conta como dano**, e precisa ser tomada em voz alta, antes da divisão.

## Pedidos aliviados e pedidos livres não são a mesma conta
Falta uma informação na folha: quem são os 19 da verificação. Para esta parte, acrescento um dado inventado: são os pedidos de número 71 a 89. Doze deles também esperaram o lote e o aviso. Agora dá para separar dois ganhos.

- Um pedido fica **aliviado** se ao menos uma das causas dele sumiu.
- Um pedido fica **livre** se todas as causas dele sumiram.

| Proposta | Custo (mil) | Soma das listas | Aliviados | Livres |
|---|---|---|---|---|
| Lote | 90 | 82 | 82 | 52 |
| Verificação e aviso | 55 | 49 | 37 | 7 |
| Telas e verificação | 85 | 19 | 19 | 7 |
| Só o aviso | 40 | 30 | 30 | 0 |
| Lote e verificação | 105 | 101 | 89 | 59 |
| Lote, verificação e aviso | 145 | 131 | 89 | 89 |

```svg alt="Barras: lote alivia 82 e libera 52; verificação e aviso aliviam 37 e liberam 7; só o aviso alivia 30 e não libera nenhum" legenda="Azul: perdeu ao menos uma causa de atraso. Verde: perdeu todas. Compare a queda do azul para o verde em cada proposta: é a parte da promessa que ainda não foi cumprida."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><text x="14" y="24" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">aliviados</text><text x="150" y="24" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">livres</text><text x="14" y="60" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Lote, 90 mil</text><rect x="14" y="70" width="312" height="20" rx="3" fill="#6aaeff"/><text x="333.59999999999997" y="86" font-size="15" text-anchor="start" fill="#6aaeff">82</text><rect x="14" y="94" width="198" height="20" rx="3" fill="#34d399"/><text x="219.6" y="110" font-size="15" text-anchor="start" fill="#34d399">52</text><text x="14" y="146" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Verificação e aviso, 55 mil</text><rect x="14" y="156" width="141" height="20" rx="3" fill="#6aaeff"/><text x="162.6" y="172" font-size="15" text-anchor="start" fill="#6aaeff">37</text><rect x="14" y="180" width="27" height="20" rx="3" fill="#34d399"/><text x="48.599999999999994" y="196" font-size="15" text-anchor="start" fill="#34d399">7</text><text x="14" y="232" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Só o aviso, 40 mil</text><rect x="14" y="242" width="114" height="20" rx="3" fill="#6aaeff"/><text x="136.0" y="258" font-size="15" text-anchor="start" fill="#6aaeff">30</text><rect x="14" y="266" width="3" height="20" rx="3" fill="#34d399"/><text x="25" y="282" font-size="15" text-anchor="start" fill="#34d399">0</text></svg>
```

A linha do aviso assusta: 40 mil, e nenhum pedido livre. Todos os 30 que ficaram sem aviso também passaram pelo lote. O aviso só entrega a promessa inteira quando o lote já caiu. Isso não o torna inútil: a pessoa avisada deixa de ligar três vezes. Torna errada a frase "o aviso põe 30 contas no prazo".

::: teorema Aliviar rende cada vez menos; libertar rende cada vez mais
Seja $C_i$ o conjunto de causas do pedido $i$ e $S$ o conjunto de correções feitas. Seja $a(S)$ o número de pedidos com $C_i \cap S \ne \emptyset$ e $l(S)$ o número com $C_i \subseteq S$. O ganho de acrescentar uma correção $j$ a um conjunto maior é menor ou igual em $a$, e maior ou igual em $l$.
:::

::: demonstracao
Tome $S \subseteq R$ e uma correção $j$ fora de $R$. Em $a$, a correção $j$ acrescenta os pedidos que têm $j$ entre as causas e nenhuma causa em $S$. Quem não tem causa em $R$ também não tem em $S$, então os acrescentados a $R$ estão entre os acrescentados a $S$. O ganho não cresce.

Em $l$, a correção $j$ acrescenta os pedidos que têm $j$ entre as causas e todas as outras dentro de $S$. Se as outras estão em $S$, estão em $R$. Os acrescentados a $S$ estão entre os acrescentados a $R$. O ganho não diminui.
:::

O teorema decide como montar pacotes. Se a promessa se cumpre aos pedaços, como em horas economizadas, corrija uma causa por vez e pare quando o ganho cair. Se a promessa é tudo ou nada, como "conta em um dia", fechar metade das causas pode render quase nada, e parar no meio é o pior lugar. Antes de cortar a segunda metade de um pacote, veja em qual dos dois casos você está.

## Um alvo que muda cobra aluguel de toda correção
A conta de retorno da parte prática supõe que a economia dura para sempre. Ela dura enquanto o alvo durar. Se o banco trocar o sistema de abertura de contas daqui a oito meses, a correção do lote morre junto.

Um modelo pequeno ajuda. Suponha que, a cada mês, o alvo tenha a mesma chance $h$ de mudar a ponto de inutilizar a correção. A correção custa $c$ e economiza $s$ por mês em que o alvo sobrevive. A economia esperada é a soma

$$ s(1-h) + s(1-h)^2 + \dots = s\,\frac{1-h}{h} $$

::: teorema Quanto o alvo precisa durar para a correção se pagar
Nesse modelo, a correção se paga em média exatamente quando a vida esperada do alvo, $1/h$, é maior ou igual ao prazo de retorno $c/s$ mais um mês.
:::

::: demonstracao
A condição é $s(1-h)/h \ge c$. Divida por $s$: $1/h - 1 \ge c/s$. Some 1 aos dois lados: $1/h \ge c/s + 1$.
:::

Com os números da aula: a verificação se paga em 3 meses e exige um alvo que dure 4. O lote pede 8,5. O aviso pede 11. Se a obra demora seis meses antes de render, a exigência sobe, porque o alvo pode mudar antes da estreia: cerca de 8, 13 e 16 meses.

| Correção | Retorno (meses) | Vida mínima do alvo, pronta já | Vida mínima, com 6 meses de obra |
|---|---|---|---|
| Verificação | 3 | 4,0 | 7,8 |
| Lote | 7,5 | 8,5 | 13,1 |
| Aviso | 10 | 11,0 | 15,8 |

::: limite O que o modelo deixa de fora
A chance de mudança não é igual todo mês: contratos vencem em datas conhecidas. A economia raramente some de uma vez. E a conta usa média: um banco que perde 90 mil em um ano ruim não se consola com a média. Use o resultado para fazer uma pergunta, "alguém aqui aposta que este alvo dura 13 meses?", e não para dar a resposta.
:::

## Fechar lacunas todo mês e a lista não diminui
Muita equipe fecha lacunas sem parar e vê a lista do mesmo tamanho. Costuma concluir que trabalha pouco. Há outra explicação. Suponha que o alvo ganhe 3 exigências novas por trimestre e que a equipe feche um quarto do que está aberto.

$$ g_{t+1} = g_t + 3 - \tfrac{1}{4} g_t $$

Partindo de 4 lacunas, a lista vai para 6,0, depois 7,5, 8,6, 9,5, e se aproxima de 12. Partindo de 20, desce para 18,0, 16,5, 15,4, e se aproxima dos mesmos 12.

```svg alt="Duas curvas, uma que desce de 20 e outra que sobe de 4, chegam perto da mesma linha em 12" legenda="Eixo vertical: lacunas abertas. As duas equipes fecham a mesma fração e recebem o mesmo número. A que começa bem piora e a que começa mal melhora, sem que ninguém trabalhe diferente."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M40 30V250H372" fill="none" stroke="#94a3b8" stroke-width="2"/><path d="M40 130H372" stroke="#facc15" stroke-width="2" stroke-dasharray="7 5"/><path d="M40 50.0L67 70.0L94 85.0L121 96.2L148 104.7L175 111.0L202 115.8L229 119.3L256 122.0L283 124.0L310 125.5L337 126.6L364 127.5" fill="none" stroke="#fb8b8b" stroke-width="3"/><circle cx="40" cy="50.0" r="4" fill="#fb8b8b"/><circle cx="67" cy="70.0" r="4" fill="#fb8b8b"/><circle cx="94" cy="85.0" r="4" fill="#fb8b8b"/><circle cx="121" cy="96.2" r="4" fill="#fb8b8b"/><circle cx="148" cy="104.7" r="4" fill="#fb8b8b"/><circle cx="175" cy="111.0" r="4" fill="#fb8b8b"/><circle cx="202" cy="115.8" r="4" fill="#fb8b8b"/><circle cx="229" cy="119.3" r="4" fill="#fb8b8b"/><circle cx="256" cy="122.0" r="4" fill="#fb8b8b"/><circle cx="283" cy="124.0" r="4" fill="#fb8b8b"/><circle cx="310" cy="125.5" r="4" fill="#fb8b8b"/><circle cx="337" cy="126.6" r="4" fill="#fb8b8b"/><circle cx="364" cy="127.5" r="4" fill="#fb8b8b"/><path d="M40 210.0L67 190.0L94 175.0L121 163.8L148 155.3L175 149.0L202 144.2L229 140.7L256 138.0L283 136.0L310 134.5L337 133.4L364 132.5" fill="none" stroke="#6aaeff" stroke-width="3"/><circle cx="40" cy="210.0" r="4" fill="#6aaeff"/><circle cx="67" cy="190.0" r="4" fill="#6aaeff"/><circle cx="94" cy="175.0" r="4" fill="#6aaeff"/><circle cx="121" cy="163.8" r="4" fill="#6aaeff"/><circle cx="148" cy="155.3" r="4" fill="#6aaeff"/><circle cx="175" cy="149.0" r="4" fill="#6aaeff"/><circle cx="202" cy="144.2" r="4" fill="#6aaeff"/><circle cx="229" cy="140.7" r="4" fill="#6aaeff"/><circle cx="256" cy="138.0" r="4" fill="#6aaeff"/><circle cx="283" cy="136.0" r="4" fill="#6aaeff"/><circle cx="310" cy="134.5" r="4" fill="#6aaeff"/><circle cx="337" cy="133.4" r="4" fill="#6aaeff"/><circle cx="364" cy="132.5" r="4" fill="#6aaeff"/><text x="60" y="46" font-size="15" text-anchor="start" fill="#fb8b8b">começa com 20</text><text x="60" y="236" font-size="15" text-anchor="start" fill="#6aaeff">começa com 4</text><text x="368" y="154" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">o lugar de volta: 12</text><text x="32" y="215" font-size="15" text-anchor="end" fill="#a9b7c6">4</text><text x="32" y="135" font-size="15" text-anchor="end" fill="#a9b7c6">12</text><text x="32" y="55" font-size="15" text-anchor="end" fill="#a9b7c6">20</text><text x="206" y="276" font-size="15" text-anchor="middle" fill="#a9b7c6">trimestres</text></svg>
```

::: teorema A lista tem um tamanho para onde volta
Se entram $v$ lacunas por período e a equipe fecha uma fração $k$ das abertas, com $0 < k \le 1$, a lista converge para $v/k$, de onde quer que comece.
:::

::: demonstracao
Chame $g^* = v/k$. Subtraia $g^*$ dos dois lados de $g_{t+1} = g_t + v - k g_t$. Como $v = k g^*$, sobra $g_{t+1} - g^* = (1-k)(g_t - g^*)$. A distância até $g^*$ é multiplicada por $1-k$, que fica entre 0 e 1, a cada período. Ela tende a zero.
:::

Para baixar de 12 para 6, a equipe tem dois caminhos: fechar o dobro da fração ou deixar entrar metade. O segundo é uma conversa sobre o alvo, e custa menos obra. Uma lista estável não prova preguiça nem sucesso. Pergunte quantas entraram e quantas saíram.

# linhas
## A matriz preenchida: cada peça de hoje precisa de um destino
A comparação mais útil não parte de uma lista de defeitos. Parte de **todas** as peças de hoje e pergunta, uma por uma, onde elas vão parar. A ideia, comum na prática de arquitetura e ensinada com o TOGAF, é pôr as peças de hoje nas linhas, as do alvo nas colunas, e acrescentar um lugar para o que sai e um para o que é novo. O capítulo oficial pede cadastro e não foi lido para esta aula: a matriz abaixo é nossa, com o caso do Alameda e números inventados.

As colunas do alvo são: canal do aplicativo (C), revisão única (R), passagem na hora (P), verificação única (V), criação da conta (B) e aviso automático (N).

| Peça de hoje | Vai para | Situação | Quem confirmou |
|---|---|---|---|
| Canal do aplicativo | C | fica igual | Rosa |
| Tela de revisão 1 | R | funde com a 2 | Denise |
| Tela de revisão 2 | R | funde com a 1 | Denise |
| Lote da noite | P | é trocado | Caio |
| Verificação de cadastro | V | funde com riscos | duas equipes, falta assinar |
| Verificação de riscos | V | funde com cadastro | duas equipes, falta assinar |
| Criação da conta | B | fica igual | Caio |
| Ligação para a pessoa | N | é trocada | Rosa |
| Relatório semanal de recusas | **?** | sem destino | ninguém |
| (não existe hoje) | trilha do aviso enviado | é novo | Iara |

A nona linha é o motivo de a matriz existir. O relatório de recusas não estava na lista de lacunas porque ninguém reclamava dele. Também não estava no alvo, porque quem desenhou o alvo não sabia dele. Iara perguntou, e a resposta veio da ouvidoria: é com ele que respondem às reclamações das pessoas recusadas.

::: definicao Omissão e retirada
**Retirada** é a peça que saiu do alvo por decisão, com nome e motivo. **Omissão** é a peça que ficou fora porque ninguém lembrou. No desenho do alvo, as duas aparecem do mesmo jeito: não aparecem. Só a matriz, lida a partir de hoje, distingue uma da outra.
:::

A regra que evita o engano: **nenhuma linha de hoje fica sem destino, e "sai" é um destino que exige assinatura**. Um ponto de interrogação honesto vale mais que um espaço em branco.

## A conversa que troca a interrogação por um destino
O ponto de interrogação da matriz só some com uma conversa. Esta durou dez minutos, e a parte útil está nas perguntas de Iara.

**Iara:** "Achei um relatório semanal de recusas. Quem recebe?"
**Caio:** "Ninguém. Sai do lote, e o lote vai acabar."
**Iara:** "O sistema manda para algum endereço?"
**Caio:** "Para uma caixa da ouvidoria. Deve ser antiga."
**Iara, por telefone, com a ouvidoria:** "Vocês usam? Para fazer o quê?"
**Ouvidoria:** "Toda segunda. É por ali que explicamos a recusa a quem reclama."
**Iara:** "Se ele parar, o que vocês fazem na segunda seguinte?"

A última pergunta é a que decide. "Vocês usam?" convida a um sim por educação. "O que vocês fazem na segunda seguinte?" pede um fato. A ouvidoria respondeu que abriria pedido por pedido, à mão. A peça ganhou destino: o relatório passa a sair da nova verificação única, e entra no custo dela.

Repare no que mudou na decisão. A correção da verificação custava 15 mil e era a barata da lista. Com o relatório, ficou mais cara. A lacuna não cresceu. O retrato de hoje é que estava incompleto.

## Pronto para quê? A matriz de prontidão, com o motivo na célula
Fechar a lacuna da verificação única exige uma coisa que a ficha não mostrou: ler o cadastro da pessoa em sete lugares diferentes. Pilar, diretora de produtos, já falou do projeto ao conselho. "Posso dizer que falta pouco?", pergunta ela. Iara pede três dias.

Ela volta com uma matriz. Cada linha é uma origem de dado, e as quatro últimas colunas são condições para começar: tecnologia conhecida, acesso ao teste, uso autorizado e uma dona no negócio. A célula traz a situação **e o motivo curto**. "Não sei" é uma resposta válida, e aparece. As letras dizem de onde veio a afirmação: **C**, confirmado em um documento ou por quem cuida; **D**, deduzido por Iara. O caso é fictício.

| Origem | Situação | Tecnologia | Teste | Uso do dado pessoal | Dona |
|---|---|---|---|---|---|
| Cadastro da agência | pode começar em teste | sim (C) | sim (C) | sim (C) | Rosa (C) |
| Cadastro do aplicativo | pode começar em teste | sim (C) | sim (C) | sim (C) | Rosa (C) |
| Endereços | bloqueada | sim (D) | pedido, sem data (C) | não: ninguém para autorizar (C) | não sei |
| Renda declarada | bloqueada | sim (C) | sim (C) | não: ninguém para autorizar (C) | não sei |
| Atendimento | bloqueada | sim (C) | sim (C) | não: ninguém para autorizar (C) | não sei |
| Lista do fornecedor | bloqueada | sim (D) | não: o contrato não prevê cópia (C) | sim (C) | Denise (C) |
| Assinaturas | em andamento | não sei | não: falta pedir (C) | sim (C) | Denise (C) |

Embaixo, uma linha que quase sempre falta: "**Não consegui abrir** o contrato do fornecedor. O que está aqui veio de Denise, em 4 de maio".

Duas de sete podem começar, e só em teste. Nenhuma está pronta para produção. Essa é a notícia que Pilar não queria.

A ideia de graduar a prontidão de um dado tem uma proposta conhecida. Neil Lawrence tomou emprestada a escala de prontidão de tecnologia da NASA e sugeriu três faixas para dados: dá para acessar, dá para confiar, serve para esta pergunta. O degrau mais baixo é o dado de **ouvir dizer**: alguém contou que ele existe, e ninguém conferiu [@lawrence2017, p. 2-4]. O texto é uma proposta, e não uma medida de que projetos com a escala atrasem menos. Ele lembra ainda que o mesmo dado pode estar pronto para uma pergunta e não para outra [@lawrence2017, p. 4]. Por isso a matriz de Iara tem no alto a frase "pronto para a verificação única".

### A primeira pergunta é a que solta mais coisas
Iara saiu do levantamento com catorze dúvidas, na ordem em que surgiram. Dez eram miúdas e rápidas: o tamanho de um campo, o formato de uma data. Dava para responder todas até quinta e continuar com duas origens prontas.

Ela reordenou pelo que cada uma **bloqueia**, e pôs ao lado o papel que pode fechar.

| Ordem | Pergunta | O que segura | Quem pode responder |
|---|---|---|---|
| 1 | Quem é a dona, no negócio, de endereços, renda e atendimento? | três origens, e a autorização de cada uma | Pilar |
| 2 | O contrato do fornecedor pode permitir cópia? | uma origem, com a espera mais longa | jurídico, com Denise |
| 3 | Quando sai o acesso de teste aos endereços? | uma origem, depois da pergunta 1 | Caio |
| 4 | Em que tecnologia estão as assinaturas? | uma origem | Caio |
| 5 a 14 | formatos e tamanhos | nada, por enquanto | a equipe, durante a obra |

**Uma nomeação** responde a três interrogações e põe alguém em condição de autorizar. Com ela, renda e atendimento podem começar, e o total passa de duas para quatro. As dez últimas perguntas, somadas, não movem nenhuma. A pergunta 2 parte no mesmo dia, porque solta pouco e demora muito: a ordem é por bloqueio, e o prazo diz o que não pode esperar a vez.

A tentação de limpar a lista pelas perguntas curtas foi medida em outro ofício. Em 2,4 milhões de laudos de radiologia, passar os exames mais rápidos na frente reduziu a produtividade [@ibanez2018]. Lemos o resumo. Ali cada exame é independente, e aqui uma resposta destrava outras, o que torna a ordem ainda mais importante. Essa última parte é raciocínio da aula.

### Nomear alguém é dar trabalho e poder
Na sala, a primeira reação de Pilar foi: "põe o Caio como dono e pronto". Caio cuida dos três sistemas e ficou quieto. Ele sabia o que viria: decidir quem pode ver a renda de uma pessoa, sem ter autoridade sobre isso, e responder quando desse errado.

Os interesses não eram iguais. Pilar precisa de uma data para o conselho. Caio não quer virar dono por ser quem estava perto. A gerente de crédito, que usa a renda todo dia, preferia não ser citada, porque quem é dona passa a poder ser cobrada. E Iara tem uma matriz verdadeira que faz a diretora parecer adiantada demais.

| O que levar a Pilar | A favor | Contra |
|---|---|---|
| as duas origens prontas, com um "falta pouco" | ela sai satisfeita | em um mês, a diferença aparece na frente do conselho |
| adiar tudo até as sete estarem prontas | nenhuma promessa quebra | duas equipes param sem necessidade |
| a matriz inteira, e as três perguntas que mais soltam | ela pode agir hoje | o projeto deixa de parecer adiantado, e a nomeação vai incomodar alguém |

Iara escolheu a terceira e avisou Pilar **na véspera**, sozinha, para que a reunião não fosse a hora da surpresa. Disse: "duas de sete podem começar. Uma decisão sua leva a quatro. Preciso de um nome por origem, de quem possa dizer não". Pilar conversou com a gerente de crédito antes de anunciar, e aceitou tirar dela um relatório semanal em troca. Caio continuou responsável pelos sistemas, e só por eles.

O que se perdeu foi a impressão de que o projeto já andava. Também se perdeu a neutralidade da gerente, que agora terá de recusar pedidos de colegas. O que se ganhou tem prazo de validade: a matriz leva data, e a versão seguinte começa pelo que **mudou** desde a anterior.

::: exercicio Ponha em ordem
Um painel depende de cinco origens. As dúvidas: (a) a data vem com barra ou com traço? segura nada; (b) quem autoriza o uso de dados de saúde? segura quatro origens; (c) o fornecedor aceita uma cláusula nova? segura uma origem, e o jurídico pede seis semanas; (d) qual o nome do ambiente de teste? segura duas origens, e Caio sabe. O que você faz hoje, nesta ordem, e o que diz a quem promete o painel para daqui a um mês?
:::
::: solucao
Hoje, as três que seguram algo saem juntas, para pessoas diferentes: (b) primeiro, porque segura quatro; (c), porque é a mais longa; (d), que custa uma mensagem. A (a) espera a obra. A quem prometeu: "com a autorização, quatro origens podem avançar neste mês. A quinta depende de um contrato que leva seis semanas, e por isso não cabe na data. Prefere lançar com quatro ou mudar a data?".

**Correção, de 0 a 5.** Põe (b) no alto pelo que segura, e não por ser a mais difícil (1). Parte (c) no mesmo dia, pelo tempo (1). Não começa por (a) (1). Diz a má notícia com número e com uma escolha (2). Prometer cinco origens "se tudo correr bem" zera o último item.
:::

**Um degrau acima.** Quem é principal guarda as matrizes de vários projetos e procura a coluna que falha em todos. Se é sempre a da dona, o problema não é deste projeto. É de governança, e mora em [aula:donosdados3]. Uma diretora lê a mesma folha e nota que a linha mais cara dependia dela havia semanas, sem que ninguém tivesse lhe dito.

## Quando uma peça vira duas, ou duas viram uma
Diefenthaler e Bauer, apoiados em Stephan Aier e Bettina Gleichauf, da Universidade de São Galo, separam seis relações entre o que existe e o que sucede [@diefenthaler2013, p. 213, 216-217]. A pergunta de cada uma, na terceira coluna, é acréscimo desta aula.

| Relação | No Alameda | A pergunta que ela pede |
|---|---|---|
| Uma para uma | Ligação vira aviso automático | O que a pessoa fazia na ligação que o aviso não faz? |
| Várias para uma | Duas verificações viram uma | Qual das regras vale quando elas discordavam? |
| Uma para várias | Nenhum caso | Quem responde pelo todo depois da divisão? |
| Várias para várias | Nenhum caso | Dá para partir em casos menores? |
| Sem sucessora | Relatório de recusas | Foi de propósito? Quem usa? |
| Sem antecessora | Trilha do aviso | Quem vai operar algo que ninguém operou? |

Os autores usam essas relações para sugerir, com regras, como as interfaces do alvo deveriam ficar. Eles avisam que a pessoa pode aceitar ou recusar cada sugestão, e que para o que não tem antecessora nenhuma sugestão é possível [@diefenthaler2013, p. 217]. O artigo demonstra a técnica em um exemplo; não mede se as sugestões melhoram decisões.

O custo da comparação completa também está documentado. Matthias Postina e colegas propuseram medir a distância entre a paisagem atual e a ideal com um conjunto de métricas e devolver uma lista de ações para o planejamento [@postina2009]. Um trabalho posterior do mesmo grupo, citado por Diefenthaler e Bauer, reconhece que os dados para comparar uma paisagem inteira, até o nível das operações, são esmagadores [@diefenthaler2013, p. 213]. Compare inteiro o pedaço que a promessa atravessa. No resto, compare por amostra ou não compare.

## Fechar uma lacuna inteira raramente é a melhor compra
Fechar parece uma chave de ligar e desligar. Na prática, quase toda lacuna fecha em fatias, e cada fatia tem o próprio preço. Suponha que Caio volte com três maneiras de atacar o lote. Os números são inventados.

| Fatia | Custo a mais (mil) | Pedidos a menos na espera | Custo por pedido (mil) |
|---|---|---|---|
| Rodar o lote também ao meio-dia | 12 | 38 | 0,3 |
| Rodar de hora em hora | 23 | 32 | 0,7 |
| Passar na hora, sem lote | 55 | 12 | 4,6 |

As três somam os 90 mil e os 82 pedidos da ficha. A média de 1,1 mil por pedido escondia uma fatia final quatro vezes mais cara que a média. A regra da economia para esse caso é antiga e intuitiva: compare a **próxima** fatia de cada lacuna com a próxima fatia das outras, e não os totais. Com 100 mil, as duas primeiras fatias do lote (35), a verificação (15) e o aviso (40) cabem juntas, e sobram 10.

O desenho fica menos bonito. Há um lote de hora em hora onde o alvo dizia "na hora". Se a promessa é um dia, uma hora de espera não a quebra, e a última fatia vira candidata a "aceitar". Se a promessa fosse de cinco minutos, a última fatia seria a única que importa. O valor de cada fatia depende da promessa, e não da distância até o alvo.

::: limite Quando não dá para fatiar
Algumas lacunas só têm uma fatia. Meia assinatura digital não vale nada, e trocar metade de um sistema pode custar mais que trocar tudo, porque os dois passam a conviver. Pergunte pelas fatias antes de concluir que não existem: quem propõe a obra inteira nem sempre as menciona.
:::

## Os cinco destinos de uma diferença
A reunião da primeira passada usou três: servir como está, observar e investir. Faltam dois, e o mais esquecido é o último.

1. **Fechar.** A correção custa menos que esperar, ou uma obrigação manda.
2. **Compensar.** A diferença fica, e outra coisa cobre o risco dela.
3. **Observar.** O efeito é pequeno ou desconhecido, e há sinal e data para voltar.
4. **Aceitar.** O efeito é conhecido, e alguém com autoridade assina que convive com ele.
5. **Mudar o alvo.** A diferença mostrou que o alvo está errado.

O segundo tem um bom exemplo público brasileiro. O guia do Programa de Privacidade e Segurança da Informação, que orienta os órgãos federais, pede que só se use software com suporte do fornecedor. E prevê a diferença: se um programa sem suporte for necessário para a missão, o órgão documenta uma exceção, com os controles compensatórios e a aceitação do risco que sobrou. Sem esse documento, o programa conta como não autorizado [@ppsi2026, p. 26].

Leia o que a regra faz. Ela não finge que o software antigo tem suporte, nem manda trocar tudo amanhã. Ela transforma uma lacuna escondida em uma lacuna **assinada**. A distância até o alvo é a mesma. O que mudou foi a responsabilidade.

O quinto destino pede humildade de quem desenhou. Se três equipes, por motivos diferentes, contornam a mesma peça do alvo, a evidência está contra a peça. A lacuna mede a distância entre dois pontos, e não informa qual dos dois está no lugar errado.

## A ficha de decisão, preenchida
A matriz acha as diferenças. A ficha decide. Esta é a do lote da noite.

| Campo | Lote da noite |
|---|---|
| Diferença, sem a solução | O pedido espera até 14 horas para chegar à análise |
| Quem é prejudicado | 82 de 120 pedidos; 30 deles também ficam sem aviso |
| Como sabemos | Amostra de 120, colhida em março; intervalo de 60% a 77% |
| Obrigação externa? | Não encontrada; confirmar com o jurídico |
| Custo de fechar | 90 mil |
| Custo de esperar | 12 mil por mês, estimado por Caio |
| Vida que o alvo precisa ter | 8,5 meses, ou 13 se a obra levar seis |
| A teoria | "Sem o lote, os 52 pedidos que só esperavam por ele abrem em um dia" |
| Depende de | Nada antes; o aviso depende dela |
| Destino | Fechar |
| Como saberemos que fechou | Nova amostra de 120, com menos de 12 esperando a noite |
| Quem confere | Rosa, que não construiu a solução |
| Se não der certo | Voltar ao lote em uma noite; ele fica pronto por 60 dias |

Três campos fazem o trabalho pesado. **A diferença sem a solução** impede que a ferramenta entre pela porta dos fundos. **A teoria** é o que será testado. **Quem confere** não pode ser quem construiu.

O campo da obrigação merece cautela. Uma exigência legal não entra na divisão de custo por benefício: ela limita o conjunto de escolhas. Quem decide se há obrigação é a pessoa habilitada, do jurídico ou de conformidade, e não a arquitetura.

## O teste de fechamento também tem margem de erro
A ficha promete uma nova amostra de 120, com menos de 12 pedidos esperando a noite. Parece rigoroso. Veja o que esse teste faz conforme a taxa verdadeira depois da obra. A chance de passar é a de achar 11 ou menos em 120, pela distribuição binomial.

| Taxa verdadeira de espera | Chance de passar no teste |
|---|---|
| 5% | 98% |
| 8% | 75% |
| 10% | 46% |
| 12% | 21% |
| 15% | 4% |

Se a obra deixou 8% esperando, uma melhora enorme sobre os 68% de antes, o teste ainda reprova uma vez em quatro. Se deixou 12%, ele aprova uma vez em cinco. O limiar de 12 está perto demais do que a obra pode entregar.

Há dois consertos. Um é aumentar a amostra. Outro é separar duas perguntas: "melhorou muito?", que 120 casos respondem com folga, e "chegou a menos de 10%?", que pede mais casos. Combine antes qual delas libera a próxima verba. Depois do resultado, todo mundo prefere a pergunta que o próprio número respondeu.

## Escolher com verba curta é o problema da mochila, com uma pegadinha
Com 100 mil e várias lacunas, a decisão parece o problema clássico de encher uma mochila: maximizar o valor sem passar do limite. Andrew Fielder e colegas usaram essa formulação para escolher controles de segurança, compararam-na com um modelo de teoria dos jogos e com um híbrido dos dois, e testaram em um estudo de caso baseado em recomendações do governo britânico para pequenas e médias empresas [@fielder2016].

A mochila comum soma o valor dos itens. A tabela dos pedidos livres mostrou que lacunas não se somam: o aviso libera zero pedidos sozinho e 18 depois do lote. Com poucas lacunas, a saída é listar **pacotes** em vez de itens e avaliar cada pacote inteiro. Com quatro correções são 16 pacotes; com dez, 1.024. Antes de chegar a dez, corte as que ninguém defende por escrito.

A regra "maior benefício por real primeiro" também falha quando as peças não se dividem. Com 100 mil, ela escolheria a verificação (15), depois tentaria o lote (90), e não caberia. Ficaria com verificação e aviso: 7 pedidos livres. Gastar 90 no lote libera 52. A regra é boa para começar a conversa e ruim para terminá-la.

# quebre
## A pandemia testou uma avaliação de lacunas em mais de noventa países
Raramente uma avaliação de lacunas passa por uma prova externa. Esta passou. Desde 2016, a Organização Mundial da Saúde apoia uma avaliação conjunta que examina a capacidade de cada país de prevenir, detectar e responder a ameaças à saúde. Em 2019, um grupo independente publicou um índice com o mesmo espírito, o de Segurança Sanitária Global. As notas apontavam lacunas. No começo de 2020 veio a covid-19.

| Estudo | O que comparou | O que achou |
|---|---|---|
| Haider e colegas [@haider2020] | Nota do índice e da avaliação com o tempo até detectar o primeiro caso e com mortes por milhão, até julho de 2020 | As duas notas concordam entre si (r = 0,82) e preveem pouco o resultado |
| Jain e colegas [@jain2022] | Avaliação conjunta e mortes, em 91 países, com ajuste por idade, renda e outros fatores | Nota maior anda com menos mortes por doenças transmissíveis conhecidas; na covid, a relação não aparece aos 6 e aos 12 meses |
| Lee e colegas [@lee2024] | Avaliação conjunta e resultados, em 96 países | Capacidade limitada de prever a covid; associação favorável com outras infecções |
| Rose e colegas [@rose2021] | Índice e excesso de mortes nos primeiros 500 dias | Coesão social, polarização e percepção de corrupção, que estavam fora do índice, se associaram ao resultado |

A primeira leitura é que as avaliações não servem. Ela vai além dos dados. O estudo de Jain sugere outra: a ferramenta combina melhor com o que ela conhecia, surtos menores de doenças conhecidas, do que com uma pandemia de agente novo [@jain2022]. Uma lista de lacunas é feita olhando para o problema de ontem.

O trabalho de Rose acrescenta um ponto que vale para qualquer empresa: parte do que decidiu o resultado não era lacuna de capacidade. Era confiança entre pessoas, algo que ninguém tinha posto na matriz. Convém dizer quem escreve: a equipe inclui gente das organizações que criaram o índice. Isso não invalida o estudo, que aponta uma falha no próprio instrumento, e ajuda a entender por que a conclusão é melhorar o índice, e não abandoná-lo.

::: limite O que esses estudos não permitem dizer
São comparações entre países, e não entre pessoas. Contagens de mortes têm qualidade desigual, e países que testam mais registram mais. A avaliação conjunta não foi feita para comparar países, como os próprios autores lembram [@haider2020; @jain2022]. A concordância alta entre as duas notas é a lição mais segura: **dois avaliadores que concordam podem estar olhando juntos para o lugar errado**.
:::

## Doze centenas de sistemas e um alvo definido pela metade
A arquitetura corporativa tem o próprio caso grande. Uma lei obriga o Departamento de Defesa dos Estados Unidos a manter a arquitetura dos sistemas de negócio e um **plano de transição**, com o que sai, o que fica, os marcos, as medidas e o dinheiro. A auditoria do Congresso conferiu a versão de dezembro de 2012 [@gao2013, p. 20-24].

O plano reunia mais de 1.200 sistemas. No ano anterior eram 269: a lei tinha ampliado o que precisava entrar. Trazia data de desligamento para 110 sistemas legados. Dez dessas datas já teriam passado antes do começo do ano fiscal de 2014, e o próprio departamento reconheceu que nem todas estavam certas. Faltavam marcos para todos os sistemas do alvo, medidas de desempenho por sistema, a necessidade de dinheiro de cada um, a lista dos legados que ficariam e o plano para adaptá-los. Existia uma lista de sistemas do alvo, sem dizer quais serviam a cada atividade. O departamento só tinha detalhado o que contava como ambiente-alvo em abril de 2013, depois do plano [@gao2013, p. 16-24].

Releia a última frase. O plano de travessia foi publicado antes de o destino estar descrito em detalhe. Dá para listar o que é velho nessas condições. Dizer que lacuna cada sistema fecha, não.

Houve ainda uma avaliação interna para achar **lacunas no plano de transição** [@gao2013, p. 23]. A técnica foi aplicada ao documento, e isso é útil. Só não responde se os sistemas melhoraram. Guarde a distinção: há lacuna na operação e há lacuna no papel que descreve a operação. A segunda é mais barata de fechar e aparece mais nos relatórios.

O caso é de uma organização enorme, com exigência legal que uma empresa comum não tem, e a auditoria olhou para a conformidade do plano com a lei. O que se transfere é modesto: quando a lista cresce de 269 para 1.200 sem que cresça quem cuida dela, a qualidade de cada linha cai. [aula:antiea] conta o que veio depois e quanto custou.

## Conformidade verificada e resultado andam menos juntos do que se espera
Hospitais oferecem outro teste. Nos Estados Unidos, a maioria paga uma organização para conferir se cumpre um conjunto de padrões. Os demais passam pela inspeção do estado. Miranda Lam e colegas compararam 4.400 hospitais e 4,2 milhões de internações de pessoas com 65 anos ou mais [@lam2018].

A mortalidade em 30 dias, para as condições clínicas estudadas, foi de 10,2% nos acreditados e 10,6% nos inspecionados pelo estado, uma diferença que não passou do limiar que os autores tinham fixado antes. Nas cirurgias, 2,4% nos dois grupos. As reinternações clínicas foram um pouco menores nos acreditados: 22,4% contra 23,2% [@lam2018]. O estudo é observacional, e os hospitais dos dois grupos são diferentes em tamanho e tipo.

Em segurança da informação, Corey Angst e colegas acompanharam mais de 5 mil hospitais americanos entre 2005 e 2013, com 938 vazamentos. Eles separam adoção **simbólica** de adoção **substantiva**. Onde a adoção era simbólica, o investimento em segurança rendia menos. Quando a segurança entrava de verdade na rotina, havia menos vazamentos, e isso levava tempo [@angst2017].

A consequência para a sua ficha é direta. "Controle implantado" fecha a lacuna no papel. "Controle usado na rotina" fecha a lacuna. O critério de fechamento precisa medir o segundo.

## Mostrar a lacuna ajuda, um pouco, e o modo de mostrar conta
Existe um campo em que a pergunta "mostrar a lacuna muda o trabalho?" foi respondida com sorteio: a auditoria com retorno, na saúde. A revisão Cochrane reuniu 292 estudos. Em 177 deles, a melhora mediana foi de 2,7 pontos percentuais na prática desejada; a média ponderada foi de 6,2 pontos, com intervalo de 4,1 a 8,2 [@ivers2025]. [aula:medirea] trata do que isso diz sobre painéis. Para quem analisa lacunas, interessam as condições.

O efeito tendeu a ser maior quando a prática de partida era pior, quando a comparação era com os melhores ou com uma referência, quando havia alguém de confiança conduzindo e quando o retorno vinha com um plano de ação específico. A quantidade de indicadores não mostrou efeito significativo [@ivers2025]. Isso é o contrário do relatório de lacunas comum, que mostra todas, compara com um ideal e deixa o plano para depois.

## Subtrair notas amplifica o ruído
Muita análise vira uma planilha com três colunas: nota de hoje, nota do alvo, diferença. A psicologia organizacional usou a mesma conta por décadas e aprendeu a desconfiar dela. Jeffrey Edwards reuniu os problemas. Quando as duas medidas andam juntas, a diferença costuma ser menos confiável do que cada uma. A diferença ainda esconde qual das partes explica o resultado [@edwards2001, p. 266-267].

::: teorema A diferença entre duas notas parecidas é quase só ruído
Suponha duas notas com a mesma variância, confiabilidades $r_x$ e $r_y$, correlação $r$ entre elas e erros independentes. A confiabilidade da diferença é

$$ r_D = \frac{r_x + r_y - 2r}{2(1 - r)} $$
:::

::: demonstracao
Fixe a variância de cada nota em 1. A variância da diferença é $1 + 1 - 2r = 2(1-r)$. Confiabilidade $r_x$ quer dizer que a parte de erro da primeira nota é $1 - r_x$, e a da segunda, $1 - r_y$. Com erros independentes, o erro da diferença é a soma, $2 - r_x - r_y$. A confiabilidade é a parte que não é erro:

$$ r_D = 1 - \frac{2 - r_x - r_y}{2(1-r)} = \frac{r_x + r_y - 2r}{2(1-r)} $$
:::

Com notas de confiabilidade 0,8 e correlação de 0,6, a diferença tem confiabilidade 0,5. Metade da variação na coluna "lacuna" é erro. Com notas excelentes, de 0,9, e correlação de 0,8, o resultado é o mesmo 0,5. E pedir que a pessoa informe a diferença direto não resolve: em 13 aspectos do trabalho estudados, a diferença relatada foi explicada pelas duas notas em 28%, na mediana [@edwards2001, p. 268-269].

Edwards ainda conta um caso que serve de alerta. Pesquisas achavam que a satisfação dependia da diferença entre o esperado e o vivido. Quando as duas partes foram analisadas separadas, a satisfação acompanhou a experiência, sem depender da expectativa [@edwards2001, p. 267]. Traduzindo: talvez a pessoa sofra porque o prazo é de quatro dias, e não porque a diretoria prometeu um.

O conselho prático: mostre as duas colunas, e não só a diferença. Uma lacuna de 2 entre 1 e 3 não é a mesma coisa que uma de 2 entre 3 e 5.

## As maiores lacunas aparecem nos lugares menores
Quando a mesma avaliação é feita em muitas agências, escolas ou equipes, há um engano que independe da qualidade das notas. Thomas Kane e Douglas Staiger estudaram sistemas que cobravam resultado de escolas americanas. A escola primária mediana tinha só 69 crianças por série. Com tão pouca gente, a média oscila muito de um ano para outro, e prêmios e punições nos extremos caíam sobretudo sobre escolas pequenas [@kane2002].

Leve isso para o banco. Uma agência com 20 pedidos no mês e uma com 2.000 têm a mesma taxa verdadeira de atraso, 25%. Na grande, a taxa observada quase não sai de 23% a 27%. Na pequena, vai com frequência de 6% a 44%. No ranking de lacunas, a pequena aparece ora como pior de todas, ora como exemplo. Manda-se um projeto para lá, a taxa volta para perto de 25%, e o projeto leva a fama.

Antes de financiar a maior lacuna de uma lista de lugares, olhe quantos casos há em cada um. Se os extremos são quase todos pequenos, você está vendo sorte. Junte vários meses, ou compare grupos de tamanho parecido.

## Contar lacunas fechadas premia fechar as pequenas
Suponha cinco controles, com alvo 4. As notas de hoje são 3, 3, 3, 1 e 1. Há verba para subir três degraus. Você pode completar os três que estão em 3, ou levar um dos que estão em 1 até 4.

A economia da pobreza enfrentou essa conta. Contar pessoas abaixo da linha ignora quão abaixo elas estão. Somar as distâncias corrige isso, e somar os quadrados dá mais peso às distâncias maiores [@haughton2009, p. 71-72]. Emprestemos as três medidas.

| Medida | Hoje | Completar os três de nota 3 | Levar um de 1 a 4 |
|---|---|---|---|
| Quantas lacunas abertas | 5 | 2 | 4 |
| Soma das distâncias | 9 | 6 | 6 |
| Soma dos quadrados | 21 | 18 | 12 |

A primeira linha elege a opção do meio. A última elege a da direita. Se um controle em 1 é uma porta aberta, a contagem simples está premiando quem pintou três paredes.

Isso não é hipótese. Quando escolas de Chicago passaram a responder pelo número de estudantes acima de um corte, as notas subiram no meio da distribuição. Quem estava mais longe do corte não melhorou em matemática nem em leitura [@neal2007]. Jennifer Booher-Jennings observou o mecanismo em uma escola do Texas: recursos desviados para quem estava na beira de passar [@booher2005]. Um painel de "lacunas fechadas" cria a mesma beira.

## O Plano Nacional de Educação: a distância medida de dois jeitos
O Brasil fez uma das análises de lacunas mais públicas que existem. A lei de 2014 fixou vinte metas para dez anos. O Inep acompanhou 53 indicadores e publicou duas médias: o **nível de alcance**, de 76,6%, e o **nível de execução**, de 63,7%, este calculado para 42 indicadores [@inep2024].

O alcance pergunta que parte da meta já foi atingida. A execução pergunta que parte da **tarefa** foi feita desde o começo. Veja nas creches. Em 2016, 31,8% das crianças de até 3 anos frequentavam. Em 2024, 41,2%. A meta era 50% [@queiroz2025]. As contas abaixo são da aula e usam 2016 como partida.

$$ \text{alcance} = \frac{41{,}2}{50} \approx 82\% \qquad \text{execução} = \frac{41{,}2 - 31{,}8}{50 - 31{,}8} \approx 52\% $$

```svg alt="Duas barras para as creches. Alcance de 82 por cento, medido do zero até a meta de 50. Execução de 52 por cento, medida de 31,8 até a meta" legenda="As duas barras param no mesmo ponto, 41,2%. O que muda é onde a régua começa."
<svg viewBox="0 0 400 234" font-family="system-ui"><rect width="400" height="234" fill="#0f1419"/><text x="20" y="28" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">alcance: conta desde o zero</text><rect x="20" y="40" width="340" height="30" rx="4" fill="#17202c" stroke="#94a3b8"/><rect x="20" y="40" width="280" height="30" rx="4" fill="#6aaeff"/><text x="140" y="61" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">82%</text><text x="20" y="110" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">execução: conta desde a partida</text><rect x="236" y="122" width="124" height="30" rx="4" fill="#17202c" stroke="#94a3b8"/><rect x="236" y="122" width="64" height="30" rx="4" fill="#34d399"/><text x="268.2" y="143" font-size="15" text-anchor="middle" fill="#0f1419" font-weight="700">52%</text><path d="M20 170H360" stroke="#94a3b8" stroke-width="2"/><path d="M20 164v12" stroke="#94a3b8" stroke-width="2"/><text x="20.0" y="194" font-size="15" text-anchor="start" fill="#a9b7c6">0%</text><path d="M236 164v12" stroke="#94a3b8" stroke-width="2"/><text x="242.24" y="194" font-size="15" text-anchor="end" fill="#a9b7c6">31,8% (2016)</text><path d="M360 164v12" stroke="#94a3b8" stroke-width="2"/><text x="360.0" y="194" font-size="15" text-anchor="end" fill="#a9b7c6">meta: 50%</text><path d="M300 158v18" stroke="#facc15" stroke-width="3"/><text x="300.16" y="218" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">41,2% (2024)</text></svg>
```

::: teorema O alcance sempre parece melhor
Se a partida é $b$, o valor atual é $x$ e a meta é $m$, com $0 < b < x < m$, então o alcance $x/m$ é maior que a execução $(x-b)/(m-b)$.
:::

::: demonstracao
Subtraia as duas frações com denominador comum $m(m-b)$. O numerador é $x(m-b) - m(x-b) = bm - bx = b(m-x)$. Como $b > 0$, $m > x$ e $m > b$, a diferença é positiva.
:::

Quem quer aplauso mostra o alcance. Quem quer saber se o ritmo dá mostra a execução. Uma equipe honesta mostra as duas, com a data de partida.

O balanço ensina mais três coisas. Primeira: segundo a Campanha Nacional pelo Direito à Educação, só quatro das vinte metas foram cumpridas, e ainda assim pesquisadores ouvidos pela *Pesquisa FAPESP* defendem que metas ambiciosas orientaram o esforço [@queiroz2025]. Meta não cumprida e meta inútil são coisas diferentes. Segunda: parte do avanço nas creches veio de haver menos crianças, e não mais vagas [@queiroz2025]. A lacuna diminuiu também porque o denominador encolheu. Terceira: o Tribunal de Contas da União apontou metas sem responsável definido, metas com a mesma finalidade e metas difíceis de medir [@tcu2024].

A média também escondeu gente. Entre estudantes brancos de 15 a 17 anos, 82,3% cursavam ou tinham completado o ensino médio em 2023. Entre estudantes negros, 73,4%. A distância entre os dois grupos, porém, caiu de 16,1 pontos em 2012 para 8,9 [@inep2024]. São duas lacunas: a do país até a meta e a entre as pessoas dentro do país. Fechar a primeira não fecha a segunda.

Há uma linha em que a escolha da medida muda a conversa inteira. A meta pedia que 95% das crianças e jovens de 4 a 17 anos do público da educação especial estudassem em classes comuns. O percentual foi de 37% em 2013 para 41,8% em 2024 [@queiroz2025]. O alcance é de 44%. A execução, pela conta desta aula, é de 8%: em onze anos, menos de um décimo do caminho. É um direito, e não uma melhoria opcional. Por isso a divisão de custo por pessoa, útil para telas e lotes, não pode decidir sozinha se ela será fechada. Ela pode ajudar a decidir como.

O plano novo, sancionado em abril de 2026, exige que o balanço traga a justificativa do que não foi cumprido e das mudanças de rumo [@lei15388]. É a ficha de decisão em forma de lei. Se funcionará, ninguém sabe ainda.

## Quando a lista melhora porque quem respondeu mudou
O programa federal de privacidade e segurança acompanha, a cada semestre, notas informadas por cerca de 250 órgãos. Uma dissertação da Universidade de Brasília, escrita por quem dirige o programa, traz os números de três ciclos, aqui em escala de 0 a 100 [@ferreira2025, p. 100-105].

| | Ciclo 1 | Ciclo 2 | Ciclo 3 |
|---|---|---|---|
| Órgãos que responderam | 229 | 198 | 237 |
| Segurança, média | 34,1 | 33,3 | 41,2 |
| Privacidade, média | 30,5 | 29,9 | 35,8 |

As notas caem um pouco e depois sobem. Os órgãos pioraram e se recuperaram? Pode ser. Também pode ser que os 31 órgãos a menos do segundo ciclo tivessem notas melhores que a média, ou que a segunda resposta tenha sido mais honesta que a primeira. A tabela não separa essas histórias. Para separar, seria preciso comparar **os mesmos órgãos** nas três datas.

Os mesmos dados mostram outra armadilha: um alvo só para casas muito diferentes. Em segurança, as agências reguladoras tinham média de 60,3 e os institutos, de 34,5 [@ferreira2025, p. 106-107]. Lida como lacuna, a diferença diz que os institutos estão atrasados. Lida com calma, ela pergunta se um instituto pequeno precisa dos mesmos controles que uma agência, e quem pagaria por eles. Parte da distância é trabalho por fazer. Parte pode ser alvo mal ajustado. [aula:tailoring] trata dessa segunda parte.

Em novembro de 2025, o governo divulgou alta média de 28% na maturidade desde 2023, com base em autoavaliação [@agenciappsi2025]. O número pode estar certo. Diante de um anúncio assim, faça três perguntas: são os mesmos respondentes, quem conferiu as respostas e quantos incidentes a menos houve.

## A lacuna que some porque a meta cedeu
Resta a maneira mais barata de fechar uma lacuna: baixar o alvo. A psicologia mediu isso em atletas durante uma temporada. A maioria começou com metas acima do melhor resultado anterior, ou seja, **criou** uma lacuna. Quando a distância ficava grande e era atribuída a causas fora do controle, ou aparecia no fim da temporada, a meta descia [@williams2000].

Yaman Barlas e Hakan Yasarcan modelaram o processo em organizações, com a meta perseguida desgastando diante do desempenho ruim que persiste [@barlas2006]. E Henrich Greve mostrou, em emissoras de rádio, que ficar abaixo do nível desejado altera a chance de fazer mudanças arriscadas [@greve1998]. A lacuna move gente. Às vezes move o trabalho, às vezes o risco, às vezes a régua.

Baixar o alvo pode ser sensato: é o quinto destino. O defeito é baixar sem dizer. A proteção custa uma linha: guarde o alvo antigo ao lado do novo, com data, motivo e nome.

## Quem fica fora da matriz
A comparação entre dois desenhos só vê o que alguém desenhou. O trabalho que as pessoas fazem para compensar um sistema ruim não aparece em nenhum dos dois: a planilha particular, a ligação que Rosa faz por conta própria, o turno que fica mais tarde. Quando a lacuna "fecha", esse trabalho pode aumentar sem que ninguém note.

O risco maior é de quem não tem voz na sala. No Alameda, a ouvidoria perderia o relatório de recusas, e quem foi recusado perderia a resposta. Antes de assinar a ficha, leia cada linha com uma pergunta: **quem vai trabalhar mais, ou ser menos ouvido, se isto fechar do jeito escrito?**

# agora
## Um roteiro de duas semanas para a sua lista
1. **Dia 1. Escreva a regra.** Uma frase: "conta como lacuna a diferença que...". Leia em voz alta para quem aprova a verba e para quem atende o público.
2. **Dia 2. Escolha o pedaço.** Só o caminho que a promessa atravessa. Anote o nível de detalhe e não mude até o fim.
3. **Dias 3 e 4. Liste as peças de hoje.** Com quem usa, e não só com quem desenhou. Pergunte: "o que você faz quando o sistema não ajuda?".
4. **Dia 5. Dê destino a cada peça.** Nenhuma linha em branco. Interrogação é permitida.
5. **Dias 6 e 7. Procure quem é prejudicado.** Uma amostra de casos vale mais que uma tarde de notas de 1 a 5.
6. **Dia 8. Separe as obrigações.** Com o jurídico ou a conformidade na mesa.
7. **Dia 9. Monte pacotes.** Olhe a tabela de livres e aliviados. Pergunte quais causas andam juntas.
8. **Dia 10. Decida e assine.** Um dos cinco destinos para cada linha, com quem confere e quando.

Não use o roteiro para um conserto pontual. Se uma tela está quebrada, conserte a tela. Comparar dois estados inteiros custa caro e só compensa quando há mais de uma escolha disputando a mesma verba.

## Seis perguntas para quem traz uma lista de lacunas
- Qual regra transformou estas diferenças em lacunas?
- O nível de detalhe mudou desde a última contagem?
- Quais peças de hoje ficaram sem destino, e quem confirmou que podem sair?
- O que precisa ser verdade para que fechar esta lacuna produza o resultado?
- Quanto tempo este alvo ainda dura?
- Qual lacuna vocês decidiram **não** fechar, e quem assinou?

A última é a mais reveladora. Uma lista em que tudo será fechado não passou por decisão nenhuma.

## Como dizer que a lacuna preferida de alguém vai ficar aberta
Denise ainda quer as telas unificadas. A decisão contra ela é técnica, e a conversa não é. Três movimentos ajudam.

**Comece pelo que ela viu.** "Você tem razão: são duas telas, e o alvo pede uma." Negar a diferença faz a pessoa voltar com mais provas dela.

**Mostre a regra, e não a nota.** "Este trimestre a regra é prazo. Em 120 pedidos, nenhum esperou por causa das telas." A regra vale para todas as linhas, inclusive para a de quem está falando.

**Diga o que faria a linha voltar.** "Se a próxima amostra mostrar um pedido parado ali, ou se o treinamento de gente nova passar de dois dias, ela sobe." Uma recusa com condição é diferente de um não.

E ouça a resposta. Denise pode contar que as duas telas obrigam quem digita a conferir o mesmo número duas vezes, e que isso cansa. Esperar não é o único dano possível. Se a regra só enxerga prazo, talvez a regra precise de uma segunda linha.

## Exercícios
::: exercicio 1. Diferença, lacuna ou solução disfarçada?
Classifique cada frase: (a) "Falta uma plataforma de integração." (b) "Hoje o cadastro é digitado duas vezes; no alvo, uma." (c) "Em 40 de 200 casos, o endereço digitado na segunda vez saiu diferente, e a carta voltou."
:::

::: solucao
(a) é uma solução disfarçada: não diz o que acontece de ruim. (b) é uma diferença: ninguém disse ainda quem perde com ela. (c) é uma lacuna, desde que a regra escrita inclua carta devolvida como dano. Reescrever (a) pode levar a (c), e (c) aceita respostas que não são uma plataforma, como parar de digitar de novo.
:::

::: exercicio 2. Vida do alvo
Três correções custam 60, 24 e 100 mil e economizam 6, 4 e 20 mil por mês. O fornecedor avisou que o sistema atual será trocado em cerca de 8 meses. Pelo modelo da aula, quais se pagam em média?
:::

::: solucao
Os retornos são 10, 6 e 5 meses. As vidas mínimas são 11, 7 e 6. Com vida esperada de 8 meses, passam a segunda e a terceira. A primeira não passa. Se a troca tem data marcada, o modelo de chance constante é ruim: some os meses que restam de verdade. Com exatos 8 meses, a segunda economiza 32 contra 24 e a terceira 160 contra 100; a primeira, 48 contra 60. A conclusão é a mesma, com outra justificativa.
:::

::: exercicio 3. A lista que não diminui
Uma equipe recebe 6 lacunas novas por trimestre e fecha 30% das abertas. Para onde vai a lista? O que muda se a equipe conseguir reduzir a entrada à metade? E se a equipe perder metade das pessoas e passar a fechar 15%?
:::

::: solucao
Vai para $6/0{,}30 = 20$. Com entrada de 3, vai para 10. Com fechamento de 15%, vai para 40. Uma equipe que sai de 40 rumo a 20 está melhorando mesmo com 30 abertas. O retrato de um dia não mostra a direção.
:::

::: exercicio 4. Alcance e execução
Um indicador começou em 60, está em 72, e a meta é 90. Calcule os dois níveis. Um diretor anuncia "80% da meta alcançada". O que você acrescenta?
:::

::: solucao
O alcance é $72/90 = 80\%$. A execução é $(72-60)/(90-60) = 40\%$. O anúncio está certo e incompleto. Acrescente: "fizemos 40% do caminho, em tanto tempo; no mesmo ritmo, faltam uma vez e meia esse tempo".
:::

::: exercicio 5. Prove
Mostre que, se todas as causas de atraso são disjuntas, ou seja, nenhum pedido tem duas causas, os números de aliviados e de livres são iguais para qualquer conjunto de correções.
:::

::: solucao
Se cada pedido afetado tem uma única causa, $C_i = \{c_i\}$. Então $C_i \cap S \ne \emptyset$ quer dizer $c_i \in S$, e $C_i \subseteq S$ quer dizer $c_i \in S$. As duas condições são a mesma, e as contagens coincidem. Nesse caso, e só nesse tipo de caso, somar as listas é seguro.
:::

::: exercicio 6. Ruído
As notas de hoje e do alvo têm confiabilidade 0,7 e correlação 0,5. Qual é a confiabilidade da diferença? O que você faria com uma lista ordenada por ela?
:::

::: solucao
$r_D = (1{,}4 - 1{,}0)/(2 \times 0{,}5) = 0{,}4$. Mais da metade da variação é erro. A ordem entre lacunas vizinhas não significa nada. Trate a lista como grupos, "grandes" e "pequenas", e gaste o esforço em medir melhor as que estão perto do corte.
:::

## Uma questão de qualificação: três relatórios sobre a mesma central
Uma central fictícia de contestação de compras estudou 200 casos. O diretor quer gastar até 120 mil neste semestre. Você recebe três relatórios.

- **Relatório de operações.** A causa A (documento pedido por carta) atrasou os casos 1 a 90; a causa B (duas alçadas de aprovação) atrasou os casos 61 a 120; a causa C (sistema fora do ar) atrasou os casos 111 a 140. Corrigir custa 120, 80 e 30 mil. O relatório recomenda A, "que beneficia 90 pessoas".
- **Relatório de maturidade.** A central tem nota 3 em documentos, 2 em aprovação e 1 em sistemas, com alvo 4 em tudo. Recomenda C, "a maior lacuna".
- **Relatório do jurídico.** A dupla alçada existe por causa de uma política interna de 2019. A norma externa exige que haja controle, e não diz que são duas pessoas. A troca do sistema está prevista para daqui a 10 meses.

O que você recomenda? Escreva a decisão, o que ela deixa aberto e o que mudaria a sua opinião.

::: solucao
**As contas.** Cento e quarenta casos têm ao menos uma causa. Um caso fica livre quando todas as causas dele somem. Corrigir só A libera os casos 1 a 60. Corrigir B e C libera quem não tem A, os casos 91 a 140.

| Proposta | Custo (mil) | Livres | Aliviados |
|---|---|---|---|
| A | 120 | 60 | 90 |
| B e C | 110 | 50 | 80 |
| B | 80 | 20 | 60 |
| C | 30 | 20 | 30 |

**Resposta defensável 1: A.** Libera mais casos com a verba. Precisa admitir que consome tudo e que 30 casos continuam presos na dupla alçada.

**Resposta defensável 2: B e C, com A redesenhada.** Libera 50, custa 10 a menos e ataca uma regra interna que pode ser revista por acordo, talvez por muito menos que 80. Precisa tratar a troca do sistema: C se paga em 10 meses? Se não, é obra descartável.

**Resposta defensável 3: uma rodada curta antes.** Perguntar por que B custa 80 se a barreira é uma política. Se a mudança for um texto assinado, B cai para perto de zero, e A e B passam a caber juntas: liberam os casos 1 a 110, que são 110.

**Critérios de correção.** (1) Não somou listas nem aceitou "beneficia 90" sem ver os casos 61 a 90. (2) Não usou a nota de maturidade como prioridade, e disse que uso ela tem. (3) Separou exigência externa de política interna, e indicou quem confirma. (4) Tratou a vida do alvo na causa C. (5) Disse o que fica aberto e quem assina. (6) Disse que evidência inverteria a decisão. Uma resposta que escolhe A, B ou C e cumpre os seis vale mais que uma que "acerta" sem mostrar o que recusou.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Mostrar as duas notas, de hoje e do alvo, em vez da diferença, muda a prioridade que as pessoas dão às lacunas?

**Método.** Experimento com 80 a 120 pessoas que trabalham com tecnologia ou operações. Todas recebem as mesmas doze lacunas fictícias. Por sorteio, metade vê só a diferença, e metade vê as duas notas. Cada pessoa reparte 100 pontos.

**Dado.** A distância entre a repartição de cada pessoa e a de referência, definida antes da coleta por ganho e custo conhecidos.

**Ameaças à validade.** Lacunas fictícias não têm chefe nem história. Quem se inscreve pode já gostar do tema. A repartição de referência é uma escolha da pesquisadora e precisa ser publicada antes. Registre o plano de análise antes de coletar.

# lembrar
## O que está firme e o que é aposta
| Afirmação | Força | Por quê |
|---|---|---|
| A contagem de lacunas depende do nível de detalhe | Alta | Demonstrada nesta aula |
| Somar listas de prejudicados superestima quando elas se cruzam | Alta | Demonstrada; o caso da primeira passada é um exemplo |
| Tamanho da lacuna não é prioridade | Alta como argumento | Debate longo na economia da saúde, relatado em [@baltussen2006] |
| A diferença entre notas correlacionadas é ruidosa | Alta | Demonstrada sob erros independentes; tratada em [@edwards2001] |
| Avaliações de capacidade preveem mal crises novas | Média | Quatro estudos entre países, todos observacionais |
| Mostrar a lacuna melhora a prática um pouco | Média para alta, na saúde | Revisão de ensaios sorteados [@ivers2025]; em arquitetura, não encontramos equivalente |
| A análise de lacunas de arquitetura melhora decisões | Desconhecida | Não encontramos nesta busca um estudo que compare com e sem |

A última linha pede honestidade em sala. Os artigos de arquitetura que lemos ou consultamos descrevem como fazer a análise [@diefenthaler2013; @postina2009]. Nenhum mede se quem a faz decide melhor do que quem não faz.

## Três discussões abertas
**Precisa existir um alvo?** Uma linha de trabalho começa pelo alvo e desce até o plano. Outra começa pelo próximo problema e deixa o alvo se formar. A favor da primeira: sem alvo, duas equipes consertam em direções opostas. A favor da segunda: um alvo distante envelhece antes de ser alcançado, e o modelo da vida do alvo mostra quanto isso custa. As duas concordam em um ponto pouco dito: o pedaço que será construído agora precisa de alvo firme. O resto pode ficar em esboço.

**A régua deve premiar o fundo ou a quantidade?** Contar lacunas fechadas move muita gente e esquece os piores casos. Dar peso ao quadrado protege os piores e pode paralisar, porque eles são os mais caros. Não há medida neutra. Há a obrigação de dizer qual foi usada.

**Quem avalia deve ser de dentro?** Quem é de dentro sabe onde estão as peças esquecidas. Quem é de fora não tem o que defender. Os dados do programa federal vêm de autoavaliação [@agenciappsi2025], e o de hospitais compara dois tipos de visitante externo, sem um grupo que ninguém visitasse [@lam2018]. O arranjo que esta aula defende é modesto: quem é de dentro lista, e alguém que não construiu confere uma amostra.

## Perguntas em aberto e como investigá-las
- **Quantas omissões uma matriz completa encontra que uma lista comum não encontra?** Aplicar as duas ao mesmo caso, com equipes sorteadas, e contar peças sem destino. Ameaça: a segunda equipe ouve falar do resultado da primeira.
- **Quanto dura um alvo de arquitetura?** Reunir versões datadas de alvos e medir o tempo até a primeira mudança que inutiliza uma obra. Ameaça: quem guarda versões é mais organizado, e talvez mude menos.
- **Lacunas aceitas por escrito são revistas?** Acompanhar as que venceram a data. Ameaça: o arquivo mostra o que foi assinado, e não o que foi esquecido.

## O que faria esta aula mudar de conselho
Um ensaio em que equipes com lista ordenada por tamanho entregassem mais do que equipes com lista ordenada por ganho. Ou uma série longa em que organizações com alvo fixo por cinco anos superassem as que revisam. Procuramos e não encontramos nenhum dos dois. Se você encontrar, a ordem dos capítulos desta aula deveria mudar.

## Leve isto para a segunda-feira
1. Escreva a regra antes da lista.
2. Dê destino a cada peça de hoje, inclusive às que ninguém menciona.
3. Conte pessoas livres, e não a soma das listas.
4. Pergunte quanto tempo o alvo dura.
5. Guarde a lacuna que você escolheu não fechar, com nome e data. Ela é a prova de que houve decisão.
