# ideia
## Uma sigla, cinco perguntas
CAPEX vem do inglês *capital expenditure*, gasto de capital. OPEX vem de *operating expenditure*, gasto de operação. Em uma reunião, as duas parecem nomes de coisas. Na prática, são respostas, e a pergunta muda conforme quem fala.

| Quem pergunta | O que chama de CAPEX | De onde vem a regra |
|---|---|---|
| contabilidade | o custo reconhecido como ativo | CPC 27, CPC 04 e CPC 06 |
| fluxo de caixa | o desembolso que resultou em ativo reconhecido | CPC 03, item 16 |
| orçamento interno | o envelope com aprovação própria | política da empresa |
| orçamento público | despesa de capital | Lei 4.320, art. 12 |
| imposto | o gasto que não se deduz de uma vez | lei tributária de cada país |

Um mesmo pagamento pode receber respostas diferentes em cada linha. Um notebook barato costuma ir direto para despesa por política da empresa, embora dure anos. Um projeto aprovado no envelope de investimento pode virar despesa contábil, porque a norma não encontrou ativo nenhum. A conversa que dá errado quase sempre mistura duas linhas da tabela sem avisar.

::: definicao Reconhecer como ativo
Pelo CPC 27, o custo de um item do imobilizado é reconhecido como ativo se, e somente se, for provável que benefícios econômicos futuros associados a ele cheguem à entidade e se o custo puder ser medido com confiança [@cpc27, item 7]. O imobilizado é um item tangível, mantido para uso, que se espera usar por mais de um período [@cpc27, item 6]. Para o intangível, acrescenta-se a exigência de **controle**: o poder de obter os benefícios futuros e de restringir o acesso de outras pessoas a eles [@ifric2021].
:::

O verbo da norma é *dever*. Quando os critérios são cumpridos, ativar não é opção; quando não são, também não. A escolha aparente mora no julgamento que os critérios pedem: o que é provável, o que é confiável, o que é um item. A própria norma avisa que não define a unidade de medida, e que juntar itens pequenos em um conjunto pode ser apropriado [@cpc27, item 9].

## A fronteira nasceu nas ferrovias
A distinção ficou urgente quando apareceram empresas que gastavam fortunas antes do primeiro bilhete vendido. A Grã-Bretanha começou a regular ferrovias em 1840 e chegou a uma lei de padronização das contas em 1911. John Glynn abre seu artigo perguntando por que isso levou mais de oitenta anos, contados da primeira ferrovia comercial [@glynn1984].

Um debate da época soa atual. Muitas ferrovias mantinham a linha em ordem, lançavam cada reposição como despesa e não registravam depreciação. Richard Brief reuniu a reação de contadores do período. Um deles, em 1885, tratou a prática como tentação para a direção manipular as contas em proveito próprio [@brief1966, nota 12]. A suspeita de que a fronteira entre capital e despesa serve a quem a desenha tem, portanto, pelo menos 140 anos.

Dois processos judiciais mostram o critério que sobreviveu. A **Highland Railway** trocou trilhos de ferro por trilhos de aço, mais pesados, em uma linha recém-incorporada. O tribunal escocês, em 1889, viu melhoria: a linha passou a suportar trens maiores e mais rápidos. A **Rhodesia Railways** refez 74 milhas de trilho gasto. O tribunal, em 1933, viu reparo, porque a linha voltou ao que era e não fazia nada além do que já fizera [@hmrc2026].

Há um detalhe fino no primeiro caso. A empresa só pediu para tratar como capital o preço do peso *adicional* dos trilhos, e não a obra inteira [@hmrc2026]. A linha entre melhoria e reparo passou por dentro de uma única obra. Troque trilho por programa: atualizar uma biblioteca para que tudo continue funcionando lembra a Rhodesia. Reescrever um módulo para atender dez vezes mais gente lembra a Highland. A maioria dos projetos reais traz os dois na mesma fatura, e o trabalho honesto é separar.

Esses processos são de imposto britânico. Ajudam a pensar, e não decidem nada em uma empresa brasileira.

## O direito tentou definir, e avisou que a definição não fecha
Os tribunais britânicos trabalharam nessa pergunta por mais de um século, porque dela depende o imposto. O percurso ensina mais do que o resultado.

Em 1910, julgou-se o caso de uma plantação nova de seringueiras. Só um sétimo das árvores já produzia, e o fisco queria tratar como capital seis sétimos do gasto com capina e vigilância. O juiz recusou com uma comparação: ninguém proibiria um leiteiro de abater a ração da vaca só porque ela não está dando leite naquela época do ano [@hmrc35305]. Cuidar do que ainda não rende continua sendo cuidar. Guarde a vaca para quando chegar o caso da WorldCom.

No mesmo processo apareceu a primeira tentativa de regra: capital é o que se gasta de uma vez, e despesa é o que volta todo ano. O próprio manual que a reproduz diz que ela simplifica demais e, sozinha, ajuda pouco [@hmrc35305].

Em 1925 veio a fórmula mais citada. Gasto feito de uma vez, *com vistas a criar um ativo ou uma vantagem duradoura* para o negócio, é em princípio capital. E em 1921 um juiz havia lembrado que a separação entre capital fixo e circulante vem de Adam Smith: fixo é o que rende enquanto fica com a dona; circulante é o que rende quando muda de mãos. Desde então, disse ele, ninguém conseguiu traçar a linha com muito mais precisão [@hmrc35010].

O manual do fisco britânico fecha com um aviso que vale para qualquer planilha: não dá para fazer uma lista de coisas que são capital e outra de coisas que são despesa. O que é capital nas mãos de uma pessoa pode ser despesa nas de outra [@hmrc35010]. A regra de corredor "nuvem é OPEX" é exatamente a lista que ele diz não existir.

Sobre software, a mesma fonte olha para a função e o tempo. Uma licença paga de uma vez tende a capital se o programa for ferramenta do negócio por vários anos, e a fiscalização aceita despesa quando a vida esperada é menor que dois anos [@hmrc35805]. Sobre um site, usa uma imagem boa: construir a vitrine é capital; trocar o que está exposto é despesa [@hmrc35815]. São regras de imposto de outro país. A pergunta que elas fazem viaja bem: *isto é a vitrine ou o que está nela?*

## Três teorias para a mesma conta
Por que não lançar tudo como despesa e acabar com a discussão? Há três respostas, e elas discordam onde mais dói, na nuvem.

**Confrontar custo e benefício.** O custo deve aparecer nos períodos em que ajuda a gerar receita. Se a configuração de um serviço vai servir por cinco anos, reparta por cinco anos.

**Retratar recursos controlados.** O balanço é uma lista de recursos. Se a empresa não controla nada depois do gasto, não há o que listar, mesmo que o gasto ajude por anos.

**Prudência diante da incerteza.** Se o retorno é incerto demais, lance como despesa já. Stephen Penman e Xiao-Jun Zhang descrevem essa prática como a regra de fato para pesquisa, publicidade, treinamento e boa parte do desenvolvimento de software. Mostram o efeito colateral: o investimento some do balanço, e o retorno contábil sobe depois, porque o denominador ficou pequeno [@penman2015, p. 3-6].

Agora o teste. Uma empresa paga 300 para configurar um software que ela acessa por assinatura, do qual não é dona. A primeira teoria manda repartir. A segunda diz que não há recurso controlado e manda para despesa. O comitê de interpretação da IFRS seguiu a segunda em 2021: com frequência a cliente não reconhece ativo, porque não controla o software que está sendo configurado [@ifric2021]. A regra norte-americana trata o mesmo caso de forma mais próxima da primeira. No exemplo oficial da norma alterada em 2025, a empresa ativa inclusive a implantação dos recursos de nuvem de um sistema híbrido [@rsm2025, p. 4-5].

Duas instituições sérias, o mesmo pagamento, duas respostas. Guarde isso para a próxima vez que alguém disser que a classificação é técnica e não admite discussão.

## Uma quarta voz: a classificação não descreve a empresa, ela a organiza
As três teorias supõem que existe um fato lá fora e que a contabilidade tenta retratá-lo. A sociologia da contabilidade propõe outra leitura. Andrea Mennicken e Peter Miller, da London School of Economics, sustentam que os instrumentos de cálculo criam os lugares onde a empresa pode agir. Um "centro de custo" ou um "centro de lucro" não estava no prédio à espera de ser medido: passou a existir como lugar de responsabilidade quando alguém o traçou [@mennicken2012, p. 20].

Os dois lembram um episódio que toca este assunto. O fluxo de caixa descontado, hoje tratado como técnica neutra, espalhou-se pelo Reino Unido dos anos 1960 com apoio do governo, em meio a debates sobre imposto, depreciação e crescimento do país. Era também um meio de influenciar, de longe, as decisões de investimento das empresas [@mennicken2012, p. 14, 17].

Leia o par CAPEX e OPEX com essa lente. Quando uma organização cria dois envelopes, ela cria dois tipos de pedido, dois comitês, duas filas e duas carreiras de quem sabe pedir. Aparecem pessoas especialistas em fazer um gasto *parecer* do envelope certo. Nada disso estava na norma contábil.

A leitura sociológica também tem limite. Ela descreve bem como as categorias agem, e diz pouco sobre qual categoria usar amanhã às nove. Para isso, volte ao critério de controle. As duas se completam em uma pergunta: **o que passou a ser difícil de propor aqui depois que dividimos o dinheiro em dois?**

## No Brasil, a regra para software é recente
Antes da convergência às normas internacionais, uma dissertação da Universidade de Brasília procurou como as empresas de software do país tratavam o custo de produzir programas. Não havia norma específica. As respostas mostraram empresas nacionais sem padrão: a maioria lançava tudo como despesa, e as que ativavam faziam isso de maneiras diferentes. As multinacionais seguiam regras de fora [@ribeiro2004]. A coleta teve um problema que o autor conta com franqueza: voltaram 7 questionários preenchidos, e outras 42 empresas foram ouvidas por telefone [@ribeiro2004, p. 78]. É um retrato, e não um censo.

A adoção das normas internacionais, a partir de 2008, trouxe uma regra comum para as companhias abertas [@goncalves2017, p. 16]. A discordância mudou de lugar. Uma tese de doutorado da UFMG, de 2015, sustenta que o problema é mais fundo: deixar de fora do balanço os intangíveis que mais importam seria uma crise da própria representação contábil, e o excesso de prudência faria parte dela [@zanoteli2015]. A tese é de construção teórica, com um conjunto pequeno de casos, e propõe reconhecer mais.

Repare que Zanoteli e a decisão de 2021 empurram em sentidos opostos. Uma quer que o balanço mostre o que gera valor. A outra quer que ele mostre o que se controla. A discussão sobre CAPEX em software é um caso particular dessa.

## Vizinhas que não são sinônimos
**Fixo ou conforme o uso** fala de como o custo reage ao volume. Uma assinatura mínima de nuvem é OPEX e é fixa. Um equipamento que se gasta por peça produzida é CAPEX e tem consumo que acompanha o volume.

