# ideia
## Um anti-padrão é uma boa ideia fora do lugar
A palavra veio do software. Andrew Koenig a cunhou em 1995, e Martin Fowler guarda dela a parte que interessa: um anti-padrão **parece** uma solução. Gente sensata toma esse caminho, e só descobre o engano depois de investir muito nele. Fowler acrescenta que a mesma prática pode ser boa em um contexto e ruim em outro [@fowler2015].

Isso muda o tom da aula. Quem corta 10% de todas as áreas não é ingênuo. Está resolvendo um problema real, o de decidir depressa sem briga. Quem anuncia 300 em vez de 100 está lendo a fatura, que é um documento verdadeiro. Rir dessas pessoas não ajuda ninguém. O que ajuda é saber **qual condição** faz a prática virar armadilha.

::: definicao Anti-padrão de FinOps, para esta aula
Um modo repetido de agir sobre custo que produz o **sinal** de economia sem produzir a economia, ou que a produz jogando a perda para fora do número que se mostra.
:::

A formulação é da aula. Ela deixa de lado outra família, a dos erros de *recurso*. Koen Bolhuis, em dissertação na Universidade de Groningen, estudou mudanças de código motivadas por custo em projetos abertos e catalogou sete anti-padrões desse tipo, como máquina maior do que o preciso, geração antiga de equipamento e disco caro demais [@bolhuis2024, p. 24-27]. Um programa encontra boa parte deles lendo a configuração, assunto de [aula:custocodigo]. Os desta aula moram na decisão, e nenhum programa os vê.

| Anti-padrão | Quando é uma boa ideia | O que a transforma em armadilha |
|---|---|---|
| mesmo percentual para todos | corte pequeno, urgente, com folga parecida em toda parte | folgas muito diferentes |
| comparar com o mês anterior | nada mais mudou | volume, preço ou estação mudaram |
| somar as recomendações da ferramenta | cada uma age em um recurso diferente | duas agem sobre o mesmo gasto |
| começar pelos maiores gastadores do mês | o gasto alto é permanente | o mês foi atípico |
| premiar quem mais economiza | a linha de base não depende de quem é premiado | a pessoa premiada define o ponto de partida |
| tirar do orçamento o que foi poupado | a economia veio da sorte | a economia veio de esforço que você quer ver de novo |
| cobrar resultado sem dar um dono | nunca | sempre |

A última linha é a exceção que confirma o cuidado. Todas as outras têm um lugar.

## Economia é a distância até um mês que ninguém viu
Na primeira passada, julho custou 700 e teria custado 800. A conta merece ser escrita, porque é nela que quase todo anti-padrão se esconde.

Chame de $C_0(V)$ o custo do sistema antigo quando atende um volume $V$, e de $C_1(V)$ o custo do sistema mudado. Junho teve volume $V_a$, e julho, $V_b$. A fatura mostra $C_0(V_a)$ e $C_1(V_b)$. A queda se parte em duas:

$$ C_0(V_a) - C_1(V_b) = \underbrace{C_0(V_a) - C_0(V_b)}_{\text{o volume mudou}} + \underbrace{C_0(V_b) - C_1(V_b)}_{\text{o sistema mudou}} $$

O termo do meio, $C_0(V_b)$, aparece dos dois lados com sinais trocados. Ele é o julho sem a obra. **Nenhuma fatura traz esse número, nem trará.** O nome técnico é contrafactual. Toda afirmação de economia contém um, declarado ou escondido. Quem compara com o mês anterior também usa um contrafactual: supõe que julho seria igual a junho.

A consequência incomoda. Economia não se *mede* no sentido em que se mede uma fatura. Ela se **estima**, e a pergunta honesta sobre uma estimativa é quanto ela pode errar. A parte "Veja acontecer" responde com números.

## Seis perguntas que um tesouro nacional aprendeu a fazer
O governo britânico tentou somar economias em escala. O programa de 2008 a 2011 tinha meta de 35 bilhões de libras por ano, e o anterior já tinha sido criticado pelo órgão de auditoria. Para o novo, o Tesouro escreveu o que uma economia precisa ser [@nao2010, p. 14]. Os seis critérios cabem na nuvem sem mudar uma vírgula. A coluna da direita é desta aula.

| Critério | O que evita | Pergunta para a Mandacaru |
|---|---|---|
| comparada a uma base robusta | usar um mês cheio contra um vazio | quanto julho custaria sem a obra? |
| líquida de custos | esquecer as duas semanas de trabalho | quanto custou procurar e desligar? |
| realizada | anunciar o que ainda vai acontecer | a máquina já saiu da fatura? |
| em dinheiro | contar hora poupada como caixa | alguma linha da conta diminuiu? |
| neutra para o serviço | chamar de economia o que é piora | matrícula continua funcionando? |
| sustentável | comemorar um adiamento | em agosto continua valendo? |

Guarde o resultado do teste para "Quebre de propósito". Os auditores aplicaram a régua às economias já anunciadas, e pouco mais de um terço passou.

## Três dinheiros diferentes usam o mesmo nome
O Tesouro britânico separa hoje o que libera caixa do que não libera, e põe na segunda gaveta o **custo evitado**, a proteção contra aumento de preço e a demanda mais bem administrada [@nao2023, p. 14]. O órgão de auditoria dos Estados Unidos faz distinção parecida: reduzir o teto de um contrato ou deixar de usar uma opção é custo evitado *em potencial*, porque nada disso devolve dinheiro na hora, e a economia some se outro contrato for assinado para o mesmo trabalho [@gao2026].

Na nuvem, três coisas recebem o nome de economia:

**Caixa.** A fatura fica menor do que ficaria. Os servidores desligados de Lia são isso.

**Capacidade.** O mesmo gasto passa a atender mais gente. A fatura não cai. Se a escola crescer no ano que vem, o ganho vira caixa. Se não crescer, vira folga.

**Custo evitado.** Um gasto que se ia fazer deixou de ser feito. É o mais escorregadio, porque o ponto de comparação é um plano, e planos são baratos de inflar.

Nenhum dos três é falso. O anti-padrão é **somar os três**. Um relatório com 100 de caixa, 200 de capacidade e 300 de custo evitado não descreve 600 de coisa nenhuma. Use três colunas e nunca escreva a linha do total.

## As histórias do próprio guia, medidas por essa régua
O guia de armadilhas da FinOps Foundation, citado na primeira passada, traz histórias reais contadas por praticantes [@fofarmadilhas]. Elas são boas, e são um ótimo treino. Leia três com as perguntas na mão. Os comentários são desta aula.

**A mensagem agrupada.** Uma empresa de jogos planejava enviar 50 mil mensagens por segundo. A previsão era de 49.419 dólares por mês. Depois de agrupar as mensagens, a previsão caiu para 174. A redução é de 284 vezes, coerente com 300 mensagens por chamada. Que dinheiro é esse? Custo evitado. O desenho caro nunca foi ligado, e a primeira conta saiu de uma calculadora. A decisão foi excelente. Escrever "poupamos 49 mil por mês" seria contar como caixa um gasto que só existiu em um documento.

**O grupo de cem máquinas.** Outra empresa mantinha cem máquinas de reserva, com uso médio de 18%. Reduziu aos poucos até sessenta, e o uso foi a 33%. Faça a conta que o texto não faz. Se a carga fosse a mesma, o uso em sessenta máquinas seria $18 \times 100/60 = 30\%$. Foi 33%. A carga cresceu perto de 10% no caminho, e com as máquinas antigas a conta talvez tivesse subido. Aqui a comparação simples de antes e depois **esconde** parte do mérito.

**O mês em que a escola encheu.** Uma terceira empresa mostrou à direção que o uso subiu 3% e o custo caiu 1,5%. Quanto vale o trabalho? Se o custo acompanhasse o uso por inteiro, o contrafactual seria 103, a conta foi 98,5, e o ganho é 4,5. Se metade do custo fosse fixa, o contrafactual seria 101,5, e o ganho, 3. O texto não informa qual é o caso. A frase que faltou tem dez palavras: "do nosso custo, tanto acompanha o uso e tanto não".

As três juntas ensinam algo que a palavra anti-padrão costuma ocultar. O erro de medida **não tem lado fixo**. Ele infla o mérito quando o volume cai e o encolhe quando o volume sobe. Equipes que trabalham em empresas que crescem são roubadas pelo mesmo mês anterior que engrandece as outras.

## O que fica com as vizinhas
Como apresentar um retorno sem inflar, com período e base declarados, está em [aula:roiarmadilha]. O que acontece quando a economia vira meta de alguém é a lei tratada em [aula:goodhart]. A lista do que nunca se deve cortar está em [aula:cortar], e a ordem das alavancas, em [aula:alavancas]. As fases que os anti-padrões pulam foram explicadas em [aula:finops]. Aqui fica a pergunta do meio: **a economia que dizem ter havido, houve?**

# imagine
## A escola já foi estudada, e eram muitas
A analogia da torneira tem uma versão real. Cinco pesquisadores juntaram o consumo de energia, hora a hora, de escolas públicas da Califórnia, de 2008 a 2014, com o registro das obras de eficiência feitas em cada uma. O problema era o de Rui: o que teria acontecido sem a obra? Eles treinaram um modelo com os dados de *antes*, escola por escola, e usaram esse modelo para prever o *depois* que ninguém viu [@burlig2019, p. 3].

As obras economizaram energia de verdade. Em média, entregaram **53% do que os projetos prometiam** [@burlig2019, p. 4]. Vale segurar os dois fatos juntos. A torneira funciona. A carta de agradecimento exagerou pelo dobro.

## O que a torneira esconde
**A escola sabe que é julho.** Todo mundo vê a sala vazia. Na nuvem, o volume mora em outro sistema, e quem olha a fatura pode nem saber que ele mudou. Por isso a pergunta de Rui parece genial em uma reunião e boba em uma escola.

**Uma torneira só.** A escola trocou uma peça. Em um trimestre de nuvem mudam vinte coisas: um desligamento, um desconto, uma versão nova, um cliente grande. Separar o efeito de cada uma é bem mais difícil do que separar obra de férias.

