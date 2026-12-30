# ideia
## Um mapa de relações é um conjunto de respostas, e não um retrato da empresa
O desenho com bolinhas e setas parece uma radiografia. Ele é outra coisa: um resumo do que algumas pessoas responderam a *uma* pergunta, em um certo período. Mude a pergunta, e o desenho muda.

::: definicao Mapa de relações, nesta aula
É formado por quatro partes: um conjunto de pessoas, uma pergunta sobre um tipo de relação, um período e a lista de quem respondeu. Há uma seta de A para B quando A respondeu que a relação existe com B.
:::

A definição é da aula, e a quarta parte costuma faltar nos relatórios. Sem ela, uma seta ausente quer dizer duas coisas opostas: "não há relação" ou "ninguém respondeu".

A ideia de desenhar quem se liga a quem é atribuída ao psiquiatra Jacob Moreno, que imaginava mapear a cidade de Nova York inteira. A antropologia chegou a uma noção parecida por conta própria, e a matemática dos grafos trouxe as contas [@cross2002, p. 26]. Dentro das empresas, uma referência antiga é o estudo da fábrica de Hawthorne, publicado em 1939, em que alguém anotou até quem jogava com quem na sala de montagem [@borgatti2006, p. 2 do manuscrito]. Repare no detalhe. Desde o começo, o assunto mistura trabalho e vida pessoal, e quem é observado raramente segura o lápis.

A palavra "influência" esconde pelo menos quatro perguntas. Cada uma produz um mapa, e a mesma pessoa pode ser central em um e invisível em outro.

| Pergunta | O que o mapa mostra | Quem aparece no caso da cooperativa |
|---|---|---|
| "a quem você pergunta quando tem dúvida sobre um pedido?" | conselho sobre o trabalho | Rute, Lia e Ivo |
| "quem precisa assinar?" | autoridade | as coordenações e a tesouraria |
| "com quem você falaria se algo desse muito errado?" | confiança | a folha não diz |
| "a opinião de quem muda a sua?" | persuasão | a folha não diz |

A folha de Nilza responde só à primeira linha. Dizer, a partir dela, que "Rute é a líder informal" seria responder à quarta pergunta com dados da primeira.

## O cargo e a rede não são dois mundos separados
A frase "o organograma mostra quem manda, a rede mostra como o trabalho acontece" ajuda a começar. Levada longe demais, ela inventa uma empresa secreta por baixo da oficial. As pesquisas mostram mistura.

David Krackhardt estudou uma pequena empresa de tecnologia, com 36 pessoas, das quais 33 responderam. Todas avaliaram a influência de todas. O cargo, sozinho, explicou 43% da variação nessa reputação. A posição nas redes de conselho e de amizade acrescentou 17 pontos [@krackhardt1990, p. 353 a 355]. E as duas redes se comportaram de modos diferentes. Quem estava no centro da rede de *conselho* costumava ser também quem tinha cargo mais alto. O centro da rede de *amizade* quase não acompanhava o cargo, e foi ele que trouxe informação nova sobre a reputação [@krackhardt1990, p. 356].

A dissertação de Juliana Mayumi Nishi, na UFSM, comparou uma escola pública, com 66 pessoas, e uma privada, com 73. A estrutura formal influenciava as relações informais, sobretudo na escola privada. Os laços, porém, não se sustentavam só pelo cargo: contavam também qualidades pessoais [@nishi2014, p. 9]. Um detalhe vale a leitura. Na escola pública, que não tinha organograma nos documentos, a terceira maior pontuação de intermediação na rede de informação era de uma oficial de cozinha, logo abaixo da coordenação e da direção [@nishi2014, p. 70 e 83].

Em uma prefeitura pequena dos Estados Unidos, 143 pessoas disseram a quem recorriam para obter informação, com 92% de resposta. Travis Whetsell e colegas testaram o que previa cada ligação. O fator mais forte foi trabalhar no mesmo departamento. Contaram também o nível do cargo e um detalhe curioso: as pessoas pediam informação a quem já precisavam pedir *permissão* [@whetsell2021, p. 28 a 31 do manuscrito]. O caminho da dúvida segue, em boa parte, o caminho da autorização.

Há uma explicação para a mistura. Adam Kleinbaum e colegas analisaram as mensagens de milhares de pessoas em uma grande empresa de tecnologia. Partiram da ideia de que setor, função e escritório delimitam com quem se pode conversar, e que a escolha pessoal opera *dentro* desses limites [@kleinbaum2013].

A consequência prática é desta aula. **Quando o mapa mostra um buraco entre duas áreas, olhe primeiro para o que o cargo, a sala, o turno e a meta impedem.** Pedir que as pessoas "conversem mais" é barato e deixa a causa no lugar.

## "Central" quer dizer três coisas, e elas podem apontar três pessoas
A palavra "central" parece ter um sentido só. A análise de redes usa pelo menos três medidas clássicas:

- **grau**: com quantas pessoas alguém tem ligação direta;
- **proximidade**: a que distância, em média, a pessoa está de todas as outras;
- **intermediação**: em quantos caminhos mais curtos, entre outras duas pessoas, ela está no meio.

Krackhardt desenhou uma rede de dez pessoas, em forma de pipa, em que cada medida elege uma pessoa diferente. Foi a menor que ele encontrou com essa propriedade [@krackhardt1990, p. 351].

```svg alt="Dez pessoas em forma de pipa: D tem seis ligações; F e G estão mais perto de todas; H fica entre o corpo e a rabiola" legenda="A mesma rede dá três pessoas diferentes, conforme o que se mede. Desenho da aula, a partir do exemplo de Krackhardt (1990)."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><path d="M38 92L38 170" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M38 92L92 48" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M38 92L122 131" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M38 92L192 86" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M38 170L122 131" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M38 170L92 214" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M38 170L192 176" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M92 48L122 131" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M92 48L192 86" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M122 131L92 214" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M122 131L192 86" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M122 131L192 176" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M92 214L192 176" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M192 86L192 176" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M192 86L258 131" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M192 176L258 131" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M258 131L318 131" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M318 131L375 131" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><circle cx="38" cy="92" r="17" fill="#2a3139" stroke="#94a3b8" stroke-width="2.5"/><text x="38" y="97" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">A</text><circle cx="38" cy="170" r="17" fill="#2a3139" stroke="#94a3b8" stroke-width="2.5"/><text x="38" y="175" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">B</text><circle cx="92" cy="48" r="17" fill="#2a3139" stroke="#94a3b8" stroke-width="2.5"/><text x="92" y="53" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">C</text><circle cx="92" cy="214" r="17" fill="#2a3139" stroke="#94a3b8" stroke-width="2.5"/><text x="92" y="219" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">E</text><circle cx="122" cy="131" r="17" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="122" y="136" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">D</text><circle cx="192" cy="86" r="17" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="192" y="91" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">F</text><circle cx="192" cy="176" r="17" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="192" y="181" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">G</text><circle cx="258" cy="131" r="17" fill="#43203a" stroke="#f472b6" stroke-width="2.5"/><text x="258" y="136" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">H</text><circle cx="318" cy="131" r="17" fill="#2a3139" stroke="#94a3b8" stroke-width="2.5"/><text x="318" y="136" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">I</text><circle cx="375" cy="131" r="17" fill="#2a3139" stroke="#94a3b8" stroke-width="2.5"/><text x="375" y="136" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">J</text><text x="14" y="22" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">D: mais ligações (6)</text><text x="386" y="58" font-size="15" fill="#34d399" text-anchor="end" font-weight="700">F, G: mais perto de todos</text><text x="386" y="226" font-size="15" fill="#f472b6" text-anchor="end" font-weight="700">H: mais no meio</text><text x="200" y="276" font-size="15" fill="#a9b7c6" text-anchor="middle">um desenho, três respostas</text></svg>
```

Qual delas é "a central"? Depende do que circula. Stephen Borgatti mostrou que cada fórmula supõe, em silêncio, um tipo de trânsito. A intermediação clássica supõe um pacote que segue pelo caminho mais curto até um destino conhecido. Fofoca, conselho e ajuda não andam assim: dão voltas, repetem-se, chegam a várias pessoas ao mesmo tempo. Por isso, as medidas mais usadas não servem para boa parte daquilo que se quer estudar com elas [@borgattifluxo2005, p. 55 e 69].

Fica uma regra de leitura. Diante de um relatório que diz "fulana é a pessoa mais central", pergunte: **central para o quê, e o que passa por essa ligação?** Se ninguém souber responder, o número ainda não quer dizer nada.

## A ligação fraca traz notícia, e a forte traz ajuda
Ivo fala pouco com cada oficina. Parece uma relação menor do que a de Rute com as colegas de banca. Uma tradição famosa da sociologia, aberta por Mark Granovetter, diz que essas ligações fracas são as que trazem novidade, porque ligam a gente que sabe outras coisas [@kwon2020, p. 14].

A ideia ganhou um teste raro. Karthik Rajkumar e colegas analisaram experimentos do LinkedIn que variavam ao acaso as sugestões de contato, com mais de 20 milhões de pessoas em cinco anos. Ligações mais fracas de fato aumentaram a mudança de emprego, até certo ponto. Depois dele, enfraquecer mais não ajudava. E o efeito dependia do setor: em atividades menos digitais, foram as ligações *fortes* que ajudaram [@rajkumar2022].

Trocar de emprego não é corrigir a medida de um casaco. A parte que serve aqui é a condição. Para *descobrir* o que falta no sistema, procure quem circula entre grupos. Para que uma oficina *confie* na troca, procure quem já tem a confiança dela. São duas listas de conversa, e quase nunca com os mesmos nomes.

## Quem tem o mapa na mão ganhou poder
A descoberta mais incômoda de Krackhardt não foi sobre quem está no centro. Ele pediu a cada pessoa que descrevesse a rede *inteira*: quem procura quem. Depois comparou cada descrição com a rede formada pelas ligações que os dois lados confirmavam. Pessoas que enxergavam melhor a rede de conselho eram vistas como mais influentes, mesmo descontando o cargo e a posição. A precisão acrescentou 8 pontos à explicação [@krackhardt1990, p. 354 e 355].

É um estudo com 33 pessoas de uma empresa, e ele mesmo avisa que a associação não prova causa [@krackhardt1990, p. 357]. O argumento, porém, é claro: saber quem apoia quem permite prever resistência, achar aliados e perceber onde um grupo é frágil [@krackhardt1990, p. 343]. Ele chama isso de um poder sobre o poder dos outros [@krackhardt1990, p. 359].

Leia de novo pensando em Nilza. Antes da pesquisa, ela coordenava uma troca de sistema. Depois, ela é a única pessoa que sabe que as duas oficinas dependem de Ivo. **Ela pode usar isso para ouvi-lo, e pode usar para contorná-lo.** O mapa é o mesmo.

É por isso que "sem manipular" não pode ser um enfeite no título. O mapa cria uma diferença de poder entre quem o tem e quem está nele. Há duas maneiras honestas de tratar essa diferença. Uma é diminuí-la, mostrando o mapa às pessoas. A outra é limitá-la, com finalidade escrita, prazo e destruição. As duas juntas funcionam melhor.

## A pessoa do meio pode juntar ou separar
Ivo ocupa a posição que a pesquisa chama de **corretagem**: ficar entre pessoas que não se falam. A vantagem tem duas origens possíveis. Uma é ver informação variada. A outra é controlar o que passa [@kwon2020, p. 14]. A segunda permite um jogo antigo, o de manter os dois lados afastados e lucrar com a distância.

