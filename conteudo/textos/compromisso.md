# ideia
## Três medidas, e só uma responde se valeu a pena
Um compromisso tem cinco partes: a **quantidade** prometida, o **desconto**, o **prazo**, o **alcance** (que uso conta para cumprir a promessa) e a **forma de pagar**. Quem negocia fala do desconto. Quem se arrepende, quase sempre, se arrepende do alcance ou do prazo.

::: definicao Compromisso de uso, para esta aula
Seja $x_t$ o uso no período $t$, a preço cheio 1 por unidade, e $q$ a quantidade prometida, com desconto $d$. O custo de $T$ períodos é
$$ C(q) = \sum_{t=1}^{T}\Big[(1-d)\,q + (x_t - q)^+\Big] $$
em que $(x_t-q)^+$ é o que passou da promessa, ou zero. A primeira parcela é paga com ou sem uso. É isso que faz dele um compromisso.
:::

Dessa fórmula saem três medidas. **Cobertura** $K$ é a parte do uso que recebeu desconto. **Utilização** $U$ é a parte da promessa que trabalhou. **Taxa efetiva de economia** $E$ é quanto a conta caiu em relação ao preço cheio. A documentação da FinOps Foundation usa a terceira para avaliar a estratégia inteira, e avisa que ela cai tanto com promessa parada quanto com uso descoberto [@fofcompromisso]. As três se ligam por uma conta curta.

::: teorema A economia é um produto
$$ E = K\left(1 - \frac{1-d}{U}\right) $$
Logo, há economia se, e somente se, $U > 1-d$.
:::

::: demonstracao
Seja $M = \sum_t \min(x_t,q)$ o uso atendido pela promessa e $X = \sum_t x_t$ o uso total. Então $K = M/X$ e $U = M/(qT)$, e o excesso é $X - M$.
O custo é $C = (1-d)qT + X - M$. Divida por $X$ e troque $qT$ por $M/U$: $C/X = (1-d)K/U + 1 - K$.
Como $E = 1 - C/X$, sobra $E = K - (1-d)K/U$, que é a fórmula. O sinal é o do parêntese, porque $K$ não é negativa.
:::

Ponha os números da rádio:

| Promessa | Cobertura | Utilização | Economia efetiva |
|---|---|---|---|
| 4 servidores | 62,7% | 100% | 18,8% |
| 5 servidores | 72,5% | 92,5% | 17,6% |
| 6 servidores | 80,4% | 85,4% | 14,5% |
| 8 servidores | 92,2% | 73,4% | 4,3% |
| 10 servidores | 100% | 63,75% | −9,8% |

A cobertura sobe de linha em linha e a economia cai. Um painel que mostra só a primeira coluna aplaude o pior contrato. A utilização, sozinha, engana do outro lado: prometer um único servidor dá utilização de 100% e economia de 4,7%. **Peça sempre a terceira coluna.**

## A mesma palavra cobre três contratos diferentes
"Compromisso" nomeia coisas que prendem você de jeitos distintos. O que muda é a pergunta "prometi exatamente o quê?".

| Família | O que se promete | O que ainda pode mudar | O que prende |
|---|---|---|---|
| por recurso | uma quantidade de certa máquina, em certa região | o programa que roda nela | a escolha técnica |
| por gasto em cada hora | um valor em dinheiro por hora | a máquina e, em alguns planos, a região e o serviço | gastar aquilo toda hora |
| por gasto total | um valor ao longo de anos, em toda a nuvem | quase tudo dentro da casa | continuar naquele fornecedor |

O Google Cloud descreve as duas primeiras como compromissos baseados em recurso ou em gasto, por um ou três anos [@gcpcuds]. A AWS vende a segunda com o nome de Savings Plans e oferece desconto maior no plano que prende a família da máquina e a região: até 72%, contra até 66% no mais flexível [@awsspfaq]. O padrão se repete no mercado: **quanto mais estreita a promessa, maior o desconto**. Esses tetos foram lidos em 28 de dezembro de 2026. "Até" é a palavra que importa neles, porque cada máquina e cada prazo têm o próprio número.

A terceira família é o acordo negociado. A autoridade britânica de concorrência o define como a promessa de um gasto mínimo ao longo de anos em troca de um percentual de desconto [@cma2025final, p. 564]. Ele e os outros dois se somam: a mesma empresa pode ter um acordo anual e, dentro dele, planos por hora.

Dois detalhes do plano por hora derrubam muita planilha. O que sobra em uma hora **não passa para a seguinte**, e a promessa é contada no preço com desconto, e não no preço cheio [@awsspregra]. Para cobrir um uso de 10 a preço cheio, com 30% de desconto, você promete 7. Quem promete 10 compra 43% a mais do que queria.

## Não é reserva de lugar, previsão nem orçamento
**Reserva de capacidade** garante que haverá máquina quando você pedir. Desconto não garante. A AWS diz, com todas as letras, que os Savings Plans não reservam capacidade [@awsspfaq]. Quem precisa das duas coisas contrata as duas.

**Previsão** diz o que você acha que vai usar, e pode mudar toda semana. Compromisso é o que você paga se a previsão falhar. Prever bem é a aula [aula:preverc].

**Orçamento** é um limite que a empresa se dá. O compromisso é um **piso** que ela dá a outra pessoa. Assinar um piso igual ao teto tira toda a margem de manobra do ano.

**Pagamento adiantado** muda quando o dinheiro sai, e não quanto foi prometido. As duas decisões são vendidas juntas e devem ser tomadas separadas.

## A ideia veio do gás, da luz e do trem
Contratos em que se paga mesmo sem retirar têm nome antigo: *take or pay*, pegue ou pague. Eles se espalharam no gás natural, onde alguém precisa abrir um poço e estender um duto antes de vender o primeiro metro cúbico.

Em 1985, Scott Masten e Keith Crocker propuseram uma leitura que ainda organiza o debate. A obrigação mínima serve para dar incentivo certo ao cumprimento, e existe uma porcentagem ótima dela, que depende das características da transação. Eles contrariavam a opinião comum, de que a cláusula era só um subproduto do preço controlado pelo governo. O controle, dizem, distorce a cláusula para cima: ela aparece *maior* do que o ótimo [@masten1985].

A pergunta que fica para a nuvem é direta: qual custo do fornecedor a sua promessa cobre? No duto, a resposta é visível. Na nuvem, a máquina que você devolve pode ser alugada a outra pessoa em minutos. Quando o bem se reaproveita com facilidade, a explicação pelo investimento específico enfraquece, e outras ganham peso. Elas vêm na próxima seção.

No Brasil, uma dissertação de direito da PUC-Rio examinou a cláusula nos contratos de energia e concluiu que ela é uma **cláusula de preço**: um modo de dividir risco, e não uma multa [@macedo2022]. A diferença tem efeito prático. Multa se discute como punição excessiva; preço se discute como desequilíbrio do contrato, e só quando algo extraordinário acontece. A autora ou o autor de um contrato de nuvem no Brasil deveria perguntar ao jurídico em qual das duas gavetas o texto cai. Esta aula não substitui essa consulta.

Quem administra um prédio grande no país já convive com o mesmo desenho. Na conta de luz de alta tensão, a distribuidora cobra o **maior** valor entre a demanda contratada e a medida [@ren1000, art. 294]. Pagar por potência que não se usou é rotina de escola, hospital e fábrica. Volto a esse contrato em "Linha a linha", porque ele tem uma peça a mais que ensina muito.

## Por que o fornecedor quer a sua promessa
A frase habitual é "porque assim ele planeja". Vale examinar.

**Planejamento.** Pesquisadores ligados à Microsoft olharam o uso faturado em centros de dados de um grande provedor e encontraram uma demanda quase plana: variação média perto de 2%, e a maior abaixo de 6% [@kilcioglu2017, p. 89]. Muitos clientes instáveis, somados, ficam estáveis. O provedor já tem boa parte da previsibilidade sem contrato nenhum. O estudo é de 2017, de um provedor só, e a procura recente por aceleradores para inteligência artificial pode ter mudado o quadro. Ainda assim, ele enfraquece a explicação única.

**Preço diferente para gente diferente.** A autoridade britânica trata o desconto condicionado como forma de discriminação de preço: quem aceita a condição paga menos, quem não aceita paga mais [@cma2025final, p. 565]. Quem tem uso firme e tempo para negociar se identifica sozinho, ao assinar.

**Dificultar a vida do rival.** É o argumento mais fino, e a conta está em "Quebre de propósito". Um desconto sobre o gasto inteiro cobra de quem quer sair um preço também sobre a parte que não poderia sair.

As três explicações convivem. O que muda entre elas é o seu poder na mesa. Se a promessa vale para o fornecedor por dificultar a troca, então a sua liberdade de trocar tem preço, e você pode cobrá-lo.

# imagine
## O passe já foi estudado, com nome e catraca
A pessoa que compra o passe e fica em casa não é invenção. Em três academias dos Estados Unidos, dois economistas cruzaram o contrato de 7.752 pessoas com a catraca, dia por dia, durante três anos. Quem escolheu a mensalidade acima de 70 dólares foi, em média, 4,3 vezes por mês. Saiu mais de 17 dólares por visita, quando havia um passe avulso a 10 [@dellavigna2006, p. 694]. Oito em cada dez dessas pessoas teriam pago menos por visita [@dellavigna2006, p. 695].

A explicação preferida no artigo é confiança demais em quem seremos amanhã. A pessoa promete pelo uso que *pretende* ter. Uma equipe que assina três anos de nuvem com base no crescimento do plano estratégico faz a mesma coisa, com mais zeros.

## Até o passe de trem virou teorema
A companhia ferroviária alemã vende um cartão, o Bahncard, que dá desconto em todas as viagens de um ano. Decidir quando comprá-lo, sem saber quantas viagens virão, deu nome a um problema estudado em computação. A compra de reserva na nuvem é uma versão dele, com muitas máquinas ao mesmo tempo [@wang2013, p. 3]. A resposta, que vem na parte "Linha a linha", serve para quem não tem previsão nenhuma.

## O que o ônibus esconde
**O passe é de uma pessoa; a promessa é da empresa.** Se você falta, ninguém usa o seu assento. Na nuvem, a hora que um time deixa livre pode atender outro. Por isso comprar junto muda a conta.

**O ônibus é o mesmo o ano inteiro.** A máquina prometida envelhece. Uma nova pode fazer o mesmo trabalho com menos horas, e a promessa continua contando as horas antigas.