**A água não reage.** Uma torneira não gasta mais para provar que economizou depois. Pessoas podem fazer isso, e existe um caso industrial em que fizeram. Ele está em "Quebre de propósito".

**Ninguém ficou com sede.** A história não diz se alguma torneira parou de atender. A conta de água cairia também se a escola fechasse o registro.

# preveja
## A previsão de economia costuma errar, e quase sempre para cima
Quem respondeu 300 confundiu queda com economia. Existe um segundo engano, anterior, e nele caem também especialistas: acreditar no número prometido *antes* da mudança.

O campo que mais conferiu promessas desse tipo é o da energia. A comparação é justa, porque o desenho é o mesmo: um projeto técnico, uma estimativa de engenharia e uma fatura que chega depois.

| Onde | Prometido e medido | Desenho |
|---|---|---|
| casas de baixa renda nos Estados Unidos, cerca de 30 mil | a promessa passou do triplo do medido [@fowlie2018] | experimento e comparação |
| escolas públicas da Califórnia | mediu-se 53% do prometido [@burlig2019, p. 4] | modelo por escola, com comparação |
| troca de geladeiras no México, programa com 1,9 milhão de casas | mediu-se um quarto do prometido [@davis2014] | contas de luz de todo o país |
| troca de ar-condicionado, no mesmo programa | o consumo **aumentou** [@davis2014] | o mesmo |

A última linha é a que mais ensina. A máquina nova gastava menos por hora. O consumo subiu assim mesmo. O resumo do artigo registra o fato, e a explicação que segue é a leitura mais comum em economia: quando usar fica mais barato, usa-se mais. Quem trabalha com nuvem conhece a cena. A consulta ficou dez vezes mais barata, e a equipe passou a rodá-la a cada minuto.

Nada disso prova que a economia de nuvem também entregue metade. Não encontramos nesta busca um estudo que compare, em muitas empresas, a economia recomendada por uma ferramenta com a obtida. O que se transporta é a **pergunta**. A própria AWS avisa, ao lado do número, que a estimativa é uma aproximação rápida e que o resultado depende do uso futuro [@awseconomia].

## Escolher as melhores promessas garante decepção
Aqui está um resultado que surpreende até quem estudou estatística. Suponha que cada estimativa seja **honesta**: erra para cima tanto quanto para baixo. Você faz uma lista de iniciativas, ordena pela economia prometida e aprova as primeiras. Mesmo assim, o conjunto aprovado vai entregar menos do que prometeu.

James Smith e Robert Winkler deram ao efeito o nome de maldição do otimizador [@smith2006]. A causa é a seleção. Uma iniciativa chega ao topo por ser boa ou por ter tido sorte no erro, e o topo reúne as duas coisas.

::: teorema A escolhida decepciona, em média [@smith2006]
Sejam $\theta_1, \dots, \theta_k$ os valores verdadeiros e $X_i = \theta_i + \varepsilon_i$ as estimativas, com $\mathbb{E}[\varepsilon_i \mid \theta] = 0$. Se $m$ é a iniciativa de maior estimativa, então $\mathbb{E}[\theta_m - X_m] \le 0$.
:::

::: demonstracao
Seja $j$ a iniciativa de maior valor verdadeiro. Como $m$ tem a maior estimativa, $X_m \ge X_j$ sempre. Fixe os valores $\theta$ e tire a média: $\mathbb{E}[X_m] \ge \mathbb{E}[X_j] = \theta_j$. E $\theta_j \ge \theta_m$ sempre, porque $j$ é a melhor. Logo $\mathbb{E}[X_m] \ge \theta_j \ge \mathbb{E}[\theta_m]$. A desigualdade vale para cada $\theta$ fixado, e portanto também na média sobre eles.
:::

De quanto é a decepção? Imagine iniciativas que valem todas 100, com erro de estimativa em forma de sino e desvio de 30. São números inventados.

| Iniciativas comparadas | Promessa média da vencedora | Entrega | Decepção |
|---|---|---|---|
| 1 | 100 | 100 | 0 |
| 3 | 125 | 100 | 25 |
| 5 | 135 | 100 | 35 |
| 10 | 146 | 100 | 46 |
| 50 | 167 | 100 | 67 |

Leia a coluna do meio. **Quanto maior a lista de ideias, pior a promessa da campeã.** Uma ferramenta que gera mil recomendações e mostra as dez maiores produz essa decepção em escala, sem que nenhuma recomendação seja desonesta.

O conserto que os autores defendem é encolher as estimativas na direção da média antes de anunciar [@smith2006]. Se a variação verdadeira entre iniciativas tem desvio $\tau$ e o erro da estimativa tem desvio $\sigma$, a fração que merece crédito é $\tau^2/(\tau^2+\sigma^2)$, a fórmula clássica para o caso em forma de sino. Com 40 iniciativas em torno de 100, e os dois desvios em 30, as cinco maiores prometem em média 168 e entregam 134. A fórmula manda anunciar $100 + 0{,}5 \times 68 = 134$. Quem encolhe acerta na média.

Não sabe quanto vale o erro das suas estimativas? Quase ninguém sabe. O histórico responde: junte vinte ações passadas, ponha prometido e obtido lado a lado e divida. Se a sua casa entrega 60% do que promete, anuncie 60%.

## O piloto vai bem porque foi escolhido para ir bem
Uma equipe testa a automação em dois times voluntários, poupa 20% e projeta 20% para os outros trinta. A previsão parece prudente, porque há um teste por trás.

Hunt Allcott examinou essa lógica no melhor caso possível. Um mesmo programa de relatórios de consumo foi avaliado em 111 experimentos com sorteio, em 8,6 milhões de casas. Ele usou os dez primeiros para prever os 101 seguintes. **Superestimou**, por 0,41 a 0,66 ponto percentual [@allcott2015, p. 1, 3]. Nos 46 locais que entraram depois de janeiro de 2012, o efeito médio foi de 1,05%, então um erro desse tamanho pesa [@allcott2015, p. 24]. Os primeiros parceiros eram os mais interessados, com clientes que respondiam mais. E, dentro de cada empresa, o programa começava por quem gastava muito.

Os dez experimentos estavam certos sobre as suas dez cidades. O problema foi supor que as outras se pareciam com elas. Na nuvem, os times voluntários são os que já queriam arrumar a casa. Para prever o resto, inclua no piloto pelo menos um time que não pediu para participar, e apresente o resultado dele em separado.

## Os que mais gastam neste mês vão gastar menos no próximo
O quarto engano é o mais silencioso. A equipe escolhe os serviços que mais gastaram em julho, trabalha com eles e, em agosto, a conta deles caiu. Parte da queda viria de qualquer jeito.

Um gasto alto em um mês mistura duas coisas: o serviço é caro, e aquele mês foi ruim. No mês seguinte, o serviço continua caro, e o azar não se repete. O nome é regressão à média. Adrian Barnett e colegas a descrevem como a tendência de medidas muito altas ou muito baixas serem seguidas por outras mais próximas do centro, e avisam que ela faz variação natural parecer mudança verdadeira [@barnett2004].

Um exemplo com números inventados. Muitos serviços custam em média 100. A diferença permanente entre eles tem desvio 15, e a oscilação de um mês para outro tem desvio 20. Pegue os 10% que mais gastaram em julho. Eles custaram em média 144. Em agosto, sem ninguém fazer nada, custarão em média 116. **É uma queda de 20% que não tem autor.**

```svg alt="Dois eixos verticais, julho e agosto. O grupo dos dez por cento mais caros cai de 144 para 116 sem nenhuma ação. A média de todos fica em 100 nos dois meses" legenda="Siga a linha amarela. O grupo foi escolhido por ter tido um mês alto, e o mês seguinte devolve a parte que era azar. A linha azul, de todos os serviços, não se move. Números de um modelo inventado para a aula."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><g stroke="#2b3a4a" stroke-width="2"><path d="M110 50V262M290 50V262"/></g><text x="110" y="34" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">julho</text><text x="290" y="34" font-size="15" text-anchor="middle" fill="#e6edf3" font-weight="700">agosto</text><path d="M110 66L290 162" stroke="#facc15" stroke-width="4"/><path d="M110 216H290" stroke="#6aaeff" stroke-width="4" stroke-dasharray="8 5"/><circle cx="110" cy="66" r="7" fill="#facc15"/><circle cx="290" cy="162" r="7" fill="#facc15"/><circle cx="110" cy="216" r="7" fill="#6aaeff"/><circle cx="290" cy="216" r="7" fill="#6aaeff"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M110 66L290 162"/></circle><text x="96" y="72.4" font-size="18" text-anchor="end" fill="#facc15" font-weight="700">144</text><text x="304" y="167.60000000000002" font-size="18" text-anchor="start" fill="#facc15" font-weight="700">116</text><text x="96" y="222.0" font-size="18" text-anchor="end" fill="#6aaeff" font-weight="700">100</text><text x="304" y="222.0" font-size="18" text-anchor="start" fill="#6aaeff" font-weight="700">100</text><text x="132" y="58" font-size="15" text-anchor="start" fill="#facc15">os 10% mais caros</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#6aaeff">todos os serviços</text><text x="200" y="286" font-size="15" text-anchor="middle" fill="#a9b7c6">ninguém fez nada entre os dois meses</text></svg>
```

A história do próprio artigo tem uma lição extra. Onze anos depois, os autores publicaram uma correção: a fórmula do efeito esperado estava errada, e o exemplo que dava 9,6 passou a dar 17,3 miligramas por decilitro [@barnett2015]. Mesmo quem escreve o guia sobre o assunto subestimou o tamanho do problema, e corrigiu em público. É o comportamento que se espera de um relatório de economia.

Duas defesas funcionam. Escolha os serviços pela média de seis meses, em que o azar se dilui. Ou guarde, de propósito, alguns serviços caros sem mexer neles por um mês, e compare as quedas.

# rodar
## Acertar junho é necessário e não prova quase nada
Rui conferiu o modelo contra a fatura de junho: 600 fixos mais 0,08 por aluno dão 1.000. Bateu. A checagem está certa, e é muito mais fraca do que parece. **Existem infinitas divisões que acertam junho.**

