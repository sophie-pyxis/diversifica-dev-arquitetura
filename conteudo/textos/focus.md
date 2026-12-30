# ideia
## Um formato comum promete três coisas, e entrega uma de cada vez
Quem ouve "agora a fatura vem no padrão" costuma imaginar uma coisa só. São três, e elas chegam em momentos diferentes.

::: definicao As três camadas de um padrão de dados
**Forma.** As colunas têm os mesmos nomes, tipos e valores aceitos. Um programa verifica.
**Sentido.** Cada nome quer dizer a mesma coisa para quem escreve e para quem lê. Um programa verifica uma parte. O resto pede leitura da definição.
**Conduta.** Quem gera o dado se compromete com regras: o que entregar, como corrigir, o que documentar. Verifica-se com o tempo, e com reclamação.
:::

A divisão é desta aula. A especificação FOCUS trabalha nas três. Ela lista colunas, define cada uma e escreve requisitos com as palavras `MUST`, `SHOULD` e `MAY` em maiúsculas, que têm sentido fixo em documentos técnicos: obrigatório, recomendado e permitido [@focusvisao]. Uma equipe que recebe o arquivo com os nomes certos ganhou a primeira camada. As brigas de reunião moram na segunda.

## O que está em vigor hoje, e quando isto foi lido
A versão vigente é a **1.5**, publicada em 3 de dezembro de 2026. A conferência foi feita em 28 de dezembro de 2026, no repositório oficial. O registro de mudanças diz que ela acrescenta 27 colunas e um conjunto de dados, em relação à 1.4 [@focusmudancas].

O nome "FOCUS" designa hoje cinco tabelas que se ligam [@focusmodelo]:

| Conjunto | O que guarda | Obrigatório? |
|---|---|---|
| Cost and Usage | cada cobrança e cada uso | sempre |
| Billing Period | os meses de cobrança e se estão abertos ou fechados | quando há faturas a pagar |
| Invoice Detail | as linhas da fatura emitida, com vencimento e imposto | quando há faturas a pagar |
| Contract Commitment | os termos dos contratos | quando há compromisso contratado |
| SKU Price | a lista de preços | é prévia: pode mudar sem aviso na próxima versão |

A primeira tabela tem 69 colunas. Só 21 são obrigatórias em qualquer caso, 44 dependem de como o fornecedor trabalha e 4 são recomendadas [@focuscostusage]. Isso responde a uma dúvida comum: dois arquivos podem estar certos e ter colunas diferentes. Um fornecedor sem regiões não precisa entregar a coluna de região.

A lição usa duas das 21. Vale entendê-las a fundo, porque quase toda conta errada em FOCUS nasce na diferença entre elas.

## Dois relógios marcam a mesma compra
O **custo faturado** segue o relógio da cobrança. O **custo efetivo** segue o relógio do consumo. A especificação dá nomes aos dois lados da compra antecipada. A **cobrança que cobre** é a que paga por outras, como o compromisso anual da Maré. A **cobrança coberta** é o uso que se apoia nela [@focusfaturado; @focusefetivo]. As regras são curtas:

| Linha | Faturado | Efetivo |
|---|---|---|
| compra que cobre outros usos | o valor cobrado | zero |
| uso totalmente coberto | zero | a parte da compra que cabe a este uso |
| uso comum, sem cobertura | o valor cobrado | igual ao faturado |
| imposto e crédito | o valor cobrado | igual ao faturado |

A palavra "crédito" confunde. Em FOCUS, um desconto não é uma linha negativa: ele aparece como preço menor na própria cobrança. Crédito é um incentivo à parte, com linha própria.

```svg alt="Em cima, uma compra de 1.200 em janeiro com faturado 1.200 e efetivo 0. Dela descem setas para doze usos mensais, cada um com faturado 0 e efetivo 100" legenda="Siga o ponto amarelo. O dinheiro sai de uma vez, no alto. O custo desce para os meses que ele cobriu. Some qualquer uma das duas fileiras no ano e o total é 1.200."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><rect x="90" y="16" width="220" height="74" rx="12" fill="#1b2f4a" stroke="#6aaeff" stroke-width="2.5"/><text x="200" y="42" font-size="17" text-anchor="middle" fill="#e6edf3" font-weight="700">compra que cobre</text><text x="200" y="66" font-size="16" text-anchor="middle" fill="#6aaeff" font-weight="700">faturado 1.200</text><text x="200" y="84" font-size="15" text-anchor="middle" fill="#a9b7c6">efetivo 0</text><g stroke="#facc15" stroke-width="2.5" fill="none"><path d="M130 90L62 158"/><path d="M176 90L154 158"/><path d="M224 90L246 158"/><path d="M270 90L338 158"/></g><g fill="#facc15"><path d="M56 154l3 11 9-6z"/><path d="M149 155l3 11 8-7z"/><path d="M240 159l8 7 3-11z"/><path d="M332 159l9 6 3-11z"/></g><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M130 90L62 158"/></circle><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.6s" repeatCount="indefinite" path="M270 90L338 158"/></circle><g fill="#3b3413" stroke="#facc15" stroke-width="2.5"><rect x="16" y="168" width="84" height="66" rx="9"/><rect x="110" y="168" width="84" height="66" rx="9"/><rect x="206" y="168" width="84" height="66" rx="9"/><rect x="300" y="168" width="84" height="66" rx="9"/></g><g font-size="15" text-anchor="middle" fill="#e6edf3"><text x="58" y="188">jan</text><text x="152" y="188">fev</text><text x="248" y="188">...</text><text x="342" y="188">dez</text></g><g font-size="16" text-anchor="middle" fill="#facc15" font-weight="700"><text x="58" y="210">100</text><text x="152" y="210">100</text><text x="248" y="210">100</text><text x="342" y="210">100</text></g><g font-size="15" text-anchor="middle" fill="#a9b7c6"><text x="58" y="228">fat. 0</text><text x="152" y="228">fat. 0</text><text x="248" y="228">fat. 0</text><text x="342" y="228">fat. 0</text></g><text x="200" y="268" font-size="15" text-anchor="middle" fill="#e6edf3">doze usos cobertos, efetivo 100 em cada um</text></svg>
```

## A briga entre os dois números é mais velha do que a computação
Os contadores chamam os dois relógios de **regime de caixa** e **regime de competência**. No primeiro, registra-se quando o dinheiro anda. No segundo, quando o fato acontece. A própria especificação faz a ligação: o faturado serve a contas de caixa, e o efetivo, a contas por competência [@focusfaturado; @focusefetivo].

Por que inventar um segundo relógio, se o dinheiro é um fato e o rateio no tempo é uma escolha? Ilia Dichev, contador da Universidade Emory, dá a resposta curta em um ensaio de 2025. O fluxo de caixa é o alicerce, e é uma medida ruim de desempenho em períodos curtos: o dinheiro gasto hoje em equipamento traz benefício por anos, e o mês da compra parece péssimo sem ser. O regime de competência desloca o reconhecimento para o período do uso. Ele acrescenta um aviso que serve a esta aula. Adiar um pagamento já feito envolve pouca estimativa. Decidir *quanto* dele pertence a cada mês pode envolver muita [@dichev2025, p. 1-5].

No compromisso da Maré a divisão se defende bem: doze meses, doze partes. Em um compromisso por hora que cobre máquinas de tamanhos diferentes, quem escolhe que uso foi coberto é o fornecedor, com uma regra dele. **O efetivo é um número calculado.** O faturado também passa por contas, e termina em um documento que alguém paga.

No setor público brasileiro, a norma de custos manda apurar o custo do período por competência, no momento do consumo, mesmo que o desembolso ocorra em outra data [@nbctsp34fo]. O orçamento usa outra regra. Uma dissertação da Universidade de Brasília descreve o critério da lei de 1964 como um regime de caixa modificado, em que a despesa pertence ao ano em que foi empenhada, isto é, prometida [@monteiro2012, p. 20]. O mesmo servidor vive com três datas para um gasto: a da promessa, a do pagamento e a do uso. A reunião de Nara e Téo, com duas, é a versão leve.

A mesma dissertação conta como o Reino Unido resolveu a convivência quando passou a orçar por competência, em 2001. O pedido de cada ministério trazia o orçamento por competência, um **ajuste para caixa** e a necessidade de dinheiro que resultava [@monteiro2012, p. 44]. É a terceira opção da decisão desta aula, com outra letra: o efetivo na primeira linha, e uma ponte para o faturado.

Nem todo mundo quer o segundo relógio. Na mesma pesquisa, a maioria dos servidores brasileiros ouvidos preferiu manter o critério atual do orçamento [@monteiro2012, p. 6]. A resistência tem razões. O caixa é difícil de discutir, e a competência abre espaço para estimativas. A seu favor, o segundo relógio mostra o que o primeiro esconde. No orçamento suíço, ele faz o custo de um imóvel aparecer todo ano para o órgão que o ocupa. Entre 2007 e 2008, a depreciação do órgão de imóveis da defesa caiu 95 milhões de francos, principalmente porque ele passou a manter menos bens [@monteiro2012, p. 47]. O caixa, parado, não teria nada a dizer sobre um prédio já pago. Troque o prédio por um compromisso de três anos e a comparação serve para a nuvem.

## Por que um padrão, se cada um podia traduzir em casa
Antes do FOCUS, cada empresa escrevia o próprio tradutor. A especificação descreve essa situação na introdução: esquemas proprietários, termos inconsistentes e um esforço de normalização repetido por cada equipe [@focusvisao].

Conte os tradutores. Com $N$ fornecedores e $M$ ferramentas que leem faturas, sem padrão são até $N \times M$ traduções. Com um formato no meio, são $N + M$. Quatro fornecedores e cinco ferramentas dão 20 contra 9.

A economia dos padrões avisa que a conta, sozinha, não faz o padrão existir. Farrell e Simcoe descrevem quatro caminhos para a compatibilidade: a guerra, em que o mercado escolhe; a negociação, em um comitê; o líder, que os outros seguem; e os **conversores**, que ligam sistemas sem acordo [@farrell2011, p. 2]. Cada um cobra de um jeito.