**Manter e mudar** falam da finalidade. Há projeto de mudança inteiro em despesa, e há reposição de rotina que vira ativo. A classificação por finalidade está em [aula:investir].

**Com e sem saída de caixa** fala do dinheiro. A depreciação é despesa sem saída de caixa no período. O pagamento antecipado é saída de caixa sem despesa.

**Investir**, no sentido econômico, é gastar agora para ter benefício depois. Treinar uma equipe é investimento nesse sentido, e a norma o exclui do custo do ativo [@cpc27, item 19]. Confundir os dois sentidos leva a um erro com vítimas: tratar como gasto menor tudo o que a contabilidade não deixa listar.

# imagine
O forno acerta no principal: o gasto e o uso acontecem em tempos diferentes. Acerta também em lembrar que o forno continua ali, e pode ser vendido.

Ela engana em três pontos. O forno é visível, e um programa não é. Ninguém pergunta se o forno existe, mas a pergunta "o que exatamente nós controlamos?" é a parte difícil quando o gasto foi configurar o sistema de outra empresa.

O forno também chega pronto. Um sistema passa meses em construção, e parte do trabalho não vira nada. A massa que queimou nos testes não é forno.

E a confeiteira é dona, contadora e padeira. Ninguém ali ganha bônus pelo lucro do mês. Em uma organização grande, quem escolhe entre comprar e contratar pode ser avaliado por um dos números que a escolha move. A analogia esconde essa pessoa, e é dela que tratam as partes mais duras desta aula.

# preveja
## O erro de previsão mais comum é olhar um indicador só
A pergunta da aula tem uma armadilha: "a maior despesa no resultado" parece "a opção mais cara". Vale a pena ver quantos indicadores mudam com a mesma decisão. Suponha que a rede gere 300 por ano antes desse gasto, e compare o ano 1.

| Ano 1 | Comprar por 600 | Serviço de 150 | Aluguel de 150 por cinco anos |
|---|---|---|---|
| caixa que sai | 600 | 150 | 150 |
| EBITDA | 300 | 150 | 300 |
| lucro antes de impostos | 180 | 150 | 132 |
| ativo no fim do ano | 480 | 0 | 480 |
| dívida no fim do ano | 0 | 0 | 498 |

EBITDA é o lucro antes de juros, impostos, depreciação e amortização. A terceira coluna é um contrato em que a rede passa a controlar um equipamento identificado: o pagamento é igual ao do serviço, e o retrato é outro. A parte "Veja acontecer" calcula cada número.

Cada linha da tabela escolhe uma vencedora diferente. Pelo caixa do ano, ganha o serviço. Pelo lucro do ano, a compra. Pelo EBITDA, compra e aluguel empatam. Quem mostra uma linha só já decidiu.

## Pessoas experientes abrem mão de valor para acertar o número
Seria confortável supor que profissionais de finanças enxergam através disso. John Graham, Campbell Harvey e Shiva Rajgopal perguntaram a 401 executivos financeiros e entrevistaram mais 20. Para 78%, valia ceder valor econômico em troca de lucros mais regulares. E 55% evitariam começar um projeto muito vantajoso se ele fizesse a empresa ficar abaixo do lucro esperado para o trimestre [@graham2004].

São intenções declaradas, colhidas nos Estados Unidos há mais de vinte anos, e a amostra é de quem aceitou responder. O estudo não mede quanto valor se perdeu. Ele derruba uma suposição: a de que a forma de apresentar um gasto não influencia quem entende do assunto.

## Três previsões para testar antes de seguir
Responda em voz alta antes de ler a resposta.

**Uma empresa paga à vista três anos de nuvem. O EBITDA do ano cai pelo valor inteiro?** Não. Só a parte usada no ano vira despesa. O caixa da operação, sim, sai inteiro.

**Uma empresa troca um servidor próprio, já todo depreciado, por um serviço de 100 ao ano, e a conta de energia cai 30. O lucro melhora?** Piora 70. A máquina velha não gerava mais despesa de depreciação. O serviço pode ser a decisão certa por risco, por segurança ou por equipe. Pelo lucro do ano, vai parecer erro.

**Duas equipes fazem o mesmo sistema. Uma usa pessoas contratadas pela empresa, e a outra, uma consultoria. A segunda pode ser ativada e a primeira não?** As duas podem, se os critérios forem cumpridos. A norma fala do que foi criado e controlado, e não do vínculo de quem criou. A crença contrária aparece com frequência e empurra trabalho para fora por um motivo que não existe.

## O sinal do efeito muda com o tempo
A segunda previsão errada é achar que ativar melhora o lucro para sempre. Melhora enquanto o gasto cresce. Se a empresa compra a mesma quantia todo ano, em alguns anos a soma das parcelas alcança o gasto, e a vantagem some. Se o gasto cai, as parcelas antigas continuam chegando, e o lucro fica *pior* do que ficaria com despesa imediata.

Quem ativou com entusiasmo na fase de expansão deixa, para quem vier depois, parcelas de projetos que talvez nem existam mais. O teorema da parte seguinte mostra o tamanho disso.

# rodar
## O aluguel que é uma compra a prazo
A conta abaixo compara três contratos para a mesma capacidade: comprar por 600, contratar um serviço de 150 por ano e alugar um equipamento identificado por 150 ao ano durante cinco anos. Nos três, a rede gera 300 por ano antes do gasto.

Primeiro, a taxa escondida no aluguel. Procure a taxa em que cinco parcelas de 150, trazidas para hoje, somam 600. Traga cada parcela dividindo por 1 mais a taxa, uma vez por ano de espera.

| Taxa testada | Valor hoje das cinco parcelas de 150 | O que concluir |
|---|---|---|
| 5% | 649 | passou de 600: a taxa é maior |
| 10% | 569 | ficou abaixo de 600: a taxa é menor |
| 8% | 599 | quase: um pouco menor |
| 7,93% | 600 | achamos |

Com a taxa na mão, a dívida anda ano a ano. Os juros são 7,93% da dívida do começo do ano, e a dívida nova é a antiga mais juros menos 150. No ano 1: juros de 600 × 7,93% = 47,6 e dívida de 600 + 47,6 − 150 = 497,6.

| Ano | Dívida no começo | Juros | Dívida no fim |
|---|---|---|---|
| 1 | 600,0 | 47,6 | 497,6 |
| 2 | 497,6 | 39,5 | 387,0 |
| 3 | 387,0 | 30,7 | 267,7 |
| 4 | 267,7 | 21,2 | 139,0 |
| 5 | 139,0 | 11,0 | 0 |

Agora os três contratos lado a lado. O EBITDA da compra e o do aluguel são 300 todos os anos; o do serviço é 300 − 150 = 150. O lucro da compra é 300 − 120 = 180. O do aluguel é 300 − 120 − juros.

| Ano | Lucro na compra | Lucro no serviço | Lucro no aluguel |
|---|---|---|---|
| 1 | 180 | 150 | 132,4 |
| 2 | 180 | 150 | 140,5 |
| 3 | 180 | 150 | 149,3 |
| 4 | 180 | 150 | 158,8 |
| 5 | 180 | 150 | 169,0 |

A taxa merece uma pausa. Pagar 150 por cinco anos equivale a tomar 600 emprestados a 7,93% ao ano. É por isso que a norma de arrendamento manda registrar um ativo e uma dívida: na data de início, o passivo é medido pelo valor presente dos pagamentos que faltam [@cpc06, itens 22 a 26].

Repare agora no lucro do aluguel. Ele começa menor do que o do serviço, 132 contra 150, e termina maior, 169. O pagamento é igual em todos os anos, mas os juros pesam mais no começo, quando a dívida é maior. Somados os cinco anos, a despesa dos dois é a mesma: 750. O EBITDA do aluguel, por outro lado, é o dobro do EBITDA do serviço em todos os anos, porque depreciação e juros ficam fora dele por definição.

Uma empresa que troca contratos de serviço por aluguéis de equipamento, sem mudar um real do que paga, aumenta o EBITDA. **Quem usa EBITDA para comparar compra com serviço está comparando um número que deixa o custo de fora com um número que o inclui.**

## A taxa que vira a comparação
Os mesmos 7,93% respondem a outra pergunta: comprar ou contratar? A parte curta mostrou que a compra custa 600 e o serviço, 750. Essa soma trata um real daqui a cinco anos como um real de hoje. Traga os pagamentos do serviço para o presente e o quadro muda.

| Custo do dinheiro por ano | Valor hoje de 150 no fim de cada ano, por cinco anos | Mais barato |
|---|---|---|
| 5% | 649 | comprar |
| 7,93% | 600 | empate |
| 12% | 541 | contratar |
| 15% | 503 | contratar |

Para uma empresa cujo dinheiro custa 15% ao ano, o serviço de 750 é mais barato do que a compra de 600, mesmo antes de contar a liberdade de parar. Para uma que capta a 5%, é mais caro. **O que separa as duas não é a contabilidade nem a tecnologia: é quanto custa o dinheiro de cada uma.** A conta supõe pagamento no fim do ano, e pagar adiantado favorece a compra. O método está em [aula:vpl].

Repare no contraste com o lucro do ano 1. Ele favorece a compra nos quatro casos, porque a depreciação não cobra nada pelo tempo em que o dinheiro ficou parado no equipamento.

## Um teto anual também cobra juros
A taxa escondida explica um comportamento que parece irracional visto de fora. Uma área tem direito a gastar 200 por ano e precisa de um equipamento de 600. A compra não cabe. Um aluguel de 200 por cinco anos cabe em todos os anos. A área assina.

O total é 1.000 por algo que custava 600. A taxa que torna os dois equivalentes é 19,9% ao ano. Com parcela de 170, seria 12,9%. Com 150, os 7,93% de antes. A área não errou a conta: ela obedeceu ao teto. Quem fixou o teto sem deixar uma saída para a compra passou a tomar empréstimos a quase 20% sem saber.

::: definicao Preço sombra de um teto
É quanto a organização pagaria, no máximo, para ter mais um real de limite neste ano. Quando uma área aceita um aluguel caro porque a compra não cabe, a diferença entre a taxa do aluguel e a taxa a que a empresa consegue dinheiro mede esse preço.
:::

O teto tem razão de existir. Ele protege o caixa e limita promessas. O erro é não olhar o que ele faz escolher. Uma vez por ano, peça a lista de contratos plurianuais assinados porque a compra não cabia, e calcule a taxa de cada um. Se ela passa muito do custo do dinheiro da empresa, o orçamento está mais caro do que o banco. A parte sobre o que dá errado traz dois governos que fizeram isso em prédios e escolas.

## O que se conserva, e o que só parece mudar
::: teorema Conservação
Seja um gasto total $G$, pago em qualquer calendário, sem valor residual. Se cada real for reconhecido como despesa uma única vez, a soma das despesas de todos os períodos é $G$, qualquer que seja a classificação.
:::

