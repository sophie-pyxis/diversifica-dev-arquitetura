# ideia
## A autópsia do projeto virou ensaio da semana seguinte
A reunião de Cora tem uma antepassada mais sombria. Antes dos métodos ágeis, equipes de software se reuniam no **fim** do projeto para entender o que tinha acontecido. O nome dizia tudo: *postmortem*, exame depois da morte. Lehtinen, Itkonen e Lassenius lembram essa origem e apontam a diferença que os métodos ágeis trouxeram: a conversa passou a acontecer durante o desenvolvimento, de forma contínua [@lehtinen2017, p. 2410-2411].

A troca de calendário muda a natureza da reunião. Quem examina um projeto encerrado aprende para um projeto futuro, com outras pessoas e outro problema. Quem examina as últimas duas semanas pode mudar as próximas duas, com o mesmo time e o mesmo trabalho. O exame vira **ensaio**: existe um depois próximo, parecido o bastante para comparar.

Três textos marcam o caminho. Em 2000, Norman Kerth publicou a primeira coletânea de atividades para retrospectivas. Em 2006, Esther Derby e Diana Larsen propuseram um roteiro de cinco fases: preparar o ambiente, reunir dados, gerar ideias, decidir o que fazer e encerrar [@matthies2020, p. 2]. Repare na ordem. Os dados vêm antes das ideias, e a decisão é uma fase própria, com tempo reservado. Os quadros de três colunas mais comuns hoje guardaram as ideias e perderam as duas pontas.

O terceiro texto é o guia do Scrum. A edição de 2017 exigia que o plano da sprint trouxesse pelo menos uma melhoria de alta prioridade, vinda da retrospectiva anterior [@revisoes2020]. A edição de 2020 afrouxou a regra: as melhorias de maior impacto são tratadas o quanto antes e **podem** entrar no plano [@guia2020]. A obrigação virou possibilidade. O guia ficou menos prescritivo, e a responsabilidade de fechar a volta passou inteira para o time.

## Duas tradições moram na mesma reunião
Quem conduz uma retrospectiva herda duas ideias de aprendizado que quase nunca são apresentadas juntas.

A **tradição da reflexão** diz que a experiência só ensina quem para e pensa sobre ela. John Carroll, Jenny Rudolph e Sachi Hatakenaka, do MIT, estudaram investigações de problemas em usinas nucleares e indústrias químicas e as descreveram assim: uma prática reflexiva fora da linha de produção, em que dar sentido, analisar e imaginar alternativas acontece longe da pressa do trabalho [@carroll2002, p. 5]. O produto é um entendimento novo.

A **tradição do experimento** diz que entender não chega. É preciso mudar algo de propósito e comparar. Em 1969, o psicólogo Donald Campbell pediu que governos tratassem suas reformas desse jeito: tentar um programa, descobrir se funcionou e então manter, copiar, modificar ou descartar [@campbell1969, p. 409]. Troque "governo" por "time" e a regra de decisão da aula já está lá: manter, ajustar ou desfazer. O produto é uma decisão com evidência.

| Pergunta | Tradição da reflexão | Tradição do experimento |
|---|---|---|
| De onde vem o aprendizado? | De pensar sobre o que se viveu | De mudar algo e comparar |
| O que ela teme? | A pressa, a defesa, o silêncio | O acaso, a torcida, a lembrança seletiva |
| Do que ela precisa? | Tempo e confiança | Medida, regra e data |
| Como ela falha? | Boa conversa sem consequência | Conta certa sobre a pergunta errada |
| O que fica depois? | Um jeito novo de ver | Uma decisão registrada |

Uma retrospectiva só de reflexão produz atas como as três que Cora leu. Uma retrospectiva só de experimento pode medir com capricho a mudança que ninguém pediu. O desenho desta aula encaixa as duas: a reflexão escolhe a pergunta, e o experimento cobra a resposta.

::: definicao Retrospectiva fechada
Uma retrospectiva é **fechada** quando deixa registrados cinco itens: um **fato** que descreve a situação atual com número; uma **mudança** que o time pode fazer; uma **previsão** do que o número fará; uma **regra** que diz, antes, o que leva a manter, ajustar ou desfazer; e uma **data** em que o time aplica a regra. Falta um item, e ela está **aberta**.
:::

A definição é da aula. Ela foi escrita para poder ser conferida por alguém que não estava na sala. Pegue a ata de ontem e procure os cinco itens: a resposta é sim ou não, sem discussão sobre o clima da conversa. Uma reunião aberta ainda pode ter valor, e a parte sobre o que dá errado volta a isso.

## Consertar e aprender são verbos diferentes
"O teste está lento, vamos dividir em dois grupos" conserta. "Por que nosso teste cresce sem que ninguém perceba?" aprende. Chris Argyris e Donald Schön chamaram o primeiro movimento de laço simples, que ajusta a ação para chegar à mesma meta, e o segundo de laço duplo, que põe em questão o que está por trás da meta. A aula [aula:scrum] apresenta a distinção; aqui interessa o que acontece com ela em uma sala com uma hora de relógio.

Carroll e colegas organizaram a diferença em duas orientações. A de **controle** procura a causa, cumpre a regra e quer o problema fora do caminho. A de **repensar** aceita ficar um tempo sem saber e desconfia dos próprios pressupostos [@carroll2002, p. 7 e 41]. Eles observam que a primeira tem vantagem de saída, porque os hábitos do setor e a cobrança a favorecem.

Dingsøyr e colegas encontraram esse desequilíbrio em um projeto grande na Noruega. Leram as atas de dez retrospectivas de dois times, com 109 assuntos e 36 ações. As ações eram pequenas melhorias, e o tempo curto não parecia favorecer o aprendizado profundo [@dingsoyr2018, p. 3-5]. Os autores sugerem reservar mais tempo. É sugestão deles, e o estudo não a testou.

Uma leitura possível, que é desta aula: o experimento pequeno é uma porta para a pergunta grande, desde que alguém a abra na data combinada. Quando a divisão em dois grupos rende só 1 minuto, o resultado diz que a explicação do time sobre a lentidão estava errada. É o momento barato de perguntar o que mais o time supõe sem ter medido.

## Os vizinhos com quem ela é confundida
| Conversa | O que a dispara | Pergunta central | Onde está no curso |
|---|---|---|---|
| Retrospectiva | O calendário | O que mudamos no nosso jeito? | Esta aula |
| Análise de incidente | Um incidente | Como o sistema permitiu isto? | [aula:posmortem] |
| Exercício de fracasso imaginado | O início de um plano | O que terá dado errado? | [aula:premortem] |
| Ciclo PDCA | Uma hipótese de melhoria | A mudança funcionou, e o que fazemos agora? | [aula:pdca] |
| A3 | Um problema que merece estudo | Qual é a causa, com que prova? | [aula:a3] |
| Revisão da sprint | O fim da sprint | O produto serve? | [aula:scrum] |

A confusão mais cara é com a análise de incidente. O incidente traz um fato forte, que ninguém discute, e por isso a energia aparece sozinha. A retrospectiva chega em uma segunda-feira qualquer, sem fato nenhum. Alguém precisa levá-lo. Foi o que Cora fez com as três atas.

# imagine
## O coral acerta no próximo ensaio e esconde quem escolhe a música
**Onde acerta.** O ensaio de quinta é igual ao anterior em quase tudo: mesmas vozes, mesma sala, mesma canção. Por isso a gravação da entrada pode ser comparada. Um time tem a mesma sorte quando muda uma coisa e deixa o resto quieto por duas semanas.

**Onde engana.** A entrada da segunda música acontece uma vez por ensaio e qualquer pessoa ouve o resultado na hora. O tempo de um teste automático varia todo dia por dezenas de motivos. No coral, uma quinta-feira boa já convence. No time, um dia bom não prova nada, e boa parte desta aula existe por causa dessa diferença.

**O que esconde.** A história diz que "a gente" combinou contar quatro tempos. Quem propôs? As contraltos, que entram depois e sempre se atrasam, falaram? Ou a regente falou, e o resto concordou? A decisão pode ser boa, medida e datada e ainda assim ter saído de uma voz só. Nenhum dos cinco itens da definição denuncia isso. É preciso olhar a sala.

# preveja
## A lembrança acerta alguns assuntos e erra outros
Quase todo time entra na sala convencido de que sabe como foi a quinzena. O melhor teste dessa crença vem do estudo citado na aula. Lehtinen e colegas tinham dois arquivos da mesma organização: o que os times escreveram em 37 retrospectivas, entre 2012 e 2014, e o que o sistema de tarefas registrou no mesmo período. Puderam comparar [@lehtinen2017, p. 2417 e 2441].

Sobre **defeitos**, a lembrança funcionou. Quando os times escreviam que havia muitos, a contagem estava subindo; quando diziam ter consertado muitos, estava caindo [@lehtinen2017, p. 2442-2443].

Sobre **estimativas**, falhou. Dois períodos com precisão parecida receberam comentários opostos: em um, "boas estimativas"; no outro, "o esforço estava errado". Em um deles, a mesma reunião registrou as duas frases [@lehtinen2017, p. 2441-2442].

Por que a diferença? Os autores mostram que o defeito é visível para quem trabalha com ele. A precisão de uma estimativa é uma relação entre dois números que quase ninguém calcula. Daí sai um critério prático, que é inferência desta aula: **confie na sala para o que se vê e leve o dado para o que se calcula.** Duração, proporção, tendência e comparação com o mês passado pertencem ao segundo grupo.

::: limite O que esse estudo permite dizer
É uma organização só, com cerca de 30 pessoas, em reuniões de uma hora com 3 a 5 participantes. Os pesquisadores não estavam na sala: leram o que foi escrito, e parte da conversa pode ter ficado de fora. Os próprios autores dizem que as quantidades não valem para outros lugares; as explicações, talvez [@lehtinen2017, p. 2415-2416 e 2446-2447].
:::

## A sala fala do que está perto
Outra previsão comum: a retrospectiva mostra os problemas mais importantes. Os números sugerem algo mais modesto. Das 879 frases registradas, 75% tratavam de planejamento da sprint, implementação e teste, o dia a dia do time. Vendas e requisitos, gestão e o trabalho da Product Owner, somados, ficaram perto de 13% [@lehtinen2017, p. 2427].

Os autores contrastam isso com a pesquisa sobre fracasso de projetos, que dá peso grande a fatores de fora do time [@lehtinen2017, p. 2431]. A retrospectiva enxerga bem o que está a um metro de distância. Isso não é defeito de quem participa. É o alcance do instrumento, e vale saber o alcance antes de usar o resultado como retrato da empresa.