David Obstfeld deu nome ao comportamento contrário: a pessoa que está no meio e *apresenta* os dois lados. Em uma área de engenharia de uma fabricante de automóveis, essa disposição de juntar previu participação em inovação, ao lado de redes densas e de conhecimento variado [@obstfeld2005].

A posição é igual. O que muda é o que a pessoa faz com ela, e isso **não aparece no desenho**. Nenhuma medida de rede distingue quem conecta de quem segura. Só a conversa distingue. Por isso o mapa é um roteiro de conversas, e nunca um veredito sobre alguém.

## O que fica com as aulas vizinhas
Fazer a lista de quem tem interesse ou direito é [aula:stake]. Saber quem assina é [aula:quemdecide]. Como convencer sem mandar, e a discussão geral sobre onde começa a manipulação, estão em [aula:influencia]. Conhecimento concentrado em uma pessoa é [aula:pessoachave]. Aqui o assunto é um: **descobrir a quem as pessoas recorrem, com a permissão delas, e não fazer com esse mapa nada que elas não aceitariam ver.**

# imagine
A banda acerta no principal. O cartaz não mente: o maestro é mesmo o maestro. Ele mostra uma relação, a de quem conduz, e o telefone mostra outra, a de quem resolve a falta de um trompete. Ninguém precisa escolher entre as duas.

Ela engana em três pontos.

**Jonas é conhecido de todo mundo.** Na banda, o vizinho de cadeira responde. Em uma empresa com quatro turnos e duas cidades, quem faz a ponte pode ser desconhecido até para quem depende dele. É a situação em que um mapa ajuda.

**Na banda, ninguém demite Jonas.** O mapa de uma empresa vai parar na mesa de quem define salário, turno e contrato. A mesma frase, "todos ligam para ele", vira elogio na banda e pode virar risco no trabalho: "então dependemos demais dele".

**A história não conta se Jonas gosta disso.** Talvez ele tenha orgulho. Talvez seja a quinta noite seguida em que o telefone toca no jantar. A analogia mostra a utilidade da ponte e esconde o preço que ela paga. A aula volta a isso em "Quebre de propósito".

# preveja
## O palpite de que a chefia enxerga melhor a rede
Antes de pedir um mapa, muita gente prefere perguntar à chefia: "quem influencia quem aqui?". Parece razoável. Quem está no alto vê mais gente.

Krackhardt esperava justamente isso. Escreveu que pessoas em cargos mais altos, e pessoas mais centrais, deveriam ter um retrato mais fiel da rede. Os dados não confirmaram nenhuma das duas coisas: nem o cargo nem a centralidade acompanharam de modo confiável a precisão [@krackhardt1990, p. 356]. Ele sugere uma explicação ligada ao tamanho. Em uma empresa de 36 pessoas, todo mundo se conhece, e a vantagem do alto pode aparecer em lugares maiores.

Rob Cross, Borgatti e Andrew Parker, que mapearam mais de 40 redes em 23 organizações, vão na mesma direção e repetem uma observação de Krackhardt com um colega: gestoras e gestores acertam as ligações de quem está muito perto e erram bastante além desse círculo [@cross2002, p. 26]. É relato de quem vende e estuda o método, e deve ser lido assim.

Use a dúvida como ferramenta. Antes de abrir as respostas, Nilza pode escrever em um papel quem ela *acha* que é procurado. A diferença entre o palpite e a folha é a parte útil do exercício. Se não houver diferença, ela economiza o mapa da próxima vez.

## O palpite de que a pessoa mais citada é a que mais importa
A pergunta da previsão mexe com esse palpite. Vale olhar o que cada número conta no caso, com as setas lidas como ligações de ida e volta.

| Pessoa | Vezes citada | Pares de colegas que perdem contato se ela faltar | Pares entre oficinas que perdem contato |
|---|---|---|---|
| Rute | 3 | 15 de 21 | 9 de 12 |
| Lia | 3 | 11 de 21 | 8 de 12 |
| Ivo | 1 | 12 de 21 | **12 de 12** |

Leia a terceira coluna antes de aplaudir a história. Por ela, a pessoa mais importante é **Rute**, e não Ivo. Ivo só aparece em primeiro lugar na quarta coluna, que responde a uma pergunta mais estreita: "quem liga uma oficina à outra?". A conta está demonstrada em "Veja acontecer".

A lição vai além de "conte pontes, e não citações". **Primeiro escreva a pergunta do projeto, depois escolha a medida.** O sistema novo ameaça o que passa *entre* as oficinas, e por isso a quarta coluna importa. Se o risco fosse perder a memória dos pedidos antigos, seria a segunda.

## O palpite de que o silêncio não quer dizer nada
Lia não respondeu. O impulso é tratar o vazio como sorteio: faltou uma, paciência. Há motivos para desconfiar.

Ronald Burt estudou 673 gestoras e gestores da cadeia de suprimentos de uma grande empresa de eletrônicos. Completaram as perguntas sobre rede 455, ou 68% [@burt2004, p. 12 da versão preliminar]. Ele foi olhar quem tinha faltado. Quem vivia em um círculo fechado, em que todos os contatos se conhecem, respondia menos. O padrão da ausência era parecido com o padrão das ideias mal avaliadas [@burt2004, p. 31 da versão preliminar]. As pessoas mais isoladas eram também as que menos apareciam para dizer que estavam isoladas.

No Brasil, a tese de Sonia Resende, na UnB, acompanhou uma secretaria de um órgão do Judiciário em três rodadas, de 2017 a 2019. Responderam 83 de 109 pessoas, depois 85 de 111 e 79 de 108 [@resende2020, p. 66]. Três em cada quatro é uma taxa alta. Ainda assim, a autora registra que um número razoável de respostas pode ter se perdido por receio de quebra de sigilo, porque esse tipo de pergunta expõe como cada pessoa é vista pelas outras [@resende2020, p. 139].

Lia achou que era uma avaliação. O receio dela é o mais documentado do assunto. **O buraco do mapa costuma ter forma, e a forma é a do medo ou a da distância.**

## O palpite de que quem faz a ponte leva a ideia até o outro lado
O estudo de Burt é citado como prova de que pontes geram boas ideias. Na empresa estudada, quem ligava grupos tinha ideias mais bem avaliadas por duas pessoas da alta gestão, e menos ideias descartadas [@burt2004, p. 29 a 31 da versão preliminar]. É a parte famosa.

A outra parte quase não circula. Dez meses depois, ele voltou e perguntou sobre 100 ideias: as mais bem avaliadas e as que vinham dos cargos mais altos. Em 16 casos, a pessoa era vista como alguém que tinha tentado levar a ideia adiante [@burt2004, p. 40 da versão preliminar]. As ideias nasciam no encontro entre grupos e eram contadas a colegas próximos. A empresa premiava quem fazia ponte e continuava dividida.

Para Nilza, isso é um aviso. Descobrir Ivo não resolve a correção da medida. Alguém precisa pôr na tela do sistema um lugar para ela. **Um mapa que termina em "agora sabemos" termina cedo demais.**

## Quem a gente imagina no centro
Falta um palpite sobre pessoas. Uma revisão da pesquisa sobre corretagem resume dois estudos de Raina Brands e Martin Kilduff: ao descrever de memória quem liga quem, as pessoas exageram a chance de os homens fazerem a ponte, em comparação com as mulheres [@kwon2020, p. 56]. O primeiro usou os relatos de 33 pessoas de uma empresa, e o segundo, os de 110 estudantes.

Se a lembrança é torta, perguntar "quem é influente aqui?" colhe reputação misturada com estereótipo. Perguntar "a quem *você* recorreu na última dúvida sobre um pedido?" colhe um fato que a pessoa viveu. A segunda pergunta não elimina o viés, e o reduz onde ele mais pesa.

# rodar
## Da folha de papel ao grafo, com as contas abertas
Nilza ligou nomes com um lápis. A mesma coisa pode ser feita com contas pequenas, e fazê-las uma vez evita acreditar em número de relatório.

Trate cada resposta como uma ligação de ida e volta. É uma simplificação: quando Ana pergunta a Rute, a dúvida vai e a resposta volta. Krackhardt fez a mesma escolha, com o mesmo motivo [@krackhardt1990, p. 352]. As sete ligações da folha formam uma **árvore**, uma rede em que existe um único caminho entre duas pessoas quaisquer.

::: definicao Intermediação de uma pessoa
Para cada par de outras pessoas, conte a fração dos caminhos mais curtos entre elas que passa por $v$. A soma dessas frações é a intermediação de $v$, escrita $C(v)$.
:::

Em uma árvore, a conta fica curta, porque só há um caminho por par.

::: teorema Em uma árvore, a intermediação é o número de pares que perdem contato
Seja uma árvore com $n$ pessoas. Ao retirar $v$, sobram pedaços com $s_1, s_2, \dots, s_d$ pessoas. Então

$$ C(v) = \sum_{i<j} s_i s_j = \frac{(n-1)^2 - \sum_i s_i^2}{2} $$
:::

::: demonstracao
Tome duas pessoas $a$ e $b$, diferentes de $v$. Se elas estão no mesmo pedaço, existe um caminho entre elas que não usa $v$. Como a árvore só tem um caminho entre as duas, é esse, e o par contribui com 0. Se estão em pedaços diferentes, todo caminho entre elas passa por $v$, porque sem $v$ não há caminho nenhum. O par contribui com 1. Logo, $C(v)$ conta os pares em pedaços diferentes, que são $\sum_{i<j} s_i s_j$.

Para a segunda igualdade, note que $s_1 + \dots + s_d = n-1$. Elevando ao quadrado, $(n-1)^2 = \sum_i s_i^2 + 2\sum_{i<j} s_i s_j$. Isolando a última soma, chega-se à fórmula. ∎
:::

No caso, $n = 8$ e $(n-1)^2 = 49$.

| Se faltar | Pedaços que sobram | Conta | Pares sem contato |
|---|---|---|---|
| Rute | 1, 1, 1 e 4 | $(49 - 19)/2$ | 15 |
| Ivo | 4 e 3 | $(49 - 25)/2$ | 12 |
| Lia | 5, 1 e 1 | $(49 - 27)/2$ | 11 |

Rute fica na frente porque três colegas dela não têm mais ninguém. Isso é real e é assunto da oficina 1. Para a troca do sistema, a pergunta era outra. Entre as duas oficinas há $4 \times 3 = 12$ pares possíveis, e Ivo está no caminho de todos.

