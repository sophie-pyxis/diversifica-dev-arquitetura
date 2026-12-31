# ideia
## Um mapa responde junto a duas perguntas que costumam ser feitas em salas diferentes
Na primeira passada, cada peça da Feira da Serra ganhou um lugar no quadro. Esse lugar diz duas coisas. A altura responde "de que isto depende?". A distância da esquerda responde "o quanto o mercado já resolveu isto?". A primeira pergunta costuma ficar com quem desenha sistemas. A segunda, com quem compra. O mapa obriga as duas a caberem na mesma folha.

Vale escrever a ideia com precisão, porque a linguagem do método é solta. A definição abaixo é desta aula, e não de Simon Wardley.

::: definicao Mapa de Wardley, em forma compacta
Um mapa é formado por quatro coisas. Uma **âncora**: quem usa, com sua necessidade. Um conjunto de **peças**. Uma relação **precisa de** entre elas, sem ciclos, que parte da âncora. E uma função que dá a cada peça um **estágio** da lista ordenada gênese, sob medida, produto, commodity. A altura no desenho precisa respeitar a relação: se A precisa de B, A fica acima de B.
:::

Repare no que a definição garante e no que deixa livre. Ela garante que ninguém pode pôr o mapa digital acima da hora de chegada. Ela não diz a que altura exata cada um fica, nem quão longe um estágio está do outro. Quem lê distância em centímetros em um mapa desses está lendo mais do que foi escrito.

Pavel Hruby e Jesper Kiehn chegaram a uma observação parecida ao comparar os mapas com uma ontologia de negócios. O significado das peças não é especificado formalmente: para Wardley elas são atividades, práticas, dados e conhecimento, e outras pessoas da comunidade falam em capacidades. A relação entre elas é descrita de modo informal, com a palavra "precisa" [@hruby2021, p. 3]. Eles notam ainda que o alto do mapa quase sempre mostra um produto ou serviço, e não a necessidade em si [@hruby2021, p. 5]. O "aviso na hora certa" da feira é um exemplo: a necessidade verdadeira é não perder a manhã esperando em casa.

## O método nasceu de uma empresa de fotos e de uma dúvida sobre inovação
Wardley conta a origem no próprio livro, que é aberto. O primeiro mapa foi feito em 2005, para um serviço de fotos pela internet que ele dirigia. Ele o refinou em discussões com um colega, James Duncan, e escreve que, se há um coinventor, é ele [@wardley2018, cap. 2].

O eixo horizontal veio depois, da junção de três leituras. De um estudo sobre difusão, ele tirou que uma tecnologia amadurece por muitas versões melhoradas. De Paul Strassmann, que o gasto com tecnologia não anda junto com o valor criado, porque tecnologia é um monte de coisas diferentes. De Nicholas Carr, que aquilo que se torna comum perde valor como diferença [@wardley2018, cap. 7].

O artigo de Carr, de 2003, merece um parágrafo, porque é a tese econômica por baixo do eixo. Ele fala de tecnologias de infraestrutura: abrem vantagem para quem chega cedo e, quando ficam disponíveis e baratas, viram insumo. Continuam essenciais para a sociedade e deixam de distinguir uma empresa de outra [@carr2003]. O texto gerou uma discussão enorme. Uma resposta possível, e que o mapa tenta guardar, é que a peça pode ser igual para todo mundo e a combinação não. Peças comuns ficam à direita, e o que é próprio aparece no caminho entre elas.

## Evolução não é adoção, nem idade, nem maturidade da sua equipe
Quatro ideias vizinhas usam curvas e estágios parecidos. Trocar uma pela outra é o tropeço mais comum de quem começa.

| Ideia | O que muda ao longo da curva | A pergunta | Exemplo na feira |
|---|---|---|---|
| Difusão | Quantas pessoas adotaram **uma** novidade | Quem já usa? | Metade das bancas aceita o aplicativo |
| Evolução (Wardley) | Quão comum e quão bem definida é a **atividade** | O mercado já sabe fazer isto do mesmo jeito? | Pagar por aproximação |
| Maturidade de processo | Quão bem **a sua organização** executa | Nós fazemos isto direito? | A equipe confere o estoque todo dia |
| Idade | Há quanto tempo existe aqui | Desde quando? | A planilha de 14 anos |

Wardley separa a primeira da segunda com uma imagem útil: a evolução de uma atividade é feita de **muitas ondas** de difusão, uma para cada versão melhorada, em mercados de tamanhos diferentes [@wardley2018, cap. 7]. O telefone de disco se difundiu. O sem fio se difundiu. O celular se difundiu. A atividade "falar com quem está longe" evoluiu por baixo de todos eles.

```svg alt="Três curvas em S, uma depois da outra e cada vez mais altas: telefone de disco, sem fio e celular. Embaixo delas, uma seta amarela contínua representa a atividade de falar à distância" legenda="Cada curva colorida é a difusão de uma versão. A seta amarela é a evolução da atividade, que passa por baixo de todas. Alturas ilustrativas, sem dados."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M30 30V236H390" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><polyline points="40 234 45 234 50 234 55 233 60 233 65 233 70 232 75 231 80 230 85 229 90 226 95 223 100 220 105 215 110 210 115 204 120 198 125 193 130 188 135 185 140 182 145 179 150 178 155 177 160 176 165 175 170 175 175 175 180 174 185 174 190 174" stroke="#6aaeff" stroke-width="3.5" fill="none"/><polyline points="120 234 125 234 130 233 135 233 140 232 145 232 150 231 155 229 160 227 165 224 170 221 175 215 180 209 185 201 190 191 195 182 200 172 205 162 210 154 215 148 220 142 225 139 230 136 235 134 240 132 245 131 250 131 255 130 260 130 265 129 270 129" stroke="#34d399" stroke-width="3.5" fill="none"/><polyline points="200 233 205 233 210 233 215 232 220 232 225 231 230 229 235 227 240 224 245 219 250 213 255 205 260 194 265 182 270 167 275 152 280 136 285 121 290 109 295 98 300 90 305 84 310 79 315 76 320 74 325 72 330 71 335 71 340 70 345 70 350 70" stroke="#f472b6" stroke-width="3.5" fill="none"/><text x="114" y="164" font-size="15" text-anchor="middle" fill="#6aaeff">de disco</text><text x="200" y="120" font-size="15" text-anchor="middle" fill="#34d399">sem fio</text><text x="300" y="60" font-size="15" text-anchor="middle" fill="#f472b6">celular</text><path d="M40 262H372" stroke="#facc15" stroke-width="4"/><path d="M388 262l-16-7v14z" fill="#facc15"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="5s" repeatCount="indefinite" path="M40 262H380"/></circle><text x="38" y="22" font-size="15" text-anchor="start" fill="#a9b7c6">pessoas que adotaram</text><text x="210" y="288" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">a atividade: falar à distância</text></svg>
```

A terceira linha da tabela engana gente experiente. Uma equipe pode ser excelente em manter um servidor próprio. Isso não puxa o servidor para a esquerda nem para a direita: diz que a equipe trata bem uma peça que o mercado já padronizou.

A pesquisa sobre inovação tem um parente mais antigo desse eixo, o **projeto dominante**: a forma de fazer em torno da qual um setor converge. Johann Peter Murmann e Koen Frenken revisaram essa literatura e encontraram interpretações variadas até sobre pontos básicos, como o mecanismo que causa a convergência e o nível em que ela acontece. A proposta deles é tratar um produto como uma hierarquia de partes, com ciclos em cada nível [@murmann2006]. A recomendação combina com a do mapa: quando a discussão sobre uma peça não termina, convém ver se há mais de uma peça ali dentro [@wardley2018, cap. 2].

## A antropologia já tinha dito que mercadoria é uma fase, e com volta
Uma disciplina distante chegou antes a uma ideia parecida. Em 1986, o antropólogo Igor Kopytoff propôs olhar para as coisas como quem escreve uma biografia. Para a economia, mercadoria é um item que tem uso e tem preço, e a existência dele não pede explicação. Para Kopytoff, virar mercadoria é também um processo **cultural**: alguém precisa marcar a coisa como o tipo de coisa que se vende. O mesmo objeto pode ser mercadoria em um momento e não em outro, e pode sê-lo para uma pessoa e não para a vizinha [@kopytoff1986].

A diferença para Wardley é grande e útil. No mapa, a peça tem **um** estágio, o do mercado, e anda em uma direção. Na biografia, a condição depende de quem olha e pode voltar atrás. Um móvel comum de fábrica, comprado em série, vira a mesa em que a avó ensinou a ler, e deixa de estar à venda.

Na tecnologia, isso aparece menos poético e bem real. Um programa comum, comprado pronto, recebe dez anos de ajustes, relatórios e atalhos da equipe. O mercado continua chamando de produto. Para quem trabalha ali, virou peça única. O mapa dirá "commodity, troque". A conta da troca dirá outra coisa. As duas leituras são verdadeiras, e a ficha de evidência precisa das duas: o estágio **no mercado** e o quanto a peça ficou singular **aqui**. Esta transferência da antropologia para sistemas é da aula.

## Fazer ou comprar já tinha uma teoria, e ela olha para outro lugar
O mapa costuma ser usado para decidir entre construir e contratar. Ronald Coase abriu essa pergunta em 1937, e a teoria dominante não fala em estágios. Fala em **custos de transação**: o custo de achar parceiro, negociar, acompanhar e adaptar o contrato quando algo muda [@crook2013, p. 63].

Oliver Williamson propôs que três características empurram uma atividade para dentro da organização: a **especificidade** do que se investe, a incerteza e a frequência [@crook2013, p. 63]. Um ativo é específico quando vale muito nesta relação e pouco fora dela. Uma caminhonete se vende para qualquer pessoa. Um programa que só conhece as ladeiras da Serra, não.

Compare os dois eixos. Evolução pergunta sobre o **mercado**. Especificidade pergunta sobre a **relação**. Muitas vezes andam juntas. Elas se separam nos casos que doem, e adiante você verá um deles, medido por uma autoridade de concorrência.

Uma segunda tradição pergunta o que se perde ao contratar. Charles Fine e Daniel Whitney, do MIT, distinguem depender de fornecedor por **capacidade** e por **conhecimento**. No primeiro caso, você saberia fazer e escolheu não fazer. No segundo, não saberia [@fine1996, p. 15]. O nome "contratar" cobre as duas situações, e elas têm riscos diferentes. Para os autores, a habilidade principal a manter dentro de casa é a de escolher quais habilidades manter [@fine1996, p. 2].

| Tradição | Pergunta que decide | O que empurra para construir | O que ela não vê |
|---|---|---|---|
| Mapa de Wardley | O mercado já padronizou? | Peça nova ou própria | Contrato, saída, poder do fornecedor |
| Custos de transação | Quanto custa depender deste parceiro? | Investimento específico, incerteza sobre o comportamento | Que a peça vai mudar de estágio |
| Competências (Fine e Whitney) | O que deixo de saber fazer? | Conhecimento que liga as partes | Preço e prazo |

A última coluna é a razão de esta aula não ficar em uma tradição só. Ela é uma leitura da aula.