Há também um desvio para o negativo. As frases positivas somaram 57% das negativas [@lehtinen2017, p. 2428]. A ausência de elogio, então, informa pouco sobre como as coisas vão.

## O que todos já sabem ocupa a reunião
Reúnem-se seis pessoas para juntar seis pontos de vista. A previsão natural é que cada uma traga o que só ela viu. A pesquisa mostra o contrário. Mesmer-Magnus e DeChurch reuniram 72 estudos, com 4.795 grupos, e confirmaram a tendência: grupos gastam mais tempo com a informação que todos já têm do que com a que só uma pessoa tem [@mesmer2009, p. 535 e 541].

O fenômeno tem uma causa aritmética. Se quatro pessoas viram o teste lento e uma só viu que a lentidão começa depois do almoço, há quatro chances de alguém citar o primeiro fato e uma de citar o segundo. A metanálise acrescenta um dado útil a quem conduz: partilhar informação exclusiva se associou mais ao bom desempenho quando a discussão tinha estrutura [@mesmer2009, p. 540]. Boa parte dos estudos usa tarefas de decisão montadas para a pesquisa, com resposta certa. Um time real tem história, hierarquia e perguntas sem gabarito.

Uma tradução para segunda-feira: antes de abrir a conversa, peça a cada pessoa que escreva em silêncio **um fato que acha que só ela notou**. A pergunta muda o que se procura na memória.

## A maior parte das ideias não funciona, inclusive as boas
Cinco propostas animaram a sala de Ravi. Quantas dariam certo? A intuição responde "quase todas, se fizermos direito".

A equipe de experimentação da Microsoft tinha um jeito de saber: dividia usuários ao acaso entre a versão nova e a antiga. O relato, de 2009, diz que cerca de um terço das ideias melhorou a medida que pretendia melhorar, um terço não fez diferença e um terço piorou [@kohavi2009, p. 7-8].

São mudanças em produtos, avaliadas por quem vendia internamente a prática de testar. Ninguém sabe se a proporção vale para mudanças no jeito de trabalhar. Fica como ponto de partida prudente: ao entrar na data de decisão, espere que "não funcionou" seja um resultado comum. Quem só aceita sucesso acaba fabricando sucesso.

# rodar
## Cinco promessas por reunião viram uma fila que ninguém vê
Bento perguntou como saber qual das cinco mudanças funcionou. Existe uma pergunta anterior: em que dia elas seriam feitas?

Os registros estudados por Lehtinen e colegas somam 180 ações em 37 reuniões [@lehtinen2017, p. 2427]. Dá 4,9 por encontro. No projeto norueguês, 36 ações em 10 atas, ou 3,6 [@dingsoyr2018, p. 3-4]. São times pequenos, em semanas cheias. Suponha que um deles consiga fazer de verdade **uma** melhoria por quinzena e prometa cinco.

Chame de $a$ as ações prometidas por reunião e de $c$ as concluídas. Depois de $n$ reuniões, a fila de promessas tem

$$ F(n) = n\,(a - c), \qquad a > c $$

Com $a = 5$ e $c = 1$, um ano de encontros quinzenais ($n = 26$) cria 130 promessas, conclui 26 e deixa 104 abertas. Se o time atendesse por ordem de chegada, a última promessa do ano sairia quatro anos depois, porque $104 / 26 = 4$. Ninguém atende por ordem de chegada. O que acontece é mais silencioso: cada reunião esquece a anterior e começa de novo.

```svg alt="Gráfico ao longo de 26 reuniões. A linha amarela das promessas sobe até 130, a linha verde das feitas sobe até 26, e a distância entre as duas é de 104" legenda="Conta do texto, com 5 promessas e 1 conclusão por reunião. A distância entre as linhas é a fila. Ela cresce em linha reta e não aparece em nenhuma ata isolada."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M50 30V200H310" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><path d="M50 200L300 40V168Z" fill="#facc15" fill-opacity=".12"/><path d="M50 200L300 40" fill="none" stroke="#facc15" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" /><path d="M50 200L300 168" fill="none" stroke="#34d399" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" /><path d="M312 44V164" fill="none" stroke="#a9b7c6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="4 5"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M50 200L300 40"/></circle><text x="262" y="48" font-size="15" fill="#facc15" text-anchor="end" font-weight="700">prometidas: 130</text><text x="306" y="188" font-size="15" fill="#34d399" text-anchor="start" font-weight="700">feitas: 26</text><text x="322" y="102" font-size="15" fill="#e6edf3" text-anchor="start" font-weight="700">104</text><text x="322" y="122" font-size="15" fill="#a9b7c6" text-anchor="start">abertas</text><text x="50" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="300" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">26</text><text x="175" y="220" font-size="15" fill="#a9b7c6" text-anchor="middle">reuniões</text><text x="200" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">Cada reunião acrescenta quatro à fila.</text></svg>
```

A conta tem uma consequência que contraria a boa vontade. Dedicar mais esforço e chegar a $c = 2$ não resolve: a fila ainda cresce três por reunião. Prometer menos resolve na mesma tarde. **O número de ações por reunião deve ser menor ou igual ao número que o time concluiu desde a última.** É a mesma lógica do limite de trabalho em andamento, de [aula:wip], aplicada à própria melhoria.

O estudo de 37 reuniões traz um detalhe que ajuda a entender por que essa fila fica invisível: as atas anteriores não eram usadas como entrada da reunião seguinte [@lehtinen2017, p. 2417]. O gesto de Cora, abrir com as três atas, faltava ali.

## Duas mudanças ao mesmo tempo não podem ser separadas
A objeção de Bento pode ser provada. Suponha que o tempo do teste seja uma base mais o efeito de cada mudança em vigor.

::: teorema Mudanças que entram juntas não se distinguem
Seja $y = \mu + \sum_{i=1}^{k} \beta_i x_i + \varepsilon$, em que $x_i$ vale 0 antes e 1 depois da mudança $i$. Se as $k$ mudanças entram no mesmo dia e nenhuma é retirada, os dados determinam no máximo $\mu$ e a soma $\beta_1 + \dots + \beta_k$. Com $k \ge 2$, nenhum efeito individual pode ser recuperado.
:::

::: demonstracao
Antes da data, todos os $x_i$ valem 0 e a média esperada é $\mu$. Depois, todos valem 1 e a média esperada é $\mu + S$, com $S = \sum \beta_i$. Todo dado observado depende dos efeitos somente por meio de $S$. Tome $\beta_1' = \beta_1 + t$ e $\beta_2' = \beta_2 - t$, para qualquer $t$. A soma não muda, a distribuição dos dados também não. Logo, infinitas combinações de efeitos explicam os mesmos números, e nenhuma quantidade de dias escolhe entre elas.
:::

Repare na última frase. Medir por mais tempo não ajuda. Ravi poderia anotar os minutos por um ano e ainda não saberia se o mérito foi da máquina nova ou dos testes apagados. Um efeito bom pode, inclusive, estar escondendo um ruim.

A saída é mudar uma coisa por vez, ou introduzir as mudanças em datas diferentes. Há uma exceção honesta: quando a dor é grande e o porquê não interessa agora, junte tudo, melhore e aceite não saber. Escreva isso na ata, para ninguém contar depois que foi a máquina.

## Votar escolhe o assunto mais visto, e não o que mais custa
Se só cabe um assunto, alguém precisa escolher. O costume é a votação: cada pessoa cola duas ou três bolinhas. É rápida, dá voz a todos por igual e tem um ponto cego. A pessoa vota no que lembra, e já vimos que lembrança e tamanho são coisas diferentes.

No estudo das 37 reuniões, a falta de experiência com o sistema recebeu muitos votos, foi pouco discutida e quase não gerou ação [@lehtinen2017, p. 2427]. O voto disse "importa", e a conversa não soube o que fazer com isso.

Uma tabela de dez minutos junta o que o voto mostra com o que ele esconde. Os números são inventados.

| Assunto | Votos | Horas perdidas por semana | O time muda sozinho? |
|---|---|---|---|
| Teste lento: 6 rodadas de 18 min por dia | 7 | 9 | Sim |
| Reunião longa: 6 pessoas, 2 vezes, 30 min a mais | 3 | 6 | Sim |
| Espera por ambiente, 2 pessoas paradas um dia | 2 | 16 | Não |

O assunto menos votado é o que mais custa, talvez porque só duas pessoas passem por ele. E o time não consegue resolvê-lo sozinho. A tabela não decide por ninguém. Ela separa duas decisões que a votação mistura: **o que experimentar aqui** (o teste) e **o que levar para fora** (a espera). As duas podem andar juntas, porque o pedido para fora ocupa uma pessoa por meia hora, e não o time por quinze dias.

## A data funciona melhor com um gatilho do que com um prazo
"Vamos dividir os testes até o dia 25" parece um compromisso firme. A psicologia da ação tem um jeito melhor de escrever a mesma frase.

Peter Gollwitzer distingue a intenção de chegar a uma meta da **intenção de implementação**, um plano no formato "quando acontecer X, farei Y". Uma metanálise de 94 estudos, com mais de 8 mil participantes, comparou os dois. Quem fez o plano com gatilho atingiu mais a meta do que quem só tinha a intenção: diferença de 0,65 desvio-padrão [@parksstamm2009, p. 365]. Em um dos estudos, sobre oportunidades que duram pouco, 70% aproveitaram a chance, contra 33% de quem tinha só a meta [@parksstamm2009, p. 369].

| Meta | Plano com gatilho |
|---|---|
| Medir o tempo do teste | Quando a rodada das 10h terminar, Bento anota os minutos no quadro |
| Dividir os testes | Na terça, às 14h, Lígia e Ravi abrem os dois grupos |
| Rever o resultado | Na segunda, 25 de janeiro, a reunião começa pela tabela |

Funciona em grupo? Thürmer, Wieber e Gollwitzer testaram. Trios que planejaram na forma "nós", e também os que planejaram na forma "eu", foram melhor que os grupos de comparação em uma tarefa de persistência física. A forma "nós" dependia da conversa: quando a comunicação foi atrapalhada, o ganho sumiu [@thurmer2017]. A tarefa era segurar uma bola pesada. A distância até um time de software é grande, e vale tratar o resultado como pista.

::: limite O plano com gatilho cobra um preço
Quem amarra a ação a uma situação enxerga menos as outras. Em um experimento, participantes com plano acharam melhor os sinais previstos e **pior** os sinais equivalentes que não estavam no plano [@parksstamm2009, p. 371]. Traduzindo: um time com data e regra pode passar duas semanas ao lado de uma solução melhor sem notar. Deixe uma linha na ficha para "o que vimos e não procurávamos". O efeito também depende de querer a meta de verdade [@parksstamm2009, p. 364]; plano para agradar a chefia não herda esses números.
:::