::: demonstracao
Ativar cria um saldo $B$ que começa em zero. Em cada período $t$, $B_t = B_{t-1} + a_t - d_t$, em que $a_t$ é o que foi ativado e $d_t$ é a depreciação. A despesa do período é $e_t = (c_t - a_t) + d_t$, com $c_t$ igual ao gasto. Somando de 1 a $n$,
$$ \sum e_t = \sum c_t - \sum (a_t - d_t) = G - B_n $$
e $B_n = 0$ quando o bem chegou ao fim sem valor residual.
:::

A conta mostra onde a diferença fica guardada enquanto o bem vive: em $B$, o saldo do balanço. Lucro maior hoje é saldo maior hoje, e saldo é despesa futura. No fim de um trimestre, a pergunta "por que o lucro subiu?" tem uma companheira obrigatória: "quanto subiu o saldo que ainda vai virar despesa?".

O teorema supõe preços sem juros. Com arrendamento, os juros entram em $G$. E ele não diz nada sobre impostos, que podem mudar o caixa de verdade: esse caso é de [aula:depreciar].

## Crescer faz ativar parecer economia
::: teorema Regime de crescimento constante
Uma empresa gasta $I_t = I_0(1+g)^t$ e reparte cada gasto em $n$ parcelas iguais, a primeira no próprio ano. Depois de $n$ anos, a razão entre a despesa e o gasto do ano é
$$ \frac{D_t}{I_t} = \frac{1}{n}\sum_{k=0}^{n-1} (1+g)^{-k} $$
Ela é igual a 1 se $g = 0$, menor que 1 se $g > 0$ e maior que 1 se $g < 0$.
:::

::: demonstracao
No ano $t \ge n-1$, a despesa junta uma parcela de cada um dos últimos $n$ gastos: $D_t = \frac{1}{n}\sum_{k=0}^{n-1} I_{t-k}$. Dividindo por $I_t$ e usando $I_{t-k} = I_t(1+g)^{-k}$, sai a fórmula. Com $g=0$, são $n$ termos iguais a 1. Com $g>0$, o termo $k=0$ vale 1 e todos os outros são menores que 1, logo a média é menor que 1. Com $-1<g<0$, os outros são maiores que 1.
:::

Refaça a conta com crescimento de 30% e cinco anos. A parcela de cada ano anterior é menor que a de hoje, dividida por 1,3 mais uma vez: 1 + 0,77 + 0,59 + 0,46 + 0,35 = 3,17. Dividido por 5, dá 0,63. A tabela repete a conta para outros ritmos e prazos.

| Crescimento do gasto por ano | Repartido em 3 anos | Em 5 anos | Em 10 anos |
|---|---|---|---|
| −20% | 1,27 | 1,64 | 3,33 |
| −10% | 1,12 | 1,25 | 1,68 |
| 0% | 1,00 | 1,00 | 1,00 |
| 10% | 0,91 | 0,83 | 0,68 |
| 30% | 0,79 | 0,63 | 0,40 |

A segunda tabela é uma empresa que gasta valores diferentes por doze anos e reparte cada um por cinco. A despesa do ano é a soma dos últimos cinco gastos, dividida por 5. No ano 7, por exemplo: (100 + 120 + 140 + 140 + 140) ÷ 5 = 128. Nos primeiros anos há menos de cinco gastos para somar, mas a divisão continua por 5.

| Ano | Gasto | Despesa de quem ativa em 5 anos |
|---|---|---|
| 1 | 60 | 12 |
| 2 | 80 | 28 |
| 3 | 100 | 48 |
| 4 | 120 | 72 |
| 5 | 140 | 100 |
| 6 | 140 | 116 |
| 7 | 140 | 128 |
| 8 | 140 | 136 |
| 9 | 140 | 140 |
| 10 | 100 | 132 |
| 11 | 60 | 116 |
| 12 | 40 | 96 |

Uma empresa que cresce 30% ao ano e reparte por cinco anos mostra como despesa 63 de cada 100 que gasta. Se o gasto encolher 20% ao ano, mostra 164. A segunda tabela segue uma história: gasto que sobe, estabiliza e cai. No ano 9 as duas medidas se encontram. No ano 12, o gasto é 40, e a despesa, 96.

```svg alt="Doze anos. O gasto sobe de 60 a 140, fica estável e cai a 40. A linha da despesa anda atrás: fica abaixo das barras na subida, encontra as barras no ano 9 e fica acima na queda" legenda="Compare a linha com o topo das barras. Quem ativa mostra despesa menor enquanto o gasto cresce e maior quando ele cai. No ano 9, depois de cinco anos iguais, as duas se encontram."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M34 210H388" stroke="#a9b7c6" stroke-width="2"/><rect x="38" y="147.0" width="20" height="63.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="67" y="126.0" width="20" height="84.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="96" y="105.0" width="20" height="105.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="125" y="84.0" width="20" height="126.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="154" y="63.0" width="20" height="147.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="183" y="63.0" width="20" height="147.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="212" y="63.0" width="20" height="147.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="241" y="63.0" width="20" height="147.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="270" y="63.0" width="20" height="147.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="299" y="105.0" width="20" height="105.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="328" y="147.0" width="20" height="63.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><rect x="357" y="168.0" width="20" height="42.0" rx="3" fill="#1b2f4a" stroke="#6aaeff" stroke-width="1.5"/><polyline points="48,197.4 77,180.6 106,159.6 135,134.4 164,105.0 193,88.2 222,75.6 251,67.2 280,63.0 309,71.4 338,88.2 367,109.2" fill="none" stroke="#facc15" stroke-width="3.5"/><circle cx="48" cy="197.4" r="4" fill="#facc15"/><circle cx="77" cy="180.6" r="4" fill="#facc15"/><circle cx="106" cy="159.6" r="4" fill="#facc15"/><circle cx="135" cy="134.4" r="4" fill="#facc15"/><circle cx="164" cy="105.0" r="4" fill="#facc15"/><circle cx="193" cy="88.2" r="4" fill="#facc15"/><circle cx="222" cy="75.6" r="4" fill="#facc15"/><circle cx="251" cy="67.2" r="4" fill="#facc15"/><circle cx="280" cy="63.0" r="4" fill="#facc15"/><circle cx="309" cy="71.4" r="4" fill="#facc15"/><circle cx="338" cy="88.2" r="4" fill="#facc15"/><circle cx="367" cy="109.2" r="4" fill="#facc15"/><text x="48" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">1</text><text x="164" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">5</text><text x="280" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">9</text><text x="367" y="230" font-size="15" fill="#a9b7c6" text-anchor="middle">12</text><text x="38" y="24" font-size="15" fill="#6aaeff" text-anchor="start" font-weight="700">barra: gasto do ano</text><text x="38" y="46" font-size="15" fill="#facc15" text-anchor="start" font-weight="700">linha: despesa no resultado</text><text x="110" y="256" font-size="15" fill="#34d399" text-anchor="middle">subindo: parece melhor</text><text x="318" y="256" font-size="15" fill="#fb8b8b" text-anchor="middle">caindo: parece pior</text></svg>
```

A consequência para quem compara empresas foi estudada por Penman e Zhang pelo lado oposto. Quem lança investimento como despesa mostra retorno menor enquanto cresce e maior quando para de crescer. Um retorno alto pode significar negócio bom ou investimento sumido do balanço [@penman2015, p. 3-5]. Duas empresas com o mesmo software, o mesmo gasto e o mesmo cliente podem ter margens diferentes por anos, só pela política contábil e pela velocidade de crescimento.

## O que troca de mãos é o risco de sobrar
Se a soma dos anos se conserva e o lucro só se desloca, o que há de econômico em escolher entre comprar e contratar? Em 2009, um grupo de Berkeley propôs trocar a pergunta. A equipe reconheceu que a nuvem costumava ser vendida como conversão de CAPEX em OPEX e argumentou que "pagar conforme o uso" descreve melhor o ganho: quem passa adiante o risco de comprar demais ou de menos é que ganha, mesmo pagando mais por hora [@armbrust2009, p. 10].

O exemplo deles cabe em duas linhas. Um serviço usa em média 300 servidores e chega a 500 no pico. Quem compra precisa ter 500 o dia todo, 12.000 horas de servidor para usar 7.200. A hora da nuvem pode custar até 1,67 vez a hora própria antes de perder [@armbrust2009, p. 11].

A versão com demanda incerta dá uma regra conhecida em pesquisa operacional.

::: teorema Quanto comprar quando o resto se aluga
Cada unidade própria custa $c$, usada ou não. Cada unidade alugada custa $p > c$ e só é paga quando a demanda $D$ passa da capacidade própria $K$. O custo médio $cK + p\,E[\max(0, D-K)]$ é mínimo no menor $K$ em que
$$ \Pr[D > K] \le \frac{c}{p} $$
:::

::: demonstracao
Aumentar $K$ em uma unidade custa $c$ com certeza. E poupa $p$ sempre que a demanda passar de $K$, o que ocorre com probabilidade $\Pr[D>K]$. Vale a pena enquanto $p\Pr[D>K] > c$. Como essa probabilidade não cresce com $K$, a primeira vez em que a desigualdade falha é o mínimo.
:::

Um exemplo para fazer à mão. A demanda pode ser de 200 unidades (chance de 20%), 300 (50%) ou 500 (30%). A unidade própria custa 1, usada ou não. A alugada custa 1,6 e só é paga quando falta.

Tome a compra de 300. Nos dois primeiros cenários nada falta. No terceiro faltam 200, com chance de 30%: em média, 200 × 0,3 = 60 unidades alugadas, que custam 60 × 1,6 = 96. O total é 300 + 96 = 396. As ociosas aparecem só no primeiro cenário: 100 × 0,2 = 20 em média.

| Unidades compradas | Custo do que é próprio | Aluguel médio | Custo total médio | Ociosas, em média |
|---|---|---|---|---|
| 0 | 0 | 340 × 1,6 = 544 | 544 | 0 |
| 200 | 200 | 140 × 1,6 = 224 | 424 | 0 |
| 300 | 300 | 60 × 1,6 = 96 | 396 | 20 |
| 500 | 500 | 0 | 500 | 160 |

Entre esses pontos o custo anda em linha reta, e por isso o menor valor está em um deles: 300. Monte a tabela em uma planilha e troque 1,6 por 4. A compra que compensa sobe para 500.

Com nuvem a 1,6 vez o custo próprio, vale comprar enquanto a chance de usar a unidade passar de 62,5%. O melhor é comprar 300 e alugar o que exceder. Comprar tudo custa 500; alugar tudo, 544; misturar, 396. **O rótulo contábil não aparece em nenhum lugar da conta.** Aparecem a dispersão da demanda e a razão entre os preços. Os números são inventados; o critério é o que se leva. Como cobrir a parte estável com contratos de compromisso é assunto de [aula:compromisso].

