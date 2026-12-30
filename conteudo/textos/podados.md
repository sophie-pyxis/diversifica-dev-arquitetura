# ideia
## Informação já era tratada como produto antes de existir a malha de dados
A frase "dado é produto" soa recente. Ela tem mais de vinte e cinco anos. No fim dos anos 1990, um grupo do MIT ligado a Richard Wang estudou por que informação ruim custava tão caro às empresas. Um texto do grupo, de 2002, resume a resposta em quatro princípios: entender o que os consumidores do dado precisam, tratar a informação como resultado de um processo de produção bem definido, cuidar do ciclo de vida dela e nomear quem a gerencia [@wang2002, p. 2].

O alvo da crítica era um hábito que continua vivo. As organizações tratam a informação como **subproduto** do sistema: cuidam do equipamento e do programa, e o dado sai como der [@wang2002, p. 2]. A secretaria da nossa história troca o servidor com cuidado e muda um campo em cinco minutos.

A segunda tradição é mais nova. Em 2020, Zhamak Dehghani descreveu a malha de dados, em que cada área do negócio publica os seus dados e responde por eles. Um dos quatro princípios pede que as outras áreas sejam tratadas como clientes [@dehghani2020]. A ideia se espalhou depressa pela indústria. A revisão de Goedegebuure e colegas reuniu 114 textos de praticantes, e quase nada de pesquisa acadêmica, porque havia pouca [@goedegebuure2024, p. 1].

| Pergunta | Tradição da qualidade (MIT) | Tradição da malha |
|---|---|---|
| Que problema resolve? | Informação errada, tardia ou sem sentido para quem usa | Uma equipe central que virou gargalo |
| De onde vem a imagem? | Fábrica: matéria-prima, linha, inspeção | Desenvolvimento de produto: cliente, equipe, melhoria |
| Quem responde? | Uma pessoa gerencia o produto de informação | A área que conhece o assunto |
| O que ela esquece? | Que o consumidor muda de ideia | Que publicar para os outros é trabalho extra |

As duas concordam no ponto que interessa aqui. Se o dado é produto, alguém prometeu algo a alguém. E promessa dá trabalho.

::: definicao Produto de dados, nesta aula
Um conjunto de dados é tratado como produto quando quatro coisas existem ao mesmo tempo: **alguém fora do time decide com ele**; há **promessas escritas** sobre ele, com medida e meta; **uma pessoa responde** pelo valor dele; e o **trabalho de manter as promessas** aparece na mesma lista que o trabalho de fazer coisas novas.
:::

A quarta condição é desta aula, e as outras três resumem as duas tradições. Ela serve de teste contra o batismo vazio. Em entrevistas com 15 profissionais, Bode e colegas ouviram que muitas empresas passaram a chamar todo conjunto de dados de produto, sem mudar nada na organização nem na técnica [@bode2024, p. 11]. Troque o nome da tabela e olhe a lista de trabalho. Se ela continua igual, só o nome mudou.

## A lista de trabalho decide o que existe
Uma lista de trabalho parece um lugar neutro, onde as tarefas esperam a vez. Ela faz mais que isso. O que está nela é discutido, estimado, defendido e cobrado. O que ficou fora acontece no tempo que sobra, ou não acontece.

A pesquisa sobre métodos ágeis conhece o efeito por outro nome. Requisito funcional é o que o sistema faz: "mostrar o turno". Requisito de qualidade é o quão bem ele faz: "às 7h, sem repetição". Behutiye e colegas mapearam 156 estudos sobre como times ágeis lidam com o segundo tipo. Nos 102 que relatavam dificuldades, as mais citadas foram a capacidade limitada do próprio método para tratar qualidade, a falta de tempo em ciclos curtos, a dificuldade de testar e o descuido puro [@behutiye2020, p. 15].

O motivo é quase mecânico. Uma história de usuário começa com "como pessoa do transporte, quero...". A frase tem um rosto e um pedido. Ninguém escreve "como pessoa da merenda, quero que continue chegando às 7h", porque a merenda nem sabe que isso está em risco. **A forma da lista favorece o que é novo e tem dono.** A promessa só entra se alguém criar uma porta para ela.

::: limite O que esse mapeamento mostra
Mapeamento sistemático conta e organiza o que foi publicado. Ele não mede com que frequência a qualidade é esquecida nas empresas, e a maior parte dos estudos trata de software em geral, e não de dados. A aplicação a tabelas é desta aula.
:::

## Um pão alimenta uma pessoa; um dado serve a todas ao mesmo tempo
Há uma explicação mais funda para o descuido, e ela vem da economia. Charles Jones e Christopher Tonetti partem de uma propriedade do dado: ele é **não rival**. O uso por uma pessoa não diminui o que sobra para as outras [@jones2020]. O pão entregue ao primeiro café não vai para o segundo. A tabela das 7h serve à merenda, ao transporte e à assistência sem gastar nada a mais.

Isso cria um ganho grande em compartilhar. Cria também um problema de contas, que dá para mostrar em três linhas.

::: teorema Quem cuida sozinho cuida de menos
Suponha que cuidar da tabela no nível $q$ custe $\tfrac{k}{2} q^2$ e que cada área $i$ ganhe $v_i\,q$. A área que publica, olhando só o próprio ganho $v_1$, escolhe $q_1 = v_1/k$. O melhor para o conjunto é $q^{*} = (v_1 + v_2 + \dots + v_n)/k$. Se alguma outra área ganha algo, $q_1 < q^{*}$.
:::

::: demonstracao
A área que publica maximiza $v_1 q - \frac{k}{2} q^2$. A derivada é $v_1 - kq$, que se anula em $q_1 = v_1/k$; a segunda derivada, $-k$, é negativa, e o ponto é um máximo. O conjunto maximiza $\left(\sum v_i\right) q - \frac{k}{2} q^2$, com máximo em $q^{*} = \sum v_i / k$. Como $v_i \ge 0$ e pelo menos um $v_i$ com $i \ge 2$ é positivo, $q^{*} > q_1$.
:::

Com quatro áreas que ganham o mesmo, quem publica sozinho para em **um quarto** do cuidado ideal. Ninguém precisa ser preguiçoso para isso acontecer. O mecanismo é o incentivo: o esforço é de um, e o proveito é de quatro.

No mercado, o preço levaria a informação até quem produz. Dentro de uma organização não há preço, e a lista de trabalho faz parte do papel dele. Escrever "a merenda depende disto às 7h" põe $v_2$ na conta de quem decide $q$. É para isso que o item existe.

O mesmo artigo guarda um aviso. Dado não rival e fácil de copiar também se espalha além do que as pessoas descritas aceitariam. O ganho de compartilhar e o risco para a privacidade nascem da mesma propriedade.

## Cinco tipos de trabalho, e só um deles sabe pedir
A aula curta separou pedidos, qualidade, mudanças de contrato, dívida técnica e obrigações. A tabela acrescenta o que decide se cada um aparece: quem fala por ele.

| Tipo | Exemplo na presença escolar | Quem fala por ele | De onde vem o aviso |
|---|---|---|---|
| Pedido novo | Coluna de turno | Keila, em voz alta | A própria pessoa |
| Promessa abaixo da meta | 90% dos dias até as 7h | Ninguém, até doer | Uma medida |
| Mudança de contrato | Retirar o campo "turma" | Quem quer mudar | A lista de quem usa |
| Dívida técnica | O programa que só Tainá entende | Quem mantém, com vergonha | Conversa e tempo gasto |
| Obrigação | Apagar o que passou do prazo de guarda | A lei, que não telefona | Um calendário |

Quatro dos cinco são mudos. Por isso cada um precisa de um **mecanismo** que o faça falar: medida, registro de uso, conversa marcada, calendário. A product owner que espera pedidos administra um quinto do trabalho.

```svg alt="Cinco tipos de trabalho em caixas. O pedido novo, com borda cheia, aparece por meio da própria pessoa. Promessa, mudança, dívida e obrigação, com borda tracejada, precisam de uma medida, uma lista, uma conversa e um calendário" legenda="Borda cheia: o trabalho tem voz. Borda tracejada: é mudo, e só entra na lista se existir o mecanismo da direita. Cubra os quatro de baixo com a mão e verá a lista de quem espera pedidos."
<svg viewBox="0 0 400 312" font-family="system-ui"><rect width="400" height="312" fill="#0f1419"/><text x="16" y="28" font-size="15" fill="#a9b7c6" text-anchor="start">tipo de trabalho</text><text x="384" y="28" font-size="15" fill="#a9b7c6" text-anchor="end">quem faz ele aparecer</text><rect x="14" y="42" width="178" height="38" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="26" y="67" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">Pedido novo</text><path d="M196 61H232" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" /><path d="M240 61l-10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M196 61H232"/></circle><text x="248" y="67" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">a própria pessoa</text><rect x="14" y="88" width="178" height="38" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="7 5"/><text x="26" y="113" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">Promessa</text><path d="M196 107H232" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" /><path d="M240 107l-10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="2.6999999999999997s" repeatCount="indefinite" path="M196 107H232"/></circle><text x="248" y="113" font-size="15" fill="#e6edf3" text-anchor="start">uma medida</text><rect x="14" y="134" width="178" height="38" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5" stroke-dasharray="7 5"/><text x="26" y="159" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">Mudança</text><path d="M196 153H232" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" /><path d="M240 153l-10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3.0s" repeatCount="indefinite" path="M196 153H232"/></circle><text x="248" y="159" font-size="15" fill="#e6edf3" text-anchor="start">a lista de quem usa</text><rect x="14" y="180" width="178" height="38" rx="8" fill="#17202c" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="7 5"/><text x="26" y="205" font-size="16" fill="#c084fc" text-anchor="start" font-weight="700">Dívida</text><path d="M196 199H232" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" /><path d="M240 199l-10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3.3s" repeatCount="indefinite" path="M196 199H232"/></circle><text x="248" y="205" font-size="15" fill="#e6edf3" text-anchor="start">conversa marcada</text><rect x="14" y="226" width="178" height="38" rx="8" fill="#17202c" stroke="#f472b6" stroke-width="2.5" stroke-dasharray="7 5"/><text x="26" y="251" font-size="16" fill="#f472b6" text-anchor="start" font-weight="700">Obrigação</text><path d="M196 245H232" fill="none" stroke="#94a3b8" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" /><path d="M240 245l-10 -6v12z" fill="#94a3b8"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="3.5999999999999996s" repeatCount="indefinite" path="M196 245H232"/></circle><text x="248" y="251" font-size="15" fill="#e6edf3" text-anchor="start">um calendário</text><text x="200" y="294" font-size="15" fill="#e6edf3" text-anchor="middle">Quatro dos cinco não sabem pedir.</text></svg>
```