## Quantos dias são suficientes para ver a diferença?
A primeira passada diz que cinco dias são poucos para ter certeza. Dá para dizer quanto falta. Se os minutos variam em torno da média com desvio-padrão $s$, e você quer detectar uma queda de $d$ minutos com 80% de chance, aceitando 5% de alarme falso, o número aproximado de dias **em cada período** é

$$ n \approx 2 \left( \frac{(1{,}96 + 0{,}84)\, s}{d} \right)^2 $$

Nas listas da aula, o desvio-padrão é 2,8 minutos. Com $s = 2{,}5$, valor redondo:

| Queda que interessa | Dias antes e dias depois |
|---|---|
| 1 minuto | 99 |
| 2 minutos | 25 |
| 4 minutos | 7 |
| 8 minutos | 2 |

A última linha é otimista, porque a fórmula é uma aproximação e funciona mal com tão poucos dias. A leitura geral se mantém. O time de Cora queria ir de 18 para 10, uma queda de 8 minutos. Duas semanas dão conta. Para descobrir se o ganho foi de 1 minuto, seriam quase cinco meses de dias úteis em cada lado.

A regra prática que sai daí parece estranha e é libertadora: **escolha experimentos cujo efeito esperado seja grande perto da variação de todo dia.** O time pequeno não tem como enxergar ganho pequeno. Se a melhoria esperada é de 5%, ou ela é boa por outro motivo, e aí não precisa de teste, ou não vale a quinzena. A diferença entre variação comum e sinal é o assunto de [aula:controle].

::: experimento Meça a sua própria variação antes de prometer
Escolha um número que já existe: tempo de teste, horas até a primeira revisão, minutos de reunião. Anote dez dias sem mudar nada. Calcule o maior menos o menor. Se a melhoria que você imagina for menor que metade desse intervalo, troque de medida ou de ideia. O critério da metade é uma régua de bolso desta aula, e não um teste.
:::

## A ficha de um experimento cabe em meia página
Estes são os cinco itens da definição, preenchidos para o caso do time de Cora. As linhas em itálico foram acrescentadas pela aula.

| Item | Preenchido |
|---|---|
| Fato | Em 5 dias, a rodada levou de 12 a 19 minutos; a do meio, 18 |
| Mudança | Dividir os testes em dois grupos que rodam ao mesmo tempo |
| *Por que deve funcionar* | Achamos que o tempo se espalha por igual entre os testes |
| Previsão | A mediana de 10 dias úteis cai para 10 minutos ou menos |
| *O que não pode piorar* | Falhas que passam sem ser vistas: hoje, 1 por quinzena |
| Regra | Até 10 e sem mais falhas: manter. Até 10 com mais falhas: ajustar. Acima de 10: desfazer |
| Data | 25 de janeiro, primeiro item da pauta; Cora traz a tabela |
| *O que vimos e não procurávamos* | Em branco até o dia 25 |

A linha mais valiosa é a terceira. "Achamos que o tempo se espalha por igual" é uma crença sobre o sistema, e a medida de 17 minutos a derruba. Sem essa linha, o time descobre que a mudança falhou. Com ela, descobre **por quê**: alguns poucos testes concentram o tempo, e dividi-los em dois grupos não os encurta. O próximo experimento já nasce mais esperto.

## A hora da reunião paga a si mesma, se uma mudança por ano der certo
Quatro pessoas, uma hora, 26 vezes por ano: 104 horas. É o preço mínimo, sem preparo. Agora suponha que um único experimento do ano corte 8 minutos de cada rodada, que o time faça 6 rodadas por dia útil e que uma pessoa espere em cada uma. Em 220 dias, são 176 horas devolvidas.

A conta é ilustrativa, e serve para trocar a pergunta. "A retrospectiva vale a pena?" não tem resposta. "Qual foi a última mudança que ela produziu, e quanto devolveu?" tem. Se ninguém lembra de nenhuma, o time paga 104 horas por ano por uma conversa. Pode ser uma boa conversa. Convém saber que é isso que está comprando.

# linhas
## Um assunto volta por três motivos, e cada um pede outra resposta
As três atas de Cora mostram repetição. A primeira passada conclui, com razão, que falar pela quarta vez não ajuda. Falta perguntar por que o assunto volta, já que a resposta muda o que fazer.

No estudo de três anos, 43 frases apareceram mais de uma vez, e dez delas voltaram em mais de um décimo das reuniões. Os times criaram ações para esses temas: 19% de todas as ações. Mesmo assim, os temas continuaram voltando [@lehtinen2017, p. 2437]. Lehtinen e colegas propõem três tipos [@lehtinen2017, p. 2440-2441]:

1. **O bode expiatório simples.** O time aponta uma causa pequena para esconder, sem querer, uma grande. "A especificação veio incompleta" se repetia; por trás havia falta de conversa entre quem conhece o cliente e quem programa. Um modelo novo de especificação não resolveria.
2. **O problema sem solução.** Estimativas nunca ficam exatas. Os times inventaram 15 ações para melhorá-las, e a precisão não mudou. A saída é parar de tentar e mudar o que depende da estimativa.
3. **O que volta por natureza.** Defeitos surgem sempre. O tema sumiu depois que a organização investiu em teste e conserto. A saída é cuidar da causa que faz o volume crescer.

| Sinal na ata | Tipo provável | Próximo passo |
|---|---|---|
| A mesma causa, simples, e várias ações já feitas | Bode expiatório | Perguntar "se isso estivesse perfeito, o que ainda doeria?" |
| Ações diferentes toda vez, e a medida parada | Sem solução no alcance do time | Aceitar a variação e proteger o plano |
| Vai e volta junto com uma contagem | Recorrência natural | Atacar o que alimenta a contagem |
| Nenhuma ação registrada | Ninguém tentou | Um experimento, com data |

A última linha é da aula, e é o caso de Cora: ninguém lembrava de ter feito nada. Antes de diagnosticar complexidade, confira se houve tentativa.

O número 15 vem da tabela em que os autores listam as ações sobre esforço mal estimado [@lehtinen2017, p. 2439]. Vale ver o conteúdo delas: "somar pontos de 10 sprints", "ter requisitos mais claros", "quem conhece a área conta o trabalho necessário". Quase nenhuma diz quem, quando ou como saberão. São parentes próximas de "vamos melhorar isso".

## Nem toda ação tem a mesma força
Troque "dividir os testes" por "lembrar todo mundo de escrever testes rápidos". As duas cabem na ata com dono e data. Uma muda o sistema; a outra pede que as pessoas se lembrem.

A área da saúde estudou essa diferença. Hibbert e colegas analisaram todas as 227 investigações de eventos graves da rede pública do estado de Vitória, na Austrália, entre 2010 e 2015. Classificaram as 1.137 recomendações com um critério do departamento de veteranos dos Estados Unidos, que chama de forte a ação com mais chance de funcionar e durar. Resultado: 8% fortes, 44% médias, 48% fracas. As mais comuns eram rever uma norma ou documento e dar treinamento. Em 72% das investigações, não havia nenhuma forte [@hibbert2018].

São hospitais, investigando eventos graves, com equipe dedicada. Se ali quase metade das ações era fraca, uma reunião de uma hora não deve esperar resultado melhor sem fazer esforço para isso. A escada abaixo adapta a ideia para um time de software. Os degraus são da aula.

```svg alt="Escada de quatro degraus. De baixo para cima: lembrar as pessoas, escrever a regra, deixar o certo como padrão e impedir que o erro passe" legenda="Leia de baixo para cima. Quanto mais alto, menos a mudança depende da memória de alguém. O degrau de cima custa mais e, por isso, merece o experimento."
<svg viewBox="0 0 400 320" font-family="system-ui"><rect width="400" height="320" fill="#0f1419"/><rect x="14" y="232" width="372" height="50" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="28" y="253" font-size="16" fill="#fb8b8b" text-anchor="start" font-weight="700">1. Lembrar as pessoas</text><text x="28" y="273" font-size="15" fill="#b9c5d2" text-anchor="start">“escrevam testes rápidos”</text><rect x="48" y="176" width="338" height="50" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="62" y="197" font-size="16" fill="#facc15" text-anchor="start" font-weight="700">2. Escrever a regra</text><text x="62" y="217" font-size="15" fill="#b9c5d2" text-anchor="start">limite de 2 s por teste, no guia</text><rect x="82" y="120" width="304" height="50" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2.5"/><text x="96" y="141" font-size="16" fill="#6aaeff" text-anchor="start" font-weight="700">3. O certo é o padrão</text><text x="96" y="161" font-size="15" fill="#b9c5d2" text-anchor="start">o modelo de teste já vem rápido</text><rect x="116" y="64" width="270" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="130" y="85" font-size="16" fill="#34d399" text-anchor="start" font-weight="700">4. O erro não passa</text><text x="130" y="105" font-size="15" fill="#b9c5d2" text-anchor="start">teste acima de 2 s é recusado</text><text x="200" y="30" font-size="15" fill="#a9b7c6" text-anchor="middle">mais força, mais custo</text><text x="200" y="306" font-size="15" fill="#a9b7c6" text-anchor="middle">menos força, depende da memória</text></svg>
```

Use a escada como pergunta e não como lei. Um lembrete pode ser o certo quando o problema vai durar uma semana. Uma trava automática pode impedir o erro e criar outro, como alguém que desliga a trava. O ponto é não parar no primeiro degrau por hábito, e a aula [aula:poka] leva a ideia adiante.

## A regra escrita antes protege contra três tentações
Por que combinar a regra **antes** de olhar o número? Porque depois existem três jeitos de concluir que deu certo.

**Escolher o dia.** É a ata do "de 18 para 11". Vale para a semana, para o tipo de teste e para a pessoa que mediu.

**Escolher a medida.** O tempo não caiu, mas "o pessoal está mais animado". Pode ser verdade e pode importar. Não era a pergunta.

**Escolher a hora de parar.** Esta é a mais discreta. Alguém olha a tabela todo dia e anuncia o sucesso na primeira manhã em que a conta fecha. Simulamos o caso: nenhum efeito real, minutos variando com desvio-padrão de 2,5, cinco dias antes e até dez depois, sucesso definido como queda média de 2 minutos ou mais. Quem espera os dez dias e olha uma vez se engana em 7% das vezes. Quem olha todo dia e para quando gosta do que vê se engana em 34%.

$$ \Pr[\text{engano} \mid \text{uma olhada}] \approx 0{,}07 \qquad \Pr[\text{engano} \mid \text{olhar até dar certo}] \approx 0{,}34 $$