## Quando o rótulo decide a tecnologia
Até aqui o rótulo mudou aparências. Há evidência de que ele muda escolhas reais, e o melhor caso que encontramos é sobre nuvem.

O Reino Unido criou em 2008 um incentivo, o Annual Investment Allowance, que deixava a empresa abater do lucro tributável, já no primeiro ano, o que investisse em máquinas e equipamentos, até um teto. Servidor próprio entrava. Assinatura de nuvem não [@destefano2024, p. 3, 7-8]. O teto mudou várias vezes, de 50 mil para 100 mil, depois 25 mil, 250 mil e 500 mil libras. Cada mudança barateou o investimento extra de algumas empresas e não o de outras.

Timothy DeStefano e colegas usaram essas mudanças como um experimento natural. Classificaram cada empresa pelo que ela investia em 2005 e 2006, antes do anúncio, e compararam as que ficaram abaixo do teto com as que ficaram acima. É uma comparação de diferenças em diferenças: o que mudou em um grupo menos o que mudou no outro.

O investimento das empresas atingidas subiu 61,7% entre 2007 e 2013. A adoção de nuvem caiu **16,5 pontos percentuais**, em um período em que a média de adoção era de 28% [@destefano2024, p. 20-21].

```svg alt="Seis estimativas com intervalo. Nuvem em geral: 16,5 pontos a menos. Arquivos, bancos de dados e relação com clientes: entre 9 e 10 a menos. E-mail e programas de escritório cruzam o zero" legenda="Ponto é a estimativa; traço é o intervalo de 95%, calculado pela aula com o erro padrão das tabelas 3 e 4 do estudo. Ponto vazio cruza o zero: não dá para dizer que houve efeito."
<svg viewBox="0 0 400 288" font-family="system-ui"><rect width="400" height="288" fill="#0f1419"/><text x="14" y="24" font-size="16" fill="#e6edf3" text-anchor="start" font-weight="700">Efeito do incentivo sobre a adoção</text><path d="M352.0 38V236" stroke="#a9b7c6" stroke-width="2" stroke-dasharray="5 5"/><text x="14" y="61" font-size="15" fill="#e6edf3" text-anchor="start">Nuvem, qualquer uso</text><path d="M167.0 56H286.2" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round"/><circle cx="226.6" cy="56" r="6" fill="#fb8b8b"/><text x="14" y="94" font-size="15" fill="#e6edf3" text-anchor="start">Guardar arquivos</text><path d="M226.1 89H330.4" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round"/><circle cx="278.3" cy="89" r="6" fill="#fb8b8b"/><text x="14" y="127" font-size="15" fill="#e6edf3" text-anchor="start">Banco de dados</text><path d="M221.0 122H340.1" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round"/><circle cx="280.6" cy="122" r="6" fill="#fb8b8b"/><text x="14" y="160" font-size="15" fill="#e6edf3" text-anchor="start">Relação com clientes</text><path d="M227.7 155H338.0" stroke="#fb8b8b" stroke-width="3" stroke-linecap="round"/><circle cx="282.8" cy="155" r="6" fill="#fb8b8b"/><text x="14" y="193" font-size="15" fill="#e6edf3" text-anchor="start">E-mail</text><path d="M270.1 188H365.5" stroke="#a9b7c6" stroke-width="3" stroke-linecap="round"/><circle cx="317.8" cy="188" r="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="3"/><text x="14" y="226" font-size="15" fill="#e6edf3" text-anchor="start">Programas de escritório</text><path d="M312.5 221H393.0" stroke="#a9b7c6" stroke-width="3" stroke-linecap="round"/><circle cx="352.8" cy="221" r="6" fill="#0f1419" stroke="#a9b7c6" stroke-width="3"/><text x="200.0" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">−20</text><text x="276.0" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">−10</text><text x="352.0" y="254" font-size="15" fill="#a9b7c6" text-anchor="middle">0</text><text x="386" y="276" font-size="15" fill="#a9b7c6" text-anchor="end">pontos percentuais</text></svg>
```

O desenho traz o detalhe que convence. A queda aparece onde a nuvem substitui um servidor: guardar arquivos, hospedar bancos de dados. Não aparece em e-mail nem em programas de escritório, em que ninguém compraria máquina para isso [@destefano2024, p. 23-24]. E o investimento em terrenos e prédios, que não tinha direito ao incentivo, não mudou.

Agora os limites, que são sérios.

- A adoção de nuvem só foi perguntada a partir de 2013. As autoras e os autores supõem adoção zero em 2007, e por isso não há como verificar se os dois grupos já caminhavam diferente antes, no que toca à nuvem [@destefano2024, p. 13, 18].
- As empresas que investiam pouco são menores, por construção. Quando se permite que cada faixa de tamanho tenha a própria tendência, o efeito cai para 9 pontos, com erro padrão de 4,3 [@destefano2024, p. 31]. Continua distinguível de zero, e é quase metade.
- É um texto para discussão do Banco Mundial, sem a revisão de um periódico até onde vimos.

A leitura prudente é: um incentivo desenhado para "gasto de capital" afastou empresas da nuvem no Reino Unido, em uma magnitude entre 9 e 17 pontos conforme o controle. O mecanismo foi o imposto, e não a vaidade do lucro. Ainda assim, a lição para uma organização é direta: **se dois envelopes têm custos de aprovação diferentes, a arquitetura vai escorrer para o mais barato de aprovar**.

# linhas
## Ler um contrato antes de dar nome ao gasto
Esta parte segue o caminho da norma, na ordem em que as perguntas aparecem. Ela serve para preparar a conversa com a contabilidade, e não para substituí-la.

```svg alt="Três perguntas em sequência. Uso de bem identificado leva a arrendamento. Código ou licença sob controle leva aos critérios do intangível. Pagamento antes do serviço leva a pagamento antecipado. Três respostas negativas levam a despesa" legenda="Comece no alto. Cada sim leva a um tratamento que passa pelo balanço. Só quem responde não três vezes chega direto à despesa. É um mapa para conversar, e não um parecer."
<svg viewBox="0 0 400 330" font-family="system-ui"><rect width="400" height="330" fill="#0f1419"/><rect x="12" y="14" width="200" height="72" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="112.0" y="36" font-size="15" fill="#e6edf3" text-anchor="middle">O contrato entrega</text><text x="112.0" y="54" font-size="15" fill="#e6edf3" text-anchor="middle">o uso de um bem</text><text x="112.0" y="72" font-size="15" fill="#e6edf3" text-anchor="middle">identificado?</text><path d="M212 41H262" stroke="#34d399" stroke-width="2.5"/><path d="M254 35L262 41L254 47" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="236" y="31" font-size="15" fill="#34d399" text-anchor="middle">sim</text><rect x="264" y="14" width="126" height="54" rx="8" fill="#2a2614" stroke="#facc15" stroke-width="2"/><text x="327.0" y="36" font-size="15" fill="#e6edf3" text-anchor="middle">arrendamento:</text><text x="327.0" y="54" font-size="15" fill="#e6edf3" text-anchor="middle">bem e dívida</text><path d="M112 86V118" stroke="#fb8b8b" stroke-width="2.5"/><path d="M106 110L112 118L118 110" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="124" y="107.0" font-size="15" fill="#fb8b8b" text-anchor="start">não</text><rect x="12" y="118" width="200" height="72" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="112.0" y="140" font-size="15" fill="#e6edf3" text-anchor="middle">A empresa controla</text><text x="112.0" y="158" font-size="15" fill="#e6edf3" text-anchor="middle">um código ou licença</text><text x="112.0" y="176" font-size="15" fill="#e6edf3" text-anchor="middle">separado do serviço?</text><path d="M212 145H262" stroke="#34d399" stroke-width="2.5"/><path d="M254 139L262 145L254 151" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="236" y="135" font-size="15" fill="#34d399" text-anchor="middle">sim</text><rect x="264" y="118" width="126" height="54" rx="8" fill="#2a2614" stroke="#facc15" stroke-width="2"/><text x="327.0" y="140" font-size="15" fill="#e6edf3" text-anchor="middle">testar critérios</text><text x="327.0" y="158" font-size="15" fill="#e6edf3" text-anchor="middle">do intangível</text><path d="M112 190V222" stroke="#fb8b8b" stroke-width="2.5"/><path d="M106 214L112 222L118 214" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="124" y="211.0" font-size="15" fill="#fb8b8b" text-anchor="start">não</text><rect x="12" y="222" width="200" height="54" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="112.0" y="244" font-size="15" fill="#e6edf3" text-anchor="middle">O pagamento veio</text><text x="112.0" y="262" font-size="15" fill="#e6edf3" text-anchor="middle">antes do serviço?</text><path d="M212 249H262" stroke="#34d399" stroke-width="2.5"/><path d="M254 243L262 249L254 255" fill="none" stroke="#34d399" stroke-width="2.5"/><text x="236" y="239" font-size="15" fill="#34d399" text-anchor="middle">sim</text><rect x="264" y="222" width="126" height="54" rx="8" fill="#2a2614" stroke="#facc15" stroke-width="2"/><text x="327.0" y="244" font-size="15" fill="#e6edf3" text-anchor="middle">pagamento</text><text x="327.0" y="262" font-size="15" fill="#e6edf3" text-anchor="middle">antecipado</text><path d="M112 276V296" stroke="#fb8b8b" stroke-width="2.5"/><path d="M106 288L112 296L118 288" fill="none" stroke="#fb8b8b" stroke-width="2.5"/><text x="124" y="291.0" font-size="15" fill="#fb8b8b" text-anchor="start">não</text><rect x="12" y="296" width="378" height="28" rx="8" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="201" y="316" font-size="15" fill="#e6edf3" text-anchor="middle">despesa, quando o serviço é recebido</text></svg>
```

**Há um bem identificado, cujo uso nós controlamos?** Um contrato contém arrendamento quando transmite o direito de controlar o uso de um ativo identificado, por um período, em troca de pagamento [@cpc06, item 9]. Controlar exige duas coisas: obter substancialmente todos os benefícios do uso e dirigir esse uso [@cpc06, item B9]. O bem deixa de ser identificado quando o fornecedor tem direito substantivo de trocá-lo por outro durante todo o período, isto é, consegue trocar na prática e ganha com a troca [@cpc06, item B14].

A norma traz um exemplo próximo do nosso assunto. Uma parte fisicamente distinta, como o andar de um prédio, pode ser um ativo identificado. Uma fração da capacidade de um cabo de fibra ótica não é, a menos que represente quase toda a capacidade [@cpc06, item B20]. Uma máquina virtual em um conjunto compartilhado se parece com a fração do cabo. Um servidor físico dedicado, com número de série no contrato e sem direito de troca, se parece com o andar. A palavra "nuvem" pode estar nos dois.

**O arrendamento é curto ou barato?** A arrendatária pode escolher lançar como despesa os arrendamentos de curto prazo e os de bens de baixo valor [@cpc06, itens 5 e 6]. O valor é o do bem novo e é julgado em termos absolutos, sem olhar o porte da empresa. Computadores pessoais e tablets aparecem como exemplos [@cpc06, itens B3 a B8].