```svg alt="A rede das oito pessoas com duas notas: no total, 15 para Rute, 12 para Ivo e 11 para Lia; entre as oficinas, 9, 12 e 8 de 12" legenda="O número de cima conta todos os pares separados quando a pessoa falta. O de baixo conta só os pares com uma pessoa em cada oficina. A ordem muda."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M50 70L124 132" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M34 132L124 132" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M50 194L124 132" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M124 132L200 132" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M200 132L276 132" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M352 84L276 132" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M352 180L276 132" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><circle cx="50" cy="70" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="50" y="75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Ana</text><circle cx="34" cy="132" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="34" y="137" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Beto</text><circle cx="50" cy="194" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="50" y="199" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Caio</text><circle cx="124" cy="132" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="124" y="137" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Rute</text><circle cx="200" cy="132" r="23" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="200" y="137" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Ivo</text><circle cx="276" cy="132" r="23" fill="#33244a" stroke="#c084fc" stroke-width="2.5"/><text x="276" y="137" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Lia</text><circle cx="352" cy="84" r="23" fill="#33244a" stroke="#c084fc" stroke-width="2.5"/><text x="352" y="89" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Davi</text><circle cx="352" cy="180" r="23" fill="#33244a" stroke="#c084fc" stroke-width="2.5"/><text x="352" y="185" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Eva</text><text x="200" y="28" font-size="15" fill="#a9b7c6" text-anchor="middle">pares de colegas que perdem contato</text><text x="124" y="98" font-size="20" fill="#6aaeff" text-anchor="middle" font-weight="700">15</text><text x="124" y="184" font-size="17" fill="#6aaeff" text-anchor="middle" font-weight="700">9/12</text><text x="200" y="98" font-size="20" fill="#facc15" text-anchor="middle" font-weight="700">12</text><text x="200" y="184" font-size="17" fill="#facc15" text-anchor="middle" font-weight="700">12/12</text><text x="276" y="98" font-size="20" fill="#c084fc" text-anchor="middle" font-weight="700">11</text><text x="276" y="184" font-size="17" fill="#c084fc" text-anchor="middle" font-weight="700">8/12</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">embaixo: só os pares entre as duas oficinas</text><text x="200" y="270" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">no total, Rute lidera; entre oficinas, Ivo</text></svg>
```

Duas pessoas competentes podem, então, apontar nomes diferentes com a mesma folha e estar certas. Elas mediram perguntas diferentes. O erro é não dizer qual.

## Uma resposta que falta pode desfazer a conclusão
A folha tem uma linha vazia, a de Lia. Quanto ela pode mudar?

Suponha que Lia tivesse escrito: "quando a peça é antiga, ligo direto para a Rute". Uma seta a mais. As oficinas passam a ter dois caminhos entre si, e Ivo deixa de separar qualquer par. A frase central da reunião, "Ivo é a única ligação", vira falsa.

```svg alt="A mesma rede com uma seta tracejada de Lia direto a Rute; sob Ivo, a nota cai de 12 para 0" legenda="As linhas cheias são o que as pessoas responderam. A tracejada é o que Lia poderia ter respondido. A conclusão sobre Ivo depende do silêncio dela."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M50 70L124 132" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M34 132L124 132" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M50 194L124 132" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M124 132L200 132" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M200 132L276 132" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M352 84L276 132" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M352 180L276 132" stroke="#5b6b7d" stroke-width="2.5" fill="none"/><path d="M124 110C150 42 250 42 276 110" stroke="#34d399" stroke-width="3" stroke-dasharray="8 6" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M276 110C250 42 150 42 124 110"/></circle><circle cx="50" cy="70" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="50" y="75" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Ana</text><circle cx="34" cy="132" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="34" y="137" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Beto</text><circle cx="50" cy="194" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="50" y="199" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Caio</text><circle cx="124" cy="132" r="23" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="124" y="137" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Rute</text><circle cx="200" cy="132" r="23" fill="#3a3216" stroke="#facc15" stroke-width="2.5"/><text x="200" y="137" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Ivo</text><circle cx="276" cy="132" r="23" fill="#33244a" stroke="#c084fc" stroke-width="2.5"/><text x="276" y="137" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Lia</text><circle cx="352" cy="84" r="23" fill="#33244a" stroke="#c084fc" stroke-width="2.5"/><text x="352" y="89" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Davi</text><circle cx="352" cy="180" r="23" fill="#33244a" stroke="#c084fc" stroke-width="2.5"/><text x="352" y="185" font-size="15" fill="#e6edf3" text-anchor="middle" font-weight="700">Eva</text><text x="200" y="30" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">a resposta que ninguém tem</text><text x="200" y="182" font-size="18" fill="#facc15" text-anchor="middle" font-weight="700">Ivo: 12 → 0</text><text x="200" y="240" font-size="15" fill="#a9b7c6" text-anchor="middle">uma seta a mais, e ele deixa de ser o único</text></svg>
```

O programa abaixo faz as duas contas. Ele cobre um nome por vez e conta quantos pares de colegas ficam sem caminho. Troque as setas pelas do seu caso, com letras no lugar dos nomes.

```python rodar
from itertools import combinations

folha = """Ana>Rute Beto>Rute Caio>Rute
Rute>Ivo Ivo>Lia Davi>Lia Eva>Lia"""


def ler(texto):
    return [tuple(s.split(">")) for s in texto.split()]


def alcanca(setas, inicio, fora):
    vistos, fila = {inicio}, [inicio]
    while fila:
        aqui = fila.pop()
        for a, b in setas:
            for de, para in ((a, b), (b, a)):
                if de == aqui and para not in vistos | {fora}:
                    vistos.add(para)
                    fila.append(para)
    return vistos


def pares_sem_contato(setas, fora):
    gente = {p for s in setas for p in s} - {fora}
    pares = combinations(sorted(gente), 2)
    return sum(b not in alcanca(setas, a, fora) for a, b in pares)


def mostra(titulo, texto):
    print(titulo)
    for nome in ("Rute", "Ivo", "Lia"):
        print("  sem", nome, pares_sem_contato(ler(texto), nome))


mostra("folha como chegou", folha)
mostra("se Lia citasse Rute", folha + " Lia>Rute")
```

O número de Ivo cai de 12 para 0 por causa de uma resposta que ninguém deu. E existe o risco inverso. Se *Rute* não tivesse respondido, a seta dela para Ivo não existiria na folha, e Nilza veria duas oficinas sem ligação nenhuma. Ivo pareceria mais um colega da oficina 2.

::: limite O que a folha autoriza a dizer
"Entre as respostas que recebemos, Ivo é a única ligação entre as oficinas, e falta ouvir Lia." A frase é mais longa e é verdadeira. A versão curta só fica verdadeira depois da conversa de vinte minutos.
:::

## Em redes grandes o erro se dilui, e o primeiro lugar continua frágil
Borgatti, Kathleen Carley e Krackhardt simularam o problema. Sortearam redes, apagaram ou inventaram pedaços delas e compararam o resultado com o original. Fizeram 10 mil sorteios para cada combinação [@borgatti2006, p. 4 do manuscrito].

A tabela vale para redes de 100 pessoas em que metade das ligações possíveis existe. A medida é a intermediação.

| Parte das ligações que faltou | A pessoa em primeiro lugar é mesmo a primeira | Ela está entre as três primeiras de verdade |
|---|---|---|
| 1% | 82% das vezes | 99% |
| 5% | 61% | 90% |
| 10% | 48% | 80% |
| 25% | 28% | 54% |

Os números são da tabela 2 do manuscrito [@borgatti2006, p. 11 do manuscrito]. Há uma discordância dentro do próprio texto: a conclusão fala em cerca de 90% de acerto do primeiro lugar com 5% de ligações a menos, e a tabela mostra perto de 61%. Ficamos com a tabela, que traz as contas, e avisamos.

Duas leituras. **A lista curta resiste melhor do que o pódio.** Falar em "um grupo de quatro ou cinco pessoas muito procuradas" é defensável. Falar em "a pessoa mais influente da empresa" quase nunca é. A segunda: os autores sortearam erros em redes sorteadas, e avisam que erros sistemáticos podem se comportar de outro jeito [@borgatti2006, p. 9 do manuscrito]. O silêncio por medo é um erro sistemático.

## Ligação confirmada pelos dois lados conta outra história
"A quem você pergunta?" e "quem pergunta a você?" deveriam gerar o mesmo desenho visto de dois lados. Nem sempre geram. Krackhardt só registrava a ligação quando as duas pessoas concordavam [@krackhardt1990, p. 349].

A escolha pesa. Na escola pública estudada por Nishi, a lista de pessoas centrais mudou conforme a regra. Com as respostas brutas, apareciam direção, coordenação, secretaria e docência. Exigindo confirmação dos dois lados, só as duas coordenadoras mantiveram o lugar de mais procuradas [@nishi2014, p. 85].

Nenhuma das regras é a certa. Exigir confirmação corta exageros e corta também relações desiguais, em que uma pessoa ajuda e nem percebe que ajudou. Escreva a regra na legenda do mapa. **Quem lê precisa saber se uma seta quer dizer "eu disse" ou "nós dois dissemos".**

## A partir de que tamanho o mapa se paga
Conversar com todo mundo é o método mais respeitoso e o mais caro. Dá para estimar o ponto em que ele deixa de caber.

Chame de $c$ o tempo de uma conversa, de $m$ o tempo que o mapa toma de cada pessoa (responder, ver a própria parte, corrigir), de $F$ o trabalho fixo do mapa (acordo, bilhete, desenho, descarte) e de $k$ o número de conversas que ele deixa para o fim. Conversar com as $n$ pessoas custa $nc$. Mapear custa $F + nm + kc$. O mapa gasta menos tempo quando

$$ n > \frac{F + kc}{c - m} $$

desde que $c > m$. Com números inventados, $c = 1$ hora, $m = 0{,}5$, $F = 12$ e $k = 5$, a conta dá $17/0{,}5 = 34$ pessoas.

Dois avisos. A conta mede horas e deixa fora o risco de um arquivo com nomes, que só existe em uma das opções. E se a devolução a cada pessoa for cortada "para economizar", $m$ cai e o mapa parece barato. O que se cortou foi a proteção.

Na cooperativa de oito pessoas, o mapa perde. Nilza aprendeu com o desenho e teria aprendido o mesmo em uma manhã de conversa.

## Um roteiro de sete passos, com a hora de parar
Este é o procedimento que a aula propõe. Os passos 1, 2 e 7 são os mais pulados.

1. **Escreva a decisão que depende do mapa.** "Com quem conversar antes de comprar o sistema." Se não houver decisão, pare aqui.
2. **Tente sem mapa.** Pergunte a três pessoas: "quem mais eu deveria ouvir sobre isso?", e repita com quem elas indicarem. Quando os nomes começarem a se repetir, talvez você já tenha a resposta.
3. **Combine por escrito** quem verá o quê, para qual uso, até quando. Com a direção primeiro, e com as pessoas depois.
4. **Faça uma pergunta só**, sobre trabalho, com assunto e período.
5. **Marque os vazios.** Quem não respondeu entra na legenda, sem adjetivo.
6. **Mostre a cada pessoa a parte dela** antes de mostrar o conjunto a alguém, e corrija o que ela pedir.
7. **Leve conversas, e não o desenho**, para a decisão. Apague no dia combinado e avise que apagou.

O passo 2 merece defesa. Em um grupo de oito pessoas, conversar com todas leva uma manhã e não gera um arquivo sobre ninguém. A parte curta diz isso no fim da decisão: em grupos muito pequenos, prefira conversar. O mapa começa a valer o trabalho quando ninguém consegue falar com todo mundo.

# linhas
## A pergunta da pesquisa, palavra por palavra
"Quando tem dúvida sobre um pedido, a quem você pergunta?" Parece uma frase qualquer. Cada pedaço evita um problema.

| Pedaço | O que ele faz | O que daria errado sem ele |
|---|---|---|
| "Quando tem dúvida" | pede um hábito | "com quem você falou ontem?" depende de lembrar um dia |
| "sobre um pedido" | prende a resposta ao trabalho | "com quem você conversa?" colhe amizade, namoro e política |
| "a quem você pergunta" | pede um fato vivido por quem responde | "quem é influente?" colhe reputação |
| "você" | cada pessoa fala por si | "quem o Beto procura?" transforma colegas em informantes |