Os vizinhos fazem outras partes do trabalho. A linguagem de desenho com regras formais está em [aula:archimate]. O que a organização faz, sem dizer como, está em [aula:mapacap]. A decisão sobre sistemas que já existem está em [aula:racional]. Graham McLeod, que propôs unir os mapas à arquitetura corporativa, registra que nenhum dos grandes quadros da área os incorpora formalmente [@mcleod2025, p. 1].

# imagine
## A barraca acerta no esforço e esconde o contrato
A barraca acerta no essencial: o esforço de domingo deve ir para o que só a família faz. A lona e a luz ficam com quem faz há décadas.

A analogia esconde três coisas. A primeira é a **saída**. Trocar de fornecedor de lona custa uma tarde. Trocar de fornecedor de um sistema em que estão anos de dados pode custar um ano. A lona é comum **e** substituível. Nem tudo que é comum é substituível.

A segunda é o **aprendizado**. Quem sempre compra a lona ainda sabe dizer se ela é boa: olha, puxa, molha. Quem sempre contrata a previsão de chegada pode deixar de saber avaliar uma previsão. É a diferença entre depender por capacidade e depender por conhecimento.

A terceira é o **tempo**. O tempero da família parece próprio para sempre. Um dia, uma indústria vende um pote quase igual, e o caderno perde metade do valor. O mapa existe para essa conversa, e a história da barraca, contada em um só domingo, não a mostra.

# preveja
## A gente posiciona o que faz, e não o que o mercado faz
O primeiro erro de previsão está descrito no livro de Wardley: posicionar a peça por como **você a trata**, e não por como ela deveria ser tratada. O exemplo dele é a empresa que constrói o próprio sistema de relacionamento com clientes, embora quase todo o setor já use um. O bolo de limão da casa de chá sofre do mesmo mal: o rótulo "caseiro" conta como ele é vendido, e não o quanto ele é comum [@wardley2018, cap. 2].

O segundo erro é ler o eixo como uma nota. Direita parece "bom" e esquerda parece "atrasado". Não é isso: gênese e commodity são situações com riscos diferentes. Um artigo de 2024 para estudantes de medicina, um dos poucos trabalhos publicados em revista sobre o método, mostra como se escorrega aí. As autorias comparam duas formas de conseguir um estágio e põem o correio eletrônico **menos** evoluído que uma rede social profissional, por ter resultados incertos e ser menos padronizado [@kay2024, p. 51]. Como peça de mercado, o correio eletrônico é das coisas mais padronizadas que existem. O que era incerto ali era a chance de alguém responder. São duas peças, e o mapa mostrou uma. Esta crítica é da aula; o mesmo artigo reconhece que posicionar é subjetivo.

O terceiro erro é a média. Com notas 1, 1 e 3, a tentação é escrever 1,67 e desenhar a peça "quase em produto". Os números são nomes de estágios em ordem. Se a gente os chamasse de 0, 1, 2 e 10, nada no mercado mudaria, e a média mudaria muito. A próxima parte prova por que a leitura do meio não sofre desse mal.

## Prever a direção é um pouco mais seguro que prever a data
Há uma quarta previsão, a mais tentadora: "em dois anos isso vira commodity". Wardley é claro ao dizer que a curva dele não tem eixo de tempo. Ela permite antecipar **o que** acontece se a peça sobreviver, e não **quando** [@wardley2018, cap. 7]. Dois capítulos depois, ele tenta estimar também o quando, com outros sinais, e chama isso de trapacear um pouco [@wardley2018, cap. 9]. A parte *Quebre de propósito* volta a esse calendário.

Quem estudou datas com dados mostra por que a cautela é boa. Doyne Farmer e François Lafond reuniram séries históricas de custo de 53 tecnologias e descreveram a distribuição dos erros de previsão. O ritmo de queda varia muito de uma tecnologia para outra, e a previsão honesta é uma faixa que se alarga com o horizonte, e não um número [@farmer2015, p. 1-2]. A lição serve para a reunião: quem disser "em dois anos" deve ser convidado a dizer com que chance.

# rodar
## A leitura do meio sobrevive a qualquer troca de números, e a média não
A regra 2 do caso proíbe a média. Aqui está o motivo, com prova. S. S. Stevens, em 1946, propôs classificar escalas pelo que continua verdadeiro quando se trocam os números. Em uma escala **ordinal**, só a ordem importa, e qualquer transformação que a preserve descreve a mesma coisa. Ele lista a mediana entre as estatísticas adequadas a essa escala e a média entre as que pedem intervalos iguais [@stevens1946, p. 678].

::: teorema A mediana respeita a escala ordinal
Seja $n$ ímpar, $x_1,\dots,x_n$ leituras em uma escala ordenada e $f$ uma função estritamente crescente. Então $\text{med}(f(x_1),\dots,f(x_n)) = f(\text{med}(x_1,\dots,x_n))$. Para a média, a igualdade falha em geral, e até a ordem entre duas peças pode se inverter.
:::

::: demonstracao Por ordenação, e por contraexemplo
Ordene as leituras: $x_{(1)} \le \dots \le x_{(n)}$. Como $f$ é crescente, $f(x_{(1)}) \le \dots \le f(x_{(n)})$. A lista transformada já está ordenada, e o termo do meio, na posição $(n+1)/2$, é $f$ do termo do meio original. Isso prova a primeira parte.

Para a média, tome a peça A com leituras 1, 1, 3 e a peça B com 2, 2, 2. As médias são $5/3$ e $2$: B parece mais evoluída. Troque os números por $f(0)=0$, $f(1)=1$, $f(2)=2$, $f(3)=10$, que preserva a ordem. As médias viram $4$ e $2$: agora A parece mais evoluída. Nenhum fato do mercado mudou. As medianas dizem o mesmo nas duas escalas: A em 1, B em 2.
:::

A consequência prática é modesta e firme. Um mapa feito com médias pode mudar de conclusão porque alguém trocou a numeração. Com a leitura do meio, não. Stevens também reconhece que usar média em escala ordinal rende bons resultados em muitas situações, e pede cautela em vez de proibir [@stevens1946, p. 679]. Aqui a cautela sai de graça.

## Antes da posição, meça o quanto as pessoas concordam
A mediana resume. Ela não diz se havia acordo: 0, 1 e 3 têm a mesma leitura do meio que 1, 1 e 1. O próprio livro avisa que essa etapa costuma ser a principal causa de discussão no grupo [@wardley2018, cap. 2]. Existe uma medida feita para isso, o alfa de Krippendorff, que aceita várias pessoas avaliando e dados ordinais [@hayes2007, p. 5].

A lógica cabe em uma linha. Compare a discordância **dentro** de cada peça com a que haveria se as notas fossem embaralhadas entre as peças:

$$ \alpha = 1 - \frac{D_{\text{dentro}}}{D_{\text{ao acaso}}} $$

Valor 1 é acordo perfeito. Zero é o que o acaso daria. A tabela tem cinco peças, três do caso e duas novas, com notas inventadas.

| Peça | Leituras | Distância entre a maior e a menor |
|---|---|---|
| Envio de mensagem | 3, 3, 3 | 0 |
| Mapa digital | 3, 2, 2 | 1 |
| Hora de chegada | 1, 2, 1 | 1 |
| Cadastro | 3, 1, 2 | 2 |
| Pagamento | 3, 3, 2 | 1 |

A conta cabe em uma folha. São 15 notas: três notas 1, cinco notas 2 e sete notas 3. Nesta medida, a distância entre duas notas depende de quantas notas há no caminho. Some as notas de uma ponta à outra, tire metade das duas pontas e eleve ao quadrado:

- **De 1 a 2:** $3 + 5 - (3 + 5)/2 = 4$, e $4^2 = 16$.
- **De 2 a 3:** $5 + 7 - (5 + 7)/2 = 6$, e $6^2 = 36$.
- **De 1 a 3:** $3 + 5 + 7 - (3 + 7)/2 = 10$, e $10^2 = 100$.

**Dentro das peças** há 15 pares, três por peça. As somas são 0 para mensagem, 72 para o mapa, 32 para a hora de chegada, 152 para o cadastro e 72 para o pagamento. O total é 328, e a média, $328/15 \approx 21{,}9$.

**Ao acaso**, as 15 notas formam 105 pares. São $3 \cdot 5 = 15$ pares de 1 com 2, $5 \cdot 7 = 35$ pares de 2 com 3 e $3 \cdot 7 = 21$ pares de 1 com 3. O total é $15 \cdot 16 + 35 \cdot 36 + 21 \cdot 100 = 3.600$, e a média, $3.600/105 \approx 34{,}3$.

$$ \alpha = 1 - \frac{21{,}9}{34{,}3} \approx 0{,}36 $$

O acordo é 0,36, baixo. Na pesquisa com codificação de textos, as autorias da medida usam 0,80 como exemplo de exigência alta e 0,70 como exigência relaxada [@hayes2007, p. 7]. Um mapa de reunião não precisa de rigor de pesquisa. Precisa mostrar **onde** a discussão está. A distância por peça faz isso: o cadastro foi de 1 a 3. Sem ele, o alfa sobe para 0,55, conta que você pode refazer riscando a linha e contando as 12 notas que sobram. Provavelmente "cadastro" são duas peças: guardar nomes e endereços, que muitos vendem, e saber quem prefere o portão dos fundos, que ninguém vende.

A medida só faz sentido se cada pessoa avaliar **sozinha** antes de falar. Depois que a gerente disse "isto é commodity", três notas iguais medem hierarquia, e não mercado.

## A altura certa é a do caminho mais longo
O desafio da primeira passada conta passos a partir da pessoa. No caso, cada peça tinha um só caminho até o alto. Em um mapa maior, aparecem dois, e aí o jeito de contar importa.

Suponha que a pessoa também abra o mapa digital direto, para ver a rua. Agora ele está a **um** passo pelo caminho curto e a **três** pelo caminho que passa por aviso e hora de chegada. Se você usar o curto, o mapa digital sobe para a mesma altura do aviso e fica **acima** da hora de chegada, que depende dele. O desenho passa a mentir sobre quem precisa de quem.

::: teorema O caminho mais longo nunca inverte uma dependência
Em uma cadeia sem ciclos, seja $L(x)$ o número de passos do caminho mais longo da âncora até $x$. Se A precisa de B, então $L(B) \ge L(A) + 1$. Para o caminho mais curto, a afirmação é falsa.
:::

::: demonstracao Um passo a mais, e um contraexemplo
Tome o caminho mais longo até A, com $L(A)$ passos. Como A precisa de B, dá para acrescentar o passo de A a B. B não estava nesse caminho, porque isso formaria um ciclo. O resultado é um caminho até B com $L(A)+1$ passos, e o mais longo até B tem pelo menos esse tamanho.

Para o caminho curto, o exemplo da feira é o contraexemplo: hora de chegada fica a 2 passos, o mapa digital a 1, e a primeira precisa do segundo.
:::

A regra é útil para quem automatiza o desenho a partir de um catálogo de sistemas. Ela também lembra que altura não é importância. O mapa digital fica embaixo porque sustenta outras peças, e não porque valha menos.