**Há um intangível sob controle?** Código próprio pode ser. O acesso a um software que roda no fornecedor não é: é um serviço recebido durante o contrato [@ifric2021]. Os critérios para o desenvolvimento interno ficam em [aula:ativo].

**O que entra no custo do bem?** Preço, impostos não recuperáveis, preparação do local, frete, instalação, testes e honorários ligados diretamente a pôr o bem em condição de uso [@cpc27, itens 16 e 17]. Ficam fora treinamento, propaganda, abertura de instalações e custos administrativos gerais [@cpc27, item 19]. A conta para quando o bem está no local e em condição de operar, mesmo que ainda esteja ocioso [@cpc27, item 20].

**E depois da entrada em uso?** Manutenção do dia a dia vai para o resultado [@cpc27, item 12]. Troca de uma parte importante pode entrar no custo, com baixa da parte antiga [@cpc27, item 13]. Inspeções grandes e regulares, também [@cpc27, item 14]. A baixa da parte antiga é o passo esquecido: sem ela, o balanço passa a contar dois telhados para a mesma casa.

**Pagamos antes de receber?** O pagamento antecipado é ativo até o serviço chegar [@cpc04, item 70].

## Uma migração aberta em doze linhas
A tabela usa a Rede Ipê, que é fictícia. A última coluna é o que a equipe técnica precisa entregar, porque só ela tem.

| Gasto da migração | Tratamento provável | Prova que a equipe técnica traz |
|---|---|---|
| servidores comprados | imobilizado | data em que ficaram prontos para uso |
| frete e instalação deles | parte do custo dos servidores | nota ligada ao equipamento |
| servidor físico dedicado, alugado por quatro anos | arrendamento, se houver controle | cláusula de substituição e quem decide o uso |
| máquinas virtuais por demanda | serviço, despesa | medição mensal |
| desconto por compromisso, pago à vista | pagamento antecipado, e despesa com o uso | prazo e regra do compromisso |
| módulo próprio de agendamento | intangível, se cumprir os critérios | código sob controle da rede e data da viabilidade |
| código extra dentro do sistema do fornecedor | depende: quem controla o que foi escrito? | contrato e possibilidade de levar embora |
| configuração feita por consultoria independente | despesa quando o serviço é prestado | escopo separado da assinatura |
| configuração que só o fornecedor pode fazer | despesa ao longo do acesso, se não for distinta | o que funciona sem ela |
| treinamento | despesa | lista de horas |
| dois ambientes ligados durante a transição | despesa | data de desligamento do antigo |
| conserto de rotina | despesa | registro do que mudou no serviço |

As linhas oito e nove vêm da decisão de 2021. Se o serviço de configuração é distinto do acesso, vira despesa quando a configuração é feita. Se não é distinto, vira despesa conforme o acesso é entregue. Se foi feito por terceiro contratado à parte, vira despesa quando o terceiro presta o serviço [@ifric2021].

## O mesmo contrato em três regras
Fique com 300 de configuração e um acesso de cinco anos, em números inventados.

| Situação | Ano 1 | Anos 2 a 5 |
|---|---|---|
| IFRS e CPC, serviço distinto ou de terceiro | 300 | 0 |
| IFRS e CPC, serviço não distinto, do próprio fornecedor | 60 | 60 por ano |
| ativação da implantação, como no exemplo norte-americano | 60 | 60 por ano |

Entre a primeira linha e a segunda, muda quem assina o contrato e se o serviço é separável. O trabalho é igual, e as pessoas também. Uma arquiteta que pergunta "quem vai configurar?" está, sem querer, perguntando sobre o lucro do ano 1.

Isso cria uma tentação: juntar tudo em um contrato só com o fornecedor para espalhar a despesa. O custo dessa escolha é dependência, assunto de [aula:lockin]. Se a única vantagem do contrato único for o calendário da despesa, a empresa paga em liberdade para comprar aparência.

## O que muda no fluxo de caixa sem mudar o caixa
O caixa total é um fato. O lugar dele na demonstração não é. Pelo CPC 03, só desembolsos que resultam em ativo reconhecido podem aparecer como atividade de investimento [@cpc03, item 16]. Então, se um gasto passa de despesa para ativo, o pagamento sai do caixa das operações e vai para o caixa de investimento. O caixa operacional "melhora", e o saldo no banco é o mesmo.

No arrendamento a mudança é parecida: a parte principal do pagamento vai para o caixa de financiamento [@cpc06, item 50]. Uma empresa que troca serviço por aluguel aumenta o caixa operacional sem receber um real a mais.

Por isso a frase "o caixa não mente" precisa de um complemento. O total não mente. O subtotal depende da classificação. Para comparar uma compra com um serviço, some operação, investimento e financiamento.

Quem investe já faz isso. A revisão da norma de arrendamento registra uma pesquisa com um grupo grande de investidores: com frequência eles devolvem os pagamentos de aluguel do financiamento para a operação antes de analisar a empresa [@iasb2025, p. 5]. A apresentação oficial é o ponto de partida deles, e não a conclusão.

## Nos bancos, a prova fica guardada
Bancos seguem regras do Conselho Monetário Nacional. Corretoras, distribuidoras e instituições de pagamento têm regra própria. A Resolução 4.534, de 2016, condiciona o intangível desenvolvido internamente a sete características, entre elas viabilidade técnica, recursos para concluir e gasto mensurável. E acrescenta uma exigência que toda equipe de tecnologia de banco deveria conhecer: a documentação que comprova essas características fica à disposição do regulador por pelo menos cinco anos, contados do registro do ativo [@cmn4534, art. 2º].

A Resolução 4.535, do mesmo dia, trata do imobilizado. Gasto que aumenta vida útil, eficiência ou produtividade pode ir para o custo do bem. Gasto que só mantém ou recoloca em condição normal de uso é despesa do período [@cmn4535, art. 5º]. Volte às duas ferrovias: é o mesmo critério, escrito mais de cem anos depois.

Na prática, o registro da decisão de arquitetura, o teste que provou a viabilidade e a data de entrada em uso deixam de ser burocracia da equipe. São a prova. Uma decisão registrada como em [aula:adr] já contém boa parte dela.

## Quando um teste "significativo" não diz o tamanho
Antes de a norma de arrendamento valer, quatro pesquisadores de Minas Gerais simularam o efeito em 46 companhias abertas brasileiras, com dados de 2016. O ativo total médio subiria 1,25%. Todos os indicadores testados deram diferença estatisticamente significativa [@colares2018, p. 13-16].

As duas frases parecem brigar, e o motivo ensina a ler estudos deste assunto. Em uma simulação em que toda empresa ganha um ativo e uma dívida, todas se movem para o mesmo lado. Um teste que compara pares detecta isso com certeza, mesmo que o movimento seja pequeno. Ele responde "mudou?", e a resposta era conhecida antes. A pergunta que importa é "quanto, e onde?".

A resposta depende do setor. Em 74 empresas europeias ligadas a turismo, a dívida subiu 31,3%, e o EBITDA, 17,3%, em média [@iasb2025, p. 6-7]. Uma rede de hotéis e uma usina podem adotar a mesma regra no mesmo dia, e só uma delas precisa renegociar um contrato de empréstimo.

## O que entra em vigor em 1º de janeiro de 2027
A Resolução CVM 237, de 23 de dezembro de 2025, aprovou o CPC 51, correspondente à IFRS 18, para exercícios iniciados em 1º de janeiro de 2027 ou depois [@cvm237]. Duas mudanças tocam este assunto.

O **lucro operacional antes de depreciação, amortização e perdas por redução ao valor recuperável** passa a ter nome na norma e fica fora da lista de medidas próprias da administração [@cvm237, item 118]. Já um "EBITDA ajustado", que tira o que a empresa considera incomum, tende a ser medida definida pela administração. Nesse caso, a nota explicativa deve dizer como ela é calculada, por que é útil, e conciliá-la com o subtotal mais próximo da norma [@cvm237, itens 117 e 123].

Quem escreve casos de negócio com EBITDA precisa conferir de qual deles está falando. A partir de 2027 as duas coisas têm obrigações diferentes em uma companhia aberta.

## No setor público, a fronteira é lei
A Lei 4.320, de 1964, divide a despesa em corrente e de capital. Custeio é a dotação para manter serviços já criados, inclusive conservação. Investimento inclui obras, instalações, equipamentos e material permanente [@lei4320, art. 12]. A categoria decide de qual autorização o dinheiro sai, e não só onde ele aparece.

O efeito sobre tecnologia foi registrado no Reino Unido, que tem separação parecida. O órgão nacional de auditoria ouviu gestores dizerem que é mais fácil obter dinheiro de capital para criar algo do que dinheiro corrente para manter. O resultado são serviços digitais entregues sem verba de manutenção, e a passagem para a nuvem aumenta a necessidade justamente do dinheiro mais disputado [@nao2021, p. 38]. Dois anos depois, o órgão voltou ao tema e ligou essa diferença ao estado dos sistemas antigos do governo [@nao2023, p. 32].

É evidência de entrevista e auditoria, sem medida de efeito. Não encontramos nesta busca um estudo equivalente para o governo brasileiro. A pergunta está aberta e é boa.

# quebre
## WorldCom: a despesa que virou equipamento
A regra de corredor erra por distração. O caso mais conhecido de erro deliberado mostra o que acontece quando a fronteira é movida para acertar um número.

A WorldCom era uma das grandes operadoras de telecomunicações dos Estados Unidos. Seu maior gasto era pagar outras redes para levar ligações até o destino. É um custo de operação do período. Quando a receita parou de crescer, a direção financeira passou a transferir parte desse custo para contas de ativo. Do primeiro trimestre de 2001 ao primeiro de 2002, a empresa ativou cerca de 3,5 bilhões de dólares assim [@worldcom2003, p. 11]. Somando outros ajustes, a investigação interna contou mais de 7 bilhões de redução indevida desses custos entre 1999 e 2002 [@worldcom2003, p. 9].