Seja $v$ a parte do custo que acompanha cada aluno. Para acertar junho, a parte fixa tem de ser $1000 - 5000v$. O julho previsto é $1000 - 2500v$, e a economia, $300 - 2500v$. Troque $v$ e veja o que acontece com o mérito de Lia:

| Por aluno, $v$ | Fixo | Junho pelo modelo | Julho sem a obra | Economia |
|---|---|---|---|---|
| 0,00 | 1.000 | 1.000 | 1.000 | 300 |
| 0,04 | 800 | 1.000 | 900 | 200 |
| 0,08 | 600 | 1.000 | 800 | **100** |
| 0,12 | 400 | 1.000 | 700 | 0 |
| 0,16 | 200 | 1.000 | 600 | −100 |

Todas as linhas passam no teste de junho. A primeira diz que a equipe fez tudo. A quarta, que não fez nada. A última diz que a conta deveria ter caído mais, e que alguma coisa piorou. Um mês fornece uma equação, e o modelo tem duas incógnitas.

```svg alt="Gráfico da fatura contra o número de alunos. Três retas passam pelo mesmo ponto de junho, com 5.000 alunos e fatura de 1.000. Em 2.500 alunos elas marcam 1.000, 800 e 600. A fatura real de julho, 700, fica entre as duas últimas" legenda="Comece no ponto azul, à direita: as três retas passam por ele. Ande para a esquerda até julho e veja como elas se abrem. O ponto amarelo é a fatura paga. A distância dele até a reta escolhida é a economia que se anuncia."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><g stroke="#64748b" stroke-width="2"><path d="M60 30V236H372" fill="none"/></g><g stroke="#2b3a4a" stroke-width="1.5" stroke-dasharray="4 5"><path d="M200 36V236M340 36V236"/></g><path d="M60 46L340 46" stroke="#f472b6" stroke-width="3.5" fill="none" stroke-dasharray="3 4"/><path d="M60 122L340 46" stroke="#34d399" stroke-width="3.5" fill="none"/><path d="M60 198L340 46" stroke="#c084fc" stroke-width="3.5" fill="none" stroke-dasharray="9 5"/><circle cx="340" cy="46" r="8" fill="#6aaeff"/><circle cx="200" cy="103" r="8" fill="#facc15"/><text x="192" y="38" font-size="16" text-anchor="end" fill="#f472b6" font-weight="700">1.000</text><text x="190" y="79.0" font-size="16" text-anchor="end" fill="#34d399" font-weight="700">800</text><text x="212" y="142.0" font-size="16" text-anchor="start" fill="#c084fc" font-weight="700">600</text><text x="186" y="111.0" font-size="16" text-anchor="end" fill="#facc15" font-weight="700">700</text><text x="200" y="258" font-size="15" text-anchor="middle" fill="#e6edf3">julho</text><text x="340" y="258" font-size="15" text-anchor="middle" fill="#e6edf3">junho</text><text x="200" y="277" font-size="15" text-anchor="middle" fill="#a9b7c6">2.500</text><text x="340" y="277" font-size="15" text-anchor="middle" fill="#a9b7c6">5.000</text><text x="80" y="258" font-size="15" text-anchor="middle" fill="#a9b7c6">alunos</text><text x="52" y="241" font-size="15" text-anchor="end" fill="#a9b7c6">0</text></svg>
```

A primeira passada dizia, com razão, que um modelo que erra junho não vale nada. O complemento é este: um modelo que acerta **um** mês ainda não vale muito. O que dá valor a ele são meses com volumes *diferentes*.

## Doze faturas dizem quanto a economia pode estar errada
A Mandacaru tem um ano de história. O programa abaixo ajusta a reta aos doze meses anteriores à obra, por mínimos quadrados, e prevê julho com uma margem. Os dados são inventados. Mude um número e rode de novo.

```python rodar
from math import sqrt

alunos = [2600, 4300, 4700, 4900, 4800, 3100, 2400, 4200, 4900, 5100, 4900, 5000]
fatura = [812, 948, 969, 1004, 976, 853, 781, 942, 985, 1015, 984, 1000]

n = len(alunos)
mx, my = sum(alunos) / n, sum(fatura) / n
sxx = sum((x - mx) ** 2 for x in alunos)
sxy = sum((x - mx) * (y - my) for x, y in zip(alunos, fatura))
por_aluno = sxy / sxx
fixo = my - por_aluno * mx
sobra = sum((y - fixo - por_aluno * x) ** 2 for x, y in zip(alunos, fatura))
desvio = sqrt(sobra / (n - 2))

julho = 2500
previsto = fixo + por_aluno * julho
erro = desvio * sqrt(1 + 1 / n + (julho - mx) ** 2 / sxx)
folga = 2.228 * erro
print(f"fixo {fixo:.0f}, por aluno {por_aluno:.4f}")
print(f"julho sem mudança: {previsto:.0f}")
print(f"economia: {previsto - 700:.0f}")
print(f"de {previsto - 700 - folga:.0f}", f"a {previsto - 700 + folga:.0f}")
```

A reta encontrada é quase a de Rui. O que se ganhou foi a última linha. Com esses doze meses, a economia de julho fica entre 78 e 120, para uma confiança de 95%. **Agora existe resposta para "quanto isso pode estar errado?".** O número 2,228 vem da tabela da distribuição t, para doze meses e dois valores estimados.

O programa supõe quatro coisas, e cada uma pode falhar. O custo cresce em linha reta com os alunos. Os desvios de um mês não puxam os do seguinte. Os preços não mudaram no ano. E o futuro sem obra seguiria a mesma regra do passado. A última é a única que nenhum dado confere, porque trata do mês que não houve.

Repare nos meses de férias: o julho anterior, primeiro da lista, e janeiro, com 2.600 e 2.400 alunos. Foram eles que fixaram a inclinação. Se a escola só tivesse guardado meses de aula, a previsão para um mês de férias seria um chute com aparência de cálculo. **O mês mais útil do histórico é o que mais se parece com o mês que você quer julgar.**

## Qual é a menor economia que a sua conta enxerga
A fatura oscila sem motivo aparente. No exemplo, a oscilação que o modelo não explica tem desvio de quase 8. Uma economia menor do que esse balanço se perde nele. A conta do programa, repetida para uma média de vários meses com volume de férias, dá o limite:

| Meses medidos depois da obra | Menor economia mensal que aparece |
|---|---|
| 1 | 21 |
| 3 | 15 |
| 6 | 13 |
| 12 | 12 |

Esperar ajuda pouco depois de três meses, porque o que passa a limitar é a história de *antes*, que não cresce mais.

Use a tabela para decidir o que vale medir na fatura. Uma ação de 100 aparece em um mês. Uma de 10 nunca aparecerá nesse total, por melhor que seja. Isso não é motivo para desistir dela. É motivo para medi-la mais de perto: em vez da fatura inteira, olhe a linha do serviço que mudou, onde a oscilação também é menor.

A engenharia de energia chegou à mesma divisão. O protocolo internacional de medição permite isolar o equipamento reformado ou medir o prédio inteiro. A pesquisadora Raquel Serafin, em Santa Catarina, usou os dois caminhos no mesmo edifício e precisou deles: a fatura mostrou o total, e os medidores por sistema mostraram que o ar-condicionado e a iluminação tinham caído enquanto outros equipamentos quase triplicaram a demanda [@serafin2012, p. 127-128].

## Quando ninguém sabe o que move a conta
Às vezes não existe um "número de alunos". O custo depende de dez coisas, e nenhuma foi guardada. Resta procurar **alguém parecido que não mudou**. Uma escola irmã, um serviço gêmeo, uma região em que a mudança ainda não entrou. Se o gêmeo caiu 12% sem obra e o seu caiu 20% com obra, a obra vale perto de 8 pontos. A prova e as armadilhas dessa comparação estão em [aula:roiarmadilha].

E se nenhum gêmeo serve? Dá para montar um. Kay Brodersen e colegas, do Google, propuseram prever a série que mudou a partir de várias séries que não mudaram, e devolver a economia com uma faixa de incerteza que cresce com o tempo [@brodersen2015]. A exigência é forte: as séries usadas como referência não podem ter sido afetadas pela mudança. Na nuvem isso falha com frequência. Desligar o serviço A empurra tráfego para o serviço B, e B deixa de ser referência.

Um teste barato vale para qualquer método. **Finja que a obra aconteceu três meses antes** e refaça a conta. A economia encontrada deveria ser zero. Se aparecerem 80, o método enxerga economia onde não houve nada, e os seus 100 perderam o valor.

## Um livro com quatro colunas segura a conversa
O fim da reunião trocou uma frase por outra. O passo seguinte é impedir que a frase antiga volte em dezembro. Para isso, cada iniciativa passa por quatro estados, e o número muda de coluna sem nunca aparecer em duas.

| Iniciativa, dono | Estimada | Feita | Medida | Mantida |
|---|---|---|---|---|
| servidores parados, Lia | 180 em maio | sim, 1º de julho | 100, de 78 a 120 | conferir em outubro |
| formato de vídeo, sem dono | 300 | não se sabe | não há | não há |
| desconto do fornecedor, Caio | 120 | sim, 1º de agosto | 130 | até o fim do contrato |

Só a terceira coluna entra na soma do que foi conseguido. A primeira serve para escolher o que fazer, com o encolhimento da parte anterior. A quarta é a que desaparece dos relatórios, e a conta de por que ela vaza está em [aula:finops].

Repare que a iniciativa de Lia prometia 180 e entregou 100. Isso rende uma informação que vale para todas as próximas: **a taxa de realização da casa**, aqui de 56%. Depois de dez linhas, essa taxa diz mais sobre o ano que vem do que qualquer ferramenta.

# linhas
## Linha 3: "600 fixos" é uma afirmação sobre o futuro
"Como o custo se comporta: 600 fixos por mês, mais 0,08 por aluno." De onde sai uma frase assim? De três lugares, e o melhor é usar dois deles e comparar.

**Do histórico.** É a reta da parte anterior. Serve quando o volume variou bastante.

**Do desenho.** Alguém da engenharia lê a lista de serviços e marca o que cresce com o uso. Banco principal: fixo. Entrega de vídeo: por aluno. Serve quando o histórico é curto.