## Quanto vale procurar antes de construir?
A regra 1 manda buscar evidência quando há menos de três leituras. Duas semanas de busca custam dinheiro. Quando elas se pagam? Mais uma vez, os números são inventados.

Construir a previsão de sobras custa 60 mil. Existe uma chance $p$ de alguém já vender algo que serve. Nesse caso, construir seria jogar os 60 mil fora. A busca custa 6 mil e, se o produto existe, o encontra 80% das vezes. Buscar compensa quando o desperdício evitado passa do custo:

$$ p \cdot 0{,}8 \cdot 60 > 6 \quad\Longleftrightarrow\quad p > 12{,}5\% $$

Quem acha que há mais de uma chance em oito de a ideia já existir deveria procurar. É um limite baixo, e a tendência de quem se apaixonou pela ideia é achar que está abaixo dele.

E se a busca não achar nada? A equipe não pode concluir "não existe". Se antes ela achava 50%, a conta de atualização dá

$$ P(\text{existe} \mid \text{não achamos}) = \frac{0{,}5 \cdot 0{,}2}{0{,}5 \cdot 0{,}2 + 0{,}5} \approx 17\% $$

Caiu de uma em duas para uma em seis. É um bom motivo para seguir com um teste pequeno, e um mau motivo para um contrato de cinco anos.

## Quanto tempo a peça vai continuar sendo sua?
Agora a decisão. O mapa diz "a peça está em sob medida e caminha para a direita". O que isso muda na conta de construir? O modelo a seguir é da aula, com números inventados.

Construir custa $B$ uma vez. Enquanto o mercado não oferece algo padronizado, ter a peça própria economiza $s$ por ano, em relação a usar um produto genérico que erra nas ladeiras. A cada ano, há uma chance $q$ de surgir uma oferta padronizada tão boa quanto a sua. Quando ela surge, a economia acaba: você e quem comprou pagam o mesmo. O dinheiro do ano que vem vale $\delta$ do dinheiro de hoje, com $\delta < 1$.

::: teorema Quanto vale a pena gastar para construir
Com chance $q$ constante e a primeira economia recebida no primeiro ano, construir compensa quando

$$ B < \frac{s}{1 - \delta + \delta q} $$
:::

::: demonstracao Uma equação que se chama de volta
Seja $V$ o valor esperado, hoje, de toda a economia. No primeiro ano você recebe $s$. No ano seguinte, com chance $1-q$, nada mudou, e você está na mesma situação, que vale $V$. Com chance $q$, a oferta padronizada chegou, e a economia restante é zero. Logo

$$ V = s + \delta\left[(1-q)\,V + q \cdot 0\right] $$

Isolando, $V\,(1 - \delta + \delta q) = s$. O fator entre parênteses é positivo, porque $\delta < 1$. Construir compensa quando o custo é menor que $V$.
:::

A tabela usa economia de 120 mil por ano e $\delta = 0{,}9$.

| Chance por ano, $q$ | Conta | Anos que contam | Teto para construir, em mil |
|---|---|---|---|
| 0% | $1/0{,}10$ | 10,00 | 1.200 |
| 10% | $1/0{,}19$ | 5,26 | 632 |
| 30% | $1/0{,}37$ | 2,70 | 324 |
| 50% | $1/0{,}55$ | 1,82 | 218 |

O divisor é $0{,}1 + 0{,}9\,q$, e o teto é 120 vezes os anos que contam. Refaça a linha dos 10% no papel: $0{,}1 + 0{,}09 = 0{,}19$; $1/0{,}19 \approx 5{,}26$; $120/0{,}19 \approx 632$.

```svg alt="Curva que desce de 1.200 mil com chance zero para 632 com 10%, 324 com 30% e 218 com 50%. Uma linha tracejada na altura de 400 mil cruza a curva em 22%" legenda="Leia a linha roxa: construir custa 400 mil. À esquerda do cruzamento, o teto está acima do custo, e construir se paga. À direita, não."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><path d="M62 34V250H388" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><path d="M62 182H376" stroke="#c084fc" stroke-width="2.5" stroke-dasharray="6 5"/><polyline points="62 46 74 77 87 100 99 118 112 131 124 143 136 152 149 160 161 166 174 172 186 177 198 182 211 185 223 189 236 192 248 195 260 197 273 200 285 202 298 204 310 206 322 207 335 209 347 210 360 212 372 213" stroke="#facc15" stroke-width="4" fill="none"/><circle cx="62" cy="46" r="6" fill="#facc15"/><circle cx="124" cy="143" r="6" fill="#facc15"/><circle cx="248" cy="195" r="6" fill="#facc15"/><circle cx="372" cy="213" r="6" fill="#facc15"/><text x="78.4" y="49.99999999999997" font-size="15" text-anchor="start" fill="#e6edf3">1.200</text><text x="136.0" y="140.56" font-size="15" text-anchor="start" fill="#e6edf3">632</text><text x="248.0" y="218.92" font-size="15" text-anchor="middle" fill="#e6edf3">324</text><text x="370.0" y="232.94" font-size="15" text-anchor="middle" fill="#e6edf3">218</text><circle cx="200" cy="182" r="7" fill="#0f1419" stroke="#c084fc" stroke-width="3"/><text x="205.764" y="168.0" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">empate em 22%</text><text x="62" y="270" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="124" y="270" font-size="15" text-anchor="middle" fill="#a9b7c6">10%</text><text x="248" y="270" font-size="15" text-anchor="middle" fill="#a9b7c6">30%</text><text x="372" y="270" font-size="15" text-anchor="middle" fill="#a9b7c6">50%</text><text x="8" y="22" font-size="15" text-anchor="start" fill="#a9b7c6">teto para construir, em mil reais</text><text x="388" y="294" font-size="15" text-anchor="end" fill="#a9b7c6">chance por ano de o mercado alcançar</text></svg>
```

Se a peça fosse sua para sempre, valeria gastar até 1.200 mil. Com 10% de chance por ano de o mercado alcançar, o teto cai para 632. Com 30%, para 324. **O eixo da evolução entra na conta como prazo**: ele encurta o tempo que você tem para recuperar o investimento.

Ninguém sabe o valor de $q$. Então vire a pergunta. Se construir custa 400 mil, qual $q$ faz a conta empatar? Isolando, $q^{*} = \left(\tfrac{s}{B} - (1-\delta)\right)/\delta = (0{,}30 - 0{,}10)/0{,}9 \approx 22\%$ ao ano. A discussão passa a ser: "acreditamos que a chance de surgir algo pronto e bom, em cada ano, é menor que 22%?". Isso equivale a esperar, em média, quatro anos e meio. É uma pergunta que uma equipe consegue discutir com fatos.

## Sair também custa, e o mapa não desenha a saída
O modelo supôs que, quando a oferta padronizada chega, a troca é de graça. Suponha que sair da peça própria custe $S_p$, que sair do produto genérico custe $S_g$, e que nos dois casos a troca ainda compense. A mesma conta dá

$$ B < \frac{s - \delta q\,(S_p - S_g)}{1 - \delta + \delta q} $$

Com $q = 30\%$ e uma saída 100 mil mais cara do lado da peça própria, o teto cai de 324 para 251 mil. O contrário também vale: se o produto genérico prende mais, por guardar os dados em um formato só dele, construir fica mais atraente. O mapa mostra a evolução. O custo de saída precisa ser escrito ao lado, porque nenhum dos dois eixos o carrega.

## Esperar só vale se você aprender algo enquanto espera
Entre construir e contratar existe uma terceira opção, que as reuniões tratam como fraqueza: esperar. A teoria das **opções reais** diz que, quando o investimento não tem volta e a incerteza vai diminuir, adiar tem valor. Ela contraria os custos de transação justamente nesse ponto [@crook2013, p. 67].

No modelo desta aula, com $q$ conhecido, esperar um ano nunca ajuda. Se construir vale $V - B$ hoje, no ano que vem valerá o mesmo, com chance $1-q$ e com o desconto $\delta$: sempre menos. Quem espera sem aprender perde.

Agora suponha que a equipe não sabe em que mundo está. Metade das chances é de um mercado lento, com $q = 5\%$. A outra metade é de um mercado rápido, com $q = 50\%$. Construir custa 400 mil. Pela fórmula, a peça vale 828 mil no mercado lento e 218 no rápido.

| Decisão | Conta, em mil reais | Valor esperado |
|---|---|---|
| Construir já | $(828 + 218)/2 - 400$ | 123 |
| Usar o genérico por um ano, descobrir o tipo de mercado e só então decidir | $0{,}9 \cdot 0{,}5 \cdot 0{,}95 \cdot (828 - 400)$ | 183 |

Esperar ganha, porque evita construir no mundo errado. O ganho vem todo da frase "descobrir o tipo de mercado". Sem um plano para aprender (que fornecedor acompanhar, que teste repetir, em que data olhar), a segunda linha da tabela não existe. É por isso que a decisão da primeira passada tem data de revisão a cada seis meses.

::: limite O que o modelo simplifica
A chance $q$ é constante, a chegada é de uma vez, e a economia não muda com o tempo. Na vida real, produtos chegam aos poucos e a sua peça também melhora. Construir pode ensinar algo que serve em outro lugar, o que aumenta $s$ de um modo difícil de medir. Use a conta para achar a pergunta certa, e não para decidir por você.
:::

# linhas
## O método, lido na fonte, tem três passos e um pedido de discussão
O livro de Wardley descreve a construção do primeiro mapa em três passos [@wardley2018, cap. 2]. Vale segui-los de perto, porque versões resumidas costumam pular o que dá trabalho.

1. **Necessidade.** Definir o alcance (uma loja de chá, uma empresa, um país) e escrever o que a pessoa que usa precisa. O livro avisa contra uma armadilha: escrever a necessidade da empresa, como ter lucro, no lugar da necessidade de quem usa.
2. **Cadeia.** Perguntar, para cada necessidade, que componentes a sustentam, e repetir a pergunta para cada componente, até chegar ao que está fora do alcance. Quem compra energia da rede não precisa abrir a caixa "energia".
3. **Mapa.** Acrescentar o eixo horizontal e mover cada componente para o seu estágio, com perguntas: quão comum e quão bem definido ele é? Todos os concorrentes usam um? Existe como produto ou serviço?

Há um quarto movimento, que o texto trata como tão importante quanto os outros: mostrar o mapa e pedir contestação. Ele sugere fazer isso em grupo, em poucas horas, e desistir do exercício se em três ou quatro horas ele não levantar perguntas novas [@wardley2018, cap. 2]. Um critério de parada escrito pelo próprio autor é raro em método de estratégia. Use.

Uma peça pode ser atividade, prática, dado ou conhecimento, e cada tipo tem seus próprios nomes de estágio [@wardley2018, cap. 2]. Isso importa na feira. "Prever sobras" pode ser novo como atividade, e a prática estatística por baixo pode ser antiga e bem conhecida. Se a equipe marcar só "gênese", vai superestimar o risco. Se marcar só a prática, vai subestimar.

## De onde vieram os estágios, passo a passo
A parte mais citada e menos lida do método é a origem do eixo. Ela está no capítulo 7, e o autor a conta com franqueza, incluindo palpites e noites sem dormir. Em resumo [@wardley2018, cap. 7]:

1. Ele tentou explicar a mudança pela adoção ao longo do tempo e não conseguiu.
2. Notou que as publicações sobre uma novidade mudam de vocabulário. Primeiro falam da maravilha. Depois, de como construir. Depois, de operar, manter e escolher entre modelos. Por fim, só do uso.
3. Classificou 9.221 artigos nesses quatro tipos, pelas palavras usadas.
4. Com os tipos do meio, montou uma escala de **certeza**. Chamou de 100% o momento em que o uso passa a dominar as publicações.
5. Nesse mesmo momento, olhou o tamanho do mercado e o chamou de 100% de **ubiquidade**, fosse ele 2% da população ou três aparelhos por pessoa.
6. Voltou no tempo com as duas réguas e desenhou uma contra a outra. As atividades pareciam seguir o mesmo caminho.

Os passos 4 e 5 merecem uma marca de caneta. As duas réguas são acertadas para valer 100% no **mesmo** ponto. Guarde isso: adiante, uma simulação mostra o que essa escolha faz sozinha.

## O livro diz o que o método não consegue fazer
Quem critica os mapas às vezes ataca promessas que o autor não fez. Três ressalvas estão no próprio texto [@wardley2018, cap. 7].

- **A posição exata só se conhece depois.** Não se sabe com precisão onde uma peça está na curva até que ela vire commodity. Antes disso, usa-se uma tabela de características e sinais fracos.
- **O mapa atual é um consenso.** Ele pode ser influenciado pelo viés de quem participa, e por isso precisa ser transparente e aberto a contestação.
- **O eixo não é tempo.** A curva não informa quando. Para datas, o autor recorre a sinais de fora do mapa, como a mudança de vocabulário das publicações, e fala em probabilidade [@wardley2018, cap. 9].

Há uma quarta, no capítulo 3, que é notável. O autor reconhece que alguém pode achar o raciocínio **circular**: os estágios têm características diferentes, e a tabela que diz em que estágio a peça está foi montada com essas características. Ele chama a objeção de razoável e remete à origem do eixo como resposta [@wardley2018, cap. 3]. A resposta só vale tanto quanto o estudo dos artigos.

## Uma ficha de evidência torna a posição contestável
O pedido de transparência vira prática com uma ficha por peça importante. Esta é a da hora de chegada, preenchida com dados inventados. A forma da ficha é sugestão da aula.

| Campo | Hora de chegada |
|---|---|
| Necessidade a que serve | Não perder a manhã esperando em casa |
| Tipo | Atividade, apoiada em dado de ruas |
| Quantos vendem hoje | Quatro empresas; nenhuma testada em ladeira |
| Contrato e preço | Diferentes entre si; só um tem preço público |
| Descrição | Três das quatro chamam pelo mesmo nome |
| Leituras independentes | 1, 2 e 1; meio 1; distância 1 |
| O que nos faria mudar | Uma delas errar menos de 10 minutos em 20 entregas nossas |
| Custo de sair, se comprarmos | Exportar rotas; sem prazo no contrato |
| Quem procurou, onde e quando | Duas pessoas, busca na internet e três telefonemas, dezembro de 2026 |
| Revisão | Junho de 2027 |

As duas linhas que mais mudam decisão são "o que nos faria mudar" e "custo de sair". A primeira impede que o mapa vire crença. A segunda guarda o que os eixos não guardam. A linha sobre quem procurou protege contra outro engano: "ninguém vende" quase sempre significa "não achamos em duas horas".

No setor público brasileiro, metade dessa ficha já é exigida. A lei de licitações pede um estudo técnico preliminar que descreva a **necessidade** e traga um **levantamento de mercado**, definido como a análise das alternativas possíveis, com a justificativa técnica e econômica da escolha. Quem deixar o levantamento de fora precisa justificar a ausência [@lei14133, art. 18, §§ 1º e 2º]. A necessidade é o alto do mapa. O levantamento é o eixo horizontal, em linguagem de processo administrativo. O que a lei não pede é o que faria a decisão mudar, e essa linha pode entrar por conta própria.

## Junte o estágio com a dependência antes de decidir
Fine e Whitney montaram uma matriz com duas perguntas: você depende do fornecedor por capacidade ou por conhecimento? A peça se separa bem do resto? O melhor caso para contratar é entender a peça e poder encaixá-la, com vários fornecedores. O pior é não entender o que se compra **nem** saber integrar. Entre os dois, há uma armadilha: comprar uma peça separável que você não entende, de um parceiro que pode tomar o seu lugar [@fine1996, p. 22].

O mapa responde a uma terceira pergunta, a do estágio. Cruzar as duas evita os dois exageros: "é commodity, então contrate sem olhar" e "é estratégico, então construa".

```svg alt="Quadro de quatro casas. Peça comum e fácil de trocar: contrate. Peça comum que prende: contrate com saída. Peça própria e trocável: contrate para aprender. Peça própria que prende: construa ou espere" legenda="Escolha a linha pelo estágio e a coluna pelo custo de sair. O mapa responde só à linha. A casa amarela é a que mais surpreende: a peça é comum, e mesmo assim prende."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><text x="152" y="24" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">dá para trocar</text><text x="308" y="24" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">prende</text><rect x="78" y="38" width="148" height="126" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="152" y="72" font-size="17" text-anchor="middle" fill="#34d399" font-weight="700">contrate</text><text x="152" y="96" font-size="15" text-anchor="middle" fill="#e6edf3">vigie o preço</text><text x="152" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">como a lona</text><rect x="234" y="38" width="148" height="126" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="308" y="72" font-size="17" text-anchor="middle" fill="#facc15" font-weight="700">contrate</text><text x="308" y="96" font-size="15" text-anchor="middle" fill="#e6edf3">com saída</text><text x="308" y="120" font-size="15" text-anchor="middle" fill="#e6edf3">já testada</text><rect x="78" y="174" width="148" height="126" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="152" y="208" font-size="17" text-anchor="middle" fill="#6aaeff" font-weight="700">contrate</text><text x="152" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">só se ensinar</text><text x="152" y="256" font-size="15" text-anchor="middle" fill="#e6edf3">algo ao time</text><rect x="234" y="174" width="148" height="126" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2.5"/><text x="308" y="208" font-size="17" text-anchor="middle" fill="#c084fc" font-weight="700">construa</text><text x="308" y="232" font-size="15" text-anchor="middle" fill="#e6edf3">ou espere,</text><text x="308" y="256" font-size="15" text-anchor="middle" fill="#e6edf3">com data</text><text x="38" y="92" font-size="15" text-anchor="middle" fill="#a9b7c6">peça</text><text x="38" y="112" font-size="15" text-anchor="middle" fill="#a9b7c6">comum</text><text x="38" y="228" font-size="15" text-anchor="middle" fill="#a9b7c6">peça</text><text x="38" y="248" font-size="15" text-anchor="middle" fill="#a9b7c6">própria</text></svg>
```

| | O fornecedor pode ser trocado | O fornecedor prende |
|---|---|---|
| **Peça comum** | Contrate e acompanhe o preço. É a lona | Contrate com plano de saída testado. É onde moram a nuvem e o sistema de pagamentos |
| **Peça própria ou nova** | Contrate só se isso ensinar algo; mantenha quem entende | Construa ou espere. Depender aqui é entregar o tempero |

A tabela é síntese desta aula. O canto de cima à direita é o que o mapa sozinho não mostra, e a próxima parte traz a medida de um deles.

## Como ler o mapa que outra pessoa trouxe
Você vai ver mais mapas prontos do que mapas nascendo. Cinco perguntas, nesta ordem, separam um instrumento de uma ilustração.

1. **Quem está no alto, e com que necessidade?** Se o alto for a própria empresa, o mapa conta o que ela quer vender.
2. **Qual peça mudaria a decisão se andasse uma casa?** Quase sempre é uma ou duas. As outras são cenário.
3. **Qual é o fato por trás da posição dessa peça?** Peça a ficha. "Todo mundo sabe" é uma leitura só, repetida.
4. **Quanto custa sair dela?** Se ninguém souber, a decisão ainda não está pronta.
5. **O que faria vocês redesenharem?** Um mapa sem resposta aqui é uma opinião com moldura.

A segunda pergunta é a que mais economiza tempo. Discutir a posição de vinte peças leva uma tarde. Discutir a de duas leva quinze minutos e muda a mesma decisão.

## Uma fabricante diante da peça que ficou comum
Como é decidir isso por dentro, sem mapa nenhum? Kristie Burnham passou seis meses e meio na área de compras da Dell e contou o processo em dissertação no MIT, em 2002. A empresa projetava em casa parte dos seus servidores e mandava fabricar fora. Com a tecnologia ficando igual entre as marcas e a margem encolhendo, a pergunta era se ainda fazia sentido **projetar** [@burnham2002, p. 8-9].

A resposta foi dividida por segmento. A direção aprovou começar a comprar o projeto pronto na linha mais barata, definir o que padronizar sem perder a diferença e escolher uma **segunda fonte** para não ficar presa à primeira. O fornecedor que já atendia ganhou o primeiro produto, e só a existência do segundo já deu força à negociação [@burnham2002, p. 77-78].

Três coisas nesse relato servem à feira. A unidade de decisão foi a peça **em um segmento**, e não "servidores". A saída foi planejada antes da entrada. E a autora previu o custo humano: engenheiras e engenheiros que se orgulham de projetar passariam a gerir programas, uma mudança difícil para qualquer cultura de engenharia [@burnham2002, p. 79]. O relato é de quem fez o estágio com patrocínio da empresa, e termina na aprovação. O resultado não está lá.

## O custo de sair já tem texto de lei, e ele serve de modelo
A coluna "prende" do quadro não é destino. Em 2023, a União Europeia aprovou o Regulamento de Dados, que trata da troca de provedor de nuvem como um direito do cliente. Lemos os artigos 25 e 29 em uma reprodução do texto oficial. Eles exigem contrato escrito com cláusulas mínimas [@dataact2023, arts. 25 e 29]:

- **Aviso prévio** de no máximo dois meses para pedir a troca.
- **Transição** de no máximo 30 dias corridos depois do aviso, com ajuda razoável do provedor e continuidade do serviço. Se for tecnicamente inviável, ele precisa justificar e propor um prazo que não passe de sete meses.
- **Recuperação dos dados** por pelo menos 30 dias depois da transição.
- **Fim das taxas de troca** a partir de 12 de janeiro de 2027. Até lá, só o custo ligado diretamente ao processo.

Essa regra vale para o mercado europeu. No Brasil, uma organização não pode invocá-la contra um fornecedor, e pode **copiar a estrutura** para o próprio contrato: prazo de aviso, prazo de transição, formato dos dados, janela de recuperação, taxa. São cinco linhas que transformam "commodity que prende" em "commodity com porta". Bancos têm norma própria sobre contratação de nuvem, tratada em [aula:contratonuvem]. Quem redige a cláusula é a pessoa advogada.

A lei resolve a parte do contrato. A autoridade britânica descreve também barreiras técnicas [@cma2025, p. 5], e nenhuma cláusula reescreve um sistema que só funciona com os serviços exclusivos de um provedor.

