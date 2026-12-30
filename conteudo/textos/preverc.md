# ideia
## Quatro números usam a mesma moeda e respondem a perguntas diferentes
A primeira passada separou previsão, orçamento e anomalia. Falta um quarto número, que se disfarça dos outros três: a **meta**. Os quatro aparecem na mesma planilha, em reais, e é por isso que se misturam.

::: definicao Previsão, orçamento, meta e anomalia, nesta aula
**Previsão** é a distribuição do gasto futuro, dado o que se sabe hoje. Muda com cada fato.
**Orçamento** é a autorização para gastar até um valor, em um período, para um fim. Muda por decisão de quem tem alçada.
**Meta** é o valor que alguém se compromete a perseguir. Muda por acordo.
**Anomalia** é uma observação improvável sob a previsão que valia **antes** de ela ser vista.
:::

A definição de anomalia tem uma consequência que a palavra esconde. Não existe anomalia sem previsão. Quem diz "este dia está estranho" já tem um esperado na cabeça, mesmo que nunca o tenha escrito. Os 95 do sábado só ficaram visíveis quando Caíque escreveu 41 ao lado. Melhorar o alerta e melhorar a previsão são, portanto, o mesmo trabalho.

O repositório público da FinOps Foundation descreve a previsão como a prática de estimar o gasto futuro a partir do histórico e dos planos, e reconhece que nenhum método serve a todas as situações [@fofprevisao]. Ele separa dois caminhos. A previsão **por tendência** olha para o gasto passado. A previsão **por motor** olha para o que causa o gasto: pedidos, usuárias, arquivos. O texto avisa que a primeira não enxerga o que ainda não aconteceu, como um lançamento. A segunda enxerga, e troca a dúvida sobre o gasto pela dúvida sobre os pedidos.

## Um orçamento carrega três trabalhos, e eles brigam
Por que a conversa sobre orçamento azeda? Porque pedimos ao mesmo número que faça três coisas.

| Trabalho | O que ele pede do número | O que acontece se ele mandar sozinho |
|---|---|---|
| planejar | a melhor estimativa, sem enfeite | o número muda todo mês, e ninguém consegue assumir compromisso |
| autorizar | um limite estável | o gasto que faz sentido em agosto espera janeiro |
| avaliar pessoas | um alvo difícil, e possível | quem estima passa a negociar em vez de estimar |

As duas primeiras linhas convivem com algum atrito. A terceira envenena as outras. Se o seu bônus depende de ficar abaixo do número, você tem motivo para pedir um número alto. Michael Jensen levou essa ideia ao limite em 2003. Para ele, pagar pessoas pela distância até o orçamento ensina a mentir duas vezes: ao definir o alvo e ao cumpri-lo [@jensen2003, p. 379-380]. O remédio que propõe surpreende. Ele não manda acabar com o orçamento. Manda tirar o orçamento da fórmula de pagamento, para que ele volte a servir ao planejamento [@jensen2003, p. 386].

Outra tradição foi mais longe. O movimento chamado *Beyond Budgeting*, de Jeremy Hope e Robin Fraser, defende abandonar o orçamento anual como instrumento de controle. O brasileiro Fábio Frezatti confrontou essa proposta com os autores clássicos e sugeriu que se trata de um novo ciclo, que recupera aspectos qualitativos antigos do orçamento. Se eles fossem cumpridos, não precisariam de um novo rótulo [@frezatti2005].

E o que as empresas fazem? Theresa Libby e Murray Lindsay perguntaram a 558 profissionais de finanças do Canadá e dos Estados Unidos. Em 79% das empresas, o orçamento era usado para controle. Entre essas, 94% não pretendiam abandoná-lo [@libby2010, p. 60]. Ele é menos rígido do que a crítica supõe: perto da metade o revisa durante o ano [@libby2010, p. 62]. Leia com uma ressalva séria. Responderam 13,6% das pessoas convidadas no Canadá e 1,5% nos Estados Unidos [@libby2010, p. 58]. Quem cuida de orçamento tem mais motivo para responder a uma pesquisa sobre orçamento, e mais motivo para defendê-lo.

Para a nuvem, a briga tem uma saída barata: **três linhas na planilha, com três donos**. A previsão é de quem conhece o sistema. O orçamento é de quem responde pelo dinheiro. A meta, se existir, é combinada entre as duas partes e nunca substitui a primeira.

```svg alt="Três faixas horizontais ao longo de seis meses: a previsão sobe e desce, o orçamento é uma linha reta com um degrau, e a meta desce em passos" legenda="A linha azul se corrige com os fatos. A amarela só muda no degrau, quando alguém decide. A verde é um acordo. O erro comum é apagar a azul quando ela passa da amarela."
<svg viewBox="0 0 400 296" font-family="system-ui"><rect width="400" height="296" fill="#0f1419"/><path d="M30.0 92.0L258.0 92.0L258.0 50.0L372.0 50.0" fill="none" stroke="#facc15" stroke-width="3.5" stroke-dasharray="9 5"/><path d="M30.0 150.0L144.0 150.0L144.0 166.0L258.0 166.0L258.0 180.0L372.0 180.0" fill="none" stroke="#34d399" stroke-width="3.5" stroke-dasharray="3 5"/><path d="M30.0 112.0L87.0 104.0L144.0 118.0L201.0 84.0L258.0 60.0L315.0 52.0L372.0 56.0" fill="none" stroke="#6aaeff" stroke-width="3.5"/><circle class="pulso" r="6" fill="#6aaeff"><animateMotion dur="4s" repeatCount="indefinite" path="M30 112L87 104L144 118L201 84L258 60L315 52L372 56"/></circle><text x="252" y="34" font-size="15" text-anchor="end" fill="#facc15">alguém decidiu</text><path d="M256 38L258 48" stroke="#facc15" stroke-width="2"/><text x="30" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">jan</text><text x="87" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">fev</text><text x="144" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">mar</text><text x="201" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">abr</text><text x="258" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">mai</text><text x="315" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">jun</text><text x="372" y="206" font-size="15" text-anchor="middle" fill="#a9b7c6">jul</text><path d="M30.0 227.0L70.0 227.0" fill="none" stroke="#6aaeff" stroke-width="3.5"/><text x="80" y="232" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">previsão</text><text x="180" y="232" font-size="15" text-anchor="start" fill="#e6edf3">muda com os fatos</text><path d="M30.0 251.0L70.0 251.0" fill="none" stroke="#facc15" stroke-width="3.5" stroke-dasharray="9 5"/><text x="80" y="256" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">orçamento</text><text x="180" y="256" font-size="15" text-anchor="start" fill="#e6edf3">muda com uma decisão</text><path d="M30.0 275.0L70.0 275.0" fill="none" stroke="#34d399" stroke-width="3.5" stroke-dasharray="3 5"/><text x="80" y="280" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">meta</text><text x="180" y="280" font-size="15" text-anchor="start" fill="#e6edf3">muda com um acordo</text></svg>
```

## O que a nuvem mudou no velho problema
O orçamento empresarial nasceu para gastos que alguém aprova antes: um prédio, uma máquina, uma contratação. A autorização vinha primeiro, e o gasto depois. Na nuvem, o gasto acontece quando um programa liga um recurso, e a autorização é conferida quando a conta chega. A ordem se inverteu.

Três propriedades vêm dessa inversão.

**O gasto segue o uso.** Um orçamento fixo para um custo variável erra por construção. Se as vendas sobem 30%, o custo que atende as vendas sobe também, e o "estouro" é parte do sucesso. A contabilidade gerencial responde a isso com o **orçamento flexível**: em vez de um valor, aprova-se uma regra, como a do desafio da primeira passada, 800 fixos mais 0,02 por pedido.

**O dado chega atrasado.** A documentação da AWS diz que as informações dos orçamentos são atualizadas até três vezes por dia, em geral de 8 a 12 horas depois da atualização anterior [@awsbudgets]. A do Azure fala em dados disponíveis de 8 a 24 horas depois, com os orçamentos avaliados a cada 24 [@azurebudgets]. Li as duas em 28/12/2026. Ninguém vê a conta em tempo real. Quase sempre se vê ontem.

**O limite não limita.** A palavra "orçamento" sugere uma porta que fecha. No Azure, quando o limite é ultrapassado, sai uma notificação, os recursos não são afetados e o consumo continua [@azurebudgets]. No Google Cloud, a página adverte que um orçamento só de alertas não corta uso nem cobrança; para alguns serviços existe um tipo à parte, com teto [@gcpbudgets]. Vale conferir isso no seu provedor hoje, antes de precisar.

## Vizinhos que respondem a outras perguntas
| Se a pergunta é | O lugar é |
|---|---|
| de quem é este gasto? | [aula:alocar] |
| a conta subiu porque vendemos mais ou porque desperdiçamos? | [aula:unitario] e a repartição de [aula:finops] |
| quando este trabalho termina? | [aula:previsao] |
| como dizer um intervalo com chance? | [aula:faixa] |
| o investimento se paga em cinco anos? | [aula:caso] e [aula:premissas] |
| quem confere os avisos toda semana? | [aula:operarcusto] |
| quanto eu economizei? | [aula:antifinops] |

Esta aula fica com o meio: dizer quanto deve custar, notar cedo quando não custou isso, e decidir se muda o sistema, a previsão ou o orçamento.

# imagine
## O que a barraca de pastel sabe sem planilha
**Onde acerta.** Quem faz a massa não pergunta "quanto vendo por dia?". Pergunta "que dia é amanhã?". A comparação certa vem antes da conta. É o mesmo gesto da regra de Caíque, e quase todo alerta ruim nasce de pular essa pergunta.

**Onde engana.** A barraca vê a fila. Às dez da manhã de uma terça estranha, já se sabe que ela é estranha. Na nuvem, o gasto não faz barulho e não ocupa a calçada. A fila de sábado estava lá, sem ninguém para olhar, e a notícia chegou na segunda.

**O que esconde.** Massa que sobra vai para o lixo no mesmo dia, e o erro acaba ali. Um servidor esquecido custa hoje, amanhã e depois. O prejuízo da barraca é o tamanho do erro. O da nuvem é o tamanho **vezes o tempo até alguém notar**. Por isso, nesta aula, um desvio pequeno e longo recebe tanta atenção quanto um pico.

# preveja
## A média de 83 é a resposta certa para uma pergunta que ninguém fez
Vale perguntar para que a média geral serve. Ela responde quanto a loja gasta em catorze dias: 83 vezes 14 dá o total, com um arredondamento. Para o caixa do mês, é útil. Para dizer se um sábado está normal, é inútil, porque nenhum sábado participa dela sozinho.

O mesmo engano ataca a projeção do mês. A conta mais usada é a do ritmo: soma-se o que já foi gasto, divide-se pelos dias passados e multiplica-se pelos dias do mês. Veja o que ela diz para a Caju, em um mês de 30 dias, com dias úteis de 100 e fins de semana de 40, sem nenhum problema acontecendo.

| Conta feita após | Mês que começa na segunda, projeção | Total verdadeiro | Mês que começa no sábado, projeção | Total verdadeiro |
|---|---|---|---|---|
| 2 dias | 3.000 | 2.520 | 1.200 | 2.400 |
| 5 dias | 3.000 | 2.520 | 2.280 | 2.400 |
| 10 dias | 2.640 | 2.520 | 2.280 | 2.400 |
| 14 dias | 2.486 | 2.520 | 2.486 | 2.400 |

No dia 2 de um mês que começa no sábado, a projeção mostra metade do que virá. Em um que começa na segunda, ela assusta com 19% a mais. Nada mudou na loja. O conserto cabe em uma frase: **projete dias úteis com dias úteis e fins de semana com fins de semana**. Com 100 e 40 estimados à parte, o total sai certo desde a primeira semana.