**De um teste.** Reduz-se a carga em um ambiente controlado e observa-se a conta. É caro, e é o único que não supõe nada sobre o passado.

A palavra "fixo" merece desconfiança. Ela quase sempre quer dizer *fixo dentro de uma faixa*. O banco que atende de 2 mil a 6 mil alunos custa 300. Com 7 mil, alguém compra o dobro. O custo sobe em **degraus**, e uma reta passada por cima de um degrau erra dos dois lados dele. Se o volume do mês que você julga está fora da faixa do histórico, escreva isso ao lado do resultado.

E o que fazer quando a própria escola muda? A engenharia de energia separa dois ajustes na linha de base. Os de **rotina** seguem o que varia sempre, como temperatura e ocupação. Os **não periódicos** respondem a um fato que ninguém previa, como uma ala nova no prédio [@schmidt2020, p. 33-34]. Na nuvem, alunos e pedidos são rotina. A entrada de um sistema novo é um fato. O primeiro ajuste entra na fórmula. O segundo entra como uma linha datada e assinada: "a partir de 10 de setembro, somar 40, pelo módulo de boletins".

## Quatro distâncias para olhar a mesma economia
Decidida a base, falta escolher de onde medir. O protocolo internacional usado pelo programa brasileiro de eficiência oferece quatro opções [@schmidt2020, p. 35]. Evandro Dâmaso já as comparava em 2004, na Universidade de Brasília, porque delas dependia quanto uma empresa contratada receberia pela economia que gerou [@damaso2004]. A tradução para a nuvem é desta aula.

| Opção | O que se mede | Na nuvem | Onde engana |
|---|---|---|---|
| A | só o parâmetro principal; o resto se estima | número de horas desligadas, vezes o preço de tabela | o desconto do contrato fica de fora |
| B | tudo, no equipamento isolado | a linha daquele serviço na fatura, antes e depois | o gasto que mudou para o serviço vizinho |
| C | a instalação inteira | a fatura toda, com volume | economias pequenas somem no balanço |
| D | uma simulação calibrada | um modelo do custo, quando não há histórico | o modelo é de quem o escreveu |

Nenhuma é a certa. A opção A é barata e convence pouco. A C convence a diretoria e enxerga só o que é grande. Um relatório cuidadoso usa B para cada ação e C uma vez por trimestre, e **explica a diferença entre as duas somas**. Se as ações dizem 300 e a fatura diz 180, os 120 são a pauta da reunião. É lá que moram a sobreposição, o gasto que migrou e a promessa que não aconteceu.

## A mesma linha esconde um preço
O 0,08 é um produto: quanto cada aluno usa, vezes quanto custa a unidade. Quando o preço muda, a base muda junto. Suponha agosto com 5.000 alunos, o fornecedor baixando 5% de tudo e uma fatura de 855.

| Passo | Conta | Valor |
|---|---|---|
| agosto com o sistema e o preço antigos | 600 + 0,08 × 5.000 | 1.000 |
| o mesmo, com o preço novo | 1.000 × 0,95 | 950 |
| fatura | | 855 |
| queda por causa do preço | 1.000 − 950 | 50 |
| queda por causa da obra | 950 − 855 | 95 |

A obra poupava 100 e agora poupa 95. Ninguém trabalhou pior: a mesma quantidade de máquina desligada vale menos dinheiro. Por isso o registro precisa ter **duas unidades**, a física e a monetária. "Doze servidores a menos" continua verdade quando a tabela de preços muda. Caio, de compras, tem direito aos 50 se negociou o desconto. Se o fornecedor baixou o preço para todo mundo, os 50 não são de ninguém.

## Linha 4: vários trabalhos sobre o mesmo gasto não se somam
"Em julho, a equipe desligou servidores sem uso." Foi uma ação. Em agosto serão três sobre o mesmo conjunto de máquinas de 1.000 por mês: reduzir o tamanho, que tira 30%; desligar à noite, que tira 40%; e um desconto de 25%. Cada responsável apresenta a sua: 300, 400 e 250. Soma: 950. A conta cairia para 50?

::: teorema A soma das promessas é um teto
Sejam $a_1, \dots, a_k$ entre 0 e 1 as frações que cada ação tira, sozinha, do mesmo gasto $G$, e suponha que os efeitos se multipliquem. A economia conjunta é $G\left[1 - \prod_i (1-a_i)\right]$, e nunca passa de $G\sum_i a_i$. As duas só empatam se no máximo uma das frações for diferente de zero.
:::

::: demonstracao
Comece com duas ações. $1 - (1-a)(1-b) = a + b - ab \le a + b$, com igualdade só quando $ab = 0$. Suponha o resultado válido para $k-1$ ações, com economia conjunta $S \le \sum_{i<k} a_i$. Junte a última: a economia passa a $S + a_k - S a_k \le S + a_k \le \sum_i a_i$. O primeiro sinal vira igualdade só se $S = 0$ ou $a_k = 0$, e $S = 0$ só acontece quando todas as anteriores são zero.
:::

No exemplo, $1 - 0{,}7 \times 0{,}6 \times 0{,}75 = 0{,}685$. A economia é 685, e não 950. Os 265 restantes foram contados mais de uma vez: a máquina que dorme à noite não gasta, e o desconto não tem sobre o que incidir.

```svg alt="Duas barras. A primeira empilha 300, 400 e 250 e chega a 950. A segunda empilha 300, 280 e 105 e chega a 685. Uma faixa tracejada marca os 265 de diferença" legenda="As duas barras falam das mesmas três ações. À esquerda, cada uma foi calculada sozinha. À direita, cada uma age sobre o que a anterior deixou. O espaço tracejado foi prometido por mais de uma pessoa."
<svg viewBox="0 0 400 310" font-family="system-ui"><rect width="400" height="310" fill="#0f1419"/><path d="M30 246H376" stroke="#64748b" stroke-width="2"/><rect x="56" y="186" width="96" height="58" fill="#6aaeff"/><text x="104" y="221.0" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">300</text><rect x="56" y="106" width="96" height="78" fill="#34d399"/><text x="104" y="151.0" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">400</text><rect x="56" y="56" width="96" height="48" fill="#facc15"/><text x="104" y="86.0" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">250</text><text x="104" y="48.0" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">950</text><rect x="232" y="186" width="96" height="58" fill="#6aaeff"/><text x="280" y="221.0" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">300</text><rect x="232" y="130" width="96" height="54" fill="#34d399"/><text x="280" y="163.0" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">280</text><rect x="232" y="109" width="96" height="19" fill="#facc15"/><text x="280" y="124.5" font-size="16" text-anchor="middle" fill="#14181d" font-weight="700">105</text><text x="280" y="104.0" font-size="18" text-anchor="middle" fill="#e6edf3" font-weight="700">685</text><rect x="232" y="56" width="96" height="26" fill="none" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="6 5"/><text x="280" y="74" font-size="16" text-anchor="middle" fill="#fb8b8b" font-weight="700">265</text><text x="104" y="268" font-size="15" text-anchor="middle" fill="#e6edf3">prometido</text><text x="280" y="268" font-size="15" text-anchor="middle" fill="#e6edf3">entregue</text><rect x="40" y="284" width="14" height="14" fill="#6aaeff"/><text x="60" y="297" font-size="15" text-anchor="start" fill="#a9b7c6">tamanho</text><rect x="165" y="284" width="14" height="14" fill="#34d399"/><text x="185" y="297" font-size="15" text-anchor="start" fill="#a9b7c6">noite</text><rect x="265" y="284" width="14" height="14" fill="#facc15"/><text x="285" y="297" font-size="15" text-anchor="start" fill="#a9b7c6">desconto</text></svg>
```

A ordem não muda o total e muda quem aparece bem:

| Ordem | Tamanho | Noite | Desconto | Total |
|---|---|---|---|---|
| tamanho, noite, desconto | 300 | 280 | 105 | 685 |
| desconto, noite, tamanho | 135 | 300 | 250 | 685 |

Quem mede primeiro fica com o maior pedaço, e isso explica por que equipes correm para registrar. Repartir o mérito de modo justo tem solução conhecida, em [aula:roiarmadilha]. Para a direção, uma frase serve: "as três juntas poupam 685". Discuta a divisão em outra sala.

As ferramentas sabem disso, e nem sempre foram lidas até o fim. A documentação do painel de recomendações da AWS diz que ele reduz a economia total conforme a sobreposição: se uma máquina pode ser apagada ou diminuída, conta só a maior das duas [@awsoportunidades]. Lida em 28/12/2026. Quem exporta as linhas para uma planilha e soma a coluna desfaz esse cuidado sem perceber.

O modelo de multiplicação tem limite. Um compromisso de gasto mínimo é um valor fixo por hora, e reduzir o uso abaixo dele não poupa nada. Aí a conta conjunta é pior do que 685. É a ordem discutida em [aula:otimizar].

## A mesma linha traz um nome, e o nome precisa de três verbos
"A equipe desligou." Que equipe, se amanhã a máquina voltar? O corte sem dono aparece em toda lista de anti-padrões, e a correção costuma ser um campo preenchido. Um nome em uma célula não é dono de nada. Dono é quem consegue responder sim a três perguntas:

- **Pode mudar?** Tem acesso e permissão para desligar, diminuir ou religar.
- **Sabe explicar?** Conhece o motivo do gasto e quem reclama se ele sumir.
- **Vai estar aqui?** Continua responsável quando a conferência chegar, em outubro.

Quem só pode mudar corta no escuro. Quem só sabe explicar escreve pedidos que ninguém atende. Os auditores britânicos chegaram a uma regra parecida por outro caminho: um órgão não deveria declarar economia em atividade que não controla, nem ser cobrado a declarar [@nao2010, p. 8]. A segunda metade é a que mais se esquece. **Cobrar economia de quem não pode mudar nada fabrica números**, porque é a única coisa que essa pessoa consegue entregar.

Quando ninguém passa nas três perguntas, o dono provisório é quem assina a fatura, e a tarefa dele é achar o definitivo. Um prazo de trinta dias ajuda. O que fazer com um recurso que ninguém reconhece está em [aula:custoautorizado].