A primeira linha tem pesquisa por trás. Krackhardt resume o debate: trabalhos sobre memória mostraram que as pessoas lembram mal com quem falaram em um dia determinado. Outros mostraram que elas descrevem bem relações duradouras [@krackhardt1990, p. 349]. Pergunte pelo costume.

A última linha é uma escolha ética. O método de Krackhardt pedia que cada pessoa descrevesse as relações de todas as outras. Borgatti e José Luis Molina perguntam se é apropriado colher isso para decidir sobre a vida de alguém, e comparam parte desse material a uma fofoca posta em formulário [@borgatti2003, p. 344].

Há perguntas que não se fazem, e a razão é a consequência. "Com quem você tem conflito?" estava em um trabalho de consultoria de um dos autores. Uma mulher recusou participar e escreveu uma carta indignada. Várias pessoas a citaram nessa pergunta. A recusa não a protegeu de aparecer como um problema [@borgatti2005, p. 110].

## Quem não respondeu também está no mapa
Volte à folha da cooperativa. Lia não respondeu. Mesmo assim, há três setas apontando para ela. **O silêncio impede que ela fale, e não impede que falem dela.**

Esse é o traço que separa o mapa de relações de quase toda outra pesquisa. Em um questionário comum, quem não participa some. Aqui, continua [@borgatti2003, p. 339]. A parte curta não resolveu isso, e vale resolver.

| O que fazer com Lia | A favor | Contra |
|---|---|---|
| manter as setas, com o nome | o mapa fica mais completo, e quem respondeu tem direito à própria percepção | ela não aceitou aparecer |
| manter as setas, sem o nome | protege um pouco | em oito pessoas, todo mundo sabe quem é |
| tirar Lia do mapa | respeita a recusa por inteiro | o desenho passa a mostrar uma oficina 2 sem centro, o que é falso |
| perguntar a ela antes de desenhar | ela decide sabendo | dá trabalho, e pode sobrar um buraco |

Borgatti e Molina reconhecem que manter a pessoa é defensável, porque a percepção é de quem respondeu. Mesmo assim, põem na lista do que é desejável uma **saída de verdade**: quem recusa não aparece em análise nenhuma. Sugerem até a ordem que evita o problema: primeiro o convite, e só depois a lista de nomes do questionário, feita só com quem aceitou [@borgatti2005, p. 110 e 113].

Para Nilza, a quarta linha é a melhor. Foi o que ela acabou fazendo, um pouco tarde. Se Lia dissesse não, a legenda honesta seria: "uma pessoa preferiu ficar de fora, e o mapa está incompleto por isso".

## O acordo tem três lados, e o que falta é sempre o da direção
O consentimento comum tem duas partes: quem pergunta e quem responde. Dentro de uma empresa há uma terceira, com mais força do que as outras duas. A pessoa da direção pode prometer bom uso na segunda-feira e mudar de ideia na sexta.

A proposta de Borgatti e Molina é trazê-la para dentro do papel. São dois documentos [@borgatti2005, p. 111 a 113]:

1. **Contrato com a direção.** Que dados ela verá, em que forma, e que decisões *não* poderá tomar com eles. Assinado.
2. **Consentimento informado de verdade.** Quem responde lê o contrato, vê um exemplo do desenho que será feito e conhece os riscos.

```svg alt="Triângulo entre direção, quem pergunta e quem responde; um contrato assinado liga as duas primeiras, e quem responde lê esse contrato" legenda="O lado de baixo é o consentimento comum. Os dois lados amarelos são o que costuma faltar: a direção assina o que não fará, e as pessoas leem antes de responder."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="120" y="16" width="160" height="54" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="200" y="40" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Direção</text><text x="200" y="59" font-size="15" fill="#b9c5d2" text-anchor="middle">pode usar mal</text><rect x="10" y="216" width="160" height="54" rx="9" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="90" y="240" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Quem pergunta</text><text x="90" y="259" font-size="15" fill="#b9c5d2" text-anchor="middle">faz o mapa</text><rect x="230" y="216" width="160" height="54" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="310" y="240" font-size="16" fill="#e6edf3" text-anchor="middle" font-weight="700">Quem responde</text><text x="310" y="259" font-size="15" fill="#b9c5d2" text-anchor="middle">corre o risco</text><path d="M160 70L100 216" stroke="#facc15" stroke-width="3" fill="none"/><path d="M170 243L230 243" stroke="#a9bdd3" stroke-width="3" fill="none"/><path d="M240 70L300 216" stroke="#facc15" stroke-width="3" stroke-dasharray="8 6" fill="none"/><text x="12" y="124" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">1. contrato:</text><text x="12" y="144" font-size="15" fill="#facc15" text-anchor="start">o que não fará</text><text x="388" y="124" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">3. lê o</text><text x="388" y="144" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">contrato</text><text x="200" y="196" font-size="15" fill="#a9bdd3" text-anchor="middle" font-weight="700">2. licença</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="3s" repeatCount="indefinite" path="M160 70L100 216"/></circle></svg>
```

Eles confessam algo raro em um artigo científico: detestam escrever esse segundo documento. Explicar tudo dá a sensação de que ninguém vai aceitar. E tiram a conclusão contra si mesmos: essa vontade de esconder é o melhor sinal de que, sem o documento, a pesquisa seria enganosa [@borgatti2005, p. 111].

::: exemplo O bilhete que Nilza poderia ter mandado
**Para:** as oito pessoas das oficinas. **De:** Nilza, que coordena a troca do sistema.

Vamos trocar o sistema de pedidos. Quero saber quem ajuda quem hoje, para não perder essa ajuda na troca. A pergunta é uma: "quando tem dúvida sobre um pedido, a quem você pergunta?".

**O que vou fazer:** um desenho com nomes e setas, como o do verso. **Quem vê:** eu. Antes de levar qualquer parte à reunião de compra, mostro a cada pessoa o que diz respeito a ela.

**Para que não serve:** avaliação, escala, promoção ou desligamento. A coordenação assinou isto comigo.

**O risco:** o desenho pode mostrar que muita gente depende de você, ou que quase ninguém pergunta a você. Isso pode incomodar. Você pode ter o seu nome citado por outra pessoa.

**Você pode:** não responder, sair depois, corrigir o que está escrito e pedir para ficar fora do desenho. Ninguém vai cobrar o motivo. **Quando some:** no dia em que o sistema novo entrar em uso, em data que eu aviso.
:::

Compare com o que a parte curta contou. Todas sabiam para que servia e quem veria. Lia, mesmo assim, entendeu que era avaliação. Informar uma vez não garante que a pessoa entendeu, nem que acreditou. A frase que faltava era a do "para que não serve", com a assinatura de quem poderia usar mal.

Há quem deva entrar antes do bilhete. O parecer europeu sobre dados no trabalho recomenda que uma amostra representativa das pessoas participe da criação e da avaliação das regras [@wp249, p. 23]. Na cooperativa, duas pessoas de cada oficina poderiam ler o rascunho e dizer onde ele assusta. Lia, provavelmente, teria apontado o problema em um minuto.

## Mostrar a cada pessoa a parte dela tem um nó dentro
"Mostro a você o que há sobre você" parece resolver tudo. Tente com Ivo. A linha dele diz: "Rute pergunta a você, e você pergunta à Lia". A primeira metade é uma resposta de *Rute*. Ao mostrar o mapa a Ivo, Nilza conta o que Rute escreveu.

Aqui o dado é de duas pessoas ao mesmo tempo. No caso, ninguém se machuca. Imagine, porém, "a quem você procura quando o problema é grave?". Uma chefe descobriria, pela ausência do próprio nome, que a equipe não confia nela, e saberia calcular quem não a citou.

Borgatti e Molina defendem a devolução individual como forma de retribuir a quem respondeu, e lembram que ela precisa proteger a privacidade das outras pessoas [@borgatti2003, p. 348]. A tradução para o caso é nossa:

1. **Avise antes.** "Quem você citar poderá saber que foi citado." Uma frase no bilhete muda o que as pessoas escolhem escrever, e é justo que mude.
2. **Devolva em palavras, e não em nomes.** "Pessoas da oficina 1 procuram você quando o pedido passa pela outra oficina." Ivo consegue corrigir isso sem saber quem escreveu.
3. **Se alguém pedir acesso aos próprios dados**, responda, e trate com a área jurídica a parte que revela outra pessoa.
4. **Deixe a pessoa editar a descrição.** Foi o que Ivo fez, ao trocar "manda" por "leva as peças".

Em oito pessoas, o segundo item protege pouco. É mais uma razão para que a pergunta seja sobre trabalho, onde a resposta pode ser lida em voz alta.

## O que a lei brasileira pede, linha por linha
Um mapa com nomes contém dado pessoal, que a Lei Geral de Proteção de Dados define como informação relacionada a pessoa identificada ou identificável [@lgpd, art. 5]. A cooperativa, que decide para que e como ele é feito, ocupa o papel de *controladora*. As regras abaixo foram lidas em 28 de dezembro de 2026. A tradução para o caso é desta aula, e não substitui orientação jurídica.

| O que a lei traz | O que isso vira no mapa |
|---|---|
| finalidade específica e informada, sem uso posterior incompatível [@lgpd, art. 6] | "para a troca do sistema"; usar na avaliação anual é outro tratamento |
| necessidade: o mínimo para a finalidade [@lgpd, art. 6] | uma pergunta, sem idade, sem amizade, sem "de quem você gosta" |
| não discriminação [@lgpd, art. 6] | ninguém perde turno por ser citado pouco |
| acesso, correção e outros direitos, a pedido [@lgpd, art. 18] | Ivo pode ver e mandar corrigir: "levo as peças, não mando" |
| revisão de decisão tomada só por tratamento automatizado, inclusive de perfil profissional [@lgpd, art. 20] | nota de "influência" calculada por programa não decide carreira sozinha |
| fim do tratamento quando a finalidade é alcançada, e eliminação, com exceções [@lgpd, art. 15 e 16] | a data de apagar é parte do projeto, e não gentileza |
| proteção maior para dado sensível, como filiação a sindicato, religião, opinião política e saúde [@lgpd, art. 5 e 11] | "quem fala com o sindicato" não se pergunta e não se deduz |

A última linha pede cuidado especial, porque **a rede revela sem que ninguém pergunte**. Se cinco pessoas citam a mesma colega em um mapa de "confiança", e ela é a representante sindical, o desenho aproxima as cinco do sindicato. Ninguém escreveu essa palavra.

## Pedir licença é uma coisa, e "consentimento" na lei é outra
Aqui muita gente bem-intencionada erra. A pessoa pede uma assinatura, chama de consentimento e acha que resolveu a lei.

Para a lei, consentimento é uma manifestação *livre*, informada e inequívoca, para uma finalidade determinada [@lgpd, art. 5]. Autorização genérica é nula, quem coletou é que prova, e a pessoa pode voltar atrás a qualquer momento [@lgpd, art. 8]. A palavra difícil é "livre". Quem recebe salário consegue dizer não a quem paga?

Três leituras, com respostas diferentes:

- **As autoridades europeias de proteção de dados**, em um parecer de 2017, dizem que a pessoa empregada quase nunca está em posição de consentir livremente, por causa da dependência. O consentimento só valeria em situações excepcionais, em que recusar não tenha consequência alguma [@wp249, p. 23]. O parecer foi escrito sob a lei europeia e não obriga ninguém no Brasil.
- **Suelen Hentges**, em dissertação na UFRGS sobre teletrabalho, conclui que a lei brasileira não permite usar o consentimento como base para tratar dados de pessoas empregadas [@hentges2022].
- **Fabiano Zavanella**, em tese na USP, parte da perspectiva do empregador e procura os critérios em que o *legítimo interesse* sustentaria o tratamento sem consentimento direto ou repetido [@zavanella2023].

As três desconfiam do consentimento como solução confortável. Elas se separam no passo seguinte: quanto espaço o interesse da empresa abre.

O legítimo interesse também não é um passe livre. O guia da Autoridade Nacional de Proteção de Dados, a ANPD, pede três condições para o interesse: ser compatível com a lei, ter base em uma situação concreta e estar ligado a uma finalidade específica e explícita [@anpd2024, p. 16]. Depois vem um teste em três fases: finalidade, necessidade e equilíbrio com os direitos da pessoa, incluindo o que ela razoavelmente espera [@anpd2024, p. 29 a 33]. E ele não serve de base para dado sensível [@anpd2024, p. 8].

Nossa leitura para o caso: **a base legal quem escolhe é a área jurídica com a pessoa encarregada de dados, e o pedido de licença continua sendo feito.** O pedido é ético, vale por si e melhora o mapa. Só não o chame de consentimento legal se ninguém pode recusar de verdade. E, se a recusa não for possível, não peça: informe, com clareza, o que será feito e o que não será.

As pessoas de uma cooperativa são sócias, e não empregadas dela. O poder é mais repartido, e a pergunta "ela pode dizer não?" pode ter resposta melhor. A lei protege as duas situações, porque fala da pessoa a quem os dados se referem.

## Tirar os nomes não torna o mapa anônimo
"Vamos publicar sem os nomes" costuma encerrar a conversa. Em mapas pequenos, devia começá-la.

Faça o teste com a folha. Apague os oito nomes e deixe as bolinhas. Rute sabe que tem quatro ligações. Só uma bolinha tem quatro. Ela se achou, e a partir dela acha as vizinhas. Lia é a única com três, e Ivo, o único com duas. As três pessoas que o mapa destaca são justamente as que ele não consegue esconder.

::: lema Contar ligações nunca identifica todo mundo, e pode identificar quem importa
Em qualquer rede com pelo menos duas pessoas, existem duas com o mesmo número de ligações.
:::

::: demonstracao
Com $n$ pessoas, o número de ligações de cada uma vai de $0$ a $n-1$: são $n$ valores possíveis. Mas $0$ e $n-1$ não aparecem juntos. Se alguém se liga a todas as outras, ninguém tem zero ligações. Sobram no máximo $n-1$ valores para $n$ pessoas. Logo, dois valores se repetem. ∎
:::

O lema parece tranquilizar e engana. Ele garante que *alguém* fica escondido, e nada diz sobre quem. No caso, ficam escondidas as cinco pessoas com uma ligação só.

E o número de ligações é a pista mais pobre. Daniele Romanini, Sune Lehmann e Mikko Kivelä estudaram a vizinhança inteira: quem se liga a mim e quem, entre essas pessoas, se liga entre si. O risco cresce com o número médio de ligações. A regra prática deles: acima de dez por pessoa, em média, o risco é alto [@romanini2021]. Eles trabalharam com redes sem nenhuma etiqueta. Uma etiqueta de setor, de cargo ou de turno piora a situação.

Isso atinge a pesquisa acadêmica, inclusive a que esta aula usa. É comum trocar os nomes por flores, pedras ou países e manter o setor ao lado. Quando um setor tem uma pessoa só, o apelido não esconde nada de quem trabalha lá. Borgatti e Molina já tinham avisado: em uma organização pequena, poucos atributos bastam para reconhecer alguém [@borgatti2005, p. 109]. Nem os clássicos escaparam. O artigo de Krackhardt trocou o nome da empresa e numerou as pessoas. Publicou também, para cada número, o cargo, a nota de reputação e as respostas completas sobre todas as colegas [@krackhardt1990, p. 353 e 361]. Só três números têm o cargo mais alto. Quem trabalhava lá precisaria de pouco tempo para saber qual colega o descreveu como. O gesto era generoso, um convite a refazer as contas. Hoje, a mesma tabela pediria outra conversa com as 33 pessoas.

A lei brasileira usa um raciocínio parecido. Dado anonimizado deixa de ser pessoal, *salvo* quando o processo pode ser revertido com esforços razoáveis [@lgpd, art. 12]. A colega da mesa ao lado reverte com esforço nenhum.

# quebre
## Duas pessoas em observação por causa de um desenho
Borgatti conta um caso de uma consultoria dele. Uma agência de saúde tinha um cargo chamado coordenação de casos. Quem o ocupava devia manter muitos contatos na organização inteira. O mapa mostrou que duas dessas pessoas tinham bem menos ligações do que se esperava, depois de um ano e meio no cargo. A gerente conversou com elas e recomendou que ampliassem os contatos.

Ele observa que, por mais delicada que a conversa fosse, as duas ficaram, na prática, em observação, e longe de um aumento [@borgatti2003, p. 345].

Procure o erro. Não houve invasão nem mentira. Talvez faltasse mesmo contato. O problema está em três coisas que o desenho não sabia:

- **o motivo.** Elas podiam ter os casos mais difíceis, que pedem poucas conversas longas, ou um turno em que ninguém atende;
- **a medida.** Número de ligações é grau. O cargo pedia ligar serviços, o que se parece mais com intermediação;
- **o acordo.** Uma pesquisa respondida para "entender a comunicação" virou avaliação de duas pessoas.

O terceiro item é o desvio clássico. Ninguém decide, em uma reunião, trair o combinado. A informação está na mesa, alguém precisa dela para outra coisa, e a finalidade escorrega. A única proteção que funciona nessa hora é a que foi escrita antes, com a proibição expressa: "este material não será usado para avaliar pessoas".

## Quando o mapa vale pontos, as respostas mudam
Imagine a segunda rodada naquela agência. O que você responderia se soubesse que poucas ligações dão problema?

Borgatti e Molina descrevem uma escalada. Primeiro, as pessoas respondem com sinceridade. Depois de ver consequências, passam a responder com estratégia. Quem pesquisa cruza as respostas dos dois lados. As pessoas combinam de se citar. Quem pesquisa troca o questionário pela contagem de mensagens. As pessoas mandam mais mensagens [@borgatti2003, p. 345 e 346]. No fim, há mais tráfego, a mesma ajuda e um mapa que mede a disposição de parecer conectada.

```svg alt="Duas colunas que se alternam: respostas sinceras, mapa que vale pontos, respostas calculadas, cruzamento, citações combinadas, contagem de mensagens, mais mensagens e a mesma ajuda" legenda="Leia em zigue-zague, de cima para baixo. Cada lado reage ao outro. Desenho da aula, a partir da escalada descrita por Borgatti e Molina (2003)."
<svg viewBox="0 0 400 316" font-family="system-ui"><rect width="400" height="316" fill="#0f1419"/><text x="100" y="26" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">quem responde</text><text x="300" y="26" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">quem mede</text><rect x="10" y="42" width="182" height="42" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="101" y="69" font-size="15" fill="#e6edf3" text-anchor="middle">respostas sinceras</text><rect x="212" y="42" width="178" height="42" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="301" y="69" font-size="15" fill="#e6edf3" text-anchor="middle">o mapa vale pontos</text><path d="M192 63L212 63" stroke="#a9bdd3" stroke-width="3" fill="none"/><path d="M290 84L120 108" stroke="#a9bdd3" stroke-width="3" fill="none"/><rect x="10" y="108" width="182" height="42" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="101" y="135" font-size="15" fill="#e6edf3" text-anchor="middle">respostas calculadas</text><rect x="212" y="108" width="178" height="42" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="301" y="135" font-size="15" fill="#e6edf3" text-anchor="middle">cruzam-se os dois lados</text><path d="M192 129L212 129" stroke="#a9bdd3" stroke-width="3" fill="none"/><path d="M290 150L120 174" stroke="#a9bdd3" stroke-width="3" fill="none"/><rect x="10" y="174" width="182" height="42" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="101" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">combinam de se citar</text><rect x="212" y="174" width="178" height="42" rx="9" fill="#3f2529" stroke="#fb8b8b" stroke-width="2.5"/><text x="301" y="201" font-size="15" fill="#e6edf3" text-anchor="middle">contam-se mensagens</text><path d="M192 195L212 195" stroke="#a9bdd3" stroke-width="3" fill="none"/><path d="M290 216L120 240" stroke="#a9bdd3" stroke-width="3" fill="none"/><rect x="10" y="240" width="182" height="42" rx="9" fill="#173a30" stroke="#34d399" stroke-width="2.5"/><text x="101" y="267" font-size="15" fill="#e6edf3" text-anchor="middle">mais mensagens</text><rect x="212" y="240" width="178" height="42" rx="9" fill="#2a3139" stroke="#94a3b8" stroke-width="2.5"/><text x="301" y="267" font-size="15" fill="#e6edf3" text-anchor="middle">e a mesma ajuda</text><path d="M192 261L212 261" stroke="#a9bdd3" stroke-width="3" fill="none"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="6s" repeatCount="indefinite" path="M192 63L212 63L290 84L120 108L192 129L212 129L290 150L120 174L192 195L212 195L290 216L120 240L192 261L212 261"/></circle></svg>
```

É o mesmo mecanismo de [aula:goodhart], com um agravante. Quando uma meta de vendas é distorcida, perde-se a medida. **Quando o mapa de confiança é distorcido, perde-se um pouco da confiança.** Da próxima vez que alguém perguntar "a quem você recorre?", a resposta virá com cálculo.

## Em um painel pronto, quem escolhe é quem administra
Muita empresa nem precisa desenhar o mapa. Ele chega dentro de uma ferramenta que já está instalada. Vale ler a documentação de uma delas com as perguntas desta aula na mão.

O Adoption Score, da Microsoft, mede como uma organização usa as ferramentas de trabalho: comunicação, reuniões, colaboração em documentos. A documentação, com data de outubro de 2024, descreve os controles de privacidade. Os dados sobre pessoas aparecem, por padrão, somados na organização inteira. Quem administra pode ligar uma visão por grupo, como setor ou região. Pode excluir pessoas e grupos do cálculo. E pode desligar essa parte por completo [@microsoftdoc2024].

Há acertos claros aí. O padrão é o mais protetor, e o mais invasivo exige um gesto. Quem não mexer em nada fica do lado seguro.

Repare, porém, em quem é o sujeito de cada frase. É sempre quem administra. Na página que lemos, a pessoa cujos dados entram na conta não aparece com nenhuma escolha. **A ferramenta oferece controles à empresa, e quem oferece controles às pessoas é a empresa, ou ninguém.** O acordo de três lados continua por fazer, e nenhum botão o substitui.

Leve quatro perguntas para qualquer painel de colaboração:

1. A menor unidade que aparece é uma pessoa ou um grupo? Qual o tamanho mínimo do grupo?
2. Quem pode mudar isso, e quem fica sabendo quando muda?
3. As pessoas sabem que o painel existe? Podem sair?
4. Que decisão depende dele? Se nenhuma, por que está ligado?

A primeira costuma ser a decisiva. A intenção declarada pode ser medir a adoção de ferramentas. Se a tela mostrar nomes, alguém vai ordenar a lista. **Quem usa a tela não lê a intenção.**