```svg alt="Duas linhas de projeção ao longo dos dias do mês: uma começa em 3.000 e cai, outra começa em 1.200 e sobe; as duas se aproximam do total verdadeiro só depois de duas semanas" legenda="A linha que desce é o mês que começa na segunda. A que sobe é o que começa no sábado. As linhas pontilhadas são os totais verdadeiros. Nas primeiras semanas, a projeção mede o calendário, e não o gasto."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M44.0 102.5L380.0 102.5" fill="none" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="2 6"/><path d="M44.0 111.8L380.0 111.8" fill="none" stroke="#6aaeff" stroke-width="2" stroke-dasharray="2 6"/><path d="M44.0 65.5L55.6 65.5L67.2 65.5L78.8 65.5L90.3 65.5L101.9 88.6L113.5 105.2L125.1 100.2L136.7 96.4L148.3 93.3L159.9 90.7L171.4 88.6L183.0 97.6L194.6 105.2L206.2 102.5L217.8 100.2L229.4 98.2L241.0 96.4L252.6 94.7L264.1 100.2L275.7 105.2L287.3 103.4L298.9 101.7L310.5 100.2L322.1 98.8L333.7 97.6L345.2 101.5L356.8 105.2L368.4 103.8L380.0 102.5" fill="none" stroke="#fb8b8b" stroke-width="3.5"/><path d="M44.0 204.5L55.6 204.5L67.2 158.2L78.8 135.0L90.3 121.1L101.9 111.8L113.5 105.2L125.1 117.6L136.7 127.3L148.3 121.1L159.9 116.0L171.4 111.8L183.0 108.3L194.6 105.2L206.2 111.8L217.8 117.6L229.4 114.5L241.0 111.8L252.6 109.4L264.1 107.2L275.7 105.2L287.3 109.7L298.9 113.8L310.5 111.8L322.1 110.0L333.7 108.3L345.2 106.7L356.8 105.2L368.4 108.6L380.0 111.8" fill="none" stroke="#6aaeff" stroke-width="3.5" stroke-dasharray="8 4"/><text x="50" y="54" font-size="15" text-anchor="start" fill="#fb8b8b" font-weight="700">3.000</text><text x="66" y="222" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">1.200</text><text x="196" y="58" font-size="15" text-anchor="start" fill="#fb8b8b">começa na segunda</text><text x="110" y="176" font-size="15" text-anchor="start" fill="#6aaeff">começa no sábado</text><text x="44.0" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><text x="113.51724137931035" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><text x="194.6206896551724" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">14</text><text x="275.7241379310345" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">21</text><text x="380.0" y="244" font-size="15" text-anchor="middle" fill="#a9b7c6">30</text><text x="212" y="264" font-size="15" text-anchor="middle" fill="#a9b7c6">dias já passados no mês</text></svg>
```

## A mão que corrige a previsão ajuda menos do que imagina
Quem recebe uma previsão pronta sente vontade de mexer nela. Robert Fildes, Paul Goodwin e colegas estudaram esse gesto em quatro empresas, com mais de 60 mil previsões de demanda [@fildes2009]. Em uma versão curta para praticantes, de que li trechos, Fildes e Goodwin resumem quatro achados:

- ajustes **grandes** costumavam melhorar a previsão, porque exigem um motivo forte;
- ajustes **pequenos** quase não ajudavam, e às vezes pioravam;
- ajustes **para baixo** ajudavam mais do que ajustes para cima, que carregavam otimismo;
- fora do varejo, mais de um terço dos ajustes para cima ia na direção errada.

São previsões de vendas de produtos, e não de custo de nuvem. O otimismo de quem vende empurra o número para cima. Em custo, o desejo pode empurrar para baixo: "este mês vai ser melhor". A direção do viés talvez se inverta. Essa parte é hipótese desta aula, e você pode testá-la com o seu próprio registro.

Uma regra sai daí sem depender da direção. **Só ajuste quando houver um fato novo com nome, data e tamanho.** "Teste de carga na sexta, cerca de 30" é um ajuste. "Achei alto, baixei 3" é ruído com assinatura.

## Contamos histórias para o que é só variação
A Caju tem dias úteis de 97 a 103. Olhe a sequência por um minuto e uma história aparece: a terça caiu porque a promoção acabou, a segunda subiu porque o relatório rodou. Pode ser. Pode ser também que a loja tenha uma variação de dois ou três por dia que não precisa de motivo.

A primeira passada mostrou o preço dessa confusão no limite de 2, que gerava dois avisos por diferenças de 2,5. A próxima seção calcula quantos avisos assim uma regra produz por semana **quando nada está errado**. É a conta que quase nenhum time faz antes de escolher o número.

# rodar
## Quantos avisos aparecem quando nada está errado
Caíque escolheu 20. Dá para saber se é muito ou pouco sem esperar um mês. Os números estão na folha.

1. **Meça a variação de um dia comum.** Compare cada dia da primeira semana com o mesmo dia da segunda. As diferenças são 3, −3, 3, −1, −2, 2 e 2. Eleve ao quadrado, tire a média e a raiz: 2,39.
2. **Divida por raiz de dois.** Cada diferença mistura a variação de dois dias. Sobra 1,69 por dia, que é o desvio-padrão do ruído.
3. **Some a dúvida sobre o esperado.** O esperado é a média de dois dias, e também treme. O desvio entre um dia novo e essa média é $1{,}69 \times \sqrt{1 + 1/2} = 2{,}07$.

O terceiro passo costuma ser esquecido. Um histórico de duas semanas deixa a régua 22% mais tremida do que uma régua perfeita. Com oito semanas, a sobra cai para 6%.

Agora a pergunta. Se a variação segue a curva em forma de sino, com que frequência um dia normal passa de cada limite?

| Limite | Avisos falsos | Em uma frase |
|---|---|---|
| 2 | 2,3 por semana | alguém explica ruído dia sim, dia não |
| 4 | 1 a cada 19 dias | tolerável para uma série só |
| 5 | 1 a cada 64 dias | cinco ou seis por ano |
| 6 | 1 a cada 267 dias | quase todo aviso tem história |
| 20 | nenhum esperado | só fala quando algo grande acontece |

A escolha de 20 está muito longe do ruído. Ela não foi feita para separar normal de anormal. Foi feita para separar o que merece o tempo de uma pessoa do que não merece. São dois critérios diferentes, e voltaremos ao segundo em "Linha a linha".

A tabela tem um limite próprio. O 1,69 saiu de sete diferenças, e com tão poucas o próprio desvio tem erro típico de uns 27%. E gasto de verdade tem picos mais frequentes do que o sino prevê. Trate os avisos falsos da tabela como o mínimo.

## Um alerta por série vira uma sirene quando são muitas
A Caju vigia uma série. Uma empresa média vigia centenas: cada serviço, em cada conta. A 1 aviso falso a cada 64 dias por série, 200 séries produzem três por dia. O limite não mudou. Mudou a quantidade de vezes que se pergunta.

Falta saber quantos avisos são verdadeiros. Suponha que um problema real aconteça em 1 a cada 50 dias por série, e que a regra pegue 95% deles. Os dois números são inventados. De cada 100 avisos, quantos são reais?

$$ P(\text{real} \mid \text{aviso}) = \frac{0{,}02 \times 0{,}95}{0{,}02 \times 0{,}95 + 0{,}98 \times f} $$

Aqui $f$ é a chance de um dia normal disparar o aviso. Com limite 2, dá 5 em 100. Com limite 4, 27. Com 5, 55. Com 6, 84.

Repare no que **não** apareceu na conta: a qualidade do detector. Ele pega 95% nos quatro casos. O que separa um alerta útil de um inútil é a raridade do problema combinada com o ruído. Stefan Axelsson mostrou isso para a detecção de invasões em computadores, em 1999. Em um sistema com um milhão de registros por dia e umas duas invasões, a taxa de alarme falso, e não a de acerto, é o que limita a utilidade do detector [@axelsson1999]. Quem vende detecção costuma anunciar a outra taxa.

```svg alt="Quatro fileiras de vinte bolinhas. No limite 2, uma é cheia. No limite 4, cinco. No limite 5, onze. No limite 6, dezessete" legenda="Cada fileira são 20 avisos. Cheia: havia um problema. Vazia: um dia comum. O detector pega 95% dos problemas nas quatro fileiras. O que muda é o limite."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#a9b7c6">20 avisos em cada fileira</text><text x="14" y="65" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">limite 2</text><circle cx="98.0" cy="60" r="5" fill="#34d399"/><circle cx="110.6" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="123.2" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="135.8" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="148.4" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="161.0" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="173.6" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="186.2" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="198.8" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="211.4" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="224.0" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="236.6" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="249.2" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="261.8" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="274.4" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="287.0" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="299.6" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="312.2" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="324.8" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="337.4" cy="60" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><text x="388" y="65" font-size="17" text-anchor="end" fill="#34d399" font-weight="700">1</text><text x="14" y="113" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">limite 4</text><circle cx="98.0" cy="108" r="5" fill="#34d399"/><circle cx="110.6" cy="108" r="5" fill="#34d399"/><circle cx="123.2" cy="108" r="5" fill="#34d399"/><circle cx="135.8" cy="108" r="5" fill="#34d399"/><circle cx="148.4" cy="108" r="5" fill="#34d399"/><circle cx="161.0" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="173.6" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="186.2" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="198.8" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="211.4" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="224.0" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="236.6" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="249.2" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="261.8" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="274.4" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="287.0" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="299.6" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="312.2" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="324.8" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="337.4" cy="108" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><text x="388" y="113" font-size="17" text-anchor="end" fill="#34d399" font-weight="700">5</text><text x="14" y="161" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">limite 5</text><circle cx="98.0" cy="156" r="5" fill="#34d399"/><circle cx="110.6" cy="156" r="5" fill="#34d399"/><circle cx="123.2" cy="156" r="5" fill="#34d399"/><circle cx="135.8" cy="156" r="5" fill="#34d399"/><circle cx="148.4" cy="156" r="5" fill="#34d399"/><circle cx="161.0" cy="156" r="5" fill="#34d399"/><circle cx="173.6" cy="156" r="5" fill="#34d399"/><circle cx="186.2" cy="156" r="5" fill="#34d399"/><circle cx="198.8" cy="156" r="5" fill="#34d399"/><circle cx="211.4" cy="156" r="5" fill="#34d399"/><circle cx="224.0" cy="156" r="5" fill="#34d399"/><circle cx="236.6" cy="156" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="249.2" cy="156" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="261.8" cy="156" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="274.4" cy="156" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="287.0" cy="156" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="299.6" cy="156" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="312.2" cy="156" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="324.8" cy="156" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="337.4" cy="156" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><text x="388" y="161" font-size="17" text-anchor="end" fill="#34d399" font-weight="700">11</text><text x="14" y="209" font-size="15" text-anchor="start" fill="#facc15" font-weight="700">limite 6</text><circle cx="98.0" cy="204" r="5" fill="#34d399"/><circle cx="110.6" cy="204" r="5" fill="#34d399"/><circle cx="123.2" cy="204" r="5" fill="#34d399"/><circle cx="135.8" cy="204" r="5" fill="#34d399"/><circle cx="148.4" cy="204" r="5" fill="#34d399"/><circle cx="161.0" cy="204" r="5" fill="#34d399"/><circle cx="173.6" cy="204" r="5" fill="#34d399"/><circle cx="186.2" cy="204" r="5" fill="#34d399"/><circle cx="198.8" cy="204" r="5" fill="#34d399"/><circle cx="211.4" cy="204" r="5" fill="#34d399"/><circle cx="224.0" cy="204" r="5" fill="#34d399"/><circle cx="236.6" cy="204" r="5" fill="#34d399"/><circle cx="249.2" cy="204" r="5" fill="#34d399"/><circle cx="261.8" cy="204" r="5" fill="#34d399"/><circle cx="274.4" cy="204" r="5" fill="#34d399"/><circle cx="287.0" cy="204" r="5" fill="#34d399"/><circle cx="299.6" cy="204" r="5" fill="#34d399"/><circle cx="312.2" cy="204" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="324.8" cy="204" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><circle cx="337.4" cy="204" r="5" fill="none" stroke="#fb8b8b" stroke-width="1.5"/><text x="388" y="209" font-size="17" text-anchor="end" fill="#34d399" font-weight="700">17</text><circle cx="24" cy="245" r="6" fill="#34d399"/><text x="38" y="250" font-size="15" text-anchor="start" fill="#e6edf3">problema de verdade</text><circle cx="222" cy="245" r="6" fill="none" stroke="#fb8b8b" stroke-width="2"/><text x="236" y="250" font-size="15" text-anchor="start" fill="#e6edf3">dia comum</text></svg>
```