## Linha 5: a palavra "economizamos" tem um erro com sinal conhecido
"Economizamos 300." Pela divisão da primeira parte, o erro de quem compara com o mês anterior é $C_0(V_a) - C_0(V_b)$. No modelo de Rui, isso vale $0{,}08 \times (V_a - V_b)$. O fixo some. Então dá para saber de que lado se erra **sem saber quanto**:

| O que aconteceu com o volume | A comparação com o mês anterior |
|---|---|
| caiu | aumenta o mérito |
| ficou igual | acerta |
| subiu | esconde o mérito, e pode fazer um bom trabalho parecer prejuízo |

É uma defesa rápida para a reunião. Antes de discutir qualquer valor, pergunte se o volume subiu ou desceu.

A frase tem outro defeito, no tempo. "Cem por mês" vira "mil e duzentos por ano" em um slide, com uma multiplicação que ninguém contesta. Ela supõe que os servidores ficariam ligados por doze meses. Se a escola já tinha marcado a migração para dezembro, eles sairiam da conta sozinhos. A economia vai de julho a novembro: cinco meses, 500. **Toda economia recorrente tem uma data em que a causa expira**, e quem a escreve ao lado do valor evita prometer 700 que não existem.

## A folha do corte linear, provada
A parte "Quebre de propósito" da primeira passada mostrou que 10% iguais feriram as matrículas. Isso é uma infelicidade daquele exemplo ou uma lei? É uma lei, com uma condição exata.

::: teorema Quando o percentual igual é a melhor escolha
Áreas com gasto $g_i$ devem ceder, juntas, um total $B$. A perda da área $i$ ao ceder $c_i$ é $L_i(c_i)$, crescente, convexa e com derivada. O corte linear é $c_i = p\,g_i$, com $p = B/\sum_i g_i$. Ele tem a menor perda total possível se, e somente se, a última unidade cortada dói o mesmo em todas as áreas: $L_i'(p\,g_i)$ é igual para todo $i$.
:::

::: demonstracao
**Se.** Chame de $\mu$ o valor comum das derivadas. Uma função convexa fica acima da sua tangente. Para qualquer outra divisão $c$ com a mesma soma, $L_i(c_i) \ge L_i(p\,g_i) + \mu\,(c_i - p\,g_i)$. Some em $i$. Os termos com $\mu$ somam $\mu(B - B) = 0$. Nenhuma divisão tem perda menor.

**Somente se.** Suponha $L_i'(p\,g_i) < L_j'(p\,g_j)$. Tire um pouco menos de $j$ e o mesmo tanto a mais de $i$. A mudança na perda, por unidade, é $L_i' - L_j' < 0$. A divisão nova é melhor, e o corte linear não era o melhor.
:::

A condição pede dor igual na margem. O corte linear garante *percentual* igual. As duas coisas coincidem se todas as áreas têm a mesma folga proporcional e sofrem do mesmo jeito. É a situação de uma empresa que nunca olhou para os seus gastos e cresceu por igual, e fica mais rara a cada rodada de cortes.

## A conta que os defensores do corte linear fazem, e que tem mérito
O teorema mede a perda e esquece um custo: descobrir as funções $L_i$. Christopher Hood e Maurice Wright defenderam nos anos 1980 que a miséria igual pode ter muito de racional. Uma revisão feita na Universidade de Tecnologia de Tallinn reúne os argumentos: ela decide depressa, evita apontar vítimas e parece justa [@raudla2013, p. 7].

Ponha isso em números. Medir a necessidade das três áreas custa duas semanas, digamos 400. O corte linear deixa as matrículas com 30 a menos do que precisam. Se cada unidade em falta custa $\ell$ por mês em matrícula perdida, o prejuízo é $30\ell$ por mês.

| Custo de cada unidade em falta, $\ell$ | Prejuízo por mês | Meses até a medição se pagar |
|---|---|---|
| 1 | 30 | 13,3 |
| 5 | 150 | 2,7 |
| 20 | 600 | 0,7 |

Com $\ell = 1$, o corte linear ganha por mais de um ano. **Medir só compensa se errar custar caro**, e em uma escola que vive de matrículas custa. A revisão registra também uma regra prática: para Charles Levine, em 1984, cortes assim cabem quando a crise é passageira e o corte é raso, até cerca de 7% em um ano ou 15% em três [@raudla2013, p. 8]. É opinião de especialista sobre governos, sem estudo que fixe o 7. E Robert Behn notou o que vem depois desse ponto: acabada a folga, um corte de tantos por cento derruba a produção em mais do que isso [@raudla2013, p. 8].

A síntese cabe em três perguntas. O corte é menor do que a menor folga? É para poucos meses? Medir custa mais do que errar? Três respostas afirmativas, e o percentual igual é uma escolha boa. Uma negativa já pede a conversa.

## Por que tirar o que foi poupado ensina a não poupar
Falta o anti-padrão que a primeira passada não mostrou. Lia economiza 100. Na revisão do orçamento, a direção reduz a verba dela em 100. Parece natural: se gastava menos, precisava de menos. O que Lia aprende?

Martin Weitzman escreveu o problema em 1979, ao estudar metas em economias planejadas, com um nome que já circulava entre os especialistas, o princípio da **catraca**: o resultado de hoje vira o ponto de partida da meta de amanhã, e a roda não volta [@weitzman1979, p. 2].

::: teorema O quanto sobra do incentivo [@weitzman1979, p. 7-8]
Uma equipe recebe $b$ por unidade acima da meta. A meta seguinte sobe uma fração $\lambda$ da diferença entre o resultado e a meta. O futuro é descontado à taxa $r$ por período. Então uma unidade a mais de economia vale para a equipe

$$ p = \frac{b}{1 + \lambda/r} $$
:::

::: demonstracao Conferida por outro caminho
Economize uma unidade a mais agora, e só agora. O ganho é $b$. A meta seguinte sobe $\lambda$. Nos períodos depois dele, a parte que ainda resta desse aumento encolhe por $(1-\lambda)$ a cada vez, porque a meta persegue o resultado, que voltou ao normal. A perda, em valor de hoje, é
$$ \sum_{k \ge 1} \frac{b\,\lambda\,(1-\lambda)^{k-1}}{(1+r)^k} = \frac{b\lambda}{(1+r) - (1-\lambda)} = \frac{b\lambda}{r+\lambda} $$
Subtraia: $b - \dfrac{b\lambda}{r+\lambda} = \dfrac{b\,r}{r+\lambda} = \dfrac{b}{1+\lambda/r}$.
:::

Com desconto de 10% ao ano:

| Quanto da economia é tirado da verba seguinte | Incentivo que sobra |
|---|---|
| nada | 100% |
| um quarto | 29% |
| metade | 17% |
| tudo | 9% |

Quem tira tudo destrói nove décimos do motivo para poupar. Mesmo tirar só um quarto derruba o incentivo para menos de um terço, e essa é a surpresa da fórmula.

O modelo supõe uma equipe que calcula e que só liga para a própria verba. Lia não é assim, e muita gente economiza por gosto pelo trabalho bem-feito. Ele serve para mostrar a direção do empurrão. A correção é combinar **antes** quanto a equipe guarda, e por quanto tempo. "Metade do que vocês pouparem fica com a equipe por dois anos, para gastar em melhoria" muda a conta de um modo que discurso nenhum muda.

# quebre
## Um governo somou dez bilhões, e o auditor abriu a conta
O programa britânico que escreveu os seis critérios da primeira parte teve o destino que qualquer programa de economia deveria ter: alguém de fora conferiu. Na metade do caminho, os órgãos tinham anunciado perto de 10 bilhões de libras por ano. O órgão nacional de auditoria examinou 2,8 bilhões, de cinco grandes ministérios [@nao2010, p. 5].

| Resultado | Parte do valor examinado |
|---|---|
| representa bem uma economia que se mantém | 38% |
| pode ser economia, com alguma incerteza | 44% |
| não é economia, ou está muito inflada | 18% |

Leia a linha do meio com calma. Quase metade não era falsa. **Ninguém tinha como saber.** Faltava dado de custo e de desempenho para sustentar a frase. É o destino do "novo formato de vídeo" do desafio, em escala de ministério.

Os motivos registrados têm parente em qualquer empresa. A coluna da direita é desta aula.

| O que o auditor encontrou [@nao2010, p. 19] | O parente na nuvem |
|---|---|
| a base era uma *estimativa* do gasto anterior, e o gasto real tinha sido menor: 307 milhões caíram | usar o orçamento aprovado como linha de base |
| economia que já existia antes do período | incluir um desligamento do ano passado |
| economia contada duas vezes | somar a ferramenta com a planilha da equipe |
| ninguém descontou o custo do contrato que substituiu o antigo | esquecer o serviço novo que entrou no lugar |
| faltou descontar o investimento inicial | esquecer as semanas de trabalho |

O próprio relatório sugere uma folga para quem planeja: pela experiência dos auditores, cerca de 20% das economias previstas não acontecem [@nao2010, p. 8]. E faz uma defesa do método que esta aula adota. A ideia de comparar com o que teria acontecido não foi descartada porque muitos erraram. O texto pede regras publicadas, treino e conferência interna *antes* do anúncio [@nao2010, p. 7].

Quatro anos depois, com outro governo e outro programa, os auditores olharam de novo. A estrutura tinha melhorado: cada economia passava por auditoria interna e recebia um grau de confiança. Um aviso continuava lá. As economias usavam métodos e linhas de base diferentes, e era preciso cuidado para não as somar de modo inadequado [@nao2014, p. 8].

## Uma página pública de economias, conferida item por item
O caso mais recente saiu em agosto de 2026. O órgão de auditoria do Congresso dos Estados Unidos conferiu uma página em que o Departamento de Eficiência Governamental listava contratos, repasses e aluguéis encerrados. Em 7 de julho daquele ano, ela anunciava 110 bilhões de dólares de economia [@gao2026].

O assunto é politicamente disputado, e a aula não julga a política. Interessa o tipo de erro, porque os quatro são os desta lição.