## "São só metadados": o atalho que dispensa perguntar
A alternativa recusada na parte curta era calcular a rede pelos e-mails e pelas mensagens. Ela é tentadora: cobre todo mundo, não depende de boa vontade e não lê o conteúdo.

Jonathan Mayer, Patrick Mutchler e John Mitchell testaram a frase "são só metadados" com registros telefônicos de pessoas voluntárias. Números e horários, sem uma palavra das conversas. Concluíram que os registros são densamente ligados entre si, que é trivial descobrir de quem são e que permitem deduzir coisas delicadas [@mayer2016]. Quem telefonou para onde, e com que frequência, conta uma história.

No trabalho, o parecer europeu de 2017 chega ao mesmo lugar: analisar metadados pode ser tão invasivo quanto ler. E aponta um dano que não aparece em nenhum painel. O monitoramento pode inibir o direito de se organizar e de se comunicar em confiança, inclusive para denunciar irregularidades [@wp249, p. 9 e 10].

No Brasil, o guia da ANPD traz um exemplo próximo, embora mais extremo: uma empresa que rastreia as atividades das pessoas, com câmera e registro de tudo o que é digitado, para medir produtividade. A análise do guia é que a coleta é desproporcional, contraria o que se espera e não se sustenta no legítimo interesse. Lembra ainda que, no emprego, as pessoas estão em posição mais vulnerável e sem meios efetivos de se opor [@anpd2024, p. 24 e 25]. Contar mensagens é menos do que filmar. As perguntas do teste são as mesmas: era necessário? Havia um jeito menos invasivo? Alguém esperava por isso?

Para a cooperativa, a segunda pergunta encerra o caso. Havia um jeito menos invasivo, e ele levou uma tarde: perguntar.

O desenho das mensagens revela mais do que ligações. Mateusz Nurek e Radosław Michalski treinaram programas para adivinhar o nível hierárquico de pessoas a partir de metadados de comunicação. Em uma fábrica polonesa, distinguir dois níveis de cargo deu nota 0,78 em uma escala até 1, contra 0,42 de um chute ao acaso. Com três níveis, o acerto caiu para 0,47, contra 0,24 [@nurek2020, p. 12]. Não é certeza. É muito mais do que nada, tirado de quem escreve a quem. Se o cargo transparece, outras coisas também podem transparecer.

Existe um uso defensável, e vale conhecê-lo para não jogar tudo fora. Longqi Yang e colegas estudaram a comunicação de 61.182 pessoas da Microsoft nos Estados Unidos, nos primeiros seis meses de 2020. Concluíram que o trabalho remoto da empresa inteira deixou a rede mais parada e mais dividida, com menos pontes [@yang2021]. A pergunta era sobre a organização, e a resposta também: nenhuma pessoa precisa ser apontada para que o resultado sirva. As condições mudam tudo. Lá, 61 mil pessoas se diluem em uma média. Em uma oficina de quatro, a média *é* a pessoa.

Há também um defeito técnico. Mensagem não é ajuda. Quem envia o boletim da semana fica no centro da rede de e-mails sem que ninguém recorra a ela. Ivo, que carrega peças e recados de boca, talvez nem apareça.

## A mesma ponte que ajuda uma mudança atrapalha outra
Julie Battilana e Tiziana Casciaro acompanharam 68 mudanças em organizações do sistema público de saúde britânico, cada uma conduzida por uma pessoa da área clínica com função de gestão. Queriam saber que tipo de rede ajuda a fazer uma mudança ser adotada. A resposta foi "depende da mudança" [@battilana2012].

| Tipo de mudança | Rede de quem conduz que andou com mais adoção |
|---|---|
| rompe com o costume, como passar decisões de médicos a enfermeiras | contatos que não se conhecem entre si |
| segue o costume, como um sistema de agendamento já usado em outros lugares | contatos que se conhecem e confiam uns nos outros |

Um dos casos fala direto com a nossa história. Duas pessoas tentaram implantar o *mesmo tipo* de sistema de agendamento. A que tinha uma rede fechada conseguiu: "todo mundo aqui confia nela", disse uma recepcionista. A que fazia ponte entre grupos teve dificuldade, porque muita gente mal sabia quem ela era [@battilana2012, p. 24 e 25 do manuscrito].

Por essa leitura, a troca de sistema de Nilza precisa de Rute e de Lia, em quem cada oficina confia, *e* de Ivo, que sabe o que passa entre elas. Procurar só a ponte seria um erro novo.

Os limites são claros. São 68 iniciativas, conduzidas por pessoas que se ofereceram e passaram por um programa de formação [@battilana2012, p. 12 do manuscrito]. Os dados mostram associação. E a mudança que "rompe o costume" foi classificada pelas pesquisadoras.

## Em um órgão público brasileiro, o meio ora apoiava, ora não
"Convença quem está no centro, e o resto vem junto." A tese de Resende permite testar a frase com gente de verdade. Ela mediu, na mesma secretaria, a posição de cada pessoa nas redes de amizade e de informação e o quanto ela apoiava as mudanças em curso.

Na primeira rodada, quem ocupava uma posição de meio na rede de *amizade* apoiava um pouco mais. Na segunda, quem ocupava outra posição de meio, a de coordenar colegas do próprio grupo na rede de *informação*, apoiava **menos** [@resende2020, p. 111]. Os efeitos eram pequenos: a posição explicava 5% da variação no primeiro caso e 10% no segundo. Outras combinações de rede e rodada não aparecem nesses modelos, e o estudo é de uma secretaria só.

Mesmo com essas ressalvas, a frase cai. Estar no meio não é o mesmo que estar a favor. Quem coordena a informação do grupo pode ser justamente quem vê primeiro o que vai dar errado. Trate a resistência dessa pessoa como notícia, e não como obstáculo.

O segundo achado é sobre esforço. A gestão promoveu muitas atividades de integração, e as redes quase não mudaram: densidade, reciprocidade e coesão ficaram onde estavam [@resende2020, p. 134]. A autora sugere trabalhar em parceria com quem já ocupa posições estratégicas. Há outra leitura, que é nossa: café com bolo não cria relação de trabalho. Tarefa em comum talvez crie.

## O ponto em que adaptar a mensagem vira manipular
O mesmo estudo traz uma fala que merece uma pausa. Uma pessoa bem-sucedida explica que conhecia todas as partes, e que isso a ajudou a descobrir o que dizer *a cada uma* para convencê-las [@battilana2012, p. 23 do manuscrito]. É habilidade ou é manipulação?

A discussão geral sobre manipulação está em [aula:influencia]. Aqui interessa uma teoria que combina com mapas. Daniel Susser, Beate Roessler e Helen Nissenbaum definem manipular como influenciar alguém de modo intencional e *encoberto*, mirando e explorando vulnerabilidades da decisão da pessoa. Persuadir e até coagir são formas abertas: a pessoa sabe o que está acontecendo. Na manipulação, ela só descobre depois, se descobrir [@susser2019, p. 4].

O mapa toca as duas metades da definição. Ele é informação que a pessoa pode não saber que você tem. E ele aponta por onde ela é influenciável: em quem confia, de quem depende, com quem rompeu.

Compare dois usos do mesmo dado, "Davi e Eva confiam em Lia":

| Uso aberto | Uso encoberto |
|---|---|
| "Lia, a troca afeta a sua oficina. O que precisa estar certo para você apoiar?" | convencer Lia primeiro, em particular, para que Davi e Eva achem que a ideia veio dela |
| "Davi, conversei com a Lia, e ela tem esta dúvida. E você?" | "Davi, a Lia já topou", sem dizer que ela pôs condição |

Adaptar a ênfase é legítimo. A oficina 1 quer saber dos pedidos antigos, e a oficina 2, da correção de medida. O que separa as colunas é um teste que cabe na agenda, e é desta aula: **se as duas pessoas comparassem o que ouviram de você, alguma se sentiria enganada?** Quem conta a mesma verdade com ordens diferentes passa. Quem conta duas verdades não passa.

Há um segundo teste, mais exigente. Conte à pessoa como chegou até ela: "vim falar com você porque três colegas disseram que te procuram". Se essa frase não puder ser dita, algo no caminho estava errado.

## O convite que vem de um lado só
Na semana da compra, Nilza recebe uma mensagem de Selma, que coordena a oficina 1: "vem tomar um café? A gente acerta entre nós antes da reunião. A oficina 2 complica tudo". Quem trabalha entre áreas, como quem faz arquitetura, recebe convites assim o tempo todo. Recusar parece frio. Aceitar sem dizer nada escolhe um lado.

Há pesquisa sobre conversas com um lado só, em um ofício que depende de imparcialidade. Roderick Swaab e Jeanne Brett reuniram questionários de mediadores sobre 1.381 mediações de trabalho e de família nos Países Baixos. A conversa separada, antes do encontro, veio junto com mais acordos e menos conflito pessoal. O que se fazia nela contava: usada para criar confiança, ajudava; usada para empurrar uma proposta, aumentava o conflito depois e não rendia mais acordos [@swaab2008]. Quem respondeu foi quem mediou, e nós lemos o resumo de uma biblioteca especializada. A leitura para o caso é nossa: **o café pode acontecer. O acerto, não.**

Na prática da autora, o convite passa por quatro movimentos.

| Momento | O que Nilza faz | A frase |
|---|---|---|
| antes de aceitar | vê se há assunto de trabalho para ela | "Vou, para entender o que preocupa a oficina 1. Não consigo fechar nada sem a oficina 2." |
| no mesmo dia | avisa a quem ela responde | "Amanhã falo com a Selma sobre a troca. Vou oferecer a mesma conversa à oficina 2." |
| no café | ouve o problema e deixa a queixa sobre as pessoas onde está | "O que acontece com o pedido quando a medida muda?" |
| depois | escreve o que ouviu sobre o trabalho, e Selma confere | "Anotei: a peça volta quando a correção não chega. Posso levar isso à reunião?" |

O terceiro é o mais difícil. Selma quer que Nilza conte à outra oficina que "lá ninguém avisa nada". Levar a frase faz dela mensageira de uma briga. Nilza leva o problema, que tem data e peça, e devolve a queixa: "isso é melhor dito por você. Quer que eu esteja junto?". Se for assédio ou perigo, a regra cai, e o caminho é o canal próprio.

Selma, nesta semana, está no arquétipo de quem **testa de que lado você está**, apresentado em [aula:stake]. Pode ser busca de aliança, ou alívio de quem não tem com quem reclamar. "Ela confia em mim" é a leitura que envaidece, e a que prende. O teste costuma vir dos dois lados. Em uma escola de música fictícia, a secretaria e os professores queriam Breno como testemunha da mesma briga de horários. Ele ouviu cada grupo a sós, com as mesmas três perguntas, e levou à direção uma linha só, que os dois assinaram: "em março, onze alunos ficaram sem sala". Nenhum lado ganhou uma testemunha. Os dois ganharam uma sala reservada por turno.

### Neutra não é quem fica sem opinião
Dias depois, Nilza recomenda o sistema que Selma preferia. Ela traiu a neutralidade? Depende do que existia antes. Se o critério nasceu junto com a recomendação, ninguém da oficina 2 tem motivo para acreditar nela. Por isso ela o escreveu na primeira semana, antes de ver qualquer sistema, e mandou o mesmo texto às duas:

::: exemplo O critério de Nilza, igual para as duas oficinas
**1.** A correção de medida fica registrada, e as duas oficinas a veem. Sem isso, o sistema sai da lista.

**2.** Entre os que ficarem, vence o que pedir menos passos a quem está costurando.

**3.** Se empatar, decide a reunião das duas coordenações, e não eu.

**O que eu penso hoje:** ainda não tenho preferida. Quando tiver, digo qual é e em que linha ela ganhou.
:::

Assim a neutralidade trabalha: ela recomenda, e qualquer pessoa pode refazer o caminho. O critério ainda pode ter lado. Se só a oficina 1 tivesse ajudado a escrevê-lo, ele seria igual para todos no papel e torto na origem. As duas leem o rascunho.

Falta um hábito, para antes de qualquer convite. Nilza se apresenta a cada área pela dor **dela**. À oficina 1: "quero que o pedido antigo continue fácil de achar". À oficina 2: "quero que a correção de medida não se perca". As duas frases são verdadeiras, e passam no teste das pessoas que comparam o que ouviram.

### Existe um lugar neutro? Duas respostas da pesquisa
Tudo acima supõe que Nilza pode ficar no meio. Sara Cobb e Janet Rifkin puseram isso em dúvida. Gravaram mais de 30 sessões de mediação comunitária nos Estados Unidos e ouviram 15 mediadores. Para elas, neutralidade não é uma qualidade que a pessoa tem. É algo que se *faz* na conversa, no modo de conduzir as histórias que as partes contam [@cobb1991]. Lemos o resumo e as notas, que a revista deixa abertos.

A aplicação à semana de Nilza é nossa. Selma conta primeiro que "o pedido volta". A outra coordenadora, ouvida depois, já responde a essa história. O critério era igual, as perguntas eram as mesmas, e uma oficina passou a conversa se defendendo. A correção custa pouco: **perguntar a cada uma qual é o problema antes de contar o que a outra disse**, e trocar a ordem na rodada seguinte.

A segunda resposta vem da forma da rede. Georg Simmel notou que uma relação muda de natureza quando entra uma terceira pessoa. David Krackhardt retomou a ideia: em um trio em que todos se falam, cada um tem menos poder de barganha, o interesse próprio pesa menos e o conflito se resolve melhor. Com Marco Tortoriello, ele examinou 245 pesquisadores de 16 laboratórios de uma empresa. Ter ligações com outros laboratórios, por si, não andava junto com mais patentes. As que contavam eram as pontes dentro de um grupo em que todos se conheciam [@tortoriello2010, p. 170, 171 e 177]. É associação, em um lugar só, e quem inventa mais pode ser mais procurado.

A lição para Nilza contraria o instinto de quem gosta de ser ponte. Enquanto ela for o único caminho entre Selma e a outra oficina, tem poder, e as duas têm um motivo para disputá-la. **O melhor uso do lugar do meio é fechá-lo:** pôr as duas para falar sem ela.

| Fase | Conversa | Para quê |
|---|---|---|
| primeiro | separada, com cada uma | confiança, como nas mediações de Swaab e Brett |
| depois | as três juntas | acertar, com todas vendo o mesmo |
| por fim | as duas, sem Nilza | a relação que continua quando o projeto acaba |

### Quando o meio tem orçamento
Uma principal ou uma diretora perde o direito de se dizer neutra. Ela decide verba, e todo mundo sabe. O que lhe resta é mais exigente, e são três hábitos, na leitura desta aula.

**Declare o interesse.** "Quero um sistema só, porque pago dois." Dito antes, vira dado. Descoberto depois, vira traição.

**Desconfie da igualdade de tempo.** Meia hora para cada oficina parece justo. Se uma tem gerente que fala com a diretoria toda semana e a outra tem turno da noite, a meia hora igual conserva a diferença. Pode ser justo ir até a segunda, no horário dela, e dizer às duas que fez isso e por quê.

**Leia a própria agenda como prova.** Conte, no último mês, quantas conversas informais teve com cada área. Se a conta der nove a uma, o critério escrito não salva a decisão: um lado o ajudou a nascer.

Você já esteve nesse meio em pequeno, quando combinou um contrato entre quem produz e quem usa um dado, em [aula:contrato]. Ali, o documento fazia o papel da terceira pessoa. É o mesmo truque, e continua sendo o mais barato.

## Quem paga por ser procurada
Rute recebe três das sete perguntas. Lia, outras três. No mapa isso parece prestígio. Na agenda, são interrupções.

James Oldroyd e Shad Morris descrevem o problema das pessoas de destaque: por serem visíveis e boas, são cada vez mais procuradas, e o excesso de informação pode prejudicar o próprio desempenho [@oldroyd2012]. É um argumento teórico, sem medição. Ele acerta a direção do risco: **o mapa que elogia a pessoa procurada manda mais gente procurá-la.**

A carga também não cai por sorteio. Linda Babcock, María Recalde, Lise Vesterlund e Laurie Weingart estudaram tarefas que todo mundo prefere que outra pessoa faça e que pouco ajudam na carreira. As mulheres se ofereciam mais, eram mais chamadas e aceitavam mais. A crença de que elas dirão sim pareceu explicar boa parte disso [@babcock2017]. "Tirar dúvida de colega" é candidata forte a entrar nessa lista: ajuda a empresa e não aparece na avaliação.

Se o seu mapa mostrar alguém muito procurado, três providências valem mais do que um elogio em público:

1. pergunte se a pessoa quer continuar nesse papel;
2. ponha a ajuda na descrição do trabalho dela, com horas;
3. abra outro caminho, como Caio e Eva no exercício da parte curta. O que fazer quando só uma pessoa sabe é [aula:pessoachave].

E proteja a pessoa do contrário. Um mapa com Ivo no meio pode levar alguém a concluir que ele "segura informação". A posição não prova intenção.

## O que fazer com quem ninguém citou
Todo mapa produz um resultado que ninguém pediu: a pessoa sem seta nenhuma. Na empresa que Burt estudou, 193 das 673, ou 29%, não foram citadas por ninguém da cadeia de suprimentos como parceira de conversa. Ele mesmo faz a ressalva. Elas deviam ter um círculo local que a pergunta não alcançava [@burt2004, p. 13 da versão preliminar]. E pertencer a esse grupo não fez diferença na avaliação das ideias [@burt2004, p. 30 da versão preliminar].

"Isolada no mapa" quer dizer "não citada nesta pergunta", e mais nada. Pode ser alguém novo, de licença, que trabalha sozinho por função ou que resolve tudo sem incomodar. Pode ser também alguém deixado de lado. O desenho não separa os casos, e a palavra "isolada", em um relatório com nome, gruda.

Duas regras simples. Não liste nomes de quem não foi citado: escreva quantas pessoas são e que perguntas ficaram sem resposta. E, se houver sinal de exclusão, o caminho é uma conversa cuidadosa de quem tem a responsabilidade e a confiança para isso, fora do projeto. O mapa não foi autorizado para cuidar de ninguém, e descobrir não dá o direito de expor.

## Virar o mapa para cima
Quase todo caso desta aula tem a mesma forma: quem dirige manda mapear quem trabalha. Existe um uso que inverte a seta, e ele traz menos risco e bastante resultado.

Cross, Borgatti e Parker mapearam 62 pessoas da alta direção de um banco comercial. A figura mais útil mostrava a quem o *presidente* recorria: sete relações em crédito a empresas, a área em que ele tinha feito carreira, e uma ou duas nas outras. Depois de ver o desenho, ele reconheceu, em conversa reservada, que suas decisões vinham sendo puxadas por esse lado, e passou a distribuir melhor as perguntas [@cross2002, p. 34 a 36].

O relato é de quem fez a consultoria, sem medida do efeito. Mas o desenho ético é quase perfeito. A pessoa mapeada é a que tem mais poder, viu primeiro o próprio resultado e decidiu o que fazer com ele.

Você pode fazer isso hoje, sem pedir licença a ninguém, porque o dado é seu. Liste as últimas dez decisões em que pediu opinião. Escreva quem você ouviu em cada uma. Conte áreas, turnos, tempo de casa. **O primeiro mapa de influência de um projeto deveria ser o de quem o conduz.** Nilza, se fizesse o dela, talvez descobrisse que sempre pergunta à Rute.

## O que a pesquisa favorece e o que ela deixa de fora
A literatura celebra quem faz ponte. A revisão de Seok-Woo Kwon e colegas ajuda a pôr freio [@kwon2020]:

- Os ganhos medidos são quase sempre **de quem está no meio**: salário, promoção, ideias bem avaliadas. Para as pessoas ligadas por ela, os resultados são mistos, e há estudos em que a corretora cobra um preço delas [@kwon2020, p. 15].
- Um grupo com muita gente tentando ser ponte pode render menos [@kwon2020, p. 15].
- A vantagem depende de confiança, de habilidade e do tipo de tarefa [@kwon2020, p. 17 a 19].

Some a isso o desenho dos estudos. Burt fotografou uma empresa e encontrou associações fortes. Pode ser que ligar grupos melhore as ideias. Pode ser também que pessoas com boas ideias sejam chamadas para mais lugares. Um corte no tempo não separa as duas histórias.

Por isso, desconfie de treinamentos que prometem "construa pontes e cresça". Eles ensinam a posição e calam sobre quem fica dos dois lados dela.

# agora
## Exercícios
::: exercicio 1. Conserte a pergunta
Um formulário traz quatro perguntas: (a) "Quem é a pessoa mais influente do setor?" (b) "Com quem você falou na semana passada?" (c) "Com quem você tem dificuldade de trabalhar?" (d) "Quem são seus amigos aqui dentro?" O projeto quer saber como as dúvidas sobre o fechamento do mês são resolvidas. Reescreva ou descarte cada uma e diga por quê.
:::

::: solucao Uma versão possível
(a) Colhe reputação. Troque por: "quando tem dúvida sobre o fechamento, a quem você pergunta?".

(b) Depende de lembrar uma semana qualquer e não diz o assunto. Troque por: "em um fechamento comum, de quem você recebe informação de que precisa?".

(c) Descarte. Expõe terceiros que não participaram, e a resposta não ajuda o projeto. Se há conflito atrapalhando o trabalho, o caminho é uma conversa com quem pode agir, e não um mapa.

(d) Descarte. A finalidade não pede, e a resposta entra na vida pessoal. O princípio da necessidade, sozinho, já a elimina.

Duas perguntas boas bastariam. Se sobrarem três ou mais, desconfie: o formulário está respondendo a curiosidade, e não a uma decisão.
:::

::: exercicio 2. A maior nota não está no lugar óbvio
Nove pessoas formam uma árvore. Ana tem três colegas que só falam com ela. Téo tem três colegas que só falam com ele. Dora liga Ana e Téo. (a) Calcule a intermediação de Ana, Téo e Dora. (b) Quem você ouviria primeiro se o projeto mexesse na passagem entre os dois grupos? (c) E se o risco fosse alguém ficar totalmente isolado?
:::

::: solucao Conta
(a) $n = 9$ e $(n-1)^2 = 64$. Sem Ana, sobram pedaços de 1, 1, 1 e 5: $(64 - 28)/2 = 18$. Téo é igual: 18. Sem Dora, sobram 4 e 4: $(64 - 32)/2 = 16$.

(b) Dora. Os $4 \times 4 = 16$ pares entre os grupos passam todos por ela, e a nota total dela é a menor das três.