Os dados são os mesmos, e o erro é quase cinco vezes maior. A data na agenda tem, então, uma função estatística além da social. Ela fixa quando se olha.

::: exemplo Interromper antes continua permitido, para o lado certo
Se os testes em dois grupos derrubarem o site no terceiro dia, ninguém espera o dia 25. A regra precisa ter duas portas: uma de **dano**, que pode ser usada a qualquer momento, e uma de **sucesso**, que só abre na data. Escreva as duas. A assimetria é proposital: parar por dano protege pessoas; parar por sucesso protege a torcida.
:::

## Quanto vale um "funcionou"?
Junte duas peças: a maior parte das ideias não melhora nada, e toda medida se engana às vezes. Suponha, com a proporção relatada pela Microsoft, que um terço das ideias corte 4 minutos, um terço não mude nada e um terço acrescente 4. O time declara sucesso quando a média cai 2 minutos ou mais. Repetimos a simulação para três jeitos de medir.

| Como o time mede | Ideia boa aprovada | Ideia neutra aprovada | Ideia ruim aprovada | Dos "funcionou", quantos eram bons |
|---|---|---|---|---|
| Um dia contra um dia | 71% | 29% | 5% | 68% |
| Cinco contra cinco | 90% | 10% | 0% | 89% |
| Dez contra dez | 96% | 3% | 0% | 97% |

Com um dia de cada lado, quase um em cada três sucessos comemorados é falso. O time guarda a mudança, ensina aos colegas e passa a carregar uma prática que não faz nada. Um ano disso explica boa parte dos rituais que ninguém sabe justificar. Esta última frase é interpretação da aula, e a tabela depende dos números supostos. Refaça com os seus.

## A data também é uma porta de saída
Marcar o dia da decisão ajuda a começar. Ajuda ainda mais a **terminar**. Quem propôs a mudança se apega a ela, e desistir parece admitir erro. A psicologia chama isso de escalada do compromisso: continuar investindo quando os sinais já são ruins.

Barrett e colegas entrevistaram 24 gestores escolares dos Estados Unidos sobre programas que não davam resultado. O programa quase nunca levava a culpa. A culpa era da aplicação, da liderança ou da própria medida [@barrett2023]. Qualquer pessoa que já ouviu "não funcionou porque não fizemos direito" reconhece a cena. Às vezes a frase é verdadeira. Por isso ela precisa ser respondida antes: a ficha diz o que conta como ter feito direito.

Wieber, Thürmer e Gollwitzer levaram o problema ao laboratório. Grupos de três decidiam, em três rodadas, quanto investir em uma creche fictícia, com notícias cada vez piores. Metade combinou antes: "quando formos decidir, vamos julgar como observadores de fora, sem responsabilidade pelas decisões passadas". Esses grupos reduziram o investimento. Os que tinham só a meta de decidir bem mantiveram o valor [@wieber2012, p. 284-285].

A frase cabe em uma ata. Na data, alguém que não propôs a mudança lê o resultado em voz alta e pergunta: "se não tivéssemos feito isto, começaríamos hoje?".

## O que sai do alcance do time precisa de outra porta
No projeto norueguês, só 6 das 36 ações tratavam do projeto como um todo ou de outros times [@dingsoyr2018, p. 4]. Não é difícil entender. Agir ali exige pedir, e pedir depende de alguém ouvir.

O estudo das usinas mostra o que acontece depois do pedido. Carroll e colegas compararam 27 investigações feitas por equipes com o que as próprias equipes e as gestoras e gestores disseram delas. Os dois lados achavam os relatórios bons, e quase nunca os **mesmos** relatórios: a correlação entre as notas foi de 0,18, fraca demais para se distinguir do acaso [@carroll2002, p. 15]. As equipes valorizavam o que ensinava algo geral. A gestão valorizava o que trazia ação eficaz, e reclamava de listas longas.

Um relatório da usina mais bem avaliada conta uma negociação às claras. A equipe fez mais de vinte recomendações. A gestão discutiu custo e benefício de cada uma e ficou com seis. Quatro foram executadas [@carroll2002, p. 16]. À primeira vista, é desperdício. O texto a trata como exemplo a seguir, porque as recusas foram escritas, com motivo.

Da comparação saem quatro linhas para um pedido que sobe:

1. **O fato, com número e período.** "Em 6 semanas, esperamos em média 4 dias pela liberação do ambiente."
2. **Um pedido só.** O mais importante, e não os sete.
3. **O que já fizemos por conta própria.** Mostra que o problema não foi empurrado.
4. **A data em que voltamos a falar, com qualquer resposta.** Inclusive "não", e o porquê.

::: exemplo Preenchido
"Em seis semanas, medimos 4 dias de espera, em média, por ambiente de teste. Pedimos que o time de plataforma aceite nosso pedido por formulário, sem reunião. Já reduzimos de três ambientes para dois. No dia 8 de fevereiro voltamos ao assunto com você, seja qual for a resposta." O caso é fictício.
:::

Quem recebe tem uma obrigação em troca: responder até a data. Um "não" explicado encerra o assunto com dignidade. O silêncio faz o tema voltar na quarta ata.

# quebre
## Os dez números da ata não distinguem melhora de acaso
A primeira passada trocou "de 18 para 11" por "de 18 para 17". Falta a pergunta incômoda: e esse 1 minuto, existe?

Há um jeito de responder que dispensa fórmula. Se a mudança não fez nada, os dez números são dez dias comuns, e o rótulo "antes" ou "depois" foi colado ao acaso. Existem 252 maneiras de escolher quais cinco dias seriam os de "antes". Calculamos a diferença entre as medianas em todas elas. Em 72, a queda foi de 1 minuto ou mais. Ou seja: em 29% das arrumações ao acaso, o time veria uma melhora igual ou maior que a que comemorou. Com médias em lugar de medianas, são 67 em 252, ou 27%.

Esse procedimento se chama **teste de permutação**. Ele não diz que a mudança é inútil. Diz que estes dados não a separam do acaso.

Compare com o desafio da primeira passada. A reorganização dos testes levou os tempos a 11, 10, 9, 12 e 10. Contra os mesmos cinco dias de antes, só 2 das 252 arrumações dão uma queda tão grande, menos de 1%. Aí a conversa muda. Cinco dias bastaram porque o efeito era grande, como a tabela de dias previa.

::: limite O teste supõe que os dias são trocáveis
Se o antes foi em semana de fechamento e o depois em semana de feriado, os dias não são comparáveis, e nenhuma conta corrige isso. O teste cuida do acaso. As outras explicações continuam de pé.
:::

## O pior mês sempre melhora depois
Existe um erro mais traiçoeiro que o do dia bom, porque ele acontece com quem mede direito. Times escolhem o que discutir **quando dói**. E a dor chega ao topo justamente quando o número está fora do normal.

Campbell contou o caso clássico. Em 1955, as mortes no trânsito do estado de Connecticut chegaram a 324, um recorde. O governo endureceu a fiscalização da velocidade. No ano seguinte foram 284. O governador anunciou 40 vidas salvas, queda de 12,3%, e declarou que o programa valia a pena [@campbell1969, p. 412].

Campbell pôs os dois anos ao lado dos outros. A série subia e descia bastante antes de qualquer programa, e a queda de 1956 era pouco maior que outras quedas sem programa nenhum. Mais importante: a fiscalização veio **depois do pior ano**. Um ano escolhido por ser extremo tende a ser seguido por um ano mais comum, haja programa ou não [@campbell1969, p. 413-414]. O nome disso é **regressão à média**. O autor não concluiu que a medida foi inútil. No balanço, viu algum benefício, e notou que depois dela a série parou de subir. Concluiu que o anúncio não provava o que dizia.

Agora faça a conta para um time. O tempo do teste varia em torno de 18 minutos, com desvio-padrão de 2,5, e nada muda. Depois de seis quinzenas, o time age sobre a pior. Na quinzena seguinte, o número cai em média 3,2 minutos, e cai em 86% das vezes. A chance vem de um argumento simples: entre sete quinzenas iguais, a última só supera todas as anteriores em uma de cada sete.

```svg alt="Oito pontos de tempo por quinzena oscilam em torno de uma linha de 18 minutos. O sexto ponto é o mais alto; logo depois o time age, e o sétimo desce para perto da média" legenda="Desenho ilustrativo, sem dados medidos. A linha amarela marca o dia em que o time decidiu agir, depois do pior ponto. A descida seguinte aconteceria de qualquer jeito. Compare com a linha tracejada da média, e não com o pico."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><path d="M30 24V200H388" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><path d="M30 122H388" fill="none" stroke="#6aaeff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="8 6"/><path d="M50 122L94 138L138 112L182 142L226 118L270 58L314 126L358 110" fill="none" stroke="#475569" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><circle cx="50" cy="122" r="7" fill="#f472b6"/><circle cx="94" cy="138" r="7" fill="#f472b6"/><circle cx="138" cy="112" r="7" fill="#f472b6"/><circle cx="182" cy="142" r="7" fill="#f472b6"/><circle cx="226" cy="118" r="7" fill="#f472b6"/><circle cx="270" cy="58" r="7" fill="#fb8b8b"/><circle cx="314" cy="126" r="7" fill="#f472b6"/><circle cx="358" cy="110" r="7" fill="#f472b6"/><path d="M292 200V72" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="4 5"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M270 58L314 126"/></circle><text x="258" y="40" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">o pior até aqui</text><text x="300" y="190" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">o time age</text><text x="36" y="162" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">média: 18 min</text><text x="300" y="162" font-size="15" fill="#f472b6" text-anchor="start" font-weight="700">“funcionou!”</text><text x="200" y="222" font-size="15" fill="#a9b7c6" text-anchor="middle">quinzenas</text><text x="200" y="248" font-size="15" fill="#e6edf3" text-anchor="middle">Nada mudou, e o número desceu sozinho.</text></svg>
```

Isso tem uma consequência desconfortável. **Uma retrospectiva que escolhe o assunto pela dor da semana vai parecer funcionar em quase todas as vezes, mesmo sem fazer nada.** O time aprende uma lição falsa sobre o próprio método.

Três defesas, em ordem de custo:

1. Compare com a média de vários períodos, e nunca com o pior deles.
2. Prefira assuntos crônicos. Campbell dá o mesmo conselho a quem governa: trabalhar em problemas persistentes, em vez de reagir ao pico do momento [@campbell1969, p. 414]. Cora fez isso sem saber, ao escolher o que apareceu três vezes.
3. Espere uma quinzena antes de agir, se a dor permitir. Se o número voltar sozinho, você economizou o experimento.