## A subida lenta passa por baixo da regra, e dá para provar
O quadro de decisão da primeira passada avisava que uma subida de 1 por dia nunca chega a 20. Por que nunca? A régua sobe junto com o gasto.

::: teorema A régua que acompanha
Se o gasto cresce $g$ por dia, de forma constante, e o esperado é a média do mesmo dia nas $k$ semanas anteriores, a diferença entre o dia e o esperado estaciona em $\dfrac{7g(k+1)}{2}$.
:::

::: demonstracao
Passado o período de adaptação, o gasto do mesmo dia $j$ semanas antes é menor por $7gj$. A média dessas diferenças, para $j$ de 1 a $k$, é $\frac{7g}{k}(1 + 2 + \dots + k) = \frac{7g}{k}\cdot\frac{k(k+1)}{2} = \frac{7g(k+1)}{2}$. O valor não depende do dia. Ele para de crescer.
:::

Com duas semanas de histórico, a diferença estaciona em $10{,}5\,g$. A regra de 20 só enxerga subidas acima de 1,9 por dia. Uma subida de 1 por dia acrescenta 365 ao gasto **diário** em um ano, mais de três vezes o que a loja gasta em uma segunda, sem um único aviso.

O conserto vem do controle de processos industriais. Em vez de olhar um dia de cada vez, **acumule os excessos**. A cada dia, some o que passou do esperado, desconte uma folga pequena e não deixe a soma ficar negativa. Quando ela passa de um limite, avise. O manual de estatística do NIST chama isso de carta de soma acumulada, ou CUSUM, e a descreve como mais eficiente do que a carta comum para achar mudanças pequenas da média [@nistcusum].

O programa compara as duas regras. A referência da soma é **fixa**: o padrão acordado, e não as últimas semanas.

```python rodar
SEMANA = [100, 100, 100, 100, 100, 40, 40]


def gasto(dia, subida):
    """Normal até o dia 13; depois sobe um pouco por dia."""
    return SEMANA[dia % 7] + subida * max(0, dia - 13)


def pela_semana(subida, limite=20):
    for dia in range(14, 104):
        antes = gasto(dia - 7, subida) + gasto(dia - 14, subida)
        if gasto(dia, subida) - antes / 2 > limite:
            return dia - 13
    return "nunca"


def pela_soma(subida, folga=2, limite=20):
    soma = 0
    for dia in range(14, 104):
        excesso = gasto(dia, subida) - SEMANA[dia % 7]
        soma = max(0, soma + excesso - folga)
        if soma > limite:
            return dia - 13
    return "nunca"


for subida in (0.2, 0.5, 1, 2, 4):
    a, b = pela_semana(subida), pela_soma(subida)
    print(f"sobe {subida} por dia: semana {a}, soma {b}")
```

Cada linha diz quantos dias a regra levou para avisar. A comparação semanal só acorda quando a subida é de 2 ou mais por dia. A soma acumulada pega 1 por dia em oito dias, e 0,2 por dia em pouco mais de três semanas. Mude `folga` e `limite` para sentir a troca: folga menor pega antes e reclama mais.

```svg alt="Duas curvas depois que o gasto começa a subir 1 por dia. A tracejada sobe até 10,5 e fica plana, abaixo do limite de 20. A cheia cruza o limite no dia 8 e dispara" legenda="Gasto subindo 1 por dia. A tracejada compara com as semanas anteriores e estaciona. A cheia acumula o excesso sobre um padrão fixo e cruza o limite no dia 8."
<svg viewBox="0 0 400 266" font-family="system-ui"><rect width="400" height="266" fill="#0f1419"/><path d="M50.0 158.0L368.0 158.0" fill="none" stroke="#facc15" stroke-width="2.5" stroke-dasharray="9 5"/><text x="366" y="150.0" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">limite: 20</text><path d="M50 216.0H368" stroke="#64748b" stroke-width="2"/><path d="M50.0 216.0L60.6 213.1L71.2 210.2L81.8 207.3L92.4 204.4L103.0 201.5L113.6 198.6L124.2 195.7L134.8 194.2L145.4 192.8L156.0 191.3L166.6 189.9L177.2 188.4L187.8 187.0L198.4 185.6L209.0 185.6L219.6 185.6L230.2 185.6L240.8 185.6L251.4 185.6L262.0 185.6L272.6 185.6L283.2 185.6L293.8 185.6L304.4 185.6L315.0 185.6L325.6 185.6L336.2 185.6L346.8 185.6L357.4 185.6L368.0 185.6" fill="none" stroke="#6aaeff" stroke-width="3.5" stroke-dasharray="7 5"/><path d="M50.0 216.0L60.6 216.0L71.2 216.0L81.8 213.1L92.4 207.3L103.0 198.6L113.6 187.0L124.2 172.5L134.8 155.1L145.4 134.8L156.0 111.6L166.6 85.5L177.2 59.4" fill="none" stroke="#34d399" stroke-width="3.5"/><circle cx="134.8" cy="155.1" r="7" fill="#34d399" stroke="#e6edf3" stroke-width="2"/><text x="206" y="56" font-size="15" text-anchor="start" fill="#34d399" font-weight="700">soma acumulada:</text><text x="206" y="76" font-size="15" text-anchor="start" fill="#34d399">avisa no dia 8</text><text x="268" y="207" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">comparação semanal: nunca</text><text x="50.0" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="124.2" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><text x="198.4" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">14</text><text x="272.6" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">21</text><text x="346.8" y="238" font-size="15" text-anchor="middle" fill="#a9b7c6">28</text><text x="208" y="260" font-size="15" text-anchor="middle" fill="#a9b7c6">dias desde que a subida começou</text></svg>
```

A referência fixa tem um preço. Quando a loja cresce de propósito, alguém precisa atualizar o padrão, ou a soma grita para sempre. Isso é uma vantagem disfarçada de incômodo: **a atualização do esperado vira um ato com data e autora**, em vez de acontecer sozinha dentro da média.

Use as duas. A comparação semanal pega o susto. A soma pega o hábito.

## Cada mês passa do limite, e o ano cabe com folga
Suponha que a previsão mensal seja de 1.800 e que o erro típico tenha desvio de 8%, ou 144. O orçamento é 1.900. Qual a chance de um mês estourar?

A folga é de 100, ou 0,69 desvio. A chance é de 24%. Parece aceitável. Olhe agora o ano, com meses independentes:

| Pergunta | Chance |
|---|---|
| este mês passa de 1.900? | 24% |
| **algum** dos doze meses passa de 1.900? | 97% |
| o **ano** passa de 22.800, que são 12 × 1.900? | 0,8% |

Um orçamento mensal que não se comunica entre os meses produz um "estouro" quase certo, dentro de um ano que quase com certeza cabe. A reunião de crise de março e a comemoração de dezembro falam do mesmo dinheiro. A causa é aritmética: em doze meses o orçamento cresce doze vezes, e o desvio cresce $\sqrt{12}$, perto de três vezes e meia.

A suposição de independência é a que mais ajuda, e merece desconfiança. Se o erro vem de um cliente novo que ficou, ele se repete em todos os meses. No extremo em que os erros andam colados, o ano também estoura com chance de 24%. A pergunta útil depois de um estouro é, então: **isto volta no mês que vem?** Se não volta, o ano absorve. Se volta, multiplique por quantos meses faltam e leve à decisão agora.

## Somar previsões cancela sorte e não cancela o engano comum
Vinte e cinco times preveem o próprio gasto, todos do mesmo tamanho, cada um com erro típico de 20%. Qual é o erro do total?

Se os erros não têm relação, eles se cancelam em parte, e o total erra 4%. Se há uma causa comum, a correlação entra na conta: com $n$ times e correlação $\rho$, o erro do total é $20\%\times\sqrt{(1+(n-1)\rho)/n}$.

| Correlação entre os erros | Erro do total com 25 times | Com infinitos times |
|---|---|---|
| 0 | 4,0% | 0% |
| 0,3 | 11,5% | 11,0% |
| 1 | 20,0% | 20,0% |

Leia a última coluna. Com correlação de 0,3, juntar mil times não baixa o erro de 11%. Há um piso, e ele é feito do que todos ignoram juntos: a cotação do dólar, um reajuste, a campanha que ninguém contou à engenharia.

Isso tem duas consequências para a rotina. A diretoria vê um total bem comportado e conclui que os times preveem bem, quando cada um erra 20%. E o esforço de melhorar a previsão do total rende mais nas causas comuns, que são poucas e têm dono, do que no detalhe de cada time.

# linhas
## Linha 1: o limite certo depende de quando alguém vai olhar
"Avisar quando ficar a mais de 20" trata todos os dias do mesmo jeito. Vale a pena? Interromper uma pessoa custa alguma coisa. Esperar também custa: o desvio continua até a próxima vez que alguém olhar a conta. Compare os dois.

::: teorema Quando vale interromper
Interromper custa $c$. O desvio de hoje é $x$ por dia. Sem aviso, alguém o notaria daqui a $T$ dias. A chance de o desvio ser um problema que se pode parar é $p$. Interromper custa menos, em média, quando
$$ x > \frac{c}{p\,T} $$
:::

::: demonstracao
Com o aviso, gasta-se $c$. Sem ele, perde-se em média $p \times x \times T$: o problema existe com chance $p$, custa $x$ por dia e dura $T$ dias. O aviso compensa quando $c < p\,x\,T$. Divida por $pT$.
:::

O limite cai quando $T$ cresce. Ponha números inventados: a interrupção custa 40, e metade dos desvios é problema de verdade. De segunda a quinta, alguém abre o painel no dia seguinte, e $T = 1$. O limite é 80. No sábado, a próxima pessoa chega na segunda, $T = 2$, e o limite é 40. Em um feriado de quatro dias, é 20.

Compare com o que muita equipe faz: silencia os avisos do fim de semana, porque "ninguém trabalha". Era o plano de Renata. A conta manda o contrário. **O alerta vale mais quando ninguém está olhando.** Os 54 do sábado passam do limite de 40. Os 32 da sexta, em um dia com gente no painel, não passariam de 80.

Há uma condição humana escondida em $c$. Acordar alguém às três da manhã custa mais do que uma mensagem às dez, e custa a essa pessoa, não à planilha. Se o desvio é de 54, a mensagem espera o café. O telefone fica para o que não pode esperar. E, se não há ninguém com poder de desligar o recurso naquela hora, $p$ é zero, e o aviso só produz angústia.

## Antes de procurar o desvio, escolha qual custo olhar
A folha diz "o custo diário". Parece uma coisa só. A documentação da AWS lista vários: com ou sem descontos, com ou sem créditos, e um que muda tudo para quem vigia o dia a dia, o custo **amortizado** [@awscustos].

