# ideia
## Primeiro, o que não é troca
A palavra inglesa *trade-off* é usada para quase tudo. Aqui ela terá um sentido só, e ele começa pelo caso em que não há troca nenhuma.

::: definicao Dominância e troca
Sejam $a$ e $b$ duas opções com notas $a_1, \dots, a_n$ e $b_1, \dots, b_n$ em $n$ critérios, em que mais é sempre melhor. A opção $a$ **domina** $b$ quando $a_i \ge b_i$ em todos os critérios e $a_i > b_i$ em pelo menos um. Há **troca** entre $a$ e $b$ quando nenhuma domina a outra: passar de uma para a outra melhora algo e piora algo.
:::

Aplique isso ao Teatro Aurora. A reserva própria tem 5, 3 e 5. A fila tem 4, 2 e 4. A fila perde nos três critérios. Entre as duas não existe troca: existe uma opção pior.

Isso deveria incomodar. A fila não é uma ideia tola, e muita gente competente a escolheria. Se a tabela diz que ela não ganha em nada, há duas explicações. Ou a fila não serve mesmo para este teatro, ou **falta na tabela o critério em que ela é boa**. No caso, falta: a fila aguenta muita gente ao mesmo tempo, e nenhum dos três critérios mede isso. A parte "Rodar" acrescenta esse critério e mostra o que acontece.

Fica a primeira regra de leitura: uma opção dominada é uma pergunta sobre a tabela, antes de ser uma resposta sobre a opção.

```svg alt="Plano com prazo na horizontal e custo na vertical, de 1 a 5. A reserva própria está em prazo 3 e custo 5, o serviço em prazo 5 e custo 1, e a fila em prazo 2 e custo 4, dentro da área sombreada abaixo e à esquerda da reserva própria" legenda="Mais para a direita e para cima é melhor. A fila cai na área sombreada, onde tudo é pior do que a reserva própria. O serviço fica fora dela: ali há troca."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><rect x="50" y="50" width="180" height="210" fill="#6aaeff" opacity=".18"/><path d="M50 28V260H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><text x="110" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="38" y="223" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="170" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="38" y="181" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="230" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="38" y="139" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="290" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="38" y="97" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="350" y="280" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="38" y="55" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><text x="380" y="296" font-size="15" text-anchor="end" fill="#a9b7c6">prazo →</text><text x="12" y="20" font-size="15" text-anchor="start" fill="#a9b7c6">custo ↑ (5 = mais barato)</text><circle cx="230" cy="50" r="9" fill="#6aaeff"/><rect x="342" y="210" width="16" height="16" fill="#c084fc"/><path d="M170 82l10 18h-20z" fill="#fb8b8b"/><text x="246" y="55" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">reserva própria</text><text x="336" y="223" font-size="15" text-anchor="end" fill="#c084fc" font-weight="700">serviço</text><text x="170" y="122" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">fila</text><text x="140.0" y="192.8" font-size="15" text-anchor="middle" fill="#d3dde8">área pior que a</text><text x="140.0" y="212.8" font-size="15" text-anchor="middle" fill="#d3dde8">reserva própria</text></svg>
```

## Uma conta de 1772
Em setembro de 1772, o químico Joseph Priestley hesitava em aceitar um emprego e pediu conselho a Benjamin Franklin. Franklin respondeu que não podia dizer *o que* decidir, mas podia dizer *como*. Divida uma folha em duas colunas, a favor e contra. Durante três ou quatro dias, anote os motivos conforme aparecem. Depois, estime o peso de cada um. Se um motivo de um lado equivale a dois do outro, risque os três. O que sobrar mostra para onde a balança pende. Ele chamou isso de álgebra moral ou prudencial [@franklin1772].

A carta tem duas ideias que muita planilha perdeu. A primeira é a razão do método: a dificuldade vem de os motivos não estarem todos presentes na mente ao mesmo tempo, e por isso ele gasta dias juntando-os. A segunda é a honestidade sobre o resultado. Franklin avisa que esse peso não tem a precisão das quantidades algébricas, e que o ganho é julgar melhor, com menos chance de um passo precipitado. E riscar motivos equivalentes é, em miniatura, a taxa de câmbio que vem adiante.

## O ponto em que uma decisão puxa dois lados
A engenharia de software deu nome a isso em um método de avaliação criado no Software Engineering Institute, o ATAM, sigla em inglês de método de análise de trocas de arquitetura. Ele distingue duas coisas [@kazman2002, p. 3]:

- **Ponto de sensibilidade**: uma decisão de arquitetura que afeta a medida de um atributo de qualidade.
- **Ponto de troca**: uma decisão que afeta mais de uma medida, algumas para melhor e outras para pior.

A diferença orienta a conversa. Um ponto de sensibilidade se resolve com teste: qual tamanho de memória dá a resposta em 2 segundos? Um ponto de troca não se resolve só com teste, porque depois de medir os dois lados ainda é preciso dizer quanto um vale em relação ao outro. A trava curta na cadeira é um ponto de troca. Ela melhora a garantia de lugar único e piora o tempo de quem espera na fila do caixa.

Os mesmos autores reconheceram um limite do ATAM. As maiores trocas de um sistema grande costumam ser econômicas, e o método não dava orientação sobre isso [@kazman2002, p. 1]. Por esse motivo criaram um segundo método, o CBAM, que põe custo e benefício na conta. Voltaremos a ele com números reais.

## Trocas que se repetem em arquitetura
Algumas trocas aparecem tanto que vale conhecê-las de antemão. Guilherme Vale e colegas entrevistaram nove profissionais sobre catorze padrões usados com microsserviços, e contaram quantas pessoas citavam cada ganho e cada dor [@vale2022, p. 5-6]. Cinco deles:

| padrão, e quantas pessoas o usavam | ganho mais citado | dor mais citada |
|---|---|---|
| ponto único de entrada, *gateway routing* (9) | desacoplamento (7) | ponto único de falha (4) |
| configuração fora do serviço (8) | desacoplamento e manutenção (6 cada) | complexidade (3) |
| leitura separada da escrita, CQRS (6) | escala (3) | complexidade (5) |
| processo auxiliar, *sidecar* (5) | facilidade de monitorar (5) | complexidade de operação (1) |
| juntar cargas na mesma máquina (5) | escala (5) | nenhuma |

Duas leituras. A primeira: a dor mais comum é "complexidade", uma palavra que não diz quem sofre. Complexidade de operação é uma pessoa acordada às três da manhã. Ao escrever uma troca, substitua "mais complexo" por quem faz o quê a mais.

A segunda é a última linha. Ninguém relatou dor em juntar cargas. Isso quase certamente fala da amostra, de cinco pessoas, e não do padrão: cargas na mesma máquina disputam recursos. **Uma opção sem preço na sua tabela é uma opção que ninguém investigou.** Esta interpretação é da aula.

Richards e Ford chegam ao mesmo lugar pela experiência. Tratam como primeira lei do ofício que tudo em arquitetura é troca, e acrescentam: quem acha que encontrou uma exceção, provavelmente, ainda não achou o preço [@richardsford2020, p. 19]. "Lei" ali é jeito de falar. Entre duas opções dadas, uma pode dominar a outra, como a fila já mostrou. O conselho resiste assim mesmo, porque fala da opção recomendada contra tudo o que ficou de fora. Na próxima revisão, peça o preço dela antes de pedir os benefícios.

## Restrição não entra na soma
Alguns requisitos não se trocam. Se a lei exige meia-entrada, uma opção que não consegue vendê-la está fora, ainda que seja barata e fique pronta amanhã. Eric Smith, em uma tese da Universidade do Arizona dedicada aos estudos de troca em engenharia, separa os requisitos obrigatórios dos que podem ser negociados: os primeiros precisam ser atendidos, ou a alternativa não é viável [@smith2006, p. 27].

Misturar os dois é um erro silencioso. Dê nota 1 em "atende à lei" e peso 5, e a opção ilegal perde só alguns pontos. Um prazo excelente pode compensar esses pontos, e a tabela recomenda descumprir a lei. **O que não pode ser compensado sai da tabela e vira filtro**, aplicado antes.

## Desvantagem não é risco
A outra confusão frequente é entre o que vai acontecer e o que pode acontecer. Um estudo de 2025, que usaremos na próxima parte, define assim: a desvantagem afeta a solução sempre, como uma licença cara; o risco tem uma probabilidade, e pode nem ocorrer [@borowa2025, p. 5]. "A equipe terá de construir" é uma desvantagem da reserva própria. "A pessoa que conhece o banco pode sair no meio" é um risco. A primeira se aceita ou se recusa. O segundo se aceita, se reduz ou se acompanha.

Quem escreve só os riscos esconde o preço certo atrás do preço possível.

## Um preço bem escrito responde a três perguntas
"Piora: mais complexo" não é um preço. Na prática da autora, a coluna do que piora só está pronta quando responde a três perguntas, para **todas** as opções, inclusive a preferida.

**Quem sente, e em que unidade?** "Fica mais lento" vira "a bilheteira espera 4 segundos por venda, umas 200 vezes por dia". Sem pessoa e sem unidade, ninguém consegue dizer se aceita.

**O preço vem com a escolha ou é só de hoje?** A reserva própria sempre vai pedir alguém que cuide dela: isso vem com a escolha. "A equipe nunca fez uma trava dessas" é verdade nesta temporada, e deixa de ser depois da primeira. O segundo tipo leva a data em que foi lido. Misturar os dois faz um defeito passageiro virar argumento eterno. O erro contrário é pior: chamar de passageiro um preço que nunca vai embora.

**Que fato traria a opção recusada de volta?** Cada recusada ganha uma porta. *Encostada*, quando a recusa foi por circunstância, com o fato que a abre. *Fechada*, quando fere lei ou princípio, com o motivo. "Se o cenário mudar" não é fato. "Se a sala passar de 300 para 900 lugares" é. O gatilho completo, com dono e data, está em [aula:adrvivo].

```svg alt="Quatro portas do teatro. Reserva própria, aberta: foi a escolhida. Fila, encostada: volta com sala maior. Serviço, encostada: volta se o prazo cair. Vender sem meia-entrada, fechada: fere a lei" legenda="Uma porta por opção. Aberta é a escolhida. Encostada volta com um fato, escrito ao lado. Fechada não volta, e a folha diz por quê."
<svg viewBox="0 0 400 306" font-family="system-ui"><rect width="400" height="306" fill="#0f1419"/><rect x="20" y="14" width="44" height="58" fill="#0b0f14" stroke="#a9b7c6" stroke-width="2"/><path d="M20 14l-0 58l16 -8v-42z" fill="#34d399" opacity=".85"/><path d="M44 43H60" fill="none" stroke="#34d399" stroke-width="2.5"/><path d="M62 43l-8.0 -5v10z" fill="#34d399"/><g transform="translate(348 26) scale(1.35)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 6a8 3 0 1 0 16 0a8 3 0 1 0 -16 0" /><path d="M4 6v6a8 3 0 0 0 16 0v-6" /><path d="M4 12v6a8 3 0 0 0 16 0v-6" /></g><text x="82" y="39" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Reserva própria</text><text x="82" y="61" font-size="15" text-anchor="start" fill="#34d399">aberta: a escolhida</text><rect x="20" y="86" width="44" height="58" fill="#0b0f14" stroke="#a9b7c6" stroke-width="2"/><path class="move" d="M20 86v58l34 -5v-48z" fill="#facc15" opacity=".8"><animate attributeName="d" dur="5s" repeatCount="indefinite" values="M20 86v58l34 -5v-48z;M20 86v58l26 -7v-44z;M20 86v58l34 -5v-48z"/></path><g transform="translate(348 98) scale(1.35)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 10h14l-4 -4" /><path d="M17 14h-14l4 4" /></g><text x="82" y="111" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Fila com confirmação</text><text x="82" y="133" font-size="15" text-anchor="start" fill="#facc15">volta se a sala chegar a 900</text><rect x="20" y="158" width="44" height="58" fill="#0b0f14" stroke="#a9b7c6" stroke-width="2"/><path class="move" d="M20 158v58l34 -5v-48z" fill="#facc15" opacity=".8"><animate attributeName="d" dur="5s" repeatCount="indefinite" values="M20 158v58l34 -5v-48z;M20 158v58l26 -7v-44z;M20 158v58l34 -5v-48z"/></path><g transform="translate(348 170) scale(1.35)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9.785 6l8.215 8.215l-2.054 2.054a5.81 5.81 0 1 1 -8.215 -8.215l2.054 -2.054" /><path d="M4 20l3.5 -3.5" /><path d="M15 4l-3.5 3.5" /><path d="M20 9l-3.5 3.5" /></g><text x="82" y="183" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Serviço contratado</text><text x="82" y="205" font-size="15" text-anchor="start" fill="#facc15">volta se o prazo encurtar</text><rect x="20" y="230" width="44" height="58" fill="#0b0f14" stroke="#a9b7c6" stroke-width="2"/><rect x="20" y="230" width="44" height="58" fill="#fb8b8b" opacity=".75"/><g transform="translate(30 245) scale(1.05)" fill="none" stroke="#0f1419" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 13a2 2 0 0 1 2 -2h10a2 2 0 0 1 2 2v6a2 2 0 0 1 -2 2h-10a2 2 0 0 1 -2 -2v-6" /><path d="M11 16a1 1 0 1 0 2 0a1 1 0 0 0 -2 0" /><path d="M8 11v-4a4 4 0 1 1 8 0v4" /></g><g transform="translate(348 242) scale(1.35)" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 10l7.383 7.418c.823 .82 .823 2.148 0 2.967a2.11 2.11 0 0 1 -2.976 0l-7.407 -7.385" /><path d="M6 9l4 4" /><path d="M13 10l-4 -4" /><path d="M3 21h7" /><path d="M6.793 15.793l-3.586 -3.586a1 1 0 0 1 0 -1.414l2.293 -2.293l.5 .5l3 -3l-.5 -.5l2.293 -2.293a1 1 0 0 1 1.414 0l3.586 3.586a1 1 0 0 1 0 1.414l-2.293 2.293l-.5 -.5l-3 3l.5 .5l-2.293 2.293a1 1 0 0 1 -1.414 0" /></g><text x="82" y="255" font-size="16" text-anchor="start" fill="#e6edf3" font-weight="700">Vender sem meia-entrada</text><text x="82" y="277" font-size="15" text-anchor="start" fill="#fb8b8b">não volta: fere a lei</text></svg>
```