**O teto virou gasto.** O método declarado subtraía do *valor total* do contrato o que já estava comprometido. O valor total é um limite. Um contrato de informática da Força Aérea teve o teto reduzido de 12,5 para 8,75 bilhões. Nenhum gasto já assumido foi desfeito, e um responsável avisou que o trabalho poderia exigir outro contrato [@gao2026].

**A economia já estava a caminho.** Dos 264 aluguéis listados, 108 já estavam em processo de encerramento quando o departamento foi criado [@gao2026].

**A ação não aconteceu.** Um contrato de informática para hospitais militares aparecia com 1,7 bilhão de economia. Ele não foi encerrado nem reduzido [@gao2026].

**A soma não fechava.** Os aluguéis somavam 53,5 milhões, item por item. O total exibido era de 113 milhões [@gao2026].

Dois freios para ler esse relatório com justiça. Os auditores não disseram que nada foi economizado: em contratos escolhidos, acharam economias possíveis. E o departamento não respondeu às perguntas, então faltam os motivos. A recomendação final foi modesta e serve a qualquer painel: **mostre ao lado do número o que se sabe de errado sobre ele**.

A nuvem tem a versão exata do primeiro erro. "O orçamento do projeto era 500, gastamos 380, economizamos 120." O orçamento é um teto. Quem o fez alto economiza todo ano sem levantar da cadeira.

## Quando a economia é paga, a linha de base engorda
Até aqui os erros eram de medida. Agora entra o interesse. O mercado de créditos de carbono é um laboratório enorme sobre isso, porque nele se vende justamente a distância até um contrafactual: tanto de poluição que *teria* havido.

No Brasil, quatro pesquisadores examinaram doze projetos voluntários de proteção de floresta na Amazônia. Cada projeto tinha declarado, antes de começar, quanta mata cairia sem ele. Eles montaram depois uma comparação com áreas parecidas. As linhas de base declaradas supunham, de forma consistente, **mais desmatamento do que o observado nas áreas de comparação** [@west2020]. O resumo dá uma explicação parcial que não exige má-fé: o desmatamento caiu em toda a Amazônia naqueles anos. É a escola em julho. O mundo mudou, e quem recebe pela diferença não tinha motivo para refazer a base.

O segundo caso é mais duro. Fábricas russas podiam ganhar créditos por destruir dois gases muito nocivos que elas mesmas geravam. Lambert Schneider e Anja Kollmuss analisaram as emissões e mostraram que os projetos **aumentaram a geração dos gases**, o que sugere que as operadoras produziram mais resíduo para receber mais pela destruição [@schneider2015].

Traduza com cuidado. Ninguém nesta aula está acusando equipes de nuvem de ligar máquinas para desligá-las depois. O mecanismo, porém, não precisa de vilões. Se o prêmio depende de $C_0 - C_1$, existem dois caminhos para aumentá-lo, e o primeiro é o mais curto: pedir folga generosa no orçamento de janeiro. Daí uma regra que vale mais do que qualquer auditoria: **quem ganha com a economia não escreve a linha de base sozinho.**

## Uma pesquisa brasileira sobre quem mede de verdade
No Brasil, as distribuidoras de energia financiam obras de eficiência por um programa da ANEEL, e medir o resultado faz parte da obrigação. Nágila Schmidt, na Universidade Federal de Itajubá, leu os relatórios de 172 desses projetos para ver *como* a medida foi feita [@schmidt2020].

Os projetos deram bom resultado, segundo ela. A medida é que preocupa. No saneamento, 74% não fizeram ajuste nenhum na linha de base, e 71% não montaram modelo que ligasse a energia ao volume de água bombeado [@schmidt2020, p. 104]. No ar-condicionado, 76% não ajustaram pelo clima [@schmidt2020, p. 93-94]. A conclusão da autora: a medição tende a ser simplificada sempre que possível, mesmo onde é obrigatória [@schmidt2020, p. 107].

O achado desmonta uma esperança comum. "Vamos exigir medição" não garante medida. Produz um campo preenchido. O que muda o resultado é alguém ler o campo e devolver o que veio vazio.

## O contrato que paga pela economia já brigou por tudo isso
Uma consultoria oferece: "não cobramos nada; ficamos com 30% do que vocês economizarem". O convite aparece em nuvem, e a engenharia de energia o conhece há décadas. A dissertação de Evandro Dâmaso explica os dois modelos dominantes, e a diferença entre eles é uma diferença de risco [@damaso2004, p. 49-52].

| Modelo | Quem paga o investimento | Quem perde se a economia não vier |
|---|---|---|
| economia **garantida** | o cliente | a empresa contratada, que repõe o que faltou |
| economia **compartilhada** | a empresa contratada, em geral | as duas, na proporção combinada |

No primeiro, a contratada se protege com um colchão: garante menos do que projeta. No segundo, a parte dela depende de quanto investiu. O exemplo do texto é de 90% dos ganhos quando ela financia tudo, e de uma fração pequena quando só entra com serviço [@damaso2004, p. 51]. Guarde essa proporção para a próxima proposta que pedir 30% sem colocar dinheiro nenhum.

Nos dois modelos, o ponto delicado é o mesmo: a condição inicial. Ocupação, produção e equipamento novo mudam o consumo, e sem combinar como corrigir isso ninguém sabe quanto pagar [@damaso2004, p. 52]. O autor dá um exemplo que é a nossa escola: a produção cai, o consumo cai junto, e isso não pode ser considerado economia [@damaso2004, p. 53].

Antes de assinar um contrato assim em nuvem, leve quatro cláusulas à área jurídica, que é quem decide a redação:

1. a linha de base e a regra de ajuste por volume, com fórmula, anexadas;
2. o que não conta: queda de preço do provedor, sistemas já com data de saída, custo evitado;
3. por quantos meses se paga por cada ação, e o que acontece se o recurso voltar;
4. quem mede, com acesso de quem ao dado.

A segunda cláusula é a mais esquecida. Sem ela, o cliente paga 30% de um desconto que o provedor deu a todo mundo.

## Um prédio, quatro respostas certas
Volte ao edifício de Santa Catarina. Raquel Serafin comparou as faturas de antes e de depois da reforma. A pergunta "quanto caiu?" tem quatro respostas na mesma página, todas com conta correta [@serafin2012, p. 85]:

```svg alt="Quatro barras com a queda do consumo do mesmo prédio. De 2003 a 2009, 11%. De 2004 a 2007, 13,7%. De 2005 a 2009, 21%. De 2005 a 2007, 23%" legenda="O prédio é o mesmo, e as faturas também. Muda o ano escolhido como ponto de partida. As duas barras de baixo partem de 2005, o ano de maior consumo. Dados de Serafin, 2012."
<svg viewBox="0 0 400 272" font-family="system-ui"><rect width="400" height="272" fill="#0f1419"/><text x="16" y="66" font-size="15" text-anchor="start" fill="#e6edf3">2003 → 2009</text><rect x="124" y="44" width="95" height="32" rx="4" fill="#6aaeff"/><text x="226.6" y="66" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">11%</text><text x="16" y="114" font-size="15" text-anchor="start" fill="#e6edf3">2004 → 2007</text><rect x="124" y="92" width="118" height="32" rx="4" fill="#6aaeff"/><text x="249.82" y="114" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">13,7%</text><text x="16" y="162" font-size="15" text-anchor="start" fill="#e6edf3">2005 → 2009</text><rect x="124" y="140" width="181" height="32" rx="4" fill="#fb8b8b"/><text x="312.6" y="162" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">21%</text><text x="16" y="210" font-size="15" text-anchor="start" fill="#e6edf3">2005 → 2007</text><rect x="124" y="188" width="198" height="32" rx="4" fill="#fb8b8b"/><text x="329.79999999999995" y="210" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">23%</text><text x="16" y="28" font-size="15" text-anchor="start" fill="#a9b7c6">queda do consumo anual</text><text x="200" y="258" font-size="15" text-anchor="middle" fill="#fb8b8b">vermelho: parte do ano de pico</text></svg>
```

As duas maiores partem de 2005, o ano em que o prédio mais consumiu. A meta era 28%, e a dissertação considera que ela foi atingida, porque aceita um erro de 10% para mais ou para menos na projeção [@serafin2012, p. 127]. Com 2003 como partida, a resposta seria outra. A autora mostrou os quatro números, e é isso que permite a esta aula discordar dela. Ela também registra a dificuldade que explica o resto: pesquisar para trás é muito difícil por falta de documentação da linha de base [@serafin2012, p. 128].

Leve para a nuvem uma pergunta que cabe em uma linha: **por que este mês de partida?** Se a resposta for "era o pico", refaça.

## O corte igual, quando o que se corta é gente
O corte linear mais comum não é de servidores. Piers Steel e Alyson House reuniram, em 2024, 905 medidas de efeito sobre demissões em massa e resultado financeiro [@steel2024]. A frase que a prática pretende justificar é "dor de curto prazo, ganho de longo prazo". Os autores encontraram muitos resultados negativos, bastante variação e **pouco ganho de longo prazo**. No dia do anúncio, o valor de mercado das empresas caía, com associação de −0,10 e intervalo de −0,16 a −0,03 [@steel2024].

São associações. Empresas que demitem costumam já ir mal, e isso pode explicar parte do resultado. A metanálise não separa corte linear de corte escolhido. Ela serve para um propósito: tirar da frase a aura de lei da natureza. E lembra que, em uma planilha, "reduzir 10%" tem a mesma aparência quando fala de disco e quando fala de famílias. O que não pode ser cortado é assunto de [aula:cortar].

## A verba que vence ensina a gastar
Existe um irmão da catraca. A regra "o que sobrar em dezembro volta para o caixa" parece prudente. Jeffrey Liebman e Neale Mahoney olharam as compras do governo federal dos Estados Unidos de 2004 a 2009. Na última semana do ano, gastava-se **4,9 vezes** a média semanal do resto do ano. Os projetos de tecnologia contratados nessa semana tinham de 2,2 a 5,6 vezes mais chance de receber nota abaixo do centro da escala [@liebman2010, p. 1].

O estudo tem um contraste útil. Uma agência podia guardar para o ano seguinte o que não gastou em tecnologia. Nela, o pico de fim de ano era pequeno. É um órgão só, e a leitura pede cautela. Mesmo assim, a direção combina com o teorema da catraca: deixar a equipe guardar parte do que poupou muda o que ela faz em dezembro.