## Um caso público: a ferrovia que mapeou a própria tecnologia
Em abril de 2014, James Findlay, então à frente da tecnologia da High Speed Two, a empresa pública britânica de uma ferrovia de alta velocidade, contou em um blog do governo como usou os mapas. O contexto era de expansão rápida, prazos fixos e pedidos que pareciam brigar entre si: cortar custo, ser ágil, não correr risco [@findlay2014].

O mapa pôs na mesma folha a visualização de engenharia, nova e valiosa, e o poder de processamento, que já se comprava como serviço. Segundo ele, a conversa com pessoas de fora da tecnologia melhorou, e dela saíram escolhas sobre método, padrões abertos e forma de comprar. O próprio texto avisa que era cedo para saber os benefícios [@findlay2014].

Leia o caso com atenção a quem fala. É a pessoa que adotou o método, meses depois de adotar, em um canal do governo. James Duncan, coinventor segundo Wardley, trabalhava na época no órgão que mantinha o blog, e o texto diz isso. Nada disso o torna falso. Ele mostra que o mapa **abriu uma conversa**, que é o que os relatos costumam mostrar. Se as escolhas foram melhores do que seriam sem o mapa, o texto não diz, e nem tenta.

# quebre
## Duas réguas acertadas no mesmo ponto concordam por construção
Volte à origem do eixo. Certeza e ubiquidade só crescem, e as duas foram definidas para valer 100% no mesmo momento. O autor viu uma correlação forte entre elas e a leu como sinal de um caminho comum [@wardley2018, cap. 7]. Quanto dessa correlação viria de graça?

Dá para testar. Para esta aula, sorteamos 2.000 pares de séries sem nenhuma relação entre si. Cada série só sobe, em 40 passos sorteados, e é dividida pelo próprio valor final, para terminar em 100%. Depois medimos a correlação de cada par.

| O que se mediu em 2.000 pares sem relação | Correlação |
|---|---|
| A do meio, com metade dos pares acima e metade abaixo | 0,984 |
| A menor de todas | 0,896 |

Você pode ver o efeito com um dado comum e uma planilha. Jogue seis vezes para cada série e vá somando. Um exemplo:

| Jogada | Série A, dado | A somada | Série B, dado | B somada |
|---|---|---|---|---|
| 1 | 2 | 2 | 6 | 6 |
| 2 | 5 | 7 | 1 | 7 |
| 3 | 1 | 8 | 4 | 11 |
| 4 | 6 | 14 | 2 | 13 |
| 5 | 3 | 17 | 5 | 18 |
| 6 | 3 | 20 | 2 | 20 |

As duas terminam em 20, que vira 100%. O dado da série A não sabia nada do dado da série B, e quase sempre um foi alto quando o outro foi baixo. Mesmo assim, a correlação entre as duas colunas somadas é 0,967. Dividir cada coluna pelo próprio fim não muda esse número, porque a correlação não depende da unidade. O que a divisão faz é pôr as duas linhas no mesmo desenho, terminando no mesmo ponto.

A correlação mediana entre séries **sem relação** é 0,984, e a menor dos 2.000 pares é 0,896. Duas coisas quaisquer que só crescem, acertadas para acabar juntas, parecem seguir o mesmo caminho.

```svg alt="Três linhas irregulares, sorteadas em separado, saem do zero e terminam no mesmo ponto, marcado com um círculo em 100%" legenda="As três linhas não têm ligação entre si. Parecem seguir o mesmo caminho porque só podem subir e porque cada uma foi dividida pelo próprio fim."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M50 34V248H388" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><polyline points="50 248 63 247 77 241 90 238 103 232 117 225 130 225 143 225 157 210 170 208 183 207 197 153 210 149 223 134 237 130 250 123 263 122 277 115 290 98 303 94 317 83 330 75 343 75 357 64 370 58" stroke="#6aaeff" stroke-width="3" fill="none"/><polyline points="50 248 63 245 77 245 90 223 103 218 117 207 130 188 143 179 157 157 170 154 183 143 197 139 210 119 223 104 237 104 250 103 263 102 277 79 290 76 303 71 317 69 330 66 343 64 357 62 370 58" stroke="#34d399" stroke-width="3" fill="none"/><polyline points="50 248 63 246 77 239 90 236 103 226 117 218 130 196 143 191 157 191 170 181 183 163 197 150 210 146 223 140 237 139 250 129 263 124 277 123 290 122 303 110 317 73 330 73 343 62 357 59 370 58" stroke="#f472b6" stroke-width="3" fill="none"/><circle cx="370" cy="58" r="9" fill="none" stroke="#facc15" stroke-width="3"/><circle cx="50" cy="248" r="9" fill="none" stroke="#facc15" stroke-width="3"/><text x="352" y="40" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">todas em 100%</text><text x="376" y="226" font-size="15" text-anchor="end" fill="#e6edf3">três séries sem relação</text><text x="376" y="272" font-size="15" text-anchor="end" fill="#a9b7c6">tempo</text><text x="50" y="290" font-size="15" text-anchor="start" fill="#facc15">as pontas foram acertadas por quem mede</text></svg>
```

O fenômeno tem história. Em 1926, Udny Yule mostrou que séries no tempo sem ligação produzem correlações altas, e só em 2016 saiu a prova matemática do tamanho do efeito para passeios aleatórios independentes: o desvio padrão da correlação é de quase 0,5, de modo que valores grandes, positivos ou negativos, são comuns [@ernst2016]. O caso daqui é ainda mais forte, porque as séries não podem descer.

::: limite O que a simulação prova e o que não prova
Ela não refaz o estudo de Wardley, porque não encontramos nesta busca os dados dos 9.221 artigos publicados. Ela não prova que a evolução é falsa. Prova que uma correlação alta, **nesse desenho**, não serve como evidência dela. A evidência teria de vir de outro lugar: da ordem dos estágios em casos novos, ou de previsões escritas antes de acontecer.
:::

## "Tudo evolui, se sobreviver" é uma frase difícil de derrubar
A regra central diz que toda peça caminha para a direita enquanto houver competição, e o livro acrescenta: tudo evolui, e nem tudo sobrevive [@wardley2018, cap. 3]. Pense no que contaria como contraexemplo. Uma peça que ficou parada? Faltou competição. Uma que sumiu? Não sobreviveu. Uma que voltou a ser artesanal? É outra peça. Com essas três saídas, a frase quase não corre risco, e uma afirmação que não corre risco informa pouco.

Compare com quem aceitou o risco. Farmer e Lafond mostram três fontes de energia em trajetórias opostas. O preço do carvão, descontada a inflação, oscilou por um século e meio sem tendência clara. O custo da eletricidade nuclear subiu duas ou três vezes no período que analisaram. O módulo solar caiu cerca de 10% ao ano desde 1980 [@farmer2015, p. 2]. Custo não é o mesmo que evolução no sentido de Wardley. O contraste ensina mesmo assim: "vai amadurecer" não autoriza dizer "vai baratear", e muita gente dá esse salto ao ler um mapa.

::: definicao Uma versão que pode dar errado
Escolha hoje 30 peças. Escreva o estágio de cada uma com três leituras independentes e a data. Diga quais terão mudado de estágio em três anos e quais não. Daqui a três anos, peça a **outras** pessoas, sem mostrar a previsão, que posicionem as mesmas 30. Compare com um palpite ingênuo: "nada muda". Se o mapa não vencer esse palpite, ele serviu para conversar, e não para prever.
:::

Wardley deixou no papel algo próximo disso. Em 2014, publicou um calendário com dezenove tecnologias, da infraestrutura em nuvem aos novos materiais, e o período em que cada uma se industrializaria [@wardley2018, cap. 9]. É mais do que a maioria dos métodos de estratégia arrisca. Falta a conferência. O livro não traz o critério para dizer se uma linha se cumpriu, e o caso dos agentes inteligentes mostra o problema: o texto fala em algo entre 2025 e 2030, e a figura põe o rótulo da mudança no período seguinte. Sem critério escrito, as duas datas servem. Parte do calendário já venceu. Escrever o critério hoje e entregar as linhas vencidas a quem nunca viu a figura é uma pesquisa pequena, que cabe no roteiro acima.

## Talvez não seja uma estrada, e sim um ciclo
Existe uma teoria rival do movimento. Fine e Whitney olharam a indústria de computadores e viram um vaivém. Nos anos 1970, poucas empresas faziam tudo, do processador ao programa. Nos anos 1980, com o computador pessoal montado de partes, o setor se abriu em camadas, cada uma com muitos concorrentes e peças intercambiáveis. Depois, quem dominou uma camada começou a avançar sobre as vizinhas e a juntar tudo de novo em um pacote próprio [@fine1996, p. 24-27].

O motor é interessante, porque usa a própria commodity. Quando uma peça vira comum, o lucro dela some, e a empresa que a fabrica ganha motivo para **voltar** a integrar e vender algo que ninguém copia. A padronização cria a pressão que a desfaz [@fine1996, p. 26-27].

::: debate Reta ou ciclo?
Wardley diria que as duas coisas cabem: a atividade evolui para a direita, e por cima dela nascem peças novas à esquerda. Fine e Whitney diriam que a mesma camada pode deixar de ser intercambiável. A diferença muda a aposta. Na reta, esperar favorece quem compra. No ciclo, quem esperou demais pode encontrar a peça comum **dentro** de um pacote fechado.

Os dois lados se apoiam em casos escolhidos. Os próprios Fine e Whitney chamam suas ideias de observação, especulação e extrapolação, e dizem que falta saber quanto disso é verdade [@fine1996, p. 29].
:::

## Algumas empresas construíam de propósito o que todo mundo comprava
Se o mapa fosse uma regra de decisão, ninguém construiria uma peça que se compra pronta. Fine e Whitney encontraram, nos anos 1990, empresas de sucesso fazendo exatamente isso. Muitas fabricantes japonesas compravam boa parte dos componentes dos seus produtos e **faziam** as próprias máquinas e os próprios programas de projeto. As americanas do mesmo porte costumavam fazer o inverso [@fine1996, p. 3-4].

A explicação deles não apela para cultura nacional. A infraestrutura de fabricação se separa mal do resto, e construí-la mantém dentro de casa a **oportunidade de aprender**. A Honda, por exemplo, testava a tecnologia nova um ano em suas fábricas no Japão e um ano nas dos Estados Unidos, e só depois oferecia o equipamento à venda [@fine1996, p. 22-23]. O valor não estava na máquina, que era parecida com outras. Estava em saber ligá-la ao processo.

O retrato tem trinta anos, mistura setores e foi traçado por observação, como os autores avisam. Ainda assim, ele corrige um automatismo. Antes de aplicar "commodity, contrate", pergunte: "o que a gente aprende fazendo, e onde mais isso serve?". Se a resposta for "nada" ou "em lugar nenhum", o automatismo estava certo.

## Às vezes quem empurra a peça é uma regra, e não a competição
No livro, a força que move tudo para a direita é a competição entre quem compra e entre quem vende [@wardley2018, cap. 7]. O Brasil tem um caso em que a força foi outra. Em agosto de 2020, o Banco Central instituiu o Pix e aprovou um regulamento único. A participação foi **obrigatória** para instituições autorizadas com mais de 500 mil contas de clientes ativas [@pix2020, art. 3º]. A transferência na hora, que dependia do que cada banco oferecia, ganhou definição, regras e alcance por norma.