| Caminho | Vantagem | Preço | No mundo das faturas |
|---|---|---|---|
| guerra | rápida | perdedores com investimento perdido | não houve: cada nuvem manteve o seu |
| comitê | acordo mais frequente e exame técnico | demora, e versões incompletas | é o que o FOCUS faz |
| líder | decisão única | favorece quem lidera | um fornecedor dominante imporia o formato dele |
| conversor | ninguém precisa concordar antes | manutenção eterna e perda de detalhe | o que cada empresa fazia, e muitas ainda fazem |

A última coluna é leitura desta aula. Os autores observam que comitês às vezes fogem do impasse com padrões parciais, que deixam opções para cada fornecedor [@farrell2011, p. 11]. As 44 colunas condicionais têm essa cara. Notam ainda que, em interfaces muito usadas, um padrão dedicado pode superar os conversores, que falham por razões técnicas [@farrell2011, p. 16].

Há ainda a pergunta de por que demorou. Joseph Farrell e Garth Saloner estudaram em 1985 quando um setor fica preso ao formato velho mesmo querendo o novo. Com informação completa e preferências iguais, a inércia excessiva não aparece. Com informação incompleta, pode aparecer: cada um espera para ver se os outros vão [@farrell1985]. Um projeto público, com reuniões abertas e versões datadas, ataca essa espera. Ele não obriga ninguém. Ele torna visível quem já foi.

## Uma história curta, contada pelas versões
O trabalho começou como um grupo sobre cobrança aberta dentro da FinOps Foundation. Em janeiro de 2023 decidiu-se levá-lo para um projeto próprio, na Linux Foundation [@focusvisao]. As datas abaixo são as do registro de mudanças e da página de versões [@focusmudancas].

| Versão | Quando | O que trouxe de mais visível |
|---|---|---|
| 0.5 | junho de 2023 | faturado, efetivo e tipo de cobrança |
| 1.0 | junho de 2024 | primeira versão estável, com custo contratado |
| 1.2 | maio de 2025 | número da fatura e moedas de preço |
| 1.3 | dezembro de 2025 | custo dividido entre recursos e contratos |
| 1.4 | junho de 2026 | linhas da fatura, meses abertos e fechados |
| 1.5 | dezembro de 2026 | lista de preços em prévia, modelos de IA, quem pediu o uso |

Repare em duas coisas. O padrão cresce por necessidade: cada versão responde a uma pergunta que a anterior não respondia. E ele **muda de sentido**, além de crescer. A 1.4 retirou as colunas `ProviderName` e `PublisherName`. A 1.5 reescreveu a definição do custo de tabela, e o próprio registro avisa que consultas de economia podem dar resultado diferente para alguns fornecedores [@focusmudancas]. Um relatório de 2027 comparado a um de 2025 precisa dizer a versão de cada um.

## Vizinhos com quem o FOCUS se confunde
**Contabilidade oficial.** O efetivo se parece com a despesa do mês, e não a substitui. Se o gasto vira ativo ou despesa é regra contábil, em [aula:capex]. Quem fecha o balanço é a contabilidade da empresa.

**Alocação.** O FOCUS leva a etiqueta; quem dá sentido a ela é a sua regra. Está em [aula:alocar].

**Previsão.** O formato descreve o passado. Projetar é [aula:preverc].

**Taxonomia de custos de TI.** Métodos como o TBM classificam gastos por finalidade, com pessoas e prédios incluídos. O FOCUS descreve linhas de cobrança. Um pode alimentar o outro.

**Contrato de dados.** A especificação diz o que todos entregam. O contrato entre a sua equipe e quem consome o seu painel ainda precisa existir.

# imagine
## Onde o adaptador ajuda
A tomada acerta em um ponto que passa despercebido: o adaptador muda o encaixe e não muda a energia. O FOCUS também não muda preço, desconto nem consumo. A conta é a mesma, em um encaixe que serve a todos.

Ela acerta também no motivo. Ninguém compra um adaptador para uma viagem a um país só. Uma empresa com um fornecedor e um relatório pronto ganha pouco no primeiro dia.

## Onde ele engana
**Tomada tem uma forma só de encaixar.** Um dado encaixa e pode estar errado. A coluna tem o nome certo, o tipo certo, e o valor de outro mês.

**A voltagem fica escondida.** Quem já ligou um aparelho de 110 em 220 sabe que o encaixe perfeito é o começo do acidente. Aqui a voltagem é o *sentido* da coluna: somar faturado achando que é consumo encaixa muito bem.

**O adaptador não envelhece.** A especificação ganhou duas versões em 2026. O seu fornecedor pode estar em uma, a sua ferramenta em outra e o seu relatório em uma terceira.

**Ninguém reclama com a tomada.** Um padrão tem gente por trás, com interesses. Você pode pedir uma coluna, relatar um erro e cobrar do fornecedor. Essa parte a imagem não mostra.

# preveja
## Por que tanta gente responde só 50, ou só 150
A resposta depende da profissão. Quem paga contas lê a folha pela coluna do faturado. Quem opera sistemas lê pela do efetivo. Cada pessoa vê uma pergunta, e a outra lhe parece distração. O caso não tem erro de conta, e mesmo assim costuma produzir uma discussão sobre quem errou.

Há um teste rápido para saber em que relógio você está. Pergunte: "se a compra anual tivesse sido em dezembro passado, o número de janeiro mudaria?". O faturado cairia de 1.250 para 50. O efetivo ficaria em 150.

## Quatro previsões que falham com dados no padrão
**"Zero quer dizer grátis."** O faturado do uso coberto é zero porque já foi pago em outra linha. A especificação distingue ainda o zero do vazio: proíbe pôr 0 no lugar de um valor ausente [@focusnulo]. Um zero é uma afirmação. Um vazio é uma pergunta.

**"Se está no padrão, está certo."** Existe um experimento natural sobre isso, na contabilidade. Em 2009, o regulador do mercado de capitais dos Estados Unidos passou a exigir demonstrações financeiras em um formato legível por máquina, o XBRL. Debreceny e colegas examinaram a primeira leva, das 400 maiores empresas. **Um quarto dos arquivos tinha erro de soma**: totais que não batiam com as partes a que o próprio arquivo os ligava. A causa principal foi o tratamento errado de débitos e créditos supostos na definição [@debreceny2010]. As empresas tinham auditores, prazo e lei. O formato foi cumprido e o sentido, não.

**"A versão mais nova é a que eu recebo."** Em 28 de dezembro de 2026, a versão vigente era a 1.5. A AWS documentava uma exportação na 1.2 [@awslacunas]. A Microsoft, uma prévia da 1.2 [@msresumo]. O Google marcava a sua como prévia, sem termos de produto final [@googlefocus]. A 1.2 é de maio de 2025. Escreva o seu relatório para a versão que chega, e não para a que foi anunciada.

**"Com o mesmo nome, dá para comparar preços."** `ListCost` tem a mesma definição nos dois fornecedores, e uma hora de máquina de um não é igual à hora de máquina do outro. O padrão torna os números *legíveis* juntos. Torná-los comparáveis pede uma unidade de trabalho comum, tema de [aula:unitario].

# rodar
## O ano inteiro da Maré, com um mês ruim no meio
A reunião parou em fevereiro. Vamos até dezembro, com um acidente: em agosto a editora usou só parte do que tinha contratado. O compromisso cobria 100 por mês, e naquele mês o uso valeu 70. Os outros 30 foram pagos e não serviram a ninguém. Na especificação, essa parte aparece em uma linha de uso própria, marcada como `Unused` [@focusefetivo].

O programa usa os nomes de coluna do FOCUS sobre dados inventados. Ele simplifica: tem 7 das 69 colunas, e um número de mês no lugar das datas. Olhe para a última coluna do resultado.

```sql rodar
CREATE TABLE CostAndUsage (
  Mes INT, ServiceProviderName TEXT, ChargeCategory TEXT,
  CommitmentDiscountStatus TEXT, BilledCost INT,
  EffectiveCost INT, ListCost INT);
INSERT INTO CostAndUsage VALUES
  (1, 'Nuvem A', 'Purchase', NULL, 1200, 0, 1200);
INSERT INTO CostAndUsage
SELECT m, 'Nuvem A', 'Usage', 'Used', 0,
       CASE WHEN m = 8 THEN 70 ELSE 100 END,
       CASE WHEN m = 8 THEN 98 ELSE 140 END
FROM range(1, 13) t(m);
INSERT INTO CostAndUsage VALUES
  (8, 'Nuvem A', 'Usage', 'Unused', 0, 30, 30);
INSERT INTO CostAndUsage
SELECT m, 'Nuvem B', 'Usage', NULL, 50, 50, 50
FROM range(1, 13) t(m);

WITH mes AS (
  SELECT Mes, sum(BilledCost) AS faturado,
         sum(EffectiveCost) AS efetivo
  FROM CostAndUsage GROUP BY Mes)
SELECT Mes, faturado, efetivo,
       sum(faturado - efetivo) OVER (ORDER BY Mes) AS ja_pago
FROM mes WHERE true
QUALIFY Mes IN (1, 2, 8, 11, 12) ORDER BY Mes;
```

A coluna `ja_pago` acumula a diferença entre os dois relógios. Em janeiro ela vale 1.100: é o que a Maré pagou e ainda não consumiu. Desce 100 por mês e chega a zero em dezembro. Aquele número que parecia um erro entre Nara e Téo tem nome. É um **saldo**: serviço pago adiantado, à espera de uso.

Repare também em agosto. O efetivo continuou em 150, porque o desperdício entrou na conta do mês. Quem olha só o total não vê que 30 foram embora. Quem separa pela coluna de situação vê.