**O passe tem um preço só.** Na nuvem, o prazo, a rigidez e a forma de pagar têm preços separados, e você escolhe em cada um.

**Ninguém reorganiza a vida para gastar o passe.** Empresas fazem isso. Perto do vencimento de um acordo anual, aparece a pergunta "em que mais podemos gastar?". É o sinal de que a promessa passou a decidir no lugar de quem a fez.

# preveja
## A média puxa a mão de quem decide
Muita gente responde 6, e quem responde 6 está em boa companhia. O problema da rádio tem nome: é o do **jornaleiro**, que decide de madrugada quantos jornais comprar sem saber quantos venderá. Maurice Schweitzer e Gérard Cachon puseram 34 estudantes de MBA para jogá-lo por trinta rodadas. A distribuição da procura era conhecida, com média 150. Não havia surpresa a adivinhar.

| Situação | Pedido ótimo | Pedido médio das pessoas |
|---|---|---|
| margem alta, faltar dói mais | 225 | 177 |
| margem baixa, sobrar dói mais | 75 | 134 |

Os dois erros vão na mesma direção: para o meio [@schweitzer2000, p. 411-412]. Nem repetição nem aula resolveram. O segundo experimento usou 44 estudantes que já tinham estudado esse problema no ano anterior [@schweitzer2000], e o resumo do artigo registra que retorno e treino não tiraram o desvio. Uma metanálise de 24 artigos confirmou a atração para o centro como fenômeno muito estável. O que ela contesta é a ideia de que o erro seja sempre maior em um dos lados, porque isso depende de como o jogo é montado [@zhang2019].

Prometer uso com desconto pequeno é a segunda linha da tabela: sobrar dói mais do que faltar. A previsão, então, é que as pessoas prometam **demais** e chamem o resultado de equilíbrio. Com desconto grande, acima de 50%, a situação vira a primeira linha, e o mesmo instinto faz prometer de menos. Transportar o achado de um laboratório para uma sala de compras é inferência desta aula.

## Gostar da conta fixa também empurra
Há uma segunda força. Anja Lambrecht e Bernd Skiera compararam a tarifa que as pessoas escolheram com a que sairia mais barata, em três bases de dados. A preferência pela tarifa fixa mais cara era mais comum e mais persistente do que o erro contrário. Três causas tiveram apoio [@lambrecht2006, p. 212]:

- **seguro**: pagar para não ter susto;
- **taxímetro**: o prazer de usar cai quando se vê o contador andar;
- **superestimação**: achar que se vai usar mais do que se usa.

As duas primeiras não são tolice. Uma cooperativa que precisa aprovar o orçamento em assembleia pode pagar um pouco mais por uma conta que não muda. O erro é pagar esse seguro sem saber que comprou um. Pergunte: *quanto aceitamos pagar a mais por ano para ter valor fixo?* Se ninguém disser um número, não era seguro, era hábito.

O mesmo estudo traz um aviso para quem está do outro lado da mesa: a preferência pela tarifa fixa não aumentou de modo relevante o abandono de clientes, e por isso dá lucro ao fornecedor no curto e no longo prazo. Já quem paga por uso a mais do que devia acaba indo embora. O mercado não corrige o primeiro erro por você.

## E a maioria pode estar errando para menos
Os dois achados sugerem excesso de promessa. Os dados de uma empresa de monitoramento mostram o outro lado. Entre os clientes dela, 67% das organizações usavam algum desconto por compromisso, contra 72% no ano anterior, e só 29% cobriam mais da metade do gasto que daria direito a ele [@datadog2024]. A fonte vende ferramenta de custos e a amostra é a própria clientela, então leia como indício.

Como conciliar? Uma leitura possível, que é desta aula: o erro para mais acontece **dentro da compra**, quando alguém já decidiu comprar e escolhe quanto. O erro para menos acontece **antes**, quando a decisão não tem dono e o preço cheio vence por omissão. O remédio de um piora o outro. Metas de cobertura curam a omissão e incentivam o excesso.

| Previsão comum | O que a conta diz |
|---|---|
| "o meio-termo é prudente" | o meio-termo é uma compra maior do que o piso |
| "desconto maior é negócio melhor" | só se a última unidade trabalhar mais do que $1-d$ do tempo |
| "sem promessa não há risco" | o risco vira certeza: preço cheio todo dia |
| "três anos é sempre arriscado demais" | depende da chance de o uso acabar, e ela se calcula |

A última linha surpreende bastante gente. A próxima parte faz a conta.

# rodar
## A conta se faz deitada
A reunião comparou três totais. Existe um caminho que mostra o porquê do vencedor, e ele cabe em papel quadriculado. Em vez de olhar momento por momento, olhe **servidor por servidor**. O primeiro só fica parado se ninguém usar nada. O décimo só trabalha no pico.

```svg alt="Dez linhas, uma por servidor, e oito colunas, uma por momento do dia. Os servidores 1 a 4 trabalham em todos os momentos, 100%. O quinto trabalha em 62,5%, o sexto em 50%, o sétimo e o oitavo em 37,5%, o nono e o décimo em 25%. Uma linha amarela separa o quarto do quinto" legenda="Leia por linha, e não por coluna. Cada linha é um servidor. Quadro cheio trabalhou, tracejado ficou parado. Com 30% de desconto, só as linhas com mais de 70% ficam abaixo da linha amarela."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><text x="150" y="22" font-size="15" text-anchor="middle" fill="#a9b7c6">momentos do dia</text><text x="352" y="22" font-size="15" text-anchor="middle" fill="#a9b7c6">trabalha</text><text x="28" y="47" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><rect x="46" y="32" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="76" y="32" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="106" y="32" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="136" y="32" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="166" y="32" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="196" y="32" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="226" y="32" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="256" y="32" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><text x="352" y="47" font-size="15" text-anchor="middle" fill="#e6edf3">25%</text><text x="28" y="70" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><rect x="46" y="55" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="76" y="55" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="106" y="55" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="136" y="55" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="166" y="55" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="196" y="55" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="226" y="55" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="256" y="55" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><text x="352" y="70" font-size="15" text-anchor="middle" fill="#e6edf3">25%</text><text x="28" y="93" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><rect x="46" y="78" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="76" y="78" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="106" y="78" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="136" y="78" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="166" y="78" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="196" y="78" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="226" y="78" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="256" y="78" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><text x="352" y="93" font-size="15" text-anchor="middle" fill="#e6edf3">37,5%</text><text x="28" y="116" font-size="15" text-anchor="middle" fill="#a9b7c6">7</text><rect x="46" y="101" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="76" y="101" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="106" y="101" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="136" y="101" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="166" y="101" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="196" y="101" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="226" y="101" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="256" y="101" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><text x="352" y="116" font-size="15" text-anchor="middle" fill="#e6edf3">37,5%</text><text x="28" y="139" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><rect x="46" y="124" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="76" y="124" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="106" y="124" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="136" y="124" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="166" y="124" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="196" y="124" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="226" y="124" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="256" y="124" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><text x="352" y="139" font-size="15" text-anchor="middle" fill="#e6edf3">50%</text><text x="28" y="162" font-size="15" text-anchor="middle" fill="#a9b7c6">5</text><rect x="46" y="147" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="76" y="147" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="106" y="147" width="26" height="18" rx="3" fill="none" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/><rect x="136" y="147" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="166" y="147" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="196" y="147" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="226" y="147" width="26" height="18" rx="3" fill="#6aaeff"/><rect x="256" y="147" width="26" height="18" rx="3" fill="#6aaeff"/><text x="352" y="162" font-size="15" text-anchor="middle" fill="#e6edf3">62,5%</text><text x="28" y="185" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><rect x="46" y="170" width="26" height="18" rx="3" fill="#34d399"/><rect x="76" y="170" width="26" height="18" rx="3" fill="#34d399"/><rect x="106" y="170" width="26" height="18" rx="3" fill="#34d399"/><rect x="136" y="170" width="26" height="18" rx="3" fill="#34d399"/><rect x="166" y="170" width="26" height="18" rx="3" fill="#34d399"/><rect x="196" y="170" width="26" height="18" rx="3" fill="#34d399"/><rect x="226" y="170" width="26" height="18" rx="3" fill="#34d399"/><rect x="256" y="170" width="26" height="18" rx="3" fill="#34d399"/><text x="352" y="185" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">100%</text><text x="28" y="208" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><rect x="46" y="193" width="26" height="18" rx="3" fill="#34d399"/><rect x="76" y="193" width="26" height="18" rx="3" fill="#34d399"/><rect x="106" y="193" width="26" height="18" rx="3" fill="#34d399"/><rect x="136" y="193" width="26" height="18" rx="3" fill="#34d399"/><rect x="166" y="193" width="26" height="18" rx="3" fill="#34d399"/><rect x="196" y="193" width="26" height="18" rx="3" fill="#34d399"/><rect x="226" y="193" width="26" height="18" rx="3" fill="#34d399"/><rect x="256" y="193" width="26" height="18" rx="3" fill="#34d399"/><text x="352" y="208" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">100%</text><text x="28" y="231" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><rect x="46" y="216" width="26" height="18" rx="3" fill="#34d399"/><rect x="76" y="216" width="26" height="18" rx="3" fill="#34d399"/><rect x="106" y="216" width="26" height="18" rx="3" fill="#34d399"/><rect x="136" y="216" width="26" height="18" rx="3" fill="#34d399"/><rect x="166" y="216" width="26" height="18" rx="3" fill="#34d399"/><rect x="196" y="216" width="26" height="18" rx="3" fill="#34d399"/><rect x="226" y="216" width="26" height="18" rx="3" fill="#34d399"/><rect x="256" y="216" width="26" height="18" rx="3" fill="#34d399"/><text x="352" y="231" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">100%</text><text x="28" y="254" font-size="15" text-anchor="middle" fill="#a9b7c6">1</text><rect x="46" y="239" width="26" height="18" rx="3" fill="#34d399"/><rect x="76" y="239" width="26" height="18" rx="3" fill="#34d399"/><rect x="106" y="239" width="26" height="18" rx="3" fill="#34d399"/><rect x="136" y="239" width="26" height="18" rx="3" fill="#34d399"/><rect x="166" y="239" width="26" height="18" rx="3" fill="#34d399"/><rect x="196" y="239" width="26" height="18" rx="3" fill="#34d399"/><rect x="226" y="239" width="26" height="18" rx="3" fill="#34d399"/><rect x="256" y="239" width="26" height="18" rx="3" fill="#34d399"/><text x="352" y="254" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">100%</text><path d="M14 168.5H388" stroke="#facc15" stroke-width="3"/><text x="200" y="284" font-size="15" text-anchor="middle" fill="#facc15">abaixo da linha amarela, prometer compensa</text></svg>
```