Suponha que a loja pague 3.650 adiantados por um ano de desconto. Na visão do caixa, há um pico de 3.650 em um dia e zero nos outros. Na visão amortizada, são 10 por dia durante o ano. O detector que olha a primeira grita no dia da compra e depois passa um ano achando os servidores baratos. O que olha a segunda não vê nada estranho, e está certo: o serviço usado é o mesmo.

| Pergunta | Visão que responde |
|---|---|
| o sistema mudou de comportamento? | amortizada |
| quanto sai da conta bancária este mês? | caixa |
| o orçamento anual aguenta? | a mesma com que ele foi escrito |

A terceira linha é onde mais se erra. Orçamento aprovado em caixa e acompanhado em amortizado produz desvios que não existem, e alguém gasta uma tarde explicando a diferença entre duas definições. Há ainda uma armadilha pequena e real: na visão amortizada diária, a parte **não usada** das reservas aparece inteira no primeiro dia do mês [@awscustos]. Quem compara dias 1º com dias comuns encontra uma anomalia por mês, sempre a mesma. Escreva no alto do painel qual custo ele mostra.

## Linhas 2 e 3: quantas semanas formam um "normal"
A Caju usa duas. Mais semanas tremem menos, como a conta da seção anterior mostrou. Mais semanas também misturam uma loja que já não existe. O equilíbrio depende da velocidade da mudança, e há três sinais práticos.

- **O calendário tem mais de um relógio.** Há o ritmo da semana, o do mês (fechamento, folha, relatórios do dia 1º) e o do ano. Uma média do mesmo dia da semana não conhece o dia 1º. Se a sua empresa roda um processo pesado no fechamento, compare fechamento com fechamento.
- **Feriado é um dia de outra semana.** Uma terça de carnaval se comporta como um domingo ou como nada que você já viu. Marque-a e tire-a do histórico. Sem isso ela gera um aviso falso agora e outro, invertido, nas semanas em que servir de comparação.
- **O começo é cego.** A detecção da AWS pede dez dias de histórico antes de avaliar um serviço recém-assinado [@awsanomalia]. É justamente quando ninguém sabe configurá-lo. Para o serviço novo, a proteção é outra: um teto combinado e uma pessoa que olha todo dia por duas semanas.

Quando a ferramenta do provedor faz a previsão, leia que tipo de promessa ela faz. A do Cost Explorer vem com um intervalo de 80%, e não aparece quando os dados são poucos para isso [@awsprevisao]. Um intervalo de 80% erra em um mês de cada cinco **quando está certo**. Quem trata a borda de cima como o máximo possível vai se surpreender duas ou três vezes por ano.

## Linha 4: a média, a mediana e a porcentagem escolhem previsões diferentes
A linha dizia que 83 não descreve dia nenhum. O problema tem uma camada mais funda. Pedir "a melhor previsão em um número" não tem resposta até alguém dizer **melhor segundo qual nota**. O programa mostra isso com cinco meses de gasto, um deles com uma campanha. Para cada nota, ele procura o número único que perde menos pontos.

```python rodar
meses = [70, 90, 100, 110, 230]


def absoluto(previsto, real):
    return abs(real - previsto)


def quadrado(previsto, real):
    return (real - previsto) ** 2


def porcentagem(previsto, real):
    return abs(real - previsto) / real


def melhor(nota):
    def total(previsto):
        return sum(nota(previsto, real) for real in meses)

    return min(range(50, 251), key=total)


print("soma verdadeira:", sum(meses))
for nota in (porcentagem, absoluto, quadrado):
    numero = melhor(nota)
    print(f"{nota.__name__}: prever {numero}, soma {5 * numero}")
```

As três respostas são corretas, cada uma para a sua nota. Quem é avaliado por erro em porcentagem aprende a prever 90. Quem é avaliado pelo tamanho do erro prevê 100. Quem é avaliado pelo quadrado prevê 120. Olhe a última coluna: **só a terceira soma 600**, que é o dinheiro que saiu.

::: teorema Médias somam; medianas, não
O número que minimiza o erro quadrático médio é a média da distribuição, e a média de uma soma é a soma das médias. O número que minimiza o erro absoluto médio é a mediana, e a mediana de uma soma pode ser diferente da soma das medianas.
:::

::: demonstracao
Derive $E[(X-f)^2]$ em $f$ e iguale a zero: $-2(E[X]-f) = 0$, logo $f = E[X]$. A esperança é linear, e a primeira parte está pronta.
Para o erro absoluto, a derivada de $E|X-f|$ em $f$ é $P(X<f) - P(X>f)$, que se anula quando metade da chance está de cada lado: a mediana. O programa dá o contraexemplo da soma: cinco medianas de 100 somam 500, e os cinco meses somaram 600.
:::

O viés da porcentagem para baixo tem uma causa que se vê com dois meses. Suponha que o gasto será 50 ou 150, com a mesma chance. Prever 100 erra 50 nos dois casos. Em porcentagem do realizado, isso é 100% no mês barato e 33% no caro: média de 67%. Prever 50 erra 0% e 67%: média de 33%. A nota melhora pela metade, e o orçamento fica curto pela metade. Rob Hyndman e Anne Koehler registram que a porcentagem pesa os erros para um lado mais do que para o outro, e apontam uma falha mais grave: perto de zero, ela explode [@hyndman2006]. Propõem dividir o erro pelo erro da previsão ingênua, a que repete o último valor. Passar de 1 significa perder para quem não fez conta nenhuma.

Para a rotina, isso vira uma tabela de quatro linhas.

| Uso do número | O que pedir | Nota que combina |
|---|---|---|
| somar times e meses no orçamento | a média | erro quadrático, e o viés |
| comparar qualidade entre times de tamanhos diferentes | a média | erro sobre o da previsão ingênua |
| avisar que algo está estranho | o esperado do dia e o desvio | avisos úteis por avisos dados |
| fixar um teto | um ponto alto da distribuição | quantas vezes foi ultrapassado |

## Linha 5: o desvio de hoje envenena o esperado de amanhã
"Ela fica fora do histórico, para não esconder o próprio desvio." E na semana seguinte? Se os 130 da sexta entrarem no histórico, o esperado da próxima sexta será $(97 + 130)/2 = 113{,}5$. Dois estragos vêm juntos. Uma nova sexta de 130 ficaria 16,5 acima do esperado e **não** geraria aviso. Uma sexta normal, de 98, ficaria 15,5 abaixo, e com um limite mais justo pareceria uma economia.

Há dois consertos. O primeiro é o de Caíque: marcar o dia como planejado e retirá-lo. O segundo serve quando ninguém marcou: trocar a média pela **mediana** de três ou mais semanas. Com 97, 99 e 130, a média é 109 e a mediana é 99. Um dia estranho sozinho não a move.

Retirar pede registro. A lista de dias removidos, com motivo e nome, é o que impede alguém de limpar os meses ruins até a previsão ficar bonita. A mesma tentação aparece no histórico de um time, e [aula:previsao] mede quanto ela custa.

## O desafio, um passo adiante: 50 sem explicação podem ser 160 escondidos
O desafio dividiu 350 em 300 de volume e 50 sem explicação. A resposta tranquiliza: 50 é pouco. Abra o 0,02 por pedido e veja o que ele esconde. Suponha que a previsão usasse 4 horas de máquina por mil pedidos, a 5 por hora. No mês, foram 4,5 horas por mil, e uma promoção do fornecedor baixou a hora para cerca de 4,62. Os números são inventados.

| Efeito | Conta | Valor |
|---|---|---|
| mais uso por pedido, ao preço previsto | 65 × 0,5 × 5 | +162,50 |
| preço menor, no uso que aconteceu | 65 × 4,5 × (4,615 − 5) | −112,50 |
| **o que apareceu** | | **+50,00** |

O sistema ficou 12,5% mais gastador, e um desconto temporário cobriu dois terços disso. Quando a promoção acabar, o buraco aparece inteiro. **Um resíduo pequeno não prova que nada aconteceu.** Prova que os efeitos se cancelaram, e pode ser coincidência.

A ordem da conta importa. Medir o uso ao preço previsto e o preço no uso real é uma convenção antiga da contabilidade de custos. A troca da ordem muda as duas parcelas e não muda a soma. Escolha uma, escreva qual e não troque no meio do ano. A repartição que não depende de ordem está em [aula:finops], e a escolha da unidade, em [aula:unitario].

## Montar a regra de 800 mais 0,02 em cinco passos
A regra do desafio veio pronta. De onde ela sai na vida real?

1. **Escolha o motor pela causa, e não pela correlação.** Pedidos fazem máquinas trabalharem. O número de funcionárias também sobe junto com o gasto, e não o causa. Pergunte: se o motor dobrasse amanhã, o gasto dobraria?
2. **Junte pares de meses.** Doze pares de pedidos e gasto, com o gasto amortizado. Marque os meses de mudança de preço ou de arquitetura.
3. **Desenhe antes de calcular.** Se os pontos formam uma reta, siga. Se formam uma escada, o custo cresce por degraus, e a regra precisa dizer onde está o próximo. Se fazem um joelho, algo saturou.
4. **Separe o fixo com uma pergunta, e confira com a reta.** "O que pagaríamos em um mês sem nenhum pedido?" Se a reta diz 800 e o time diz 300, há gasto que ninguém associou a nada.
5. **Guarde dois meses fora.** Preveja-os com a regra. O erro nesses dois é o único que você mostra à diretoria.

Dois limites. A reta só vale na região em que há dados: com histórico de 30 a 60 mil pedidos, uma previsão para 200 mil é opinião. E o motor também precisa ser previsto. Se os pedidos erram 20% e o gasto variável é 60% do total, a previsão do gasto herda 12% de erro antes de cometer qualquer erro próprio. Muitas vezes a conversa que falta não é com a engenharia. É com quem prevê as vendas.

## Quanto autorizar: o orçamento é um ponto escolhido da previsão
Com a previsão de 1.800 e desvio de 144, que valor aprovar? Os dois erros têm preço. Autorizar de menos custa pedidos extras, reunião de emergência, talvez um sistema degradado. Autorizar de mais prende um dinheiro que outra área usaria.

Se faltar custa $a$ por real e sobrar custa $b$ por real, o valor que custa menos em média é o que a previsão cumpre com chance $a/(a+b)$. A regra é a mesma do prazo prometido, e a demonstração está em [aula:previsao].

| Faltar dói, em relação a sobrar | Chance a cobrir | Orçamento |
|---|---|---|
| igual | 50% | 1.800 |
| 3 vezes mais | 75% | 1.897 |
| 9 vezes mais | 90% | 1.985 |

O 1.900 da Caju equivale a dizer que faltar dói três vezes mais do que sobrar. Alguém decidiu isso? Provavelmente não. Traduzir o orçamento assim transforma "corta 5%" em uma pergunta que se pode responder: o que piora se cobrirmos 60 em vez de 75 de cada 100 meses?

Uma alternativa separa os dois papéis. **Autorize a previsão ao time e guarde a folga em um lugar só.** Vinte e cinco folgas espalhadas somam muito mais do que uma folga central com a mesma segurança, porque os erros se cancelam em parte. O time pede a reserva com um fato, e o pedido vira informação. O risco é político: quem controla a reserva ganha poder sobre todos. Publique a regra de acesso antes do primeiro pedido.

## Uma fórmula que recompensa a verdade, e por que ela é rara
Jensen propõe tirar o orçamento da recompensa. Outra tradição pergunta se dá para fazer o contrário: desenhar uma recompensa em que dizer a verdade seja o melhor negócio. Martin Weitzman analisou em 1976 uma reforma soviética com essa ambição. No sistema comum, quem gerencia uma fábrica convence os superiores de que vai render pouco, para receber um alvo baixo. Na reforma, o prêmio dependia **do alvo escolhido** e também de quanto ele era cumprido [@weitzman1976]. Li o resumo. A versão abaixo, para custo de nuvem, é desta aula.