## A diferença entre os relógios nunca é um mistério
::: teorema A ponte é o saldo pré-pago
Uma compra de valor $P$ é cobrada inteira no início e cobre usos nos períodos $1, \dots, n$, com parcelas reconhecidas $r_t \ge 0$ e $\sum r_t = P$, contada a sobra. As outras linhas têm faturado igual ao efetivo. Seja $D_t$ a soma, do início até $t$, de faturado menos efetivo. Então $D_t = P - (r_1 + \dots + r_t)$. Esse valor não cresce com $t$, nunca é negativo e chega a zero em $n$.
:::

::: demonstracao
As linhas sem cobertura contribuem com zero para a diferença. A compra contribui com $P$ no primeiro período, porque tem faturado $P$ e efetivo zero. Cada uso coberto contribui com $-r_t$, porque tem faturado zero e efetivo $r_t$. Somando até $t$, sobra $P - \sum_{s \le t} r_s$. Como as parcelas não são negativas, o valor não cresce. Como somam $P$, ele é sempre maior ou igual a zero e termina em zero.
:::

O teorema dá uma prova que qualquer pessoa pode fazer todo mês. Pegue a diferença acumulada e compare com o que falta consumir dos compromissos. Se não bater, falta uma linha ou há uma repetida. A especificação exige a igualdade das somas ao fim do período da compra, desde que os dois lados estejam no mesmo conjunto de dados [@focusefetivo].

As hipóteses dizem quando esperar outra coisa. Se o fornecedor cobra o compromisso *depois* do uso, o consumo vem antes do pagamento e $D_t$ fica negativo: a empresa deve. Se a compra veio antes do primeiro mês do arquivo, o saldo parte do meio e os totais nunca se encontram ali. Nenhum dos dois casos é defeito.

```svg alt="Duas linhas acumuladas de janeiro a dezembro. A azul, faturado, começa em 1.250 e sobe devagar até 1.800. A amarela, efetivo, começa em 150 e sobe até os mesmos 1.800. A distância entre elas encolhe" legenda="A distância entre as linhas, em qualquer mês, é o serviço já pago e ainda não usado. Ela começa em 1.100 e fecha em dezembro. Números inventados da editora."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><g stroke="#2b3a4a" stroke-width="1.5"><path d="M60 40H380M60 130H380M60 220H380"/></g><g font-size="15" text-anchor="end" fill="#a9b7c6"><text x="52" y="225">0</text><text x="52" y="135">900</text><text x="52" y="45">1.800</text></g><path d="M72 95L363 40L363 40L72 205z" fill="#24324a"/><path d="M72 95L363 40" stroke="#6aaeff" stroke-width="4" fill="none"/><path d="M72 205L363 40" stroke="#facc15" stroke-width="4" fill="none" stroke-dasharray="9 5"/><path d="M98 95V185" stroke="#e6edf3" stroke-width="2"/><path d="M92 101l6-12 6 12zM92 180l6 12 6-12z" fill="#e6edf3"/><text x="110" y="122" font-size="15" fill="#e6edf3" font-weight="700">pago e</text><text x="110" y="142" font-size="15" fill="#e6edf3" font-weight="700">não usado</text><text x="160" y="66" font-size="15" text-anchor="end" fill="#6aaeff" font-weight="700">faturado</text><text x="262" y="150" font-size="15" fill="#facc15" font-weight="700">efetivo</text><text x="72" y="243" font-size="15" text-anchor="middle" fill="#a9b7c6">jan</text><text x="363" y="243" font-size="15" text-anchor="middle" fill="#a9b7c6">dez</text><text x="216" y="270" font-size="15" text-anchor="middle" fill="#a9b7c6">somas acumuladas no ano</text></svg>
```

## A mesma economia dá 58%, 29% ou 27%
Olívia pergunta quanto o compromisso economizou no ano. O desafio da lição calculou isso para dois meses de uso completo. Agora há a compra, o uso e a sobra. Três pessoas fazem a conta, cada uma com uma escolha de linhas. A computação tinha preço de tabela de 140 por mês, e 98 em agosto.

```sql rodar
CREATE TABLE linhas (tipo TEXT, situacao TEXT, efetivo INT, lista INT);
INSERT INTO linhas VALUES
  ('Purchase', NULL, 0, 1200), ('Usage', 'Used', 1170, 1638),
  ('Usage', 'Unused', 30, 30);

SELECT 'todas as linhas' AS conta, sum(lista) AS tabela,
       sum(efetivo) AS efetivo,
       round(100 - 100.0 * sum(efetivo) / sum(lista), 1) AS economia
FROM linhas
UNION ALL
SELECT 'esquece a sobra', sum(lista), sum(efetivo),
       round(100 - 100.0 * sum(efetivo) / sum(lista), 1)
FROM linhas WHERE situacao = 'Used'
UNION ALL
SELECT 'tabela do usado, todo o efetivo',
       sum(lista) FILTER (situacao = 'Used'), sum(efetivo),
       round(100 - 100.0 * sum(efetivo)
             / sum(lista) FILTER (situacao = 'Used'), 1)
FROM linhas
ORDER BY economia DESC;
```

**58,2%** é um engano. Somar todas as linhas conta a tabela duas vezes: a da compra e a do uso que ela pagou. A especificação avisa disso na página da coluna: para comparar com o efetivo, deixe de fora as cobranças que cobrem; para comparar com o faturado, deixe de fora as cobertas [@focuslista].

**28,6%** é um engano mais fino. As linhas são as do uso, e a sobra ficou de fora. O desconto parece melhor porque a parte desperdiçada saiu da conta.

**26,7%** responde à pergunta. A tabela do que foi *de fato usado*, 1.638, contra tudo o que o compromisso custou, 1.200. É o cálculo que a especificação traz como exemplo para economia de compromissos [@focuscomparar]. Há um detalhe que pega até quem é cuidadoso. No exemplo oficial que lemos, a linha da sobra também traz um valor de tabela, igual ao compromisso perdido. Somá-la à tabela inflaria a base com algo que ninguém teria comprado.

A distância entre 58 e 27 é o tamanho do erro que um painel bonito pode carregar com todas as colunas certas. **O padrão resolve o nome da coluna. A escolha das linhas continua sendo sua.**

## Três perguntas antes de somar qualquer coluna
Os três resultados saíram da mesma tabela, com a mesma função de soma. A área de bancos de dados estuda há décadas quando uma soma faz sentido. Kit, Hachicha e Darmont dão dois exemplos de livraria: o livro que pertence a duas categorias e entra duas vezes no total, e a venda a cliente anônimo, que some do total por região. Os dois levam a decisões erradas [@kit2013, p. 1-2]. As três perguntas abaixo são a versão desta aula para faturas, com uma a mais.

| Pergunta | Se a resposta for não | Na fatura |
|---|---|---|
| cada valor entra uma vez só? | conta-se em dobro | tabela da compra e tabela do uso que ela pagou |
| todas as partes estão aqui? | falta um pedaço | o uso do Serviço C em outro arquivo |
| este número pode ser somado? | o total não quer dizer nada | preço por hora, percentual, saldo de fim de mês |

A terceira engana quem confia no tipo da coluna. Preço unitário e custo são decimais, e a ferramenta soma os dois com a mesma disposição. A soma de doze preços por hora não é nada. A média simples deles também engana, porque uma hora pesada e uma leve contam igual. Para o preço médio, divida o custo total pela quantidade total.

E o saldo `ja_pago` se soma entre compromissos em um mesmo mês, e nunca entre meses: 1.100 em janeiro e 1.000 em fevereiro são o mesmo dinheiro, visto duas vezes.

## Dois arquivos certos que só fazem sentido juntos
A Maré passa a assinar um serviço de revisão de textos, o Serviço C, comprado pela loja da Nuvem A. Quem cobra é a Nuvem A. Quem sabe o uso é o Serviço C. Cada um manda o seu arquivo.

```sql rodar
CREATE TABLE f (origem TEXT, mes INT, tipo TEXT, faturado INT,
                efetivo INT);
INSERT INTO f VALUES
  ('Nuvem A', 1, 'Purchase', 300, 0), ('Servico C', 1, 'Usage', 0, 80),
  ('Servico C', 2, 'Usage', 0, 100), ('Servico C', 3, 'Usage', 0, 120);

SELECT coalesce(origem, 'os dois juntos') AS arquivo,
       sum(faturado) AS faturado, sum(efetivo) AS efetivo
FROM f GROUP BY ROLLUP (origem)
ORDER BY origem NULLS LAST;
```

Separados, os dois parecem quebrados. O primeiro diz que algo foi pago e nada foi consumido. O segundo, que algo foi consumido sem pagamento. Juntos, dão 300 e 300.

Isso é proposital. Duas regras evitam a contagem dupla quando arquivos se juntam. O faturado é zero para quem não emite a fatura [@focusfaturado]. O efetivo é zero para quem não originou o dado de uso [@focusefetivo]. A especificação chama a atenção para o caso das lojas e diz que somas desencontradas em um arquivo só, ali, são esperadas [@focuscomparar].

O erro prático é a equipe carregar o arquivo da nuvem, esquecer o do serviço e concluir que ele "não custa nada" no efetivo. Para cada compra que cobre, pergunte: **onde está o arquivo do outro lado?**

# linhas
## Linha 1: quem é quem em uma compra
"Compra do compromisso anual: faturado 1.200." Falta uma pergunta que a folha não faz: comprado *de quem*? A especificação separa quatro papéis [@focuspapeis]:

| Papel | Pergunta | Comprar direto da Nuvem A | Serviço C pela loja da Nuvem A |
|---|---|---|---|
| fornecedor do serviço | quem presta? | Nuvem A | Serviço C |
| emissor da fatura | quem cobra? | Nuvem A | Nuvem A |
| hospedeiro | onde roda? | Nuvem A | Nuvem A |
| gerador do dado | quem escreveu a linha? | Nuvem A | a compra, Nuvem A; o uso, Serviço C |