Cada linha é uma compra independente. Prometer o quinto servidor custa $0{,}7 \times 8 = 5{,}6$ por dia. Sem promessa, ele custaria 5, porque trabalha em cinco momentos. A promessa perde por 0,6. O sexto perde por 1,6, e o décimo por 3,6. Os quatro primeiros ganham 2,4 cada um, e $4 \times 2{,}4 = 9{,}6$ é exatamente a diferença entre 51 e 41,4.

A regra é a da aula, agora com o motivo à vista: **uma linha compensa quando trabalha em mais de $1-d$ do tempo**. Some só as linhas que compensam e você tem o melhor contrato. Ninguém precisa testar dez totais.

```svg alt="Duas curvas de custo do dia contra o número de servidores prometidos. Com 30% de desconto, o custo sai de 51, desce a 41,4 em quatro servidores e sobe até 56 em dez. Com 45%, desce a 36 em cinco servidores e sobe até 44" legenda="Procure o fundo de cada curva. O lado esquerdo desce em linha reta, o direito sobe devagar no começo. Errar por um servidor custa pouco; prometer o pico apaga o desconto de 30%."
<svg viewBox="0 0 400 280" font-family="system-ui"><rect width="400" height="280" fill="#0f1419"/><path d="M56 205H372" stroke="#2b3a4a" stroke-width="1.5"/><text x="48" y="209.8" font-size="15" text-anchor="end" fill="#a9b7c6">36</text><path d="M56 129H372" stroke="#2b3a4a" stroke-width="1.5"/><text x="48" y="133.8" font-size="15" text-anchor="end" fill="#a9b7c6">46</text><path d="M56 53H372" stroke="#2b3a4a" stroke-width="1.5"/><text x="48" y="57.80000000000001" font-size="15" text-anchor="end" fill="#a9b7c6">56</text><path d="M56 91H372" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="3 5"/><text x="210" y="82.80000000000001" font-size="15" text-anchor="middle" fill="#a9b7c6">sem promessa: 51</text><path d="M56 90.8L87 109.0L118 127.3L149 145.5L180 163.8L211 159.2L242 147.0L273 127.3L304 107.5L335 80.2L366 52.8" fill="none" stroke="#facc15" stroke-width="3.5"/><path d="M56 90.8L87 118.2L118 145.5L149 172.9L180 200.2L211 204.8L242 201.8L273 191.1L304 180.5L335 162.2L366 144.0" fill="none" stroke="#34d399" stroke-width="3.5" stroke-dasharray="8 5"/><circle cx="180" cy="163.8" r="7" fill="#facc15"/><text x="180" y="149.76000000000002" font-size="15" text-anchor="middle" fill="#facc15" font-weight="700">4</text><circle cx="211" cy="204.8" r="7" fill="#34d399"/><text x="211" y="190.8" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">5</text><text x="366" y="106.0" font-size="15" text-anchor="end" fill="#facc15" font-weight="700">30%</text><text x="366" y="185.04" font-size="15" text-anchor="end" fill="#34d399" font-weight="700">45%</text><text x="56" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="118" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">2</text><text x="180" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">4</text><text x="242" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="304" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">8</text><text x="366" y="242" font-size="15" text-anchor="middle" fill="#a9b7c6">10</text><text x="214" y="266" font-size="15" text-anchor="middle" fill="#a9b7c6">servidores prometidos</text></svg>
```

A forma da curva traz duas lições que a tabela esconde. O fundo é raso: com 30%, prometer 5 em vez de 4 custa 0,6 por dia. Errar por pouco quase não aparece. E os dois lados são desiguais: à direita, a curva sobe cada vez mais depressa. A precisão que vale comprar é a que evita o erro grande.

## Quem planeja usinas faz este desenho há meio século
O desenho deitado não nasceu na nuvem. Quem planeja o parque de geração elétrica resolve o mesmo problema com o nome de **curvas de seleção**, método publicado em 1969. Ordena-se a demanda do ano, corta-se em fatias de 1 MW e pergunta-se, para cada fatia, por quantas horas ela será usada. A fatia sempre ligada vai para a usina cara de construir e barata de operar. A que liga poucas horas vai para a usina barata de construir e cara de operar [@batlle2013, p. 2].

Troque usina por contrato. A promessa de três anos é a usina de base: caríssima parada, barata em uso contínuo. O preço cheio é a usina de ponta. A promessa de um ano fica no meio. Um bom conjunto usa as três, cada uma na sua altura.

A analogia traz também um aviso, porque o setor elétrico chegou ao limite do método antes de nós. A versão clássica supõe que só importa *quantas* horas a fatia trabalha, e não *quando*. Com vento e sol variando, as usinas passaram a ligar e desligar mais vezes, e esse liga e desliga custa. Batlle e Rodilla tiveram de acrescentar o custo dos ciclos à conta [@batlle2013, p. 1]. Na nuvem, o equivalente é o trabalho de adaptar um sistema para crescer e encolher. Se uma equipe gasta um mês para fazer a fatia do pico desligar à noite, esse mês entra na comparação. A regra da última unidade não o enxerga.

## O tempo também é uma linha
Agora vire o papel. Uma coluna é um mês, e a pergunta é por quanto tempo o servidor continuará sendo necessário. Os descontos a seguir são os que um estudo de 2025 levantou nas tabelas da AWS para famílias comuns de máquinas: 28% por um ano e 52% por três [@stokely2025, p. 4]. São uma referência para a conta, e não o preço de hoje.

| | Um ano | Três anos |
|---|---|---|
| parcela do preço cheio | 72% | 48% |
| total prometido, em meses de preço cheio | 8,64 | 17,28 |
| a promessa se paga depois de | 8,6 meses de uso | 17,3 meses de uso |

Olhe a terceira linha. A promessa de três anos precisa de **menos de um ano e meio** de uso contínuo para empatar com o preço cheio. O nome assusta mais do que a conta.

A comparação certa, porém, não é com o preço cheio. É com a melhor alternativa, que inclui comprar um ano de cada vez e parar quando o uso acabar.

| O servidor é necessário por | Anos avulsos | Três anos | Ganha |
|---|---|---|---|
| 12 meses | 8,64 | 17,28 | avulso |
| 18 meses | 14,64 | 17,28 | avulso |
| 24 meses | 17,28 | 17,28 | empate |
| 30 meses | 23,28 | 17,28 | três anos |
| 36 meses | 25,92 | 17,28 | três anos |

O empate cai em dois anos redondos, porque dois anos a 72% custam o mesmo que três a 48%. **Com esses descontos, a pergunta para quem cuida do sistema é: isto ainda estará aqui daqui a 24 meses?** Ela é mais fácil de responder do que "quanto vamos usar em três anos?".

## Quatro futuros, quatro estratégias
O caso da rádio tinha um futuro só. Vamos pôr quatro na mesa: o uso fica em 100; cai para 60 depois de um ano, porque uma máquina nova rende mais; cai para 40 depois de seis meses; ou acaba depois de um ano. E quatro estratégias: não prometer nada; prometer todo ano 80% do que se usa; montar uma **escada** de quatro degraus de 20, um por trimestre, renovando só o que couber; ou prometer 80 por três anos. O programa roda de verdade e você pode trocar os números. O uso e os futuros são inventados.

```python rodar
CHEIO, UM_ANO, TRES_ANOS = 1.00, 0.72, 0.48


def custo(uso, compras):
    total = 0
    for mes, x in enumerate(uso):
        ativas = [c for c in compras if c[0] <= mes < c[1]]
        prometido = sum(c[2] for c in ativas)
        total += sum(c[2] * c[3] for c in ativas)
        total += max(0, x - prometido) * CHEIO
    return round(total)


def anual(uso):
    # todo ano promete 80% do uso que vê no dia da compra
    datas = (0, 12, 24)
    return [(m, m + 12, 0.8 * uso[m], UM_ANO) for m in datas]


def escada(uso):
    # quatro degraus de 20, um por trimestre; cada um renova
    # só se o total prometido couber em 80% do uso do dia
    compras = []
    for degrau in range(4):
        mes = 3 * degrau
        while mes < 36:
            ativas = [c for c in compras if c[0] <= mes < c[1]]
            ja = sum(c[2] for c in ativas)
            cabe = ja + 20 <= 0.8 * uso[mes]
            if cabe:
                compras.append((mes, mes + 12, 20, UM_ANO))
            mes += 12 if cabe else 3
    return compras


futuros = {
    "estável": [100] * 36,
    "cai para 60": [100] * 12 + [60] * 24,
    "cai para 40": [100] * 6 + [40] * 30,
    "acaba": [100] * 12 + [0] * 24,
}
print(f"{'futuro':<13}{'nada':>6}{'anual':>7}{'escada':>8}{'3 anos':>8}")
for nome, uso in futuros.items():
    linha = [
        custo(uso, []),
        custo(uso, anual(uso)),
        custo(uso, escada(uso)),
        custo(uso, [(0, 36, 80, TRES_ANOS)]),
    ]
    print(f"{nome:<13}{linha[0]:>6}{linha[1]:>7}{linha[2]:>8}{linha[3]:>8}")
```

Leia por coluna. A de três anos é a mais barata em três dos quatro futuros, inclusive em dois em que o uso despenca. O desconto de 52% paga muita sobra: no segundo futuro, 20 unidades ficam paradas por 24 meses e ela ainda ganha. No último, ela é a pior de todas, pior do que não ter prometido nada.

A escada, elogiada em quase toda apresentação, não vence em nenhuma linha. Ela fica perto da melhor em um caso e perde de não fazer nada quando tudo acaba, porque três dos quatro degraus foram comprados durante o ano. Ela custa caro no começo, quando a maior parte do uso ainda está a preço cheio. O que ela compra é outra coisa: a cada três meses existe um dia em que dá para parar.