## Mais sete explicações para o seu sucesso
O acaso e a regressão são duas das nove ameaças que Campbell listou contra a conclusão de que "foi a mudança" [@campbell1969, p. 411]. As outras também visitam times de software. Os exemplos são da aula.

| Ameaça | Como aparece no time | Como checar |
|---|---|---|
| História | Na mesma semana, trocaram a rede do escritório | Perguntar "o que mais mudou?" e anotar |
| Amadurecimento | Quem entrou há dois meses ficou mais rápido | Olhar a tendência de antes |
| Efeito de medir | Todos capricham porque Bento está anotando | Medir por mais tempo, sem anúncio de meta |
| Régua trocada | O relógio passou a contar da fila, e não do início | Não mudar a medida junto com o processo |
| Seleção | O grupo que aceitou testar era o mais organizado | Alternar quem começa |
| Perda | Os testes que travavam foram removidos da conta | Contar também o que saiu |
| Seleção com amadurecimento | O grupo voluntário também aprende mais depressa | Dar a vez ao outro grupo depois |

Você não precisa eliminar as nove. Campbell é explícito: uma alternativa só derruba a conclusão se for **plausível** naquele caso [@campbell1969, p. 411]. Dez minutos com esta tabela, na data de decisão, são suficientes para achar a que importa.

## Duas semanas punem as mudanças que mais valem
Agora uma crítica à própria regra desta aula. Um experimento de duas semanas favorece o que dá resultado em duas semanas.

Nelson Repenning e John Sterman, do MIT, estudaram mais de uma dezena de programas de melhoria em empresas de vários setores. Encontraram um padrão com duas curvas. Trabalhar mais e pular a manutenção melhora o número já, e o piora depois. Investir na capacidade piora o número já, porque tira horas da entrega, e o melhora depois. Quem decide olhando só o começo escolhe sempre o primeiro caminho, e fica preso nele. Eles chamam isso de **armadilha da capacidade** [@repenning2001, p. 65 e 73-74].

```svg alt="Duas curvas saem do mesmo ponto. A vermelha sobe e depois cai abaixo do início. A verde cai e depois sobe acima do início. Uma linha vertical marca a segunda semana, onde a vermelha está mais alta" legenda="Mais alto é melhor. Desenho das duas dinâmicas descritas por Repenning e Sterman, sem escala. Na segunda semana, o atalho ganha. A data de decisão precisa cair depois do cruzamento, ou a regra precisa olhar outra medida."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M40 24V210H388" fill="none" stroke="#64748b" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" /><path d="M40 120H388" fill="none" stroke="#475569" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="4 6"/><path d="M40 120C80 60 120 60 170 100S290 180 384 186" fill="none" stroke="#fb8b8b" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" /><path d="M40 120C80 176 130 170 176 130S300 50 384 44" fill="none" stroke="#34d399" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" /><path d="M96 34V210" fill="none" stroke="#facc15" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="4 5"/><circle class="pulso" r="6" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M40 120C80 176 130 170 176 130S300 50 384 44"/></circle><text x="102" y="38" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">semana 2</text><text x="384" y="172" font-size="15" fill="#fb8b8b" text-anchor="end" font-weight="700">atalho</text><text x="330" y="34" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">investir na causa</text><text x="214" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">tempo</text><text x="200" y="256" font-size="15" fill="#e6edf3" text-anchor="middle">Na semana 2, o atalho parece melhor.</text></svg>
```

O caso da refinaria de Lima, em Ohio, dá a dimensão. Nos seis primeiros meses do programa de manutenção preventiva, os custos **subiram 30%**. Uma regra "desfazer se piorar em duas semanas" teria encerrado tudo. A gestão tinha simulado a queda antes, em um jogo, e aguentou. Anos depois, as bombas falhavam a cada 58 meses em vez de 12, e a refinaria, que ia ser fechada, foi vendida e continuou aberta [@repenning2001, p. 85-86]. Os números vêm em boa parte de quem conduziu o programa, e não há como saber o que teria acontecido sem ele. O artigo também cita uma equipe que resolveu em duas semanas, com 5 mil dólares, um desperdício que conhecia havia oito anos [@repenning2001, p. 86].

As duas histórias da mesma refinaria pedem regras diferentes.

| A mudança é do tipo | Exemplo | Regra |
|---|---|---|
| Efeito rápido e visível | Dividir a execução dos testes | Resultado em 2 semanas |
| Piora antes de melhorar | Reescrever os testes lentos, treinar em dupla | Em 2 semanas, olhar se **foi feito** e se algo quebrou; resultado em 3 meses |
| Efeito difuso | Mudar como o time discorda | Relato e observação; não fingir que há número |

Na segunda linha, escreva a piora esperada junto com a previsão: "a entrega vai cair por um mês". Uma queda anunciada é um dado. Uma queda sem aviso é um susto, e susto encerra projeto.

## A pesquisa sobre conversar depois do trabalho é forte, e não é sobre você
O argumento mais usado a favor da retrospectiva vem de outra área. Em times militares, equipes de saúde e treinamento, revisar a ação logo depois dela melhora o desempenho. A aula cita a metanálise de Tannenbaum e Cerasoli, com 46 amostras e efeito médio de 0,67 desvio-padrão [@tannenbaum2012]. A aula [aula:scrum] discute esse trabalho. Uma síntese mais nova e maior chegou a um número parecido.

Keiser e Arthur reuniram 61 estudos, com 915 times e 3.499 pessoas, e acharam efeito de 0,79. Duas características ajudaram de forma consistente: a conversa estar alinhada com quem se quer desenvolver, o indivíduo ou o time; e haver **registro objetivo** do desempenho. Conversas conduzidas pelo próprio time foram eficazes quando voltadas ao time e apoiadas em registro objetivo. Mais estrutura ajudou entre militares, e não fez diferença clara na saúde [@keiser2021].

Leia o que esse resultado sustenta e o que não sustenta. Ele apoia levar dados e deixar o time conduzir. Ele fala de treinamento, com uma tarefa que se repete e um desempenho que se mede. A quinzena de um time de software tem tarefa que muda e resultado que demora. Dingsøyr e colegas escreveram em 2018 que não conheciam estudos sobre o efeito de aprendizado das retrospectivas, e que não puderam saber quantas das 36 ações foram feitas [@dingsoyr2018, p. 2 e 4]. Nesta busca, também não encontramos um experimento controlado que meça se times que fazem retrospectiva entregam melhor que times que não fazem.

É um vazio notável para uma prática tão difundida. Use a evidência pelo que ela é: um bom motivo para tentar, e nenhum motivo para tornar obrigatório.

## Duas organizações que já sabiam
O estudo de Carroll e colegas traz dois casos industriais que parecem distantes e são a versão grande das atas de Cora.

**O aquecedor.** Em uma petroquímica, um aquecedor explodiu e pegou fogo, com prejuízo de 16 milhões de dólares. A equipe que investigou encontrou três mudanças feitas por áreas diferentes, cada uma razoável sozinha. Uma delas: a manutenção tinha trocado o processo de limpeza dos tubos, supôs que o novo funcionava tão bem quanto o antigo, e **ninguém conferiu**. O resíduo se acumulou, o metal esquentou acima do sensor, e o tubo rompeu [@carroll2002, p. 18-20].

É a ficha sem a linha da medida e sem a data. A melhoria foi implantada e dada por boa no mesmo dia. A equipe recomendou que toda mudança de processo passasse a registrar contexto e efeitos colaterais. Seis meses depois, uma pessoa dizia que a prática era para valer. Outra dizia que era só conversa [@carroll2002, p. 19].

**A usina.** Em 1996, o regulador nuclear dos Estados Unidos mandou manter fechadas as três unidades da usina de Millstone até que ela provasse ter um ambiente em que se pudesse falar de segurança. A revisão oficial registrou que cada problema encontrado já tinha sido apontado antes à gestão, e continuava lá [@carroll2002, p. 21]. As pessoas falavam, os registros existiam, e quem insistia era tratado como incômodo.

A virada levou mais de dois anos. Entre as medidas estavam um canal confidencial, um painel de empregados com acesso direto ao topo e a revisão de toda punição por um grupo com observador dos trabalhadores. A nova direção também voltou atrás em público quando se mostrou que dois afastamentos tinham sido indevidos [@carroll2002, p. 22-23].

A comparação com uma retrospectiva tem limite: ali havia regulador, imprensa e risco de vida. O que se aproveita é a ordem das coisas. **Um assunto que volta pela quarta vez nem sempre pede método. Às vezes pede que alguém com poder responda.** Nenhuma ficha substitui isso. O primeiro autor assessorava o conselho da usina [@carroll2002, p. 6], o que explica o acesso e pede leitura atenta.

## A queixa atrapalha a reunião, e também é informação
Lehmann-Willenbrock, Allen e Kauffeld filmaram 59 reuniões de equipe em 19 empresas alemãs e classificaram cada fala. Em uma hora típica havia 11 falas proativas, como planejar uma ação ou assumir uma tarefa, e 54 na direção contrária, como reclamar ou negar responsabilidade [@lehmann2013, p. 373 e 381-382]. Um estudo anterior, com 92 reuniões, ligou conversas funcionais, como resolver problemas e planejar ações, a melhores resultados do time; reclamar e criticar pessoas se ligou a resultados piores, com relação mais forte que a positiva [@kauffeld2012].

A solução parece evidente: proibir a queixa. O próprio estudo aponta outra. Falas que organizam a conversa, como "vamos ver primeiro este ponto" ou "faltam cinco minutos", tornavam mais provável o planejamento de ações e menos provável a reclamação nas falas seguintes [@lehmann2013, p. 377-379]. E a satisfação não dependia de haver **muitas** falas dessas. Dependia de elas virem de várias pessoas. Quando uma só organiza, os autores supõem que pareça mandona [@lehmann2013, p. 379 e 382]. São equipes de indústria, com 90% de homens, em um só país.

::: debate O que fazer com a reclamação?
**Conter.** Ela se alimenta de si mesma, ocupa o tempo da decisão e se associa a resultados piores.

**Escutar.** Ela pode ser o primeiro sinal de algo que ninguém mediu. Quem reclama ainda acredita que vale a pena falar. Calar a queixa deixa a reunião bonita e o problema intacto.

**Onde cada um tem razão.** O dado é sobre a frequência da queixa em uma reunião, e não sobre o conteúdo dela. A posição desta aula: a primeira queixa é fato a investigar, e a terceira repetição do mesmo fato é a hora de perguntar "o que faríamos diferente até dia 25?". Queixa sobre pessoa que ali está ou não está na sala sai da pauta e vai para outra conversa, com cuidado.
:::