Em uma compra direta, os quatro são a mesma empresa e a distinção parece exagero. Com uma revenda ou uma loja, ela responde a perguntas de gente diferente. Contas a pagar precisa do emissor. Quem negocia precisa do fornecedor. Quem avalia concentração de risco precisa do hospedeiro: três serviços comprados de três empresas podem cair juntos se moram na mesma nuvem.

As versões antigas usavam duas colunas para isso, `ProviderName` e `PublisherName`, retiradas na 1.4 [@focusmudancas]. Se o seu fornecedor entrega a 1.2, você ainda as recebe. A tradução de uma para a outra não é automática, porque a informação nova é maior do que a antiga.

## Linha 2: o que a parcela de 100 supõe
"Uso de computação: faturado 0, efetivo 100." De onde saiu 100? De 1.200 dividido por 12. Três suposições se escondem nessa divisão.

**Meses iguais.** Fevereiro tem 28 dias. Em um compromisso por hora, ele reconhece menos: $1.200 \times 28/365 = 92{,}05$, contra 101,92 em janeiro. Um painel diário mostra uma linha plana, e um mensal mostra um degrau que ninguém provocou.

**Um uso só.** Se o compromisso cobre dois sistemas e não chega para os dois, alguém escolhe qual recebe o preço baixo. A regra é do fornecedor. Um time pode ver o próprio efetivo subir porque *outro* time ligou uma máquina que pegou a cobertura.

**Compra nova.** Se o compromisso começou em outubro do ano anterior, a linha da compra está em outro arquivo.

A segunda suposição merece números. Dois times da Maré usam a mesma máquina, 100 unidades cada um no mês. O preço comum é 1,40. O compromisso cobre 100 unidades a 1,00. São 240 no total, sempre. O que muda é a divisão:

| Regra de cobertura | Site | Acervo |
|---|---|---|
| o site ligou primeiro | 100 | 140 |
| o acervo ligou primeiro | 140 | 100 |
| metade para cada um | 120 | 120 |

As três são defensáveis, as três fecham, e o arquivo traz uma delas pronta. Um time que recebe 140 procura um desperdício que não existe.

Para quem cobra áreas pelo efetivo, o custo de um time passa a depender do vizinho. Quem reparte esse ganho é assunto de [aula:compromisso] e de [aula:showback].

## Linha 3: quando as duas colunas concordam
"Uso de arquivos: faturado 50, efetivo 50." É a linha de controle. Sem cobertura, a especificação *exige* que os dois sejam iguais no uso, no imposto e no crédito [@focusefetivo]. Isso vira um teste de uma linha: procure uso sem compromisso em que faturado e efetivo diferem. Cada achado é um defeito do arquivo ou uma cobertura que ninguém registrou.

As regras desse tipo têm uma qualidade rara: podem ser conferidas por quem recebe, sem acesso ao sistema de quem mandou. O projeto mantém um modelo de requisitos feito para isso, com cada regra do texto transformada em uma verificação que um programa executa [@focusrequisitos]. Aqui está a ideia em miniatura, sobre seis linhas inventadas com três defeitos.

```sql rodar
CREATE TABLE f (id INT, fornecedor TEXT, tipo TEXT, coberta BOOL,
  cobre BOOL, faturado DECIMAL(9,2), efetivo DECIMAL(9,2),
  etiqueta TEXT);
INSERT INTO f VALUES
  (1, 'Nuvem A', 'Purchase', false, true, 1200, 100, NULL),
  (2, 'Nuvem A', 'Usage', true, false, 0, 100, 'site'),
  (3, 'Nuvem B', 'Usage', false, false, 50, 45, 'acervo'),
  (4, NULL, 'Usage', false, false, 7, 7, 'site'),
  (5, 'Nuvem B', 'Tax', false, false, 9, 9, NULL),
  (6, 'Nuvem B', 'Usage', false, false, 20, 20, 'acervo');

SELECT 'fornecedor vazio' AS regra, id FROM f WHERE fornecedor IS NULL
UNION ALL
SELECT 'uso coberto com cobranca', id FROM f
  WHERE coberta AND faturado <> 0
UNION ALL
SELECT 'compra que cobre com efetivo', id FROM f
  WHERE cobre AND efetivo <> 0
UNION ALL
SELECT 'uso comum com valores diferentes', id FROM f
  WHERE tipo = 'Usage' AND NOT coberta AND faturado <> efetivo
UNION ALL
SELECT 'imposto com valores diferentes', id FROM f
  WHERE tipo = 'Tax' AND faturado <> efetivo
ORDER BY id;
```

Três linhas falham, cada uma por um motivo. A linha 6 passou em tudo. Suponha que a etiqueta dela esteja errada: os 20 eram do site, e não do acervo. Nenhuma regra acusou, e nenhuma poderia.

## Como ler um requisito sem pular a parte que importa
Requisitos parecem burocracia até alguém precisar de um. Leia um deles devagar, em palavras desta aula: a soma do efetivo de todas as cobranças ligadas, as que cobrem e as cobertas, **deve** igualar a soma do faturado das mesmas cobranças, dentro do período das que cobrem, quando os dois lados estão presentes no conjunto [@focusefetivo].

| Pedaço | O que decide | Se você pular |
|---|---|---|
| "deve" | é obrigação do fornecedor, e não gentileza | aceita um arquivo que não fecha |
| "das cobranças ligadas" | a conta é por compra, e não pelo mês inteiro | compara totais que incluem outras coisas |
| "dentro do período das que cobrem" | só fecha no fim do contrato | reclama em março de uma diferença correta |
| "quando os dois lados estão presentes" | a loja e o ano anterior são exceções previstas | acusa defeito onde falta um arquivo |

A frase seguinte do texto usa a palavra "pode": a soma de um mês *pode* diferir. Um "pode" não é enfeite. Ele tira o seu direito de reclamar.

Ao escrever para o fornecedor, cite o requisito, a coluna e um exemplo de linha. "O efetivo está errado" recebe uma resposta padrão. "Na compra de número tal, o efetivo é 100, e a especificação pede zero quando a compra cobre outros usos" recebe um conserto.

## Quanto uma soma certa consegue provar
O fecho do mês costuma ser uma frase: "bateu com a nota". É uma boa notícia menor do que parece.

::: teorema O que a conferência pelo total deixa passar
Um arquivo tem $n$ linhas de valor livre. Confere-se se $k$ somas, de grupos que não se sobrepõem e cobrem todas as linhas, batem com valores conhecidos. Os erros que passam despercebidos formam um espaço de dimensão $n - k$.
:::

::: demonstracao
Escreva o erro de cada linha como $e_1, \dots, e_n$. A conferência aceita quando a soma dos erros em cada grupo é zero. São $k$ equações lineares. Como os grupos não se sobrepõem e nenhum é vazio, elas são independentes. O conjunto de soluções tem dimensão $n - k$.
:::

Com 10.000 linhas e uma nota só, sobram 9.999 modos independentes de errar sem ser visto. O mais comum é trocar valor entre dois sistemas. Conferir pelas linhas da nota ajuda na proporção de $k$: com 40 linhas, são 40 grupos. Por isso a 1.4 trouxe a tabela de linhas da fatura, que se liga ao uso pelo emissor, pelo número da fatura e, se houver, pelo número da linha [@focusfatura].

A lição é de humildade. **O total prova que nada entrou nem saiu. Não prova que está no lugar certo.** O lugar se prova perguntando a quem usa.

## Bateu, com quantos centavos de folga?
Dados de uso têm seis casas decimais, e a nota tem duas. A soma nunca bate no último centavo. A especificação fixou uma tolerância: o maior valor entre 100 centavos e $0{,}5\sqrt{n}$ centavos, com $n$ linhas [@focustolerancia]. O texto diz que ela vem da probabilidade. Vamos conferir de que probabilidade.

Suponha que cada linha tenha sido arredondada ao centavo antes de somar, e que os erros sejam independentes e espalhados por igual entre menos meio e mais meio centavo. O desvio de cada um é $1/\sqrt{12} = 0{,}289$ centavo. O da soma é $0{,}289\sqrt{n}$. A tolerância, quando manda a segunda parte, vale

$$ \frac{0{,}5\sqrt{n}}{\sqrt{n/12}} = \sqrt{3} = 1{,}73 \text{ desvios} $$

Em uma curva em forma de sino, 8,3% dos casos passam disso.

| Linhas | Tolerância, em centavos | Desvios | Fatura certa que reprova |
|---|---|---|---|
| 100 | 100 | 34,6 | nenhuma |
| 10.000 | 100 | 3,5 | 0,05% |
| 40.000 | 100 | 1,7 | 8,3% |
| 1.000.000 | 500 | 1,7 | 8,3% |

Duas leituras, que são desta aula. Nessa hipótese, acima de 40 mil linhas, uma fatura *correta* em cada doze sai da tolerância por puro arredondamento. E abaixo disso o piso de 100 centavos é largo: uma cobrança de 0,90 que sumiu passa. Se o fornecedor guarda seis casas e arredonda só o total, a diferença honesta nunca chega a um centavo, e qualquer valor maior merece uma pergunta. A tolerância é um acordo útil. **Descubra como o seu fornecedor arredonda antes de tratá-la como prova.**

## Traduzir perde detalhe, mesmo quando a soma fecha
Se o fornecedor só entrega o formato dele, alguém traduz. Pense na tradução como uma função que leva linhas nativas a linhas no padrão. Ela pode preservar todas as somas e ainda assim não ter volta. Isso acontece quando duas linhas nativas diferentes viram linhas iguais: olhando para o resultado, ninguém diz qual era qual.

Um exemplo inventado. O arquivo nativo do terceiro fornecedor separa "leitura" e "leitura fora do horário", com preços diferentes. A tradução leva as duas a "leitura". O total está certo. Seis meses depois alguém pergunta quanto custaria mudar um processo para a noite, e a resposta foi apagada na conversão.