O time declara uma previsão $F$. Depois se vê o gasto $y$. O time perde pontos de três jeitos: $\beta$ por real pedido, $\alpha$ por real que passar do pedido, e recebe de volta $\gamma$ por real pedido e não usado, com $\gamma < \beta < \alpha$.

::: teorema A declaração honesta
Se o time quer perder poucos pontos em média, e sua crença sobre $y$ tem distribuição contínua, ele declara o $F$ que cobre $y$ com chance $\dfrac{\alpha - \beta}{\alpha - \gamma}$.
:::

::: demonstracao
A perda média é $\beta F + \alpha E[(y-F)^+] - \gamma E[(F-y)^+]$. Derive em $F$: $\beta - \alpha P(y>F) - \gamma P(y<F)$. Escreva $q = P(y<F)$ e iguale a zero: $\beta - \alpha(1-q) - \gamma q = 0$, logo $q = (\alpha-\beta)/(\alpha-\gamma)$. A segunda derivada é $(\alpha - \gamma)$ vezes a densidade, que não é negativa. É um mínimo.
:::

Com $\alpha = 2$, $\beta = 0{,}8$ e $\gamma = 0{,}4$, a resposta honesta é o ponto de 75%. Quem pede dinheiro de sobra paga por isso, e quem pede de menos paga mais. Mentir para qualquer lado custa.

Então por que quase ninguém usa? Três razões. O ano que vem estraga tudo: se a previsão honesta deste ano vira o teto do próximo, a verdade volta a ser cara, e o time se protege desde já. A fórmula supõe que o time não controla $y$; quem controla pode gastar a sobra para acertar. E ela troca uma conversa por uma conta, o que as pessoas percebem. O uso razoável é como espelho: aplique a fórmula no papel, sem pagar ninguém, e veja que regra **atual** da sua empresa pune quem fala a verdade.

## Quanto custa saber tarde
O sábado da Caju durou um dia e pouco. Escreva a conta geral: o prejuízo é o desvio por dia multiplicado pela soma de quatro esperas.

| Espera | O que a define | Exemplo |
|---|---|---|
| o dado chegar | o provedor | até 24 horas na detecção da AWS [@awsanomalia] |
| a regra disparar | o limite e o tipo de regra | 8 dias para 1 por dia, na soma acumulada |
| alguém ler | o canal e o plantão | 2 dias, se o aviso cai em uma caixa na sexta |
| alguém poder agir | dono, acesso, coragem de desligar | de minutos a semanas |

As quatro se somam, e o esforço costuma ir todo para a segunda. Um detector que avisa duas horas antes não ajuda quem leva três dias para descobrir de quem é o recurso. Meça as quatro no último caso que você teve. A maior é o próximo trabalho, e com frequência ela mora em [aula:alocar].

Para o recurso que pode custar muito em poucas horas, nenhum aviso é rápido o suficiente, porque o dado chega no dia seguinte. Aí a proteção vem antes: cota, permissão, regra no código. É o assunto de [aula:custocodigo].

## Quando o orçamento é lei: o caso do setor público brasileiro
Em uma empresa, passar do orçamento rende uma conversa. No governo, a Constituição veda realizar despesas ou assumir obrigações que excedam os créditos orçamentários ou adicionais (art. 167, II) [@cf1988]. A Lei 4.320, de 1964, proíbe despesa sem **empenho** prévio, que é o ato de reservar o crédito para aquele fim (art. 60) [@lei4320].

Como empenhar um gasto que ninguém sabe quanto será? A lei de 1964 já tinha a resposta, no espírito das contas de água e luz: quando não se pode determinar o montante, o empenho é feito **por estimativa** (art. 60, § 2º) [@lei4320]. A frase sobre água e luz é interpretação corrente e exemplo desta aula; a lei não cita nenhum serviço. A nuvem cabe na regra, com uma diferença de temperamento. A conta de luz de uma repartição varia pouco. A de nuvem pode dobrar em uma semana porque alguém publicou um programa.

Duas consequências práticas, que não são orientação jurídica:

- a previsão deixa de ser um exercício interno e vira a base de um ato formal. Errar para menos pode paralisar o serviço até sair um reforço. Errar para mais prende crédito que o ano não devolve;
- o acompanhamento precisa ser mais frequente do que o do contrato de valor fixo. A portaria federal que orienta a contratação de nuvem pede cota e alertas por carga de trabalho, e a leitura dela está em [aula:finops].

O Tribunal de Contas da União encontrou a fraqueza exatamente aí. Ao acompanhar uma compra conjunta, apontou a falta de memória de cálculo das quantidades; na revisão, um dos órgãos cortou o orçamento de 164 para 84 milhões de reais [@tcu2024]. O problema estava na previsão, e não na compra.

## A ficha de um desvio, preenchida
Um aviso sem registro se repete. Este formulário cabe em uma mensagem e leva cinco minutos. O exemplo é o sábado da Caju.

| Campo | Preenchido |
|---|---|
| O que se esperava, e por qual regra | 41, média dos dois sábados anteriores |
| O que veio | 95, ou 54 a mais |
| Quando aconteceu, chegou o dado, alguém leu | sábado; domingo; segunda às 9h |
| Causa | máquinas do teste de sexta, ligadas sem uso |
| Destino | corrigido: desligadas na segunda às 10h |
| O histórico muda? | sim: o sábado sai da comparação |
| A previsão do mês muda? | sim: soma 54 uma vez, sem repetir |
| O orçamento muda? | não |
| O que impede de novo | todo teste nasce com hora de desligar; Paula, dia 15 |

As três perguntas do meio são o coração da ficha. O texto da FinOps Foundation prevê três saídas para uma anomalia: ajustar o ambiente, ajustar a expectativa ou reconhecer e seguir [@fofanomalia]. A ficha obriga a escolher uma e a dizer o que acontece com cada um dos números. Um desvio que muda a previsão e ninguém reescreve a previsão vai avisar de novo no mês seguinte.

# quebre
## "Erra zero, em média" também engana quando é verdade
A primeira passada separou o viés, que é a média com sinal, do tamanho do erro. Falta o terceiro engano: medir o erro **no mesmo período em que a previsão foi construída**. Um caso brasileiro mostra o estrago com números publicados.

## Um modelo com 4% de erro no passado e 26% no futuro
Zandra Queiroz, na Universidade Federal de Uberlândia, testou modelos de séries temporais no orçamento de tecnologia de uma revendedora de automóveis de Minas Gerais, com 72 meses de dados, de 2008 a 2013 [@queiroz2014]. Para os custos mensais, o melhor modelo explicava 96% da variação, e o erro percentual médio era de 4% depois de retirados os meses estranhos [@queiroz2014, p. 81]. Qualquer comitê aprovaria.

Veio 2014. A dissertação publica o previsto e o realizado de janeiro a julho [@queiroz2014, p. 82]. Refizemos a conta do erro, que ela não calcula:

| Mês de 2014 | Previsto (R\$) | Realizado (R\$) | Erro sobre o realizado |
|---|---|---|---|
| janeiro | 26.322 | 26.024 | 1% |
| fevereiro | 26.244 | 21.401 | 23% |
| março | 26.864 | 21.324 | 26% |
| abril | 27.520 | 21.914 | 26% |
| maio | 28.227 | 22.694 | 24% |
| junho | 28.687 | 20.731 | 38% |
| julho | 29.301 | 20.463 | 43% |

O erro médio foi de 26%, seis vezes o do passado. A previsão subia todo mês e o gasto caía. Em seis dos sete meses, o realizado ficou abaixo do limite **inferior** do intervalo. Quem tivesse repetido o valor de janeiro até julho erraria uns 22% de fevereiro em diante, contra 30% do modelo, embora essa comparação use um dado que o modelo não tinha.

O que aconteceu? A autora aponta uma mudança de nível em 2013, com cobranças retroativas, e meses retirados como atípicos [@queiroz2014, p. 82]. O modelo aprendeu com o que sobrou. A leitura desta aula é que a limpeza e a mudança de nível se confundiram: parte do que parecia estranho era o novo normal chegando.

O mérito do trabalho está em ter mostrado o futuro. A conclusão é honesta: baixa adequação dos modelos àquele caso, e o julgamento das pessoas melhor para os investimentos [@queiroz2014, p. 96]. É uma empresa só. A lição viaja: **peça sempre o erro em meses que o modelo não viu**. Um R² alto descreve o passado.

```svg alt="Sete pares de pontos de janeiro a julho de 2014. A linha do previsto sobe de 26 para 29 mil; a do realizado cai de 26 para 20 mil" legenda="Os dois começam juntos em janeiro. A linha cheia é o previsto, que sobe. A tracejada é o que saiu do caixa, que cai. O modelo tinha 4% de erro no período em que foi ajustado."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M46 226H376" stroke="#2b3a4a" stroke-width="1.5"/><text x="38" y="231.0" font-size="15" text-anchor="end" fill="#a9b7c6">18</text><path d="M46 166H376" stroke="#2b3a4a" stroke-width="1.5"/><text x="38" y="171.0" font-size="15" text-anchor="end" fill="#a9b7c6">22</text><path d="M46 106H376" stroke="#2b3a4a" stroke-width="1.5"/><text x="38" y="111.0" font-size="15" text-anchor="end" fill="#a9b7c6">26</text><path d="M46 46H376" stroke="#2b3a4a" stroke-width="1.5"/><text x="38" y="51.0" font-size="15" text-anchor="end" fill="#a9b7c6">30</text><path d="M60 101.2V105.6" stroke="#64748b" stroke-width="2"/><path d="M110 102.3V175.0" stroke="#64748b" stroke-width="2"/><path d="M160 93.0V176.1" stroke="#64748b" stroke-width="2"/><path d="M210 83.2V167.3" stroke="#64748b" stroke-width="2"/><path d="M260 72.6V155.6" stroke="#64748b" stroke-width="2"/><path d="M310 65.7V185.0" stroke="#64748b" stroke-width="2"/><path d="M360 56.5V189.1" stroke="#64748b" stroke-width="2"/><path d="M60.0 101.2L110.0 102.3L160.0 93.0L210.0 83.2L260.0 72.6L310.0 65.7L360.0 56.5" fill="none" stroke="#6aaeff" stroke-width="3.5"/><path d="M60.0 105.6L110.0 175.0L160.0 176.1L210.0 167.3L260.0 155.6L310.0 185.0L360.0 189.1" fill="none" stroke="#fb8b8b" stroke-width="3.5" stroke-dasharray="7 5"/><circle cx="60" cy="101.2" r="5" fill="#6aaeff"/><circle cx="60" cy="105.6" r="5" fill="#fb8b8b"/><circle cx="110" cy="102.3" r="5" fill="#6aaeff"/><circle cx="110" cy="175.0" r="5" fill="#fb8b8b"/><circle cx="160" cy="93.0" r="5" fill="#6aaeff"/><circle cx="160" cy="176.1" r="5" fill="#fb8b8b"/><circle cx="210" cy="83.2" r="5" fill="#6aaeff"/><circle cx="210" cy="167.3" r="5" fill="#fb8b8b"/><circle cx="260" cy="72.6" r="5" fill="#6aaeff"/><circle cx="260" cy="155.6" r="5" fill="#fb8b8b"/><circle cx="310" cy="65.7" r="5" fill="#6aaeff"/><circle cx="310" cy="185.0" r="5" fill="#fb8b8b"/><circle cx="360" cy="56.5" r="5" fill="#6aaeff"/><circle cx="360" cy="189.1" r="5" fill="#fb8b8b"/><text x="190" y="68" font-size="15" text-anchor="middle" fill="#6aaeff" font-weight="700">previsto</text><text x="130" y="206" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">realizado</text><text x="60" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">jan</text><text x="110" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">fev</text><text x="160" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">mar</text><text x="210" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">abr</text><text x="260" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">mai</text><text x="310" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">jun</text><text x="360" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">jul</text><text x="210" y="272" font-size="15" text-anchor="middle" fill="#a9b7c6">mil reais por mês, 2014</text></svg>
```