## Quem fala, quem se cala e quem usa o que foi dito
A frase que costuma abrir retrospectivas é atribuída a Norman Kerth, cujo livro não lemos. Em resumo, ela pede que todos acreditem que cada pessoa fez o melhor que podia, com o que sabia, com suas habilidades e recursos e naquela situação. Como regra de método, é excelente: obriga a procurar a causa no sistema. Como afirmação sobre o mundo, pode ser falsa, e às vezes alguém na sala sabe disso. Se houve humilhação ou assédio, pedir que a pessoa atingida "acredite no melhor de todos" protege quem fez o mal. Diga em voz alta que a frase vale para falhas de trabalho e não cobre desrespeito, e que existe outro caminho para isso.

A igualdade na sala também não vem de graça. Larissa Galeno, Wesley Mota e Rafael de Mello, da UFRJ, entrevistaram oito desenvolvedoras brasileiras sobre retrospectivas. Todas se identificavam com seus times e reconheciam o esforço da empresa pela diversidade. Mesmo assim, divergiam sobre se sentir à vontade para dizer o que pensam [@galeno2024]. É um estudo pequeno, e dele lemos o resumo. É suficiente para derrubar a frase "aqui todo mundo fala". O que sustenta ou destrói essa abertura está em [aula:segpsico].

E há o risco do dado. Esta aula insiste em levar número para a sala. Milani e colegas ouviram pessoas de 19 times e encontraram o outro lado: métricas que põem o time na defensiva, com necessidade de justificar cada resultado; chefias que olham o painel sozinhas e não o mostram [@milani2025, p. 5]. Só 6 times relataram usar dados objetivos na reunião. As respostas vieram de clientes de uma empresa que vende justamente esse tipo de painel, que participou da pesquisa.

Quatro combinados reduzem o risco:

- O dado é do **processo**, nunca de uma pessoa. "A revisão espera 2 dias", e não "Lia demora 2 dias".
- O time escolhe o que medir e pode deixar de medir.
- A ata pública traz as decisões; as falas ficam na sala. Dingsøyr e colegas suspeitam que atas abertas a todo o projeto, inclusive ao cliente, tenham suavizado as críticas [@dingsoyr2018, p. 5].
- Nada dito ali entra em avaliação de desempenho.

## A cadeira do fundo
Uma cooperativa fictícia de táxi tem um time de sete pessoas que cuida do aplicativo. Abílio chefia o time e gosta dele. Em toda retrospectiva, senta-se no fundo e avisa: "finjam que não estou aqui, sou um de vocês". Faz seis encontros que as atas falam de testes, de café e de fuso horário.

Yara conduz. No sétimo encontro, ela pede que cada pessoa escreva em silêncio um fato que atrasou a quinzena. Lê os papéis em voz alta.

"Quatro versões prontas esperaram liberação. Média de três dias."

Silêncio. Dirceu examina a tampa da caneta. Quem libera versão é Abílio, e só ele.

"Isso é comigo?", diz Abílio, sorrindo. "Ótimo que apareceu. É uma fase, tenho viajado muito. Depois eu vejo. Quem escreveu?"

Ninguém responde. Nádia propõe falar dos testes.

A cena durou quarenta segundos, e nela houve um chefe gentil, um fato medido, um convite a falar e nenhuma mudança. Repare nas três coisas que Abílio fez sem maldade. Explicou antes de perguntar. Pediu o nome. E deixou o "depois" sem data.

**O que cada um estava protegendo.** Abílio libera sozinho porque, no ano passado, uma versão ruim deixou 90 motoristas sem corrida em uma véspera de feriado, e foi ele quem atendeu os telefonemas. Ele acha que ninguém reclama porque ninguém se incomoda. Dirceu, que escreveu o papel, tem a avaliação anual no mês seguinte. Nádia mudou de assunto por delicadeza com os dois. Yara recebe do time a queixa e, do chefe, o salário.

**O que a pesquisa acrescenta.** Leigh Tost, Francesca Gino e Richard Larrick puseram grupos para resolver problemas em conjunto e fizeram parte das pessoas que lideravam **sentir-se** mais poderosas. Essas lideranças ocuparam mais tempo de fala, os grupos se comunicaram menos abertamente e renderam menos [@tost2013, p. 20-21 e 39 do manuscrito]. Só acontecia quando a pessoa tinha o cargo: o grupo colaborava com o próprio silêncio. E há um achado que ajuda Yara. Quando se lembrava à liderança que as outras pessoas eram necessárias ao resultado, o efeito praticamente sumia [@tost2013, p. 39 do manuscrito]. São simulações de uma aula ou de laboratório, com estudantes, grupos de três a seis pessoas e chefias que duravam uma hora. Abílio quase não fala. O estudo não cobre o chefe calado cujo olhar já cala os outros, e essa parte continua sendo observação da aula. Ele sugere, porém, que a frase útil não é "fale menos". É "precisamos do que eles sabem, e você não tem como saber sozinho".

**A decisão de Yara.** Na mesma tarde, ela pensou em três movimentos.

O primeiro era pedir que Abílio não viesse mais. A conversa ficaria franca no dia seguinte, e a liberação continuaria a depender de quem não ouviu. O segundo era levar a queixa a ele, em nome do time. É rápido, e transforma Yara em mensageira: na próxima vez, ninguém escreve, porque ela conta. O terceiro era levar **só o fato** e pedir a ele uma atitude visível, na frente de todos. Demora mais, e depende de Abílio aceitar um desconforto.

Ela foi pelo terceiro, com poucas frases, ditas a sós: "O papel dizia três dias. Conferi nas datas: 3,2. Não vou dizer quem escreveu, e peço que você não pergunte de novo. No próximo encontro, você pode abrir dizendo o que vai testar e sair depois de dez minutos?"

Abílio não gostou do pedido sobre o nome. Ficou dois dias seco com ela. No encontro seguinte, abriu assim: "Eu liberava tudo porque tenho medo de outra véspera de feriado. Por duas semanas, quem revisou libera, menos na sexta. Se der errado, o telefonema continua sendo meu". E saiu. O experimento tinha regra, medida e data, como manda esta aula. Nenhum dos outros seis podia tê-lo proposto.

O preço ficou com mais gente. Uma versão liberada por Nádia quebrou o recibo por uma tarde. E Dirceu nunca soube se o chefe tinha descoberto o autor do papel. Yara também não soube.

::: exercicio Trinta segundos na cadeira do fundo
Primeira parte: você é Abílio, e o papel acaba de ser lido. Escreva o que diria, em até três frases. Segunda parte: você conduz, e quem chefia respondeu como na cena. Escreva o que diria **ali**, na hora, para o assunto não morrer. Terceira parte: diga em que caso a pessoa que chefia não deveria estar na sala de modo nenhum.
:::
::: solucao
Abílio: "Esse atraso sou eu. Não preciso saber quem escreveu. No dia 25, trago uma proposta, e quero que vocês me digam agora o que não pode piorar." Quem conduz: "O papel fica no quadro com a data de volta, dia 25. Vamos ao próximo, e o nome não importa para isto". A chefia fica fora quando o assunto é a conduta dela com alguém, quando há avaliação ou demissão em curso, ou quando o time pede. Se houver humilhação ou assédio, a retrospectiva não é o lugar: existe o canal próprio da organização, e quem conduz deve saber qual é.

**Correção, de 0 a 5.** A fala da chefia assume sem se explicar (1), dispensa o nome (1) e tem data (1). Quem conduz mantém o assunto vivo sem encurralar ninguém (1). O caso de ausência é concreto e reconhece o canal certo para o que é grave (1).
:::

**Um degrau acima.** Quem é principal nota que uma retrospectiva sem assunto difícil por seis encontros é um dado, e pergunta o que o time decidiu não dizer. A diretora de Abílio tem um espelho próprio. Depois da véspera de feriado, ela lhe disse: "que isto não se repita". Ele obedeceu do único jeito que dependia só dele, virando a porta por onde tudo passa. Os três dias de espera nasceram naquela frase, e só ela pode trocá-la por outra: "que risco você aceita, e em que dia da semana?". O que sustenta a conversa quando a chefia está na sala é assunto de [aula:segpsico].

## Trocar de jogo renova a conversa e não garante a mudança
Quando a retrospectiva cansa, o conselho mais comum é mudar a dinâmica: barco, humor do mês, premiação. Há dois estudos sérios sobre isso.

Matthies e Dobrigkeit acompanharam 19 retrospectivas, de estudantes, de uma empresa de jogos e de uma empresa grande. Aplicaram 11 atividades contra problemas identificados. Em 9 de 10 aplicações, o problema melhorou na percepção de quem participou. Em três casos, a atividade trouxe um problema novo. O único que resistiu foi o de muita conversa e nenhuma ação, que só cedeu na segunda tentativa, com outra atividade [@matthies2020, p. 6-7].

Przybyłek e colegas aplicaram jogos em seis times de três empresas. A maioria gostou, e a participação ficou mais equilibrada. Em um dos times, quase toda sessão terminava na mesma conclusão: faltava comunicação com quem decide o produto. O jogo variava, e o problema não estava no alcance do jogo [@przybylek2022]. Os autores reconhecem que mediram percepção, e não resultado.

A lição junta os dois: **a dinâmica resolve o tédio e o silêncio. A volta aberta se resolve com regra e data.** Se o time reclama que a reunião é chata, confira antes se ela é inútil. As duas queixas soam parecidas.

## No Brasil, todos valorizam o registro e poucos o consultam
A gestão de projetos usa o nome **lições aprendidas** para um parente da retrospectiva, feito para passar conhecimento a outros times. A pesquisa brasileira sobre ele é maior que a pesquisa sobre retrospectivas, e serve de aviso.

Diógenes Rocha estudou uma empresa de energia de Minas Gerais, em dissertação na UFMG. Os três gerentes que responderam ao questionário viam valor no registro. Na prática da empresa, ele não era pedido como rotina, não tinha padrão e não havia uma base institucional para guardar e consultar [@rocha2018, p. 110-113 e 130]. Três pessoas não representam uma empresa, e o autor diz que esperava mais respostas. O que o caso mostra é a distância entre concordar e fazer, a mesma das atas de Cora.

Cláudia Guzzo, em tese na USP, examinou cinco repositórios de lições disponíveis na internet e atacou a outra ponta: por que quem encontra uma lição não consegue usá-la? A resposta passa pelo **contexto**. Sem saber em que projeto, com que restrições e para quem aquilo valeu, a lição vira conselho genérico [@guzzo2023, p. 14]. É um bom argumento para a linha "por que deve funcionar" da ficha.