A especificação pede ao gerador que evite isso de dois modos: levar os valores nativos em colunas próprias, sem arredondar nem cortar, e incluir uma chave que ligue cada linha à de origem [@focuscompleto]. Copie a ideia na sua tradução. **Guarde o arquivo nativo e a chave dele em cada linha.** O custo é armazenamento. O benefício é poder refazer a tradução quando ela estiver errada, e em algum mês estará.

## A nota em dólar, paga em reais
Muitas empresas brasileiras recebem a fatura em uma moeda e pagam em outra. O padrão separa até três moedas: a do **preço**, em que o item é tabelado; a da **cobrança**, em que a fatura é calculada; e a do **pagamento**, que aparece na tabela de linhas da fatura desde a 1.4 [@focusfatura]. Faturado e efetivo vêm na moeda de cobrança [@focusfaturado].

Veja o que acontece com um mês inventado. Em janeiro, 1.000 dólares a 5,00 dão 5.000 reais. Em fevereiro o uso caiu, e são 980 dólares a 5,30: 5.194 reais. A engenharia reduziu 2% e a tesouraria pagou 3,9% a mais. As duas pessoas estão certas outra vez, e a coluna que as separa agora é o câmbio.

Para repartir a diferença de 194, congele uma coisa de cada vez. O uso, ao câmbio antigo, deu $-20 \times 5{,}00 = -100$. O câmbio, sobre o uso novo, deu $980 \times 0{,}30 = 294$. Somam 194. Congelar na outra ordem muda um pouco cada parcela; escolha uma ordem e mantenha. O método sem resto, com logaritmos, está em [aula:finops].

A regra para o painel: **acompanhe o uso na moeda de cobrança e o orçamento na moeda de pagamento**. Um gráfico em reais, sozinho, elogia ou acusa a engenharia pelo mercado de câmbio. O tratamento contábil e fiscal da remessa é conversa para a contabilidade da empresa.

## Linhas 4 e 5: fevereiro pode mudar em maio
As linhas de fevereiro parecem encerradas. Em maio, o fornecedor descobre que esqueceu 20 de uso. Onde eles entram? Quando o mês de cobrança já fechou, a correção vai para um mês aberto, com a coluna `ChargeClass` igual a `Correction`, e o **período do uso** continua sendo fevereiro [@focuscorrecao; @focusclasse].

| Relatório agrupado por | Fevereiro | Maio |
|---|---|---|
| mês da cobrança | não muda | ganha 20 |
| mês do uso | passa de 150 para 170 | não muda |

É o par "como era" e "como é" da aula sobre donos, em [aula:alocar]. Escolha um agrupamento, escreva no relatório e avise quando um número antigo mudar.

Há um perigo de encanamento. A especificação reconhece três estilos de entrega: **substituir** o arquivo inteiro, **acrescentar** só a diferença, ou **estornar e lançar de novo** [@focuscorrecao]. Se o fornecedor substitui e a sua rotina acrescenta, um mês de 500 corrigido para 520 vira 1.020. Se ele acrescenta e a sua rotina substitui, o mês vira 20. Os dois erros vêm de um arquivo perfeito. Antes da primeira carga, peça por escrito o estilo de cada tabela. O fornecedor é obrigado a documentar.

## Releia as últimas semanas, e mostre o que mudou
Fevereiro pode mudar em maio, e a semana passada muda com mais frequência ainda. A documentação da AWS diz que o relatório de custo é atualizado ao menos uma vez por dia até o fechamento, que serviços diferentes entregam o uso em horas diferentes e que, mesmo depois de fechado, o mês pode ser atualizado com estornos, créditos ou taxas de suporte [@awsrelatorio]. É a regra de um fornecedor, lida em 30/12/2026.

Quem carrega cada dia uma vez só guarda para sempre a primeira versão dele. A prática da autora é outra: cada execução **relê algumas semanas**, troca os valores e anota o que mudou. O tamanho da janela sai do seu histórico. Se nas últimas correções a mais antiga tinha 40 dias, reler 14 não resolve. O que chegar com mais idade do que a janela entra por uma recarga pedida, que é assunto de [aula:backfill].

Reler sem avisar cria outro problema. Nara fechou a apresentação de março com 1.400 e, na sexta, o painel mostra 1.370. "Alguém mexeu no meu número." Ninguém mexeu: chegou um crédito. A linha que evita a briga fica no alto do painel: "desde a última leitura, março mudou −30, por crédito da Nuvem A". Para Nara, que precisa de um valor que não se mova, guarda-se a versão do dia do fechamento, com a data. São dois números para março, os dois com nome.

## A mesma palavra lida duas vezes: o caso dos modelos de linguagem
Serviços de IA cobram por pedaço de texto processado, o token. Quando um trecho se repete, muitos cobram menos pela parte já guardada. O total de um pedido inventado: 1.000 mil tokens de entrada, dos quais 400 mil vieram do que estava guardado.

Havia dois modos de escrever isso em linhas. No primeiro, uma linha traz os 1.000 e outra, os 400, e quem quer os tokens novos subtrai: 600. No segundo, uma traz 600 e a outra 400, e quem quer o total soma. A 1.5 fixou o segundo: a quantidade consumida não pode incluir tokens que já estão contados em outra linha. O registro de mudanças avisa que consultas que subtraem passariam a subtrair duas vezes [@focusmudancas].

Aplique a consulta velha ao dado novo: $600 - 400 = 200$. O número é plausível, menor do que o do mês passado, e errado. É o tipo de mudança que só o teste lado a lado pega.

## O que a menor linha não sabe
Cada linha resume muitos usos em um período. A folha de uma hora de computação não diz qual livro estava sendo processado. Um artigo de novembro de 2026, sem revisão por pares, dá forma a essa intuição. O dado de cobrança junta muitas chamadas em uma linha, usando só o que o fornecedor enxerga. A ligação entre chamada e pedido do cliente se perde nesse passo, e não pode ser recuperada da fatura [@acharya2026f, p. 3].

A versão 1.5 aproximou o alvo. Ela traz colunas para dizer *quem* pediu o uso, pessoa ou programa [@focusmudancas]. O autor observa que saber o agente ainda não é saber a transação, porque um agente atende milhares [@acharya2026f, p. 3-4].

Quando alguém pedir "o custo por pedido, direto da fatura", a resposta é uma arquitetura, e não uma consulta. São precisos dois registros: o da cobrança e o do uso medido dentro do sistema, unidos por uma chave que você cria.

# quebre
## Uma nota de 94% que não diz se a sua fatura fecha
Fornecedores publicam o quanto seguem o padrão. É uma prática boa e rara, e merece leitura atenta. A Microsoft divulgou, com data de fevereiro de 2026, uma nota de 94% para a sua exportação na prévia da 1.2. O documento avisa que não existe medida oficial de conformidade e explica a conta: requisitos atendidos valem um, os atendidos em parte valem meio [@msrelatorio].

Refaça a conta com a tabela publicada:

| Tipo de requisito | Atende | Em parte | Não atende |
|---|---|---|---|
| `MUST`, obrigatório | 325 | 16 | 8 |
| `SHOULD`, recomendado | 28 | 5 | 1 |
| `RECOMMENDED`, sugerido | 3 | 0 | 4 |
| `MAY`, permitido | 24 | 0 | 0 |

São 414 requisitos aplicáveis. A nota é $(380 + 0{,}5 \times 21)/414 = 94{,}3\%$. Só com os obrigatórios, e exigindo atendimento completo, dá $325/349 = 93{,}1\%$. As contas alternativas são desta aula. Os números ficam próximos, e o problema não está aí.

O problema é que **todo requisito pesa igual**. Usar letra maiúscula no nome da coluna vale um ponto. O número da fatura vale um ponto. No resumo de lacunas da mesma exportação, o número da fatura aparece como não disponível para um tipo de contrato, e a coluna "o que fazer" traz a palavra "nenhum" [@msresumo]. Para quem precisa ligar uso e nota, essa ausência derruba o objetivo. Para quem quer ver gasto por serviço, não faz diferença. O mesmo documento registra custo de tabela igual a zero em certos usos de reserva, e isso inutiliza a conta de economia da parte anterior.

A AWS publica a sua lista na forma de colunas que podem vir vazias quando não deveriam. Uma das linhas é de outro tipo. A quantidade consumida traz a quantidade **cobrada**, que inclui mínimos: uma consulta que leu 1 MB e tem mínimo de 10 aparece como 10 [@awslacunas]. A coluna está preenchida, no tipo certo, e responde a outra pergunta. Quem calcular desperdício por ela não o achará.

O que fazer: **traga a lista de lacunas para a sua lista de perguntas**. Escreva as cinco decisões que o relatório sustenta. Ao lado, as colunas de que cada uma depende. Risque as que o fornecedor não entrega. A nota que importa é a fração de decisões de pé.

## Dois arquivos em dia com o padrão, e que não combinam
A pesquisa sobre padrões conhece esse desencontro há tempo. Tineke Egyedi, da Universidade Técnica de Delft, estudou em 2007 por que produtos que seguem o mesmo padrão deixam de funcionar juntos. A partir de análise institucional, três casos e um debate entre especialistas, concluiu que muitas causas nascem na própria elaboração do padrão, e que separar "escrever" de "implementar" faz pouco sentido quando o que se quer é que as coisas conversem [@egyedi2007].

Dá para apontar a origem de cada desencontro no FOCUS. A classificação é desta aula.

| Origem | Exemplo | Quem conserta |
|---|---|---|
| opção permitida | um fornecedor trata cada nível de preço como um item, outro usa o mesmo código | a especificação; a 1.5 passou a exigir um código por nível |
| versão diferente | `PublisherName` em um arquivo, ausente no outro | a sua tradução, com data |
| coluna extra | cada um cria `x_` alguma coisa para o mesmo conceito | comitê, se muitos pedirem |
| lacuna declarada | custo de tabela zero em reservas | o fornecedor |
| categoria de fronteira | um banco com busca é "banco de dados" ou "inteligência artificial"? | acordo seu, por escrito |