```svg alt="Três trimestres da WorldCom. Publicado: 159, 401 e 240 milhões de dólares de lucro antes dos impostos. Sem a ativação indevida: prejuízos de 401, 440 e 578 milhões" legenda="Cada par é um trimestre. A distância entre a barra verde e a vermelha é o custo de operação que foi parar no balanço: 560, 841 e 818 milhões."
<svg viewBox="0 0 400 322" font-family="system-ui"><rect width="400" height="322" fill="#0f1419"/><path d="M20 140H388" stroke="#a9b7c6" stroke-width="2"/><rect x="34" y="109.8" width="46" height="30.2" rx="3" fill="#17352b" stroke="#34d399" stroke-width="2"/><text x="57" y="101.78999999999999" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">159</text><rect x="88" y="140" width="46" height="76.2" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="111" y="235.19" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">−401</text><text x="84" y="288" font-size="15" fill="#a9b7c6" text-anchor="middle">2º tri 2001</text><rect x="156" y="63.8" width="46" height="76.2" rx="3" fill="#17352b" stroke="#34d399" stroke-width="2"/><text x="179" y="55.81" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">401</text><rect x="210" y="140" width="46" height="83.6" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="233" y="242.6" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">−440</text><text x="206" y="288" font-size="15" fill="#a9b7c6" text-anchor="middle">4º tri 2001</text><rect x="278" y="94.4" width="46" height="45.6" rx="3" fill="#17352b" stroke="#34d399" stroke-width="2"/><text x="301" y="86.4" font-size="15" fill="#34d399" text-anchor="middle" font-weight="700">240</text><rect x="332" y="140" width="46" height="109.8" rx="3" fill="#3f2529" stroke="#fb8b8b" stroke-width="2"/><text x="355" y="268.82" font-size="15" fill="#fb8b8b" text-anchor="middle" font-weight="700">−578</text><text x="328" y="288" font-size="15" fill="#a9b7c6" text-anchor="middle">1º tri 2002</text><rect x="20" y="16" width="14" height="14" fill="#34d399"/><text x="42" y="29" font-size="15" fill="#34d399" text-anchor="start">lucro publicado, US$ milhões</text><rect x="20" y="299" width="14" height="14" fill="#fb8b8b"/><text x="42" y="312" font-size="15" fill="#fb8b8b" text-anchor="start">sem a ativação indevida</text></svg>
```

Em três dos cinco trimestres, o lucro publicado era prejuízo [@worldcom2003, p. 11]. O objetivo era manter o custo de rede em cerca de 42% da receita, quando na verdade passava de 50% [@worldcom2003, p. 9].

A justificativa apresentada depois tinha um argumento de negócio: a empresa havia contratado capacidade para uma demanda que ainda não viera, e a despesa deveria esperar a receita. É a teoria do confronto entre custo e benefício usada sem freio. A comissão respondeu que faltava base contábil e cálculo, e que o único resultado constante dos lançamentos era a razão de 42% [@worldcom2003, p. 100-101].

## Os sinais estavam do lado da engenharia
O que interessa a quem desenha sistemas é como a fraude aparecia fora da contabilidade. O relatório permite montar uma lista.

- Os valores entraram no ativo sem a autorização de gasto que todo projeto de capital precisava ter [@worldcom2003, p. 103].
- No relatório de investimentos, uma linha chamada "Corporativo" somava 2,3 bilhões em três trimestres. A área que cuidava da rede inteira somava 2,9 bilhões [@worldcom2003, p. 118-119].
- A área técnica recebia ordem de gastar 2,4 bilhões no ano, enquanto o mercado ouvia uma previsão perto de 5 bilhões [@worldcom2003, p. 120-121].
- Um diretor de operações olhou os lançamentos e, em minutos, achou valores grandes e redondos que saltavam aos olhos [@worldcom2003, p. 120].
- Vendedores de um fornecedor reclamaram de não receber sua parte de um investimento que, na rede, não existia [@worldcom2003, p. 121].

Todos esses sinais têm a mesma forma: **havia ativo no papel sem coisa correspondente no mundo**. Para cada valor ativado, alguém da área técnica deveria conseguir apontar o que é, onde está e quando entrou em uso. Quando ninguém consegue, a pergunta precisa subir.

Subir, ali, custava caro. Pessoas do controle de patrimônio contaram que não tinham a quem reclamar: a auditoria interna respondia em parte ao diretor financeiro, e a chefia delas pedia os lançamentos [@worldcom2003, p. 117]. Algumas se recusaram a lançar. Outras lançaram com medo de perder o emprego. A fraude foi exposta quando a auditoria interna insistiu, contra a vontade da direção [@worldcom2003, p. 123]. Um canal que não passe por quem manda lançar é parte do controle, e não um detalhe de cultura.

A comissão não entrevistou as principais pessoas envolvidas e avisa que não ouviu o lado delas [@worldcom2003, p. 3, 7].

## A versão discreta: escolhas legais que alisam o lucro
Fraude é rara. A pergunta de pesquisa mais útil é se o julgamento permitido pela norma é usado para maquiar. Os estudos não concordam.

| Estudo | O que mediu | O que encontrou | Limite principal |
|---|---|---|---|
| Brettschneider, Alemanha [@brettschneider2019] | ativação de desenvolvimento e variação do retorno | mais ativação quando o retorno cai, sinal de alisamento | 23 empresas, 92 observações, trabalho de estudante publicado em revista própria para isso |
| Canace, Jackson e Ma, Estados Unidos [@canace2018] | pesquisa, capital e metas de lucro | quem atinge a meta por pouco tem investimento em capital anormalmente alto, e a soma dos dois não muda | lemos o resumo |
| Gonçalves, Brasil [@goncalves2017] | relevância do gasto para o preço da ação | o mercado considera informativos tanto o gasto ativado quanto o lançado em despesa | de 127 empresas de tecnologia mais alta, 19 ativavam [@goncalves2017, p. 53] |

O segundo resultado merece atenção. Se a soma de pesquisa e capital não muda quando a empresa está perto da meta, a sugestão é que o trabalho continuou igual e mudou de rótulo.

O terceiro parece dizer o contrário, e não diz. Uma informação pode ser útil para o mercado na média e ser usada para alisar em parte dos casos. Gonçalves conclui que o alisamento é pouco provável em sua amostra e, no mesmo texto, avisa que não o testou em detalhe [@goncalves2017, p. 60]. Para decidir entre as leituras seria preciso ver, por projeto, o que foi ativado e o que aconteceu com ele depois. As demonstrações publicadas não mostram isso.

## Onde o viés tem teorema: empresas com retorno regulado
Em 1962, Harvey Averch e Leland Johnson analisaram empresas cujo regulador garante um retorno sobre o capital. Não abrimos o artigo original; a derivação abaixo é da aula, e a ideia é a que os trabalhos seguintes atribuem a eles.

::: teorema Viés para o capital
Uma empresa escolhe capital $K$ e outros insumos $L$, com receita $R(K,L)$, custo do capital $r$ e preço $w$ dos outros insumos. O regulador limita o retorno sobre o capital a $s > r$, isto é, $R - wL \le sK$. Se o limite está ativo, com multiplicador $0 < \lambda < 1$, a empresa usa mais capital por unidade de outros insumos do que minimizaria o custo.
:::

::: demonstracao
Maximize $R - wL - rK$ com multiplicador $\lambda$ sobre $R - wL - sK \le 0$. As condições de primeira ordem são
$$ (1-\lambda) R_L = (1-\lambda) w, \qquad (1-\lambda) R_K = r - \lambda s $$
Logo $R_L = w$ e
$$ R_K = \frac{r - \lambda s}{1-\lambda} = r - \frac{\lambda (s-r)}{1-\lambda} < r $$
Dividindo, a taxa de troca entre os insumos fica $R_K / R_L < r/w$. No custo mínimo ela seria igual a $r/w$. Com produtividade marginal decrescente, uma razão menor significa capital em excesso.
:::

A intuição cabe em uma frase: com o limite ativo, o lucro é $(s-r)K$, e cada real de capital a mais rende $s-r$, enquanto cada real de operação rende zero.

A teoria é limpa. A evidência foi disputada por sessenta anos. Derek McKay reexaminou em 1976 três estudos que diziam confirmar o efeito, criticou os dados de cada um, refez um deles e não achou viés [@mckay1976]. Karl Dunkle Werner e Stephen Jarvis voltaram ao problema com décadas de decisões tarifárias dos Estados Unidos. Um ponto percentual a mais de retorno permitido vem com 2% a 4% mais ativos, sem aumento claro do custo de operação. A estimativa de custo extra para quem paga a conta é de 7 bilhões de dólares por ano, em média [@dunkle2026, p. 1, 11-12]. É associação dentro de cada empresa ao longo do tempo; os instrumentos que dariam uma leitura causal mais forte ficaram fracos, e o texto diz isso [@dunkle2026, p. 3].

No Brasil, uma dissertação da UNIFEI sobre distribuidoras de energia descreve um mecanismo parente. O bem totalmente depreciado sai da base que remunera a empresa. Torna-se vantajoso trocá-lo, ainda que funcione [@mata2022, p. 41]. É descrição de incentivo a partir da regra, e não medida de quantas trocas ocorreram.

E a solução? O regulador de água da Inglaterra passou, na revisão de preços de 2014, a olhar o gasto total, para retirar a preferência por obra. Um parecer de consultoria de 2025 lembra que o viés anterior nunca foi bem demonstrado, que há pouca evidência de que o gasto total tenha mudado o comportamento, e que uma revisão do setor recomendou voltar a separar [@frontier2025, p. 1]. O parecer foi escrito para participar dessa disputa. Mesmo assim, o aviso serve: juntar envelopes não garante a escolha certa.

## Dois governos que pagaram mais porque o ano ficava bonito
O experimento britânico com a nuvem mostrou empresas indo para o lado do *capital*. Estes dois casos mostram o movimento contrário, com o mesmo motor. Os dois vêm de órgãos de auditoria.

**Prédios federais nos Estados Unidos.** Pela regra de registro do orçamento federal, comprar ou construir exige lançar o custo inteiro no primeiro ano. Um aluguel de operação lança a parcela do ano mais o custo de cancelar. O aluguel fica com cara de barato em qualquer ano que se olhe. Em 2008, o órgão de auditoria do Congresso examinou sete aluguéis da agência que cuida dos imóveis. Quatro sairiam mais caros do que construir, em 83,3 milhões de dólares somados ao longo de 30 anos. Só um escritório em Chicago respondia por uns 40 milhões. A agência explicou que não tinha dinheiro de capital disponível na hora [@gao2008].

**Escolas e hospitais no Reino Unido.** Durante décadas, o governo contratou empresas para construir e manter prédios públicos em troca de pagamentos por 25 ou 30 anos. A maior parte dessa dívida não entrava nas contas nacionais. O órgão de auditoria registrou que isso criava incentivos de curto prazo sem relação com o valor obtido, que o Tesouro pensou em retirá-los e preferiu não fazê-lo [@naopfi2018, p. 5, 11]. Em um grupo de escolas, o custo acumulado em caixa era cerca de 40% maior do que com dívida pública [@naopfi2018, p. 16].

Um detalhe completa a lição. As mesmas dívidas *apareciam* nos balanços dos departamentos, feitos por outra norma, e eram informadas ao Parlamento [@naopfi2018, p. 11-12]. Ninguém escondeu nada. Havia dois retratos corretos, e a decisão seguiu o que deixava o número mais leve.

Os limites: sete aluguéis escolhidos não representam todos, e quatro contra três não é unanimidade. Os 40% são de um grupo de escolas. O relatório também lista ganhos possíveis do arranjo privado, como certeza sobre o custo da obra, e reclama da falta de dados para avaliá-los [@naopfi2018, p. 5, 8].