## Três siglas, e o que muda quando a letra final é A
SLI é a medida, SLO é a meta e SLA é o acordo com consequência. O livro da equipe de confiabilidade do Google oferece um teste rápido para separar as duas últimas: pergunte o que acontece se a meta não for cumprida. Se não há consequência explícita, é um SLO, mesmo que todos digam SLA [@sreslo]. A aula [aula:slo] constrói a meta; aqui interessa que tipo de item ela gera.

Dentro de uma prefeitura ou de um banco, a consequência raramente é multa. Pode ser outra: a merenda ganha o direito de usar a contagem de ontem sem ser culpada pela sobra; o time suspende pedidos novos até recuperar o prazo; a chefe das duas áreas é avisada. Escreva a consequência que existe de verdade. Uma promessa sem consequência é uma intenção, e tudo bem, desde que quem depende dela saiba.

## Os vizinhos desta aula
| Pergunta | Onde está |
|---|---|
| Que trabalho entra na lista de um produto de dados? | Esta aula |
| Em que ordem, quando muitos pedem? | [aula:podatab] |
| Que forma e que regras o dado promete ter? | [aula:contrato] |
| Quem pode usar, quem decide o que existe, quem ordena? | [aula:donosdados3] |
| Quais são as partes de um produto de dados? | [aula:dataproduct] |
| Vale manter, mudar ou aposentar o produto? | [aula:revisaodados] |

# imagine
## A padaria sente o cheiro do pão queimado, e a tabela não tem cheiro
**Onde acerta.** O café não pede "entregue às sete" todo dia. Ele conta com isso, e a promessa só vira assunto quando falha. É a situação da merenda.

**Onde engana.** A dona da padaria vê os três cafés, sabe os nomes e recebe por entrega. Se um deles desistir, o caixa mostra. Uma tabela pode ter um quarto café que ninguém conhece, que copia os dados de madrugada e nunca se apresentou. E o pão queimado cheira. Uma tabela com metade das linhas tem exatamente a mesma aparência de uma tabela inteira.

**O que esconde.** Na história do pão, quem compra e quem come são quase a mesma pessoa. Na presença escolar, quem usa a tabela é a merenda, e quem almoça é uma criança que está **dentro** da tabela. Ela não é cliente, não pediu nada e é a mais afetada. Guarde essa diferença: a palavra "produto" não tem lugar para ela.

# preveja
## "Se faltasse alguma coisa, alguém notaria"
Esta é a previsão mais perigosa, porque é verdadeira quase sempre. Uma tabela que não chega é notada. Uma tabela que chega **incompleta** passa.

Em setembro de 2020, a autoridade de saúde da Inglaterra juntava os testes positivos de covid em planilhas. Uma delas atingiu o limite de linhas. O que passou do limite foi cortado, sem mensagem para quem lia. Ao todo, 15.841 casos deixaram de seguir a tempo para o rastreamento de contatos, cerca de 20% do período [@fetzer2021]. O número diário publicado continuou parecendo um número diário. A parte sobre o que dá errado conta o que isso custou.

Para o time de Rosa, a lição tem forma de item: **completude** precisa ser uma promessa medida. "Recebemos presença de 41 das 42 escolas" é uma frase que nenhuma consumidora consegue dizer sozinha, porque ela só vê o que chegou.

## "Mudar um nome não quebra nada importante"
Aqui a intuição de quem muda e a de quem sofre com a mudança são opostas, e as duas têm dado a favor.

Lina Ochoa e colegas examinaram 119.879 atualizações de bibliotecas Java e os programas que as usavam. A maior parte das mudanças incompatíveis tocava partes que **nenhum** cliente usava, e 7,9% dos clientes foram afetados [@ochoa2022, p. 2]. Quem publica tem razão em pensar que a maioria das mudanças passa sem dano.

Só que quem está nos 7,9% não recebe 7,9% do problema. Recebe o problema inteiro. Quando a mudança atinge o campo "turma", a cozinha da Vila Nova não fica 7,9% sem refeição. A conclusão útil fica no meio: **o tamanho da mudança não prevê o dano; o uso prevê.** Trocar cinquenta campos que ninguém lê é seguro. Trocar um campo lido às 7h é um incidente. E só sabe a diferença quem olhou o uso antes.

São bibliotecas de código aberto, com numeração de versões e ferramentas que acusam a incompatibilidade. Tabelas internas têm menos avisos. O número pode ser outro, e a lógica se mantém.

## "Os consumidores são as três áreas da reunião"
Peça a lista de quem usa uma tabela e você receberá a lista de quem **fala** com você. As pessoas insatisfeitas ou apressadas já resolveram a vida de outro modo.

Uma pesquisa do instituto TDWI com organizações que tinham planilhas paralelas ao armazém de dados perguntou de onde vinham os números delas. Mais da metade, 51%, era digitada ou importada à mão. Só 7% saíam das ferramentas oficiais de consulta. E a proibição, o remédio mais tentador, foi muito eficaz em 12% dos casos [@tdwi2008]. É um levantamento de 2008, de um instituto que vive de formação em dados, com quem já admitia ter o problema. Leia como pista.

A pista é boa. Cada planilha paralela é um consumidor que a lista esqueceu e, muitas vezes, uma promessa que faltou. Antes de combater a planilha, pergunte a quem a fez: "o que ela tem que a nossa tabela não tem?". A resposta costuma caber em um item.

## "Cuidar do dado é a parte pequena do trabalho"
Nithya Sambasivan e colegas entrevistaram 53 pessoas que constroem sistemas de inteligência artificial para saúde, crédito, conservação e outros temas sérios, na Índia, nos Estados Unidos e em países africanos. Para 92% delas, um problema de dado no começo tinha gerado uma cadeia de efeitos lá na frente; para 45,3%, duas ou mais no mesmo projeto [@sambasivan2021, p. 2 e 5]. As autoras descrevem essas cascatas como difíceis de ver, tardias e, em boa parte, evitáveis.

O título do artigo repete o que uma pessoa entrevistada disse: todo mundo quer o trabalho do modelo, e ninguém quer o do dado. Vale para a coluna nova e para o conserto das 7h. A coluna tem inauguração. O conserto tem ausência de telefonema. Se a organização só elogia inaugurações, a lista de trabalho vai refletir isso, por melhor que seja a product owner.

# rodar
## Cada produto publicado ocupa um pedaço do time para sempre
O time de Rosa tem quatro pessoas e uma tabela. Suponha que dê certo e peçam a segunda, a terceira, a décima. Quantas cabem?

Chame de $C$ as horas do time por quinzena, de $b$ as horas para construir um produto e de $m$ as horas por quinzena para manter as promessas de cada um que já existe. Se tudo o que não é manutenção vira construção, o número de produtos $n(t)$ obedece a

$$ b\,\frac{dn}{dt} = C - m\,n, \qquad n(0) = 0 $$

::: teorema Existe um teto, e ele não depende de quanto custa construir
A solução é $n(t) = \dfrac{C}{m}\left(1 - e^{-mt/b}\right)$. O número de produtos se aproxima de $C/m$ e nunca o ultrapassa.
:::

::: demonstracao
Escreva $u = C - m\,n$, as horas livres. Então $\frac{du}{dt} = -m \frac{dn}{dt} = -\frac{m}{b}\,u$, com $u(0) = C$. A solução é $u(t) = C e^{-mt/b}$. Voltando, $n = (C - u)/m = \frac{C}{m}(1 - e^{-mt/b})$. Como a exponencial é sempre positiva, $n(t) < C/m$ para todo $t$, e ela tende a zero, o que dá o limite.
:::

Ponha números inventados e plausíveis: $C = 240$ horas por quinzena, $b = 240$ e $m = 12$. O teto é de 20 produtos. O time chega a 10, metade do teto, em cerca de 14 quinzenas, porque $(b/m) \ln 2 = 13{,}9$. Depois de um ano, tem 14 ou 15 produtos e gasta 73% do tempo mantendo os que existem.

```svg alt="Gráfico de número de produtos ao longo de dois anos. A curva azul sobe depressa e se achata abaixo de uma linha amarela tracejada em 20 produtos. Em um ano há 14 a 15 produtos, com 73% do tempo gasto em manter" legenda="Conta do texto, com 240 horas por quinzena, 240 para construir e 12 para manter cada produto. A área vermelha é o tempo de manter, na mesma proporção. O que sobra até a linha amarela é o que resta para construir."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><path d="M44 210L56 195L69 181L81 169L93 157L106 147L118 138L130 129L142 122L155 115L167 109L179 103L192 98L204 94L216 89L229 86L241 82L253 79L266 76L278 74L290 72L302 70L315 68L327 66L339 65L352 63L364 62L364 210Z" fill="#fb8b8b" fill-opacity=".16"/><path d="M44 34V210H372" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><path d="M44 50H372" fill="none" stroke="#facc15" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="8 6"/><path d="M44 210L56 195L69 181L81 169L93 157L106 147L118 138L130 129L142 122L155 115L167 109L179 103L192 98L204 94L216 89L229 86L241 82L253 79L266 76L278 74L290 72L302 70L315 68L327 66L339 65L352 63L364 62" fill="none" stroke="#6aaeff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" /><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M44 210L56 195L69 181L81 169L93 157L106 147L118 138L130 129L142 122L155 115L167 109L179 103L192 98L204 94L216 89L229 86L241 82L253 79L266 76L278 74L290 72L302 70L315 68L327 66L339 65L352 63L364 62"/></circle><path d="M204.0 94V210" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="4 5"/><circle cx="204.0" cy="94" r="6" fill="#6aaeff"/><text x="372" y="40" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">teto: 20 produtos</text><text x="214.0" y="119.6" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">14 a 15 produtos</text><text x="214.0" y="143.6" font-size="15" fill="#fb8b8b" text-anchor="start" font-weight="700">73% é manter</text><text x="44" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="204.0" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">1 ano</text><text x="360" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">2 anos</text><text x="200" y="258" font-size="15" fill="#e6edf3" text-anchor="middle">A curva se achata, por mais rápido que se construa.</text></svg>
```