## O método sofisticado ganha às vezes, e perde da conta simples com frequência
A competição M5 pediu previsões para mais de 42 mil séries de vendas de um grande varejista, com prêmios em dinheiro e 5.507 equipes na categoria de acerto. O adversário a bater era um método antigo, a suavização exponencial, que faz uma média dando mais peso ao recente. **Só 7,5% das equipes ganharam dele.** Pouco mais de um terço ganhou da regra "repita o mesmo dia da semana anterior" [@makridakis2022].

O resultado tem dois lados, e os dois importam. As cinco melhores equipes foram mais de 20% melhores do que o adversário. Existe ganho para quem sabe extraí-lo. E a maioria, com ferramentas modernas, fez pior do que uma conta que cabe em uma planilha. O ganho também se concentrou nos totais; nas séries mais detalhadas, caiu para cerca de 3% [@makridakis2022].

A tradução para a nuvem: **a regra de Caíque é o adversário a bater**. Se a ferramenta comprada não supera "o mesmo dia da semana passada" nos seus dados, em meses que ela não viu, você está pagando por um gráfico.

## O horizonte do contrato precisa caber no horizonte da previsão
Uma previsão boa para o mês que vem pode não valer nada para daqui a três anos. Isso fica sério quando alguém quer assinar um contrato em cima dela.

O fornecedor de nuvem da Caju oferece 25% de desconto. Em troca, a loja se compromete a pagar por 1.800 de uso ao mês, usando ou não, durante três anos. A conta de hoje está em 2.100. Renata, de finanças, pede a Caíque "a projeção de três anos". A loja tem 14 meses de histórico. Os números são inventados.

Antes de projetar, Caíque testa os métodos no passado. Ele finge estar em cada mês antigo, prevê com o que se sabia ali e compara com o que veio.

| Distância da previsão | Erro típico, repetindo o último mês | Erro típico, modelo estatístico |
|---|---|---|
| 1 mês | 8% | 7% |
| 6 meses | 19% | 18% |
| 12 meses | 31% | 34% |
| 36 meses | não dá para medir | não dá para medir |

A prática da autora tira três regras dessa tabela. **O método simples precisa perder antes de sair**, e um ponto de diferença não paga a perda de clareza. O horizonte vai só até onde o erro foi medido. E o número anda com a faixa e com as palavras "ordem de grandeza" coladas nele, porque a tela viaja sem quem a explicou.

A pesquisa apoia a primeira regra com força. Kesten Green e Scott Armstrong reuniram 97 comparações, de 32 artigos. Nenhum trazia um balanço de provas a favor da complexidade, e, nos 25 com comparação em números, ela aumentou o erro em 27%, em média [@green2015]. Lemos o resumo. Os dois autores defendem a simplicidade há décadas, e a competição M5, contada acima, mostra o outro lado: as melhores equipes ganharam por mais de 20% [@makridakis2022]. As duas coisas cabem juntas. O complexo pode vencer, e quem o propõe é que deve a prova.

### "Se eu disser que não sei, compram de quem diz que sabe"
Caíque teme a reunião. O vendedor mostrou uma curva lisa de 36 meses. Renata não é ingênua: tem um corte de gastos para entregar até junho, e 450 por mês de economia resolvem metade dele. O vendedor também faz o seu trabalho, e tem meta para contratos longos. O próprio artigo de Green e Armstrong sugere que métodos difíceis de entender podem tranquilizar quem compra a previsão [@green2015].

Caíque troca a pergunta. Em vez de "quanto vamos gastar em três anos?", calcula "abaixo de que uso o contrato dá prejuízo?". Com 25% de desconto, a loja paga $0{,}75 \times 1.800 = 1.350$ por mês. Se o uso, a preço cheio, cair abaixo de 1.350, ela paga mais do que pagaria sem contrato. O menor mês do histórico foi 1.400. Está perto.

| Caminho | Ganha | Perde |
|---|---|---|
| Três anos, 1.800 por mês | 450 por mês | Se o uso cair, a loja paga por máquina vazia até o fim |
| Nada, até haver previsão melhor | Liberdade para mudar | O desconto inteiro |
| Um ano, 1.200 por mês, com 15% | 180 por mês; o limite de prejuízo desce para 1.020 | 270 por mês em relação à primeira |

Escolheram a terceira, e a perda foi escrita no papel: 270 por mês é o preço de não saber. Renata leva à direção uma economia menor e uma data. Em doze meses haverá 26 meses de histórico, e o erro de 12 meses será medido com mais do que dois casos. O critério para um contrato mais longo ficou pronto: o menor mês precisa ficar 30% acima do ponto de prejuízo. Quem decide é Renata. A outra metade desta história, a de tirar da parede um quadro que ia longe demais, está em [aula:naoescopo].

::: exercicio Um compromisso de dois anos
Uma escola de dança pode alugar um segundo salão por dois anos, com 20% de desconto, ou mês a mês. O preço cheio é 1.000. Ela existe há dez meses. Calcule o ponto de prejuízo em fração do tempo de uso, diga o que não dá para prever e proponha um caminho.
:::
::: solucao
Com desconto, paga 800 por mês durante 24 meses, ou 19.200. Mês a mês, pagaria 1.000 só nos meses em que usasse. O contrato perde se ela usar o salão em menos de $19.200/1.000 = 19{,}2$ meses, isto é, 80% do período. Dez meses de vida não mostram nem uma volta completa das férias. Um caminho: seis meses sem contrato, contando as turmas que não couberam no primeiro salão, e o contrato entra se faltar vaga em cinco dos seis.

**Correção, de 0 a 5.** Acha os 80% (2). Diz que o histórico não cobre o horizonte (1). O caminho tem número e data (1). Reconhece o que se perde em desconto (1).
:::

**Um degrau acima.** Quem é principal separa a pergunta que tem resposta, a do ponto de prejuízo, da que não tem, a dos três anos. Uma diretora olha quem carrega o erro: o vendedor ganha na assinatura, Renata ganha em junho, e a conta de máquina vazia cai no ano seguinte, talvez no colo de outra pessoa. Ela pede que o nome de quem assinou continue ao lado da linha até o fim do contrato.

## A pesquisa sobre detecção tem um problema de medida
Quem procura o melhor detector encontra artigos com notas altas. Renjie Wu e Eamonn Keogh examinaram as bases de teste mais usadas e acusaram quatro defeitos: problemas triviais, anomalias em densidade irreal, rótulos errados e anomalias amontoadas no fim da série. Em uma das coleções mais citadas, 316 de 367 séries se resolviam com **uma linha de código** [@wu2021]. Os autores concluem que boa parte do progresso anunciado pode ser ilusória.

Siwon Kim e colegas acharam outro furo, na contagem. Muitos artigos dão o acerto inteiro a um detector que marca um único ponto dentro de um episódio longo. Com essa regra, um detector que **sorteia** notas ao acaso ultrapassa métodos publicados [@kim2022].

O que fazer com isso em uma compra? Três pedidos ao vendedor: a lista de avisos que a ferramenta daria nos seus últimos seis meses; a mesma lista feita com a regra simples; e uma pessoa do seu time marcando quais teriam levado a uma ação. É um teste de uma tarde. Nenhum número de folheto o substitui.

Há trabalho específico sobre recursos de nuvem. Piotr Nawrocki e Mateusz Sus propõem limpar anomalias antes de prever o uso, avaliam em dados de mais de 1.700 máquinas virtuais e falam em redução de custo de cerca de 50% [@nawrocki2022]. Só consegui ler o resumo. Ele não diz contra que situação se mediu a metade, e sem isso o número não serve de promessa.

## O hospital já viveu a fadiga de alerta
"Aviso demais também é silêncio" parece frase de efeito. Na terapia intensiva, foi contado. Em um estudo de 31 dias, 461 pacientes geraram mais de 2,5 milhões de alarmes. Dos 12.671 alarmes de arritmia que enfermeiras pesquisadoras examinaram, 88,8% eram falsos [@drew2014].

Uma revisão sistemática reuniu 32 estudos. A parcela de alarmes que pedia alguma ação ia de menos de 1% a 36%. Dois estudos encontraram a relação que se temia: quanto mais alarmes sem ação uma enfermeira ouvia, mais ela demorava a responder ao seguinte [@paine2016]. As autoras e os autores são cautelosos: a evidência de fadiga ainda estava surgindo, e muitos estudos tinham alto risco de viés. Também listam o que parecia promissor sem estar provado, e duas dessas ideias servem à nuvem: alargar os limites e **atrasar o alarme** alguns segundos, para que o que se resolve sozinho não toque.

Em nuvem, um estudo examinou mais de 4 milhões de alertas em dois anos de operação de um grande provedor e entrevistou 18 pessoas de plantão. Nomeou seis defeitos: descrição vaga, gravidade enganosa, regra velha, alerta que liga e desliga, repetição e cascata [@yang2022]. São alertas de funcionamento, e não de custo. Os seis nomes, porém, cabem em qualquer lista de avisos de gasto. O terceiro é o mais comum em FinOps, por inferência desta aula: a regra foi escrita para um sistema que já mudou de tamanho.

## Quando o orçamento é apagado no fim do ano
A primeira passada disse que gastar menos do que o orçado também é um desvio. No governo americano, isso virou um experimento natural. O dinheiro não usado até o fim do ano fiscal é perdido. Jeffrey Liebman e Neale Mahoney acompanharam 14,6 milhões de compras federais. Na última semana do ano saíram 8,7% do gasto, quase cinco vezes a média das outras semanas. Em tecnologia, 12,3% [@liebman2017, p. 2-3].

O volume sozinho não prova desperdício. A qualidade, sim, dá um indício forte: entre 686 grandes projetos de tecnologia, os contratados na última semana tinham de 2,2 a 5,6 vezes mais chance de receber uma nota pior [@liebman2017, p. 3]. As páginas são da versão de trabalho de 2013. Um órgão que podia guardar a sobra para o ano seguinte não mostrava a queda de qualidade, com o aviso dos autores de que se trata de um órgão só e de poucos contratos.

O mecanismo não exige má-fé. Durante o ano, quem gerencia segura dinheiro por precaução, porque não sabe o que virá. No fim, a precaução perde a função e o dinheiro perde a validade na mesma semana. É o nosso cálculo dos meses que estouram, visto pelo avesso.

No Brasil, Marco Antonio Alves e João Henrique Pederiva mediram a mesma concentração no Executivo federal, de 2005 a 2012. Em dezembro eram empenhados, em média, 25,7% da despesa discricionária corrente do ano, quando novembro, o segundo maior mês, ficava em 8,5%. Na despesa de capital, dezembro concentrava **75,2%** [@alves2015, p. 270-271].

A explicação de quem gerencia era o atraso na aprovação da lei orçamentária. Os autores testaram: em anos em que a lei vigorou por mais tempo, dezembro não ficou menor. A correlação foi de +0,48 nas despesas correntes e de −0,09 nas de capital [@alves2015, p. 275]. São oito anos, uma amostra minúscula para qualquer correlação. Ela derruba a certeza da desculpa, e não prova outra causa. Os autores encontraram mais apoio para a demora dos créditos adicionais e para o hábito de basear cada orçamento no anterior.