A segunda linha tem um nome na economia: um padrão que muda cria, em miniatura, o problema que resolvia. A terceira tem dados em outro campo.

## A troca de versão que mexeu no passado
A equipe da Maré recebe um aviso: a Nuvem A passará da 1.2 para uma versão mais nova. Parece uma troca de encanamento. Três tipos de mudança chegam juntos, e cada um pede um cuidado.

**Coluna que some.** Uma consulta quebra, e quebra alto: aparece erro, e alguém conserta. É o tipo menos perigoso.

**Valor que se divide.** A 1.5 separou "Bare Metal" de "Virtual Machines" na subcategoria de computação [@focusmudancas]. A consulta por máquinas virtuais continua funcionando e devolve menos. O gráfico cai, e alguém comemora.

**Definição que muda.** A nova redação do custo de tabela e do custo contratado separa preço negociado de programa de compromisso [@focusmudancas]. Nenhum nome mudou, nenhum erro aparece, e a economia calculada pode ser outra.

O segundo e o terceiro tipos são silenciosos. A defesa é rodar as duas versões **lado a lado por dois meses** e comparar os totais por fornecedor, por serviço e por categoria. Toda diferença ganha uma explicação escrita ou bloqueia a troca. Guarde os arquivos antigos: sem eles, ninguém refaz a comparação. E ponha uma linha vertical no gráfico, no mês da mudança, com o número da versão. Quem abrir o painel daqui a um ano não estava na reunião.

## Quando cada um inventa a sua coluna
O FOCUS aceita colunas próprias, desde que comecem com `x_` [@focusvisao]. Vai além: *obriga* o fornecedor a incluir as colunas nativas que o padrão não cobre, salvo exclusões justificadas em público [@focuscompleto]. O argumento é bom. Sem elas, a equipe precisaria do arquivo antigo e o novo viraria trabalho dobrado.

O risco se vê no XBRL, que também deixa a empresa criar um rótulo quando não acha o seu na lista. Uma revisão de literatura relata o que Debreceny e colegas encontraram em arquivos de 2009 e 2010: **40% das extensões eram desnecessárias**, porque já havia um elemento equivalente na lista oficial [@ravula2021, p. 6]. Rótulos novos para conceitos velhos quebram a comparação sem que ninguém minta.

Conte as suas colunas `x_` por trimestre. Uma coluna própria usada em um relatório da direção é candidata a pedido formal ao fornecedor ou ao projeto. Uma que ninguém consulta pode sair.

E as ferramentas que prometem mapear tudo sozinhas? O campo é estudado há décadas com o nome de casamento de esquemas. Bernstein, Madhavan e Rahm, dez anos depois do artigo que organizou o assunto, escreveram que mesmo os melhores algoritmos cometem muitos erros, em especial quando não há uma pessoa revisando [@bernstein2011, p. 697]. A frase é de 2011, e modelos de linguagem mudaram as ferramentas. O modo de se proteger continua: trate o mapeamento sugerido como rascunho e exija que ele passe nas regras.

## Quem não tinha padrão pagou no escuro
Há um retrato do mundo sem formato comum, feito por quem audita. Em 2023, o órgão de auditoria do Congresso americano perguntou ao Departamento de Defesa quanto ele gastava para tirar dados da nuvem. O departamento usava vários fornecedores e tinha ferramentas ligadas a cada contrato. Os funcionários explicaram que comparar as taxas era difícil porque **cada fornecedor as rotulava de um jeito**. O Exército chegava a um valor que chamou de melhor palpite [@gao2023focus, p. 14-15].

O gasto medido onde havia medida era pequeno, perto de 1% das taxas de nuvem. O caso não prova prejuízo. Prova que uma pergunta de uma linha, feita por quem pode exigir resposta, ficou sem ela em uma das maiores organizações do mundo. O relatório é anterior à versão 1.0 do FOCUS, e não avalia se o padrão resolveria: um intermediário que entrega o valor já somado, como o que atendia a Força Aérea, continuaria escondendo o detalhe.

## Dado melhor muda alguma decisão?
Aqui o entusiasmo precisa de freio. Há evidência dos dois lados, toda de campos vizinhos.

::: debate Um formato obrigatório muda o mundo
No Peru, a nota eletrônica foi exigida em ondas, o que permite comparar. Bellon e colegas estimaram que as vendas, compras e valor adicionado declarados subiram mais de 5% no primeiro ano, com efeito concentrado em empresas pequenas e setores com mais descumprimento [@bellon2019]. No Brasil, uma dissertação da FURG com dados dos estados de 2008 a 2016 associou a nota fiscal eletrônica a um aumento médio de 9,05% na arrecadação de ICMS [@conceicao2019].
:::

::: debate Erros no formato mudam pouco
Travis Foshag, em tese de doutorado de 2025 na Universidade do Tennessee, procurou o prejuízo dos erros de XBRL no mercado de capitais. Não achou aumento de assimetria de informação nem piora na formação de preços nos arquivos com erro. A explicação que ele sustenta: os erros marcados pelas regras têm ligação fraca com perda de precisão naquilo que interessa ao investidor [@foshag2025].
:::

Os dois resultados convivem. Nas notas fiscais, o ganho vem de um terceiro com poder, o fisco, que cruza os dados e cobra. Na tese, os erros contados por regra não eram os erros que importavam. Para FinOps, a tradução é uma hipótese: o formato rende quando alguém com autoridade **usa o cruzamento**, e uma lista de defeitos de formato mede mal o risco. No caso peruano, os próprios autores registram que o ganho de arrecadação foi contido por falhas na devolução do imposto. Dado bom não conserta o resto do processo.

## Por que o fornecedor adotaria
Um fornecedor que facilita a comparação ajuda o cliente a sair. Por que faria isso? Van de Kaa revisou 22 estudos empíricos sobre adoção de padrões por empresas. Entre os que mediram padrões de compatibilidade com estatística, a **pressão coercitiva**, de cliente forte, parceiro ou regra, apareceu como determinante significativo em cinco. O efeito de rede, favorito da teoria econômica, em um [@vandekaa2023, p. 5]. São poucos estudos, de setores variados, e contar resultados significativos é um modo grosseiro de resumir. A direção é clara o bastante para agir: **peça por escrito**. Ponha no contrato a versão, o prazo para acompanhar a próxima e a lista de lacunas.

O desequilíbrio de informação tem dois lados. Uma tese de doutorado da Universidade Federal de Campina Grande descreveu, em 2015, a posição de quem contrata nuvem: o fornecedor mede, calcula e emite a fatura, e o cliente que percebe uma falha não tem meio claro de comprová-la e contestar [@dantas2015, p. 4-5]. O formato comum melhora a leitura da conta. **A medição continua sendo de quem cobra.** Para os itens grandes, guarde uma medida sua, mesmo grosseira.

## Quem perde
**Quem compra de fornecedor pequeno.** Um serviço de nicho entrega um PDF por mês. A equipe que o usa parece desorganizada no painel, e o defeito é da fonte.

**Quem faz o encanamento.** A cada versão, alguém revê consultas, testa e avisa. Esse trabalho não aparece como entrega. Ponha-o no plano, com nome e horas.

**Quem aparece no dado sem saber.** A 1.5 pode dizer que pessoa ou credencial pediu cada uso. A própria especificação alerta que o conjunto pode levar dados pessoais, nas colunas de quem pediu e nas etiquetas, e que cumprir a lei cabe à organização que usa [@focuscostusage]. Comparar pessoas por gasto de IA é um uso novo de um dado colhido para conferir fatura. Restrinja a coluna antes de alguém ter a ideia. Os cuidados estão em [aula:dadospessoastime].

**Quem não está na mesa.** O texto prefere alinhar-se ao que a maioria dos grandes geradores já entrega [@focusvisao]. É sensato, porque acelera a adoção. Também significa que modos de cobrar menos comuns entram depois. O projeto recebe contribuições em público. A cadeira existe, e alguém precisa ter tempo de sentar nela.

## O que a evidência sustenta hoje
| Afirmação | O que existe | Confiança |
|---|---|---|
| um formato obrigatório sai com muitos erros no começo | 400 grandes empresas, primeira leva do XBRL | alta no caso, média por analogia |
| seguir o padrão não garante que os dados combinem | estudo de casos e lacunas publicadas por fornecedores | alta |
| rótulos variados impedem responder perguntas simples | uma auditoria de governo | média |
| exigir o padrão acelera a adoção | revisão com poucos estudos quantitativos | média |
| o FOCUS reduz o trabalho das equipes | afirmação do projeto e de fornecedores; não encontramos medição independente nesta busca | baixa |
| o FOCUS reduz o gasto | não encontramos estudo nesta busca | nenhuma |

# agora
## Doze perguntas antes de confiar em um arquivo novo
Uma pessoa responde em uma tarde, com o arquivo e a documentação do fornecedor ao lado. A coluna do meio foi preenchida para a Nuvem A da Maré, com dados inventados.

| Pergunta | Maré | Se a resposta for ruim |
|---|---|---|
| Que versão chega? | 1.2 | escreva no título do relatório |
| Onde está a lista de lacunas? | página pública, lida em 28/12 | peça; sem ela, teste tudo |
| Quantas linhas por mês? | 38 mil | acima de 40 mil, combine a tolerância |
| Como corrige: substitui, acrescenta ou estorna? | substitui | ajuste a carga antes da primeira |
| O mês fecha quando? | dia 5 | nada é final antes disso |
| O total do faturado bate com a nota? | diferença de 0,31 | pare até explicar |
| O imposto está no uso ou só na nota? | só na nota | compare sem imposto |
| A ponte bate com o saldo do compromisso? | 1.100 | falta ou sobra linha |
| Há compra que cobre sem uso coberto? | sim, Serviço C | peça o outro arquivo |
| Quanto há de `Unused`? | 30 em agosto | leve a quem assinou o compromisso |
| Que colunas `x_` usamos? | duas | registre o que querem dizer |
| Há dado de pessoa? | não | restrinja o acesso |