Repare no que está ausente do teto: $b$. Construir mais rápido faz o time chegar antes ao limite, e não o afasta. Só duas coisas mudam o teto. Uma é **baixar $m$**, com automação, menos promessas e menos dívida. A outra é **retirar produtos**, assunto de [aula:revisaodados].

A conta explica uma cena conhecida. No primeiro ano, a direção vê muitas entregas. No segundo, "o time ficou lento". O time não mudou. O trabalho mudo ocupou o lugar, e a lista feita só de pedidos não tinha como mostrar. Quem registra $m$ desde o primeiro produto consegue dizer, na hora certa: "o próximo cabe, e custará 12 horas por quinzena enquanto existir".

::: limite O que o modelo simplifica
Produtos têm custos diferentes, a manutenção cresce com a idade e com o número de consumidores, e times aprendem. A igualdade serve para a forma da curva, e não para prever o mês. O que ela mostra com segurança é o sentido: com $m > 0$ e sem retiradas, a construção acaba.
:::

## De onde saem os 95%?
A meta das 7h era de 95% dos dias. Por que não 90, ou 99? Costuma ser chute. Dá para tirar o número do custo.

O time pode começar o processamento mais cedo. Cada minuto de antecedência custa algo: alguém entra antes, ou a tabela sai sem as últimas correções da noite. Chame esse custo de $c$ por minuto, por dia. Um dia atrasado custa $K$ para quem depende. Suponha que o atraso além da hora habitual siga uma curva exponencial, com média de $\theta$ minutos. Com folga de $m$ minutos, a chance de estourar as 7h é $e^{-m/\theta}$. O custo médio por dia é

$$ G(m) = c\,m + K e^{-m/\theta} $$

::: demonstracao
A derivada é $G'(m) = c - \frac{K}{\theta} e^{-m/\theta}$, e a segunda derivada, $\frac{K}{\theta^2} e^{-m/\theta}$, é positiva. Há um mínimo só, onde $e^{-m/\theta} = c\,\theta / K$. A folga ideal é $m^{*} = \theta \ln\frac{K}{c\,\theta}$, e a chance de atraso que compensa aceitar é

$$ p^{*} = \frac{c\,\theta}{K} $$

Isso vale quando $c\,\theta < K$. Se não for o caso, a melhor folga é zero.
:::

Com números inventados: $\theta = 10$ minutos, R\$ 2 de custo $c$ por minuto e R\$ 400 de custo $K$ por dia atrasado, entre comida perdida e improviso. Então $p^{*} = 20/400 = 5\%$. A meta é 95%, com 30 minutos de folga. Se só a assistência usasse a tabela, com R\$ 80 por dia atrasado, a chance aceitável subiria para 25%, e uma meta de 75% seria suficiente.

A fórmula ensina três coisas que valem sem os números. A meta certa **depende de quem usa**: consumidor novo e mais sensível pode exigir meta nova. A meta de 100% só faria sentido com custo de atraso infinito. E a meta aumenta o trabalho com o **logaritmo** do dano, e não na mesma proporção: dobrar $K$ acrescenta 7 minutos de folga, e não 30.

O que ela não captura: a criança que come menos não tem preço em reais, e somar o prejuízo dela com o de uma rota de ônibus é uma decisão ética disfarçada de conta. Use $K$ para comparar opções dentro de um mesmo tipo de dano, e deixe o resto para a conversa.

## Quantos consumidores você não conhece?
Biólogas estimam quantos peixes há em um lago sem esvaziá-lo. Pegam alguns, marcam, soltam e pescam de novo. A proporção de marcados na segunda pesca revela o tamanho do lago. O mesmo raciocínio serve para achar o tamanho do que não se vê em engenharia: Briand e colegas o avaliaram para estimar defeitos que nenhuma pessoa revisora encontrou [@briand2000, p. 3].

Aqui, os peixes são os consumidores da tabela, e as duas redes são duas listas feitas de modo independente:

- **Lista A**, do registro de acessos do último mês: 12 nomes.
- **Lista B**, de uma pergunta feita a todas as áreas: 9 nomes.
- **Nas duas**: 6 nomes.

Você conhece $12 + 9 - 6 = 15$ consumidores. Se as listas forem independentes, a fração da lista B que caiu em A estima a fração de **todos** que caiu em A:

$$ \frac{6}{9} \approx \frac{12}{N} \quad\Longrightarrow\quad N \approx \frac{12 \times 9}{6} = 18 $$

Faltam cerca de três. Uma correção para amostras pequenas, somando 1 a cada termo, dá $13 \times 10 / 7 - 1 \approx 17{,}6$, quase o mesmo.

```svg alt="Dois círculos que se cruzam dentro de um retângulo tracejado. Só na lista A há 6 nomes, só na B há 3, nas duas há 6; fora dos círculos, cerca de 3 consumidores em nenhuma lista" legenda="O retângulo é o total de consumidores, que ninguém vê. Quanto menor o cruzamento amarelo, maior o número provável fora dos círculos. A estimativa supõe que uma rede não ajuda a outra."
<svg viewBox="0 0 400 278" font-family="system-ui"><rect width="400" height="278" fill="#0f1419"/><rect x="12" y="40" width="376" height="176" rx="14" fill="#17202c" stroke="#475569" stroke-width="2" stroke-dasharray="7 6"/><circle cx="140" cy="128" r="72" fill="#6aaeff" fill-opacity=".2" stroke="#6aaeff" stroke-width="2.5"/><circle cx="218" cy="128" r="62" fill="#34d399" fill-opacity=".2" stroke="#34d399" stroke-width="2.5"/><text x="108" y="136" font-size="24" fill="#e6edf3" text-anchor="middle" font-weight="700">6</text><text x="184" y="136" font-size="24" fill="#facc15" text-anchor="middle" font-weight="700">6</text><text x="246" y="136" font-size="24" fill="#e6edf3" text-anchor="middle" font-weight="700">3</text><text x="336" y="128" font-size="24" fill="#fb8b8b" text-anchor="middle" font-weight="700">~3</text><text x="336" y="152" font-size="15" fill="#fb8b8b" text-anchor="middle">em nenhuma</text><text x="84" y="30" font-size="15" fill="#6aaeff" text-anchor="middle" font-weight="700">lista A: 12 nomes</text><text x="248" y="30" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">lista B: 9 nomes</text><text x="200" y="240" font-size="15" fill="#facc15" text-anchor="middle">6 nomes caíram nas duas redes</text><text x="200" y="264" font-size="15" fill="#e6edf3" text-anchor="middle">15 conhecidos, cerca de 18 no total</text></svg>
```

::: limite A estimativa costuma errar para menos
O método supõe que todos têm a mesma chance de cair em cada rede e que uma rede não influencia a outra. Na prática, quem usa muito aparece no registro **e** responde à pergunta. Essa dependência infla o cruzamento e encolhe a estimativa. Briand e colegas também encontraram tendência a subestimar, e resultado ruim com poucas pessoas revisoras [@briand2000, p. 3]. Leia 18 como "pelo menos uns 18". Se as duas listas não têm quase nada em comum, o recado é outro: você conhece pouco, e nenhuma conta salva.
:::

O proveito prático é uma pergunta melhor para a reunião. Em vez de "esquecemos alguém?", que recebe silêncio, diga: "a conta sugere que faltam três; quem mais recebe esta tabela por e-mail?".

## Cinco minutos para um lado, dezoito horas para o outro
"Melhoria feita, levou cinco minutos", dizia o mural. A conta estava certa e incompleta. A economia tem um nome para isso: **externalidade**, o custo que uma decisão joga em quem não participou dela.

Compare os dois caminhos da troca de "turma" por "código da turma". As horas são inventadas.

| Caminho | Quem muda gasta | Quem usa gasta | Total |
|---|---|---|---|
| Trocar no mesmo dia, sem aviso | 5 minutos | 12 escolas com 1 hora de confusão cada, mais 6 horas da assistência refazendo visitas | cerca de 18 horas |
| Dois nomes por 60 dias, com aviso | 1 hora para publicar, 2 para avisar e ligar, 1 e meia de cuidado, meia para retirar | 1 hora em cada uma de duas áreas | 7 horas |

O segundo caminho custa sessenta vezes mais para o time e menos da metade para a cidade. Quem só enxerga a própria coluna escolhe o primeiro com a consciência tranquila.

Isso muda o papel da lista de trabalho. As cinco horas do time existiam desde o começo; a escolha era sobre quem pagaria a conta. Ao virar três itens, elas saem do bolso da cozinha e entram no orçamento de quem decide. É o mesmo raciocínio de quem obriga a fábrica a tratar a própria água.

Há um limite, e ele protege o time. Se a convivência custasse 40 horas para poupar 10 dos outros, o certo seria trocar de uma vez, **com aviso e ajuda**. A regra não é "sempre o caminho longo". A regra é somar as duas colunas antes de escolher.

## Sessenta dias são muito ou pouco?
A solução da aula deu 60 dias de convivência entre os dois nomes. O prazo parece uma característica da mudança. Ele depende do **número de consumidores**.

Suponha que cada área leve um tempo exponencial para trocar, com média de 20 dias. A chance de uma terminar em 60 dias é $1 - e^{-3} = 95\%$. Para que **todas** terminem, é preciso multiplicar.

| Consumidores | Todos prontos em 60 dias | Dias para 90% de chance de todos prontos |
|---|---|---|
| 1 | 95% | 46 |
| 2 | 90% | 59 |
| 5 | 77% | 77 |
| 10 | 60% | 91 |
| 20 | 36% | 105 |

Com as duas áreas da aula, 60 dias funcionam. Com vinte, a data chega e quase sempre alguém ainda usa o nome antigo. E a data fixa esconde isso: com 60 dias, a chance de sobrar alguém é de 10% com duas áreas, 40% com dez e 64% com vinte.