## Seis semanas de automação para gerar chamados que ninguém atende
O guia de armadilhas conta uma história contra os próprios autores [@fofarmadilhas]. Uma equipe nova de FinOps quis levar as recomendações do provedor direto a quem podia agir. Em seis semanas construiu um fluxo que lia cada recomendação e abria um chamado, pronto para aprovar. Funcionou perfeitamente. Quando o piloto começou, a engenharia respondeu que a maior parte não podia ser executada. O fluxo tinha criado trabalho: alguém precisava fechar os chamados.

A causa está dita no texto. A equipe não conversou com quem usaria a ferramenta. A leitura desta aula vai um passo além. A recomendação trazia a *sobra* e não trazia o *motivo*. O mesmo guia mostra um caso assim. Um time aparecia no topo da lista de máquinas grandes demais. A conversa revelou que ele precisava de memória, e comprava máquinas enormes para consegui-la. A saída foi outro tipo de máquina, pela metade do preço [@fofarmadilhas]. Reduzir o tamanho, como a lista mandava, teria derrubado o serviço.

Há uma lição de projeto aí. Antes de automatizar o envio, faça à mão as primeiras vinte recomendações, com a pessoa ao lado, e anote quantas sobrevivem à conversa. Se sobrevivem 15, automatize. Se sobrevivem 4, o que falta é informação, e um programa mais rápido só espalha a falta.

## Quando medir é o desperdício
Esta aula pediu linha de base, doze meses, margem, livro e conferência. Aplicada a tudo, ela vira o vício que combate.

Uma medida vale o que muda na decisão. Desligar um disco solto que custa 9 por mês, e que ninguém usa há um ano, não pede contrafactual. Pede uma cópia guardada e um clique. Medir essa economia com cuidado custaria mais do que ela em dez anos.

| Situação | O que fazer |
|---|---|
| ação barata, reversível e óbvia | faça, anote o que foi feito, não anuncie valor |
| ação média, repetida muitas vezes | meça uma amostra e use a taxa |
| ação grande, ou que decide orçamento e prêmio | linha de base escrita antes, margem, conferência de fora |
| ação que ninguém pretende rever, dê no que der | não meça; pergunte por que ninguém pretende rever |

Há uma objeção mais funda. Uma equipe que só faz o que consegue provar abandona o que é difícil de medir. Os auditores britânicos viram isso: o programa dava pouco incentivo para mudanças profundas, caras no começo e lentas para render [@nao2010, p. 6]. Uma boa carteira guarda lugar para apostas sem prova, desde que elas entrem no relatório com esse nome.

## Quem perde com cada anti-padrão
**Quem já era eficiente.** No corte linear, a área sem folga paga a mesma taxa que a relaxada. Charles Levine registrou o efeito em 1979: as unidades eficientes são obrigadas a escolhas muito mais duras [@raudla2013, p. 8]. Elas aprendem a guardar gordura para a próxima vez.

**Quem fez o trabalho invisível.** Quem evitou um gasto antes que ele existisse não aparece em nenhum antes e depois. Um sistema bem desenhado não tem o que cortar, e quem o desenhou não tem o que contar.

**Quem ouve o número e planeja com ele.** Zélia contrata professores com os 300. Se só 100 eram reais, quem perde a vaga em setembro não estava na reunião de julho.

**Quem recebe o custo que saiu da conta.** Reduzir registros baixa a fatura e alonga a noite de quem está de plantão. Os auditores britânicos tinham um nome para isso entre as falsas economias: custo empurrado para outra parte do setor público [@nao2010, p. 15].

## O que a evidência sustenta
| Afirmação | O que existe | Confiança |
|---|---|---|
| economias prometidas superam as obtidas | experimento e estudos grandes, em energia | alta em energia; por analogia, na nuvem |
| economias declaradas falham quando auditadas | auditorias de governo no Reino Unido e nos Estados Unidos | alta, para governos |
| escolher as melhores estimativas gera decepção | teorema | certa, dentro das hipóteses |
| corte linear é pior do que o escolhido | teorema com custo de informação zero; opinião de especialistas | depende do custo de medir |
| pagar pela economia infla a base | dois mercados de carbono | média, por analogia |
| medir economia de nuvem melhora o resultado | não encontramos estudo com comparação nesta busca | nenhuma |

A última linha precisa ser dita em uma aula que pede medida. Acreditamos nela por argumento, e não por prova.

# agora
## Uma folha que se preenche antes de desligar
Seis linhas, dez minutos, uma por ação que vá aparecer em relatório. O exemplo é o de Lia.

| Campo | Preenchido em 25 de junho | Por que está aqui |
|---|---|---|
| o que será feito, por quem | desligar 12 servidores de teste, Lia | sem dono não há a quem perguntar |
| que tipo de dinheiro | caixa | os três tipos não se somam |
| custo esperado sem a ação | 600 + 0,08 por aluno, de doze faturas | é o mês que ninguém verá |
| o que mais muda no período | férias; desconto em agosto | volume e preço levam a culpa e o mérito |
| quem confere, e quando | Rui, 5 de agosto; de novo em outubro | quem ganha não confere sozinho |
| até quando vale | dezembro, quando os testes migram | economia sem data vira promessa anual |

A data no topo importa tanto quanto o resto. Uma linha de base escrita depois do resultado é uma explicação, e explicações se ajustam ao que se quer explicar.

**Quando não usar.** Em ações pequenas e óbvias. Em uma emergência de caixa, em que se corta primeiro e se escreve depois, com a assinatura de quem aceitou o risco. E em escolhas que você faria mesmo que não poupassem nada.

## Um relatório mensal que cabe em cinco linhas
O livro de economias é para a equipe. A direção recebe isto, uma vez por mês. O exemplo é de agosto, com os números da aula.

1. **A conta foi de 855.** Com o sistema antigo e o preço antigo, seria de 1.000.
2. **50 vieram do preço**, pelo desconto que Caio negociou. **95 vieram dos servidores desligados**, ação de Lia, com margem de uns 20 para cada lado.
3. **Continua valendo até** dezembro, quando os testes mudam de lugar.
4. **Ainda sem prova:** o formato novo de vídeo. Falta dono até o dia 15.
5. **Piorou:** o tempo de publicação dos testes subiu de 6 para 9 minutos. Estamos olhando.

Três coisas ficaram de fora de propósito. O total acumulado do ano, que soma economias já vencidas. O gráfico de promessas, que sobe sempre. E o nome de quem economizou mais, porque a lista premia quem tinha mais sobra para achar.

A quinta linha é a que dá trabalho, e a que mais aumenta a confiança. Um relatório que nunca traz má notícia ensina o leitor a descontar as boas.

## Vinte por cento em trinta dias, dito em voz alta
A primeira passada respondeu a essa pergunta em três frases. Aqui está a conversa inteira. É inventada, e cada fala usa uma peça da aula.

**Zélia:** "Preciso de 20% em trinta dias. Dez de cada área, e o resto a gente vê."
**Você:** "Esses 20% são para o caixa deste trimestre ou para o tamanho do ano que vem?"
**Zélia:** "Caixa. Temos um pagamento em setembro."
**Você:** "Então o prazo é real e o percentual é negociável. Quanto falta em dinheiro?"
**Zélia:** "Cento e cinquenta."
**Você:** "Testes têm folga de 160. Dona: Lia. Tiramos 90 nesta semana, com volta em um dia se alguém reclamar. Vídeos têm 150, e eu não sei quanto é seguro. Preciso de dez dias para saber."
**Zélia:** "E se eu cortar 10% de todo mundo hoje?"
**Você:** "Poupa 90 hoje também. As matrículas ficam 30 abaixo do que precisam, na semana em que abrem. Se a senhora quiser, eu escrevo assim e a senhora escolhe."
**Zélia:** "Prefiro os testes. E o que falta?"
**Você:** "Trago sexta-feira, com faixa. E um pedido: não tire dos testes a verba do ano que vem. Lia abriu a folga porque confiou que isso não viraria punição."

Repare nas três viradas. A primeira pergunta separa caixa de tamanho. A segunda troca percentual por dinheiro. A última protege a próxima rodada, porque o teorema da catraca diz que a folga aberta hoje some da vista amanhã.

## Exercícios, do reconhecimento à qualificação
::: exercicio 1. Que dinheiro é este?
Diga se é caixa, capacidade ou custo evitado, e que pergunta falta. (a) "Renegociamos: o aumento previsto era de 12% e ficou em 4%." (b) "Mesma conta, 30% mais pedidos." (c) "Apagamos cópias antigas, e a linha de armazenamento caiu 40 por mês."
:::
::: solucao
(a) Custo evitado. Falta saber se os 12% estavam em contrato ou eram a primeira oferta do vendedor.
(b) Capacidade. Falta saber se parte do custo é fixa. Se for, crescer 30% com a mesma conta pode acontecer sem trabalho nenhum.
(c) Caixa. Falta conferir a regra de guarda dessas cópias, e se alguém testou restaurar as que ficaram.
:::

::: exercicio 2. A conta subiu, e a equipe trabalhou bem?
Uma loja tem custo de 900 fixos mais 0,05 por pedido. Em novembro, 20.000 pedidos e fatura de 1.900. Em dezembro, 30.000 pedidos e fatura de 2.150. No dia 1º de dezembro entrou uma mudança. Quanto ela vale? O que diria um relatório que compara com novembro?
:::
::: solucao
O modelo acerta novembro: $900 + 0{,}05 \times 20.000 = 1.900$. Dezembro sem mudança: $900 + 1.500 = 2.400$. A economia é $2.400 - 2.150 = 250$. O relatório ingênuo mostraria *prejuízo* de 250. O volume subiu, e a comparação simples escondeu o mérito inteiro. Falta o aviso: um mês certo não confirma o modelo.
:::