```svg alt="Em cima, uma barra única de doze meses com um só vencimento, no mês 12. Embaixo, quatro barras que começam nos meses 0, 3, 6 e 9 e vencem nos meses 12, 15, 18 e 21, com renovação tracejada" legenda="Cada traço amarelo é um dia em que você pode mudar de ideia. A compra única tem um. A escada tem um por trimestre, e paga por isso ficando descoberta no começo."
<svg viewBox="0 0 400 286" font-family="system-ui"><rect width="400" height="286" fill="#0f1419"/><text x="200" y="24" font-size="15" text-anchor="middle" fill="#fb8b8b" font-weight="700">uma compra só</text><rect x="44" y="36" width="163" height="34" rx="5" fill="#fb8b8b"/><path d="M207 30V76" stroke="#facc15" stroke-width="4"/><text x="217.2" y="58" font-size="15" text-anchor="start" fill="#facc15">decide tudo aqui</text><text x="200" y="108" font-size="15" text-anchor="middle" fill="#34d399" font-weight="700">escada de quatro degraus</text><rect x="44.0" y="120" width="160.2" height="19" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="208.7" y="120" width="160.2" height="19" rx="4" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><path d="M207 116V143" stroke="#facc15" stroke-width="4"/><rect x="84.8" y="146" width="160.2" height="19" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="249.5" y="146" width="119.4" height="19" rx="4" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><path d="M248 142V169" stroke="#facc15" stroke-width="4"/><rect x="125.6" y="172" width="160.2" height="19" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="290.3" y="172" width="78.6" height="19" rx="4" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><path d="M289 168V195" stroke="#facc15" stroke-width="4"/><rect x="166.4" y="198" width="160.2" height="19" rx="4" fill="#34d399" stroke="#34d399" stroke-width="2"/><rect x="331.1" y="198" width="37.8" height="19" rx="4" fill="none" stroke="#34d399" stroke-width="2" stroke-dasharray="5 4"/><path d="M330 194V221" stroke="#facc15" stroke-width="4"/><text x="44.0" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">0</text><text x="84.8" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">3</text><text x="125.6" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">6</text><text x="166.39999999999998" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">9</text><text x="207.2" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">12</text><text x="248.0" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">15</text><text x="288.79999999999995" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">18</text><text x="329.59999999999997" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">21</text><text x="370.4" y="250" font-size="15" text-anchor="middle" fill="#a9b7c6">24</text><text x="200" y="274" font-size="15" text-anchor="middle" fill="#a9b7c6">mês</text></svg>
```

## O arrependimento ajuda quando não há probabilidade
Falta decidir sem saber qual futuro vem. Um critério antigo é o do **arrependimento**: em cada futuro, quanto a sua escolha custou a mais do que a melhor escolha para aquele futuro?

| Futuro | Nada | Anual | Escada | Três anos |
|---|---|---|---|---|
| estável | 1.498 | 692 | 792 | 0 |
| cai para 60 | 1.018 | 427 | 617 | 0 |
| cai para 40 | 298 | 54 | 29 | 0 |
| acaba | 269 | 0 | 360 | 691 |
| **pior caso** | **1.498** | **692** | **792** | **691** |

O anual e o de três anos empatam no pior caso. Quem não consegue pôr número nenhum nos futuros fica sem resposta aqui, e isso é informação: a decisão depende da **chance de o uso acabar**. Dá para achar o ponto de virada. Se só existissem o primeiro e o último futuros, três anos ganhariam enquanto a chance $p$ de acabar cumprisse $691\,p < 692\,(1-p)$, ou seja, abaixo de 50%. Se o outro futuro possível fosse a queda para 60, a conta seria $691\,p < 427\,(1-p)$, e o limite cairia para 38%.

Leve a pergunta nesse formato para a reunião. "Você acha que há mais de um terço de chance de desligarmos isto em um ano?" recebe resposta. "Três anos é arriscado?" recebe opinião.

::: limite O que o programa deixa de fora
O preço cheio fica igual por três anos, quando costuma haver máquina nova e tabela nova. A promessa vale para qualquer máquina, o que só é verdade nos planos flexíveis, com desconto menor. Ninguém reaproveita a sobra. O dinheiro de amanhã vale o mesmo que o de hoje. As duas primeiras simplificações favorecem o prazo longo; a terceira o prejudica.
:::

## Pagar adiantado é um empréstimo, e tem taxa
O fornecedor costuma dar um pouco mais de desconto a quem paga tudo no começo. Aceitar é emprestar dinheiro a ele. Compare a taxa com a da sua empresa.

Doze parcelas mensais de 1, trazidas para hoje com juro de 15% ao ano, valem 11,13. Pagar à vista só empata se o preço à vista for 7,2% menor do que a soma das parcelas. Com juro de 10%, o corte é de 5%; com 20%, de 9,3%. No estudo de 2020 sobre a AWS, o plano de um ano à vista tinha 40% de desconto, e a versão sem entrada, de 3 a 4 pontos a menos [@ambati2020, p. 2]. Pagar 60 em vez de 63 ou 64 é pagar de 4,7% a 6,3% a menos. Compensa para quem consegue dinheiro a 10%, e não para quem consegue a 15%. Em um país de juro alto, a antecipação raramente se paga. A técnica de trazer valores para hoje está em [aula:vpl].

Há um segundo custo, que não aparece na taxa. Dinheiro que saiu não volta se o uso acabar, e fica mais difícil renegociar com quem já recebeu.

# linhas
## Linhas 1 e 3: a prova da regra, com o futuro incerto
A regra "mais de $1-d$ do tempo" foi mostrada com oito momentos conhecidos. Ela vale também quando o uso é incerto, e a prova é a mesma ideia das linhas do desenho.

::: teorema Regra da última unidade
Seja $x_t \ge 0$ o uso inteiro e aleatório no período $t$ e seja $q$ inteiro. Defina $\phi_k = \frac{1}{T}\sum_{t}\Pr(x_t \ge k)$, a fração esperada do prazo em que a unidade $k$ trabalha. O custo esperado é mínimo quando se prometem todas as unidades com $\phi_k > 1-d$, e nenhuma com $\phi_k < 1-d$.
:::

::: demonstracao
Todo inteiro $x$ é a soma dos degraus que ele alcança: $x = \sum_{k\ge1}\mathbf{1}[x \ge k]$. Do mesmo modo, $(x-q)^+ = \sum_{k>q}\mathbf{1}[x\ge k]$, porque só contam os degraus acima de $q$.
Tome a esperança do custo e troque a ordem das somas, o que é permitido porque os termos não são negativos:
$$ \mathbb{E}\,C(q) = \sum_{k=1}^{q}(1-d)\,T \;+\; \sum_{k>q} T\,\phi_k $$
Cada unidade $k$ aparece em uma só das somas. Prometida, custa $(1-d)T$; a preço cheio, custa $T\phi_k$. O custo mínimo escolhe a menor parcela para cada $k$.
Falta ver que essa escolha tem a forma "todas até $q$". Como $x_t \ge k+1$ implica $x_t \ge k$, a sequência $\phi_k$ nunca cresce. Se a unidade $k$ compensa, todas as anteriores compensam.
:::

Três consequências que a fórmula entrega de graça.

**A dúvida entra na mesma conta que o horário.** Um servidor que trabalha 100% do tempo, mas tem 40% de chance de ser desligado no quinto mês, tem $\phi = 0{,}6 + 0{,}4\times 5/12 = 0{,}77$. Contra um desconto de 30%, ainda compensa. Não é preciso somar uma "margem de segurança" por cima.

**A ordem dos acontecimentos não importa para o total.** A fração parada pode vir das madrugadas ou do fim do contrato. O dinheiro é o mesmo; a conversa que se tem para reduzi-la é outra.

**Correlação entre horas não muda o ótimo esperado.** Ela muda o tamanho do susto. Duas empresas com o mesmo $\phi_k$ têm o mesmo melhor $q$, e uma delas pode passar um ano inteiro com a promessa parada. Quem não aguenta o susto promete menos, e deve chamar isso de preferência por risco menor.

Com uso contínuo, a condição vira $\Pr(x > q) = 1-d$: a fração do tempo em que o uso passa da promessa deve igualar o preço relativo dela. É o ponto crítico do jornaleiro, com outra roupa. Um estudo da Snowflake escreve o mesmo problema como a área acima e abaixo de uma linha horizontal, com pesos diferentes, e acha o mínimo por computador [@stokely2025, p. 4].

## Cada fatia com o seu prazo
A regra da última unidade escolhe *quanto*. Falta escolher *por quanto tempo*, e a resposta também é por fatia. Para cada uma, pergunte a quem cuida do sistema a chance de ela ainda ser usada daqui a um ano e daqui a dois. Suponha, para simplificar, que o uso só acabe no aniversário do contrato, e que no aniversário você saiba.

Seja $s_1$ a chance de a fatia sobreviver ao primeiro ano e $s_2$ a de sobreviver ao segundo. Comprar um ano de cada vez custa, em meses de preço cheio, $8{,}64\,(1 + s_1 + s_2)$ com 28% de desconto. Três anos de uma vez custam 17,28 com 52%. O prazo longo ganha quando

$$ s_1 + s_2 > \frac{17{,}28}{8{,}64} - 1 = 1 $$

A regra cabe na memória: **some as duas chances; se passar de 1, três anos**. Com outros descontos, refaça a divisão e troque o 1.

| Fatia | Fica após 1 ano | Fica após 2 anos | Soma | Prazo |
|---|---|---|---|---|
| banco de dados central | 95% | 90% | 1,85 | três anos |
| servidores do site atual | 80% | 40% | 1,20 | três anos |
| ambiente do projeto novo | 60% | 30% | 0,90 | um ano |
| pico do fim do mês | trabalha 20% do tempo | | | nenhum |

As chances são inventadas. O segundo caso merece demora: há 60% de chance de o site não existir no terceiro ano, e mesmo assim o prazo longo ganha na média. Ganha por pouco: $8{,}64 \times 2{,}2 = 19{,}0$ contra 17,28. Uma chance de 55% no lugar dos 80%, e a soma cai para 0,95. Quando a soma fica entre 0,8 e 1,2, a estimativa é frágil demais para decidir por ela, e o desempate pode vir do caixa, do contrato público ou do cansaço da equipe.

A última linha lembra a ordem. A fatia precisa passar primeiro pelo corte do tempo de uso, e só então pelo do prazo. Nenhum prazo salva uma máquina que trabalha 20% das horas.

## Uma regra rival: esperar também vale dinheiro
A regra da última unidade diz "prometa se o ganho esperado for positivo". A teoria das decisões irreversíveis discorda da palavra "se". Robert McDonald e Daniel Siegel estudaram quando fazer um investimento que não se desfaz, com ganho e custo incertos. A regra "invista se o benefício passa do custo" ignora o valor de esperar para saber mais. Nas simulações deles, com parâmetros razoáveis, pode ser ótimo esperar até o benefício valer o **dobro** do custo [@mcdonald1982].