Por isso o aviso da aula pede **resposta**. A confirmação troca uma aposta por uma informação. O prazo serve para dar ritmo, e quem libera a retirada é a lista de confirmados, completa e datada. Se houver silêncio, o item seguinte não é "retirar". É "telefonar".

# linhas
## Uma promessa vira item quando dá para dizer que ele acabou
"Melhorar o horário da tabela" pode ficar na lista por um ano. Falta dizer quando está pronto. Este é o item das 7h, preenchido.

| Campo | Preenchido |
|---|---|
| Título | Presença pronta até as 7h: de 90% para 95% dos dias letivos |
| Quem depende e para quê | Merenda, às 7h: quantidade por turma. Transporte, às 7h: rotas da manhã |
| O que acontece hoje na falha | A cozinha usa a contagem anterior. Sobra ou falta comida |
| Medida | Hora em que a última escola ficou disponível, por dia letivo |
| Meta e período | 95% em 60 dias letivos seguidos, ou seja, até 3 atrasos |
| O que já se sabe da causa | Os 2 atrasos ocorreram em dias em que uma escola enviou depois das 6h30 |
| Primeiro passo | Publicar as escolas que chegaram e marcar a que falta |
| Pronto quando | A medida é calculada sozinha; a merenda sabe onde olhar; a causa principal foi tratada |
| O que fazer se falhar amanhã | Tainá avisa Anselmo às 6h50, com a lista das escolas que faltam |
| Rever | No fim de 60 dias letivos, ou se a merenda mudar de horário |

Três campos merecem atenção.

**O que acontece hoje na falha** traz a consumidora para dentro do item sem pedir que ela o defenda. É a frase que Rosa lê quando alguém pergunta por que a coluna nova vai esperar.

**Primeiro passo** mostra uma saída que a discussão "consertar ou não" escondia. A tabela pode sair às 7h com 41 escolas e um aviso, em vez de sair às 7h40 com 42. Para 41 cozinhas, isso é pontualidade perfeita. A promessa deixa de ser tudo ou nada.

**O que fazer se falhar amanhã** vale desde já, antes de qualquer conserto. É o plano para os dias ruins que a aula mencionou, e costuma ser a parte mais barata e mais bem recebida do item inteiro.

O último cuidado é o fim. Um item de promessa **termina** quando a causa foi tratada e a medida roda sozinha. A promessa continua para sempre e mora na página do produto, não na lista. Se voltar a cair, nasce um item novo. Sem essa separação, a lista se enche de promessas eternas, e ninguém distingue o que está quebrado do que está sendo vigiado.

## Quatro promessas de 95% deixam um dia ruim a cada cinco
Escrever promessas dá gosto, e a página do produto se enche delas. Antes, faça a conta que a consumidora vive. Se a tabela tem quatro promessas independentes, cada uma cumprida em 95% dos dias, a chance de um dia com **tudo** certo é

$$ 0{,}95^4 \approx 0{,}81 $$

Quase um dia em cada cinco tem algum problema. O painel mostra quatro indicadores verdes, todos na meta, e Anselmo diz que "essa tabela vive com defeito". Os dois estão certos. Eles medem coisas diferentes.

Isso leva a três decisões. A primeira é prometer pouco: o livro do Google aconselha ter o menor número de metas que cubra o que importa, e abandonar a que nunca ajudou a ganhar uma discussão de prioridade [@sreslo]. A segunda é medir também o **dia inteiro**, do ponto de vista de cada consumidora: "dias em que a merenda recebeu tudo certo". A terceira é cuidar da soma. Se as falhas acontecem juntas, no mesmo dia de queda de energia, o resultado melhora: no extremo, 95% dos dias são perfeitos. Falhas independentes incomodam mais dias. Falhas juntas incomodam menos dias, com mais força.

## A mudança de um campo são três itens, e o do meio é o que some
O conserto da aula tinha três etapas: publicar os dois nomes, avisar com data, retirar o antigo. Na lista, elas precisam ser três itens separados, porque terminam em épocas diferentes.

| Item | Pronto quando | Quem costuma esquecer |
|---|---|---|
| Publicar os dois | Uma conferência diária mostra os dois campos iguais em todas as linhas | A conferência; os dois campos começam a divergir |
| Avisar e acompanhar | Cada consumidor conhecido respondeu, com nome e data | O item inteiro; ele parece "só um e-mail" |
| Retirar | 30 dias sem nenhuma leitura do campo antigo, e a lista de respostas completa | A retirada; ficam dois nomes para sempre |

O terceiro esquecimento também tem preço. Dois campos com o mesmo sentido obrigam cada pessoa nova a descobrir qual vale. A convivência era um andaime. Andaime que fica vira parede.

O critério "30 dias sem leitura" exige que o uso de cada campo seja registrado. Se a sua plataforma só registra o acesso à tabela, escreva isso no item, e confie mais nas respostas que no silêncio. O registro também não vê a pessoa que copiou tudo para uma planilha em março e ainda a consulta.

## Quatro passos para seguir um dado até quem decide
Para saber quem avisar, é preciso saber por onde o dado passa. A tradição do MIT criou um desenho para isso, o mapa do produto de informação. Paul Lin o aplicou a medidas de pressão em poços de petróleo, em dissertação de mestrado, com um roteiro de quatro passos: traçar o caminho e desenhá-lo; marcar cada fronteira entre sistemas e entre organizações; escolher perguntas sobre qualidade; fazer as perguntas **em cada fronteira** e anotar [@lin2012, p. 2].

A escolha das fronteiras tem razão de ser. O grupo de Wang observa que a qualidade costuma se perder quando o dado passa de uma área para outra, mais do que dentro de uma delas [@wang2002, p. 3]. Na presença escolar, o caminho e as fronteiras seriam estes.

| Trecho | Fronteira | Pergunta a fazer |
|---|---|---|
| A professora marca a falta | Papel para sistema | "Saiu mais cedo" conta como presença? |
| A secretaria da escola envia | Escola para prefeitura | O que acontece quando a internet cai? |
| O time junta as 42 escolas | Sistema para tabela | Como se sabe que faltou uma? |
| A folha da merenda lê às 7h | Tabela para planilha | Quem fica sabendo se a leitura falhar? |
| A cozinha recebe um número | Planilha para pessoa | O número diz a que turma e a que hora se refere? |

Cada resposta "não sabemos" é candidata a item. O mapa cabe em uma folha e se faz em uma manhã, andando pelo caminho em vez de ler a documentação. Lin encontrou três problemas desse jeito, entre eles um no próprio número que identifica o poço [@lin2012, p. 2].

## O que observar o uso ensina, e o que o registro de uso revela demais
Bode e colegas recomendam que a organização observe o uso dos produtos de dados. Há dois ganhos. Quem publica vê o efeito do próprio trabalho, e isso dá argumento para pedir gente e tempo. E uma nota pública de qualidade muda comportamento: uma das pessoas entrevistadas contou que saber que o resultado seria relatado já era suficiente [@bode2024, p. 12-13].

O registro de uso responde a perguntas que nenhuma reunião responde: quais campos ninguém lê há 90 dias, que consumidor novo apareceu, a que horas a tabela é lida de verdade. Se todos leem às 9h, a promessa das 7h pode ser relaxada, e a lista perde um item. **Observar o uso também serve para prometer menos.**

O registro tem um lado delicado. Ele diz quem consultou o quê, e quando. Em uma tabela sobre crianças, essa vigilância é necessária: ver quem acessou protege as pessoas da tabela. Sobre as colegas de trabalho, ela pede limite. Use o registro por área e por programa para decidir sobre o produto. Não o use para comentar que alguém trabalha à noite. Diga às áreas que o registro existe e para que serve.

## A obrigação que não telefona: três artigos lidos com calma
A lista de Rosa precisa conter algo que ninguém pedirá. A tabela tem dados de crianças e adolescentes. A lei brasileira de proteção de dados, a LGPD, foi lida para esta aula no texto atualizado do portal da Câmara, em 28 de dezembro de 2026.

**Artigo 14.** O tratamento de dados de crianças e adolescentes deve ser feito no **melhor interesse** delas [@lgpd]. Não é uma formalidade de assinatura. É um critério de decisão que vale para cada pedido novo. Quando alguém pedir "a lista de quem falta muito, com endereço", a primeira pergunta passa a ser: isto serve à criança?

**Artigo 15.** O tratamento termina, entre outras hipóteses, quando a finalidade foi alcançada ou quando o dado deixou de ser necessário para ela [@lgpd]. A contagem de refeições de terça perde a finalidade na própria terça. A presença por aluno tem outros usos, com outros prazos.

**Artigo 16.** Depois do término, os dados são eliminados, com exceções: cumprir obrigação legal, estudo por órgão de pesquisa, transferência que respeite a lei e uso exclusivo de quem controla os dados, desde que anonimizados [@lgpd].

Traduzindo em itens: um que define o prazo de guarda **por finalidade**, com quem responde pela decisão jurídica; um que faz a eliminação acontecer sozinha; e um que confere, a cada semestre, se ela aconteceu também nas cópias. O terceiro é o que falta em quase toda lista. O prazo exato para registros escolares envolve normas de educação e de arquivo público que variam com a rede. Quem decide é a área jurídica junto com quem cuida da proteção de dados, e não o time de dados sozinho. A aula [aula:lgpd] apresenta a lei com mais espaço.

## Quem está fora já tem direito a uma promessa escrita
O serviço público brasileiro conhece a ideia desta aula, com outro nome. A Lei nº 13.460, de 2017, manda cada órgão publicar uma **Carta de Serviços ao Usuário**. Ela traz, no mínimo, o que é oferecido, o que se precisa apresentar, as etapas, o prazo máximo e onde reclamar. Deve detalhar também os compromissos e os padrões de qualidade [@lei13460, art. 7]. O órgão avalia, pelo menos uma vez por ano, a satisfação, o cumprimento dos prazos e as medidas de melhoria, e publica o resultado [@lei13460, art. 23].