A sétima pergunta existe por uma aspereza do próprio texto. A coluna de faturado pede que a soma do uso bata com o valor a pagar [@focusfaturado]. A comparação com as linhas da nota deixa o imposto de fora da exigência [@focusfaturanota]. Na prática, fornecedores costumam pôr imposto na nota e não no uso. Descubra o caso do seu.

**Quando não usar.** Com um fornecedor, um relatório que funciona e nenhuma pergunta nova, converter é gasto. Se a dúvida é sobre um único serviço, o arquivo nativo tem mais detalhe. E se o contrato acaba em dois meses, gaste a energia na saída.

## O fechamento de janeiro, em seis passos
Bianca fecha o mês da Maré em uma folha. Os números continuam os da lição, com imposto e centavos inventados.

| Passo | O que ela faz | Resultado |
|---|---|---|
| 1 | confere se o mês de cobrança está fechado | sim, no dia 5 |
| 2 | soma o faturado do uso, sem imposto | 1.250,31 |
| 3 | soma as linhas da nota, sem imposto | 1.250,00 |
| 4 | compara a diferença com a tolerância | 0,31, abaixo de 1,00 |
| 5 | soma o imposto da nota e confere o valor a pagar | 125,00 e 1.375,00 |
| 6 | calcula o efetivo e escreve a ponte | 150; a diferença de 1.100 é o compromisso a usar |

Os passos 2 a 5 servem a Nara. O 6 serve a Téo e a Olívia. A ordem importa: o efetivo só é confiável depois que o faturado do mesmo arquivo bateu com alguma coisa de fora. Um efetivo bonito em cima de um arquivo incompleto é o erro mais difícil de achar, porque nenhuma nota o contradiz.

Se o passo 4 falhar, procure nesta ordem: linhas repetidas da última carga, uma correção de mês fechado, uma moeda misturada, um tipo de cobrança que a sua consulta esqueceu. Cada uma se testa com uma consulta. A ordem é sugestão desta aula, e não resultado de um estudo.

## Por que a conta subiu: quatro parcelas e uma lista ao lado
As colunas permitem mais do que somar. Elas deixam repartir a diferença entre dois meses em parcelas que fecham.

Um ano depois, a Maré cresceu. O custo efetivo passou de 1.500 em abril para 1.830 em maio. Os números são inventados.

| Item | Abril | Maio |
|---|---|---|
| Computação | 1.000 horas a 1,00 = 1.000 | 1.200 horas a 1,10 = 1.320 |
| Arquivos | 440 | 440 |
| Serviço antigo de busca | 60 | saiu |
| Serviço novo de busca | não havia | 70 |

A alta de 330 se divide assim: **preço**, $0{,}10 \times 1.000 = 100$; **quantidade**, $200 \times 1{,}10 = 220$; **item novo**, 70; **item que sumiu**, −60. A soma dá $100 + 220 + 70 - 60 = 330$. Nada sobrou. Há uma convenção escondida: as 200 horas a mais custaram também os 0,10 a mais, e esses 20 poderiam ir para o preço. Escolha um lado, escreva qual e não mude no mês seguinte.

A escolha das colunas decide a conta. `ServiceName` e a categoria da cobrança separam o que é item. O preço sai do custo dividido pela quantidade consumida, na mesma unidade. Se a nova versão dividiu uma categoria em duas, aparecerão um "item que sumiu" e um "item novo" que são a mesma coisa com outro nome.

### "Foi a busca do Téo"
A equipe de Téo publicou a busca nova no dia 8 de maio. A curva sobe na mesma semana. Nara abre a reunião com as duas coisas em um slide só, e a frase já vem pronta: "a busca nos custou 330".

Nara tem razão em procurar uma causa, porque precisa explicar o estouro na quinta. Téo tem razão em se defender: já desfez uma entrega boa, no ano passado, por uma coincidência assim. O que nenhum dos dois diz é que a renovação do contrato, que subiu o preço, foi assinada pela área de Nara.

Bianca mostra a tabela. A troca da busca custou 10, líquidos: 70 menos 60. Restam 220 de quantidade, e a decomposição não diz **por que** houve mais horas. Ela aponta onde perguntar. Do lado da tabela fica outra peça, com o título "na mesma semana":

- busca nova publicada, dia 8;
- novo preço da computação, desde o dia 1º;
- 9 mil capas antigas convertidas para um formato novo, dias 6 a 15.

A prática da autora separa as duas com firmeza: **a causa em dinheiro se calcula; a coincidência se lista**, e uma pessoa diz se ela explica. Bianca pergunta à produção. A conversão das capas usou perto de 190 das 200 horas. Ninguém tinha avisado, porque ninguém sabia que isso aparecia em uma conta.

| Caminho | Ganha | Perde |
|---|---|---|
| Desfazer a busca | Uma resposta para quinta | A conta de junho continua alta por outro motivo, e o time esconde a próxima entrega |
| Esperar o fim da investigação | Certeza maior | Nara chega à quinta sem nada |
| Levar as quatro parcelas, a lista e o que falta confirmar | Uma explicação que fecha, com a dúvida dita | Uma folha mais difícil de ler do que um culpado |

Foram com a terceira. Olívia pergunta quem aprovou a conversão. Bianca responde com a parte útil: "ela acabou no dia 15; junho deve voltar para perto de 1.600. Proponho que trabalhos grandes entrem na lista antes de começar". O que uma coincidência permite concluir, e o que não permite, está em [aula:causa].

::: exercicio Quatro parcelas e um suspeito
A conta de água de um clube foi de 800, com 400 m³ a 2,00, para 990, com 450 m³ a 2,20. Na mesma semana, trocaram a jardineira. Divida a diferença, diga quanto a troca poderia explicar no máximo e escreva a frase para a reunião.
:::
::: solucao
Preço: $0{,}20 \times 400 = 80$. Quantidade: $50 \times 2{,}20 = 110$. Soma: 190. A jardineira não muda a tarifa, e por isso não explica mais do que 110. A frase: "dos 190, 80 vieram da tarifa. Os outros 110 são 50 m³ a mais, e ainda não sabemos de onde. Na mesma semana, mudou a pessoa que cuida do jardim. O que mais houve naqueles dias? Enquanto perguntamos, vamos ler o medidor do jardim por sete dias".

**Correção, de 0 a 5.** As parcelas fecham em 190 (2). Limita o que a coincidência pode explicar (1). A frase não aponta culpado (1). Propõe uma medida curta (1).
:::

**Um degrau acima.** Quem é principal garante que a decomposição saia pronta do mesmo lugar todo mês, antes de alguém ter um suspeito. Uma diretora percebe que o preço assinado por finanças entrou na sala por último. Quem apresenta os números escolhe a ordem em que as causas aparecem, e ela pede que a própria área venha primeiro.

## Um núcleo de doze colunas para começar
Ninguém precisa das 69 para a primeira reunião. A escolha abaixo é desta aula, e responde às perguntas de Nara, Téo e Olívia.

| Coluna | Para quê |
|---|---|
| `BillingPeriodStart` | agrupar pela cobrança |
| `ChargePeriodStart` | agrupar pelo uso |
| `ServiceProviderName` | quem presta |
| `InvoiceIssuerName` | quem cobra |
| `InvoiceId` | ligar à nota, quando vier |
| `ServiceName` | o que é |
| `ChargeCategory` | separar uso, compra, imposto, crédito e ajuste |
| `CommitmentDiscountStatus` | achar a sobra |
| `BilledCost` | caixa |
| `EffectiveCost` | custo do período |
| `BillingCurrency` | nunca somar moedas diferentes |
| `Tags` | de quem é |

O custo de tabela entra no dia em que alguém perguntar por economia. Antes disso ele convida a contas erradas. Se a versão que chega for a 1.2, use as duas colunas antigas de fornecedor no lugar da terceira e anote a troca.

## Um pedido que um fornecedor consegue responder
"Olá. Usamos a exportação de vocês para conferir a fatura e dividir custo entre áreas. Precisamos de quatro respostas até o dia 20, porque a renovação se decide no dia 30.
Que versão do FOCUS a exportação segue, e em quanto tempo vocês acompanham uma versão nova?
Onde está publicada a lista de requisitos que não atendem?
O número da fatura vem em todas as linhas? Se não vem, em quais falta?
Quando um mês fechado é corrigido, vocês substituem o arquivo ou enviam a diferença?"

O texto funciona porque diz o uso, o prazo e a consequência. A arte do pedido está em [aula:pedido].

## A mesma linha em quatro bocas
O diálogo é inventado. A linha é a da compra: faturado 1.200, efetivo 0.

**Contas a pagar:** "Vence dia 30. Confere com a nota, e pago."
**Téo, engenharia:** "Zero. Não uso nada nesta linha."
**Contabilidade:** "É serviço pago adiantado. Vou reconhecer cem por mês."
**Bianca:** "As três leituras estão certas. Eu só preciso que o painel diga qual delas está mostrando."

## Exercícios, do básico à qualificação
::: exercicio 1. Que coluna, que linhas?
Diga a coluna e o recorte: (a) quanto separar para pagar em março; (b) quanto custou manter o site em março; (c) quanto do compromisso foi perdido no trimestre; (d) o desconto do contrato, sem contar compromissos.
:::
::: solucao
(a) Faturado, todas as linhas do mês de cobrança, com imposto, ou o total da nota. (b) Efetivo, linhas do período de uso de março com a etiqueta do site. (c) Efetivo das linhas de uso marcadas `Unused`. (d) Custo de tabela contra custo contratado, em linhas de uso. O contratado traz o preço negociado, antes de compromissos.
:::