Há um quarto cuidado, de convivência. O guia de revisão do [adr_hub](https://github.com/sophie-pyxis/adr_hub), projeto público da autora, pede que as opções sejam escritas com o mesmo cuidado e que **quem prefere a outra confira o texto dela** [@adrhub, guia da revisão]. Três linhas para a recusada e três parágrafos para a escolhida já são um voto.

O preço desse capricho é tempo: uns vinte minutos por opção, na experiência da autora, sem medida formal. Não vale para o que se desfaz em um dia. E se só existe uma opção real, escreva isso. Uma adversária de palha engana mais do que uma linha vazia. Como registrar a recusa dentro do documento está em [aula:adr] e [aula:adrmodelo].

## O peso é uma taxa de câmbio
Quase toda pessoa responde "a importância" quando perguntam o que é o peso. A resposta produz tabelas erradas, e vale o esforço de trocá-la por outra.

Na soma ponderada, o total de uma opção é
$$ V(a) = \sum_{i=1}^{n} w_i\, a_i $$
Suponha que uma opção perca $\Delta_1$ pontos no critério 1 e ganhe $\Delta_2$ no critério 2. O total não muda quando
$$ w_1 \Delta_1 = w_2 \Delta_2 \quad\Longleftrightarrow\quad \frac{\Delta_2}{\Delta_1} = \frac{w_1}{w_2} $$

A razão entre dois pesos diz quantos pontos de um critério pagam um ponto do outro. É uma taxa de câmbio. No teatro, cadeira única pesa 5 e prazo pesa 3. Logo, um ponto de cadeira única vale 5/3 de ponto de prazo.

Agora dê sentido aos pontos. Digamos que cair de 5 para 4 em cadeira única signifique uma venda repetida por temporada, e que cada ponto de prazo signifique três semanas. São números inventados para a aula. Os pesos 5 e 3 afirmam, então, que a direção aceitaria uma cadeira vendida duas vezes por temporada em troca de abrir a bilheteria cinco semanas antes. **Essa frase pode ser julgada por quem dirige o teatro. "Peso 5" não pode.**

Denis Bouyssou, pesquisador de teoria da decisão no CNRS francês, resume a cautela em uma aula para doutorandos: ao construir esse tipo de modelo por métodos diretos, a importância não tem papel explícito, e a palavra "peso" nem deveria ser pronunciada [@bouyssou, slide 64].

## O peso depende do tamanho da diferença
Se o peso converte uma escala em outra, ele depende de onde cada escala começa e termina. Uma metanálise de casos reais, assinada por Mika Marttunen, Valerie Belton e Judit Lienert, lembra a definição da teoria do valor: o peso é um fator de escala, que reflete quanto vale percorrer a faixa inteira daquele critério, do pior ao melhor resultado possível [@marttunen2018, p. 4-5].

A consequência surpreende. "Custo é muito importante para nós" não autoriza peso alto em custo. Se as três opções custam entre 100 e 103 mil reais, a diferença é pequena, e o peso do custo deve ser baixo, por mais que a empresa se preocupe com dinheiro. Se custam entre 100 e 600 mil, o mesmo critério merece peso alto. A pergunta certa nunca é "quanto o custo importa?". É "**quanto importa sair de 600 para 100, comparado com sair de nove para seis meses?**". Essa forma de perguntar se chama ponderação por balanço, ou *swing*, porque compara o balanço de um critério com o do outro.

Ralph Keeney, um dos fundadores da área, dedicou um artigo a doze erros frequentes ao definir trocas de valor, com sugestões para evitá-los [@keeney2002]. Só tivemos acesso ao resumo; o artigo é a leitura seguinte para quem vai conduzir esse tipo de conversa.

## O que a soma supõe sem avisar
Somar notas parece neutro. Não é. A soma só representa as preferências de alguém se elas tiverem certa forma, e a teoria diz qual.

::: definicao Independência entre critérios
As preferências sobre um grupo de critérios são **independentes** dos demais quando a ordem entre duas opções, que só diferem naquele grupo, não muda se trocarmos o valor comum dos outros critérios.
:::

::: exemplo Peixe, carne e vinho
Com vinho branco, uma pessoa prefere peixe a carne. Com vinho tinto, prefere carne a peixe. A preferência sobre o prato depende do vinho [@bouyssou, slide 40]. Nenhuma soma de "nota do prato" com "nota do vinho" reproduz essa ordem. Veja por quê: a primeira preferência exigiria nota maior para o peixe, e a segunda, nota maior para a carne.
:::

O teorema central da área afirma que, com três critérios ou mais que façam diferença, e sob condições técnicas de continuidade, as preferências podem ser representadas por uma soma **se, e somente se**, a ordem for completa, coerente, e os critérios forem independentes nesse sentido [@bouyssou, slide 61]. Com dois critérios, é preciso ainda uma condição extra [@bouyssou, slide 59].

Em arquitetura, a independência falha mais do que se imagina. Uma cópia do banco em outra região vale muito se houver alguém de plantão para acioná-la, e quase nada se não houver. "Redundância" e "plantão" são o peixe e o vinho. Há duas saídas honestas. A primeira é fundir os dois em um critério só, como "tempo para voltar depois de uma queda". A segunda é comparar pacotes completos, e não peças soltas.

## Três respostas para a mesma dificuldade
Os métodos que existem diferem em até onde aceitam reduzir a escolha a um número.

| família | o que faz | o que exige de quem decide | quem perde quando dá errado |
|---|---|---|---|
| soma com pesos, SMART, CBAM | converte tudo em uma moeda e ordena | dizer a taxa de câmbio | quem está em um critério que foi compensado |
| comparação qualitativa: Pugh, prós e contras | marca melhor, igual ou pior e procura uma opção híbrida | concordar sobre os critérios | quem sofre uma diferença enorme marcada só como "pior" |
| métodos de superação, como o ELECTRE | compara aos pares e admite "não dá para comparar" | dizer limites de veto | quem precisava de uma ordem completa |

Davide Falessi, Giovanni Cantone, Rick Kazman e Philippe Kruchten compararam as técnicas propostas para arquitetura de software. Concluíram que não há uma melhor. Cada uma é mais vulnerável a certas dificuldades, e a recomendação deles é escolher a técnica pela dificuldade que se quer evitar [@falessi2011]. É uma troca sobre como fazer trocas.

# imagine
## Onde a balança ajuda e onde engana
A balança acerta no ponto principal: os dois apartamentos têm algo a favor, e nenhum prato fica vazio. Ela engana em outro. Em uma balança, o peso está na coisa. Em uma decisão, o peso está em quem escolhe, e duas pessoas honestas olham os mesmos apartamentos e veem a balança pender para lados opostos.

Ela esconde ainda uma suposição mais funda: a de que sempre existe um ponto de equilíbrio. A filosofia discute isso há décadas com um argumento curto. Imagine uma carreira na música e outra no direito, e que nenhuma lhe pareça melhor. Serão iguais? Se fossem, um pequeno aumento de salário no direito deveria decidir a questão. Para muita gente, não decide. Então as duas não eram melhores, nem piores, nem iguais [@hsieh2025]. Há quem conclua que certos valores não têm medida comum. Há quem responda que só falta clareza sobre o que se quer. O debate segue aberto.

Para quem projeta sistemas, o teste do pequeno aumento é útil na prática. Se duas opções parecem empatadas, melhore um pouco uma delas em pensamento, com 5% a menos de custo. Se isso resolver, era empate mesmo, e qualquer desempate serve. **Se não resolver, o total igual está escondendo diferenças que ninguém sabe converter**, e mais uma casa decimal não vai ajudar. É hora de conversar sobre o que cada lado perde.

# preveja
## A mesma pessoa, duas taxas de câmbio
A previsão pedida nesta parte tem resposta certa: a conta dá 37 contra 44. A dificuldade maior vem antes dela, na hora de escolher os pesos. O que as pessoas dizem que valorizam muda com o jeito de perguntar.

Um experimento clássico de Amos Tversky, Shmuel Sattath e Paul Slovic, descrito na tese de Smith, usou dois programas de segurança no trânsito. O programa X deixaria 500 mortes por ano e custaria 55 milhões de dólares. O programa Y deixaria 570 e custaria 12 milhões. Quando a pergunta era "qual você escolhe?", 67% ficaram com o X. Quando o custo do X vinha em branco e a pessoa tinha de dizer que valor igualaria os dois, menos de 4% escreveram 55 milhões ou mais [@smith2006, p. 143].

As duas respostas não combinam. Quem escolhe X está dizendo que 70 vidas valem os 43 milhões de diferença. Quem preenche um valor menor está dizendo que não valem. Escolher puxa a atenção para o critério mais nobre; preencher um número puxa a atenção para a proporção. Uma tabela de pesos pede números. Uma reunião pede escolhas. **Não se espante quando a mesma diretoria aprova pesos de manhã e recusa o resultado deles à tarde.**

## Detalhar um critério aumenta o peso dele
Martin Weber, Franz Eisenführ e Detlof von Winterfeldt pediram a participantes que distribuíssem pesos em árvores com três objetivos, detalhados em três, quatro, cinco ou seis atributos. As partes mais detalhadas receberam peso significativamente maior do que as menos detalhadas, com várias técnicas de ponderação [@weber1988].

Pense em como nasce a tabela de uma equipe técnica. "Segurança" vira quatro linhas, porque há uma especialista na sala. "Experiência de quem compra" vira uma, porque ninguém da bilheteria foi convidado. Ninguém agiu de má-fé, e a tabela já nasceu inclinada.

## Mudar a faixa e não mudar o peso
O segundo erro previsível é o oposto da regra da parte anterior. Rüdiger von Nitzsch e Martin Weber variaram a faixa de resultados de um critério. A teoria exige que o peso acompanhe a faixa. As pessoas ajustaram menos do que deveriam, nos dois métodos testados [@nitzsch1993].

Junte os dois achados e você tem um roteiro de erro que se repete: a equipe reaproveita os pesos do projeto passado, com outras faixas de custo e de prazo, e não percebe que mudou de opinião sem querer.

## A lista de opções nasce curta, e ninguém sente falta
A tabela só compara o que está nela. Quantas opções uma pessoa competente deixa de fora? Antonio Dacorso mediu isso na tese de doutorado que defendeu na USP. Ele apresentou o caso de uma decisão estratégica a 174 alunos de MBA, de quatro escolas da Grande São Paulo. Depois juntou as respostas de todos em uma árvore de alternativas possíveis.

No grupo de controle, cada pessoa gerou em média cinco alternativas. Elas cobriam 39% dos galhos principais da árvore e 17% dos ramos menores [@dacorso2004, p. 116]. A experiência declarada com problemas parecidos não fez diferença estatística [@dacorso2004, p. 115].

O autor testou dois remédios conhecidos. Um deles era separar o momento de criar opções do momento de julgá-las, conselho repetido em qualquer oficina. A média foi de 3,53 para 3,89 alternativas, depois de um ajuste. A diferença é pequena e pode ser acaso: o valor-p foi 0,16 [@dacorso2004, p. 127-128]. As hipóteses não foram aceitas. O resultado não prova que o conselho seja inútil. Prova que ele merece menos confiança do que recebe.

O que a árvore mostrou de mais útil está no método. **Nenhuma pessoa viu o quadro inteiro, e o conjunto das pessoas viu muito mais.** Peça opções por escrito, em separado, antes da reunião, e junte. É barato, e não depende de ninguém ser mais criativo.

## Como quem decide arquitetura decide de verdade
Sandun Dasanayake e colegas entrevistaram dez pessoas responsáveis por arquitetura em três empresas europeias de pequeno e médio porte. Só uma disse usar um método ao menos semiformal. Cinco times escolhiam a opção que atendesse a critérios combinados antes, três comparavam prós e contras, e dois ficavam com a primeira opção satisfatória [@dasanayake2015, p. 5-6]. Entre os apoios que cada pessoa citou para as próprias decisões, a experiência apareceu em nove casos e a intuição em sete [@dasanayake2015, p. 6]. Quatro delas apontaram o risco que vinha junto: deixar passar uma solução melhor [@dasanayake2015, p. 7].

São dez entrevistas em três empresas, o que serve para descrever e não para generalizar. Um questionário de 2026, com 54 pessoas de empresas diferentes, acrescenta um dado sobre quem está na sala. Vinte e uma disseram que uma pessoa arquiteta participa com frequência das decisões, e só dezesseis tinham alguém com esse cargo no time [@borowa2026, p. 8]. Para as autoras e o autor, há arquitetas e arquitetos informais. Se o critério de quem vota na tabela for o cargo, parte de quem decide fica de fora.

## A experiência não protege
O palpite natural é que gente experiente erra menos nesse tipo de julgamento. Klara Borowa, Rodrigo Rebouças de Almeida e Marion Wiese testaram um treino de três técnicas: listar mais de uma solução, dizer ao menos uma desvantagem de cada e dizer ao menos um risco. Participaram 16 estudantes e 20 profissionais, em pares do mesmo projeto. Uma pessoa de cada par recebeu o treino e a outra não. Depois, cada uma discutiu em voz alta melhorias na arquitetura que conhecia [@borowa2025, p. 4-5].

| medida, média por pessoa | sem treino | com treino | valor-p |
|---|---|---|---|
| afirmações enviesadas | 49,9% | 23,1% | 0,0008 |
| desvantagens citadas | 2,75 | 5,00 | 0,0123 |
| vezes em que listou várias opções | 1,75 | 3,81 | 0,0018 |
| argumentos contra uma opção | 3,25 | 7,28 | 0,0022 |
| riscos citados | 2,13 | 3,25 | 0,0692 |

Os números são da tabela V do estudo [@borowa2025, p. 7] e excluem dois pares do piloto. Três resultados merecem atenção. O aumento dos riscos citados não foi estatisticamente significativo. O viés de confirmação, que é procurar só o que apoia a escolha já feita, também não caiu de modo significativo. E os profissionais mostraram **mais** vieses do que os estudantes, com e sem treino. O grupo que fez o estudo sugere que o apego ao sistema em que se trabalhou por anos explique isso [@borowa2025, p. 8-9].

Os limites: as pessoas eram voluntárias, a classificação das falas depende de quem as lê, e contar frases enviesadas é uma simplificação do pensamento [@borowa2025, p. 10]. Também não se mediu se as decisões ficaram melhores. O estudo mostra que o *raciocínio* muda. É menos do que gostaríamos, e já justifica escrever o ponto fraco ao lado da escolha, como a aula pede.

# rodar
## Quanto falta para a decisão virar
A conta da aula dá um vencedor. Uma diretoria precisa de mais uma informação: quanto a opinião dela teria de mudar para o vencedor ser outro. Isso tem fórmula.

::: teorema Ponto de virada de um peso
Sejam $a$ e $b$ duas opções, $F = V(a) - V(b)$ a folga entre os totais e $d_k = a_k - b_k$ a diferença no critério $k$. Mantidos os outros pesos, as duas empatam quando o peso do critério $k$ vale
$$ w_k^{*} = w_k - \frac{F}{d_k} \qquad (d_k \ne 0) $$
De um lado de $w_k^{*}$ vence $a$; do outro, vence $b$. Portanto, ao variar um peso só, cada par de opções troca de ordem no máximo uma vez.
:::

::: demonstracao
Trocar $w_k$ por $w_k + t$ muda a folga para $F + t\,d_k$, porque os outros termos não se alteram. Essa função de $t$ é uma reta com inclinação $d_k \ne 0$, e uma reta assim corta o zero uma única vez, em $t = -F/d_k$. O sinal da folga é um antes desse ponto e o oposto depois.
:::

Na aula, $a$ é a reserva própria, $b$ é o serviço, e a folga é $F = 44 - 37 = 7$.

| Critério | Peso hoje | Diferença entre as notas | Peso em que empata |
|---|---|---|---|
| cadeira única | 5 | 5 - 4 = 1 | 5 - 7 ÷ 1 = -2 (impossível) |
| prazo | 3 | 3 - 5 = -2 | 3 + 7 ÷ 2 = 6,5 |
| custo | 2 | 5 - 1 = 4 | 2 - 7 ÷ 4 = 0,25 |

Três leituras saem daqui. No prazo, a virada está em 6,5: a direção teria de dar ao prazo mais peso do que à cadeira única. No custo, está em 0,25: o serviço só venceria se o custo quase não importasse. E na cadeira única, o ponto de empate é negativo. Como peso negativo não faz sentido, **nenhum peso de cadeira única muda essa escolha**. A reunião que discutir por uma hora se esse peso deve ser 4 ou 5 está discutindo algo que não decide nada.

A tabela serve, então, para decidir *o que vale a pena discutir*. É um uso melhor do que o de dar a resposta.

## Todos os pesos de uma vez
Mexer em um peso por vez não mostra o que acontece quando dois mudam juntos. Com três critérios, dá para testar tudo. Testamos todos os pesos inteiros de 1 a 10 e contamos quem vence. Depois, acrescentamos o critério que faltava, "aguentar o pico", com notas inventadas para a aula.

Dá para refazer em uma planilha com mil linhas, uma por combinação. A reserva própria vence o serviço quando o peso da cadeira, mais 4 vezes o do custo, passa de 2 vezes o do prazo. No pico, as notas são 2 para a reserva própria, 5 para a fila e 4 para o serviço, e as combinações passam a ser 10 mil.

| Critérios | Reserva própria | Fila | Serviço | Empate |
|---|---|---|---|---|
| os três da aula | 874 | 0 | 110 | 16 |
| os três e o pico | 3.810 | 3.441 | 2.301 | 448 |

Na primeira linha da tabela, a fila tem zero vitórias em mil combinações. Era de esperar: ela é dominada, e a parte "Linha a linha" prova que nenhum peso a salva. Na segunda linha, a fila vence mais de um terço das vezes. **Um critério a mais fez o que nenhum ajuste de peso faria.**

Cuidado com a leitura dessas contagens. "Vence em 87% das combinações" não é "tem 87% de chance de ser a certa". A contagem trata todos os pesos de 1 a 10 como igualmente plausíveis, e isso é uma suposição da contagem. O número serve para comparar a firmeza de duas decisões, não para anunciar certeza.

## E se as notas estiverem erradas?
Os pesos são opinião, e as notas também. "Prazo 3" veio da estimativa de alguém. Deixe cada nota subir ou descer um ponto, dentro da escala, e refaça a conta com os pesos da aula.

As notas 5, 3 e 5 da reserva própria viram $2 \times 3 \times 2 = 12$ combinações, porque o 5 só pode descer. As notas 4, 5 e 1 do serviço viram $3 \times 2 \times 2 = 12$. Juntas, são $12 \times 12 = 144$.

| Resultado | Combinações | Parte do total |
|---|---|---|
| a reserva própria vence | 101 | 70% |
| empate | 12 | 8% |
| o serviço vence | 31 | 22% |

A reserva própria vence em 70% das combinações. É uma vantagem, e está longe de ser unanimidade. Quem disser à direção que a decisão é "44 a 37" está mostrando uma precisão que as notas não têm. Quem disser "ela vence, a menos que tenhamos errado duas ou três notas para o mesmo lado" está dizendo o que se sabe.

A pergunta seguinte é onde gastar uma semana de investigação. A resposta sai da mesma lógica: na nota que, mudando um ponto, mais mexe na folga, e que a equipe conhece menos. Aqui os pesos dizem que um ponto em cadeira única mexe 5, e a equipe pode testar essa garantia com um protótipo em poucos dias.

## A nota média esconde o azar
Há uma incerteza que não vem de estimar mal. Uma opção pode dar resultado diferente a cada vez. Suponha dois desenhos com nota 8 em disponibilidade. O primeiro entrega 8 sempre. O segundo entrega 10 em oito de cada dez meses e 0 nos outros dois. A média é a mesma: 0,8 × 10 + 0,2 × 0 = 8. Para um blog, tanto faz. Para a venda de ingressos na semana da estreia, um mês com nota 0 pode fechar o teatro.

A soma ponderada, sozinha, não distingue os dois. Quem precisa distinguir tem duas saídas: criar um critério para o pior caso ("maior tempo parado em uma temporada") ou pôr um limite como filtro ("nunca mais de duas horas"). As duas obrigam a dizer quanto azar se aceita, e essa resposta pertence a quem responde pelo teatro.

## Um caso real em que a incerteza trocou a primeira colocada
O sistema que processa dados dos satélites de observação da Terra da NASA recebia centenas de gigabytes por dia. Seu gerente tinha verba anual limitada e muitas melhorias desejadas. A equipe aplicou o CBAM: distribuiu 100 votos entre dez cenários, deu utilidade de 0 a 100 a cada nível de resposta e calculou, para dez estratégias, o benefício dividido pelo custo [@kazman2002, p. 9-15].

Na primeira rodada, a campeã foi "guardar o pedido assim que ele chega", com retorno 0,79. Na segunda, a equipe listou riscos. O banco de dados escolhido podia sair de linha, a interface nova podia exigir muito mais código, e assim por diante. Com os riscos, o custo máximo dessa estratégia foi de 1.200 para cerca de 7.150 [@kazman2002, p. 17-19]. A tabela refaz a comparação com cinco das dez estratégias.

Sem risco, o retorno é o benefício dividido pelo custo: na primeira linha, $950 / 1200 = 0{,}79$. Com risco, a coluna final é o ponto do meio entre o pior e o melhor retorno: $(0{,}119 + 0{,}790) / 2 = 0{,}45$.

| Estratégia | Benefício | Custo | Sem risco | Pior | Melhor | Com risco |
|---|---|---|---|---|---|---|
| 1 guardar o pedido logo | 950 | 1.200 | 0,79 | 0,119 | 0,790 | 0,45 |
| 2 dividir pedido grande | 200 | 400 | 0,50 | 0,409 | 0,611 | 0,51 |
| 3 juntar pedidos pequenos | 275 | 400 | 0,69 | 0,563 | 0,840 | 0,70 |
| 8 avisar falha de verdade | 150 | 300 | 0,50 | 0,409 | 0,611 | 0,51 |
| 9 seguir cada item | 225 | 1.000 | 0,23 | 0,123 | 0,275 | 0,20 |

A primeira colocada caiu para quarto lugar. A terceira estratégia, mais modesta e sem nenhum risco listado, passou a liderar. O relatório vai além e calcula a chance de cada ordem estar errada: a probabilidade de a antiga campeã ser melhor do que a nova ficou em 23%. A regra prática proposta ali é boa: se essa probabilidade entre duas opções ficar entre 40% e 60%, prefira gastar mais esforço em estimar do que escolher [@kazman2002, p. 20].

```svg alt="Dois eixos verticais, sem risco e com risco. Guardar o pedido logo desce de 0,79 para 0,45. Juntar pedidos pequenos fica perto de 0,70 e passa a ser a primeira. Dividir pedido grande fica perto de 0,50, e seguir cada item, perto de 0,20" legenda="Cada linha é uma estratégia do caso da NASA. À esquerda, o retorno sem riscos; à direita, com eles. A linha que despenca é a que parecia melhor."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><path d="M120 48V262M282 48V262" stroke="#475569" stroke-width="2"/><text x="120" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">sem risco</text><text x="282" y="28" font-size="15" text-anchor="middle" fill="#a9b7c6" font-weight="700">com risco</text><path d="M120 53L282 155" stroke="#fb8b8b" stroke-width="3"/><circle cx="120" cy="53" r="6" fill="#fb8b8b"/><circle cx="282" cy="155" r="6" fill="#fb8b8b"/><text x="108" y="58.0" font-size="15" text-anchor="end" fill="#fb8b8b">0,79</text><text x="294" y="172" font-size="15" text-anchor="start" fill="#fb8b8b">0,45 guardar</text><path d="M120 83L282 80" stroke="#34d399" stroke-width="3"/><circle cx="120" cy="83" r="6" fill="#34d399"/><circle cx="282" cy="80" r="6" fill="#34d399"/><text x="108" y="88.00000000000003" font-size="15" text-anchor="end" fill="#34d399">0,69</text><text x="294" y="85" font-size="15" text-anchor="start" fill="#34d399">0,70 juntar</text><path d="M120 140L282 137" stroke="#6aaeff" stroke-width="3" stroke-dasharray="6 4"/><circle cx="120" cy="140" r="6" fill="#6aaeff"/><circle cx="282" cy="137" r="6" fill="#6aaeff"/><text x="108" y="145.0" font-size="15" text-anchor="end" fill="#6aaeff">0,50</text><text x="294" y="136" font-size="15" text-anchor="start" fill="#6aaeff">0,51 dividir</text><path d="M120 221L282 230" stroke="#c084fc" stroke-width="3" stroke-dasharray="2 4"/><circle cx="120" cy="221" r="6" fill="#c084fc"/><circle cx="282" cy="230" r="6" fill="#c084fc"/><text x="108" y="226.0" font-size="15" text-anchor="end" fill="#c084fc">0,23</text><text x="294" y="235" font-size="15" text-anchor="start" fill="#c084fc">0,20 seguir</text></svg>
```

Repare em dois detalhes de método. A equipe usou votos em múltiplos de cinco, porque achou que mais precisão não se justificava [@kazman2002, p. 11]. E decidiu os pesos por consenso, conversando, em vez de votar em separado como o método pedia [@kazman2002, p. 11]. A segunda escolha tem um preço, que a parte "Quebre" discute.

## Um caso inteiro: o preço do peixe em tempo real
Tudo aqui é composto e fictício, com números inventados. Acompanhe do pedido ao resultado, e repare em quando a melhor opção aparece.

**O pedido.** A Rede Maré Cheia tem 26 mercados de peixe. O preço muda no leilão do cais, e o painel de cada mercado é atualizado uma vez, às 4h. Na assembleia dos sócios, o diretor, Hermínio, prometeu "preço em tempo real". Cícera, a principal, recebe a tarefa em uma frase: "põe no ar até junho".

**As opções na primeira reunião.** Policarpo, que desenvolve o painel, traz três.

| opção | melhora | piora, e quem sente |
|---|---|---|
| A. atualizar a cada 15 minutos | o painel acompanha o cais | a conta do serviço, paga pela rede |
| B. programa sempre ligado | atraso de segundos | alguém de plantão também no domingo |
| C. duas vezes por dia, 4h e 14h | quase nada a manter | quem compra às 8h vê o preço das 4h |

Policarpo defende a A com um princípio sensato: "só pagamos pelo que usar". Cada atualização trabalha 2 minutos, e o serviço custa 50 centavos por minuto. São 96 por dia, 96 reais, 2.880 por mês.

### A conta tinha outra variável
Cícera abre a página de preços do serviço. Há um **tempo mínimo de 10 minutos por execução**. Cada atualização custa 5 reais, e não 1.

| opção | execuções por dia | por dia | por mês de 30 dias |
|---|---|---|---|
| A, como Policarpo calculou | 96 | R\$ 96 | R\$ 2.880 |
| A, com o mínimo cobrado | 96 | R\$ 480 | R\$ 14.400 |
| B, sempre ligado | não se aplica | R\$ 432 | R\$ 12.960 |
| C, duas vezes | 2 | R\$ 10 | R\$ 300 |

A pergunta que a autora faz antes de comparar custos é: **que variável manda na conta?** Aqui não é o volume de dados nem os minutos de trabalho. É o número de vezes. Com $n$ execuções por dia, a opção por horário custa $5n$ reais, e a sempre ligada, 432. Elas se cruzam em $n = 432/5 = 86{,}4$. A partir de 87 execuções por dia, ficar ligado o dia inteiro sai mais barato do que ligar de vez em quando.

```svg alt="Gráfico de custo diário por número de execuções. A linha por horário sobe 5 reais a cada execução. A linha sempre ligado fica em 432 reais. Elas se cruzam perto de 86 execuções. Com 96, por horário custa 480; com 22, custa 110" legenda="Na horizontal, execuções por dia. A linha azul cobra por vez; a roxa é fixa. À direita do ponto amarelo, ligar de vez em quando custa mais do que ficar ligado."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><rect x="280.6" y="26" width="87.4" height="210" fill="#fb8b8b" opacity=".13"/><path d="M56 22V236H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M56.0 236.0L368.0 32.0" fill="none" stroke="#6aaeff" stroke-width="3.5"/><path d="M56 89.1H368.0" fill="none" stroke="#c084fc" stroke-width="3.5" stroke-dasharray="9 5"/><text x="50" y="173.0" font-size="15" text-anchor="end" fill="#a9b7c6">200</text><text x="50" y="105.0" font-size="15" text-anchor="end" fill="#a9b7c6">400</text><text x="50" y="37.0" font-size="15" text-anchor="end" fill="#a9b7c6">600</text><text x="56.0" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="113.2" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">22</text><text x="212.0" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">60</text><text x="305.6" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">96</text><text x="368.0" y="256" font-size="15" text-anchor="middle" fill="#a9b7c6">120</text><circle cx="280.6" cy="89.1" r="7" fill="#facc15"/><text x="270.6" y="75.1" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">cruzam em 86</text><text x="66" y="111.1" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">sempre ligado: 432</text><circle cx="113.2" cy="198.6" r="6" fill="#34d399"/><text x="127.2" y="210.6" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">D: 22 vezes, 110</text><circle cx="305.6" cy="72.8" r="6" fill="#fb8b8b"/><text x="362.8" y="113.1" font-size="15" text-anchor="end" fill="#fb8b8b" font-weight="700">A: 480</text><text x="384" y="278" font-size="15" text-anchor="end" fill="#a9b7c6">execuções por dia</text><text x="8" y="16" font-size="15" text-anchor="start" fill="#a9b7c6">reais por dia</text><g transform="translate(200 155.3) scale(1)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 12a9 9 0 1 0 18 0a9 9 0 0 0 -18 0" /><path d="M12 7v5l3 3" /></g><text x="230" y="173.3" font-size="15" text-anchor="start" fill="#6aaeff">5 por vez</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="5s" begin="0s" repeatCount="indefinite" path="M56.0 236.0L368.0 32.0"/></circle></svg>
```

A conta foi refeita na lousa, com Policarpo segurando a caneta. O princípio dele estava certo, e a variável, errada. Dito assim, ele mesmo achou o cruzamento.

### Antes da escolha cara, uma sonda barata
Restava saber se o preço em tempo real mudava alguma compra. Hermínio tinha certeza. Lourival, que vende peixe há trinta anos em um dos mercados, também tinha, do lado oposto: "depois das nove o cais dorme".

Construir a opção B levaria seis semanas de duas pessoas, 480 horas. Cícera propõe uma **sonda**: uma prova curta, feita antes da obra, que responde a uma pergunta só. Durante seis dias, em cinco mercados, alguém anota a cada meia hora o preço do cais e o do painel. São 40 minutos por dia em cada mercado, 20 horas ao todo, ou 4% da obra.

A folha da sonda foi escrita na véspera:

- **Pergunta.** Depois das 4h, o preço do cais se afasta mais de 5% do painel, em pelo menos metade dos dias?
- **Sim** leva a discutir A ou B. **Não** leva a C.
- **Não consegui decidir**, se faltar anotação em mais de dois dos seis dias.
- **O que ela não prova.** Que o cliente compraria mais. Que valeria em outra época do ano.

A terceira resposta é a que mais falta por aí. Sem ela, uma falha da própria sonda é lida como falha do que se testava.

```svg alt="Semáforo de três luzes com cinco mercados: três responderam sim, um não, e um ficou na luz cinza, não consegui decidir, porque o cais fechou quatro dias. Embaixo, o que a sonda não prova: venda maior e outras épocas" legenda="Cada peixe é um mercado. A luz cinza conta à parte: ali a sonda falhou, e o mercado não disse nem sim nem não."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><rect x="16" y="14" width="76" height="204" rx="20" fill="#0b0f14" stroke="#a9b7c6" stroke-width="2"/><circle cx="54" cy="48" r="26" fill="#34d399"/><text x="108" y="40" font-size="16" text-anchor="start" fill="#34d399" font-weight="700">sim</text><text x="108" y="62" font-size="15" text-anchor="start" fill="#e6edf3">o preço anda depois das 4h</text><g class="move"><g transform="translate(250 35)"><path d="M0 0c8 -11 24 -11 32 0c-8 11 -24 11 -32 0zM32 0l11 -8v16z" fill="#34d399"/><circle cx="8" cy="-2" r="2" fill="#0f1419"/></g><animateTransform attributeName="transform" type="translate" dur="3s" begin="0.0s" values="0 0;4 0;0 0" repeatCount="indefinite"/></g><g class="move"><g transform="translate(298 35)"><path d="M0 0c8 -11 24 -11 32 0c-8 11 -24 11 -32 0zM32 0l11 -8v16z" fill="#34d399"/><circle cx="8" cy="-2" r="2" fill="#0f1419"/></g><animateTransform attributeName="transform" type="translate" dur="3s" begin="0.4s" values="0 0;4 0;0 0" repeatCount="indefinite"/></g><g class="move"><g transform="translate(346 35)"><path d="M0 0c8 -11 24 -11 32 0c-8 11 -24 11 -32 0zM32 0l11 -8v16z" fill="#34d399"/><circle cx="8" cy="-2" r="2" fill="#0f1419"/></g><animateTransform attributeName="transform" type="translate" dur="3s" begin="0.8s" values="0 0;4 0;0 0" repeatCount="indefinite"/></g><circle cx="54" cy="116" r="26" fill="#fb8b8b"/><text x="108" y="108" font-size="16" text-anchor="start" fill="#fb8b8b" font-weight="700">não</text><text x="108" y="130" font-size="15" text-anchor="start" fill="#e6edf3">o painel das 4h serve</text><g class="move"><g transform="translate(250 103)"><path d="M0 0c8 -11 24 -11 32 0c-8 11 -24 11 -32 0zM32 0l11 -8v16z" fill="#fb8b8b"/><circle cx="8" cy="-2" r="2" fill="#0f1419"/></g><animateTransform attributeName="transform" type="translate" dur="3s" begin="0.0s" values="0 0;4 0;0 0" repeatCount="indefinite"/></g><circle cx="54" cy="184" r="26" fill="#94a3b8"/><text x="108" y="176" font-size="16" text-anchor="start" fill="#94a3b8" font-weight="700">não consegui decidir</text><text x="108" y="198" font-size="15" text-anchor="start" fill="#e6edf3">chuva: cais fechado 4 dias</text><g class="move"><g transform="translate(346 170)"><path d="M0 0c8 -11 24 -11 32 0c-8 11 -24 11 -32 0zM32 0l11 -8v16z" fill="#94a3b8"/><circle cx="8" cy="-2" r="2" fill="#0f1419"/></g><animateTransform attributeName="transform" type="translate" dur="3s" begin="0.0s" values="0 0;4 0;0 0" repeatCount="indefinite"/></g><rect x="16" y="232" width="368" height="66" rx="9" fill="#1d1a0c" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><g transform="translate(28 249) scale(1.3)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10.585 10.587a2 2 0 0 0 2.829 2.828" /><path d="M16.681 16.673a8.717 8.717 0 0 1 -4.681 1.327c-3.6 0 -6.6 -2 -9 -6c1.272 -2.12 2.712 -3.678 4.32 -4.674m2.86 -1.146a9.055 9.055 0 0 1 1.82 -.18c3.6 0 6.6 2 9 6c-.666 1.11 -1.379 2.067 -2.138 2.87" /><path d="M3 3l18 18" /></g><text x="72" y="258" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">o que a sonda não prova:</text><text x="72" y="281" font-size="15" text-anchor="start" fill="#e6edf3">venda maior; outra época do ano</text></svg>
```

**O resultado.** Três mercados deram sim. Um deu não. O quinto, o de Lourival, ficou em "não consegui decidir": a chuva fechou o cais em quatro dos seis dias. Com só duas respostas na folha, ele entraria como "não", e a história de Lourival pareceria confirmada.

E apareceu algo que ninguém tinha perguntado. Nos três mercados do sim, **todas** as mudanças grandes aconteceram entre 4h e 9h. Dali nasceu a opção que não estava na mesa:

**D. A cada 15 minutos entre 4h e 9h, e mais duas vezes no dia.** São 20 execuções na janela, mais 2: 22 por dia, 110 reais, 3.300 por mês. Um quarto do preço da B, sem plantão no domingo.

### O que foi dito na sala
Hermínio não gostou: "eu prometi tempo real". Cícera não discutiu a palavra. "O senhor prometeu que o cliente não pagaria preço velho. Com a D, isso vale das quatro às nove, que é quando o preço anda. À tarde, o painel mostra a hora da última atualização. O que eu não consigo entregar em junho é a B: custaria 9.660 reais a mais por mês, e alguém trabalhando no domingo."

Ele perguntou quem mais sabia disso. Era a pergunta certa. Inara, a gerente, já tinha a resposta: ela o procurara na véspera, a sós, para que não ouvisse na frente dos outros que a promessa ia mudar de forma.

Lourival perguntou pelo mercado dele. "Não sabemos", disse Cícera. "Entra na D como os outros, e a gente mede de novo em julho." Foi a resposta que mais custou a dar.

### O que ficou por escrito
"Atualizamos o painel a cada 15 minutos entre 4h e 9h, e às 14h e às 18h. **Vem com a escolha:** depois das 9h, o preço pode ter até cinco horas de idade. **Neste momento:** o serviço cobra no mínimo 10 minutos por vez, lido em 6 de maio. **Voltam:** a B, se mais de uma decisão por tarde depender do preço em pelo menos dez mercados; a A, se o tempo mínimo cair abaixo de 2 minutos. **Não verificado:** o quinto mercado."

**Quem ganhou.** Quem compra cedo, e a equipe, que não ganhou um plantão. **Quem perdeu.** Policarpo, que tinha a opção B meio desenhada e queria construí-la. O restaurante que compra às 16h continua vendo o preço das 14h. E Hermínio, que voltou à assembleia para explicar a frase.

**O que ninguém previu.** Na primeira semana, o painel mudou enquanto a pessoa estava na fila. Ela escolheu por um preço e pagou outro. A regra nova saiu em um dia: vale o preço da hora em que se retira a senha. A troca entre preço fresco e preço combinado não estava em nenhuma coluna. Repare que era o mesmo tipo de falta da fila do teatro: a linha que não está na tabela.

**Em uma frase:** a sonda custou 20 horas, derrubou duas opções e inventou a que venceu.

# linhas
## A conta por dentro
A conta da aula multiplica cada nota pelo peso e soma. Tudo que é bom e tudo que é perigoso no método está ali. Esta parte prova quatro fatos sobre essa conta.

## Fato 1: opção dominada nunca ganha
::: lema Dominada não vence com peso nenhum
Se $a$ domina $b$ e todos os pesos são positivos, então $V(a) > V(b)$.
:::

::: demonstracao
A diferença é $V(a) - V(b) = \sum_i w_i (a_i - b_i)$. Pela dominância, nenhum termo é negativo. Pelo menos um critério tem $a_i > b_i$ e, como $w_i > 0$, esse termo é positivo. A soma é positiva.
:::

O valor prático é a ordem do trabalho. Procure dominadas **antes** de discutir pesos. Cada uma que sai encurta a reunião, sem ofender opinião alguma sobre o que importa mais. E cada uma que era defendida por alguém sério revela um critério esquecido.

## Fato 2: há opções boas que nenhum peso escolhe
O contrário do lema seria confortável: se uma opção não é dominada, algum conjunto de pesos a escolheria. É falso. Imagine três desenhos com notas de 0 a 10 em rapidez e em economia:

| desenho | rapidez | economia |
|---|---|---|
| veloz | 9 | 1 |
| econômico | 1 | 9 |
| equilibrado | 4 | 4 |

O equilibrado não é dominado por ninguém: vence o veloz em economia e o econômico em rapidez.

::: teorema A opção do meio que a soma não enxerga
Com quaisquer pesos $w_1, w_2 \ge 0$, não ambos nulos, o equilibrado nunca tem o maior total.
:::

::: demonstracao
Os totais são $9w_1 + w_2$, $w_1 + 9w_2$ e $4w_1 + 4w_2$. A média dos dois primeiros é
$$ \frac{(9w_1 + w_2) + (w_1 + 9w_2)}{2} = 5w_1 + 5w_2 > 4w_1 + 4w_2 $$
O maior de dois números é pelo menos a média deles. Logo, um dos extremos sempre supera o equilibrado.
:::

O fato é geral e bem conhecido em otimização. A soma ponderada só encontra opções na parte convexa da fronteira; as que ficam em uma reentrância permanecem invisíveis, e testar mais pesos não resolve [@weck2010, slide 7]. Em linguagem de reunião: **a soma tem uma queda por extremos**.

```svg alt="Plano com rapidez na horizontal e economia na vertical. Os pontos veloz, em 9 e 1, e econômico, em 1 e 9, são ligados por uma reta tracejada. O ponto equilibrado, em 4 e 4, fica abaixo da reta" legenda="Uma soma com pesos escolhe empurrando uma reta para cima e para a direita. O último ponto tocado vence. O equilibrado fica atrás da linha tracejada e nunca é o último."
<svg viewBox="0 0 400 304" font-family="system-ui"><rect width="400" height="304" fill="#0f1419"/><path d="M50 28V262H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M50 42L360 262" stroke="#facc15" stroke-width="2.5" stroke-dasharray="7 5"/><circle cx="81" cy="64" r="9" fill="#34d399"/><rect x="321" y="232" width="16" height="16" fill="#6aaeff"/><path d="M174 163l11 19h-22z" fill="#fb8b8b"/><path d="M186 164L199 158" stroke="#fb8b8b" stroke-width="2"/><text x="97" y="68" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">econômico</text><text x="327" y="222" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">veloz</text><text x="174" y="202" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">equilibrado</text><text x="235" y="134" font-size="15" text-anchor="start" fill="#facc15">o equilibrado não</text><text x="235" y="154" font-size="15" text-anchor="start" fill="#facc15">chega até a linha</text><text x="380" y="286" font-size="15" text-anchor="end" fill="#a9b7c6">rapidez →</text><text x="12" y="20" font-size="15" text-anchor="start" fill="#a9b7c6">economia ↑</text></svg>
```

Isso importa porque o equilibrado costuma ser o que as pessoas querem. Quem acha inaceitável uma nota 1 em qualquer critério não está sendo incoerente. Está dizendo que a taxa de câmbio não é constante: sair de 1 para 2 vale muito mais do que sair de 8 para 9. Há três remédios. Transformar "no mínimo 3 em tudo" em filtro. Converter as notas em utilidade antes de somar, com uma curva que dê mais valor aos primeiros pontos. Ou usar um método que compare o pior critério de cada opção. O CBAM faz o segundo: pede às pessoas uma curva de utilidade para cada resposta, que pode ser reta, encurvada ou em degrau [@kazman2002, p. 24-25].

## Fato 3: um concorrente ruim pode trocar o vencedor
As notas de 1 a 5 da aula foram dadas por pessoas. Muitas planilhas as calculam: a pior opção recebe 0, a melhor recebe 1, e o resto fica no meio, em proporção. Parece mais objetivo. Veja o que acontece quando chega uma terceira proposta, cara, que ninguém pensa em contratar.

A custa 100 mil reais por ano e leva 9 meses. B custa 200 mil e leva 6. O custo pesa 0,6, e o prazo, 0,4. Chega C, que custa 600 mil e leva 8 meses.

| Proposta | Custo, só A e B | Prazo, só A e B | Total | Custo, com C | Prazo, com C | Total com C |
|---|---|---|---|---|---|---|
| A | 1 | 0 | 0,6 | 1 | 0 | 0,6 |
| B | 0 | 1 | 0,4 | 0,8 | 1 | 0,88 |
| C |  |  |  | 0 | 0,33 | 0,13 |

A nota que muda é a de custo de B. Com duas propostas, B é a pior e recebe 0. Com C, a faixa vai de 100 a 600, e B recebe $(600 - 200) / 500 = 0{,}8$. O total vira $0{,}6 \times 0{,}8 + 0{,}4 \times 1 = 0{,}88$.

Com duas propostas, A vence por 0,6 a 0,4. Entra C, que custa seis vezes o preço de A, e B passa à frente, por 0,88 a 0,6. A e B não mudaram em nada. C não ganha de ninguém.

A explicação está na taxa de câmbio. Sem C, o peso 0,6 do custo cobria uma faixa de 100 mil. Com C, os mesmos 0,6 passaram a cobrir 500 mil. Cada mil reais perdeu quatro quintos do valor, e ninguém decidiu isso. É o erro da faixa, que vimos em "Preveja", cometido por uma fórmula em vez de uma pessoa.

A literatura chama o fenômeno de reversão de ordem, e ele motivou uma das disputas mais longas da área. James Dyer argumentou, em 1990, que as ordens produzidas pelo processo hierárquico analítico, o AHP, eram arbitrárias, e atribuiu a falha à ideia de que os pesos do alto da hierarquia podem ser definidos sem olhar os níveis de baixo [@dyer1990]. O AHP, criado por Thomas Saaty, tira pesos de comparações aos pares e é um dos métodos mais usados no mundo.

::: debate Trocar de ordem é sempre defeito?
David Zalkind separa dois casos [@zalkind2008, p. 2-5]. No primeiro, a opção nova **traz informação**. Ele recupera uma história de Luce e Raiffa: em um restaurante desconhecido, um cliente pede salmão, por precaução. O garçom volta e avisa que também há escargot e rã. O cliente detesta os dois e, mesmo assim, troca o salmão pelo filé. Faz sentido: um restaurante que serve escargot provavelmente sabe preparar um filé. No segundo caso, a troca é um **artefato da conta**, e aí é defeito.

A conta acima mostra o segundo caso. Uma proposta cara de verdade poderia produzir o primeiro, se revelasse, por exemplo, que A deixou de orçar a manutenção.
:::

A defesa é fixar a escala antes de abrir as propostas: "100 mil vale 5, 600 mil vale 1". Assim, um concorrente a mais não move a régua.

## Fato 4: pesos iguais são melhores do que parecem, até a final
Em 1979, Robyn Dawes reuniu estudos em que uma soma com pesos **iguais** previa resultados melhor do que especialistas julgando caso a caso. Em um deles, sobre o desempenho de estudantes de pós-graduação avaliado depois por docentes, a soma simples de três indicadores teve correlação 0,48 com o resultado. A avaliação da comissão de admissão teve 0,19 [@dawes1979, p. 572]. A comparação com a comissão usou só 23 dos 111 estudantes, o que pede cautela.

A tese dele não é que especialistas não servem. As pessoas são boas em escolher *o que* olhar e em codificar isso. São ruins em juntar várias informações de cabeça [@dawes1979, p. 573]. Uma boa divisão de trabalho deixa para as pessoas os critérios e as notas, e para a conta, a soma.

É tentador concluir que discutir pesos em arquitetura é perda de tempo. Dois motivos impedem. O primeiro é que Dawes tinha um resultado para conferir, a avaliação posterior. Em arquitetura quase nunca se sabe o que teria acontecido com a opção recusada. O segundo está em uma ressalva do próprio artigo: a insensibilidade aos pesos parece valer enquanto as medidas não tiverem correlação negativa entre si [@dawes1979, p. 577].

E é exatamente esse o caso das finalistas de uma decisão. Escreva todas as opções com duas notas de 1 a 5 e soma até 7, para imitar um orçamento limitado. Depois risque as dominadas.

| Grupo | Quantas | Quais | Correlação entre as notas |
|---|---|---|---|
| todas | 19 | de (1, 1) até (5, 2) | -0,38 |
| finalistas | 4 | (2, 5), (3, 4), (4, 3) e (5, 2) | -1,00 |

Confira as finalistas à mão: em todas, a soma é 7. Quem sobe um ponto em uma nota desce um ponto na outra.

Entre todas as opções, a correlação já é negativa, por causa do limite. Entre as que sobram depois do descarte, é a pior possível: cada ponto ganho em um critério custa um ponto no outro. **Quanto melhor o trabalho de eliminar opções ruins, mais os pesos passam a decidir sozinhos.** Esta conclusão é da aula, e não de Dawes. Ela junta a ressalva dele com a definição de dominância.

Fica uma regra de uso. Com muitas opções, no começo, pesos iguais já separam as candidatas sérias, e discutir decimais é desperdício. Com duas ou três finalistas, o peso é a decisão, e deve ser tomado por quem responde por ela.

# quebre
A parte curta mostrou uma escala invertida. Aquele erro está na planilha, e uma revisão atenta o encontra. Os desta parte não aparecem na planilha.

## Pesos anunciados e não usados: o avião-tanque
Em 2008, a Força Aérea dos Estados Unidos escolheu a proposta da Northrop Grumman para seus novos aviões de reabastecimento. A Boeing contestou. O órgão de controle do Congresso, o GAO, examinou o registro da decisão e deu razão à Boeing em alguns pontos, embora tenha negado muitos outros [@gao2008].

O primeiro ponto aceito interessa a esta aula. O edital dizia que certos requisitos eram mais importantes do que outros, em ordem decrescente. O relatório de avaliação repetia essa ordem na abertura. Depois, ao comparar as propostas, listava as vantagens de cada empresa sem dizer a que nível de importância pertenciam. As vantagens da Boeing estavam, em sua maioria, nos requisitos mais importantes; as da concorrente, nos menos importantes. O GAO escreveu que não encontrou, nos documentos da época, nada que mostrasse consideração relevante desses pesos. Recomendou reabrir a disputa [@gao2008].

Note o que a decisão **não** diz. Ela não afirma que o avião escolhido era pior. Afirma que o caminho entre critérios e escolha não estava no papel. Uma decisão talvez acertada caiu porque ninguém conseguiu reconstituí-la.

::: exemplo O mesmo defeito em um comitê de arquitetura
A apresentação abre com "nossos princípios: segurança, depois custo, depois prazo". Seguem oito páginas de vantagens da opção preferida, quase todas de prazo. Ninguém mentiu. Quem ouve sai com a impressão de que os princípios foram aplicados. O teste é pedir, ao lado de cada vantagem, o nome do critério e o peso dele.
:::

## A opção que ninguém perguntou se existia: a migração do TSB
Em abril de 2018, o banco britânico TSB passou seus clientes, cerca de cinco milhões, para uma plataforma nova, quase tudo em um só fim de semana. Muitos ficaram sem conseguir usar a conta direito. O conselho do banco encomendou uma investigação ao escritório de advocacia Slaughter and May. O relatório, de outubro de 2019, tem um capítulo inteiro sobre a escolha entre migrar de uma vez e migrar em fases [@slaughter2019, p. 60-68].

O capítulo começa por uma tabela de trocas. Migrar de uma vez evita manter duas plataformas, sai mais barato e termina antes. Em troca, o volume total chega no primeiro dia, e um defeito que escapou dos testes atinge todo mundo. Migrar em fases inverte cada item [@slaughter2019, p. 62]. Havia também quatro jeitos de dividir: por produto, por funcionalidade, por grupo de clientes e entre clientes novos e antigos [@slaughter2019, p. 61]. **As opções não eram duas. Eram combinações de quatro.**

O que se fez com essas trocas é a parte instrutiva.

- A migração de uma vez já era a suposição do grupo controlador antes da compra do banco [@slaughter2019, p. 61].
- Em outubro de 2015, um membro independente do conselho perguntou se aquilo já estava decidido. A ata registra que seria preciso trazer as trocas de risco para a discussão. O relatório não encontrou essa discussão [@slaughter2019, p. 62-63].
- Um documento de dezembro de 2015 analisou a divisão por produto. Ao que parece, não chegou ao conselho [@slaughter2019, p. 63].
- Entrevistados disseram que o antigo dono da plataforma, o Lloyds, não aceitaria uma migração em fases. O TSB acabou reconhecendo que nunca houve conversa formal com o Lloyds sobre isso. O Lloyds declarou que teria apoiado [@slaughter2019, p. 66].

O último item vale por um curso. A opção em fases foi eliminada por um filtro que ninguém testou. "O fornecedor não deixa", "a segurança não aprova" e "o regulador não aceita" são filtros de verdade quando há uma resposta por escrito. Sem ela, são palpites com poder de veto.

Três cuidados com o caso. O relatório não diz que migrar de uma vez era o caminho errado: poderia ter funcionado com os cuidados certos [@slaughter2019, p. 5]. Também não é possível saber que condições o Lloyds teria imposto [@slaughter2019, p. 66]. E o banco contestou a importância dada ao tema [@slaughter2019, p. 67]. O que fica sem defesa é a falta de comparação. A aula [aula:adr] volta ao mesmo caso pelo lado do registro, e a [aula:bigbang] trata da migração em si.

## O peso escondido na estrutura
O achado de Weber sobre critérios detalhados veio de laboratório. Marttunen, Belton e Lienert procuraram o efeito em 61 casos reais de meio ambiente e energia. Em 71% dos 103 conjuntos de pesos analisados, os critérios do ramo **menos** detalhado tinham peso médio maior do que os do ramo mais detalhado [@marttunen2018, p. 22].

Parece contradizer o laboratório, e a diferença ensina. Nesses casos, o peso costuma ser dado primeiro ao ramo e depois repartido. Um ramo com oito itens divide sua fatia por oito. Quando o peso é dado item a item, o ramo detalhado soma mais. **Nos dois procedimentos, o formato da lista está decidindo, e em direções opostas.** Não há estrutura neutra.

```svg alt="Duas barras. Na primeira, dois critérios com pesos iguais, custo com 50 por cento e risco com 50 por cento. Na segunda, risco foi dividido em três linhas de 25 por cento cada, e custo caiu para 25 por cento" legenda="A mesma equipe, com pesos iguais para cada linha. Ao dividir risco em três linhas, risco passou de 50% para 75% do total, sem que ninguém mudasse de opinião."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="16" y="30" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Antes: duas linhas</text><rect x="16" y="42" width="184" height="48" fill="#6aaeff"/><rect x="200" y="42" width="184" height="48" fill="#fb8b8b"/><text x="108" y="72" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">custo 50%</text><text x="292" y="72" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">risco 50%</text><text x="16" y="136" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">Depois: risco em três linhas</text><rect x="16" y="148" width="90" height="48" fill="#6aaeff"/><rect x="108" y="148" width="90" height="48" fill="#fb8b8b"/><text x="153" y="178" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">25%</text><rect x="200" y="148" width="90" height="48" fill="#fb8b8b"/><text x="245" y="178" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">25%</text><rect x="292" y="148" width="90" height="48" fill="#fb8b8b"/><text x="337" y="178" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">25%</text><text x="61" y="178" font-size="16" text-anchor="middle" fill="#0f1419" font-weight="700">25%</text><text x="61" y="216" font-size="15" text-anchor="middle" fill="#6aaeff">custo</text><text x="153" y="216" font-size="15" text-anchor="middle" fill="#fb8b8b">invasão</text><text x="245" y="216" font-size="15" text-anchor="middle" fill="#fb8b8b">queda</text><text x="337" y="216" font-size="15" text-anchor="middle" fill="#fb8b8b">perda</text><text x="246" y="240" font-size="16" text-anchor="middle" fill="#facc15" font-weight="700">risco agora soma 75%</text></svg>
```

O teste leva um minuto. Some os pesos por assunto e leia em voz alta: "segurança tem 40%, quem compra tem 5%. É isso que queremos dizer?". Os autores lembram um limite que vale para todo este campo: quando dois métodos de ponderação divergem, não há como saber qual reflete a opinião verdadeira das pessoas [@marttunen2018, p. 10].

## O que as avaliações reais mais encontram é ausência
Len Bass e colegas do Software Engineering Institute analisaram os relatórios finais de 18 avaliações feitas com o ATAM entre 2000 e 2005. Delas saíram 99 temas de risco. Os riscos de **omissão**, decisões que ninguém tomou e investigações que ninguém fez, eram o dobro dos que vinham de uma escolha feita [@bass2006, p. 1-2]. O grupo procurou também relação entre declarar desempenho como objetivo e ter riscos de desempenho. A correlação foi de 0,19 [@bass2006, p. 17]. O relatório lê isso como ausência de relação; com 18 casos, é mais prudente dizer que não dá para saber.

Os sistemas não são amostra do setor. Doze eram do Departamento de Defesa dos Estados Unidos, e só passa por esse tipo de avaliação quem é grande ou complexo o bastante para pagar por ela [@bass2006, p. 1 e 13]. Com essa ressalva, o achado combina com o caso da fila: **o perigo maior de uma tabela é a linha que não está nela**. Depois de preencher tudo, reserve dez minutos para uma pergunta só: que situação ruim não aparece em critério nenhum?

## A ordem da pauta escolhe o vencedor
Sem tabela, muitos comitês comparam aos pares: "A ou B? Agora o vencedor contra C." Parece justo. Suponha três pessoas e três opções:

| pessoa | primeira | segunda | terceira |
|---|---|---|---|
| Yara, de operação | A | B | C |
| Davi, de produto | B | C | A |
| Lin, de segurança | C | A | B |

Por maioria, A vence B, com os votos de Yara e Lin. B vence C, com Yara e Davi. E C vence A, com Davi e Lin. O grupo prefere A a B, B a C e C a A. Cada pessoa é coerente, e a maioria anda em círculo. O fato é conhecido desde o marquês de Condorcet, no século XVIII, e leva o nome dele [@pacuit2019].

Agora veja o poder de quem monta a pauta. Se a reunião começar por A contra B, A passa e perde para C: vence C. Se começar por B contra C, vence A. Se começar por C contra A, vence B. **As mesmas três pessoas, os mesmos votos, três resultados.** Quem coordena pode nem perceber que decidiu.

A tabela com critérios não elimina todo problema de agregação, mas tira este: compara todas as opções de uma vez e pede intensidade, além de ordem. Se o seu comitê vota aos pares, registre a ordem das votações ao lado do resultado e pergunte o que aconteceria na ordem inversa.

## A tabela feita depois da escolha
A dissertação de Ivanildo Calado Júnior, na UFPE, acompanhou a escolha de uma ferramenta de análise de dados em uma operadora de planos de saúde. A empresa já havia comprado uma ferramenta sem processo criterioso e sofria com a implantação. Aplicado o método, com seis critérios e pesos pela técnica SMARTS, outra ferramenta venceu. No fim do trabalho, a operadora usava a nova e ainda tentava terminar de implantar a antiga [@calado2010, p. 52].

O caso é contado como sucesso do método, e em parte é. Ele mostra também o que a tabela não faz: não desfaz um contrato assinado. É um caso só, com um decisor, e a variação testada nos pesos foi de cinco pontos em cada nota [@calado2010, p. 53]. Uma escolha que resiste a uma sacudida tão leve ainda não foi testada.

Italo Belo, na mesma universidade, fez uma simulação maior, com fornecedores e softwares. Um resultado dele merece moldura: dois fornecedores empataram no topo e, ao mexer três pontos nos pesos de três critérios, ora um, ora outro passava à frente [@belo2008, p. 60-61]. A conclusão correta de um empate assim é que **a tabela terminou o trabalho dela**. O desempate pede informação nova.

E há a validação circular. No caso da NASA, o relatório comemora que a primeira ordem confirmou a intuição do grupo sobre as melhores estratégias [@kazman2002, p. 15]. As notas, os votos e a intuição vieram das mesmas pessoas. Concordância entre elas mostra coerência, e não acerto. A rodada seguinte, com riscos, derrubou justamente a favorita.

Três sinais de uma tabela decorativa:

- a opção vencedora já tinha nome, orçamento ou fornecedor antes dos critérios;
- as recusadas são tão fracas que nenhuma pessoa da sala as defenderia;
- os pesos foram ajustados depois do primeiro total, e o ajuste não foi registrado.

## O critério que já nasceu com vencedor
Os três sinais acima aparecem depois da conta. Há um defeito que entra antes, pela lista de critérios, e que passa em qualquer revisão de aritmética. A história é composta e fictícia, com números inventados.

Uma rede de seis pousadas escolhe um sistema de reservas. As notas vão de 1 a 5, e o maior total vence.

| Critério | Peso | Baliza | Correnteza | Dunas |
|---|---|---|---|---|
| Prazo até abrir as vendas | 3 | 3 | 4 | 2 |
| Custo em cinco anos | 4 | 2 | 4 | 5 |
| Conversa com a portaria e a limpeza | 3 | 3 | 4 | 2 |
| Experiência da equipe com o fornecedor | 4 | 5 | 1 | 2 |
| **Total** | | **46** | **44** | **40** |

Tire uma linha de cada vez e refaça a soma. Sem prazo, sem custo ou sem conversa, a Baliza continua na frente. Sem a última linha, ela cai de primeira para **última**: 26, contra 40 e 32. O resultado inteiro mora em um critério só.

Isso não prova que o critério seja ruim. Prova que a reunião deveria ser sobre ele.

### Quem é "a equipe"?
Evandro cuida da recepção de uma das pousadas e foi chamado para dar notas. Ele pergunta: "a equipe são nove pessoas. Quantas já usaram a Baliza?". Uma. Lídia, que coordena os sistemas e escreveu a lista, trabalhou cinco anos com ela no emprego anterior.

A sala fica quieta, e cada um está cuidando de algo que vale a pena cuidar. **Lídia** será chamada às onze da noite quando a reserva falhar, e quer um sistema que saiba consertar. **Evandro** passou o último verão pedindo desculpas a hóspedes por quartos vendidos duas vezes. **Guiomar**, que conduz a reunião, prometeu a escolha para sexta-feira. Ninguém escondeu nada. Lídia escreveu "da equipe" porque, para ela, conhecer o sistema é o que protege a equipe.

O engano é antigo e tem estudo. Eric Uhlmann e Geoffrey Cohen mostraram que as pessoas mudam o critério de mérito para combinar com a candidatura que preferem, e que quem se dizia mais objetivo favorecia mais [@uhlmann2005, p. 476]. Declarar os critérios antes de conhecer as candidaturas fez a diferença sumir, em um experimento com 117 visitantes de uma praia e de uma feira [@uhlmann2005, p. 478]. São vagas de emprego, com casos inventados, e [aula:competencias] conta o resto. A ligação com sistemas é desta aula.

Repare no limite do remédio. Lídia **escreveu** os critérios antes das notas, como manda o conselho. Não adiantou, porque ela já conhecia uma das opções. "Antes" quer dizer antes de saber quem ganha com a linha.

### O critério tem um motivo: ponha o motivo na tabela
Guiomar vê três caminhos.

**Apagar a linha.** A Correnteza vence hoje. Só que Lídia tem razão em algo: sistema desconhecido custa semanas de tropeço, e essa perda sumiria da folha.

**Deixar como está e registrar a ressalva.** Sexta-feira está salva. Evandro sai achando que foi chamado para enfeitar.

**Trocar a linha pelo efeito que ela representava.** Em vez de "experiência", a pergunta vira: "em quantas semanas a recepção opera sem ajuda?". Dá para testar, com três pessoas de duas pousadas. O teste leva duas semanas, e a promessa de sexta cai.

Ela escolhe a terceira. Baliza: 2 semanas. Correnteza e Dunas: 6 cada. Viram notas 5, 3 e 3, com o mesmo peso 4. Os totais passam a 46, **52** e 44. A experiência continua valendo e deixa de decidir sozinha.

Há um segundo combinado, dito com Lídia presente e aceito por ela: quem já trabalhou com uma das opções escreve isso na folha e não dá nota na linha em que essa história pesa. Nas outras, a opinião dela é a melhor da sala. O custo recai sobre ela. Terá de aprender um sistema novo aos olhos de quem a via como especialista, e por alguns meses vai saber menos do que sabia. Guiomar põe no plano o treino de Lídia **antes** do treino da recepção, e diz por quê.

::: limite Vencedor único não é prova de má-fé
Em compras públicas, Mihály Fazekas e Gábor Kocsis usaram sinais parecidos, como a licitação com uma proposta só em mercado competitivo, para estimar risco de corrupção em 2,8 milhões de contratos de 28 países europeus [@fazekas2017]. Lemos o resumo. São indicadores de **risco**, que ganham sentido em grande número. Um caso isolado pede uma pergunta, e não uma acusação. Se houver presente, parente ou comissão no meio, o assunto muda de aula: [aula:conflitointeresse].
:::

::: exercicio Desmonte a linha sem desmontar a pessoa
Uma escola compara três plataformas de aula. O colega que escreveu a lista pôs, com peso 5, o critério "compatível com o material que já temos". Só a plataforma que ele usa há anos abre aqueles arquivos. Escreva o que você diria na reunião, em até cinco frases, e a linha nova da tabela.
:::
::: solucao
Uma versão: "Esse critério decide a escolha sozinho: sem ele, o primeiro lugar muda. Acho que ele protege uma coisa real, o trabalho de refazer aula. Quantos arquivos usamos neste ano, e quantas horas leva converter um? Com isso a gente põe as horas na tabela, para as três. Você conhece melhor do que eu esses arquivos: me ajuda a sortear vinte?". Linha nova: "horas para ter o material deste ano pronto, medidas em 20 arquivos sorteados".

**Correção, de 0 a 5.** Mostra que o critério decide sozinho, com a conta ou o teste de tirar a linha (1). Nomeia o motivo legítimo (1). Troca o critério por um efeito que se mede nas três opções (2). Não insinua intenção (1). Quem só pede para apagar a linha fica com 2.
:::

**Um degrau acima.** Uma principal tira cada critério, um por vez, antes de levar a tabela a alguém. A diretora da rede precisa olhar um pouco mais para trás. Na primeira reunião, ela disse: "a Lídia já conhece a Baliza, então vai ser rápido". Foi elogio. Foi também a primeira nota da tabela, e saiu da boca de quem assina a compra.

## Método dá entendimento, não dá acordo
Dan Tofan e colegas fizeram um experimento com 113 estudantes de três universidades, na Holanda, na Áustria e na África do Sul. Trios receberam papéis com prioridades opostas e precisavam escolher entre quatro caminhos para um sistema. Metade usou um processo com critérios, prioridades e notas individuais, seguido de conversa sobre as diferenças. A outra metade conversou como quis [@tofan2016, p. 38-39].

Todos os grupos, dos dois lados, chegaram a um acordo [@tofan2016, p. 41]. O processo não mudou isso. Mudou o quanto cada pessoa **sabia o que importava para as outras**: a soma dos erros ao adivinhar as prioridades alheias caiu de 130 para 95, na mediana [@tofan2016, p. 43]. O processo também custou mais esforço, e quem conversou livremente saiu mais satisfeito [@tofan2016, p. 43].

A lição incomoda quem mede reunião por clima. Um grupo sem método concorda, sai contente e não percebe que concordou por razões incompatíveis. A divergência aparece no primeiro incidente. O procedimento de Tofan usa a diferença entre as notas como pauta: se duas pessoas divergem mais de dois pontos, conversam sobre aquela nota [@tofan2016, p. 35]. É por isso que o voto em separado, antes da conversa, vale mais do que o consenso imediato que a equipe da NASA preferiu.

## Trocas que não se fazem em planilha
Wendy Espeland e Mitchell Stevens estudaram o que acontece quando coisas diferentes passam a ser comparadas por uma medida comum. Tratam essa conversão como um modo de exercer poder, e o ato de declarar algo incomparável como uma posição com interesses próprios [@espeland1998]. Quem escolhe a moeda escolhe o que fica fácil de sacrificar.

Philip Tetlock e colegas mostraram, em experimentos, que pessoas reagem com indignação moral quando um valor que consideram sagrado recebe preço [@tetlock2000]. É tentador ler isso como irracionalidade. Em um projeto, porém, a indignação pode ser o único aviso de que uma troca foi feita **em nome de outra pessoa**.

Olhe de novo o teatro. Suponha que o serviço contratado não funcione com leitor de tela. Alguém propõe o critério "acessibilidade", peso 1, nota 2. A conta fecha. Só que quem perde não é a mesma pessoa que ganha: o teatro poupa meses, e quem não enxerga deixa de comprar sozinho. Somar os dois como se fossem o ganho e a perda de alguém só apaga a distribuição. Duas perguntas consertam isso:

1. Quem paga o ponto fraco da vencedora? Se não for quem decide, essa pessoa foi ouvida?
2. O critério é uma preferência ou um direito? Direito vai para o filtro.

## Quando a sonda barata engana
A ideia tem apoio, e o apoio tem limites. Jakob Bardram, Henrik Christensen e Klaus Hansen chamaram de protótipo de arquitetura o programa executável feito para aprender como um desenho equilibra as preocupações de cada parte, e o ilustraram com três casos de construção de sistemas [@bardram2004]. Lemos o resumo: são casos dos próprios autores, sem comparação com quem não fez protótipo.

Sondar mais de uma opção ao mesmo tempo ajuda? Steven Dow e colegas testaram. Trinta e três pessoas criaram anúncios. Todas fizeram o mesmo número de rascunhos, com a mesma quantidade de crítica. Umas recebiam a crítica de um rascunho por vez; outras, de três juntos. Os anúncios do segundo grupo renderam mais cliques e notas melhores, e os rascunhos foram mais diferentes entre si [@dow2009, p. 3 a 6]. No primeiro grupo, 8 de 17 pessoas falaram da crítica como algo negativo; no segundo, nenhuma [@dow2009, p. 6]. Quem mostra uma opção só ouve a crítica como ataque.

Mas o mesmo relatório traz um segundo experimento, com 35 pessoas e uma embalagem para proteger um ovo da queda. Ali não houve diferença: 5,4 contra 5,5 pés de altura [@dow2009, p. 7]. São tarefas de uma ou duas horas, longe de um sistema. Leve a hipótese, e não a certeza.

Quatro enganos aparecem na prática:

- **A sonda que testa cinco coisas** e devolve "erro". Ninguém sabe qual das cinco falhou. Uma pergunta por sonda.
- **"A estrada abre" lido como "a chave serve".** Chegar ao sistema do vizinho não prova que ele aceita o pedido. Por isso a folha diz o que ela não prova.
- **A sonda que vira produto.** O rascunho funciona, alguém o põe no ar, e a escolha foi feita sem ninguém escolher. Marque a data em que ele será apagado.
- **A sonda para não decidir.** Se nenhuma das três respostas mudaria a escolha, ela é um adiamento com planilha. A ordem das provas dentro de um plano está em [aula:partesplano].

E não sonde o sistema de outra equipe sem combinar. O custo que parece zero para você pode ser a noite de alguém.

## A troca que envelhece
Uma escolha certa pode deixar de ser. Ruoyu Su, Xiaozhou Li e Davide Taibi reuniram casos públicos de empresas que dividiram um sistema em microsserviços e depois juntaram tudo de volta. Encontraram quatro. Os motivos relatados foram custo, complexidade, desempenho, escala e organização [@su2023, p. 2-3].

O número pequeno pede prudência. A busca dependeu de relatos em blogs, e quem volta atrás pode não contar. Também não se deve concluir que a primeira decisão estava errada, porque o volume e o time mudaram no caminho. O que o levantamento mostra é que as notas têm data. A [aula:adrvivo] trata do gatilho que manda rever, e a [aula:reversivel], de quanto cuidado cada decisão merece.

## O que a medicina mediu e nós ainda não
Outra área fez a mesma pergunta com muito mais dados: mostrar opções, ganhos e perdas lado a lado melhora a escolha? Na saúde, isso se chama ferramenta de apoio à decisão. Em geral é um folheto ou uma página que deixa a decisão explícita, mostra benefícios e danos de cada caminho e ajuda a pessoa a pensar no que valoriza.

Dawn Stacey e colegas atualizaram em 2024 a revisão Cochrane sobre o assunto, com 209 ensaios sorteados e 107.698 participantes [@stacey2024]. Três resultados interessam aqui:

| resultado | efeito comparado ao cuidado usual | certeza |
|---|---|---|
| conhecimento sobre as opções | 11,9 pontos a mais em 100 (de 10,6 a 13,2) | alta |
| escolha coerente com os próprios valores | 1,75 vez mais frequente (de 1,44 a 2,13) | moderada |
| indecisão sobre os próprios valores | 7,9 pontos a menos em 100 (de 6,0 a 9,7) | alta |

É a melhor evidência que encontramos a favor de pôr a troca no papel. Repare no que foi medido. A pergunta não era se a pessoa escolheu "o certo", e sim se escolheu **de acordo com o que valoriza, sabendo o que estava em jogo**. É uma definição de boa decisão que não depende do resultado, e serve à arquitetura.

A transposição tem limites sérios. Na saúde, quem escolhe é quem vive com a consequência. Em um sistema, quase nunca. Lá as opções foram estudadas em ensaios. Aqui, as notas são estimativas. A leitura cautelosa é esta: tornar a troca explícita ajuda pessoas informadas a serem coerentes. Nada garante que o ganho atravesse para uma decisão de grupo, feita em nome de outros.

::: limite O que a evidência não mostra
Não encontramos, nesta busca, um estudo que acompanhe times de software com e sem matriz de decisão e meça, anos depois, qual grupo decidiu melhor. O que há é mudança de raciocínio em sessões curtas [@borowa2025], entendimento mútuo em trios de estudantes [@tofan2016] e simulações. Em uma delas, Daniel Frey e colegas modelaram a escolha de conceitos em engenharia e viram que somar notas com pesos e comparar só com "melhor, igual, pior" dão resultados muito parecidos quando a incerteza é a mesma [@frey2008, p. 24]. O modelo é de computador, e os próprios autores pedem mais validação [@frey2008, p. 25].

A recomendação honesta é usar a tabela para pensar e explicar. Prometer que ela melhora o resultado vai além do que se sabe.
:::

# agora
## Um roteiro para a próxima decisão
Cada passo traz o motivo, para que você saiba o que perde ao pular.

1. **Escreva a pergunta e quem vive com a resposta.** Liste as pessoas que pagam o ponto fraco de cada opção. As que não estão na sala precisam ser ouvidas antes dos pesos.
2. **Separe os filtros.** Lei, contrato, segurança de pessoas, acessibilidade. O que não se compensa não entra na soma [@smith2006, p. 27].
3. **Junte opções de verdade.** Inclua "não fazer nada agora" e tente uma híbrida. Em um caso de projeto de giroscópio analisado por Frey e colegas, o desenho escolhido não estava entre os quinze iniciais: nasceu de consertar o ponto fraco de um deles entre duas rodadas de comparação [@frey2008, p. 5].
4. **Defina de três a seis critérios, cada um com sua faixa.** "Custo em cinco anos, de 100 a 600 mil", e não "custo".
5. **Peça os pesos em separado e por balanço.** "Quanto vale ir de 600 para 100, se ir de nove para seis meses vale 100?" Some por assunto antes de aceitar.
6. **Dê notas em separado, com a evidência ao lado.** Em um estudo com nove profissionais de microsserviços, quando se pedia a medida de um atributo, a pessoa frequentemente respondia com uma técnica para melhorá-lo, e era preciso perguntar de novo [@vale2022, p. 6]. "Usamos cache" não é uma nota. "95% das telas em 2 segundos, medido em maio" é.
7. **Converse só sobre as diferenças grandes.** Dois pontos ou mais entre duas pessoas já é pauta [@tofan2016, p. 35].
8. **Elimine as dominadas e calcule as viradas.** Uma dominada defendida por alguém sério manda de volta ao passo 4.
9. **Escreva a frase do preço.** "Escolhemos X. Perdemos Y. Quem sente é Z. Mudaríamos se W."
10. **Registre.** A próxima aula, [aula:adr], é sobre esse documento.

Quando **não** usar: se a decisão se desfaz em um dia, decida e observe. Se um filtro só deixou uma opção de pé, não há o que ponderar. Se a escolha já foi feita, escreva isso, porque uma tabela posterior engana quem vier depois.

## A folha preenchida do teatro
| campo | conteúdo |
|---|---|
| pergunta | como garantir que uma cadeira seja vendida uma vez só, com estreia em quatro meses |
| filtros | meia-entrada, compra com leitor de tela, nota fiscal |
| critérios e faixas | vendas repetidas por temporada, de 0 a 4; semanas até abrir, de 2 a 14; custo em três anos |
| pesos, em separado | direção 5, 3, 2; bilheteria 5, 2, 3; os dois pontos de vista ficam anotados |
| dominada | fila, nos três critérios; falta medir o pico; a sala tem 300 lugares |
| escolha | reserva no próprio banco |
| preço | cerca de dez semanas a mais do que o serviço contratado; quem sente é a bilheteria, que segue vendendo só no balcão |
| virada | prazo com peso acima de 6,5, ou serviço com custo bem menor |

Os números são inventados. O formato é seu para copiar.

## A folha da escolha, preenchida e em branco
A folha do teatro, acima, mostra critérios e pesos. Esta completa a outra: cabe em uma página, serve à conversa com quem paga, e cada opção ocupa o mesmo espaço.

| campo | opção escolhida: D, janela da manhã | opção recusada: B, sempre ligado |
|---|---|---|
| melhora | preço com até 15 minutos, das 4h às 9h | preço com segundos, o dia todo |
| piora | à tarde, até cinco horas de atraso | R\$ 12.960 por mês e plantão no domingo |
| quem sente | restaurante que compra à tarde | caixa da rede; duas pessoas da equipe |
| vem com a escolha | o atraso da tarde | o plantão |
| só de hoje, lido em 6 de maio | mínimo de 10 minutos por execução | ninguém da equipe conhece a ferramenta |
| porta | aberta | encostada: dez mercados com decisão à tarde |
| quem conferiu o texto | Inara | Policarpo, que a preferia |

Para copiar:

| campo | opção escolhida | opção recusada 1 | opção recusada 2 |
|---|---|---|---|
| melhora (com unidade) | | | |
| piora (com unidade) | | | |
| quem sente | | | |
| vem com a escolha | | | |
| só de hoje, lido em __/__ | | | |
| porta: aberta, encostada (que fato?) ou fechada (por quê?) | | | |
| quem conferiu o texto | | | |

E a folha da sonda, que vai junto quando houver dúvida cara:

1. A pergunta, uma só: ____
2. Se der **sim**, fazemos ____. Se der **não**, fazemos ____.
3. É **"não consegui decidir"** quando ____. Então ____.
4. O que ela não prova: ____
5. Custa ____ horas; a escolha custa ____ horas. Acaba em __/__. O rascunho é apagado em __/__.

## Uma escolha, três cargos
A mesma folha do peixe, vista de três cadeiras. O que mais estraga a decisão é uma pessoa fazer, com boa intenção, a parte da outra.

| cargo | faz | não faz pela outra |
|---|---|---|
| **principal**, Cícera | acha a variável que manda na conta; desenha a sonda; escreve o que cada opção piora; recomenda uma | não promete data nem escala gente: isso é da gerência |
| **gerente**, Inara | arranja as 20 horas da sonda; protege a equipe do plantão; avisa o diretor antes da sala | não refaz a conta técnica para caber na data, nem esconde que ela mudou |
| **diretor**, Hermínio | diz quanto vale o preço fresco à tarde; aceita o preço por escrito; corrige a promessa que fez | não escolhe a ferramenta, nem pede uma tabela que confirme a promessa |

Os três têm uma tentação própria. A principal gosta de responder pelo diretor "quanto vale", porque tem um número na mão. A gerente gosta de tirar da folha o preço que vai doer. O diretor gosta de perguntar "qual é a melhor?", e a pergunta dele é outra: **"o que eu estou aceitando perder?"**.

## Trabalhar com IA: ela alarga a lista, e a pessoa põe o preço
Um assistente é bom no começo da folha e perigoso no fim. Há um estudo pequeno que mostra os dois lados. Rafael Capilla e colegas deram a um assistente os trabalhos de sete grupos de estudantes que tinham aplicado o ATAM. Ele apontou mais trocas entre atributos do que os sete grupos [@capilla2025, p. 5 e 6]. Só que parte das trocas a mais envolvia custo e facilidade de uso, que os estudantes tinham ordem de ignorar por falta de dados, e a gravidade dos riscos a mais não foi avaliada [@capilla2025, p. 7]. Mais itens não é melhor análise. São estudantes, um caso e um assistente.

Na prática da autora, a divisão fica assim:

- **A máquina prepara.** Rascunha a coluna do que piora para cada opção. Procura na documentação o mínimo cobrado, o limite, a exceção. Refaz a conta com o peso pela metade e pelo dobro. Critica a favorita.
- **A máquina desenha às cegas.** Um segundo assistente recebe o problema, as restrições e os fatos, **sem ver a proposta**. Onde os dois coincidem, siga. Onde divergem de verdade, há uma pergunta que ninguém fez. Contar a preferida no enunciado estraga tudo: a segunda opinião vira eco.
- **A pessoa decide.** Quanto deste paga quanto daquele. Quem sente. Que porta fica encostada. E assina com o próprio nome.

```svg alt="O mesmo problema segue por dois caminhos separados por uma parede: a proposta da equipe e a proposta feita às cegas por um assistente. Os dois chegam a uma mesa, onde uma pessoa compara e assina" legenda="A parede do meio é o método. Sem ela, o segundo desenho copia o primeiro. Os pontos andam em paralelo e só se encontram na mesa."
<svg viewBox="0 0 400 314" font-family="system-ui"><rect width="400" height="314" fill="#0f1419"/><rect x="110" y="12" width="180" height="44" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2"/><g transform="translate(120 20) scale(1.2)" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v4a1 1 0 0 0 1 1h4" /><path d="M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2" /><path d="M9 9l1 0" /><path d="M9 13l6 0" /><path d="M9 17l6 0" /></g><text x="160" y="40" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">o problema</text><path d="M110 34H96V80" fill="none" stroke="#6aaeff" stroke-width="2"/><path d="M290 34H304V80" fill="none" stroke="#c084fc" stroke-width="2"/><path d="M96 86l-6 -9.600000000000001h12z" fill="#6aaeff"/><path d="M304 86l-6 -9.600000000000001h12z" fill="#c084fc"/><rect x="16" y="88" width="160" height="70" rx="9" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><g transform="translate(26 96) scale(1.2)" fill="none" stroke="#6aaeff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 7a4 4 0 1 0 8 0a4 4 0 1 0 -8 0" /><path d="M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /><path d="M16 3.13a4 4 0 0 1 0 7.75" /><path d="M21 21v-2a4 4 0 0 0 -3 -3.85" /></g><text x="62" y="115" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">a equipe</text><text x="26" y="145" font-size="15" text-anchor="start" fill="#e6edf3">faz a proposta</text><rect x="224" y="88" width="160" height="70" rx="9" fill="#17202c" stroke="#c084fc" stroke-width="2"/><g transform="translate(234 96) scale(1.2)" fill="none" stroke="#c084fc" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 6a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v4a2 2 0 0 1 -2 2h-8a2 2 0 0 1 -2 -2l0 -4" /><path d="M12 2v2" /><path d="M9 12v9" /><path d="M15 12v9" /><path d="M5 16l4 -2" /><path d="M15 14l4 2" /><path d="M9 18h6" /><path d="M10 8v.01" /><path d="M14 8v.01" /></g><text x="270" y="115" font-size="15" text-anchor="start" fill="#c084fc" font-weight="700">às cegas</text><text x="234" y="145" font-size="15" text-anchor="start" fill="#e6edf3">não vê a outra</text><rect x="194" y="70" width="12" height="14" fill="#475569"/><rect x="194" y="88" width="12" height="14" fill="#475569"/><rect x="194" y="106" width="12" height="14" fill="#475569"/><rect x="194" y="124" width="12" height="14" fill="#475569"/><rect x="194" y="142" width="12" height="14" fill="#475569"/><rect x="194" y="160" width="12" height="14" fill="#475569"/><path d="M96 158V204H128" fill="none" stroke="#6aaeff" stroke-width="2"/><path d="M304 158V204H272" fill="none" stroke="#c084fc" stroke-width="2"/><path d="M134 204l-9.600000000000001 -6v12z" fill="#6aaeff"/><path d="M266 204l9.600000000000001 -6v12z" fill="#c084fc"/><rect x="136" y="184" width="128" height="44" rx="9" fill="#17202c" stroke="#34d399" stroke-width="2"/><g transform="translate(146 192) scale(1.2)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M11 12a1 1 0 1 0 2 0a1 1 0 1 0 -2 0" /><path d="M7 12a5 5 0 1 0 10 0a5 5 0 1 0 -10 0" /><path d="M3 12a9 9 0 1 0 18 0a9 9 0 1 0 -18 0" /></g><text x="182" y="211" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">comparar</text><path d="M200 228V250" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M200 256l-6 -9.600000000000001h12z" fill="#a9b7c6"/><rect x="86" y="258" width="228" height="44" rx="9" fill="#12302a" stroke="#34d399" stroke-width="2"/><g transform="translate(96 266) scale(1.2)" fill="none" stroke="#34d399" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M8 7a4 4 0 1 0 8 0a4 4 0 0 0 -8 0" /><path d="M6 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2" /></g><text x="132" y="285" font-size="15" text-anchor="start" fill="#e6edf3" font-weight="700">uma pessoa assina</text><circle class="pulso" r="5" fill="#6aaeff"><animateMotion dur="3s" begin="0s" repeatCount="indefinite" path="M96 158V204H132"/></circle><circle class="pulso" r="5" fill="#c084fc"><animateMotion dur="3s" begin="0s" repeatCount="indefinite" path="M304 158V204H268"/></circle></svg>
```

**Como se confere.** Cada número leva a página de onde saiu e o dia da leitura, aberta por uma pessoa. O mínimo de 10 minutos do caso é exatamente o tipo de linha que um modelo esquece de citar ou inventa com segurança. A conta é refeita em planilha. E concordância entre dois assistentes não é prova: modelos parecidos podem errar juntos.

**Quando não usar.** Quando a troca é entre pessoas, como quem perde o domingo. Ali a máquina ajuda a listar, e a conversa é sua.

## A semana seguinte, em minutos
Escolha uma decisão que já está na sua mesa. O total é de cerca de quatro horas, e os tempos são estimativa da aula.

| dia | o que fazer | minutos |
|---|---|---|
| segunda | escrever a pergunta e três opções, com o que cada uma piora e quem sente | 40 |
| segunda | achar a variável que manda na conta e abrir a página de preços | 30 |
| terça | pedir a quem prefere a outra que confira o texto dela | 20 |
| terça | segunda opinião às cegas, de colega ou de assistente | 40 |
| quarta | escrever a folha da sonda, com as três respostas | 25 |
| quinta | falar a sós com quem vai perder algo | 30 |
| sexta | decidir ou marcar o dia da sonda; pôr as portas nas recusadas | 45 |

Se houver só meia hora, faça a primeira linha. É a que mais muda a conversa.

**Um treino para o mês.** Uma hora, dois grupos, um caso inventado. Quarenta minutos para decidir, vinte para comparar. Ninguém dá nota, e quem tem mais tempo de casa fala por último. Decidir é uma habilidade que quase só se pratica com risco de verdade. Aqui a pessoa nova discorda de graça. Não use um problema real disfarçado: todos percebem, e o treino vira reunião.

::: exercicio Ache a variável e escreva a sonda
Uma editora paga por envio de aviso: 2 reais por **lote**, com até mil mensagens cada. Hoje junta tudo e manda um lote por dia. A diretora quer avisar cada leitor na hora, e são 300 avisos por dia, um lote para cada um. Um plano fixo custa 240 reais por dia. (1) Que variável manda na conta? (2) A partir de quantos lotes por dia o plano fixo compensa? (3) Escreva uma sonda com as três respostas.
:::
::: solucao
(1) O número de lotes, e não o de mensagens. Trezentos avisos em um lote custam 2 reais; um a um, 600.

(2) $240/2 = 120$. A partir de 121 lotes por dia, o plano fixo sai mais barato. Com 300, ele economiza 360 reais por dia. Mas a cada quinze minutos seriam 96 lotes e 192 reais, abaixo do plano. A comparação de duas opções escondia uma terceira.

(3) Um exemplo: "Durante cinco dias, 200 leitores sorteados recebem o aviso na hora e outros 200, no fim do dia. **Sim** se os primeiros abrirem pelo menos 10 pontos percentuais a mais. **Não** se a diferença ficar abaixo de 3. **Não consegui decidir** entre 3 e 10, ou se o envio falhar em mais de um dia. Não prova que leriam o livro."

**Correção, de 0 a 5.** Nomeia a variável (1). Acha o cruzamento (1). Propõe a opção do meio (1). A sonda tem uma pergunta e limites escritos antes (1). Traz a terceira resposta e o que ela não prova (1).
:::

**Um degrau acima.** Uma diretora lê a folha do peixe e pergunta de onde veio a frase "tempo real". Veio dela, ou de alguém no lugar dela, em um palco. A promessa feita antes da comparação é a primeira opção eliminada, e ninguém a vê na tabela.

## Exercícios
::: exercicio Básico: achar a dominada e a virada
Uma biblioteca compara três sistemas de catálogo. Pesos: busca 4, prazo 2, custo 3. Notas, nessa ordem: A = (4, 3, 4), B = (5, 2, 2), C = (3, 3, 4). Quem é dominada? Quem vence? Com que peso em busca o resultado vira?
:::
::: solucao
C é dominada por A: perde em busca e empata no resto. Os totais são A = 16 + 6 + 12 = 34, B = 20 + 4 + 6 = 30 e C = 12 + 6 + 12 = 30. A vence.

Entre A e B, a folga é 4 e a diferença em busca é −1. O empate está em 4 − 4/(−1) = 8. Conferindo com peso 8: A = 32 + 6 + 12 = 50 e B = 40 + 4 + 6 = 50. Só acima de 8, o dobro do peso atual, B passaria.

Erro comum: dizer que B e C empatam e, por isso, valem o mesmo. C nunca vencerá A, com peso nenhum. B pode.
:::

::: exercicio Intermediário: refazer o peso quando a faixa muda
Duas propostas custam 100 e 110 mil e ficam prontas em 12 e 2 meses. Perguntada por balanço, a direção diz: ir de 12 para 2 meses vale 100; ir de 110 para 100 mil vale 20. Chega uma terceira proposta, de 300 mil e 6 meses. Supondo que cada mil reais valha sempre o mesmo, quais são os novos pesos?
:::
::: solucao
Antes, os pesos são 100/120 = 0,83 para prazo e 20/120 = 0,17 para custo. A direção disse que 10 mil reais valem 20, ou seja, 2 por mil. A nova faixa vai de 100 a 300 mil, 200 mil, e percorrê-la vale 400. O prazo segue de 2 a 12 meses e vale 100. Os novos pesos são 400/500 = 0,80 para custo e 100/500 = 0,20 para prazo.

O custo foi de 17% para 80% sem que a direção mudasse de opinião. Quem mantivesse 0,17 estaria mudando a opinião dela sem avisar.

A suposição de valor constante por mil reais é forte. Um orçamento com teto de 250 mil a quebra: acima do teto, a proposta não perde pontos, ela sai.
:::

::: exercicio Intermediário: a média que não representa ninguém
Duas diretoras avaliam três desenhos em rapidez e economia: A = (9, 1), B = (1, 9), C = (6, 6). A primeira só liga para rapidez, com pesos (1, 0). A segunda só liga para economia, com pesos (0, 1). Quem cada uma escolhe? Quem vence com a média dos pesos? Isso é bom?
:::
::: solucao
A primeira escolhe A, com 9 contra 6. A segunda escolhe B. Com pesos (0,5; 0,5), A e B têm 5 e C tem 6: vence C, que não é o primeiro lugar de ninguém.

Pode ser ótimo. C é o segundo lugar das duas, e um acordo em torno do segundo lugar comum é o que muita negociação procura. Pode ser ruim. Se a primeira diretora responde por um serviço de emergência em que rapidez abaixo de 8 põe pessoas em perigo, a média apagou um filtro.

A resposta completa diz que a conta não distingue os dois casos, e que **a média de pesos deve ser mostrada junto com os pesos de cada pessoa**. É a informação que os trios de Tofan ganharam com o método.
:::

::: exercicio Avançado: o peso em uma licitação
A Lei 14.133, de 2021, permite julgar propostas por técnica e preço, com ponderação segundo fatores objetivos do edital e no máximo 70% para a parte técnica [@lei14133, art. 36, § 2º]. Um edital fictício dá à técnica nota de 0 a 100 e ao preço a nota 100 × menor preço ÷ preço da proposta. A empresa Ipê tem técnica 90 e preço 1,3 milhão. A empresa Aroeira tem técnica 70 e preço 1 milhão. Quem vence com 70/30? E com 50/50? Onde está a virada? Quem decide, na prática, ao escolher a proporção?
:::
::: solucao
Notas de preço: Ipê = 100/1,3 = 76,92; Aroeira = 100.

Com 70/30: Ipê = 63 + 23,08 = 86,08; Aroeira = 49 + 30 = 79. Vence a Ipê. Com 50/50: Ipê = 45 + 38,46 = 83,46; Aroeira = 35 + 50 = 85. Vence a Aroeira.

A virada, para a fração $t$ da técnica, está em $90t + 76{,}92(1-t) = 70t + 100(1-t)$, ou $20t = 23{,}08(1-t)$, que dá $t \approx 0{,}536$.

Quem fixa a proporção decide entre as duas empresas antes de elas aparecerem. Por isso a lei exige justificativa dos critérios de pontuação e julgamento já na fase preparatória [@lei14133, art. 18, IX], e o estudo técnico preliminar deve trazer a análise das alternativas possíveis [@lei14133, art. 18, § 1º, V]. Uma monografia da UFMG sobre decisões do Tribunal de Contas da União mostra o complemento: para o tribunal, faltar no edital o parâmetro que transforma qualidade em nota deixa o julgamento subjetivo e abre espaço a direcionamento [@franzero2025, p. 43]. O peso declarado não resolve se a nota é livre.

A fórmula de preço também é uma escolha. Com ela, a nota da mais cara depende do menor preço apresentado, e uma terceira proposta muito barata pode mudar a ordem. É o fato 3 da parte "Linha a linha". Isto é um exercício, e não orientação jurídica: um edital de verdade pede a assessoria do órgão.
:::

::: exercicio Qualificação: registro de vacinas quando a internet cai
**O caso, fictício.** Uma rede municipal tem 40 postos de saúde e quer trocar o registro de vacinas. Cada posto abre 8 horas por dia, 22 dias por mês, e aplica em média 12 doses por hora.

| | A: sistema central, só com internet | B: cópia local, sincroniza depois | C: produto contratado |
|---|---|---|---|
| sem internet | para | funciona | funciona por até 4 horas |
| dois registros da mesma dose | não acontece | acontece; exige regra | fornecedor diz que resolve, sem documentar |
| pronto em | 3 meses | 9 meses | 4 meses |
| custo em 5 anos | 1,2 milhão | 2,0 milhões | 2,6 milhões, sem custo de saída informado |

**Dados que não combinam.** A operadora informa 2% de tempo sem internet. O caderno das enfermeiras indica 9%. A campanha de vacinação começa em 5 meses. A secretaria de finanças propôs peso 5 para custo. Nenhuma enfermeira foi chamada para a reunião de pesos.

Recomende uma decisão em até duas páginas. Diga o que mediria antes, qual é o preço da sua recomendação e o que a faria mudar.
:::
::: solucao
Não há gabarito único. Há respostas boas e ruins.

**A conta que orienta.** A rede tem 40 × 8 × 22 = 7.040 horas de atendimento por mês. Com 2% fora do ar, são 141 horas e cerca de 1.690 doses sem registro imediato. Com 9%, são 634 horas e cerca de 7.600 doses. A divergência entre as fontes vale mais do que qualquer peso. Uma semana de medição em dez postos custa pouco e pode decidir. A operadora provavelmente mede a linha dela, e as enfermeiras medem a tela que não abre. As duas podem estar certas.

**Filtros antes de pesos.** Registrar cada dose de modo confiável é obrigação sanitária, e não preferência. A pergunta vira: qual opção garante registro quando a internet cai? A, sozinha, falha. A com ficha de papel e digitação no mesmo dia pode passar.

**Uma resposta defensável: A com contingência agora, B em seguida.** Fica pronta antes da campanha. Preço: papel durante a campanha, e quem paga são as enfermeiras. Exige combinar com elas a rotina e a conferência.

**Outra resposta defensável: C para a campanha, com condições.** Fica pronta em 4 meses, com margem de um. Condições: demonstração da regra para duas doses iguais, custo de saída por escrito, exportação dos dados testada. Preço: 1,4 milhão a mais do que A e dependência de um fornecedor. Cai se as quedas passarem de 4 horas, e isso a medição também mostra.

**Resposta fraca:** escolher B pela soma das notas. Ela fica pronta em 9 meses e a campanha começa em 5.

**Como corrigir, de 0 a 10.** Dois pontos por usar filtro. Dois por tratar a divergência entre 2% e 9% com um plano de medição, sem escolher a fonte conveniente. Dois por dizer quem paga o preço e por incluir as enfermeiras. Dois por um gatilho de mudança com número. Um por apontar que B não atende ao prazo. Um por reconhecer o que não se sabe do fornecedor. Quem apresenta só uma soma, mesmo correta, não passa de três.
:::

## Um estudo pequeno que dá para fazer
**Pergunta.** Em times de software, detalhar "segurança" em três linhas aumenta o peso total dela?

**Método.** Convide pelo menos 40 pessoas que participam de decisões técnicas. Sorteie duas versões do mesmo caso. Na primeira, quatro critérios. Na segunda, os mesmos, com segurança aberta em três. Peça que distribuam 100 pontos. Compare a soma de segurança nas duas versões com um teste de permutação, e publique o plano antes de coletar.

**Dado.** Uma planilha com versão, pesos, função e anos de prática, sem nome.

**Ameaças.** Quem lê três linhas pode aprender que o assunto é maior do que pensava, e então o peso extra seria informação, e não viés. Para separar as duas explicações, mostre a lista das três linhas também ao primeiro grupo, como nota de rodapé. Voluntários de comunidades técnicas não representam quem decide sem o cargo.

**O que se aprende em qualquer caso.** Se o efeito aparecer, a regra de somar por assunto ganha apoio na nossa área. Se não aparecer, os resultados de laboratório com outros temas não se transportam sem cuidado.

# lembrar
## Número ou conversa?
::: debate Até onde reduzir uma decisão a um total
**A favor do número.** Na visão de George Hazelrigg, resumida por Frey e colegas, só existe uma medida válida para comparar projetos de engenharia: a utilidade esperada, como definida por von Neumann e Morgenstern. Métodos que não a calculam seriam inválidos [@frey2008, p. 8]. Dawes chega perto por outro caminho: a soma, até com pesos iguais, junta informações melhor do que a cabeça.

**Contra o número.** Stuart Pugh, criador da matriz que leva seu nome, usava três marcas, melhor, igual e pior, e dispensava pesos. A experiência lhe dizia que tanta precisão não combina com o início de um projeto [@frey2008, p. 4]. Na leitura de Frey, o ganho vem de outro lugar: a matriz sugere opções novas e aponta o que investigar [@frey2008, p. 25].

**Fora da disputa.** Espeland e Stevens perguntam quem ganhou poder quando a conversa passou a ser em pontos [@espeland1998].

**Em que condição cada um tem razão.** Se há resultado para conferir e muitos casos parecidos, o número ganha, e os estudos reunidos por Dawes são desse tipo. Se a decisão é única, cedo no projeto e com opções ainda por inventar, a matriz sem pesos rende mais. Se quem perde não é quem decide, nenhuma das duas resolve: a questão é de direito e de representação. Esta divisão é da aula.
:::

## Comparar ou reconhecer?
::: debate Quem entende do assunto precisa de tabela?
**A tradição naturalista.** Gary Klein e seus colegas estudaram pessoas decidindo no trabalho, entre elas bombeiros, militares e engenheiros de projeto. Dacorso resume o achado: quem tem experiência raramente compara opções lado a lado [@dacorso2004, p. 24-25]. Reconhece a situação, lembra uma ação típica e verifica mentalmente se ela funcionaria. Para essa escola, a experiência serve para classificar a situação depressa e agir bem [@klein2008]. Uma tabela de pesos imitaria mal o que a pessoa competente faz.

**A tradição da análise.** Para Dawes, é justamente a combinação de várias informações que a mente faz mal, mesmo a mente experiente [@dawes1979, p. 573]. O experimento de Borowa aponta na mesma direção: gente mais experiente mostrou mais vieses ao defender o próprio sistema.

**Em que condição cada uma acerta.** A diferença está no retorno. Quem apaga incêndios vê o resultado em minutos, centenas de vezes, e aprende a reconhecer. Quem escolhe a plataforma de um banco vê o resultado em anos, poucas vezes na carreira, misturado a mil outras causas. Nesse caso, a sensação de reconhecer pode ser só familiaridade. O critério é da aula, e vem com um teste curto: **quantas vezes você já viu o fim de uma decisão como esta?** Se foram muitas, confie mais no faro e use a tabela para explicar. Se foram poucas, use a tabela para desconfiar dele.
:::

As duas tradições se encontram em um ponto. A imaginação do especialista, que se pergunta "o que daria errado se eu fizesse isso?", é a melhor fonte de critérios esquecidos. Peça essa simulação em voz alta antes de fechar a lista.

## O que ainda está em aberto
::: aberto Como reduzir o viés de confirmação em arquitetura
**Pergunta.** Que intervenção faz uma pessoa procurar dados contra a própria escolha? No experimento de Borowa e colegas, foi o único dos três vieses que não caiu de modo significativo, e o texto pede novos métodos para ele [@borowa2025, p. 9].

**Como investigar.** Sorteie, em revisões reais, quem recebe a tarefa de defender a segunda colocada com dados. Meça quantas decisões mudam e quantas são reabertas em seis meses. **Ameaça.** O papel sorteado pode virar teatro, e o time pode reabrir menos por cansaço. **Mudaria a conclusão** ver o mesmo número de reaberturas nos dois grupos.
:::

::: aberto A tabela melhora a decisão ou só a explicação?
**Pergunta.** Times que comparam opções com critérios têm menos retrabalho caro? Falessi e colegas apresentam seu trabalho como uma primeira tentativa de raciocinar sobre como escolher o método de decisão [@falessi2011], e Frey e colegas dizem que o modelo deles precisa de mais validação [@frey2008, p. 25].

**Como investigar.** Acompanhar decisões registradas em vários projetos, com e sem comparação explícita, e contar reversões em dois anos. **Ameaça.** Times cuidadosos usam mais tabelas *e* têm menos retrabalho por outros motivos. **Mudaria a conclusão** um sorteio de decisões, dentro do mesmo time, com diferença clara nas reversões.
:::

::: aberto Quem deveria dar os pesos
**Pergunta.** Se boa parte de quem decide arquitetura não tem o cargo, de quem são os pesos que valem? O estudo de 2026 alerta que pesquisas anteriores podem ter deixado essas pessoas de fora, por procurarem só quem tem o título [@borowa2026, p. 1].

**Como investigar.** Colher pesos em separado de quem desenvolve, opera, atende e usa, para a mesma decisão, e medir quantas vezes o vencedor muda. **Ameaça.** Pessoas menos acostumadas a esse formato podem dar pesos mais parecidos entre si por insegurança. **Mudaria a conclusão** encontrar vencedores iguais na grande maioria das decisões: nesse caso, a composição do grupo importaria pela legitimidade, e não pelo resultado.
:::

## O que levar daqui
Uma tabela de decisão faz bem quatro coisas. Expulsa opções dominadas. Mostra critérios esquecidos. Diz quais discussões mudariam o resultado. E deixa escrito o preço, com o nome de quem o paga.

Ela não faz duas: não transforma opinião em medida e não dá licença para trocar o que pertence a outra pessoa.

Se você guardar uma frase só, guarde a pergunta do balanço: **quanto deste eu aceito perder para ganhar quanto daquele?** Quem consegue respondê-la em unidades do mundo, semanas, reais, cadeiras vendidas duas vezes, já fez a parte difícil. O resto é a linha 9.