A lei trata de quem usa o serviço público, e não da tabela que uma secretaria manda à outra. A aula toma emprestada a forma. Uma carta de meia página serve bem a um produto de dados interno: o que é, para que decisão serve, como pedir acesso, até que horas chega, o que fazemos quando falha, onde reclamar e quando avisamos mudanças. Duas perguntas da carta costumam faltar nas páginas técnicas: **onde reclamar** e **o que acontece com a reclamação**. Se a única resposta for "fale com a Tainá", a carta mostrou uma dívida.

## Um consumidor que a prefeitura não escolheu: a lei do Bolsa Família
A presença escolar real tem uma consumidora de peso. A lei que recriou o Bolsa Família condiciona a permanência no programa, entre outras coisas, à frequência mínima de 60% para crianças de 4 a 6 anos incompletos e de 75% para quem tem de 6 a 18 anos incompletos e não terminou a educação básica [@lei14601]. A norma que regula o acompanhamento prevê cinco registros por ano, um por bimestre [@portaria1058, art. 8].

Agora leia a consequência como quem mantém a tabela. O não cumprimento repercute no benefício **desde que o motivo registrado não esteja** entre os que a norma aceita, como falta de oferta do serviço ou questão de saúde [@portaria1058, art. 13 e 18]. Os efeitos são graduais: alerta no primeiro registro, bloqueio por um mês no segundo, suspensão por dois meses a partir do terceiro [@portaria1058, art. 15]. E cabe ao município registrar essas condições no sistema da educação ou da saúde [@portaria1058, art. 18].

Junte as três frases. Uma criança ficou internada por três semanas e a escola sabia. Se o campo **motivo** ficou em branco, o sistema recebe uma falta sem explicação. O campo que o time chamaria de opcional pode ser o que separa um mês com renda de um mês sem ela. A própria norma traz prazos, recurso e acompanhamento da família, e um campo vazio não decide tudo sozinho. Ainda assim, é difícil achar exemplo melhor de promessa muda. "Motivo preenchido em 98% das ausências longas" nunca seria pedido pela merenda, pelo transporte ou pela família, que nem sabe que o campo existe.

::: exemplo O item que sai desta leitura
**Título:** Motivo registrado nas ausências que põem a frequência abaixo do mínimo. **Quem depende:** famílias do programa; assistência social. **Medida:** fração dessas ausências com motivo válido, dez dias antes do fechamento do bimestre. **Primeiro passo:** lista por escola das ausências sem motivo, entregue a quem pode completá-la. **Cuidado:** motivo de saúde é dado sensível; a merenda não precisa vê-lo. A meta e os prazos são da aula; confirme os calendários oficiais do ano.
:::

O caso também mostra por que a palavra SLA não cabe em tudo. Há uma consequência pesada, e ela recai sobre quem **não** assinou nada.

# quebre
## O que custou uma tabela incompleta
Volte às planilhas da Inglaterra. Este é um dos raros casos em que alguém mediu, com método sério, o que aconteceu com quem estava na ponta.

O erro cortou casos por acidente, e por acidente atingiu algumas regiões muito mais que outras. Thiemo Fetzer e Thomas Graeber perceberam que isso equivalia a um experimento que ninguém teria coragem de fazer: sortear lugares para ficar sem rastreamento. Compararam 315 áreas, antes e depois. As mais e as menos atingidas vinham na mesma trajetória até o erro, e se separaram a partir dele [@fetzer2021].

Os casos rastreados a tempo se associaram a 63% menos infecções novas e 66% menos mortes ligadas à covid nas seis semanas seguintes, em comparação com os que se atrasaram. A estimativa é de cerca de 0,24 morte por caso encaminhado tarde. A fração de contatos alcançados em 24 horas caiu de perto de 80% para pouco mais de 60% [@fetzer2021]. São estimativas, com hipóteses que o artigo defende e testa. A direção resistiu às muitas verificações dos autores.

Três coisas nessa história interessam a uma lista de trabalho.

1. **A promessa quebrada foi a completude**, e ninguém a media. O prazo era cumprido: havia número todo dia.
2. **Quem sofreu não era consumidor.** As equipes de rastreamento usavam o dado. Quem adoeceu não sabia que ele existia.
3. **O conserto cabia em um item pequeno.** Comparar quantas linhas saíram com quantas chegaram é uma conferência antiga. Faltou alguém a quem coubesse fazê-la.

Não cabe zombar da planilha. Ela era a ponte entre um laboratório e um sistema, montada em meses de emergência. Pontes assim existem em toda organização. A pergunta é se a sua tem alguém contando o que atravessa.

## O consumidor que ninguém conhecia
No Reino Unido, o ministério da educação mantém uma base com a formação escolar de milhões de pessoas a partir dos 14 anos. Mais de 12 mil organizações podiam consultá-la para conferir qualificações. Uma delas, uma empresa de verificação de candidatos, passou a usá-la para outra coisa: ajudar sites de apostas a confirmar se clientes tinham 18 anos. O acesso durou de setembro de 2018 a janeiro de 2020, com mais de 20 mil buscas. O ministério soube pela imprensa. A autoridade de proteção de dados emitiu uma repreensão formal e disse que a multa teria sido de 10 milhões de libras, não fosse a nova política para órgãos públicos [@hunton2022]. O relato que lemos é de um escritório de advocacia; o documento da autoridade não abriu para nós.

Tecnicamente, o produto funcionava. Estava no ar, respondia rápido, e o dado era correto. Nenhuma das metas da aula acusaria problema. O que faltou foi um tipo de trabalho sem glamour: rever quem tem acesso, para quê, e estranhar um padrão de uso.

Leia ao lado da conta dos peixes. Descobrir consumidores tem duas razões, e elas puxam em sentidos opostos. Uma é **proteger quem usa** de uma mudança sem aviso. A outra é **proteger quem está no dado** de um uso indevido. A mesma lista atende às duas, e por isso merece um item que se repete: "a cada seis meses, confirmar com cada consumidor se ainda usa e para qual finalidade; retirar o acesso de quem não responder, com aviso". Quem pode autorizar o uso é assunto de [aula:donosdados3].

## Quando a promessa é cumprida bem demais
O livro de confiabilidade do Google conta uma história que parece piada. Um serviço interno quase nunca falhava. Por isso, outros times passaram a depender dele como se fosse impossível falhar. Quando falhava, tudo caía junto. A solução foi estranha: se o trimestre ia bem demais, a equipe **desligava o serviço de propósito**, por um tempo controlado, para que as dependências descuidadas aparecessem enquanto eram novas [@sreslo].

A tabela de Rosa promete 95%. Suponha que passe um ano chegando às 6h todos os dias. A cozinha adianta o preparo para as 6h15, sem contar a ninguém. A promessa escrita continua sendo 7h, e a promessa **real** virou 6h. No primeiro dia às 6h50, haverá uma crise, e o time dirá, com razão e sem utilidade, que cumpriu o combinado.

Ninguém sugere atrasar a merenda para dar uma lição. A tradução possível é mais gentil: a cada trimestre, compare o prometido com o entregue. Se a folga é grande e constante, converse. Ou a promessa sobe, com o trabalho que isso exige, ou a cozinha fica sabendo que está usando uma cortesia. A aula previa essa revisão. O caso mostra por que ela não é burocracia.

## Quando a obrigação e a promessa se chocam: os microdados do Inep
Um caso brasileiro reúne quase tudo desta aula: consumidores de fora, mudança de contrato, obrigação legal e dado de estudantes.

O Inep, instituto federal de pesquisas educacionais, publicava havia anos os microdados do Censo Escolar e do Enem, com uma linha por estudante e sem nome. Pesquisadoras, jornalistas e governos dependiam deles. Em 22 de fevereiro de 2022, o instituto explicou em nota que os arquivos estavam sendo reestruturados para impedir a identificação de pessoas, por causa da LGPD. As bases históricas saíram do ar, e o novo formato vinha com muito menos detalhe [@cgu2022, item 3]. Um estudo encomendado à UFMG tinha analisado a privacidade nos censos e serviu de base à decisão.

Trinta e três entidades publicaram um posicionamento contra, falando em retrocesso e em prejuízo às pesquisas [@cgu2022, item 3.4]. Repare quem são: consumidores que o produto tinha, e que souberam da mudança depois.

A Controladoria-Geral da União analisou o caso. Não negou que a privacidade importe. Criticou o **caminho**: no caso do Enem, a nota do instituto não apontava evidência de risco significativo às pessoas, nem havia pesado o interesse público. Recomendou que as bases já publicadas continuassem no formato de sempre até que essa avaliação fosse feita e fundamentada, e listou medidas intermediárias, como registro de acesso, termo de responsabilidade e técnicas de anonimização [@cgu2022, itens 7.7, 8.1.3 e 9]. Em outubro de 2025, a Justiça Federal determinou que o Inep divulgasse os microdados com anonimização que preservasse a utilidade, em 180 dias. Cabia recurso [@mpf2025]. Não apuramos o que veio depois.

Quem tinha razão? As duas preocupações eram legítimas. Uma linha por estudante, combinada com outras bases, pode revelar alguém. E sem as linhas não se vê, por exemplo, como raça e renda se cruzam no resultado de uma prova. O que o caso ensina é sobre a **lista**:

- A obrigação estava prevista desde 2018, quando a lei foi publicada. Como item, com prazo, ela teria competido por atenção durante anos, e não em uma semana.
- Entre publicar tudo e retirar tudo existiam passos: conviver com os dois formatos, dar acesso controlado à pesquisa, avisar com data.
- Os consumidores eram conhecidos. Trinta e três deles sabiam assinar uma carta.

A leitura em três pontos é desta aula, feita de fora e com documentos de um dos lados da discussão, o de quem fiscaliza.

## "Tiveram que brigar com todos os outros itens da lista"
A solução desta aula é pôr tudo em uma lista só. É preciso ouvir quem tentou.

Nas entrevistas de Bode e colegas, uma das dificuldades mais citadas foi a passagem da responsabilidade para as áreas. Uma pessoa descreveu a cena: publicar dados para os outros teve de disputar espaço com todos os itens da lista da área, e o time não via valor naquilo [@bode2024, p. 11]. As áreas muitas vezes não recebiam nada pelo esforço que beneficiava outras, e o deixavam para depois.

Isso atinge a aula em cheio. **Tornar o trabalho visível não o torna importante.** Na lista, a promessa à merenda aparece ao lado da coluna que a própria chefe pediu. Aparecer ajuda a perder às claras, que já é melhor que perder no escuro. Ainda assim, é perder.