Em uma empresa de petróleo estudada em uma dissertação do MIT, uma das dez pessoas entrevistadas descreveu a causa mais comum do abandono com franqueza: a pessoa sai da reunião com uma tarefa a mais, em cima do trabalho do dia, pode não fazer, e a tarefa cai entre as frestas [@kittipeerapat2022, p. 112]. A ação sem espaço no plano é um pedido de hora extra disfarçado.

E sobre as retrospectivas, a revisão rápida de Gomes, França e de Mello, também da UFRJ, publicada em 2026, reuniu 16 artigos sobre times remotos. A passagem da discussão à ação aparece entre os desafios centrais, e o acompanhamento, entre os fatores que fazem a prática funcionar [@gomes2026].

## A reunião que existe para ser vista
Por que tantos times mantêm uma retrospectiva que não muda nada? A sociologia das organizações tem uma resposta com cinquenta anos. John Meyer e Brian Rowan propuseram, em 1977, que organizações adotam certas estruturas porque se espera isso delas, e protegem o trabalho real mantendo as duas coisas separadas. O nome é **desacoplamento**: a prática consta no papel e não encosta no dia a dia [@boxenbaum2017, p. 7]. Funciona enquanto todos confiam que a outra parte cumpre o que diz, e por isso quem desacopla evita inspeção [@boxenbaum2017, p. 8].

Pesquisas mais novas descrevem uma segunda forma, mais desconfortável. A organização **cumpre** a prática com rigor, e a prática não leva ao fim que a justificava. A rigidez pode até piorar o resultado, porque tira a flexibilidade necessária para alcançá-lo [@boxenbaum2017, p. 28].

As duas formas têm sintomas diferentes em um time. A aplicação é desta aula.

| Forma | O que se vê | O que ajuda |
|---|---|---|
| Só no papel | Reunião marcada e cancelada; ata copiada da anterior | Perguntar quem precisa que ela exista, e por quê |
| Cumprida e inútil | Presença total, modelo preenchido, fila crescendo | Trocar a cobrança: medir ações concluídas, e não reuniões feitas |

Cuidado com a segunda linha se você coordena vários times. No dia em que "ações concluídas" virar meta com nota, as ações ficam pequenas. O remédio contra o ritual pode se tornar o próximo ritual, inclusive a ficha desta aula.

## Quando não fazer
- **Quando nada pode mudar.** Contrato fechado, time dissolvido na semana que vem, decisão já tomada. Convidar a opinar sem poder agir ensina que falar é inútil. Faça uma despedida, se for o caso, e dê esse nome.
- **Quando houve um incidente grave na semana.** Ele merece a própria conversa, com método e tempo.
- **Quando o conflito é entre duas pessoas.** A sala cheia piora.
- **Quando a fila de ações está cheia.** Troque a reunião por uma hora de trabalho na ação mais antiga. É a melhor retrospectiva que esse time pode ter.
- **Quando o calendário manda e ninguém trouxe um fato.** Cancele em cinco minutos, sem culpa, e pergunte o que mediriam para a próxima.

# agora
## Um roteiro de 60 minutos, com o peso de cada evidência
Serve para um time de 4 a 8 pessoas. Os tempos são sugestão desta aula. A coluna da direita diz em que cada passo se apoia, para você saber o que pode trocar sem medo.

| Minutos | O que fazer | Em que se apoia |
|---|---|---|
| 0 a 10 | Ler o resultado do experimento anterior e aplicar a regra | Raciocínio da aula; no estudo de 37 atas, isso não era feito |
| 10 a 15 | Mostrar um ou dois números do processo, com o período inteiro | Metanálise de treinamento: registro objetivo ajuda |
| 15 a 22 | Cada pessoa escreve em silêncio um fato que só ela notou | Metanálise sobre informação partilhada |
| 22 a 35 | Agrupar e escolher **um** assunto, de preferência crônico | Regressão à média |
| 35 a 50 | Preencher a ficha: mudança, por quê, previsão, o que não pode piorar | Raciocínio da aula |
| 50 a 57 | Escrever a regra, a data e o gatilho "quando X, faremos Y" | Metanálise de planos com gatilho |
| 57 a 60 | Pôr a ação no plano da quinzena, tirando algo do mesmo tamanho | Raciocínio da aula |

O último passo é o que mais falta. Uma ação que entra no plano sem que nada saia já nasce como hora extra. Se ninguém aceita tirar algo, a melhoria não é prioridade, e é melhor saber disso às 9h57 da segunda do que na próxima ata.

Reveze quem conduz e peça a outra pessoa que cuide do relógio. O estudo das 59 reuniões sugere que organizar a conversa rende mais quando a tarefa é repartida.

## Exercícios
::: exercicio 1. Aberta ou fechada?
Diga quais dos cinco itens faltam em cada registro e feche um deles.

(a) "Combinamos revisar o código mais rápido." (b) "A revisão leva 3 dias. A partir de amanhã, quem abrir uma mudança avisa no canal. Voltamos no dia 8 de fevereiro." (c) "Se a fila de revisão passar de 5, paramos de abrir mudança nova. Vamos ver no fim do mês."
:::

::: solucao
(a) Tem uma direção, e nada mais: faltam fato, mudança concreta, previsão, regra e data. (b) Tem fato, mudança e data. Faltam previsão e regra. (c) Tem uma mudança, que já é um plano com gatilho. Faltam fato, previsão e regra de avaliação; "fim do mês" é uma data fraca, que ninguém marcou.

Fechando (b): "Hoje a revisão leva 3 dias, na mediana de 20 mudanças. A partir de amanhã, quem abrir uma mudança avisa no canal e diz o tamanho. Esperamos mediana de 1 dia. Até 1 dia, sem mais defeitos: manter. Entre 1 e 2: ajustar. Acima de 2: desfazer. Decidimos em 8 de fevereiro, primeiro item da pauta."
:::

::: exercicio 2. A fila que não fecha
Um time tem 60 ações abertas de reuniões passadas. Conclui em média 1,5 por quinzena e quer zerar a fila em 12 quinzenas. Quantas ações novas pode prometer por reunião? O que você recomenda?
:::

::: solucao
Queremos $60 + 12\,(a - 1{,}5) = 0$, ou seja, $a = 1{,}5 - 5 = -3{,}5$. Não existe promessa negativa. Mesmo sem prometer nada, seriam $60/1{,}5 = 40$ quinzenas, mais de um ano e meio.

A recomendação é encerrar a fila. Leia as 60 em 15 minutos. Guarde as que ainda doem **e** têm quem queira fazer, no máximo três. Apague o resto e escreva na ata: "encerramos 57 ações que não faríamos". O assunto que importa volta sozinho, e agora com um fato novo. Apagar parece desistência. A desistência já tinha acontecido; faltava dizer.
:::

::: exercicio 3. O teste de permutação feito à mão
Antes: 9, 8 e 10 dias. Depois: 6, 7 e 8. Se a mudança não fez nada, qual é a chance de um resultado tão favorável quanto este, ou mais? Qual é o menor valor possível com três dias de cada lado?
:::

::: solucao
Há $\binom{6}{3} = 20$ maneiras de escolher os três valores de "antes". A soma observada é 27. Os valores disponíveis são 6, 7, 8, 8, 9 e 10. Só somam 27 ou mais as escolhas {8, 9, 10}, e há dois oitos, o que dá 2 escolhas. A chance é $2/20 = 10\%$.

Se não houvesse empate, a arrumação mais extrema seria uma só: $1/20 = 5\%$. Com três dias de cada lado, nenhum resultado, por mais bonito que seja, fica abaixo de 5%. Com quatro, o mínimo é $1/70$, cerca de 1,4%. O tamanho da amostra limita o que você **pode** descobrir antes mesmo de medir.
:::

::: exercicio 4. Prove a regressão à média, sem supor curva nenhuma
Sejam $X_1, \dots, X_m, X_{m+1}$ medidas de um processo estável, independentes, com a mesma distribuição e sem empates. O time age depois de observar o pior valor entre as $m$ primeiras. Mostre que a chance de a medida seguinte ser menor que esse pior valor é $m/(m+1)$.
:::

::: solucao
O evento contrário é $X_{m+1}$ superar todas as anteriores, isto é, $X_{m+1}$ ser o maior dos $m+1$ valores. Como as medidas são independentes e têm a mesma distribuição, trocar a ordem delas não muda a distribuição conjunta. Então cada uma das $m+1$ posições tem a mesma chance de abrigar o maior valor. Sem empates, exatamente uma abriga. A chance de ser a última é $1/(m+1)$, e o complemento é $m/(m+1)$. $\blacksquare$

Com $m = 6$, dá $6/7 \approx 86\%$, o número do texto. A prova não usou a curva em forma de sino. Usou que nada mudou. Se o processo tem tendência ou memória, o resultado muda, e a maneira de saber é olhar a série longa.
:::

::: exercicio 5. Suba a escada
Reescreva cada ação dois degraus acima e diga o que o novo degrau pode estragar. (a) "Lembrar de atualizar a documentação." (b) "Ter mais cuidado com a configuração de produção." (c) "Chegar no horário na reunião diária."
:::

::: solucao
(a) O modelo de mudança traz o trecho da documentação ligado ao código, já aberto para editar. Risco: textos escritos para satisfazer o campo. (b) A configuração só muda por um pedido revisado, e um teste recusa valor fora da faixa. Risco: em uma emergência, a trava atrasa o conserto; preveja uma saída registrada. (c) Mover a reunião para depois do horário em que as crianças entram na escola, ou trocá-la por mensagem escrita. Risco: quem está em outro fuso perde a conversa.

O item (c) tem uma lição escondida. A ação original trata atraso como falta de vontade. Subir a escada obriga a perguntar por que as pessoas atrasam. Repenning e Sterman descrevem o erro oposto: culpar a pessoa, apertar, ver o número melhorar por pouco tempo e concluir que a culpa era mesmo dela [@repenning2001, p. 76-77].
:::

::: exercicio 6. Uma regra para o que piora antes
O time quer trabalhar em dupla em todas as mudanças do módulo de pagamentos. Espera entregar 20% menos por seis semanas e, depois, ter metade dos defeitos. Escreva a regra de decisão, com as duas portas.
:::

::: solucao
**Em 2 semanas** (foi feito?): pelo menos 8 de cada 10 mudanças em dupla; caso contrário, a pergunta é por que não foi feito, e não se funcionou. **Porta de dano**, a qualquer momento: entrega caindo mais de 35% por duas semanas seguidas, ou alguém pedindo para sair da dupla sem conseguir falar disso com o time. **Porta de sucesso**, em 12 semanas: defeitos por mudança até metade da média dos seis meses anteriores **e** entrega de volta a pelo menos 95%.