Na nuvem, a versão corporativa disso tem uma forma própria. Em novembro sobra orçamento, e alguém compra um compromisso de três anos para "aproveitar". O gasto do ano fecha bonito e prende os próximos dois. A ordem certa dessa compra está em [aula:otimizar].

## Quem é avaliado pelo orçamento joga com o orçamento
Na pesquisa de Libby e Lindsay, adiar gastos necessários acontecia "às vezes" ou "com frequência" em 80% das empresas canadenses e 91% das americanas. Negociar alvos folgados, em 77% e 86% [@libby2010, p. 65]. São relatos sobre a própria unidade, e o assunto convida a contar menos do que se faz.

A academia chama o alvo folgado de **folga orçamentária**, e nem toda ela é trapaça. Vanessa Silva, em doutorado na Universidade Federal de Uberlândia, entrevistou 11 pessoas de duas empresas familiares e tratou a folga como algo que as pessoas constroem junto com as regras da casa [@silva2023]. São dois casos. A pergunta que ela abre serve a qualquer time: a folga está escrita, com tamanho e motivo, ou cada pessoa a esconde na sua linha?

A nuvem oferece jogos novos. Veja como ficam na prática:

- **Mudar a despesa de gaveta.** O teste vai para a conta de outro time, ou para um cartão corporativo.
- **Desligar no dia 28.** O ambiente volta no dia 1º, e o gráfico mensal mostra disciplina.
- **Prever alto.** O time erra sempre "para o lado bom" e é elogiado por economizar o que nunca ia gastar.
- **Trocar de unidade.** O estouro do total vira "custo por pedido", e no mês seguinte o contrário.

Nenhum se resolve com mais controle. O primeiro remédio é o de Jensen: separar a previsão da recompensa. O segundo é publicar o viés, com sinal, de cada previsão. Quem prevê alto todo mês aparece em três meses, sem acusação.

## A agência espacial que orçou a nuvem sem saber o que as pessoas baixariam
A Nasa guarda dados de satélites de observação da Terra e os oferece de graça. Em 2020, a auditoria interna examinou o plano de levar esse acervo para a nuvem. Nos centros próprios, um download a mais não custava nada além da estrutura já paga. Na nuvem, a agência passaria a pagar **cada vez** que alguém baixasse [@nasa2020].

O gasto acumulado até março de 2019 era de 3,2 milhões de dólares. A projeção para 2025 era de 29,1 milhões por ano, somados a 93 milhões para manter os centros antigos. A auditoria apontou que ainda não se sabia que dados iriam para a nuvem, e que não havia modelo de custo apoiado em experiência de uso e de saída de dados. Por isso, as projeções podiam estar baixas [@nasa2020, p. 13-14]. Uma única missão poderia gerar cerca de 6 milhões por ano só de saída [@nasa2020, p. 16].

O caso ensina três coisas sobre prever.

**O motor novo é o perigoso.** A equipe conhecia bem o custo de guardar. O custo de entregar era zero na estrutura antiga, e um número que sempre foi zero não aparece na planilha. Antes de uma migração, liste o que hoje é grátis.

**Quem causa o gasto está do lado de fora.** Nenhum ajuste interno controla quantas pesquisadoras baixam o acervo. A previsão por motor precisa prever pessoas.

**O corte barato fere a missão.** O relatório adverte que limitar downloads para conter custo tornaria os dados menos disponíveis para a ciência [@nasa2020, p. 13-14]. É a conta aparecendo em outro lugar, como em [aula:cortar].

A história tem um lado que pesa contra a auditoria: ela julgou projeções, e não um estouro que tenha acontecido. O órgão já estava encomendando modelos de saída de dados. Não sabemos, por esse documento, quanto a conta foi no fim. O preço da saída em si é assunto de [aula:egresscusto].

## Quem paga pelo desvio
**A pessoa que ligou o recurso.** O sábado poderia ter virado "a Paula custou 54". O fato útil é que o teste não tinha hora de desligar. Se a ficha tem campo para o nome de quem errou, em pouco tempo ninguém mais avisa que errou. Ponha o nome de quem vai consertar.

**O time que cresce.** Com orçamento fixo, o time cujo produto deu certo estoura, e o time cujo produto não vingou "economiza". Sem orçamento flexível, a tabela premia o segundo.

**Quem está de plantão.** Cada aviso novo é um pedaço da noite de alguém. Quem cria a regra deveria responder a ela por um mês.

**Quem usa o serviço.** Um corte automático por limite atingido derruba a página de quem pagou. A AWS permite ações automáticas quando um orçamento passa de um valor, entre elas restringir permissões e agir sobre máquinas específicas [@awsacoes]. Em ambiente de teste, é uma boa ideia. Em um serviço de saúde, o orçamento não pode ter esse poder sem que alguém responda pela consequência.

## Quando não usar esta aula
- **Gasto pequeno e estável.** Se a conta inteira cabe no custo de duas reuniões, um limite mensal e uma olhada resolvem por enquanto.
- **Serviço no primeiro mês.** Sem histórico, qualquer regra estatística é enfeite. Use um teto e uma pessoa olhando.
- **Decisão já tomada.** Se o orçamento não vai mudar e nada pode ser desligado, a previsão do estouro só serve para escolher culpado.
- **Custo de treinar um modelo grande ou de uma campanha única.** Isso se orça como projeto, com faixa, e não como série; veja [aula:faixa].

# agora
## Um roteiro de noventa minutos para a primeira segunda-feira
1. **Escolha uma série** (5 min). O maior gasto que tem dono conhecido.
2. **Pegue oito semanas** (15 min). Marque feriados, campanhas e testes. Escreva o motivo de cada dia retirado.
3. **Calcule o esperado por dia da semana** (10 min). Use a mediana.
4. **Meça a variação** (10 min). A diferença entre semanas vizinhas, como na seção "Quantos avisos aparecem quando nada está errado".
5. **Escolha o limite pelas duas contas** (15 min). Acima do ruído, e acima do custo de interromper dividido por $pT$. Vale o maior.
6. **Rode a regra no passado** (15 min). Conte os avisos de oito semanas. Pergunte ao dono quais mereciam ação.
7. **Acrescente a soma acumulada** (10 min), com o esperado congelado hoje e uma data para revê-lo.
8. **Escreva quem recebe, onde e o que pode desligar** (10 min).

Se só couber um passo, faça o sexto. Rodar a regra no passado ensina mais do que discutir o número.

## A conversa mensal, em quatro perguntas
| Pergunta | O que ela evita |
|---|---|
| Qual foi o viés e qual foi o tamanho do erro? | comemorar o erro que se cancelou |
| O que veio do volume, do uso por unidade e do preço? | cortar o crescimento |
| O que volta no mês que vem? | tratar sorte como tendência |
| Que decisão pedimos, a quem e até quando? | sair da reunião com um gráfico |

## O mesmo estouro, contado para três pessoas
A Caju gastou 2.150, com previsão de 1.800 e orçamento de 1.900. Os fatos são os mesmos. Muda a primeira frase.

**Para a direção.** "Passamos 250 do orçamento porque vendemos 15 mil pedidos a mais. Se as vendas continuarem assim, preciso de 200 por mês a mais até dezembro. Decidam até sexta: autorizar, ou escolher o que sai."

**Para o time técnico.** "Trezentos do desvio são pedidos. Outros 50 não têm explicação, e eles podem ser dois efeitos que se cancelam. Caíque confere o uso por mil pedidos até quarta."

**Para finanças.** "A previsão do próximo mês sobe para 2.100. O orçamento continua em 1.900 até a direção decidir. Não junte os dois na planilha."

Repare no 200 da primeira fala: é a diferença entre a nova previsão, 2.100, e o que está autorizado. A direção não precisa ouvir os 50. Precisa saber o que volta no mês que vem. Se alguém perguntar, o número está pronto. Como escrever para cada leitor é assunto de [aula:audiencia].

## Exercícios, da régua à banca
::: exercicio 1. Que tipo de desvio é este?
Diga se muda a previsão, o orçamento, o sistema ou nada. (a) Um cliente grande entrou e o uso subiu 15%, com receita. (b) Um disco de cópia foi criado e esquecido. (c) Um feriado derrubou o gasto de quinta. (d) O fornecedor reajustou o preço em 6%.
:::
::: solucao
(a) Muda a previsão de todos os meses seguintes. O orçamento pede uma decisão, com a receita ao lado. O sistema está bem.
(b) Muda o sistema. A previsão volta ao que era.
(c) Nada muda. O dia sai do histórico.
(d) Muda a previsão. O orçamento pede decisão, e aqui não há receita para mostrar. A resposta pode ser usar menos.
:::

::: exercicio 2. Escolher o limite
Uma série tem desvio diário de 6, e o esperado é a média de quatro semanas. Interromper custa 90, metade dos desvios é problema, e o painel é lido todo dia útil. (a) Qual a variação do desvio? (b) Que limite dá cerca de um aviso falso por ano? (c) Que limites a conta do custo pede em uma terça e em uma sexta à noite? (d) O que você configura?
:::
::: solucao
(a) $6\sqrt{1 + 1/4} = 6{,}7$.
(b) Um aviso falso em 365 dias é uma chance de 0,27% por dia, perto de 3 desvios: $3 \times 6{,}7 \approx 20$.
(c) Terça, com $T = 1$: $90/0{,}5 = 180$. Sexta à noite, com $T$ perto de 2,5: $90/(0{,}5 \times 2{,}5) = 72$.
(d) O maior dos dois critérios em cada dia: 180 em dias úteis e 72 no fim de semana, para interromper. Entre 20 e esses valores, o desvio entra em uma lista lida de manhã, sem interromper ninguém. São dois canais, e não um limite melhor.
:::

::: exercicio 3. A régua que acompanha, com outra janela
O esperado é a média do mesmo dia nas oito semanas anteriores, e o limite é 30. (a) Que subida diária constante a regra enxerga? (b) Aumentar a janela ajudou ou atrapalhou? (c) Por que não usar 52 semanas?
:::
::: solucao
(a) A diferença estaciona em $7g \times 9/2 = 31{,}5\,g$. Ela passa de 30 quando $g > 0{,}95$.
(b) Ajudou: com duas semanas e o mesmo limite, seria preciso $g > 2{,}9$. A régua mais lenta fica mais para trás, e a distância aparece.
(c) Ela seria sensível à subida, e também a qualquer mudança legítima. Passaria meses avisando depois de um crescimento combinado. Além disso, misturaria estações do ano. A soma acumulada com referência fixa faz o mesmo papel de um jeito que se pode zerar.
:::

::: exercicio 4. A nota que piora o orçamento
A empresa decide premiar os times pelo menor erro percentual médio. O gasto de um time é 60 em nove meses e 180 em três, sem aviso de quais. (a) Que número constante minimiza o erro percentual? (b) Que orçamento anual sai dele? (c) Qual é o gasto anual? (d) Proponha outra medida.
:::
::: solucao
(a) Entre 60 e 180, aumentar a previsão em 1 piora os nove meses baratos em 1/60 cada e melhora os três caros em 1/180 cada. A mudança é $9/60 - 3/180 > 0$: sempre piora. O melhor é 60.
(b) $12 \times 60 = 720$.
(c) $9 \times 60 + 3 \times 180 = 1.080$. O orçamento fica um terço abaixo.
(d) Viés e erro quadrático para o número do orçamento, e o erro dividido pelo da previsão ingênua para comparar times. Melhor ainda: não premiar. Publique as duas medidas e use-as para perguntar o que muda nos três meses caros.
:::