Os autores sugerem três respostas: gente dedicada ao produto de dados, mesmo que em time menor; uma unidade que cruza as áreas e ajuda a priorizar; e o uso à vista de todos [@bode2024, p. 12-13]. São recomendações tiradas de 15 entrevistas, boa parte com experiência nas primeiras fases da adoção. Falta estudo que compare organizações com e sem cada medida.

::: debate Uma lista só, ou uma cota reservada?
**Lista única.** Todo trabalho compete pelo mesmo tempo, às claras. A product owner responde pela troca. Ninguém esconde manutenção.

**Cota reservada.** O que é urgente e pedido sempre ganha do que é importante e mudo. Separar uma fatia fixa protege a promessa do humor da reunião.

**Onde cada uma tem razão.** A lista única serve quando quem ordena tem autoridade sobre as duas pontas e olha para as medidas. A cota serve quando quem pede é mais forte que quem ordena. A decisão da aula mistura as duas: lista única, com espaço reservado para o que está abaixo da meta. Como organizar essas camadas, e com que limites, está em [aula:podatab].
:::

## A cozinha com o dado certo ainda pode jogar comida fora
Convém baixar a expectativa sobre o que a tabela das 7h consegue. Joyce de Moura, em dissertação na Universidade de Brasília, pesou o desperdício em 13 escolas públicas do Distrito Federal, por 130 dias de preparo no turno da manhã. Foram para o lixo 1.801 quilos, 29% de tudo o que se produziu. Em 92% dos dias, a classificação foi ruim ou muito ruim [@moura2023].

É tentador concluir: "com presença em dia, isso acaba". O estudo não diz isso. A sobra depende também do cardápio, do tamanho da porção, do gosto, do calor, do lanche trazido de casa. A contagem de alunos é uma entre muitas causas possíveis, e o resumo não separa quanto cabe a cada uma.

A consequência para a lista é um campo que quase ninguém preenche: **que decisão muda, e o que mais precisa acontecer para o resultado mudar?** Se Anselmo recebe o número às 7h e o arroz já foi para a panela às 6h40, a promessa cumprida não serve para nada. Pergunte pela panela antes de prometer o horário. O produto de dados responde por chegar a tempo e certo. Não responde sozinho pelo prato, e não deve prometer isso para conseguir verba.

## Quem digita também está na cadeia
As duas pontas esquecidas de um produto de dados são quem está no dado e quem o **produz**.

Nívia da Silva, em dissertação na UFMG, descreve como a presença do Bolsa Família era registrada em Belo Horizonte na época do estudo. Formulários iam às escolas para serem preenchidos com percentuais, motivos e transferências; voltavam à coordenação; na rede pública, os secretários escolares lançavam no sistema, com prazos rigorosos. Uma parte das crianças ficava como "não localizada", sem escola conhecida, e fora do acompanhamento [@silva2015, p. 28-29].

Cada melhoria pedida por um consumidor pode cair ali. "Queremos presença por aula, e não por dia" é uma coluna para quem lê e cinco marcações a mais por turma para quem ensina. Na lista, o pedido aparece com o nome do transporte e o valor para as rotas. O custo da professora não aparece, porque ela não estava na reunião. Sambasivan e colegas lembram estudos com profissionais de saúde da linha de frente na Índia em que o trabalho com dados era invisível e muito mal pago, somado a todas as outras tarefas [@sambasivan2021, p. 3].

Acrescente ao modelo de item uma linha: **quem vai digitar, medir ou marcar a mais, e quanto tempo**. Se a resposta for "ninguém", confira duas vezes.

## A promessa que mostra quem falhou
Às seis e meia, Marcílio, dono da fábrica de gelo, liga para Dália. Ela é a product owner da tabela de desembarque de pescado de uma associação fictícia de cinco portos. "Mandei gelo para 9 toneladas no porto Norte. Chegaram 23. Joguei peixe fora." A tabela dizia 9 porque a contagem da tarde não tinha subido.

A tabela promete estar completa em 95% dos dias. Dália abre a medida dos últimos 60.

| Porto | Dias completos | Taxa |
|---|---|---|
| Sul, Baía, Farol e Ilha | 58, 59, 57 e 60 | de 95% a 100% |
| Norte | 37 | 62% |
| Todos juntos | 271 de 300 | 90% |

O item que ela quer pôr no backlog parece inocente: publicar a completude **por porto**, na página que Marcílio, as cooperativas e a diretoria abrem toda manhã. Ela escreve a Eurico, que chefia o porto Norte, por cortesia. Ele responde em um minuto: "se isso sair, você acaba comigo".

**O que Eurico não disse na mensagem.** A balança do Norte quebra desde março. Ele pediu a troca duas vezes, e a verba foi para o píer da Baía. A contagem é feita à mão por uma pessoa, depois do turno. E há boatos de que um porto será fechado. O número é verdadeiro, e ele tem razão em temer o que farão com ele.

**O que Dália também sabe.** Marcílio perde dinheiro toda semana por causa de um dado que ela assina. A média de 90%, que está na página há um ano, esconde o Norte e ainda põe uma suspeita leve sobre os outros quatro. Foi ela que escolheu mostrar a média, para evitar justamente esta conversa.

**Tornar público ajuda?** A pergunta tem décadas de estudo na saúde. Hibbard, Stockard e Tusler compararam, no estado americano de Wisconsin, hospitais com o desempenho divulgado ao público e hospitais que só receberam o relatório em particular. Divulgar pareceu estimular ações de melhoria justamente nas áreas de nota baixa [@hibbard2003]. É o argumento de Dália. Uma revisão Cochrane de 2018, porém, reuniu 12 estudos e concluiu, com certeza baixa, que a divulgação pode fazer pouca ou nenhuma diferença no desempenho de quem é avaliado. Alguns resultados de pacientes podem melhorar um pouco, e a base não chega para orientar decisões [@metcalfe2018]. Dos dois, lemos os resumos, e hospital não é porto. Leve a dúvida para a mesa: **o número à vista move quem tem como agir.** Eurico não tem como comprar uma balança, e a vergonha não pesa peixe.

Então o item mudou de forma antes de entrar na lista. Dália descartou duas versões. Publicar no dia seguinte seria a mais rápida e protegeria Marcílio. Eurico passaria a completar a contagem no chute, e a tabela ficaria verde e errada. Mostrar a taxa a Eurico em particular, e a mais ninguém, preservaria a relação. Marcílio continuaria comprando gelo para um peixe que não conhece.

O que entrou no backlog foram três itens, nesta ordem:

1. **Avisar hoje quem se machuca.** A linha do Norte aparece com "contagem parcial até 18h", a partir de amanhã. Marcílio telefona antes de mandar o gelo.
2. **Levar a causa a quem pode pagar.** Uma folha para Socorro, a diretora: 23 dias incompletos, dois pedidos de balança, o gelo perdido. Eurico assina junto e fala primeiro.
3. **Publicar por porto em 30 dias**, os cinco, cada um com uma linha de causa escrita pelo próprio porto. A data vale com ou sem balança nova.

O terceiro item é o que dói. Eurico pediu que a data dependesse da balança, e Dália disse não: outra promessa sem prazo devolveria o prejuízo a Marcílio. Os dois ficaram sem se falar por uma semana. No dia da publicação, a linha do Norte dizia "71%; balança trocada no dia 22". Um conselheiro leu só o 71%.

::: exercicio A linha que expõe um colega
Uma promessa do seu produto de dados falha por causa de uma área só. Escreva: (a) o item do backlog que protege, amanhã, quem usa o dado; (b) a mensagem à pessoa que chefia a área, antes de qualquer publicação; (c) a linha de causa que você aceitaria que ela escrevesse, e uma que você recusaria.
:::
::: solucao
(a) "Marcar a linha da área como parcial, com a hora em que fecha. Pronto quando a pessoa que decide com ela disser que viu." (b) "A sua área aparece com 62%, e a média escondia isso, por escolha minha. Quero publicar por área no dia 30. Antes, preciso entender a causa e levar com você o que não depende de você. Posso passar aí na terça?" (c) Aceitaria "contagem manual desde março; pedido de balança em 4 de abril e 9 de junho". Recusaria "erro da equipe da tarde", que troca a causa por gente.

**Correção, de 0 a 5.** O primeiro item protege quem usa sem esperar o acordo (1). A mensagem chega antes, com o número e a data (1). Reconhece a própria parte na demora (1). Separa o que a área controla do que ela não controla (1). A linha de causa aceita é verificável, e a recusada culpa pessoas (1).
:::

**Um degrau acima.** Quem é principal repara que escolher a média já foi uma decisão política, tomada em silêncio pela equipe de dados. Socorro, a diretora, tem uma leitura mais dura à disposição. Os dois pedidos de balança pararam na mesa dela, e ela só os viu como despesa, porque ninguém os ligou ao gelo. E o boato sobre fechar um porto saiu de uma pergunta que ela fez e não explicou. Enquanto um número ruim puder decidir quem fecha, todo porto terá um bom motivo para mandar números bons.

## O dado chegou, e ninguém fez nada com ele
O defeito mais triste não está na tabela. Maria das Graças Santiago analisou, em dissertação na UFBA, os relatórios de frequência e de acompanhamento de crianças de uma escola pública de Salvador que descumpriam a condição do Bolsa Família. Os documentos registravam motivos, inclusive problemas coletivos que dificultavam o acesso à escola. As ações de acompanhamento das famílias eram raríssimas [@santiago2017].

É uma escola, e lemos o resumo. A cena serve de alerta. O produto de dados cumpria a promessa: o motivo estava lá. Do outro lado, a equipe da assistência não tinha braços para agir. Melhorar a tabela nesse ponto seria polir a janela de uma sala vazia.

Quando um consumidor não usa o que pediu, há três hipóteses, e só uma é do time de dados. O dado não serve. O dado serve, e falta gente para agir. Ou o dado nunca foi para agir, e sim para prestar contas. A pergunta que as separa é: "conte a última vez que esta tabela mudou o que você ia fazer". Se não houver uma última vez, o item certo pode ser conversar com quem dirige a área, ou retirar a promessa.