Pontos que valem na correção: a queda de 20% está anunciada; o prazo do sucesso passa da sexta semana; a comparação usa a média, e não o pior mês; e o bem-estar das pessoas tem porta própria. Os limites são escolhas, e o que importa é terem sido escritos antes.
:::

## Um caso de qualificação: a dupla que deu certo demais
::: exercicio 7. Cooperativa Girassol
A Girassol, fictícia, vende a produção de 300 famílias agricultoras. O time do sistema de pedidos tem 7 pessoas. Em maio, o pior mês do ano, a retrospectiva decidiu trabalhar em dupla no módulo de entregas, a partir de junho. A regra escrita: "tempo de entrega de uma mudança em até 8 dias: manter". Três meses depois, os dados são estes.

| Mês | Dias por mudança | Defeitos |
|---|---|---|
| Janeiro | 9 | 4 |
| Fevereiro | 8 | 5 |
| Março | 11 | 3 |
| Abril | 8 | 6 |
| Maio | 14 | 9 |
| Junho | 10 | 3 |
| Julho | 9 | 2 |
| Agosto | 9 | 2 |

Fatos adicionais. (1) Em julho entrou uma pessoa com dez anos de experiência em entregas. (2) Desde julho, só conta como defeito o que veio de cliente; antes, contava também o que a equipe achava. (3) Duas pessoas dizem, em particular, que estão exaustas da dupla o dia todo. (4) A diretora viu "de 14 para 9 dias, 36% mais rápido" em um slide e quer a prática nos outros cinco times em outubro. (5) Na retrospectiva de agosto, ninguém falou do cansaço.

Escreva a recomendação em até uma página. Diga o que os dados sustentam, o que decidir no time, o que responder à diretora e o que fazer com o fato 3.
:::

::: solucao
**O tempo não melhorou.** De maio para agosto há queda de 36%, e maio é o pior mês. A média de janeiro a abril é 9 dias. A de junho a agosto é 9,3. Contra os cinco meses de antes, inclusive maio, a média era 10. Trocando os rótulos ao acaso entre os 8 meses, um resultado tão bom ou melhor aparece em 27 das 56 arrumações, 48%. Pela regra escrita, com limite de 8 dias, a decisão seria desfazer.

**Os defeitos talvez.** A média caiu de 5,4 para 2,3. Só 2 das 56 arrumações dão soma igual ou menor, 3,6%. Isso afasta o acaso, e não afasta duas explicações fortes: a régua mudou em julho e a pessoa experiente chegou no mesmo mês. Junho, com 3 defeitos, é o único mês limpo dessas duas mudanças, e março já tinha tido 3 sem dupla nenhuma. Também houve troca de alvo: defeito não estava na regra.

**No time.** Três caminhos são defensáveis. *Desfazer*, em respeito à regra. *Ajustar*, com dupla só nas mudanças de risco, regra nova sobre defeitos e contagem refeita pelo critério antigo, que é possível se os registros ficaram. *Manter por mais dois meses*, com a mesma recontagem. O segundo parece o melhor, porque responde ao cansaço e transforma a suspeita sobre defeitos em pergunta testável. O que não se defende é manter alegando o ganho de tempo.

**À diretora.** "O número de 36% compara com o pior mês. Comparado com o começo do ano, o tempo ficou igual. Há um sinal promissor em defeitos, que ainda não conseguimos separar de outras duas mudanças. Proponho testar em dois times, escolhidos por sorteio entre os cinco, com os outros três como comparação, e decidir em janeiro." O sorteio e a entrada em etapas são sugestões de Campbell para reformas que não podem começar em todo lugar no mesmo dia [@campbell1969, p. 426].

**O cansaço.** Foi dito em particular, e continua particular. Não leve "duas pessoas reclamaram" à sala. Leve uma pergunta aberta sobre o ritmo da dupla, por escrito e sem nome, e ponha na regra uma porta de dano ligada a isso. O silêncio de agosto é um dado sobre a reunião: ela não era o lugar onde se podia dizer aquilo.

**Critérios de correção.** Excelente: usa a média anterior e nomeia a regressão, vê a troca da régua, honra ou renegocia a regra às claras, protege a confidência e oferece à diretora um desenho com comparação. Bom: acerta três desses. Insuficiente: repete os 36%, declara a prática provada ou inútil, ou expõe quem falou em particular.
:::

## Uma pesquisa pequena e viável
**Pergunta.** Abrir a retrospectiva com o resultado da ação anterior aumenta a fração de ações concluídas?

**Método.** De 8 a 12 times de uma ou mais organizações. Todos começam como estão. A cada quatro semanas, um sorteio escolhe dois times para adotar a abertura de dez minutos, até que todos a usem. Esse desenho em degraus dá a cada time o seu próprio antes e compara, no mesmo mês, quem já mudou com quem ainda não.

**Dado.** As ações de cada ata, classificadas por duas pessoas que não sabem a fase do time: feita, não feita ou impossível de saber. Registrar também o degrau da escada e se a ação dependia de alguém de fora. Meça a concordância entre as duas pessoas antes de confiar na contagem.

**Análise.** Comparar proporções dentro de cada time e entre times no mesmo período, com intervalo de confiança que respeite o agrupamento. Publicar o plano antes de coletar.

**Ameaças.** O time pode passar a escrever ações menores, para concluí-las: por isso o degrau é registrado. Saber que alguém lerá a ata muda a ata. Times que aceitam participar são os mais organizados. E concluir ações não é melhorar: acompanhe uma medida escolhida por cada time, sem prometer que ela vá se mover.

**Ética.** Consentimento de cada pessoa, ata sem nomes, nenhum resultado individual ou de time entregue à chefia, e o direito de sair a qualquer momento.

# lembrar
## O que se sustenta hoje, e com que força
| Afirmação | Força | De onde vem |
|---|---|---|
| Parar para revisar, com registro objetivo, melhora o desempenho em treinamento | Alta | Duas metanálises, fora do software |
| Planos com gatilho aumentam a chance de fazer | Alta para pessoas; média para grupos | Metanálise e experimentos de laboratório |
| Temas voltam, e ações sem alcance não os resolvem | Média | Um estudo longo, uma organização |
| O pior período é seguido de melhora aparente | Certa, em processo estável | Demonstração |
| Retrospectiva melhora a entrega de software | Desconhecida | Não encontramos experimento controlado |
| A ficha de cinco itens funciona melhor que a ata livre | Não testada | Proposta desta aula |

As duas últimas linhas importam mais que as outras. Uma aula honesta sobre experimento precisa dizer que ela própria não passou por um.

## Uma máquina pode resumir a reunião. Pode escolher o assunto?
Várias ferramentas já agrupam os comentários da retrospectiva com modelos de linguagem. Spichkova e colegas testaram a ideia com 200 comentários escritos para a pesquisa. O modelo deveria separar o que foi bem do que foi mal. Com a melhor instrução, acertou 74%. Na primeira tentativa, 96 comentários **sumiram** do resultado; com instruções mais claras, ainda sumiam de 4 a 7 [@spichkova2025, p. 4-5].

O estudo é preliminar, com um modelo de 2024 e dados criados pela própria equipe. Modelos novos devem errar menos. O tipo de erro merece atenção mesmo assim: um comentário que some sem aviso é uma pessoa que falou e não foi ouvida. As autoras e autores propõem uma conferência automática de que todos os itens continuam lá.

::: debate O lugar da máquina na sala
**A favor.** Ela lê três anos de atas em segundos e encontra o tema que volta, tarefa que ninguém faz. Libera quem conduz para olhar as pessoas.

**Contra.** O resumo tende ao que é frequente, e o fato mais útil pode ter sido dito uma vez, por uma pessoa. Falas sensíveis passam a morar em um serviço de terceiros. E o time pode discutir o resumo em vez do trabalho.

**Uma divisão razoável, que é opinião da aula.** A máquina procura repetições e confere se os cinco itens estão na ata. As pessoas escolhem o assunto e a regra. Antes de enviar qualquer fala a uma ferramenta, o time decide junto, sabendo onde ela fica guardada. Se há dado pessoal, [aula:lgpd] vale aqui também.
:::

## Três perguntas em aberto
**1. As ações são feitas?** Dingsøyr e colegas não puderam saber quantas foram executadas [@dingsoyr2018, p. 4], e a revisão de 2026 põe a passagem à ação entre os principais desafios [@gomes2026]. *Como investigar:* o projeto da parte anterior. *Ameaça:* a ata mostra o que foi escrito, e não o que mudou.

**2. Quanto dado ajuda, e a partir de quando assusta?** Milani e colegas propõem buscar equilíbrio entre a conversa humana e a métrica, e pedem estudos sobre as preocupações de quem participa [@milani2025, p. 5]. Matthies e Dobrigkeit mostraram que 86% das atividades de coleta de um catálogo popular não usam dado de projeto [@matthies2021]. *Como investigar:* times sorteados para abrir com dado do processo, com dado escolhido pelo time ou sem dado, medindo quantas pessoas falam e quantos fatos novos surgem. *Ameaça:* o efeito depende da história do time com cobrança.

**3. O ciclo curto impede o aprendizado fundo?** Dingsøyr e colegas suspeitam que sim e sugerem mais tempo [@dingsoyr2018, p. 5]. A saúde oferece um alerta parecido: em 73 artigos que diziam usar ciclos de teste, menos de 20% documentavam por inteiro uma sequência deles, e só 15% dos analisados a fundo acompanhavam números ao menos todo mês [@taylor2014]. *Como investigar:* comparar times que alternam três reuniões curtas e uma longa com times que só fazem curtas, e classificar as ações por tipo de laço. *Ameaça:* quem classifica precisa concordar sobre o que é "fundo".

## O que faria esta aula mudar de conclusão
- Um experimento controlado em que times com atas livres melhorassem tanto quanto times com fato, regra e data.
- Evidência de que a regra escrita antes faz times escolherem só o que dá pouco trabalho medir, com perda no que importa.
- Dados mostrando que mais ações por reunião, em times comuns, levam a mais mudança e não a mais fila.
- Um estudo em que levar número para a sala diminuísse de forma consistente o que as pessoas contam.

## Para guardar
A reflexão escolhe a pergunta, e o experimento cobra a resposta. Prometa no máximo o que concluiu da última vez. Escreva por que a mudança deve funcionar, porque é isso que o resultado ensina. Compare com a média, e nunca com o pior mês. Olhe na data, e antes dela só para evitar dano.

Na próxima segunda-feira, comece com uma pergunta: **"o que combinamos na última vez, e o que aconteceu?"**. Se a resposta for silêncio, vocês já têm o assunto do dia.