Junte os três casos e aparece uma regra que nenhum deles enuncia sozinho. O problema nunca foi CAPEX ou OPEX. **Foi haver duas portas com alturas diferentes para o mesmo gasto.** Onde a porta do capital era mais larga, comprou-se servidor. Onde a do aluguel era mais larga, alugou-se prédio.

## O mesmo desenho, dentro de casa: o bônus por EBITDA
Uma diretoria avaliada por EBITDA está em uma posição parecida com a da empresa regulada. No indicador, o capital é grátis, e a operação custa um por um. A semelhança é uma leitura da aula. O comportamento, porém, foi estudado, e dois trabalhos chegam a avaliações opostas do mesmo arranjo.

Oded Rozenbaum examinou empresas cujas direções destacam o EBITDA na divulgação anual de resultados. Elas investem em capital e se endividam mais do que as concorrentes do setor, e têm desempenho operacional mais fraco, que o autor atribui à depreciação maior [@rozenbaum2019]. É o mecanismo desta aula em tamanho natural: a despesa que o indicador esconde cresce porque ninguém é cobrado por ela.

Matthew Bloomfield e colegas olharam 8.000 contratos anuais de remuneração, entre 2006 e 2017, e propõem que a omissão é de propósito e pode ser boa. Quem é avaliado pelo lucro final tende a cortar investimento que só rende depois. Tirar esse custo do bônus corrige a miopia. E a depreciação herdada de quem veio antes é passado; cobrá-la de quem acabou de chegar distorce a próxima decisão. De acordo com isso, o uso do EBITDA é maior no começo do mandato e diminui com o tempo [@bloomfield2020, p. 1-3].

Quem tem razão? Os dois textos dão a condição. O escudo ajuda quando a tendência natural é investir de menos, e piora o quadro quando é investir demais [@bloomfield2020, p. 13]. Nenhum dos dois sorteou empresas para receber um bônus ou outro, então a escolha do indicador pode ser consequência do tipo de empresa. A pergunta útil para uma reunião é: **aqui, sobra investimento parado ou falta?** Se há servidor comprado e desligado, o indicador que esconde capital está do lado errado.

A equipe técnica do IASB resume um caso próximo. Depois que os arrendamentos entraram no balanço nos Estados Unidos, empresas reduziram contratos longos e aumentaram compras. A mudança foi maior nas que tinham mais motivos para mostrar EBITDA alto [@iasb2025, p. 29]. Outro estudo do mesmo levantamento viu 80% das empresas permanecerem no mesmo grupo de intensidade de aluguel [@iasb2025, p. 20]. As duas coisas convivem: a maioria não mexe em nada, e uma parte mexe na direção que o indicador recompensa.

Orçamento anual cria um segundo empurrão. Paul Décaire e Denis Sosyura examinaram o gasto diário com anúncios de 539 empresas. Quem chegava ao último mês com sobra aumentava o gasto em 44%, e esses anúncios vendiam menos [@decaire2023, p. 2-3]. É publicidade, e não tecnologia. O mecanismo, dinheiro que some se não for usado, existe em qualquer envelope com data de validade.

## A frase que todo mundo repete, e de onde ela veio
"A nuvem transforma CAPEX em OPEX" circula como se fosse resultado de pesquisa. Uma tese de doutorado da UFRN, de 2014, permite ver a frase viajando. Ao reunir os benefícios da nuvem descritos por outros textos, ela registra a troca de investimento por despesa entre as vantagens mais citadas [@medeiros2014, p. 15, 49]. Vários desses textos se apoiam no relatório de Berkeley, de 2009. É o mesmo relatório que disse preferir outra descrição [@armbrust2009, p. 10].

A tese acrescenta uma ressalva que a frase costuma perder no caminho: em nuvem privada, o órgão público pode precisar investir em infraestrutura para adequar o que tem [@medeiros2014, p. 60]. A troca depende do modelo de contratação, e não da palavra.

Vale o exercício em qualquer apresentação: siga a frase até a fonte. Com frequência, quem está no começo da corrente disse algo mais cuidadoso do que quem está no fim.

## Quem paga a conta que não aparece
Quando um envelope é farto e o outro é magro, alguém trabalha no meio. As equipes de operação mantêm no ar o que o projeto entregou sem verba de continuidade. As horas de quem desenvolve passam a ser classificadas em planilhas, com pressão para que caiam do lado ativável. O registro de horas pode ser honesto e útil. Deixa de ser quando a pessoa que preenche sabe qual resposta agrada.

Duas regras protegem a todos. A classificação se decide antes, por critério escrito, e não pessoa a pessoa no fim do mês. E ninguém que registra fatos técnicos é avaliado pelo percentual que virou ativo.

# agora
## Uma ficha para levar à controladoria
A ficha cabe em uma página e responde ao que a contabilidade não consegue descobrir sozinha. O exemplo é da Rede Ipê, com valores inventados em milhares de reais.

| Campo | Exemplo preenchido |
|---|---|
| o que foi contratado, em uma frase | capacidade dedicada para o sistema de agendamento |
| partes do preço | servidor dedicado 90; suporte 20; configuração 40 |
| quem controla o uso, e quem pode trocar o bem | a rede decide o uso; o fornecedor só troca se quebrar |
| prazo firme, e opções de sair ou renovar | três anos firmes, renovação de um |
| o que sobra conosco no fim | nada do servidor; os roteiros de configuração, sim |
| quem faz a configuração, e se dá para separar | consultoria independente, em contrato próprio |
| data em que fica pronto para uso | 1º de setembro, com o teste que comprova |
| quando se paga | anual, adiantado |
| caixa ano a ano, somando tudo | 150, 110, 110 |
| dúvida que queremos resolver | o servidor dedicado é arrendamento? |

Escreva a dúvida como pergunta, e não como pedido de resposta favorável. "Dá para ativar?" convida a procurar um jeito. "O que precisamos demonstrar?" convida a verificar.

Não use a ficha para um gasto pequeno e rotineiro. Pergunte à controladoria qual é o valor a partir do qual ela quer ser avisada.

## Cinco perguntas para ler o número de outra empresa
A ficha serve para dentro. Para avaliar um fornecedor, um concorrente ou uma empresa que se pretende comprar, use estas perguntas nas demonstrações publicadas.

1. **O caixa de operação menos o de investimento cresce junto com o lucro?** Se o lucro sobe e essa diferença não, procure o que passou a ser ativado.
2. **O gasto de capital passa a depreciação há quantos anos?** Pelo teorema do crescimento, isso é esperado em quem cresce. Em quem não cresce, pede explicação.
3. **Quanto do desenvolvimento foi ativado, e essa fração mudou?** Uma fração estável é política. Uma fração que salta no ano de meta apertada é pergunta.
4. **O EBITDA publicado inclui ou exclui aluguéis?** Compare duas empresas somente depois de igualar isso.
5. **A nota de políticas contábeis mudou de redação?** Mudança de critério costuma aparecer ali antes de aparecer na conversa.

Nenhuma resposta prova má-fé. Cada uma tem explicações honestas, e os estudos da parte anterior mostram como é difícil separar as duas coisas de fora. As perguntas servem para saber o que perguntar.

## Quando o envelope certo está vazio
A situação é comum: a melhor opção é um serviço, e só há verba de capital. Ou o contrário. Um roteiro que não pede a ninguém para torcer a classificação:

1. **Escreva a decisão sem falar de envelope.** Opções, caixa de cinco anos com faixa, riscos, o que muda para as pessoas.
2. **Peça a classificação de cada opção à controladoria.** Traga a resposta por escrito, com a data.
3. **Mostre o desencontro em uma linha.** "A opção recomendada pede 4,2 por ano de operação, e o orçamento aprovado tem 15 de capital."
4. **Peça a troca de verba a quem pode dá-la.** Uma transferência entre envelopes com teto total igual costuma ser mais fácil de defender do que verba nova.
5. **Se a resposta for não, registre o custo do não.** "Manter os envelopes como estão leva à opção B, que custa X a mais em cinco anos." Isso informa, sem acusar.
6. **Marque a data em que o pedido volta.**

O passo 5 é o que mais ensina a organização. Depois de três registros parecidos, a regra do orçamento vira o assunto, no lugar do projeto.

Não use o roteiro para gastos pequenos nem no meio de um incidente. E não o use para contornar um corte que foi decidido com conhecimento da consequência: nesse caso, a decisão já foi tomada, e cabe respeitá-la.

## Exercícios
::: exercicio 1. Classificar com motivo
Diga o tratamento provável e o fato que o sustenta: (a) troca de discos queimados; (b) troca de todos os discos por outros que triplicam a capacidade; (c) aluguel de vinte tablets por três anos; (d) curso para a equipe operar o banco de dados novo; (e) assinatura de software paga em janeiro para o ano inteiro, vista em 31 de janeiro.
:::

::: solucao
(a) Despesa: é manutenção, e devolve o que havia. (b) Provável aumento do custo do bem, com baixa dos discos antigos: é a Highland Railway, a máquina passa a servir para mais. (c) Pode ir para despesa pela isenção de baixo valor, já que tablets são exemplo da própria norma; é uma escolha da empresa. (d) Despesa: treinamento está fora do custo. (e) Um doze avos é despesa de janeiro, e onze doze avos são pagamento antecipado.

Erro comum em (b): esquecer a baixa. O balanço ficaria com dois conjuntos de discos, e a máquina tem um.
:::

::: exercicio 2. O aluguel por dentro
Um equipamento identificado é alugado por quatro anos, com pagamento de 50 no fim de cada ano e taxa de 10%. Monte passivo inicial, juros, depreciação e despesa de cada ano. Em que ano a despesa passa a ser menor que o pagamento?
:::

::: solucao
O passivo inicial é $50/1{,}1 + 50/1{,}1^2 + 50/1{,}1^3 + 50/1{,}1^4 = 158{,}49$. A depreciação em partes iguais é 39,62 por ano.

| Ano | Juros | Depreciação | Despesa | Dívida no fim |
|---|---|---|---|---|
| 1 | 15,85 | 39,62 | 55,47 | 124,34 |
| 2 | 12,43 | 39,62 | 52,06 | 86,78 |
| 3 | 8,68 | 39,62 | 48,30 | 45,45 |
| 4 | 4,55 | 39,62 | 44,17 | 0 |

A soma é 200, igual aos quatro pagamentos, como manda o teorema da conservação. A despesa fica abaixo de 50 a partir do ano 3. Quem mostrar só o ano 1 dirá que o aluguel piorou o lucro; quem mostrar só o ano 4 dirá o contrário.
:::

::: exercicio 3. Duas empresas gêmeas
Alfa e Beta gastam o mesmo com software próprio, e esse gasto cresce 10% ao ano há muitos anos. Alfa ativa tudo e reparte por cinco anos. Beta lança tudo como despesa. No ano, cada uma gasta 100 e tem lucro de 50 antes desse gasto. Calcule o lucro das duas. O que acontece se o crescimento parar e o gasto ficar em 100 para sempre?
:::