Quem tem razão? As duas, em situações que dá para distinguir.

| | A regra da última unidade é suficiente | Esperar tem valor |
|---|---|---|
| a informação chega | nada de novo virá no prazo | uma decisão ou medição tem data marcada |
| a espera custa | a perda de cada mês a preço cheio é alta | poucos meses a preço cheio |
| o contrato | vence logo | prende por anos |

A nuvem tem uma particularidade a favor da pressa: esperar custa todo mês o desconto perdido. Espere um mês com 28% e você paga 0,28 a mais por unidade. Suponha que uma decisão de arquitetura saia em três meses e que haja 30% de chance de ela eliminar o uso ali mesmo. Prometer hoje um ano custa 8,64 em qualquer caso. Esperar custa 3 e, com 70% de chance, mais 8,64 pelos doze meses seguintes. Para comparar prazos iguais, conte os doze primeiros meses e atribua a eles nove doze avos da segunda promessa: $3 + 0{,}7 \times 6{,}48 = 7{,}54$. Esperar ganha por 1,10.

Baixe a chance de eliminar o uso para 10% e a conta vira: $3 + 0{,}9 \times 6{,}48 = 8{,}83$, contra 8,64. O ponto de virada está em 13%. **A espera se justifica quando existe uma data em que você saberá algo que pode mudar a resposta.** "Vamos esperar para ver" sem data não é opção, é preço cheio por omissão. O raciocínio geral está em [aula:opcoes].

## Linha 3: por que a compra é de todos
A aula [aula:finops] explica por que o uso se decide nos times e o desconto se compra no centro, e apoia a segunda metade no volume. Eis a prova.

::: teorema Juntar nunca custa mais
Dois times usam $a_t$ e $b_t$ e prometeriam, separados, $q_a$ e $q_b$. Uma promessa única de $q_a+q_b$, com o mesmo desconto, atende os dois com custo menor ou igual.
:::

::: demonstracao
A parte prometida custa o mesmo: $(1-d)(q_a+q_b)$. No excesso, $a_t - q_a \le (a_t-q_a)^+$ e o mesmo para $b$. Some: $a_t+b_t-q_a-q_b \le (a_t-q_a)^+ + (b_t-q_b)^+$. O lado direito não é negativo, então também é maior ou igual à parte positiva do esquerdo. Isso vale em cada $t$, e portanto na soma.
:::

A diferença aparece quando um time folga na hora em que o outro aperta. Uma equipe usa 10 máquinas nos quatro momentos do dia, e outra usa 10 nos quatro da noite. Sozinhas, cada máquina trabalha 50% do tempo, nada compensa a 30%, e a conta é 80. Juntas, usam 10 o tempo todo, prometem 10 e pagam 56. **O desconto de 30% existia para a empresa e para nenhum dos times.**

O teorema tem um rodapé. Ele fala do total, e cala sobre quem fica com o ganho. Se a economia cai na conta do time que por acaso estava usando a máquina coberta, os outros se sentem roubados. Como repartir é assunto de [aula:showback]. Na AWS, o plano atende primeiro a conta que o comprou, e a sobra vai para as outras conforme a preferência de compartilhamento configurada [@awsspregra].

## Linha 3, de novo: o desconto não é um número só
Nos planos por gasto, cada tipo de uso tem o seu desconto. A documentação da AWS explica a ordem: a promessa é gasta primeiro no uso com a **maior** porcentagem de economia, depois no seguinte [@awsspregra]. Para o cliente, é a melhor ordem possível em cada hora. Ela tem uma consequência que o vendedor costuma omitir: **cada real prometido a mais rende menos do que o anterior**.

Use o exemplo da própria documentação, com taxas hipotéticas [@awsspregra]:

| Fatia, na ordem | Preço cheio por hora | Economia | Promessa que a cobre |
|---|---|---|---|
| máquinas r5 | 4,00 | 30% | 2,80 |
| Fargate | 22,40 | 25% | 16,80 |
| máquina m5 com Windows | 10,00 | 18% | 8,20 |
| Lambda, duração | 22,50 | 15% | 19,13 |

A primeira fatia compensa se for usada em mais de 70% das horas. A última exige mais de 85%. O teorema continua valendo, fatia por fatia, com o $d$ de cada uma. A média ponderada dos descontos, que é o que a proposta comercial mostra, não serve para decidir o tamanho da compra. Quem decide é a **última** fatia.

## Linha 4: o contrato de luz que cobra dos dois lados
"O que passar dele paga preço cheio." Na nuvem, passar é caro na medida do desconto perdido. Na demanda de energia, passar é punido. A regra da agência reguladora cobra o maior valor entre a demanda contratada e a medida [@ren1000, art. 294]. Se o consumidor passa de 105% do contratado, paga ainda o excedente vezes **duas** vezes a tarifa [@ren1000, art. 301].

Qual é a melhor promessa aí? Deixe a tolerância de 5% de lado por um momento. Com tarifa 1, o custo de um mês é $\max(x,q) + 2(x-q)^+$. Aumentar $q$ em uma unidade custa 1 nos meses em que o uso ficou abaixo, e poupa 2 nos meses em que passou. No ótimo, os dois lados se igualam:

$$ \Pr(x<q) = 2\,\Pr(x>q) \quad\Longrightarrow\quad \Pr(x>q) = \tfrac{1}{3} $$

O resultado contraria o instinto de quem administra o prédio. **Sem a tolerância, o uso deveria passar do contratado em cerca de quatro meses por ano.** Quem nunca passa está contratando demais. A tolerância mexe no número. Com doze meses de demanda de 300 a 410, subindo de 10 em 10, a melhor promessa passa a ser 381: três meses ficam acima dela, e só um paga ultrapassagem. O ano custa 4.687, contra 4.920 de quem contrata o pico de 410. Os números são inventados; a regra foi lida no texto consolidado em 28 de dezembro de 2026.

Universidades brasileiras estudam esse ajuste há anos. Uma dissertação da UFRN procurou a demanda ótima do campus central com algoritmo genético e conferiu o resultado testando todas as possibilidades [@azevedo2019]. O teste exaustivo é a parte que você pode copiar hoje: com um ou dois números a escolher, uma planilha percorre todos. Reserve o método sofisticado para quando houver muitas fatias e prazos.

Agora compare com a nuvem. Com 28% de desconto, o uso deve passar da promessa em 72% do tempo. No contrato de luz, em 33%. Os dois são "comprometa-se e pague a diferença", e o ponto certo sai de dois números: quanto custa sobrar e quanto custa faltar. **Copiar a porcentagem de cobertura de outra empresa é copiar a resposta de outro contrato.**

## Linha 5: decidir sem previsão nenhuma
Yara diz "vocês cobrem 100% do uso", e a rádio tinha um ano de registros para responder. E quem acabou de começar? A computação estuda essa pergunta há décadas com o nome de aluguel de esqui: alugar todo dia ou comprar o par, sem saber quantos dias de neve virão. Mede-se uma regra pelo pior caso: quantas vezes mais ela pode custar do que a decisão de quem conhecesse o futuro.

::: teorema A melhor garantia sem previsão
Uma máquina será necessária por um tempo desconhecido $L \le T$. O preço cheio é 1 por mês, e a promessa de $T$ meses custa $B = (1-d)T$, sem devolução. Entre as regras sem sorteio, a melhor garantia possível é de $\min\{2,\ 1/(1-d)\}$ vezes o custo ideal. Se $d \le 50\%$, quem a alcança é a regra "nunca prometa". Se $d \ge 50\%$, é a regra "pague preço cheio até gastar $B$ e então prometa".
:::

::: demonstracao
Conhecendo $L$, o melhor custo é $\min(L,B)$.
**Nunca prometer** custa $L$. A razão só passa de 1 quando $L > B$, e o pior caso é $L = T$: $T/B = 1/(1-d)$.
**Esperar e prometer** custa $L$ se $L \le B$, que é o ideal. Se $L > B$, custa $B + B$, contra um ideal de $B$: razão 2.
**Nada faz melhor.** Uma regra sem sorteio ou nunca promete, e tem razão $1/(1-d)$ no pior caso, ou promete em algum momento $s$. Nesse caso, imagine que o uso acabe logo depois. A regra pagou $s+B$, e o ideal era $\min(s,B)$. Como $s$ e $B$ são ambos maiores ou iguais a esse mínimo, a razão é de pelo menos 2.
:::

Wang, Li e Liang resolveram a versão difícil, com muitas máquinas, contratos que vencem e um desconto $\alpha$ sobre cada hora usada depois da entrada. A regra de esperar garante $2-\alpha$ vezes o ideal, e uma versão com sorteio garante $e/(e-1+\alpha)$; eles provam que não há garantia melhor nesse modelo [@wang2013, p. 2]. No contrato em que tudo é pago pela promessa, $\alpha = 0$: o dobro, ou 1,58 com sorteio.

O teorema desta aula acrescenta um cuidado sobre os preços de hoje. O resultado famoso é útil quando a promessa sai muito barata perto do uso contínuo. Com 28% de desconto por um ano, **nunca prometer** custa no máximo 39% a mais do que o ideal, e a regra de esperar pode custar o dobro. Com 52% por três anos, as duas garantias quase se encontram: 2,08 e 2. A leitura prática: **desconto raso só vale com previsão. Sem ela, preço cheio é a escolha defensável por mais tempo do que os painéis sugerem.**

A garantia olha para o pior caso, e a vida costuma ser mais gentil. A pesquisa recente tenta juntar os dois mundos: aproveitar a previsão quando ela é boa e manter um teto de prejuízo quando ela falha. Um trabalho de 2024 fez isso para o cartão de trem, com a garantia escrita em função do erro da previsão [@zhao2024].

Sem algoritmo, dá para copiar a parte boa da ideia. Para um sistema novo, marque a data em que o preço cheio já terá pago a promessa. Quando ela chegar, você terá meses de registros e uma pergunta concreta: isto continua? O valor da espera está na informação que ela traz.

## O contrato público tem uma linha a mais
O modelo de contratação de nuvem dos órgãos federais brasileiros define **recursos reservados** como aqueles com plano de consumo por período e desconto, pagos adiantados ou por mês. O item 26.4 manda a fiscalização garantir que o período de reserva **não ultrapasse a vigência do contrato** [@portaria5950].

A regra evita que o órgão fique devendo a um intermediário com quem já não tem relação. Ela também tem preço. Um contrato no segundo ano, com um ano pela frente, não pode comprar três anos, ainda que o uso seja certo. A leitura é desta aula: a data da licitação decide parte do desconto, e vale pôr a reserva no planejamento, antes do edital. Texto de publicação no Diário Oficial. Confira alterações com a área de contratações.