Para quem mapeia, isso acrescenta uma pergunta à ficha: "alguém com poder de regra pode padronizar esta peça?". Um banco que em 2018 investisse pesado em um sistema próprio de transferência instantânea, contando com anos de vantagem, teria o prazo da conta anterior cortado por um ato administrativo.

O que aconteceu com as peças antigas também surpreende. A intuição do mapa é que a versão mais evoluída substitui a anterior. Matheus Sampaio e José Renato Ornelas, em texto do Banco Central, usaram enchentes como um empurrão quase aleatório no uso do Pix. O efeito foi de **complemento**: 1% a mais de usuários ativos veio com 4,5% a mais de transferências por TED e 5,7% a mais de boletos [@sampaio2024, p. 3]. Os autores leem isso como gente nova entrando no sistema bancário. O estudo trata dos primeiros anos e do efeito perto de enchentes. Não diz o que acontece com a TED em dez anos.

## Seis anos construindo o que o mercado aprendeu a vender
O teorema do prazo tem um caso real do tamanho dele. Em 2007, a BBC começou um programa para produzir e arquivar televisão em formato digital. Decidiu construir sob medida, porque os produtos à venda naquele momento não faziam o que ela queria [@nao2014, p. 6]. Olhando só para aquele dia, a peça estava bem posicionada.

O primeiro fornecedor saiu em 2009, por acordo, depois de 18 meses de desenvolvimento usados. A BBC assumiu a construção em casa e, segundo o órgão de controle britânico, **não avaliou** o valor e os riscos desse caminho diante das alternativas [@nao2014, p. 6-7]. Os atrasos cresceram, e as equipes perderam a confiança. Quando o trabalho nas ferramentas de produção foi suspenso, em dezembro de 2012, as equipes já usavam **programas de prateleira** [@nao2014, p. 30].

O programa foi cancelado em maio de 2013. A BBC estimou o gasto em 125,9 milhões de libras e o custo líquido para quem paga a licença de TV em 98,4 milhões [@nao2014, p. 4]. Uma parte da troca havia sido feita sem que ninguém decidisse, por pessoas que precisavam trabalhar.

Duas leituras cabem aqui, e convém guardar as duas.

- **Pelo mapa.** A posição de 2007 estava certa e venceu. Faltou reposicionar em 2009, quando o fornecedor saiu. Aquele era o dia de perguntar de novo quanto tempo a peça ainda seria só dela.
- **Pela gestão.** O relatório aponta também controle inadequado ao tamanho do programa e atenção à tecnologia maior que à mudança do modo de trabalhar [@nao2014, p. 8]. Um mapa perfeito não teria consertado isso.

O documento é um exame de quatro semanas, apoiado sobretudo em revisões que a própria BBC encomendou [@nao2014, p. 5]. Ele não testou o que teria acontecido com a compra. Para a sua equipe, fica uma regra barata: **toda saída de fornecedor reabre o mapa**.

## Comum não quer dizer substituível: o caso da nuvem
Computação em nuvem é o exemplo favorito do estágio commodity. O livro a usa assim, com a chegada da Amazon EC2 em 2006 como a versão de utilidade pública do que antes se comprava em máquinas [@wardley2018, cap. 7]. Se fosse como a tomada na parede, trocar de fornecedor seria corriqueiro.

A autoridade de concorrência do Reino Unido, a CMA, investigou esse mercado e publicou a decisão final em julho de 2025. **Menos de 1% dos clientes troca de provedor por ano** [@cma2025, p. 5]. Na infraestrutura, os dois maiores fornecedores tinham, cada um, de 30% a 40% do mercado em 2024 [@cma2025, p. 2]. As barreiras que ela descreve são de contrato e de técnica: taxa para tirar os dados, interfaces diferentes, falta de gente com conhecimento transferível [@cma2025, p. 5]. A conclusão foi que a concorrência não funciona bem.

O acompanhamento de outubro de 2026 mostra o assunto vivo. As duas empresas passaram a permitir a saída de dados sem custo para quem troca, com uma janela maior. A adesão ainda era limitada, e a autoridade diz continuar ouvindo que clientes enfrentam barreiras reais [@cma2026, p. 4 e 7-8].

Repare no que falhou e no que não falhou. O estágio estava certo: o serviço é comum, padronizado o bastante, com oferta ampla. O que não se segue é o "contrate e não se preocupe". Naquele mercado, a peça anda para a direita **e** o cliente fica preso. É o canto de cima à direita da tabela da parte anterior, com um número ao lado.

A defesa dos fornecedores também é parte do quadro. Pouca troca pode refletir satisfação, e a mesma decisão registra que clientes reconhecem qualidade, inovação e vantagens sobre ter máquinas próprias [@cma2025, p. 3]. A autoridade pesou isso e concluiu que as barreiras importam. Outra autoridade, com outro mercado, pode concluir diferente.

## Commodity também não quer dizer estável
O segundo salto comum é "se é commodity, é previsível". A memória de computador do tipo DRAM é um caso de livro: especificação padronizada por um comitê, pouca diferença entre marcas. Kyung Ho Lee estudou o setor em dissertação no MIT. O preço caiu em média 27% ao ano na história do produto. A média esconde o susto: houve ano de queda de 55,6%, ano de queda de 8,1% e ano de **alta** de 8,9% [@lee2013, p. 10].

O número de fabricantes, que já foi de dezenas, estava em torno de dez, e quatro concentravam 95% da produção [@lee2013, p. 12]. A padronização tirou a diferença entre produtos, espremeu a margem e, nas crises, tirou fabricantes. Quem compra uma peça bem à direita do mapa pode estar comprando de poucos.

Para a decisão, isso acrescenta uma pergunta à ficha: "quantos fornecedores **independentes** sobrariam se um saísse?". Quatro marcas que revendem a mesma fábrica são uma.

## A pesquisa sobre o método é pequena, e quase toda feita por quem o usa
Procuramos estudos que medissem se organizações decidem melhor com mapas de Wardley. Não encontramos nenhum com grupo de comparação nesta busca. O que há é isto.

| Trabalho | O que é | O que permite dizer |
|---|---|---|
| Bagchi e Sharma, 2024 | Um caso: uma pequena indústria que implantou um sistema de gestão e o abandonou | O mapa ajudou a enxergar o que faltava, **depois** do fato [@bagchi2024] |
| McLeod, 2025 | Proposta de unir mapas e arquitetura corporativa, com protótipo | É possível; falta testar, diz o próprio autor [@mcleod2025, p. 11] |
| Hruby e Kiehn, 2021 | Comparação com uma ontologia de negócios | O mapa descreve transformação, e não troca de valor [@hruby2021, p. 3] |
| Kay e Sun, 2024 | Artigo de ensino para medicina, com um exemplo | Ilustra o uso e lista riscos, como a subjetividade [@kay2024, p. 51] |
| Findlay, 2014 | Relato de uso em uma empresa pública | Abriu conversa; cedo para falar de benefício [@findlay2014] |
| Wardley, 2012, contado no próprio livro | Mais de 160 empresas do Vale do Silício, com notas de consciência do mercado e de iniciativa | As de nota alta nas duas valorizaram mais, na leitura do autor [@wardley2018, cap. 11] |

O artigo de Hruby e Kiehn repete uma afirmação forte: empresas com mapa teriam se adaptado melhor ao começo da pandemia. A fonte é uma organização de consultoria ligada ao tema, citada sem estudo [@hruby2021, p. 1]. Quando essa frase aparecer em um slide, peça o método.

A primeira linha merece uma observação. Um caso único analisado depois do fracasso corre o risco da retrospectiva: sabendo que o projeto falhou, qualquer ferramenta acha lacunas. O estudo que falta é o que desenha o mapa **antes**, guarda em envelope fechado e abre no fim.

A última linha merece outra, porque o livro se apoia nela para dizer que consciência do cenário e desempenho andam juntos [@wardley2018, cap. 11]. Quem entrevistou, deu as notas e leu o gráfico foi a mesma pessoa. O valor de mercado comparado foi o dos sete anos **anteriores**, e uma empresa que já vinha crescendo pode parecer mais consciente na entrevista. A figura mostra regiões de alta e de queda, sem tamanho de efeito nem teste. O autor fala em evidência fraca [@wardley2018, cap. 11].

O próprio livro traz o dado que muda a leitura. Em um levantamento informal com cerca de 600 empresas, só quatro tinham algo parecido com um mapa, e eram modelos mentais [@wardley2018, cap. 18]. Se quase ninguém mapeava, o estudo de 2012 mediu o quanto as empresas entendiam o próprio mercado. Ele não mediu o efeito de desenhar mapas. A dedução é da aula.

## O desenho convence mais do que explica
Se não há prova de que o mapa melhora a decisão, há pistas sobre o que um desenho faz com uma sala. Sebastian Kernbach, Martin Eppler e Sabrina Bresciani apresentaram a mesma estratégia a 76 gerentes, com o mesmo texto em três formatos: lista de tópicos, metáfora visual e diagrama no tempo. Quem viu um desenho prestou mais atenção, lembrou melhor e **concordou mais** com a estratégia. Na compreensão, não houve diferença significativa [@kernbach2014].

Leia as duas últimas frases juntas. O desenho aumentou a concordância sem aumentar o entendimento. Para quem quer convencer, é ótimo. Para quem quer decidir bem, é um alerta: a sala que acena com a cabeça diante de um mapa bonito pode estar aceitando, e não entendendo. O experimento não usou mapas de Wardley e mostrou a estratégia pronta, em vez de construí-la em grupo. A transferência é hipótese da aula.

Paula Jarzabkowski e Sarah Kaplan dão a explicação mais ampla. Uma ferramenta de estratégia não é neutra: ela destaca umas coisas e apaga outras, e quem a escolhe pode usá-la para avançar um interesse próprio, ganhar legitimidade ou fechar uma discussão [@jarzabkowski2014, p. 5-6 e 22]. As autoras propõem parar de perguntar se a ferramenta foi usada "certo" e olhar os vários resultados do uso. Um mapa pode fracassar como previsão e funcionar como acordo entre duas diretorias. Pode também funcionar muito bem para quem segura a caneta.

::: exemplo Três sinais de que o mapa virou argumento
A peça da diretoria que propõe está sempre em gênese, e a da rival, em commodity. As fichas de evidência aparecem só para as posições contestadas. O mapa mudou depois da decisão, e não antes.
:::

## Dois mapas da mesma feira, e quem segura a caneta
Na quinta-feira, a parede da Feira da Serra tem dois mapas. Foram feitos na mesma semana, por gente séria, sobre as mesmas peças.

| Peça | No mapa de Talita, das entregas | No mapa de Jonas, das barracas |
|---|---|---|
| Hora de chegada | Sob medida: construir | Produto: contratar |
| Prever sobras | Produto: contratar | Gênese: construir |

A verba dá para construir **uma**. Cada mapa manda construir a peça de quem o desenhou. Olhe de novo os três sinais do exemplo acima: o primeiro está na parede.