(c) Ana e Téo. Se um deles faltar, três pessoas ficam sem ninguém. Se Dora faltar, ninguém fica sozinho.

A medida pronta do programa ordenaria os três nomes e esconderia essa diferença.
:::

::: exercicio 3. Quem se reconhece?
Um relatório mostra uma rede sem nomes, com seis bolinhas e estes números de ligações: 3, 2, 2, 1, 1, 1. (a) Quem consegue se achar? (b) O relatório acrescenta o setor de cada bolinha, e um dos dois "2" é o único do almoxarifado. O que mudou? (c) Proponha uma forma de mostrar o resultado sem expor ninguém.
:::

::: solucao Comentário
(a) A pessoa com três ligações, se lembrar das próprias respostas e souber que foi citada. Achando-se, ela reconhece as três vizinhas entre as bolinhas ligadas à sua, ao menos em parte.

(b) Agora qualquer colega reconhece a pessoa do almoxarifado, mesmo sem ter respondido. Ela não precisou dizer nada para ser identificada: a etiqueta fez isso. E, a partir dela, dá para continuar.

(c) Trocar o desenho por frases e contagens de grupo: "as dúvidas entre almoxarifado e vendas passam por uma pessoa". Em seis pessoas, até isso identifica. A resposta mais honesta pode ser conversar com as seis e não publicar mapa nenhum.
:::

::: exercicio 4. O pedido que chega depois
A troca do sistema terminou bem. Dois meses depois, a coordenação pede o mapa: "queremos escolher quem vai ser líder de oficina, e você já tem isso pronto". Escreva a resposta de Nilza em até quatro frases e diga o que ela deveria ter feito antes.
:::

::: solucao Uma versão possível
"O mapa foi apagado no dia em que o sistema entrou em uso, como combinamos por escrito. Mesmo que existisse, as pessoas responderam para a troca do sistema, e não para uma escolha de liderança. Para escolher, sugiro abrir a vaga, dizer os critérios e ouvir quem quer. Posso ajudar a escrever os critérios até quinta."

Antes, ela deveria ter apagado de fato e avisado. Se o mapa ainda existe, a primeira frase é mentira, e a conversa vira outra: apagar agora, dizer que se atrasou e manter a recusa. Repare no caminho oferecido. A coordenação tem um problema real, e a recusa sozinha a mandaria procurar outra lista.
:::

## Exercício de qualificação
::: exercicio 5. O hospital que quer achar seus influenciadores
Uma rede fictícia de clínicas, a Ipê, com 340 pessoas em cinco unidades, vai mudar o prontuário. Uma consultoria propõe calcular "índices de influência" a partir de três meses de mensagens internas e convocar as 15 pessoas do topo como embaixadoras. Dados do caso:

- A política interna diz que as mensagens "podem ser monitoradas para segurança". Nada fala de análise de redes.
- Um teste em uma unidade, feito sem aviso, pôs no topo duas assistentes de comunicação que enviam os boletins, e deixou de fora uma técnica de enfermagem que todo o plantão da noite procura.
- 22% das pessoas da limpeza e da portaria não usam o sistema de mensagens.
- A direção diz que perguntar "dá trabalho, e ninguém responde": na última pesquisa, 41% responderam.
- A representante sindical soube do teste e perguntou, por escrito, o que foi feito com os dados.
- A mudança começa em sete semanas.

Escreva: (1) a decisão sobre o teste já feito; (2) a resposta à representante; (3) um plano para achar quem ouvir, com datas; (4) o que faria você mudar de ideia.
:::

::: solucao Critérios de correção e duas respostas defensáveis
**O que toda boa resposta percebe.**
1. O teste já tratou dados com nome, sem informar, para uma finalidade que a política não previa. "Podem ser monitoradas para segurança" não cobre isso. O jurídico e a pessoa encarregada de dados entram no mesmo dia.
2. O índice errou nas duas pontas: subiu quem transmite e escondeu quem ajuda. É o defeito de medir tráfego como se fosse conselho.
3. As pessoas sem conta no sistema ficariam invisíveis. O método apagaria justamente quem tem menos voz.
4. Os 41% são um sintoma. Antes de culpar as pessoas, pergunte o que aconteceu com as respostas da pesquisa anterior.
5. A representante fez uma pergunta legítima. A resposta precisa ser verdadeira e ter data. Descobrir nas mensagens quem falou com ela seria grave.

**A resposta à representante, em uma versão.** "Em [data], uma unidade teve registros de mensagens analisados para estimar quem se comunica com quem, sem aviso prévio. Foi um erro. O material está bloqueado, não foi usado para avaliar ninguém, e a análise do jurídico sai até [data]. Queremos combinar com vocês como ouvir as equipes daqui em diante." Só escreva "não foi usado" depois de conferir.

**Resposta A: perguntar, com acordo.** Semana 1, bloquear o teste e responder. Semanas 1 e 2, contrato com a direção e bilhete às equipes. Semana 3, uma pergunta curta por unidade, no papel e na tela, com tempo pago de turno. Semana 4, devolução a cada pessoa citada. Semanas 5 e 6, conversas. Defesa: chega a quem não usa mensagens e constrói a confiança de que a mudança precisa.

**Resposta B: não mapear.** Cada unidade e cada turno escolhe duas pessoas para representá-lo, em reunião curta, com horas protegidas. Defesa: é rápida, legítima e não gera arquivo. Fraqueza: escolhe quem gosta de falar. Corrige-se com uma pergunta final a todas: "quem mais precisa ser ouvido?".

**O que perde pontos.** Continuar usando o teste porque "já está feito". Pedir uma assinatura de consentimento na mesma semana e considerar o assunto resolvido. Chamar as pessoas escolhidas de embaixadoras sem perguntar se querem. Responder à representante com a palavra "metadados".

**O que muda a decisão.** Um acordo coletivo que trate do tema, um jeito de contar só por grupos grandes, sem nomes em nenhuma etapa, ou uma emergência que não deixe sete semanas. No terceiro caso, a resposta B encolhe e fica.
:::

## Para usar na segunda-feira, sem mapa nenhum
1. Faça o *seu* mapa: as últimas dez decisões, quem você ouviu, de que área.
2. Escolha uma decisão que está para sair. Pergunte a quem decide: "a opinião de quem mudaria a sua?".
3. Pergunte a três pessoas que fazem o trabalho: "quem mais eu deveria ouvir?". Repita com quem elas indicarem, até os nomes se repetirem.
4. Procure o turno, a unidade e o contrato que não apareceram em nenhuma resposta.
5. Ao chegar a cada pessoa, diga quem indicou e por quê.
6. Anote *assuntos*, e não características das pessoas. "Sabe da correção de medida", e nunca "difícil" ou "aliada".
7. Volte a quem ajudou e conte o que mudou por causa da conversa.

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Mostrar o mapa primeiro a cada pessoa muda a quantidade de correções e a disposição de responder de novo?

**Método.** Em uma organização com muitas equipes pequenas, todas com o mesmo acordo escrito, sorteie as equipes em dois grupos. No primeiro, cada pessoa vê a parte dela antes de a equipe ver o resumo. No segundo, a equipe toda recebe o resumo ao mesmo tempo.

**Dado.** Correções pedidas por pessoa, resposta a uma segunda pesquisa três meses depois, saídas do estudo e uma pergunta sobre confiança no processo.

**Análise.** Compare as proporções entre equipes, e não entre pessoas, porque o sorteio foi por equipe. Escreva o plano de análise antes de ver os dados.

**Ameaças à validade.** Equipes conversam entre si. Quem aceita participar já confia mais. E o assunto da pergunta pode pesar mais do que a ordem da devolução.

**Ética.** Passe por um comitê de ética, mesmo que a empresa não exija. Combine com a direção, por escrito, que nenhum dado individual será entregue a ela. Preveja o que fazer se o mapa mostrar alguém isolado: a obrigação é cuidar, com discrição, e não publicar.

# lembrar
## O que está provado, o que foi medido e o que é opinião
**Provado.** Em uma árvore, a intermediação é o número de pares que perdem contato. Em qualquer rede, pelo menos duas pessoas têm o mesmo número de ligações. Uma resposta a mais ou a menos pode zerar a importância de uma ponte: o caso da folha é um exemplo, e um exemplo mostra que *pode*.

**Medido, como associação.** Quem descreve melhor a rede de conselho tem mais reputação de influência, em 33 pessoas [@krackhardt1990]. Quem liga grupos tem ideias mais bem avaliadas, em uma empresa [@burt2004]. O tipo de rede que ajuda depende do tipo de mudança, em 68 iniciativas [@battilana2012].

**Medido, com sorteio.** Ligações moderadamente fracas ajudam a mudar de emprego em uma rede social da internet [@rajkumar2022]. É outra pergunta, em outro lugar.

**Simulado.** O primeiro lugar de uma lista é mais frágil do que os primeiros três [@borgatti2006].

**Relatado por quem fez.** Os casos do banco e da agência de saúde. Ensinam mecanismos, e não frequências.

**Opinião desta aula.** O roteiro de sete passos, o teste das duas pessoas que comparam o que ouviram e a preferência por conversar antes de mapear.

## O que está em aberto
::: aberto O que acontece com quem está dos dois lados da ponte?
A revisão de Kwon e colegas nota que a pesquisa liga a corretagem aos ganhos de quem corre no meio e, em grande parte, deixa de lado os riscos e os efeitos para as outras pessoas [@kwon2020, p. 14 e 15]. Como investigar: medir, na mesma rede, salário, carga e satisfação de quem é ligado, antes e depois de a ponte surgir ou sumir. Ameaça à validade: pontes surgem onde já havia problema.
:::

::: aberto Quanto risco uma etiqueta acrescenta?
Romanini e colegas estudaram redes sem nenhuma informação sobre as pessoas e dizem isso como limite [@romanini2021]. Mapas de empresa quase sempre trazem setor ou cargo. Como investigar: com redes sorteadas de tamanho de equipe, contar quantas pessoas ficam únicas ao acrescentar uma etiqueta por vez. Dá para fazer sem dado de ninguém.
:::

::: aberto Como pedir licença a quem não pode recusar?
As fontes que lemos discordam sobre o lugar do consentimento no emprego [@wp249; @hentges2022; @zavanella2023]. Falta saber o que as pessoas *entendem* quando assinam. Como investigar: depois da explicação, pedir que cada uma diga com as próprias palavras quem verá o mapa e para quê, e comparar versões do bilhete.
:::

## O que faria esta aula mudar de conselho
- Evidência de que mapas feitos a partir de mensagens, sem nomes em nenhuma etapa, acham os mesmos buracos que a pergunta aberta. A objeção técnica cairia. A da confiança, não.
- Uma decisão da ANPD ou dos tribunais sobre análise de redes de pessoas empregadas. Não encontramos nenhuma nesta busca, o que não prova que não exista.
- Dados mostrando que devolver o mapa a cada pessoa causa mais sofrimento do que ajuda. Então o passo 6 do roteiro teria de mudar.

## Quando não fazer o mapa
**Quando há demissões ou reestruturação a caminho.** Nenhuma promessa de bom uso resiste, e as pessoas sabem.

**Quando existe denúncia ou conflito em apuração.** O mapa pode expor quem falou com quem. Procure o canal de denúncia e o jurídico.

**Quando o grupo cabe em uma sala.** Converse.

**Quando você não mostraria.** Se a ideia de a pessoa ver a própria linha dá vergonha, o problema não está no desenho. Está no que você pretende fazer com ele.