::: solucao
Pelo teorema do regime constante, com $g=0{,}1$ e $n=5$, a despesa de Alfa é 83,4. O resultado de Alfa é $50 - 83{,}4 = -33{,}4$, e o de Beta é $50 - 100 = -50$. O caixa das duas é $-50$.

Se o gasto ficar em 100, em quatro anos a despesa de Alfa também chega a 100, e as duas ficam iguais no resultado. No balanço continuam diferentes: Alfa mantém um saldo de $100 \times (0{,}8+0{,}6+0{,}4+0{,}2) = 200$. Seu retorno sobre ativos será menor que o de Beta para sempre, com o mesmo negócio.
:::

::: exercicio 4. Provar o que o indicador deixa passar
Mostre que trocar um serviço de custo anual $a$ por um arrendamento com os mesmos pagamentos aumenta o EBITDA de cada ano em exatamente $a$, e que a soma dos lucros do contrato não muda.
:::

::: solucao
No serviço, $a$ é despesa de operação e reduz o EBITDA em $a$. No arrendamento, os pagamentos somam $na$ e são reconhecidos como depreciação do ativo, que soma $V$, e juros da dívida, que somam $na - V$, com $V$ igual ao valor presente. Os dois ficam fora do EBITDA por definição, logo ele sobe $a$ em cada ano. A soma das despesas é $V + (na - V) = na$, igual à do serviço. O EBITDA acumulado subiu $na$ sem que um real tenha deixado de sair.
:::

::: exercicio 5. A taxa do teto
Uma secretaria municipal precisa de equipamentos de 900. O orçamento permite 260 por ano e não aceita compra acima disso. Um fornecedor oferece aluguel de 260 por cinco anos, com pagamento no fim de cada ano. A prefeitura consegue dinheiro a 11% ao ano. Calcule o que o teto custa, em valor de hoje, e escreva a frase que você levaria à reunião. Use $1/1{,}11 + \dots + 1/1{,}11^5 = 3{,}696$.
:::

::: solucao
O aluguel vale hoje $260 \times 3{,}696 = 961$. A compra custa 900. O teto custa 61 em valor de hoje, cerca de 7% do equipamento.

A frase: "O limite anual nos leva a pagar 1.300 em cinco anos por algo que custa 900. Mesmo contando o custo do dinheiro, são 61 a mais. Pedimos autorização para comprar em um exercício e reduzir os quatro seguintes."

Duas ressalvas mostram domínio. O aluguel pode incluir manutenção e troca, e então a comparação está injusta: separe esse valor. E a liberdade de devolver o equipamento tem preço; se a secretaria puder encerrar o contrato sem multa, parte dos 61 é seguro, e não desperdício. Como empréstimo e compra pública têm regras próprias, a área jurídica entra antes da reunião.
:::

::: exercicio 6. Questão de qualificação: o data center do Banco Alameda
O Banco Alameda é fictício, e os valores são inventados, em milhões de reais. Os servidores de um dos dois data centers completam cinco anos. As áreas trouxeram dados que não combinam.

- **Infraestrutura**: renovar tudo custa 12, mais 1,5 por ano de operação. Dos servidores atuais, 40% estão totalmente depreciados e funcionam sem falha acima do normal.
- **Nuvem**: 4,2 por ano, com incerteza de 30% para mais ou para menos, e uma migração de 3, da qual 1,2 é código próprio. Nada foi medido com carga real.
- **Negócio**: a demanda crescerá 25% ao ano. **Tecnologia**: nos últimos três anos cresceu 5%.
- **Finanças**: há 15 aprovados no envelope de capital. O de operação está congelado. O bônus da diretoria depende do EBITDA.
- **Risco**: a equipe que opera o data center tem quatro pessoas, e duas pretendem se aposentar em três anos.

Escreva a recomendação em uma página. Diga o que decide, o que não decide, o que falta medir e como tratar o envelope congelado.
:::

::: solucao
**A conta de cinco anos.** Renovar: $12 + 5 \times 1{,}5 = 19{,}5$. Nuvem: $3 + 5 \times 4{,}2 = 24$, e a faixa vai de 17,7 a 30,3. Os intervalos se cruzam: a diferença entre as opções é menor que a incerteza de uma delas. Descontando a 10% ao ano, com o investimento hoje e os demais gastos no fim de cada ano, ficam 17,7 e 18,9. A conta não decide.

**O que os indicadores dizem.** No ano 1, supondo tudo em uso desde o início, a renovação tira 1,5 do EBITDA, e a nuvem tira 6,0, somando os 1,8 da migração que não viram ativo. No lucro, 3,9 contra 6,2. Quem é avaliado pelo EBITDA verá um abismo onde a conta de cinco anos vê um empate. Isso precisa estar escrito, com esse nome: conflito entre o indicador e a decisão.

**Primeira resposta defensável: escalonar.** Manter os 40% que funcionam, trocar 60% agora por 7,2 e decidir o resto em dois anos. Se a operação dos antigos custar 0,6 a mais por ano, o total sem nova compra é 17,7, e com uma segunda compra de 4,8 é 22,5. O que se compra com a diferença é informação: em dois anos se saberá quem acertou a demanda. Exige um plano para falha dos servidores antigos e para a saída das duas pessoas.

**Segunda resposta defensável: migrar por partes.** Começar pelas cargas de pico, em que pagar pelo uso rende mais, e medir. O argumento forte aqui é a equipe pequena, e não o preço. Exige descongelar parte do envelope de operação, com o mesmo valor retirado do envelope de capital.

**Respostas que não passam.** Escolher a renovação porque há 15 aprovados em capital: é gastar o envelope, e não decidir. Escolher a nuvem porque "OPEX é melhor". Usar os 25% do negócio ou os 5% da tecnologia sem dizer por quê. Pedir à contabilidade que ative a migração inteira para o EBITDA fechar.

**Critérios de correção.** Soma do caixa com faixa, 25 pontos. Conflito do indicador nomeado e encaminhado a quem governa o bônus, 20. Tratamento da demanda como incerteza, com dado que a resolve, 20. Classificação proposta com a dúvida entregue à controladoria, 15. Pessoas da operação tratadas como parte da decisão, 10. Data e gatilho de revisão, 10.
:::

## Roteiro de pesquisa pequeno e viável
**Pergunta.** A decisão de 2021 sobre configuração de software em nuvem mudou o que companhias abertas brasileiras ativam?

**Dado.** As demonstrações entregues à CVM são públicas. Escolha 40 empresas de setores intensivos em software. Leia, de 2019 a 2023, a nota de políticas contábeis e a de intangíveis.

**Método.** Duas pessoas codificam cada nota sem ver a resposta da outra: menciona a decisão, mudou a política, baixou saldo, quanto. Meça a concordância antes de usar os números. Descreva primeiro; só depois compare quem usava muito software de terceiros com quem usava pouco.

**Ameaças.** Empresas podem baixar saldo sem citar a decisão. A pandemia mexeu com os mesmos anos. Quem escreve notas melhores parece mudar mais. Quarenta empresas permitem descrever, e não estimar um efeito pequeno.

# lembrar
## O que está em disputa agora
**A regra do software em nuvem.** A IFRS e a norma norte-americana chegam a respostas diferentes para configuração e implantação. Em setembro de 2025, os Estados Unidos abandonaram a divisão do projeto em etapas e passaram a ativar a partir do momento em que o financiamento está comprometido e a conclusão é provável, sem incerteza grande de desenvolvimento [@rsm2025, p. 3-5]. O texto que lemos é de uma firma de auditoria que reproduz trechos da norma. Quem trabalha em um grupo com matriz lá e operação aqui pode ter dois números para o mesmo projeto, ambos corretos.

**O que contar como desempenho.** A partir de 2027, no Brasil, medidas próprias da administração vêm com conciliação. Resta ver se isso reduz o poder do EBITDA dentro das empresas, onde a norma não chega.

**Separar ou juntar envelopes.** A defesa do gasto total nasceu para remover um viés. Dez anos depois, há quem recomende voltar atrás. A evidência dos dois lados é fraca, e isso é um resultado: ninguém deveria importar a regra de outro setor com certeza.

**Medir ou governar.** Para quem segue a norma, uma boa classificação é a que retrata bem. Para quem estuda a contabilidade como prática social, ela é um instrumento que distribui poder. As duas posições se testam na mesma pergunta: se uma empresa unisse os envelopes amanhã, a arquitetura mudaria? Se não mudasse nada, a classificação só descrevia. Se mudasse muito, ela governava.

## Problemas em aberto, e como investigar
::: aberto O rótulo muda a arquitetura dentro da empresa?
Temos evidência para impostos e para tarifas reguladas. Não encontramos nesta busca um estudo que observe a escolha técnica por projeto.
**Método:** acompanhar propostas de arquitetura antes e depois de uma empresa unificar envelopes, comparando com unidades que ainda não mudaram.
**Dado:** registros de decisão, pedidos de verba e custo real por 24 meses.
**Ameaça:** unidades que mudam primeiro podem ser as mais bem administradas.
**O que mudaria a conclusão:** a mesma proporção de propostas de compra depois da unificação, com intervalo estreito em torno de zero.
:::

::: aberto Falar mais de nuvem informa quem lê o balanço?
Uma dissertação de 2026 da Universidade de Dakota do Sul mediu o texto de relatórios anuais de 2004 a 2025. Linguagem otimista sobre nuvem veio com mais discordância entre analistas; linguagem mais firme, com menos [@askar2026].
**Método:** separar a frase contábil da frase de propaganda e testar cada uma.
**Ameaça:** empresas com futuro mais incerto podem usar tom mais otimista, e a incerteza explicaria as duas coisas.
:::

::: aberto Ativar é sinal ou maquiagem?
A Alemanha e o Brasil deram respostas que não se encaixam, com amostras pequenas e medidas diferentes.
**Método:** seguir projetos ativados até a baixa ou o sucesso, e comparar os ativados perto de uma meta de lucro com os demais.
**Dado:** é interno, e exige acordo com empresas ou acesso de regulador.
**O que mudaria a conclusão:** a mesma taxa de fracasso nos dois grupos enfraqueceria a leitura de maquiagem.
:::

## O que levar
Três frases resistem a tudo o que foi lido aqui.

A classificação desloca despesa no tempo e não cria nem apaga gasto. O deslocamento parece ganho enquanto a empresa cresce e cobra quando ela encolhe.

Quem escolhe por um subtotal escolhe pelo que o subtotal esconde. Para comparar compra e serviço, some o caixa inteiro, com faixa, e ponha o indicador da diretoria ao lado, com o nome dele.

A fronteira segue o controle, e controle é um fato que a equipe técnica conhece. Levar esse fato limpo, na hora certa, é a contribuição que ninguém mais pode dar.

Nada aqui é aconselhamento contábil, tributário ou de investimento. O tratamento de um caso real é de quem tem habilitação e o contrato na mão.