::: exercicio 3. Três promessas sobre 2.000
Três ações agem sobre o mesmo gasto de 2.000 por mês: 20%, 50% e 10%. Quanto prometem somadas? Quanto entregam juntas? Quanto foi prometido duas vezes?
:::
::: solucao
Somadas: $400 + 1.000 + 200 = 1.600$. Juntas: $1 - 0{,}8 \times 0{,}5 \times 0{,}9 = 0{,}64$, ou 1.280. A diferença é 320. Se a de 10% for um compromisso com valor fixo, a conta muda: o desconto só vale sobre o uso que restou, e comprar antes de reduzir pode deixar compromisso sem uso.
:::

::: exercicio 4. A taxa da casa
Dez ações do ano passado prometiam 800 e entregaram 520. A lista nova promete 400. (a) Que valor anunciar? (b) As três maiores da lista nova prometem 250. A mesma taxa serve para elas? (c) O que faria você jogar fora a taxa?
:::
::: solucao
(a) $520/800 = 65\%$, e 65% de 400 são 260. Anuncie com faixa, porque dez ações dizem pouco.
(b) Provavelmente é otimista. As maiores foram escolhidas por serem maiores, e a seleção traz erro para cima. Se houver dados, calcule a taxa só das que estavam no topo.
(c) Se as ações novas forem de outro tipo. Uma taxa obtida desligando servidores não fala sobre reescrever um sistema.
:::

::: exercicio 5. Demonstre: corte mais de quem sente menos
A perda da área $i$ ao ceder $c_i$ é $a_i c_i^2$. As áreas precisam ceder $B$ no total. (a) Mostre que o melhor corte é proporcional a $1/a_i$. (b) Com $a = (4;\ 1;\ 0{,}5)$ e $B = 90$, compare com o corte de 40, 30 e 20.
:::
::: solucao
(a) A perda é convexa, e o mínimo tem derivadas iguais: $2a_i c_i = \mu$. Logo $c_i = \mu/(2a_i)$, proporcional a $1/a_i$. A soma igual a $B$ fixa $\mu$. Nenhum $c_i$ fica negativo, então a solução vale.
(b) Os inversos são 0,25, 1 e 2, com soma 3,25. Os cortes: $90 \times 0{,}25/3{,}25 = 6{,}9$; depois 27,7 e 55,4. A perda é $4 \times 6{,}9^2 + 27{,}7^2 + 0{,}5 \times 55{,}4^2 \approx 2.492$. O corte linear dá $6.400 + 900 + 200 = 7.500$, três vezes mais.
A área mais sensível também cede, e cede pouco. "Proteger" uma área por inteiro raramente é o melhor quando a perda cresce aos poucos.
:::

::: exercicio 6. Prova de qualificação: a cooperativa de transporte Jatobá
Caso fictício, com dados que brigam. De março a setembro, a conta de nuvem caiu de 800 para 680 mil por mês. O time de FinOps declara economia de 190 mil por mês: desligamentos, 70; ajuste de tamanho, 60; desconto novo, 40; "arquitetura nova que não precisamos comprar", 20. No período, as viagens caíram 10%. O desconto, de 5% sobre tudo, entrou em julho. A engenharia afirma que 70% do custo é fixo; finanças afirma que são 40%. O aplicativo caiu duas vezes em agosto. A diretoria quer pagar ao time um prêmio de 10% da economia anual e, no mesmo ato, reduzir a verba do time no valor poupado. Escreva o parecer, em uma página.
:::
::: solucao
**O número declarado não cabe na conta.** A queda inteira é de 120, com o volume a favor. Para 190 serem reais, outra coisa teria de ter subido 70 ou mais, e ninguém apontou o quê.

**Quanto cabe.** Separe volume, preço e trabalho nas duas hipóteses:

| | 70% fixo | 40% fixo |
|---|---|---|
| março, com 10% menos viagens | 776,0 | 752,0 |
| o mesmo, com 5% de desconto | 737,2 | 714,4 |
| fatura de setembro | 680,0 | 680,0 |
| efeito do volume | 24,0 | 48,0 |
| efeito do preço | 38,8 | 37,6 |
| **efeito do trabalho técnico** | **57,2** | **34,4** |

O desconto declarado, 40, está certo com folga pequena. Desligamentos e ajuste somam 130 no papel e de 34 a 57 na fatura. Parte da distância é sobreposição, parte é promessa que não se realizou. Os 20 são custo evitado e saem da soma.

**Sobre as quedas de agosto.** Podem ter relação com o ajuste de tamanho. Até saber, a economia técnica não passa no critério de neutra para o serviço.

**Resposta defensável A: premiar, com outra base.** Prêmio sobre o que for confirmado em março, com doze meses de história e linha de base escrita por finanças. Nada sobre custo evitado. Metade da verba poupada fica com o time por dois anos.
**Resposta defensável B: não premiar em dinheiro.** O prêmio cria interesse em inflar a base, e a medida atual não aguenta esse peso. Reconhecer o trabalho em público, com o número menor, e devolver parte da verba para melhorias. Vence se a cooperativa não tiver quem confira.

**O que nenhuma resposta pode manter** é a combinação proposta: pagar uma vez e tirar a verba para sempre. O time entende em um ano que poupar é mau negócio.

| Critério | Pontos |
|---|---|
| nota que 190 não cabe em uma queda de 120 | 2 |
| separa volume, preço e trabalho, com as duas hipóteses | 3 |
| tira o custo evitado da soma | 1 |
| liga as quedas ao ajuste sem afirmar a causa | 1 |
| vê o conflito entre prêmio e corte da verba | 2 |
| diz que dado resolveria a briga entre 70% e 40% | 1 |

O último ponto tem resposta concreta: as faturas de meses com volumes bem diferentes. Perde pontos quem escolhe uma das hipóteses por simpatia com a área.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Que fração da economia recomendada por uma ferramenta de nuvem aparece na fatura três meses depois?

**Método.** Guarde a lista de recomendações de um dia fixo. Sorteie metade para ser aplicada agora e metade para esperar três meses. Compare o custo de cada recurso com o que se previa para ele. O grupo que espera mostra quanto cairia sozinho.

**Tamanho.** Se a razão entre obtido e prometido varia de uma ação para outra com desvio de 0,5, um valor suposto, são precisas cerca de 96 ações para estimar a média com margem de 0,1. Várias ações do mesmo time se parecem, e isso exige mais.

**Ameaças.** Recursos somem por outros motivos. Quem aplica pode escolher primeiro as ações melhores, e por isso o sorteio importa. A tabela de preços pode mudar no meio.

**Ética.** Adiar uma economia custa dinheiro de alguém. Combine o valor máximo antes, e deixe de fora qualquer recomendação ligada a segurança.

# lembrar
## O debate: exigir prova ou deixar as pessoas trabalharem?
::: debate A favor de exigir prova
Sem linha de base, 62% do valor examinado pelos auditores britânicos não pôde ser confirmado [@nao2010, p. 5]. Números sem prova entram em orçamentos, e orçamentos entram na vida das pessoas. Quem não mede repete o que não funcionou.
:::

::: debate A favor de medir pouco
O contrafactual também é uma suposição, agora com casas decimais. Pode ser escolhido a dedo, como o ano de partida de um prédio. A exigência de prova atrasa ações óbvias, premia quem sabe escrever relatórios e afasta as mudanças que mais importam, que são lentas e difíceis de isolar.
:::

A posição desta aula: a exigência deve crescer com **o que o número vai decidir**, e não com o tamanho da economia. Um valor que só anima a equipe pode ser grosseiro. O mesmo valor, se define prêmio, vaga ou contrato, precisa de base escrita antes e de conferência de quem não ganha com ele.

## O que ainda não se sabe
::: aberto Quanto da economia prometida em nuvem se realiza?
**Por que está aberto.** Em energia, a pergunta rendeu estudos com grupo de comparação [@burlig2019]. Sobre nuvem, não encontramos nesta busca um equivalente publicado.
**Como investigar.** O projeto de pesquisa da parte anterior, repetido em várias empresas.
**Ameaça.** Empresas que aceitam participar são as que já medem bem. É o viés dos primeiros parceiros [@allcott2015].
**O que mudaria a conclusão.** Uma taxa perto de 100% tornaria exagerado o encolhimento recomendado aqui.
:::

::: aberto Dá para prever quais economias vão falhar?
**Por que está aberto.** Nas escolas da Califórnia, os autores tentaram e não acharam características que previssem bem quais obras entregariam o prometido [@burlig2019, p. 24-27].
**Como investigar.** Registrar, em cada ação, o tipo, o tamanho, a idade do sistema e quem estimou, e testar em ações novas a previsão feita com as antigas.
**Ameaça.** Com poucas ações, qualquer padrão aparece por acaso.
**O que mudaria a conclusão.** Se o tipo da ação previsse bem, valeria ter uma taxa por tipo.
:::

::: aberto Deixar a equipe ficar com parte da economia aumenta a economia?
**Por que está aberto.** A teoria diz que sim [@weitzman1979]. O caso da agência que podia guardar a verba aponta na mesma direção, com um órgão só [@liebman2010].
**Como investigar.** Regras diferentes de retenção para áreas sorteadas, por dois anos, com linha de base escrita por outra área.
**Ameaça.** As áreas conversam, e quem recebeu a regra pior desanima por isso.
**O que mudaria a conclusão.** Se a economia crescer junto com pedidos de orçamento mais altos, o ganho é aparente.
:::

## O que faria esta aula mudar de ideia
Se alguém mostrar que empresas com livro de economias e linha de base não decidem melhor do que as outras, metade deste texto vira burocracia bem-intencionada. Se a taxa de realização em nuvem for alta e estável, as comparações com energia terão enganado. E se o corte linear, em um estudo com comparação, se sair tão bem quanto o escolhido, a explicação provável é que medir a folga custa mais do que supusemos.

## Cinco perguntas para levar à próxima reunião
1. O volume subiu ou desceu entre os dois meses? A resposta diz de que lado está o erro.
2. Quem escreveu a linha de base, em que dia, e o que essa pessoa ganha com o resultado?
3. É caixa, capacidade ou custo evitado?
4. Que outra ação da lista mexe no mesmo gasto?
5. Se pouparmos isto, o que acontece com a verba de quem poupou?

A quinta é a que menos se faz. As outras quatro protegem o número. Ela protege as pessoas de quem o próximo número depende.