## A palavra "produto" não tem lugar para a criança
Chamar de cliente quem usa o dado corrigiu um defeito antigo. Trouxe outro. Em um mercado, produto, cliente e fornecedor cobrem quase tudo. Aqui sobra a pessoa **descrita** pela tabela.

A lógica de produto manda crescer: mais consumidores, mais usos, mais campos, satisfação maior. A proteção de dados manda o contrário: menos campos, usos declarados, prazo para acabar. As duas são legítimas, e a tensão não se resolve com uma frase. Ela pede que a pessoa descrita tenha **representação** na lista. Algumas formas, propostas por esta aula:

- Todo pedido novo traz a linha "o que muda para quem está na tabela".
- O indicador de sucesso inclui algo que diminui: campos retirados, acessos encerrados, cópias eliminadas.
- Alguém da escola ou do conselho escolar participa da revisão anual, com linguagem que se entenda.
- Um pedido pode ser recusado por fazer mal, ainda que o cliente fique insatisfeito.

O teste é imaginar a mãe de uma aluna lendo a lista de trabalho inteira. Se algum item precisa ser explicado com desculpas, ele merece outra conversa.

## Quando não tratar como produto
- **Quando ninguém de fora decide com o dado.** Um cálculo intermediário do próprio time não precisa de promessa. Dê a ele um comentário e siga.
- **Quando o uso é uma vez só.** Uma análise para uma reunião merece capricho e data, e não meta mensal.
- **Quando o time não consegue manter.** Prometer às 7h com uma pessoa só, sem substituta, é criar uma promessa que tira férias. Publique "sem garantia de horário", em letras grandes.
- **Quando a promessa certa é parar.** Se a melhor decisão para as pessoas descritas é não ter aquela tabela, a lista de melhorias é a lista errada.

# agora
## Uma tarde para pôr as promessas na lista
Um roteiro de três horas para um produto que já existe. Os tempos são sugestão da aula.

1. **Uma semana antes: duas listas.** Peça o registro de acessos do último mês. À parte, pergunte às áreas quem usa a tabela. Não mostre uma lista a quem faz a outra.
2. **Contar os consumidores (20 min).** Cruze as duas. Calcule a estimativa. Escreva os nomes que faltam descobrir como um item.
3. **Uma frase por consumidor (40 min).** "Às ___, eu decido ___ com isto. Se não vier, eu ___." Quem não consegue completar talvez não precise da promessa.
4. **Escrever as promessas (40 min).** No máximo quatro por produto. Inclua completude. Para cada uma: medida, meta, período, e o que acontece se falhar.
5. **Medir com o que há (20 min).** Vinte dias contados à mão valem mais que um painel no trimestre que vem.
6. **Passar pelos cinco tipos (30 min).** Pedido, promessa abaixo, mudança, dívida, obrigação. Pelo menos um candidato de cada. Se um tipo ficar vazio, desconfie.
7. **Escrever a linha de quem não está na sala (15 min).** Quem está na tabela, quem digita, quem cuida da lei.
8. **Dizer a cada área o que esperar (15 min).** Inclusive o que vai demorar.

O primeiro resultado é quase sempre incômodo: a lista cresce. Ela não cresceu. O trabalho já existia, e agora tem nome.

## Exercícios
::: exercicio 1. Quem fala por este item?
Classifique cada situação em um dos cinco tipos e escreva o mecanismo que a faria aparecer sem ninguém reclamar. (a) A tabela de vacinas traz 3% de datas no futuro. (b) O programa roda em uma versão que deixará de ser mantida em junho. (c) O financeiro quer o valor em centavos. (d) Os currículos recebidos em 2021 continuam guardados. (e) Vamos trocar "bairro" por código oficial.
:::

::: solucao
(a) Promessa abaixo da meta, ou promessa que falta escrever; uma conferência diária com contagem. (b) Dívida técnica; um calendário de fim de suporte, revisto a cada trimestre. (c) Pedido novo; já tem voz. Repare que ele pode esconder uma mudança de contrato, se o campo atual for substituído em vez de acrescentado. (d) Obrigação; uma regra de guarda com data e alguém que confere. (e) Mudança de contrato; a lista de quem usa "bairro", campo por campo.

Ponto extra para quem notou que (a) e (e) têm relação com pessoas: uma data de vacina errada pode negar uma dose, e trocar bairro por código pode tornar mais fácil localizar alguém.
:::

::: exercicio 2. O teto do time
Um time tem 160 horas por quinzena. Construir um produto custa 80 horas e manter cada um custa 10 por quinzena. Hoje há 12 produtos. (a) Qual é o teto? (b) Quanto tempo leva o próximo? (c) O time pode gastar as horas livres de uma quinzena automatizando conferências, e o custo cai para 8 horas por produto. O que muda?
:::

::: solucao
(a) $160/10 = 16$ produtos. (b) Sobram $160 - 120 = 40$ horas. O próximo leva 2 quinzenas, e não meia, que é o que a conta de 80 em 160 faria supor. (c) O teto vai a $160/8 = 20$. As horas livres passam a $160 - 96 = 64$, e o próximo leva 1,25 quinzena.

Com a automação primeiro, o próximo produto fica pronto em 2,25 quinzenas em vez de 2. O investimento de 40 horas devolve 24 em cada quinzena seguinte e se paga em menos de duas. É um item sem dono na lista: pertence ao tipo dívida, e perde sempre se a pergunta for "quem pediu?".
:::

::: exercicio 3. A meta de um consumidor a mais
O atraso além do habitual tem média de 15 minutos, e cada minuto de folga custa R\$ 3 por dia. Um dia atrasado custa R\$ 900 à merenda. (a) Que chance de atraso compensa aceitar, e com que folga? (b) A assistência entra, com custo de R\$ 450. O que muda? (c) O resultado autoriza dizer "a meta deve ser 97%"?
:::

::: solucao
(a) $p^{*} = 15 \times 3/900 = 5\%$. Folga: $15 \ln 20 \approx 45$ minutos. (b) $K = 1.350$; $p^{*} = 45/1350 \approx 3{,}3\%$; folga de $15 \ln 30 \approx 51$ minutos. O dano cresceu 50% e a folga cresceu 6 minutos.

(c) Não sozinho. A conta sugere uma meta perto de 97% **se** a curva exponencial descrever os atrasos ruins, se os custos dos dois dias somarem e se eles estiverem certos. Os atrasos grandes, que mais importam, costumam ser mais frequentes que a exponencial prevê: uma queda de energia não segue a curva dos dias comuns. Use o resultado para mostrar que a resposta mal se move com o custo, e verifique a curva com o histórico.
:::

::: exercicio 4. O prazo cresce com o logaritmo
Cada consumidor troca o campo em um tempo exponencial de média $\tau$, de modo independente. Mostre que o prazo $T_n$ para que todos os $n$ terminem com probabilidade $q$ é $T_n = -\tau \ln(1 - q^{1/n})$ e que, para $n$ grande, ele cresce como $\tau \ln n$. Compare com $n = 40$, $\tau = 20$ e $q = 0{,}9$. O que isso diz sobre a política de "sempre 60 dias"?
:::

::: solucao
A chance de um terminar até $T$ é $1 - e^{-T/\tau}$. Pela independência, a de todos é $(1 - e^{-T/\tau})^n$. Igualando a $q$: $1 - e^{-T/\tau} = q^{1/n}$, logo $T_n = -\tau \ln(1 - q^{1/n})$.

Para $n$ grande, $q^{1/n} = e^{(\ln q)/n} \approx 1 + (\ln q)/n$. Então $1 - q^{1/n} \approx \ln(1/q)/n$ e $T_n \approx \tau \ln n - \tau \ln \ln (1/q)$. O segundo termo não depende de $n$. $\blacksquare$

Com os números, a fórmula exata e a aproximação dão 119 dias. Em 60 dias, a chance de todos os 40 estarem prontos é de 13%. A política de prazo único é generosa com um produto de dois consumidores e quase certa de falhar com quarenta. O crescimento é lento, e isso é boa notícia: dobrar os consumidores acrescenta $\tau \ln 2$, cerca de 14 dias. A hipótese mais fraca é a independência. Se todos esperam a mesma pessoa voltar de férias, o prazo certo é o das férias dela.
:::

::: exercicio 5. Por que as redes subestimam
Sejam $N$ consumidores, $a$ deles na lista A e $b$ na lista B, com $m$ nas duas. (a) Mostre que, se estar em B não depende de estar em A, $N \approx ab/m$. (b) Suponha que quem está em A tenha chance **maior** de estar em B que os demais. Mostre que a estimativa fica abaixo de $N$. (c) Proponha duas redes que se atrapalhem menos.
:::

::: solucao
(a) A fração de B entre quem está em A é $m/a$. Sem dependência, ela estima a fração de B entre todos, $b/N$. Igualando, $N \approx ab/m$. (b) Agora $m/a$ tende a ser maior que $b/N$. Então $m > ab/N$ e, invertendo, $ab/m < N$. $\blacksquare$

(c) As duas redes precisam falhar por motivos diferentes. O registro de acessos perde quem recebe por e-mail; a pergunta às áreas perde programas esquecidos. Outra rede possível: pedir a quem recebe **relatórios** a origem dos números, partindo do papel e não da tabela. E uma quarta, mais barulhenta: avisar que a tabela terá uma interrupção programada, com data e canal para reclamar. Não faça a interrupção sem aviso em um dado de que alguém depende para comer.
:::

::: exercicio 6. O pedido que parece inocente
O transporte pede: "incluir o endereço das alunas e dos alunos na tabela de presença, para ajustar as paradas". Escreva a resposta como item, com a linha de quem está na tabela, e proponha uma alternativa.
:::

::: solucao
**Necessidade:** escolher paradas perto de onde as pessoas moram. **O que muda para quem está na tabela:** todas as áreas que leem a presença passariam a ver onde cada criança mora e quando ela não está na escola. Juntos, os dois campos dizem quando uma casa está sem adulto ou uma criança está fora do lugar esperado. **Alternativa:** a área que guarda os endereços calcula, uma vez por semestre, quantas crianças moram a menos de 400 metros de cada parada possível, e entrega só a contagem, sem grupos muito pequenos. **Pronto quando:** o transporte recebe a contagem, e nenhum endereço entrou na tabela. **Quem precisa opinar:** quem cuida da proteção de dados.