Seria cômodo concluir que os dois trapacearam. Não foi assim. Talita testou dois produtos de rota nas ladeiras e viu os dois errarem. Dos programas de previsão de sobras, ela só leu os anúncios. Jonas fez o contrário. Joga fora comida toda semana e já ouviu três vendedores que não entendem de feira. Sobre rotas, leu os anúncios. Cada um conhece os defeitos das ofertas da própria área e as promessas das ofertas da outra. Um mapa honesto feito de um lado só sai torto do mesmo jeito.

### "E você, Marli, trabalha para quem?"
Marli vai juntar os dois mapas em um. Antes que comece, Jonas pergunta. As horas dela saem da verba das entregas, e isso todo mundo sabia sem dizer.

Marli tem três saídas razoáveis.

**Declarar e seguir.** "Minhas horas são pagas pela Talita. Vou me esforçar para ser justa." É o costume, e parece suficiente.

**Sair.** Chamar alguém de fora para desenhar tudo. Custa três semanas, e a pessoa não conhece nem a ladeira nem o tomate.

**Declarar e largar a caneta onde ela decide.** Marli conduz a conversa e desenha as peças em que ninguém discorda. Para as duas em disputa, Talita procura fatos sobre previsão de sobras, e Jonas, sobre hora de chegada. Depois, uma cooperativa vizinha, que não ganha com nenhuma das duas, posiciona as peças lendo só as fichas, sem saber quem escreveu.

### Declarar o interesse ajuda ou atrapalha?
A primeira saída tem um problema medido. Daylian Cain, George Loewenstein e Don Moore mostraram, em um experimento, que quem recebe um conselho desconta pouco o interesse de quem o dá, mesmo avisado. E que o aviso pode piorar o conselho: quem declarou sente que já cumpriu a obrigação e exagera mais [@cain2005].

A história não acaba ali. Em 2019, Sunita Sah publicou uma série de estudos em que a declaração ora aumentou, ora diminuiu a parcialidade. Dependia do que as pessoas entendiam ser o costume daquele lugar: "primeiro quem me consulta" ou "cada um por si". Entre profissionais de finanças e de medicina, declarar **em geral diminuiu** a parcialidade [@sah2019].

Dos dois trabalhos lemos o resumo, e nenhum trata de mapas. Juntos, eles sugerem que a declaração de Marli é necessária e não encerra o assunto. Ela funciona melhor onde já se espera que quem conduz sirva à sala inteira. E não substitui uma leitura feita por quem não tem o que ganhar.

### O que ficou decidido
Marli escolheu a terceira. As fichas trocadas renderam uma surpresa em cada lado. Jonas achou um serviço de rotas que aceita marcar ladeiras. Talita descobriu que nenhum programa de sobras lê venda feita em dinheiro. A cooperativa vizinha pôs as duas peças em "sob medida". O mapa, portanto, não desempatou. A decisão passou para onde devia estar: quantas famílias esperam em casa, quanta comida vai fora e quem responde pela escolha.

**O preço.** Uma semana a mais. Talita disse a Marli, com alguma mágoa: "eu pago as suas horas e saí com menos do que tinha". Uma pessoa de fora viu números que a feira não costuma mostrar. E a sala perdeu o conforto de deixar um desenho decidir por ela.

::: exercicio Declare e largue
Você conduz uma escolha entre duas ferramentas. Uma delas é da área que paga o seu salário. Escreva a sua fala de abertura em até cinco frases: o interesse, o que você fará, o que **não** fará, quem fará no seu lugar e como alguém pode contestar.
:::

::: solucao
Um exemplo: "Antes de começar: sou paga pela área de Operações, que prefere a ferramenta A. Vou conduzir a conversa e cuidar do prazo. Não vou dar nota nem escrever a comparação final. Quem dá as notas são a Vera e o Caio, que não usam nenhuma das duas, e eles recebem as fichas sem o nome de quem escreveu. Se acharem que puxei a conversa para um lado, digam na hora ou à Joana, que responde pela decisão."

**Correção, de 0 a 5.** Diz o interesse com o fato, e não com "posso ter algum viés" (1). Separa o que conduz do que não decide (1). Alguém sem interesse faz a parte sensível (1). Há um caminho para contestar que não passa só por você (1). Diz quem responde pela decisão (1).
:::

**Um degrau acima.** Uma principal trata a neutralidade como arranjo, e não como virtude: pergunta quem paga, quem escolhe as peças e quem desenha por último, antes de prometer isenção. Quem dirige a feira tem outra pergunta a responder. Abriu uma verba para "a peça mais estratégica" e pediu que cada área defendesse a sua. Depois, pôs as horas de quem faz a ponte na conta de uma delas, porque era ali que havia saldo. Os dois mapas tortos são a resposta certa a esse pedido. Pagar a ponte com dinheiro comum custa pouco, e é o tipo de decisão que ninguém nota até o dia em que alguém pergunta para quem Marli trabalha.

## A teoria rival tem mais evidência, e o efeito também é pequeno
A teoria dos custos de transação já foi testada centenas de vezes. Russell Crook e colegas juntaram 143 estudos em uma metanálise. As previsões centrais se confirmam: ativo específico, incerteza sobre o comportamento e frequência vêm com mais integração. E organizar do jeito previsto vem com desempenho melhor, em uma correlação corrigida de **0,13** [@crook2013, p. 71]. As autorias descrevem o efeito como real e modesto, e pedem que a teoria seja somada a outras [@crook2013, p. 73].

Um resultado lateral interessa ao mapa. A incerteza **tecnológica**, a que o mapa tenta desenhar, sozinha quase não pesou na escolha entre fazer e comprar nos estudos reunidos [@crook2013, p. 71]. Uma leitura é que as pessoas a ignoram, e então o mapa preenche uma falta. Outra é que ela importa menos do que se diz. Os dados não separam as duas.

Fica uma lição de humildade para qualquer método. Se a teoria mais testada do assunto explica uma fatia pequena do desempenho, nenhum quadro de quatro colunas vai decidir sozinho.

## No Brasil, contratar muito veio com entregar pior, em um dos anos
O setor público brasileiro oferece uma medida rara. Em dissertação na Fundação Getulio Vargas, Leonardo Alamy Martins cruzou o nível de terceirização da área de tecnologia de 120 órgãos federais com a capacidade de prestar serviços digitais. Em 2018, mais terceirização veio com **menos** capacidade. Em 2021, a relação não apareceu, e só a capacidade de gerenciar projetos se manteve ligada a melhores resultados [@martins2022].

O autor declara os limites: a terceirização foi medida por um indicador indireto, e o desempenho vem de questionário de autoavaliação do tribunal de contas. Um resultado que some de um ano para o outro pede cuidado. O que os dois anos têm em comum é a peça de dentro: saber conduzir o projeto. É a distinção de Fine e Whitney, com dado brasileiro. Contratar capacidade funciona quando o conhecimento fica.

Bruno Rebello entrevistou gestores de 20 instituições federais sobre como elas produzem software. Encontrou um movimento de saída do modelo de fábrica de software, que compra sistema por encomenda, em direção a equipes conjuntas. O modelo que serve depende da capacidade interna de cada órgão [@rebello2023, p. 157-159]. E Jaciane Costa, em tese na UFRGS, estudou sete empresas e viu a inovação aparecer na relação entre cliente e fornecedor [@costa2012]. Para o mapa, os três trabalhos dizem a mesma coisa: a pergunta não termina em "contratar". Falta escrever **com quem dentro de casa** a peça vai conversar.

## Quem fica fora do quadro
O mapa parte de quem usa. Outras pessoas ficam de fora do desenho, e a decisão cai sobre elas.

- **Quem faz o trabalho.** Mover uma peça para "contratar" pode significar o fim do posto de alguém. A Dona Cida mantém a planilha há 14 anos. Se a conversa chama o trabalho dela de "commodity" sem que ela esteja na sala, o mapa errou de estágio e de modos.
- **Quem trabalha no fornecedor.** Preço baixo de uma peça padronizada às vezes vem de trabalho mal pago ou de moderação de conteúdo invisível. O eixo não tem lugar para isso. A ficha pode ter.
- **Quem usa e não paga.** Hruby e Kiehn notam que o mapa distingue usuário de cliente, e que ele não descreve as trocas entre eles [@hruby2021, p. 3-4]. Em um serviço público ou gratuito, a pessoa atendida pode não ter como escolher outro.

Há ainda o uso dos estágios para classificar **gente**. O livro propõe três atitudes, a de quem explora, a de quem consolida e a de quem industrializa, e recomenda montar equipes com isso em mente [@wardley2018, cap. 4]. Como lembrete de que trabalhos diferentes pedem métodos diferentes, ajuda. Como etiqueta fixa em uma pessoa, não encontramos nesta busca evidência que o sustente, e o risco é conhecido de qualquer rótulo: a etiqueta decide quem recebe a tarefa interessante. Classifique a peça. Pergunte à pessoa.

::: limite Quando não vale a pena mapear
Quando a decisão já foi tomada e o mapa só vai enfeitá-la. Quando há uma única alternativa por lei ou por contrato. Quando ninguém na sala conhece o mercado, porque três palpites não viram evidência. E quando a pergunta é de prazo ou de dinheiro: uma conta resolve, e o mapa a atrasa.
:::

# agora
## Exercícios, do reconhecimento à prova
::: exercicio Quatro frases sobre a mesma peça
O posto de saúde do bairro usa uma agenda eletrônica. Diga qual das quatro ideias da primeira parte (difusão, evolução, maturidade, idade) cada frase descreve: (a) "usamos desde 2015"; (b) "sete de cada dez postos da cidade já têm"; (c) "há vinte empresas que vendem, com contrato parecido"; (d) "a recepção erra um horário por mês".
:::

::: solucao Só uma fala do estágio
(a) idade, (b) difusão, (c) evolução, (d) maturidade de processo. Só a (c) ajuda a posicionar a peça no eixo horizontal. A (b) engana mais, porque parece falar de mercado: ela mede quantos postos adotaram, e não se a atividade está padronizada. Uma peça sob medida pode estar em sete de cada dez postos, feita sete vezes de jeitos diferentes.
:::

::: exercicio Mapa ou invenção?
Uma equipe desenhou: pessoa, no alto; "aplicativo", logo abaixo; "banco de dados", acima do aplicativo; "nuvem", à direita; "marca forte", à esquerda, sem linha. Aponte três problemas usando a definição da aula.
:::

::: solucao Altura, âncora e peça solta
**Altura.** O aplicativo precisa do banco de dados, e o banco está acima. A regra "se A precisa de B, A fica acima" foi quebrada. **Âncora.** Há uma pessoa, e falta a necessidade: "aplicativo" é o que a equipe oferece. **Peça solta.** "Marca forte" não tem relação com nada. Ou alguém escreve de que peça ela depende e qual depende dela, ou ela sai. Um quarto problema é o nome "nuvem", que junta processamento, armazenamento e serviços em estágios diferentes.
:::