::: exercicio 5. Prova de que juntar ajuda até um ponto
Mostre que o desvio da média de $n$ erros de mesmo desvio $\sigma$ e correlação $\rho \geq 0$ é $\sigma\sqrt{(1+(n-1)\rho)/n}$ e que ele tende a $\sigma\sqrt{\rho}$. O que isso diz sobre contratar mais analistas para prever cada time?
:::
::: solucao
A variância da soma é $n\sigma^2 + n(n-1)\rho\sigma^2$. Divida por $n^2$: $\sigma^2\,\frac{1 + (n-1)\rho}{n} = \sigma^2\left(\frac{1-\rho}{n} + \rho\right)$. A raiz dá a fórmula. Com $n$ grande, a primeira parcela some e fica $\sigma\sqrt{\rho}$.
Mais analistas reduzem $\sigma$, o que ajuda, e não tocam em $\rho$. Uma pessoa que cuide das causas comuns, como preço, câmbio e calendário de campanhas, ataca o piso.
:::

## Uma questão de qualificação: a editora Jacarandá
::: exercicio 6. Um estouro, quatro histórias
A editora fictícia Jacarandá vende livros digitais. Os dados são inventados e se contradizem de propósito.

- Orçamento de nuvem do ano: 1,2 milhão, 100 mil por mês. Até junho, gastou 660 mil.
- A previsão do time, feita em janeiro, era de 95 mil por mês. O erro médio relatado, com sinal, é de "15%".
- A ferramenta nova prevê 1,46 milhão para o ano. O fornecedor mostra um R² de 0,97 e não mostra erro fora da amostra.
- Os downloads cresceram 12% desde janeiro. O gasto de junho foi de 128 mil; o de janeiro, 97 mil.
- Nos seis meses houve 214 avisos de anomalia. Nove viraram tarefa. Os outros foram fechados sem comentário.
- A gerente de plataforma recebe bônus se o ano fechar abaixo de 1,2 milhão. Ela propõe desligar o ambiente de homologação de outubro a dezembro.
- A diretora financeira propõe comprar em dezembro um compromisso de três anos "com o que sobrar".

Escreva uma página para a diretoria: quanto deve custar o ano, o que se sabe e o que não se sabe, e que decisões pedir. Diga o que faria você mudar de ideia.
:::
::: solucao
**O que os números sustentam.** Até junho, passou 10% do orçamento: 660 contra 600. Contra a previsão de 95, o desvio é de 90 mil, ou 16% do previsto de 570; o "15%" é próximo e, por ter sinal, não diz se os meses erraram para lados diferentes. Junho está 32% acima de janeiro, com 12% mais downloads. O custo por download subiu perto de 18%. Crescimento explica a parte menor.

**Quanto deve custar o ano.** Depende do que se repete. Se o segundo semestre ficar no nível de junho: $660 + 6 \times 128 = 1.428$ mil. Se continuar subindo no ritmo do primeiro, cerca de 6 mil por mês, passa de 1,55 milhão. Se metade da alta de junho for corrigida, por volta de 1,33 milhão. A ferramenta diz 1,46 milhão, dentro da faixa, e isso não a valida. Uma resposta honesta dá a faixa e o que a move.

**O que não se sabe.** Por que o uso por download subiu. Se é um lançamento, um defeito ou um recurso esquecido. E ninguém pode responder pela lista de avisos: 214 avisos com nove ações são 4% de aproveitamento, e a fila treinou o time a fechar sem ler.

**Decisões defensáveis.** Resposta A: pedir já um reforço para a parte ligada a downloads, investigar o resto em 30 dias e trazer o segundo pedido com causa. Resposta B: manter 1,2 milhão e pedir à direção que escolha o que sai, com o efeito de cada corte escrito. A escolha depende de o caixa ter ou não ter folga, e isso a diretoria sabe e o texto deve perguntar.

**O que recusar.** Desligar a homologação por três meses para salvar um bônus: o risco vai para as leitoras e para quem publica sem testar. Diga o conflito com respeito: a regra do bônus empurra qualquer pessoa para essa ideia. Comprar em dezembro com a sobra: não há sobra, e um compromisso sobre um uso inexplicado prende o problema por três anos.

| Critério | Pontos |
|---|---|
| separa volume de uso por unidade e mostra a conta | 2 |
| dá o ano em faixa, com a hipótese de cada ponta | 2 |
| trata o R² sem erro fora da amostra como insuficiente | 1 |
| lê os 214 avisos como falha da regra, e não do time | 1 |
| identifica o conflito do bônus sem acusar a pessoa | 1 |
| recusa as duas saídas ruins com motivo | 1 |
| separa previsão de orçamento no pedido à diretoria | 1 |
| diz o que mudaria a recomendação | 1 |

Perde pontos quem entrega um número só, quem propõe corte linear e quem troca de ferramenta como resposta.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Uma ferramenta de detecção acha mais problemas acionáveis do que a regra do mesmo dia da semana?

**Método.** Junte 12 meses de gasto diário de 20 a 40 séries, de uma empresa que autorize. Rode as duas regras no passado, ajustadas para dar o **mesmo número de avisos**. Misture os avisos das duas em ordem sorteada e apague a origem. Duas pessoas que conhecem os sistemas marcam cada aviso como "exigiria ação" ou "não".

**Medida.** Avisos acionáveis por aviso dado, em cada regra, e concordância entre as duas pessoas. Com o mesmo número de avisos, ninguém ganha gritando mais.

**Ameaças à validade.** A memória de quem avalia: um caso famoso será reconhecido. O que nenhuma das duas pegou fica invisível, e a comparação é relativa. Uma empresa não representa outras. Fixe as regras antes de olhar os resultados e publique os limites escolhidos.

**Ética.** As séries não devem levar nome de pessoa. Combine por escrito que os achados não entram em avaliação de desempenho.

# lembrar
## O debate: consertar o orçamento ou largá-lo?
::: debate A favor de largar
O orçamento anual foi feito para um mundo em que o gasto era decidido uma vez. Na nuvem, ele chega velho, convida ao jogo e gasta tempo: na pesquisa de Libby e Lindsay, a elaboração levava cerca de seis semanas no Canadá e dez nos Estados Unidos, na mediana [@libby2010, p. 61]. Uma previsão que se renova todo mês e uma regra por unidade fariam o trabalho sem o teatro.
:::

::: debate A favor de consertar
Frezatti argumenta que a ausência do orçamento cria problemas que não existiriam [@frezatti2005]. Alguém precisa dizer quanto dinheiro existe e escolher entre áreas. No setor público, largar nem é opção. E as empresas pesquisadas consertam: revisam no meio do ano, ajustam o alvo ao que ninguém controla.
:::

Entre os dois polos está a **previsão contínua**, refeita a cada mês ou trimestre para os doze meses seguintes. Tiina Henttu-Aho estudou três empresas industriais e encontrou dois usos: em um, ela trazia informação mais realista ao planejamento; no outro, servia para reforçar a supremacia do orçamento anual [@henttuaho2018]. A mesma técnica, dois resultados. O que decide é o que a chefia faz com a primeira previsão ruim. Se ela provoca ajuda, a seguinte será honesta.

A posição desta aula: **o alvo do ataque está errado**. O que adoece o orçamento é usá-lo para pagar pessoas e fingir que ele é uma previsão. Separe os três trabalhos, dê ao custo variável uma regra em vez de um valor, e o orçamento anual volta a ser o que faz bem: uma escolha sobre prioridades, com assinatura.

## Regra simples ou modelo que aprende?
| | Regra do mesmo dia | Modelo do provedor |
|---|---|---|
| explica por que avisou | sim, em uma frase | às vezes |
| aprende dois ritmos ao mesmo tempo | não | sim |
| precisa de manutenção | sim, de feriados e do padrão | menos |
| erra de um jeito previsível | sim | não |
| evidência independente de que é melhor em custo de nuvem | não encontramos | não encontramos |

A última linha é a mais importante. Não encontramos, nesta busca, uma comparação independente entre detectores em dados reais de cobrança. As duas críticas às bases de teste explicam parte do vazio [@wu2021; @kim2022]. Enquanto ele durar, a prova é a sua: o mesmo passado, as duas listas, alguém que conhece o sistema.

## O que está firme e o que é aposta
| Afirmação | Situação |
|---|---|
| Uma média que ignora a semana esconde e inventa desvios | demonstrado com os números da aula |
| A comparação com semanas recentes não vê subida lenta | provado aqui |
| Medianas de meses não somam a mediana do ano | provado aqui |
| Alarmes sem ação atrasam a resposta | dois estudos em hospitais; em custo, analogia |
| Dinheiro que vence no fim do ano é gasto pior | evidência forte em tecnologia no governo americano |
| Método complexo prevê melhor | depende: poucas equipes ganharam da conta simples |
| Prever bem reduz o gasto | ninguém deveria prometer; prever não é economizar |

## O que ainda está em aberto
::: aberto Quanto custa um aviso falso de custo?
**Por que está aberto.** A revisão hospitalar considera a evidência de fadiga ainda em formação [@paine2016]. Sobre avisos de gasto, não encontramos medida nesta busca.
**Como investigar.** Registrar, por seis meses, o tempo entre aviso e leitura, e relacioná-lo à parcela de avisos inúteis dos 30 dias anteriores, dentro da mesma equipe.
**Ameaça.** Semanas ruins trazem mais avisos e mais trabalho. O atraso pode vir do trabalho, e não da fadiga.
**O que mudaria a conclusão.** Se o atraso não crescer com os avisos inúteis, limites mais baixos ficam defensáveis.
:::

::: aberto Como medir um detector sem gabarito?
**Por que está aberto.** Os trabalhos que criticam as bases atuais propõem outras e outros protocolos, e o problema dos rótulos continua: alguém precisa dizer o que era anomalia [@wu2021; @kim2022].
**Como investigar.** Injetar desvios conhecidos, de tamanho e duração variados, em séries reais, e medir quanto dinheiro escapa até o aviso.
**Ameaça.** O desvio inventado pode ser mais fácil do que o verdadeiro. Misture com casos históricos documentados.
:::

::: aberto Deixar a sobra passar para o ano seguinte melhora o gasto com nuvem?
**Por que está aberto.** A evidência de Liebman e Mahoney sobre guardar a sobra vem de um órgão e de poucos contratos, como eles mesmos avisam [@liebman2017, p. 3].
**Como investigar.** Em uma empresa com muitas áreas, sortear quais podem levar a sobra para o trimestre seguinte e comparar o gasto da última semana.
**Ameaça.** Áreas conversam, e a direção pode cortar o orçamento de quem guardou. Se isso acontecer uma vez, ninguém guarda de novo.
:::

## O que mudaria a conclusão desta aula
A preferência por regras simples cairia se comparações cegas, em dados de cobrança, mostrassem ganho claro dos modelos. A recomendação de baixar o limite no fim de semana cairia onde existe corte automático seguro, porque aí $T$ é quase zero. E a insistência em separar previsão de recompensa perderia força se estudos em nuvem mostrassem times premiados pelo acerto prevendo melhor, sem jogar. Não encontramos nenhum.

## Leve isto para segunda-feira
- **Quando mostrarem um estouro:** "isto volta no mês que vem?".
- **Quando mostrarem um erro médio:** "com sinal ou sem? Em meses que a previsão já tinha visto?".
- **Quando pedirem um alerta novo:** "quem vai ler, o que essa pessoa pode desligar, e quantos avisos ele teria dado no trimestre passado?".
- **Quando o fim de semana for silenciado:** "quem olha até segunda?".
- **Quando sobrar orçamento:** "o que o número errado nos impediu de fazer?".

O sábado da Caju não foi achado por uma ferramenta melhor. Foi achado porque alguém escreveu, antes, quanto um sábado deveria custar.