A resposta "não pode, por causa da lei" encerraria a conversa e deixaria a parada no lugar errado. O bom item atende à decisão com o menor dado possível.
:::

## Um caso de qualificação: os ônibus que ninguém via
::: exercicio 7. A tabela de lotação
Uma cidade fictícia publica a **lotação dos ônibus** por linha e hora. O time tem 5 pessoas e 300 horas por quinzena. Mantém 4 produtos, com 45 horas de cuidado para cada um. As metas da tabela: arquivo entregue até as 5h em 99% dos dias; medido, 99,3%. A lista de trabalho tem estes candidatos:

1. O planejamento quer previsão de lotação para o dia seguinte (120 horas). A secretária apoia.
2. O campo "linha" passará a código novo em 60 dias; o anúncio já foi feito no mural do time.
3. Os registros guardam o número do cartão de cada passageira e passageiro há quatro anos. O jurídico, em agosto, recomendou definir prazo de guarda. Nada foi feito.
4. Uma estagiária notou que 6% dos ônibus não enviam lotação. Quase todos são das linhas da periferia sul, com veículos mais velhos.
5. O programa principal só é entendido por Ivo, que tem férias em três semanas.

Fatos adicionais. O registro de acessos mostra 20 consumidores; uma consulta às áreas trouxe 14; 7 estão nas duas listas. O planejamento usa a tabela para cortar horários em linhas vazias. Na próxima quinzena há uma reunião para decidir cortes na zona sul.

Escreva a lista da próxima quinzena, com ordem, horas e justificativa. Diga o que responder à secretária, o que fazer com o item 2 e o que a meta de 99,3% está escondendo.
:::

::: solucao
**Horas.** A manutenção leva 180. Sobram 120, exatamente o tamanho da previsão. Quem pôs a previsão primeiro gastou tudo.

**O que a meta esconde.** Ela mede a entrega do **arquivo**. O arquivo chega, e 6% dos ônibus não estão nele. Pior: a falha não é ao acaso. Se a lotação ausente for lida como baixa, a periferia sul parece vazia, e a reunião vai cortar horários de quem já viaja nos veículos mais velhos. Não é uma questão de 6%. É a decisão da próxima quinzena tomada sobre um buraco. Falta a promessa de completude **por região**.

**Ordem defensável.** *Primeiro*, item 4, em duas partes: hoje, avisar ao planejamento por escrito que a zona sul está subcontada e pedir que os cortes esperem (4 horas); depois, marcar os ônibus sem dado como "sem informação", e nunca como zero, e publicar a cobertura por linha (cerca de 30 horas). *Segundo*, item 5: duas semanas de trabalho em dupla com Ivo, antes das férias (30 horas). *Terceiro*, começar o item 3: levantar que finalidade exige o número do cartão, por quanto tempo, e levar a proposta ao jurídico (20 horas). *Quarto*, o item 2 replanejado (20 horas). Total de 104, com 16 de folga. Outra ordem entre o segundo e o terceiro é aceitável com bom argumento.

**Item 2.** O mural do time não é aviso. São 27 consumidores conhecidos, e a estimativa é $20 \times 14/7 = 40$: faltam uns 13, provavelmente mais. Com 40, e trocas de 20 dias em média, a chance de todos estarem prontos em 60 dias é de 13%. Publique os dois campos, procure os desconhecidos e troque a data fixa por retirada após confirmação e 30 dias sem leitura.

**À secretária.** "A previsão é possível e leva uma quinzena inteira. Antes dela, há um problema na base: os ônibus da zona sul estão sumindo da conta, e a previsão herdaria o erro. Proponho corrigir isso agora e começar a previsão na quinzena seguinte. Peço também que os cortes na zona sul esperem esse número." A resposta liga o pedido dela ao item mudo, em vez de opor os dois.

**Critérios de correção.** Excelente: percebe que a falha não é ao acaso e que a decisão é iminente; age antes da reunião; separa arquivo entregue de dado completo; estima os consumidores desconhecidos e diz o limite da estimativa; trata o número do cartão como obrigação com finalidade e prazo; cuida das férias de Ivo sem tratá-lo como risco a eliminar. Bom: acerta quatro. Insuficiente: põe a previsão primeiro por causa de quem pediu, ou comemora os 99,3%.
:::

## Uma pesquisa pequena e viável
**Pergunta.** Escrever as promessas na mesma lista dos pedidos muda a parte do tempo que elas recebem?

**Método.** De 6 a 10 times de dados, seguidos por seis meses. Nos dois primeiros, só se observa. Depois, times sorteados passam a registrar as promessas abaixo da meta como itens; os outros entram dois meses mais tarde. Cada time é comparado consigo mesmo e, no mesmo mês, com os que ainda não mudaram.

**Dado.** Todos os itens concluídos, classificados nos cinco tipos por duas pessoas que não sabem a fase do time. Horas por tipo, em faixas. Três promessas por time, medidas por programa e não por relato. Uma entrevista curta com dois consumidores por time, no começo e no fim.

**Análise.** Fração do tempo em trabalho mudo e fração de promessas cumpridas, com intervalo de confiança que respeite o agrupamento por time. O plano é publicado antes.

**Ameaças.** Nomear um tipo muda a classificação: o mesmo trabalho pode migrar de "suporte" para "promessa" sem que nada mude, e por isso as horas contam mais que os itens. Times voluntários já se importam com o assunto. E seis meses podem ser pouco para o cumprimento reagir.

**Ética.** Nenhum dado por pessoa, nenhuma comparação entre times entregue às chefias, e devolução dos resultados aos consumidores entrevistados.

# lembrar
## O que se sustenta hoje, e com que força
| Afirmação | Força | De onde vem |
|---|---|---|
| Dado incompleto pode causar dano grave sem parecer errado | Alta, para o caso estudado | Experimento natural com 315 áreas |
| Requisito de qualidade é descuidado em times ágeis | Média | Mapeamento de 156 estudos, sem medir frequência |
| Publicar para outras áreas perde a disputa na lista | Média | Entrevistas com 15 profissionais |
| A manutenção impõe um teto ao número de produtos | Certa, dentro do modelo | Demonstração |
| Pôr promessas na lista aumenta o cumprimento | Desconhecida | Não encontramos estudo que meça |
| Os cinco tipos cobrem o trabalho de um produto de dados | Não testada | Divisão desta aula |

A quinta linha é a tese da aula. Ela é razoável, vem de um mecanismo claro e não foi medida. Trate-a como a melhor aposta disponível, e anote o que acontece no seu time.

## O contrato automático resolve?
Há uma resposta técnica para quase tudo aqui: escrever as promessas em um arquivo que as máquinas leem, e barrar a mudança que quebra alguém. É o assunto de [aula:contrato], e avançou muito.

::: debate Até onde vai a automação
**A favor.** Uma conferência que roda sozinha não cansa e não esquece. Ela teria acusado o corte de linhas na mesma manhã. Transforma a promessa em algo que falha alto.

**Contra.** O contrato só confere o que alguém pensou em escrever. "Motivo em branco" passa em qualquer conferência de formato. A máquina também não sabe que a panela vai ao fogo às 6h40, nem que a zona sul está subcontada.

**A posição desta aula.** Automatize a medida e a trava. Não automatize a pergunta "quem decide o quê com isto?". A conversa descobre a promessa, e o contrato a vigia. Foidl e colegas examinaram 100 problemas de dados em projetos abertos, e um terço vinha de tipo de dado incorreto [@foidl2024, p. 12]: é muito trabalho que a máquina pode tirar das pessoas, e está longe de ser tudo.
:::

## Três perguntas em aberto
**1. O que faz uma área cuidar de um dado que só serve às outras?** Bode e colegas mostram a dificuldade e sugerem visibilidade e dedicação [@bode2024, p. 11-13], sem comparar alternativas. *Como investigar:* em uma mesma organização, sortear produtos para receber um relatório mensal de quem os usou e para quê, e medir o tempo dedicado e as promessas cumpridas. *Ameaça:* o relatório pode virar disputa por audiência, com promessas fáceis.

**2. Quanto dano fazem as mudanças em tabelas internas?** O número de 7,9% é de bibliotecas de código [@ochoa2022, p. 2]. Não encontramos, nesta busca, um equivalente para tabelas dentro de organizações. *Como investigar:* a história das tabelas e das consultas de um repositório de transformações, contando que consultas falham ou **mudam de resultado em silêncio** depois de cada alteração. *Ameaça:* repositórios públicos são mais cuidados que os privados.

**3. Como representar quem está no dado?** A literatura de malha de dados que Goedegebuure e colegas reuniram descreve com detalhe quem produz e quem consome [@goedegebuure2024, p. 7-9]. A pessoa descrita aparece sobretudo como assunto de regra e de acesso, na leitura desta aula. *Como investigar:* oficinas com famílias e equipes escolares revendo uma lista de trabalho real, comparando o que cada grupo recusaria. *Ameaça:* a participação vira enfeite se nenhum item puder ser barrado.

## O que faria esta aula mudar de conclusão
- Um estudo em que times com lista só de pedidos cumprissem as promessas tão bem quanto os que as registram.
- Evidência de que a lista única piora a promessa, porque a expõe a quem pede mais alto, e de que uma cota fixa funciona melhor em condições parecidas.
- Dados mostrando que consumidores internos avisam cedo e bem quando algo falha. Boa parte da aula supõe que não.
- Um custo de manutenção que caísse para perto de zero com automação. O teto subiria tanto que deixaria de importar.

## Para guardar
Só um dos cinco tipos de trabalho sabe pedir. Dê voz aos outros quatro: uma medida, um registro de uso, uma conversa marcada, um calendário. Prometa a completude antes de prometer a hora. Conte os consumidores com duas redes e desconfie do resultado. O tamanho da mudança não prevê o dano; o uso prevê. E escreva, em cada item, a linha de quem está na tabela e não está na sala.

Na próxima segunda-feira, abra a sua lista e procure a promessa mais antiga que ela não menciona. **Quem descobriria primeiro se ela falhasse amanhã, e como?**