# quebre
## Dois contratos reais, e o que os separou
Quem erra uma promessa de nuvem raramente publica o erro. Nesta busca não encontramos uma empresa que divulgasse quanto pagou por gasto de nuvem prometido e não feito. Encontramos dois contratos do mesmo desenho, contados em relatório a investidores.

**Uma promessa abaixo do ritmo.** Em abril de 2021, o Pinterest se comprometeu a comprar pelo menos 3,25 bilhões de dólares da AWS até abril de 2029, e a pagar a diferença se não chegasse lá. Faltavam 2.513 milhões em setembro de 2022 [@pinterest2022]. Dois anos depois, faltavam 1.279,1 milhões [@pinterest2024].

Faça a conta que o relatório não faz. Em 24 meses, a empresa abateu 1.233,9 milhões, ou 51 por mês. Dali até o fim, precisava de 1.279,1 em 55 meses, ou 23 por mês. A promessa pedia **menos da metade** do ritmo que a empresa já tinha. O risco de sobra era pequeno desde cedo. Em junho de 2026, muito antes do vencimento, veio um novo compromisso, de 4 bilhões até 2031 [@pinterest2026].

O caso dá um exemplo de folga. Ele não prova que o contrato foi bom: o desconto não é público, e ninguém de fora sabe se um piso menor teria conseguido o mesmo preço. Também não se sabe quanto do novo acordo pesou na escolha de continuar onde estava.

**Uma promessa que ficou quando o negócio saiu.** A canadense Tucows revendia telefonia móvel e tinha volume mínimo contratado com uma operadora. Em 2020 vendeu a maior parte dos clientes desse serviço. O contrato com a operadora ficou, e o grupo pequeno que restou não gera volume para cumpri-lo. A empresa registrou 0,3 milhão de dólares em penalidades em 2023 [@tucows2023] e 1,3 milhão em 2024, e avisou que esperava mais até o fim do contrato [@tucows2024]. No relatório de 2023, ela conta que só conseguiu adiar parte do aumento das penalidades, sem reduzi-las [@tucows2023].

É telefonia, e não nuvem, e o mecanismo é idêntico. O uso não caiu por erro de previsão de tráfego. Caiu porque a **empresa mudou de forma**. Nenhuma série histórica de uso por hora avisaria. A pergunta que pega esse caso é de diretoria: *há venda, fusão, encerramento ou troca de estratégia possível dentro do prazo?* Quem compra o compromisso costuma ser a última pessoa a saber.

## A ferramenta olha para trás, e a máquina anda para a frente
Toda recomendação automática nasce do uso passado. O estudo da Snowflake mostra o que ela deixa de ver, com três anos de dados de uma grande plataforma que roda em três nuvens [@stokely2025]:

- a demanda do conjunto de máquinas mostrado cresceu 58% ao ano, e mesmo assim **caiu em 37% das semanas** [@stokely2025, p. 5];
- nas duas semanas de Natal e Ano-Novo, o uso ficou em média 8% menor do que nas duas anteriores [@stokely2025, p. 5];
- a troca de geração de máquina reduziu o tempo mediano das consultas entre 20% e 50%, conforme o fornecedor [@stokely2025, p. 3].

O terceiro item é o mais traiçoeiro, porque é boa notícia. Se a máquina nova faz o trabalho em 30% menos tempo, você precisa de cerca de 30% menos horas dela. Uma promessa de quantidade, feita para a máquina velha, passa a sobrar no dia da melhoria. O mesmo vale para um programa que ficou mais rápido. **Prometer uso é apostar que ninguém da engenharia fará um bom trabalho nesse pedaço.** Pergunte a eles antes.

O artigo resolve isso prevendo várias janelas à frente e ficando com o **menor** nível recomendado entre elas, já que a promessa pode crescer e não pode encolher [@stokely2025, p. 6]. A regra cabe em uma folha: calcule o piso da semana, do trimestre e do ano, com as mudanças conhecidas, e prometa o menor dos três.

Os autores trabalham na empresa que usa o método, e o ganho total não é informado em dinheiro. O que publicaram de graça é o conjunto de dados, e isso permite conferir.

## A escada rende pouco no exemplo de quem a recomenda
Comprar em parcelas com vencimentos espalhados é o conselho mais repetido. O mesmo estudo o defende e mediu o ganho em quatro semanas de fim de ano: 1,1%, no melhor caso, com vencimentos perfeitos [@stokely2025, p. 7]. Na nossa simulação, a escada perdeu da compra única de três anos em todos os futuros, menos no que acaba.

Isso não a derruba. Diz para que ela serve. A escada é **seguro**: troca um pouco de economia por uma data de saída a cada trimestre. Ela vale mais quando o futuro é nebuloso e a empresa cresce, e pode valer nada para um piso que ninguém pretende desligar. O conselho também depende de quem compra. Uma equipe de três pessoas com doze contratos pequenos esquece uma renovação, e uma renovação esquecida custa mais do que 1,1%.

## A saída existe, com letra miúda
"Se der errado, a gente vende" ou "devolve". Confira, na fonte, o que isso quer dizer hoje. Lido em 28 de dezembro de 2026:

| Saída | Regra oficial | O que atrapalha |
|---|---|---|
| devolver um plano da AWS | até 7 dias, no mesmo mês, para promessas de até 100 dólares por hora [@awsspdevolve] | comprar no dia 30 deixa um ou dois dias |
| idem, para contas da AWS Brasil | plano com entrada, total ou parcial, **não pode** ser devolvido [@awsspdevolve] | a regra geral que circula em apresentações não vale aqui |
| cancelar reserva no Azure | até 50 mil dólares cancelados em 12 meses; sem multa hoje, e a página avisa que pode haver uma de 12% [@azuredevolve] | o teto é de toda a conta de cobrança |
| revender reserva na AWS | taxa de 12% sobre o valor de entrada, 30 dias de carência, conta em banco dos Estados Unidos [@awsrevenda] | é preciso achar quem compre |

Sobre a última linha há medição. Três pesquisadores acompanharam esse mercado de revenda por quase dois anos. O tipo de máquina mais anunciado na maior região ficava **mais de quatro meses** à venda [@ambati2020, p. 5]. Era um modelo de geração anterior: as pessoas vendem o que envelheceu, e quem compra quer o novo. A mesma razão que faz você querer sair faz o comprador não querer entrar. Os dados são de 2018 a 2020.

Trate a devolução como conserto de erro de digitação, e nunca como estratégia de saída.

## O piso em outra moeda
Uma promessa em dólar, paga por uma organização que recebe em reais, esconde uma segunda aposta. O uso pode ficar exatamente no previsto e o piso subir. Suponha uma promessa de 100 mil dólares por ano, com câmbio de 5 na assinatura e de 6 no segundo ano. O piso passa de 500 para 600 mil reais, sem uma máquina a mais. Os números são inventados.

Sem promessa, a alta também chega, só que existe reação: desligar, reduzir, mudar. Com promessa, a parte presa sobe inteira. **O compromisso tira de você a resposta ao câmbio, justamente quando ela faria falta.** Três perguntas ajudam: em que moeda a promessa está escrita, em que moeda a fatura é paga, e quem na empresa cuida do risco cambial das outras compras. Se existe essa pessoa, ela deveria ver este contrato. O tratamento formal desse risco pede um profissional de finanças.

## O que a lei brasileira oferece a quem se arrepende
Pouco, e convém saber antes. O Código Civil permite pedir o fim de um contrato continuado quando a prestação fica excessivamente onerosa, com extrema vantagem para o outro lado, por acontecimento **extraordinário e imprevisível** [@codigocivil, art. 478]. Quem recebe o pedido pode evitar o fim oferecendo condições mais justas [@codigocivil, art. 479]. Há também a correção do valor pelo juiz, por motivo imprevisível [@codigocivil, art. 317].

Leia a exigência do ponto de vista de quem assinou. O uso caiu porque a engenharia melhorou o programa, ou porque o produto não vendeu. Nada disso parece extraordinário, e a cláusula existe justamente para dizer quem fica com esse risco. A dissertação da PUC-Rio admite a teoria nesses contratos e pede análise caso a caso [@macedo2022]. Há ainda a pergunta de qual lei rege o contrato, porque muitos indicam a de outro país.

O mesmo código proíbe, como regra, convencionar pagamento em moeda estrangeira, com exceções em lei especial [@codigocivil, art. 318]. Se a fatura vem de fora ou de uma empresa brasileira, o tratamento muda. São perguntas para o jurídico **antes** da assinatura. Lemos o texto de 2002 no portal da Câmara; confira a redação vigente. Isto não é orientação jurídica.

## Quando a meta é cobertura
Suponha que o painel do trimestre cobre 80% de cobertura. A equipe da rádio chega lá prometendo 6, e a conta sobe de 41,4 para 43,6. Meta cumprida, dinheiro perdido. É o mecanismo de [aula:goodhart], e aqui dá para medi-lo em centavos.

A cópia pública da FinOps Foundation, de abril de 2024, traz números de referência: manter a utilização perto de 80% nas promessas por recurso, e procurar compras que se paguem em até nove meses [@fofcompromisso]. Teste os dois com a fórmula desta aula.

**Utilização perto de 80%.** Com desconto de 28%, só há economia acima de 72%. Uma promessa com 80% de uso rende $1 - 0{,}72/0{,}8 = 10\%$ do que cobre, em vez de 28%. Com 52%, a mesma utilização rende 40%. O número é fraco em um caso e aceitável no outro. E vale para a promessa inteira: a última unidade pode estar perdendo dinheiro enquanto a média parece boa.

**Nove meses.** Em um contrato de um ano, pagar-se em nove meses quer dizer $12(1-d) \le 9$, ou $d \ge 25\%$. Em um de três anos, quer dizer $d \ge 75\%$, acima do maior teto que a AWS anuncia para computação. A regra, lida ao pé da letra, proíbe todo contrato de três anos. Ela é um filtro contra risco, e quem a adota deve saber que decidiu isso.

Nenhuma das duas metas tem estudo por trás na página. Use as três medidas juntas, por fatia, e ponha na meta a economia efetiva.

## Um erro de método que infla a economia
Uma dissertação da UFJF propôs escolher a demanda contratada de energia da universidade com previsão e otimização. O texto conclui que seria possível economizar 150.962 reais, ou 4,7% da conta anual [@teixeira2017, p. 47]. O trabalho é cuidadoso em mostrar os números, e é isso que permite achar o problema.