::: exercicio Até quanto gastar
Uma escola quer construir um sistema próprio de matrícula. Ele economiza 50 mil por ano em relação ao produto genérico, e $\delta = 0{,}9$. A equipe acredita em 20% de chance por ano de surgir um produto que atenda às regras da rede. (a) Qual é o teto para construir? (b) A proposta custa 220 mil. Que chance por ano faria a conta empatar?
:::

::: solucao Conta e pergunta
(a) $50 / (0{,}1 + 0{,}18) = 50/0{,}28 \approx 178{,}6$ mil. A proposta de 220 mil passa do teto. (b) $q^{*} = (50/220 - 0{,}1)/0{,}9 \approx 14\%$. A escola só deveria construir se acreditar que a chance é menor que 14% ao ano, o que equivale a esperar uns sete anos. A boa resposta termina com uma busca: quem já vende para redes com regra parecida?
:::

::: exercicio Duas notas e um chefe
Cinco pessoas posicionaram a mesma peça: 2, 2, 2, 2 e 0. A diretora diz: "quatro contra um, é produto". O que você pergunta antes de concordar?
:::

::: solucao A nota sozinha pode ser a informada
A leitura do meio é 2, e o mapa pode registrar 2. Ainda faltam duas perguntas. As cinco leituras foram independentes, ou quatro pessoas repetiram a primeira? E que fato está por trás do 0? Se quem deu 0 é a única que trabalhou com a peça e viu que os produtos à venda não atendem ao caso, a peça tem duas partes, e a maioria votou sobre uma delas. Distância 2 na ficha é um convite para dividir a peça.
:::

::: exercicio Ache a circularidade
Uma consultoria afirma: "analisamos 40 empresas e, em todas, as peças em commodity tinham muitos fornecedores e preço padrão. Isso valida o modelo de estágios". Qual é o problema?
:::

::: solucao O critério apareceu duas vezes
As peças foram postas em commodity **porque** tinham muitos fornecedores e preço padrão. Encontrar essas características depois é encontrar o critério de entrada. É a objeção que o próprio livro chama de razoável [@wardley2018, cap. 3]. Para testar, use um critério para posicionar e **outro** para conferir. Por exemplo: posicione pelo número de fornecedores e confira, dois anos depois, se o preço caiu ou se o contrato se padronizou.
:::

## Uma questão de qualificação: a cooperativa de ônibus
::: exercicio Prever a lotação
A Rota Mansa, cooperativa de ônibus fictícia, quer avisar às pessoas quão cheio virá o próximo carro. Os números são inventados.

- **Leituras.** Três pessoas deram 1, 1 e 3 para "prever lotação". Quem deu 3 viu dois produtos em uma feira do setor.
- **Teste.** Um dos produtos foi testado por duas semanas em uma linha plana. Errou pouco. Nas linhas com escola, não foi testado.
- **Custo.** Construir: 500 mil. Comprar: 90 mil por ano, com multa de saída de dois anos de contrato. A peça própria pouparia 110 mil por ano.
- **Gente.** A cooperativa tem duas pessoas que entendem os dados das catracas. Uma se aposenta em dez meses.
- **Regra.** A prefeitura discute exigir de todas as empresas um formato único para dados de lotação. Não há data.

A diretoria pergunta: construir, comprar ou esperar? Escreva um parecer de até uma página, com a decisão, o que falta saber e a condição que faria você mudar.
:::

::: solucao Uma resposta defensável e as rivais
**Dividir a peça.** As leituras 1, 1 e 3 indicam duas peças: prever lotação em linha comum, onde já há produto, e em linha com escola, onde ninguém mostrou que funciona. A leitura do meio esconde isso.

**A conta.** Com $\delta = 0{,}9$, construir por 500 mil para poupar 110 mil por ano exige $q^{*} = (110/500 - 0{,}1)/0{,}9 \approx 13\%$ de chance por ano, ou menos, de a vantagem acabar. Há dois produtos na feira e uma norma em discussão. É difícil sustentar que a chance seja tão baixa. Construir tudo não se defende com esses dados.

**A dependência.** Se a pessoa que se aposenta levar o conhecimento, comprar vira dependência por conhecimento, o pior canto da matriz de Fine e Whitney. O prazo mais urgente do caso é o de dez meses, e ele não está em nenhum eixo.

**Uma decisão possível.** Comprar para as linhas comuns, **só** com contrato de um ano ou multa menor e exportação dos dados no formato que a prefeitura discute. Testar o produto em duas linhas com escola por um mês. Pôr as duas pessoas para documentar as catracas agora. Não construir por seis meses.

**Outra resposta defensável.** Construir só a parte das escolas, em tamanho pequeno, com o argumento de que ensina a cooperativa a avaliar fornecedores e retém quem sabe. Custa mais e protege o conhecimento. Vale tanto quanto a primeira, se vier com teto de gasto e data de parada.

**O que mudaria a conclusão.** A norma sair com data: esperar fica mais barato. O teste nas escolas ir bem: some o motivo para construir. O fornecedor recusar a exportação: comprar perde a defesa.

**Critérios de correção (10 pontos).** Dividir a peça (2). Usar a conta com $q$ explícito, sem fingir que o conhece (2). Ver a aposentadoria como risco de conhecimento (2). Tratar a saída e a norma (2). Dar condição observável de mudança (2). Quem escolher "é commodity, compre" ou "é estratégico, construa" sem esses passos fica com no máximo 4.
:::

## Na segunda-feira: noventa minutos e seis pessoas
Um roteiro para o primeiro mapa. Os tempos são sugestão da aula.

1. **Antes.** Escolha uma decisão que ainda está aberta. Convide quem usa, quem opera, quem compra e quem conhece o mercado.
2. **Dez minutos.** Escreva a pessoa e a necessidade. Se a frase contiver o nome de um sistema, refaça.
3. **Vinte minutos.** Ligue as peças para baixo, só até o que vocês controlam ou contratam.
4. **Quinze minutos, em silêncio.** Cada pessoa posiciona as peças sozinha e escreve um fato por posição.
5. **Vinte minutos.** Comparem. Falem só das peças com distância 2 ou mais. Tentem dividir cada uma.
6. **Quinze minutos.** Para as três peças que mudam a decisão, preencham a ficha, com custo de sair e o que faria mudar.
7. **Dez minutos.** Escrevam a decisão, a data de revisão e quem não estava na sala e deveria estar.

Se no fim ninguém mudou de ideia sobre nada, faça a pergunta do próprio autor do método: valeu a tarde? O livro sugere abandonar a prática nesse caso, e essa honestidade é uma das melhores coisas dele.

::: experimento Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Pessoas independentes posicionam a mesma peça no mesmo estágio, e a ficha de evidência aumenta o acordo? **Método.** Vinte peças descritas em meia página, sem dizer o estágio. Quarenta pessoas com experiência em tecnologia, sorteadas em dois grupos: um recebe só a definição dos estágios, o outro recebe também a ficha para preencher. **Medida.** Alfa de Krippendorff ordinal em cada grupo, com intervalo de confiança por reamostragem. **Previsão registrada antes.** O acordo com ficha é maior. **Ameaças.** Quem prepara as descrições pode entregar a resposta sem querer; peças escolhidas por fama inflam o acordo; quarenta pessoas do mesmo curso não representam o mercado. **Por que importa.** Se o acordo for baixo nos dois grupos, qualquer estudo que use a posição como dado precisa dizer quem a posicionou.
:::

# lembrar
## O que está assentado, o que se discute e o que ninguém mediu
**Provado, dentro das hipóteses.** A leitura do meio não depende da numeração dos estágios. O caminho mais longo respeita as dependências. Com chance constante de o mercado alcançar a sua peça, o teto para construir cai na forma que você demonstrou.

**Medido.** Trocar de fornecedor de nuvem é raro no Reino Unido [@cma2025]. Alinhar o arranjo às características da transação vem com desempenho um pouco melhor [@crook2013]. Apresentar estratégia com desenho aumenta atenção, lembrança e concordância, e não a compreensão [@kernbach2014].

**Opinião de especialista.** A lista dos estágios, a regra de que tudo evolui, as recomendações de método por estágio e a ideia de que o mapa melhora a estratégia. São úteis, e ainda não têm teste independente que tenhamos encontrado.

::: debate Um método sem prova merece uso?
Uma pessoa rigorosa pode dizer que não: adotar o que ninguém testou é moda. Outra pode responder que quase nenhuma ferramenta de estratégia foi testada, e que a alternativa real não é um método provado, e sim uma conversa sem método nenhum. Jarzabkowski e Kaplan oferecem uma terceira saída: pergunte o que a ferramenta **faz** com o grupo, e não só se ela acerta [@jarzabkowski2014, p. 3].

A posição desta aula é prática. O mapa custa uma tarde. Um mapa com fichas deixa registro do que se acreditava, e esse registro permite descobrir que se estava errado. Vale a tarde se a equipe voltar a ele. Se ninguém for conferir, o que sobra é o efeito do desenho bonito sobre a sala.
:::

## Problemas em aberto, com um caminho para cada um
| Pergunta | Quem a trata como aberta | Como investigar | O que ameaça a resposta |
|---|---|---|---|
| O mapa melhora a decisão? | McLeod pede validação empírica do uso [@mcleod2025, p. 11] | Equipes sorteadas para decidir com mapa e sem mapa, com a decisão avaliada às cegas | Decisões de laboratório são curtas; as reais demoram a dar resultado |
| A posição é a mesma para pessoas diferentes? | Kay e Sun apontam a subjetividade do posicionamento [@kay2024, p. 51] | O projeto da seção anterior | Peças famosas inflam o acordo |
| Setores convergem para um desenho só, e em que nível? | Murmann e Frenken mostram que a literatura não concorda nem nos termos [@murmann2006] | Seguir as partes de um produto por décadas, com a mesma definição em todos os níveis | Dados antigos registram os sobreviventes |
| Por que tão pouca gente troca de nuvem, mesmo com a taxa menor? | A autoridade britânica segue acompanhando, com nova avaliação prevista para 2027 [@cma2026, p. 4-5] | Comparar trocas antes e depois da mudança de contrato, por tamanho de cliente | A melhora pode vir de ferramentas novas, e não do contrato |

A última linha é a mais próxima de quem trabalha com arquitetura, porque o dado está sendo produzido agora. Se a troca continuar rara sem a taxa, o que prende é técnico: interface, identidade, gente treinada. Nesse caso, o custo de sair se decide no desenho do sistema, e não na negociação com o fornecedor.

## O que faria esta aula mudar de conclusão
A aula recomenda o mapa como instrumento de conversa e registro, e não de previsão. Dois resultados a fariam ir além. Um estudo com previsões escritas antes, em que posições no mapa acertassem a mudança de estágio melhor que o palpite "nada muda". E um experimento em que equipes com mapa escolhessem melhor, e não só concordassem mais.

Um resultado a faria recuar: a descoberta de que a posição dada por pessoas experientes e independentes é quase aleatória. Seria o fim do eixo horizontal como dado. A cadeia de dependências, o lado do mapa que ninguém discute, continuaria valendo.

Para levar: comece pela pessoa, desenhe do que cada coisa depende, faça cada um avaliar sozinho, escreva o que faria você mudar de ideia. E ponha, ao lado de cada peça comum, a pergunta que o eixo não faz: **se eu quiser sair, como saio?**