::: exercicio 2. Escreva a ponte
Em março, uma escola pagou 2.400 à vista por doze meses. O resto do uso custa 80 por mês e é cobrado no próprio mês. (a) Faturado e efetivo de março. (b) A diferença acumulada no fim de julho. (c) A frase da ponte para a diretoria em março.
:::
::: solucao
(a) Faturado: $2.400 + 80 = 2.480$. Efetivo: $200 + 80 = 280$.
(b) Passaram cinco meses, de março a julho. Restam $2.400 - 5 \times 200 = 1.400$.
(c) "Março custou 280. A nota foi de 2.480 porque inclui 2.400 pagos por um ano; 2.200 ainda serão usados até fevereiro."
:::

::: exercicio 3. A economia que virou prejuízo
Um compromisso custa 1.000 por mês. O uso coberto teria custado 1.150 na tabela. O uso cai 20% e o compromisso fica igual. Qual era a economia e qual passou a ser?
:::
::: solucao
Antes: $(1.150 - 1.000)/1.150 = 13{,}0\%$. O uso coberto cai para 920 na tabela. Agora: $(920 - 1.000)/920 = -8{,}7\%$. A empresa paga mais do que pagaria sem compromisso.
Quem calcula com o efetivo do usado vê outra coisa. O usado recebe 80% do compromisso, 800, contra 920 de tabela: 13,0% de economia, como antes. O número parado é o sinal de que a sobra ficou de fora.
:::

::: exercicio 4. Reprovar ou não?
A nota tem 90.000 linhas de uso. A diferença entre o uso e a nota é de 1,70. O fornecedor confirma que arredonda linha a linha. (a) Qual é a tolerância? (b) Que chance há de uma diferença assim, ou maior, com tudo certo? (c) O que você faz?
:::
::: solucao
(a) $0{,}5\sqrt{90.000} = 150$ centavos, ou 1,50. A diferença de 1,70 fica acima dela.
(b) O desvio é $\sqrt{90.000/12} = 86{,}6$ centavos. A diferença é de $170/86{,}6 = 1{,}96$ desvio, e a chance é de 5%.
(c) Uma vez em vinte isso acontece sem defeito. Não segure o pagamento por 1,70. Anote e olhe os próximos meses: três diferenças seguidas para o mesmo lado indicam corte de casas em vez de arredondamento, e isso é um erro sistemático.
:::

::: exercicio 5. Quando o saldo fica negativo
Um compromisso de valor $P$ é cobrado em parcelas $b_1, \dots, b_n$ e reconhecido em $r_1, \dots, r_n$, com as duas somas iguais a $P$. Prove que a diferença acumulada $D_t$ nunca é negativa se, e somente se, em todo momento o total cobrado é pelo menos o total reconhecido. Dê um caso real em que isso falha e diga o que $D_t$ significa ali.
:::
::: solucao
As linhas da compra têm faturado $b_t$ e efetivo zero; as cobertas, faturado zero e efetivo $r_t$. Então $D_t = \sum_{s\le t} b_s - \sum_{s \le t} r_s$. Por definição, $D_t \ge 0$ para todo $t$ equivale a $\sum_{s\le t} b_s \ge \sum_{s\le t} r_s$ para todo $t$. Em $t = n$ as somas são iguais, e $D_n = 0$.
Falha na cobrança ao fim do mês. O uso acontece do dia 1º ao 30 e a parcela é cobrada no mês seguinte. Durante o mês, $D_t < 0$: a empresa consumiu e ainda não pagou. É uma dívida com o fornecedor, e não um erro.
:::

::: exercicio 6. Prova de qualificação: a cooperativa de saúde Araucária
Dados fictícios e em conflito de propósito. São quatro fornecedores. O maior, com 55% do gasto, entrega a versão 1.2, com nota de conformidade de 94% e sem número da fatura no seu tipo de contrato. O segundo, com 30%, entrega a 1.0. O terceiro, 10%, só tem arquivo próprio. O quarto, 5%, manda um PDF. A diretora financeira quer "um painel único até março". A contadora diz que o efetivo não pode ir ao balanço. A equipe tem uma pessoa e meia. Um consultor propõe converter tudo para a 1.5 em casa. A renovação com o segundo fornecedor é em abril. Escreva a recomendação em uma página.
:::
::: solucao
**O que os dados dizem.** Dois fornecedores cobrem 85% do gasto em formato parecido. A 1.0 é um subconjunto razoável para os dois. A nota de 94% não ajuda: falta a coluna que ligaria uso e nota no maior deles. Converter para a 1.5 cria colunas que nenhuma fonte preenche. A contadora e a diretora falam de coisas diferentes, e as duas têm razão.

**Resposta defensável A: um painel com dois níveis.** Os dois maiores em um núcleo comum de dez a doze colunas, na menor versão que os dois entregam. O terceiro traduzido por uma tabela pequena. O quarto digitado por mês, com total e data. No topo: "efetivo, para gestão; não é o resultado contábil". Entrega em março e cabe na equipe.

**Resposta defensável B: usar a renovação primeiro.** Dizer à diretora que março terá os 55% e que o resto depende de abril. Pôr no contrato do segundo fornecedor a versão, o prazo e as lacunas. A favor: o trabalho feito por ele não precisa ser mantido em casa. Contra: março fica incompleto e a promessa pode não vir.

**O que decide.** Que decisão será tomada em março com o painel. Se for cortar gasto, os dois maiores resolvem. Se for prestar contas do total, o quarto fornecedor precisa aparecer, ainda que em uma linha.

| Critério | Pontos |
|---|---|
| escolhe versão pela que chega, e não pela mais nova | 2 |
| trata a falta do número da fatura como problema de decisão, apesar dos 94% | 2 |
| separa custo de gestão e resultado contábil no próprio painel | 2 |
| usa a renovação de abril | 1 |
| dimensiona para uma pessoa e meia | 1 |
| não esconde os 5% | 1 |
| diz o que faria mudar de ideia | 1 |

Perde pontos quem promete painel único completo em março sem dizer o que ficará de fora.
:::

## Um projeto de pesquisa que cabe em um semestre
**Pergunta.** A nota de conformidade de uma exportação prevê o tempo que uma equipe leva para fechar o mês com ela?

**Método.** Reúna de 15 a 20 equipes que usam exportações diferentes. Rode as mesmas regras públicas sobre um mês de cada uma e calcule duas notas: a que pesa todas as regras por igual e a que pesa só as colunas usadas no fechamento.

**Dado.** Horas até a conferência fechar, registradas durante o mês, e número de correções manuais. Os arquivos ficam com cada equipe. Só as contagens saem de lá.

**Análise.** Compare a ordem das equipes pelas duas notas com a ordem pelo tempo. Com vinte casos, use correlação de postos e mostre o intervalo, que será largo.

**Ameaças à validade.** Equipe experiente fecha rápido com dado ruim. O tamanho da conta afeta tudo. Quem aceita participar costuma ser mais organizado.

**O que mudaria a conclusão.** Se a nota simples prever tão bem quanto a ponderada, a crítica desta aula à nota de 94% perde força.

**Ética.** Fatura revela negócio. Combine por escrito o que sai da empresa, e retire colunas de pessoas antes de rodar qualquer coisa.

# lembrar
## O debate: o padrão liberta quem compra ou organiza quem vende?
::: debate Liberta quem compra
Com a mesma forma para todos, trocar de fornecedor deixa de exigir a reescrita dos relatórios. A equipe pequena ganha o que só a grande podia pagar. Lacunas publicadas viram argumento de negociação.
:::

::: debate Organiza quem vende
O preço, o dado que fica preso e o conhecimento da equipe continuam onde estavam. Relatório era o menor custo de sair. Um formato comum ajuda também o fornecedor, que vende ferramentas em cima dele e escreve parte das regras.
:::

A posição desta aula: o FOCUS baixa o custo de **entender** e quase não toca no custo de **sair**. Os dois são úteis e não se substituem. O tamanho do segundo está em [aula:lockin].

## O que ainda não se sabe
::: aberto Quanto trabalho o formato comum poupa?
**Por que está aberto.** O projeto afirma o ganho como objetivo. Artigos recentes sobre agentes de IA para FinOps, ainda sem revisão por pares, seguem descrevendo formatos e taxonomias diferentes como o desafio de base [@vo2025, p. 1]. Não encontramos medição de antes e depois.
**Como investigar.** Registrar horas de fechamento em equipes que migram em datas diferentes.
**Ameaça.** Quem migra costuma reorganizar o processo junto.
**O que mudaria a conclusão.** Um ganho igual em equipes que só reorganizaram o processo daria o mérito à arrumação.
:::

::: aberto Como medir conformidade pelo uso?
**Por que está aberto.** A Microsoft registra que não há medida oficial [@msrelatorio], e a nota existente pesa tudo igual.
**Como investigar.** Ligar cada requisito às perguntas que dependem dele e calcular a fração de perguntas que sobrevive às lacunas.
**Ameaça.** A lista de perguntas de um pesquisador reflete as empresas que ele conhece.
**O que mudaria a conclusão.** Se as duas notas ordenarem os fornecedores do mesmo jeito, a simples é suficiente.
:::

::: aberto O padrão chega à transação?
**Por que está aberto.** O artigo sobre dois registros propõe publicar o dado de cada chamada no próprio formato FOCUS, com colunas `x_`, e testa a ideia em simulação [@acharya2026f, p. 1-2].
**Como investigar.** Aplicar a um processo real, com o total conferido contra a fatura.
**Ameaça.** O volume de linhas pode custar mais do que a informação vale.
**O que mudaria a conclusão.** Uma parte grande de gasto sem ligação com pedido nenhum mostraria que o alvo está errado.
:::

## Quatro ideias para levar
**Coluna certa, linhas certas.** O padrão cuida da primeira. A segunda é sua, e nela uma economia de 27% vira 58%.

**A diferença tem nome.** Entre faturado e efetivo mora o serviço já pago e ainda não usado. Confira-o todo mês.

**Bater o total prova pouco.** Prova que nada sumiu. O lugar certo se pergunta a quem usa.

**Leia as lacunas antes da nota.** Uma coluna ausente pode derrubar a sua decisão dentro de um arquivo de 94%.