O custo do contrato proposto foi calculado sobre a demanda **prevista**, e comparado com a conta **real**. Parte da "economia" é a previsão ter ficado abaixo do que aconteceu. A própria página traz o teste que faltava: com a demanda real, e o melhor contrato possível para ela, a economia seria de 44.178 reais, ou 1,4%. Esse segundo número inclui uma restrição técnica de ultrapassagem, e a versão prevista com a mesma restrição prometia 109.367, ou 3,4% [@teixeira2017, p. 47]. Na comparação justa, a promessa era duas vezes e meia o teto.

O erro mora em quase toda planilha de compromisso. "Vamos economizar 30%" costuma multiplicar o desconto pelo uso *previsto*. Exija a conta em três colunas: custo previsto, custo com o uso que aconteceu, e melhor custo possível com o uso que aconteceu. A distância entre a segunda e a terceira é o que a previsão errou.

## O desconto que pesa sobre quem quer sair
A autoridade britânica de concorrência passou quase dois anos olhando os acordos de gasto total. Entre clientes do Azure no Reino Unido, tinham acordo de 5% a 10% dos que gastavam menos de 1 milhão de dólares, e de 90% a 100% dos que gastavam mais de 20 milhões [@cma2025final, p. 466]. Entre os grandes, é a regra.

O argumento contra eles cabe em um exemplo do relatório. Um cliente tem 1.000 unidades que não consegue tirar do fornecedor e 30 que poderia levar para outro. O acordo dá 2% sobre tudo se ele chegar a 1.030. Se levar as 30 embora, perde o desconto também sobre as 1.000. O rival precisa cobrir essa perda sozinho: $0{,}02 \times 1.030 / 30$, ou **69% de desconto**. Se o cliente tivesse 100 unidades presas, em vez de 1.000, seriam 9% [@cma2025final, p. 570].

```svg alt="Duas barras. Na de cima, 1.000 unidades presas ao fornecedor e 30 em disputa: o rival precisa de 69% de desconto. Na de baixo, 100 presas e as mesmas 30 em disputa: o rival precisa de 9%" legenda="A fatia amarela tem o mesmo tamanho nas duas barras. O desconto de 2% sobre tudo pesa conforme o azul, e é o rival que precisa cobri-lo. Exemplo numérico da autoridade britânica de concorrência."
<svg viewBox="0 0 400 254" font-family="system-ui"><rect width="400" height="254" fill="#0f1419"/><text x="20" y="32" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">1.000 presas</text><rect x="20" y="40" width="300" height="36" rx="4" fill="#6aaeff"/><rect x="324" y="40" width="9" height="36" rx="2" fill="#facc15"/><text x="20" y="100" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">o rival precisa dar 69%</text><text x="20" y="142" font-size="15" text-anchor="start" fill="#6aaeff" font-weight="700">100 presas</text><rect x="20" y="150" width="30" height="36" rx="4" fill="#6aaeff"/><rect x="54" y="150" width="9" height="36" rx="2" fill="#facc15"/><text x="20" y="210" font-size="17" text-anchor="start" fill="#e6edf3" font-weight="700">o rival precisa dar 9%</text><text x="200" y="240" font-size="15" text-anchor="middle" fill="#facc15">amarelo: 30 unidades em disputa</text></svg>
```

A conclusão final surpreende quem para no exemplo. A autoridade decidiu que os acordos, **como são aplicados hoje**, não prejudicam a concorrência, porque a análise quantitativa indicou que rivais ainda conseguem competir. E deixou o aviso: o quadro muda se a parte presa crescer ou se os descontos forem reforçados [@cma2025final, p. 564]. Vários números que sustentam a conclusão aparecem apagados na versão pública.

Para você, a conta serve de outro jeito. Ela mede o seu **preço de saída** antes de assinar. Some o que não dá para tirar, o que dá, e calcule que desconto o segundo fornecedor precisaria oferecer. Se passar de 30%, a concorrência pelo seu próximo sistema já acabou. O que fazer com a dependência em si é assunto de [aula:lockin].

## Depois de assinar, o preço muda de natureza
Prometido o piso, a hora parada custa zero a mais. Isso cria um efeito bom e um ruim.

O bom: trabalho que pode esperar cabe de graça no vale. Na Snowflake, o nível ótimo deixava cerca de 4,3% da capacidade prometida sem uso, concentrada nos fins de semana, e um levantamento interno achou perto de 5% da carga que poderia ser empurrada para esses horários [@stokely2025, p. 7-8].

O ruim: "já está pago" vira argumento contra qualquer melhoria. Desligar um sistema inútil não baixa a conta deste mês, e o painel de economia mostra zero. A melhoria continua valendo, por dois motivos: ela libera a promessa para outro uso, que deixará de pagar preço cheio, e ela diminui a **próxima** compra. A ordem entre reduzir e prometer é a aula [aula:otimizar].

## Quem perde
**Quem herda o contrato.** Três anos passam do mandato de muita gente. Quem assina mostra a economia no primeiro trimestre; quem chega depois explica a sobra. Registre no contrato interno quem decidiu, com que informação e o que faria mudar.

**O time que queria mudar.** Com o piso assinado, uma proposta de redesenho passa a competir contra máquinas "gratuitas". A economia da compra sai do orçamento de inovação de alguém, e essa linha não aparece.

**Quem não alcança o desconto.** Preço condicionado cobra mais de quem não pode se comprometer: o projeto social com verba anual, a empresa nova, o laboratório público com edital de doze meses. O preço de tabela que essas pessoas pagam é, em parte, o que torna o desconto das outras possível. Afirmar quanto exigiria dados que os fornecedores não publicam.

## O que a evidência sustenta
| Afirmação | O que existe | Confiança |
|---|---|---|
| a regra da última unidade é ótima | prova, dadas as hipóteses | alta |
| comprar junto custa menos ou igual | prova | alta |
| pessoas puxam a decisão para a média | experimentos e metanálise, em laboratório | alta no laboratório, média na nuvem |
| escada economiza | um caso de quatro semanas, contado pela empresa | baixa como economia, razoável como seguro |
| dá para revender o que sobrou | medição de 2018 a 2020, em um fornecedor | média, e desatualizada |
| cobertura alta indica maturidade | não encontramos estudo que ligue uma coisa à outra | nenhuma |

# agora
## Uma página para levar à reunião
Preencha antes de falar com o fornecedor. O exemplo é da rádio.

| Campo | Preenchido | Quem responde |
|---|---|---|
| fração do tempo em que a última unidade trabalha | servidor 4: 100%; servidor 5: 62,5% | quem tem o registro de uso, por hora |
| corte, $1-d$ | 70% | a proposta |
| mudança técnica conhecida no prazo | troca de sistema em estudo, sem data | quem planeja o sistema |
| mudança de negócio possível no prazo | nenhuma até a renovação da concessão | coordenação |
| chance de o uso acabar antes da metade do prazo | uma em dez | as duas pessoas acima, em separado |
| melhor alternativa | renovar ano a ano, e não o preço cheio | tesouraria |
| economia efetiva esperada | 18,8% | conta desta aula |
| quem recebe o aviso de queda e de vencimento | Moacir, 90 dias antes | coordenação |
| o que faria a gente não renovar | utilização abaixo de 90% por um mês | todos |

Duas instruções de uso. Peça a chance de o uso acabar às pessoas **em separado**, por escrito, antes da reunião; depois que a primeira fala, as outras ajustam. E escreva a melhor alternativa. Comparar com o preço cheio faz qualquer contrato parecer bom.

**Quando não usar.** Se o gasto elegível é menor do que o custo de duas reuniões por ano, compre um piso evidente por um ano e siga. Se há corte de uso em andamento, termine o corte primeiro. Se o sistema é novo, espere os registros.

## Sete perguntas ao fornecedor
1. O desconto é sobre quantidade, sobre gasto por hora ou sobre gasto total? O que conta para cumprir?
2. A sobra de uma hora, de um mês ou de um ano passa para o período seguinte?
3. Qual é o desconto da **última** fatia que estou comprando, e não o médio?
4. Se vocês lançarem uma máquina mais barata, a promessa vale para ela?
5. O que acontece se vendermos esta parte da empresa, ou se formos comprados?
6. Em que condições posso devolver, transferir ou reduzir, e vale para contas do Brasil?
7. Há aviso antes do vencimento, e o que ocorre se ninguém responder: renova ou volta ao preço cheio?

A quinta é a do caso da telefonia. A resposta oral não serve. Peça a cláusula.

## A conversa em que o número muda de dono
Diálogo inventado, em uma cooperativa de crédito fictícia.

**Fornecedor:** "Seu relatório mostra 58% de cobertura. O mercado trabalha com 80."
**Iara, infraestrutura:** "Qual é o uso da última fatia para chegar a 80?"
**Fornecedor:** "Eu teria que ver."
**Iara:** "Eu vi. Ela trabalha 55% das horas. Com 28% de desconto, eu perco 17% em cada real dessa fatia. Onde vocês fecham em três anos, com 52%, ela ganha."
**Benedito, finanças:** "Três anos eu não assino. O conselho decide em março se fundimos com a cooperativa vizinha."
**Iara:** "Então o piso por um ano, e a fatia de cima espera março."

O dado técnico mostrou que a fatia compensaria. O dado do negócio, que só Benedito tinha, mudou a resposta. Nenhum dos dois estava no painel. A conta de Iara: a fatia rende 0,55 e custa 0,72, então perde 0,17 por unidade prometida.

## Exercícios, do básico à qualificação
::: exercicio 1. Qual contrato é melhor?
Os dois têm 30% de desconto. O contrato A tem cobertura de 70% e utilização de 95%. O B tem cobertura de 90% e utilização de 78%. Calcule a economia efetiva de cada um.
:::
::: solucao
A: $0{,}70 \times (1 - 0{,}70/0{,}95) = 18{,}4\%$. B: $0{,}90 \times (1-0{,}70/0{,}78) = 9{,}2\%$.
O B cobre mais e economiza a metade. Um painel de cobertura escolheria o B.
:::

::: exercicio 2. A máquina que talvez saia
Uma máquina será usada o ano inteiro com 60% de chance. Com 40%, será desligada no fim do quinto mês. Vale prometê-la por um ano com desconto de 28%? E com 20%?
:::
::: solucao
A fração esperada é $0{,}6 + 0{,}4 \times 5/12 = 0{,}767$. Com 28% o corte é 72%, e a promessa compensa. Com 20%, o corte é 80%, e não compensa.
O resultado vale para a média. Em quatro de cada dez casos a empresa se arrepende. Se isso acontece uma vez só e o valor é grande, a preferência por não sofrer o susto é legítima, e deve ser dita.
:::

::: exercicio 3. Contra quem você compara?
Um servidor durará 36 meses com chance de 40%, ou 12 meses com chance de 60%. Descontos de 28% por um ano e 52% por três. No fim do primeiro ano, você saberá qual é o caso. Compare preço cheio, três anos e um ano de cada vez.
:::
::: solucao
Preço cheio: $0{,}4\times36 + 0{,}6\times12 = 21{,}6$ meses.
Três anos: 17,28, sempre. Pela regra da última unidade, $\phi = 0{,}4 + 0{,}6/3 = 60\%$, acima do corte de 48%: compensa **contra o preço cheio**.
Um ano de cada vez: $0{,}4 \times 25{,}92 + 0{,}6 \times 8{,}64 = 15{,}55$. É a menor.
A regra compara prometer com não prometer. Ela não enxerga a terceira opção, que é decidir de novo com mais informação. O valor dessa espera, 1,73 mês aqui, é o que [aula:opcoes] chama de opção.
:::

::: exercicio 4. Demonstre
Mostre que, se o desconto subir de $d$ para $d' > d$ com o mesmo uso, o melhor nível de promessa nunca diminui. Depois, mostre com um exemplo que ele pode ficar igual.
:::
::: solucao
O conjunto de unidades que compensam é $\{k : \phi_k > 1-d\}$. Como $1-d' < 1-d$, toda unidade que passava do corte antigo passa do novo. O conjunto cresce ou fica igual, e o melhor $q$ é o seu tamanho.
Exemplo: na rádio, subir de 30% para 35% leva o corte de 70% para 65%. O quinto servidor trabalha 62,5% e continua fora. Só a partir de 37,5% de desconto ele deixa de dar prejuízo.
Consequência para a mesa: um desconto um pouco maior pode não mudar nada na sua compra, e ainda assim baixa o preço do que você já compraria. Negocie antes de decidir a quantidade.
:::

::: exercicio 5. Prova de qualificação: a rede de farmácias Buriti
Os dados são fictícios e se contradizem de propósito. O uso, em unidades de preço cheio por hora, repete toda semana: 620 em 60 horas comerciais, 480 em 60 horas de noite de dia útil, 360 nas 48 horas do fim de semana. O painel recomenda prometer 480, porque a média é 496. O desconto é de 28% por um ano e de 52% por três. A engenharia vê metade de chance de concluir no oitavo mês uma troca que corta todo o uso em 35%. A finanças quer três anos, "para ter previsibilidade". Uma diretora diz, em conversa de corredor, que há negociação para vender a rede, e o comprador usa outra nuvem. Escreva a recomendação em uma página.
:::
::: solucao
**O nível, primeiro.** A fatia até 360 trabalha 100% das horas. A de 360 a 480 trabalha $120/168 = 71{,}4\%$. A de 480 a 620, 35,7%. Com 28%, o corte é 72%: a fatia do meio perde, por muito pouco (395,6 contra 394,9 por hora). O painel usou a média e chegou perto por sorte. Com 52%, o corte é 48%, e ela passaria se nada mudasse. Com metade de chance da troca, a fração cai para $(71{,}4\% + 71{,}4\%\times 8/36)/2 = 43{,}7\%$: fica fora também. O nível a discutir é 360, ou menos.

**Três futuros.** Custo médio por hora ao longo de 36 meses, com a venda acontecendo no fim do primeiro ano:

| Estratégia | Nada muda | Troca no oitavo mês | Venda em 12 meses |
|---|---|---|---|
| A: 360 por três anos | 308,5 | 214,9 | 218,0 |
| B: 360 por um ano, depois reavaliar | 394,9 | 289,4 | 131,6 |
| C: 234 por três anos e 126 por um | 338,8 | 233,2 | 187,8 |
| nada | 495,7 | 360,8 | 165,2 |

O número 234 é o piso depois da troca, $360 \times 0{,}65$. Pior arrependimento: A, 86,4; B, 86,4; C, 56,2.

**Resposta defensável A.** Se a diretoria nega a venda, três anos sobre 360 ganha nos dois futuros que restam, até com a troca. O medo da engenharia não justifica o prazo curto, porque o desconto paga a sobra.

**Resposta defensável B.** Se a venda é provável, um ano. O limite: contra o futuro em que nada muda, B ganha quando a chance de venda passa de 50%.

**Resposta defensável C.** Se ninguém pode falar, C limita o dano. O preço dela é ficar 30,2 acima do melhor quando nada muda.

**O que decide.** Uma pergunta à presidência: "há alguma operação societária possível em 12 meses?". Conversa de corredor não entra no documento como fato. Entra como pergunta feita por quem pode fazê-la, porque pode ser informação sigilosa.

| Critério | Pontos |
|---|---|
| calcula por fatia, e recusa a média | 2 |
| separa o corte de um ano do corte de três | 1 |
| põe a troca técnica dentro da fração esperada | 2 |
| compara com renovar ano a ano, e não só com preço cheio | 2 |
| trata a venda como incerteza com pergunta e dono, sem expor o boato | 2 |
| diz o que faria mudar de ideia | 1 |

Uma resposta com qualquer das três conclusões pode tirar a nota inteira. Perde pontos quem confunde "previsibilidade" com economia: o contrato longo fixa o piso, e o que passa dele continua variando.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** Quanto uma regra simples de compra perde para a melhor compra possível, conhecido o futuro?

**Dado.** O conjunto público de demanda normalizada de máquinas divulgado com o estudo da Snowflake, com cerca de três anos por hora [@stokely2025]. Não pede acesso a empresa nenhuma.

**Método.** Percorra a série no tempo, sem olhar para a frente. A cada mês, aplique cinco regras: piso das últimas quatro semanas; média; regra da última unidade sobre os últimos três meses; menor nível entre várias previsões; nunca prometer. Meça o custo com o uso que aconteceu e divida pelo melhor custo com o futuro conhecido. Repita para descontos de 20% a 60%.

**Hipótese que pode falhar.** Que o piso recente, a regra mais boba, fique a menos de 5% da mais elaborada na maior parte dos descontos. A curva de fundo raso sugere isso.

**Ameaças à validade.** É uma empresa, em crescimento de 58% ao ano, o que perdoa quem promete demais. Repita com a série invertida no tempo, como teste de encolhimento. A demanda é a soma de milhares de clientes e fica mais lisa do que a de uma empresa comum. E as regras foram propostas depois de ver o artigo: escolha-as por escrito antes de abrir o dado.

# lembrar
## O debate: comprar desconto é FinOps ou é o caminho de menor esforço?
::: debate A favor de começar pelo compromisso
Ele não pede que ninguém mude programa nenhum. Uma pessoa, com um relatório, baixa a conta em uma semana. Recusar isso enquanto se espera a arquitetura perfeita é pagar preço cheio por princípio. A página da Microsoft diz algo próximo: com uso constante, demorar a decidir é perder dinheiro [@mstaxas].
:::

::: debate Contra
O desconto premia o uso que existe, inclusive o que não deveria existir. Ele esconde o problema por um ou três anos e esvazia o motivo para mexer. E o ganho vem de um preço que o fornecedor escolheu, em um mercado que a autoridade britânica considera pouco competitivo [@cma2025resumo].
:::

A posição desta aula: os dois lados descrevem fatias diferentes. O piso que sobrevive a qualquer melhoria deveria estar coberto hoje. Tudo o que está acima dele merece primeiro a pergunta "por que usamos isto?". Quem mede a fração de cada fatia consegue fazer as duas coisas no mesmo mês.

## O que ainda não se sabe
::: aberto Quem paga o desconto dos outros?
**Por que está aberto.** A autoridade britânica concluiu que os acordos não prejudicam a concorrência na forma atual e avisou que isso pode mudar [@cma2025final, p. 564]. O efeito sobre o preço de tabela de quem não assina não é medido ali.
**Como investigar.** Comparar a evolução do preço de tabela e do preço efetivo por porte de cliente, com dados de faturas reunidas por consórcio de compradores.
**Ameaça.** Quem cede a fatura é quem cuida bem dela.
**O que mudaria a conclusão.** Preço de tabela que cai junto com o negociado enfraquece a ideia de que uns pagam pelos outros.
:::

::: aberto Previsão boa muda a decisão, ou só o número?
**Por que está aberto.** Os algoritmos com previsão têm garantia escrita em função do erro dela [@zhao2024], e foram testados em viagens simuladas ou séries públicas, longe de um comitê de compras.
**Como investigar.** Guardar, por dois anos, a recomendação da ferramenta, a decisão tomada e o motivo da diferença.
**Ameaça.** As pessoas passam a justificar melhor porque sabem que estão sendo registradas.
**O que mudaria a conclusão.** Se as pessoas corrigem a ferramenta para pior, dê a ela a primeira palavra. Se corrigem para melhor, descubra que informação elas têm e ponha no modelo.
:::

::: aberto O viés do jornaleiro aparece na nuvem?
**Por que está aberto.** A atração para a média é estável em laboratório [@zhang2019]. Não encontramos nesta busca um teste com quem compra compromissos de verdade.
**Como investigar.** Apresentar a mesma curva de uso a profissionais, sorteando se o desconto é de 28% ou de 52%, e medir a distância até o ótimo.
**Ameaça.** Sem dinheiro próprio em jogo, a pessoa responde o que parece prudente.
**O que mudaria a conclusão.** Se profissionais acertarem nos dois casos, o excesso de promessa tem outra causa, como a meta de cobertura.
:::

## Quatro ideias para levar
**A última unidade decide.** Pergunte em que fração do tempo *ela* trabalha e compare com $1-d$. Média, pico e cobertura respondem a outras perguntas.

**A comparação certa é com a segunda melhor opção.** Contra o preço cheio, quase todo contrato ganha. Contra "um ano agora e decidir de novo", o de três anos precisa que o uso dure mais de dois, nos descontos usados aqui.

**A pergunta que falta quase nunca é técnica.** O caso mais instrutivo desta aula veio de uma empresa que vendeu o negócio e ficou com o contrato.

**Prazo longo compra desconto; escada compra saída.** Escolha qual das duas coisas você quer, diga em voz alta e escreva quem será avisado noventa dias antes do fim.
