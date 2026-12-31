# ideia
## O grão é uma promessa sobre o mundo, e não uma lista de colunas
A parte curta pediu uma frase: "uma linha é...". Falta dizer o que a frase promete, porque ela promete mais do que parece.

Pense nas coisas que a tabela quer descrever: os pagamentos recebidos pela clínica, todos eles. Do outro lado estão as linhas. O grão é a regra que liga cada linha a uma coisa.

::: definicao Grão de uma tabela
Seja $C$ o conjunto das coisas do mundo que a tabela descreve e $T$ o conjunto das linhas. A tabela tem **grão** $C$ quando existe uma regra $g$, de linhas para coisas, com duas propriedades:
- **sem repetir:** duas linhas diferentes nunca apontam para a mesma coisa;
- **sem faltar:** toda coisa de $C$ tem a sua linha.
O **identificador** do grão é um conjunto de colunas que diz qual é a coisa, e do qual nenhuma coluna pode sair sem que ele deixe de identificar.
:::

O Kimball Group, que popularizou o termo, chama a declaração do grão de passo central do desenho e a trata como um contrato [@kimballgrain]. Em outra página, escreve a correspondência nos dois sentidos: no nível mais fino, uma linha é um evento medido, e um evento medido é uma linha [@kimballfato]. É a definição acima, dita por quem desenha.

As duas propriedades falham de modos diferentes. Quando a primeira quebra, o total cresce. Quando a segunda quebra, ele encolhe. A primeira dá para testar olhando a tabela. A segunda não: a linha que falta não deixa marca. Só uma contagem vinda de fora, do caixa ou do sistema de origem, pode denunciá-la.

Repare também no que a definição **não** diz. Ela não fala em chave primária, em coluna `id` nem em tipo de dado. Uma tabela pode ter um `id` perfeito e nenhum grão declarado.

## "Uma linha por id" identifica tudo e não diz nada
É a declaração de grão mais comum em documentação, e a mais vazia. Todo `id` gerado pelo banco é único. A frase é verdadeira por construção e não ajuda a somar nada.

Karayannidis, em um trabalho de 2026 ainda sem revisão por pares, dá nome a essa diferença. Para ele, uma tabela pode ter vários grãos corretos, equivalentes para identificar linhas. Um deles é o **grão natural**: o que, ao identificar, também diz de quem a linha fala e em que instante. O outro identifica e fica calado. Os dois estão certos, e um diz mais [@karayannidis2026, p. 11].

| Declaração | Identifica? | Serve para decidir uma soma? |
|---|---|---|
| uma linha por `id` | sim | não |
| uma linha por contrato e parcela | é o que se pensava; a parte curta mostrou que não | sim, se fosse verdade |
| uma linha por pagamento recebido, com o número do comprovante | sim | sim |

Um teste rápido para a sua frase: leia-a em voz alta para alguém que atende na recepção, sem mostrar a tabela. Se a pessoa souber dizer que acontecimento cria uma linha nova, a frase presta. Se ela perguntar "o que é id?", falta trabalho.

## Quatro tradições procuram o grão em lugares diferentes
A ideia tem mais de um autor, e eles não concordam sobre o ponto de partida.

| Quem | De onde sai o grão | O que chamam de erro |
|---|---|---|
| Kimball Group | do processo de negócio; declara-se antes de escolher dimensões e medidas | misturar grãos na mesma tabela |
| Moody e Kortink, 2000 | do modelo de entidades da empresa, lido de cima para baixo | começar pela pergunta de quem usa |
| Wickham, 2014 | da unidade observada no estudo | guardar tipos diferentes de unidade juntos |
| Karayannidis, 2026 | do significado declarado do tipo, com regras para calcular o resto | não ter uma teoria que verifique a declaração |

Os quatro passos do Kimball Group são processo, grão, dimensões e medidas, nessa ordem [@kimballpassos]. Moody e Kortink criticam o ponto de partida. As perguntas das pessoas mudam e são pouco previsíveis, dizem eles, e desenhar a partir delas leva a agregar cedo demais e a perder informação [@moody2000, p. 5-4]. O caminho deles é classificar as entidades que já existem. As que registram um acontecimento em um instante, com algo que se possa somar, viram tabelas de fatos [@moody2000, p. 5-5].

A briga é menor do que parece, porque os dois lados mandam guardar o detalhe. O Kimball Group recomenda começar pelo grão **atômico**, o mais fino que o processo captura, por ele resistir a perguntas que ninguém previu [@kimballgrain]. O que muda é a quem se pergunta primeiro: a quem usa, ou a quem registra. A parte curta mostrou por que convém ouvir os dois. A documentação dizia parcela, e o balcão registrava pagamento.

Wickham vem da estatística. Em dados arrumados, cada variável é uma coluna, cada observação é uma linha e cada tipo de unidade observada é uma tabela; ele nota que é a terceira forma normal contada em outra língua [@wickham2014, p. 4]. Entre os cinco defeitos mais comuns de um conjunto bagunçado, lista o que aparece em "Quebre de propósito": vários tipos de unidade na mesma tabela [@wickham2014, p. 5]. A aula [aula:normal] cuida da forma normal.

Karayannidis reclama que, em três décadas de uso, o grão continuou sendo prosa, sem definição e sem regra de cálculo [@karayannidis2026, p. 1]. As regras que ele propõe para as junções são assunto de [aula:joindup]. Aqui interessa uma frase dele que parece contradizer o próprio programa: o grão é uma declaração feita por quem conhece o assunto, e não algo que se leia das colunas [@karayannidis2026, p. 3]. A máquina confere a conta. Quem diz o que uma linha é continua sendo gente.

## A combinação das dimensões pode não ser o grão
Muita gente aprende um atalho: o grão é a combinação das chaves das dimensões. Moody e Kortink o escrevem como regra, a chave da tabela de fatos é a união das chaves dos componentes [@moody2000, p. 5-3 e 5-7]. O atalho falha em um caso banal.

::: experimento Dois cafés iguais no mesmo dia
Lia comprou dois cafés na terça, um de manhã e outro à tarde. A tabela guarda dia, cliente e produto. Diga quantas combinações diferentes existem e qual total sai depois de "tirar as repetidas".
```sql rodar
CREATE TABLE vendas AS SELECT * FROM (VALUES
  ('ter', 'Lia', 'café', 6), ('ter', 'Lia', 'café', 6),
  ('ter', 'Rui', 'bolo', 9)) AS t(dia, cliente, produto, valor);

SELECT count(*) AS linhas,
       count(DISTINCT (dia, cliente, produto)) AS combinacoes,
       sum(valor) AS vendido
FROM vendas;

SELECT sum(valor) AS sem_repetidas
FROM (SELECT DISTINCT * FROM vendas);
```
:::

As duas linhas de Lia são idênticas, e nenhuma está sobrando. A coisa do mundo é o cupom, e o número dele não veio. Quem "limpa" a tabela apaga um café que foi pago.

A saída é trazer o número do cupom para a tabela, mesmo sem outra informação sobre ele. O Kimball Group chama isso de **dimensão degenerada**: um identificador que fica no fato porque não há mais nada a descrever em uma tabela à parte [@kimballdegenerada]. O nome assusta e a ideia é modesta. É a coluna que permite cumprir a promessa.

## O que não é grão
- **Chave primária.** É uma restrição que o banco pode cobrar. O grão é o significado que ela deveria proteger. A chave está em [aula:rel].
- **Tamanho do detalhe.** "Fino" e "grosso" comparam dois grãos. Não dizem qual é o da tabela.
- **Partição.** Dividir arquivos por dia é uma escolha de armazenamento e não muda o que é uma linha. Veja [aula:particao].
- **Filtro.** "Só pagamentos no cartão" muda o conjunto $C$, e não a regra. Escreva o filtro junto da frase: "um pagamento recebido **no cartão**".

# imagine
## O álbum acerta na regra e esconde quem ficou de fora
A cena da festa acerta o principal. Nenhuma foto está errada, e a contagem falha porque ninguém combinou o que uma página representa.

Ela esconde três coisas.

**Quem não foi fotografado.** Com uma foto por pessoa, o álbum tem 80 fotos. Vieram 80 pessoas, ou 95 com 15 que fugiram da câmera? O álbum não sabe. É a segunda metade da definição, a do "sem faltar", e nenhuma regra de montagem a garante.

**O que é "a mesma pessoa".** Na festa, dá para reconhecer um rosto. Em uma tabela, "o mesmo cliente" depende de um cadastro que pode ter dois códigos para uma pessoa só. O grão apoia-se em uma identidade que alguém já decidiu.

**Que a família também muda.** O álbum foi feito em uma noite. Tabelas vivem anos. Um casal se separa, e a regra "uma foto por família" passa a dar outro número sem que ninguém mexa nela. "Linha a linha" volta a isso.

# preveja
## A soma sobrevive à troca de grão, e a média não
Na clínica, os quatro pagamentos somam 250. Some por parcela, por contrato ou por pagamento: dá 250 sempre. Agora preveja a média nos três grãos.

```sql rodar
CREATE TABLE recebimentos AS SELECT * FROM (VALUES
  (1, 'C1', 1, 100), (2, 'C1', 2, 60), (3, 'C1', 2, 40),
  (4, 'C2', 1, 50)) AS t(pagamento, contrato, parcela, valor);

SELECT 'pagamento' AS grao, count(*) AS n, sum(valor) AS total,
       round(avg(valor), 2) AS media FROM recebimentos
UNION ALL
SELECT 'parcela', count(*), sum(v), round(avg(v), 2)
FROM (SELECT sum(valor) AS v FROM recebimentos
      GROUP BY contrato, parcela)
UNION ALL
SELECT 'contrato', count(*), sum(v), round(avg(v), 2)
FROM (SELECT sum(valor) AS v FROM recebimentos GROUP BY contrato)
ORDER BY n DESC;
```

São 62,50, 83,33 e 125. Ninguém errou. O dinheiro é o mesmo, e o que mudou foi o número de coisas pelo qual ele é dividido. "O valor médio na clínica é 125" só é uma frase completa quando diz *por contrato*. Quando duas áreas trazem médias diferentes e totais iguais, a primeira hipótese é o grão, antes de qualquer erro de carga.

## Mudar só a borda dos grupos também muda a história
Há uma aposta mais traiçoeira. Uma loja começou uma campanha na segunda-feira, 2 de março de 2026. Na véspera, domingo, houve uma feira na rua, e a loja vendeu 60 em vez dos 10 de costume. Os dois gráficos abaixo têm uma linha por semana. Um começa a semana na segunda, outro no domingo.

```sql rodar
CREATE TABLE vendas AS
SELECT d::DATE AS dia,
       CASE WHEN d::DATE = DATE '2026-03-01' THEN 60
            ELSE 10 END AS valor
FROM generate_series(DATE '2026-02-22', DATE '2026-03-14',
                     INTERVAL 1 DAY) AS t(d);

SELECT (date_trunc('week', dia + 1) - INTERVAL 1 DAY)::DATE
         AS semana_do_domingo, sum(valor) AS total
FROM vendas GROUP BY ALL ORDER BY 1;

SELECT date_trunc('week', dia)::DATE AS semana_da_segunda,
       sum(valor) AS total, count(*) AS dias
FROM vendas GROUP BY ALL ORDER BY 1;
```

Com a semana de domingo, o recorde de 120 cai na semana da campanha. Com a de segunda, cai na semana anterior a ela. A campanha não fez nada em nenhum dos dois casos: quem vendeu foi a feira. O grão tem o mesmo nome, "semana", e o mesmo tamanho. Só a borda andou um dia.

A geografia estuda isso há décadas, com bairros no lugar de semanas. É o **problema da unidade de área modificável**: o resultado de uma análise depende de como o espaço foi repartido. Openshaw e Taylor o dividiram em dois. O efeito de **escala** vem de mudar o tamanho das unidades. O de **zoneamento** vem de mudar as bordas e manter a quantidade. A dissertação de Alisson Silva, na UnB, apresenta os dois e explica por que o primeiro engana: ao juntar unidades, os extremos somem, os grupos ficam parecidos e as correlações tendem a crescer [@silva2019, p. 11-13].

Duque, Laniado e Polo, da Universidade EAFIT, na Colômbia, criaram um teste para medir quanto uma variável sofre com a agregação, e contam que muitos estudos precisam agregar mesmo quando existe o dado fino [@duque2018, p. 1-2]. Silva testou um método que tenta recuperar relações do nível fino a partir do agregado. Ele reduziu o problema e não o eliminou [@silva2019, p. 9]. A lição para uma tabela é direta: guarde o dia, e deixe a semana para a consulta. E escreva, na definição de "semana", em que dia ela começa.

Quando o próprio sinal da comparação se inverte entre grãos, o nome é outro, e a aula [aula:groupby] o explica.

## Três frases que parecem grão
| Frase | Por que engana | Pergunta que a desmonta |
|---|---|---|
| "uma linha por cliente" | a tabela guarda versões, e o cliente que mudou de endereço tem duas | quantas linhas tem quem se mudou? |
| "uma linha por dia" | há uma por dia **e por loja** | dois lugares, no mesmo dia, dão quantas linhas? |
| "uma linha por pedido" | pedidos cancelados saem da tabela | onde está o pedido que não deu certo? |

A primeira é tratada em [aula:scd]. A segunda é a mais comum. A terceira não erra a contagem do que ficou, e mesmo assim engana quem quer saber a taxa de cancelamento.

# rodar
## Um grão alcança o outro quando cada pedaço tem um dono só
A pirâmide da parte curta sobe de pagamento para contrato. Nem todo par de grãos forma uma pirâmide. O que decide é uma pergunta: cada coisa fina pertence a **uma** coisa grossa?

::: definicao Mais fino que
O grão $A$ é **mais fino** que o grão $B$ quando cada coisa de $A$ pertence a exatamente uma coisa de $B$. Se nenhum dos dois é mais fino que o outro, eles são **incomparáveis**.
:::

::: teorema Quando um resumo se calcula a partir do outro
Imagine o registro mais detalhado possível, com um valor em cada unidade. A tabela de totais por $B$ pode ser calculada a partir da tabela de totais por $A$, sejam quais forem os valores, se e somente se $A$ é mais fino que $B$.
:::
::: demonstracao
**Se é mais fino, dá.** Cada coisa de $A$ tem um dono em $B$. Some os totais de $A$ que têm o mesmo dono. Cada unidade detalhada entrou em um só total de $A$ e, por ele, em um só de $B$.

**Se não é, não dá.** Então alguma coisa de $A$ contém duas unidades, $u$ e $v$, que caem em coisas diferentes de $B$. Monte dois mundos. No primeiro, $u$ vale 1 e todo o resto vale 0. No segundo, $v$ vale 1 e o resto vale 0. A tabela por $A$ é a mesma nos dois, porque $u$ e $v$ moram juntas. A tabela por $B$ é diferente. Nenhuma conta feita sobre a primeira tabela acerta os dois mundos.
:::

A prova é desta aula. A ideia de organizar resumos por essa ordem é de Harinarayan, Rajaraman e Ullman, que em 1996 usaram o desenho das dependências entre resumos para escolher quais deles vale a pena deixar prontos [@harinarayan1996].

O exemplo mais comum de grãos incomparáveis está em qualquer painel: semana e mês. A semana de 29 de junho de 2026 tem dois dias em junho e cinco em julho. De um total por semana, ninguém tira o total de julho.

```svg alt="Quatro grãos de tempo. O dia alcança a semana cortada, e ela alcança a semana e o mês. Semana e mês não se alcançam; o mês alcança o ano" legenda="Siga as linhas para cima e some. Entre semana e mês não há caminho em nenhum sentido: um não se calcula a partir do outro. O pedaço amarelo é o grão mais grosso que ainda serve aos dois."
<svg viewBox="0 0 400 298" font-family="system-ui"><rect width="400" height="298" fill="#0f1419"/><path d="M200 246V206" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M165 166L95 128" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M235 166L305 128" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M305 90V54" stroke="#a9b7c6" stroke-width="2" fill="none"/><path d="M150 108H250" stroke="#fb8b8b" stroke-width="2" fill="none" stroke-dasharray="5 5"/><rect x="140" y="246" width="120" height="36" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" opacity="1"/><text x="200" y="270" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">dia</text><rect x="100" y="168" width="200" height="36" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" opacity="1"/><text x="200" y="192" fill="#facc15" font-size="15" text-anchor="middle">semana cortada pelo mês</text><rect x="35" y="90" width="115" height="36" rx="6" fill="#17202c" stroke="#6aaeff" stroke-width="2" opacity="1"/><text x="92" y="114" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">semana</text><rect x="250" y="90" width="115" height="36" rx="6" fill="#17202c" stroke="#c084fc" stroke-width="2" opacity="1"/><text x="307" y="114" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">mês</text><rect x="250" y="18" width="115" height="36" rx="6" fill="#17202c" stroke="#f472b6" stroke-width="2" opacity="1"/><text x="307" y="42" fill="#f472b6" font-size="15" text-anchor="middle" font-weight="700">ano</text><path d="M192 101l16 14M208 101l-16 14" stroke="#fb8b8b" stroke-width="3"/><text x="60" y="232" fill="#34d399" font-size="15" text-anchor="middle">sobe: soma</text><text x="335" y="232" fill="#fb8b8b" font-size="15" text-anchor="middle">não desce</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="4s" repeatCount="indefinite" path="M200 246V206L305 128V54"/></circle></svg>
```

::: experimento Quantos pedaços tem um ano
O grão mais grosso que serve às duas perguntas é o par: o pedaço de semana que cai em um mês. Conte quantos existem em 2026.
```sql rodar
WITH dias AS (
  SELECT unnest(generate_series(DATE '2026-01-01',
    DATE '2026-12-31', INTERVAL 1 DAY))::DATE AS d)
SELECT count(*) AS dias,
       count(DISTINCT date_trunc('week', d)) AS semanas,
       count(DISTINCT month(d)) AS meses,
       count(DISTINCT (date_trunc('week', d), month(d)))
         AS pedacos
FROM dias;
```
:::

São 53 semanas, 12 meses e 63 pedaços. Os 10 a mais são as semanas cortadas por uma virada de mês. Houve onze viradas dentro do ano, e uma delas, a de junho, caiu em uma segunda-feira e não cortou nada.

O raciocínio vale para qualquer par de perguntas. Um grão serve a $B_1$ e a $B_2$ quando determina os dois, e portanto quando determina o par. O par é o mais grosso possível, e tudo o que for mais fino também serve. Se o painel pede semana e mês, guardar 63 linhas por loja é suficiente, e 365 também servem. A diferença é que os dias servem à próxima pergunta, e os pedaços só a essas duas.

Dyreson, Evans, Lin e Snodgrass levaram isso para dentro do SQL: propuseram operações que movem um instante de uma granularidade a outra, de dias para meses, por exemplo, e estenderam a linguagem para misturá-las [@dyreson2000]. Lemos o resumo.

## Quanto se perde ao subir, em números
A parte curta afirmou que de 200 em duas parcelas não se volta aos pagamentos. Dá para medir o tamanho da perda contando quantas histórias diferentes produzem o mesmo resumo.

::: teorema Histórias por trás de um total
Um total de $n$ reais inteiros, pago em $k$ vezes, com pelo menos 1 real em cada, pode ter sido pago de
$$ \binom{n-1}{k-1} $$
maneiras, contando a ordem.
:::
::: demonstracao
Ponha os $n$ reais em fila. Entre eles há $n - 1$ espaços. Escolher onde termina cada pagamento, menos o último, é escolher $k - 1$ espaços para um corte. Cada escolha dá uma história, e cada história vem de uma escolha só.
:::

```python rodar
from itertools import product
from math import comb


def historias(total, vezes):
    partes = range(1, total + 1)
    return sum(sum(p) == total for p in product(partes, repeat=vezes))


print("10 em 3, contando:", historias(10, 3), comb(9, 2))
for vezes in (2, 3, 6, 12):
    n = comb(199, vezes - 1)
    print(f"200 em {vezes:>2} vezes: {n:.2g}")
```

Com três pagamentos, o contrato de 200 tem 19.701 histórias possíveis. Com doze, passa de cem quatrilhões. O resumo não guarda uma versão borrada do detalhe: ele guarda um número compatível com todas elas.

Isso explica por que a escolha não é simétrica. Quem guarda o fino e precisa do grosso gasta processamento. Quem guarda o grosso e precisa do fino volta ao sistema de origem e torce para ele ainda ter os dados. Moody e Kortink usam o argumento para pôr transações individuais no armazém central [@moody2000, p. 5-11].

O resumo tem o seu lugar. O Kimball Group sugere tratá-lo como um índice: algo que acelera a consulta, escolhido pela máquina, e que a pessoa não precisa saber que existe [@kimballagregado]. Se alguém tem de decidir entre `vendas` e `vendas_mes`, a troca de grão voltou a ser um risco. Quanto o resumo economiza está em [aula:oltp].

# linhas
## Linhas 1 a 3: a contagem que empata pode estar mentindo
O teste da aula compara `count(*)` com `count(DISTINCT ...)`. Ele tem uma armadilha com ausências, e ela muda conforme o jeito de escrever.

```sql rodar
CREATE TABLE recebimentos AS SELECT * FROM (VALUES
  (1, 'C1', 1), (2, 'C1', 2), (3, 'C1', 2),
  (NULL, 'C2', 1), (NULL, 'C2', 1)
) AS t(pagamento, contrato, parcela);

SELECT count(*) AS linhas,
       count(DISTINCT pagamento) AS pagamentos,
       count(DISTINCT (pagamento, contrato)) AS com_contrato,
       count(*) FILTER (WHERE pagamento IS NULL) AS sem_numero
FROM recebimentos;
```

Com uma coluna, `count(DISTINCT pagamento)` ignora as ausências e dá 3. Com o par entre parênteses, a ausência entra como mais um valor, e o DuckDB conta o par `(NULL, 'C2')` uma vez: 4. A mesma tabela parece ter 3 ou 4 coisas, e tem 5 linhas. A aula [aula:null] explica a origem disso. Para o grão, a regra é curta: **coluna que identifica não pode faltar**, e isso se testa à parte.

Uma conferência diária honesta tem quatro perguntas:

| Pergunta | O que ela pega | Onde está a resposta |
|---|---|---|
| Alguma linha repete o identificador? | dinheiro contado duas vezes | na tabela |
| Falta o identificador em alguma linha? | linha que escapa do primeiro teste | na tabela |
| O identificador está inchado? | coluna a mais, que esconde a repetição | na tabela, tirando uma coluna por vez |
| Falta alguma coisa do mundo? | carga incompleta | fora dela: caixa, origem, contagem do dia |

A terceira merece um exemplo. Alguém testa o grão com contrato, parcela **e horário da carga**. Como a carga carimba um horário diferente em cada linha, o teste passa sempre, até com a mesma parcela gravada duas vezes. Coluna criada pela própria carga nunca entra no identificador.

## Os dados podem desmentir um grão, e nunca escolher um
Se a parte curta descobriu o grão comparando contagens, por que não deixar a máquina testar todas as combinações e devolver a certa? Porque sobram combinações que são únicas por acaso.

::: experimento O acaso também identifica
A tabela tem cinco colunas e nenhum número de nota. Um conjunto é listado quando não há duas linhas iguais nele e nenhuma coluna pode ser retirada. Veja o que acontece com a lista conforme chegam linhas.
```python rodar
from itertools import combinations
from random import Random

COLUNAS = ["loja", "mes", "vendedora", "produto", "forma"]
FAIXAS = [40, 12, 6, 30, 4]


def identificadores(linhas):
    achados = []
    for k in range(1, len(COLUNAS) + 1):
        for grupo in combinations(range(len(COLUNAS)), k):
            if any(set(a) <= set(grupo) for a in achados):
                continue
            vistos = {tuple(x[i] for i in grupo) for x in linhas}
            if len(vistos) == len(linhas):
                achados.append(grupo)
    return ["+".join(COLUNAS[i] for i in g) for g in achados]


def sortear(quantas, sorteio=Random(4)):
    return [[sorteio.randrange(f) for f in FAIXAS] for _ in range(quantas)]


tabela = sortear(800)
for n in (5, 20, 80, 800):
    print(f"{n:>3} linhas:", identificadores(tabela[:n]))
```
:::

Nenhuma dessas combinações quer dizer nada. As colunas foram sorteadas. Com 5 linhas, até `loja` passa sozinha. Com 20, há sete candidatas a grão. Com 800, sobrou só o conjunto das cinco colunas, que é o mesmo que dizer "a linha inteira", e mais algumas vendas derrubariam também esse.

::: teorema Chance de uma combinação ser única por acaso
Se uma combinação de colunas pode ter $D$ valores igualmente prováveis e as $n$ linhas são independentes, a chance de não haver repetição é
$$ \prod_{i=1}^{n-1}\left(1 - \frac{i}{D}\right) \approx e^{-n(n-1)/(2D)} $$
:::
::: demonstracao
Ponha as linhas uma a uma. A de número $i + 1$ precisa evitar os $i$ valores já usados, e a chance disso é $1 - i/D$. Multiplique. A aproximação troca $1 - x$ por $e^{-x}$ e soma $1 + 2 + \cdots + (n-1) = n(n-1)/2$. Ela é boa quando $n$ é bem menor que $D$.
:::

Uma combinação de mil valores passa no teste com 8 linhas em 97% dos casos, e com 100 linhas em menos de 1%. É por isso que o grão descoberto na tabela de exemplo não vale para a de verdade.

Em tabelas largas, o problema fica enorme. Heise e colegas escreveram um algoritmo para achar todas as combinações únicas mínimas e lembram que a tarefa é NP-difícil: não se conhece método rápido para todos os casos [@heise2013, p. 301]. Em uma base pública de proteínas, com 20 colunas, acharam 92 identificadores mínimos. Com 70 colunas em um dos experimentos, foram 125.144 [@heise2013, p. 309-310]. Um deles pode ser o grão. A busca não diz qual.

O papel do dado é o de um contraexemplo. Uma repetição derruba "uma linha por parcela" para sempre. Mil dias sem repetição não provam "uma linha por parcela". Provam que ainda não aconteceu.

## A promessa fica por conta de quem carrega
No banco do balcão, a chave primária é cobrada: a segunda linha igual é recusada. Em muitos armazéns analíticos, ela é só uma anotação. A documentação do Snowflake diz que, nas tabelas padrão, chave primária, unicidade e chave estrangeira podem ser declaradas e não são verificadas; o que se cobra é a ausência proibida e, hoje, a restrição `CHECK`. Nas tabelas híbridas dele, a chave primária é obrigatória e cobrada [@snowflake].

A declaração sem cobrança serve de documentação, e é aí que mora o risco. Quem lê `PRIMARY KEY (contrato, parcela)` acredita. Foi o que aconteceu com a frase da clínica. Declare a chave **e** teste, na carga, com o `HAVING count(*) > 1` de [aula:joindup]. Onde pendurar o teste é assunto de [aula:dbtteste], e o que fazer quando ele falha, de [aula:gate].

## O que cabe na linha: a medida precisa morar ali
A terceira pergunta da parte curta fala do desconto do contrato, que não cabe na linha de pagamento. Cabe dizer por quê.

O desconto é *determinado* pelo pagamento: cada pagamento tem um contrato, e cada contrato tem um desconto. Dá para escrever o valor na linha. O problema aparece na soma, porque o desconto mora no contrato e chega repetido em cada pagamento dele. Moody e Kortink descrevem o mesmo caso: o desconto de uma venda com três itens, copiado para os itens, é contado três vezes [@moody2000, p. 5-7].

```svg alt="Três medidas diante de uma linha de pagamento: o valor pago cabe, o desconto do contrato se repete e a cor da peça não tem valor único" legenda="A linha do meio é a tabela. O que mora nela pode ser somado. O que mora acima chega repetido. O que mora abaixo tem vários valores para uma linha só."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><rect x="14" y="16" width="372" height="64" rx="6" fill="#17202c" stroke="#facc15" stroke-width="2" opacity="1"/><text x="28" y="42" fill="#facc15" font-size="16" text-anchor="start" font-weight="700">contrato</text><text x="372" y="42" fill="#e6edf3" font-size="15" text-anchor="end">desconto do contrato</text><text x="28" y="67" fill="#a9b7c6" font-size="15" text-anchor="start">repete: reparta ou separe</text><rect x="14" y="94" width="372" height="64" rx="6" fill="#17202c" stroke="#34d399" stroke-width="2" opacity="1"/><text x="28" y="120" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">pagamento</text><text x="372" y="120" fill="#e6edf3" font-size="15" text-anchor="end">valor pago</text><text x="28" y="145" fill="#a9b7c6" font-size="15" text-anchor="start">é daqui: some</text><rect x="14" y="172" width="372" height="64" rx="6" fill="#17202c" stroke="#fb8b8b" stroke-width="2" opacity="1"/><text x="28" y="198" fill="#fb8b8b" font-size="16" text-anchor="start" font-weight="700">cada item</text><text x="372" y="198" fill="#e6edf3" font-size="15" text-anchor="end">cor da peça</text><text x="28" y="223" fill="#a9b7c6" font-size="15" text-anchor="start">não cabe: outra tabela</text><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="1.6s" repeatCount="indefinite" path="M200 80V92"/></circle><circle class="pulso" r="5" fill="#fb8b8b"><animateMotion dur="1.6s" repeatCount="indefinite" path="M200 172V158"/></circle></svg>
```

Para o que mora mais acima, há três caminhos:

| Caminho | Quando | Preço |
|---|---|---|
| Repartir entre as linhas | a área de negócio tem uma regra para dividir | o rateio vira um dado que alguém precisa defender |
| Tabela própria, no grão da medida | ninguém sabe dividir, ou dividir não faz sentido | uma segunda tabela, com o grão no nome |
| Guardar como descrição, sem somar | serve de filtro: "contratos com desconto" | alguém um dia soma |

O Kimball Group recomenda o primeiro para o frete cobrado no cabeçalho do pedido, com regra dada pelo negócio, para que o valor possa ser visto por produto [@kimballrateio]. A condição para o rateio fechar e o que fazer com o centavo que sobra estão provados em [aula:joindup]. Esta aula acrescenta uma ressalva: o rateio *inventa* detalhe. O frete de 30 dividido por três itens não foi medido em 10 cada. Se alguém concluir que o item leve "custa 10 de frete", a tabela terá respondido a uma pergunta que ninguém mediu. Escreva "rateado por peso" no nome da coluna.

## O grão muda sem mudar a tabela
Por dois anos, cada parcela da clínica foi paga de uma vez. A frase "uma linha por parcela" era falsa em princípio e verdadeira em todos os dados. Então o balcão passou a aceitar meio pagamento. Nenhuma coluna mudou. O programa é o mesmo.

```sql rodar
CREATE TABLE recebimentos AS SELECT * FROM (VALUES
  ('2026-01', 'C1', 1), ('2026-01', 'C2', 1), ('2026-01', 'C3', 1),
  ('2026-02', 'C1', 2), ('2026-02', 'C2', 2), ('2026-02', 'C3', 2),
  ('2026-03', 'C1', 3), ('2026-03', 'C1', 3), ('2026-03', 'C2', 3),
  ('2026-04', 'C1', 4), ('2026-04', 'C1', 4), ('2026-04', 'C2', 4),
  ('2026-04', 'C2', 4)) AS t(mes, contrato, parcela);

SELECT mes, count(*) AS linhas,
       count(DISTINCT (contrato, parcela)) AS parcelas,
       round(count(*) / count(DISTINCT (contrato, parcela)), 2)
         AS linhas_por_parcela
FROM recebimentos GROUP BY mes ORDER BY mes;
```

A última coluna é um alarme barato. Enquanto vale 1, a frase resiste. Em março ela sobe para 1,5, e em abril para 2. Guarde essa razão por dia. Ela não diz quem está certo. Diz em que dia o balcão mudou de prática, e com quem você precisa falar.

# quebre
## Dois grãos na mesma tabela viram um grão novo, que ninguém pediu
A tabela misturada da parte curta tem uma coluna `nivel`. Ela é a prova de que alguém percebeu o problema e parou no meio. Com ela, dá para declarar um grão que é cumprido ao pé da letra: "uma linha por nível e por coisa daquele nível". A frase é verdadeira. Toda soma sem `WHERE nivel = ...` erra.

Esse é o ponto em que cumprir a definição não é suficiente. O Kimball Group proíbe a mistura e manda cada grão proposto para a sua tabela física [@kimballgrain]. A razão prática é que o filtro obrigatório mora na cabeça das pessoas. Uma tabela em que é preciso saber de algo para não errar vai ser lida um dia por quem não sabe.

Há uma exceção que se parece com a mistura e não é: o resultado de `GROUPING SETS`, com subtotais marcados, feito para uma tela e não para ser somado de novo. Ele aparece em [aula:groupby]. O perigo começa quando alguém o grava como tabela.

## Às vezes, uma coisa só não resolve
Todo este texto supõe que dá para escolher *a* coisa. Em processos com muitas partes, a escolha tem perda em qualquer direção.

Quem estuda registros de processos, a **mineração de processos**, bate nisso o tempo todo. Os métodos clássicos exigem que cada evento pertença a um caso: um pedido, por exemplo. Só que uma nota fiscal pode cobrir três pedidos, e um pedido pode ter duas notas. Berti, Montali e van der Aalst resumem os três defeitos de forçar a escolha [@berti2023, p. 7]:

| Defeito | O que acontece | Na linguagem desta aula |
|---|---|---|
| Deficiência | eventos sem caso somem, como a requisição que nunca virou pedido | falta uma linha |
| Convergência | um evento é copiado para vários casos | uma coisa tem duas linhas |
| Divergência | o mesmo passo aparece várias vezes dentro de um caso, sem ligação visível | a linha diz menos do que aconteceu |

Os dois primeiros são as duas metades da definição de grão, violadas. A revisão deles trata dos registros que guardam o evento ligado a vários objetos de uma vez, em vez de escolher um. Os próprios autores dizem que a adoção em análises reais ainda é limitada [@berti2023, p. 1]. Em um armazém comum, o equivalente é um fato por evento e uma tabela que liga eventos a pedidos. Ninguém escapa de escrever "uma linha é..." para cada uma das duas.

## O mundo também entrega linhas com precisões diferentes
Há uma mistura que não nasce de descuido. Uma biblioteca recebe doações e anota o gênero. Quase todo mundo escreve "romance policial" ou "romance histórico". Alguns voluntários escrevem só "romance". A linha é a mesma coisa em todos os casos, um livro. O que varia é quanto se sabe dela.

Pedersen, Jensen e Dyreson estudaram isso com diagnósticos médicos, em que alguns prontuários trazem o código exato e outros só a família da doença. Eles rejeitam a solução de costume, que é "limpar" tudo para um nível só antes de guardar: ela cria erro de tradução e esconde a qualidade real do dado [@pedersen1999b, p. 1 do PDF]. Propõem guardar cada linha na precisão que ela tem e devolver três respostas [@pedersen1999b, p. 8 do PDF]:

```sql rodar
CREATE TABLE doacoes AS SELECT * FROM (VALUES
  ('policial', 40), ('histórico', 10), ('só romance', 30)
) AS t(genero, livros);

WITH c AS (
  SELECT sum(livros) FILTER (WHERE genero <> 'só romance') AS sabe,
         sum(livros) FILTER (WHERE genero = 'só romance') AS vago
  FROM doacoes)
SELECT genero, livros AS com_certeza,
       livros + vago AS no_maximo,
       round(livros + vago * livros / sabe, 1) AS com_peso
FROM doacoes, c WHERE genero <> 'só romance'
ORDER BY livros DESC;
```

Entre 40 e 70 policiais, com 64 como palpite pesado. Entre 10 e 40 históricos, com 16. O palpite supõe que os livros vagos se dividem como os conhecidos, e essa é uma aposta: talvez os voluntários escrevam só "romance" exatamente quando o livro é histórico e difícil de classificar. As três colunas lado a lado dizem mais do que qualquer uma. Repare também que a coluna do máximo não pode ser somada: daria 110 livros, e são 80.

A lição para o desenho cabe em uma coluna: `precisao`, com os valores "gênero" ou "subgênero". O grão continua um só. O que muda é o que se pode perguntar a cada linha.

## O grão mais fino também é o que mais expõe
"Guarde o grão mais fino que o processo registra" é um bom conselho para somar. Quando a linha fala de pessoas, ele encontra um limite.

```python rodar
from collections import Counter
from random import Random

FAIXAS = {"bairro": 10, "idade": 60, "turno": 4, "profissao": 6}


def sortear(quantas, sorteio=Random(5)):
    return [tuple(sorteio.randrange(f) for f in FAIXAS.values()) for _ in range(quantas)]


pessoas = sortear(600)


def sozinhas(chave):
    grupos = Counter(chave(p) for p in pessoas)
    return sum(v == 1 for v in grupos.values()) / len(pessoas)


for n in range(1, 5):
    colunas = ", ".join(list(FAIXAS)[:n])
    print(f"{sozinhas(lambda p: p[:n]):>4.0%}  {colunas}")


def por_decada(p):
    return p[0], p[1] // 10, *p[2:]


print(f"{sozinhas(por_decada):>4.0%}  idem, idade em décadas")
```

Não há nome, documento nem telefone. Mesmo assim, com quatro colunas banais, 95% das pessoas inventadas ficam sozinhas na sua combinação. Quem souber essas quatro coisas sobre um vizinho acha a linha dele. Engrossar a idade ajuda e não resolve.

```svg alt="Barras com a parcela de pessoas únicas na tabela: 0% só com o bairro, 38% com a idade, 78% com o turno e 95% com a profissão" legenda="Pessoas sorteadas pelo programa acima. Cada barra acrescenta uma coluna ao grão. A altura é a parcela de pessoas que ficam sozinhas na sua combinação."
<svg viewBox="0 0 400 242" font-family="system-ui"><rect width="400" height="242" fill="#0f1419"/><text x="200" y="24" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">quanto mais colunas, menos companhia</text><path d="M20 206H380" stroke="#a9b7c6" stroke-width="2" fill="none"/><rect x="32" y="203" width="66" height="3" rx="4" fill="#34d399"/><text x="65" y="195" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">0%</text><text x="65" y="228" fill="#e6edf3" font-size="15" text-anchor="middle">bairro</text><rect x="120" y="149.0" width="66" height="57.0" rx="4" fill="#facc15"/><text x="153" y="141.0" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">38%</text><text x="153" y="228" fill="#e6edf3" font-size="15" text-anchor="middle">+ idade</text><rect x="208" y="89.0" width="66" height="117.0" rx="4" fill="#f472b6"/><text x="241" y="81.0" fill="#f472b6" font-size="16" text-anchor="middle" font-weight="700">78%</text><text x="241" y="228" fill="#e6edf3" font-size="15" text-anchor="middle">+ turno</text><rect x="296" y="63.5" width="66" height="142.5" rx="4" fill="#fb8b8b"/><text x="329" y="55.5" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">95%</text><text x="329" y="228" fill="#e6edf3" font-size="15" text-anchor="middle">+ profissão</text></svg>
```

Com dados reais, é pior. De Montjoye e colegas estudaram quinze meses de registros de celular de um milhão e meio de pessoas. Com a hora e a antena, quatro pontos de lugar e horário identificavam 95% delas. Os autores também engrossaram o grão no espaço e no tempo, e a proteção cresceu muito devagar: a parcela de trajetos únicos cai mais ou menos com a potência 1/10 da resolução [@montjoye2013, resumo e resultados]. Tornar o grão dez vezes mais grosso multiplica a unicidade por cerca de 0,8.

A lei brasileira põe a pergunta na ordem inversa da nossa. O princípio da **necessidade** limita o tratamento de dados pessoais ao mínimo para a finalidade [@lgpd, art. 6, III]. Diante dele, "um dia pode ser útil" não é finalidade. O que satisfaz os dois lados é decidir o grão por escrito, com a pergunta ao lado: que decisão exige a linha por pessoa? Se nenhuma, o grão mais fino *que alguém consegue justificar* é outro. Quem responde pela leitura jurídica é a área de proteção de dados da sua organização, e a aula [aula:kafkaseg] trata do dado pessoal que já foi publicado em eventos.

## A linha por pessoa que o galpão não quis mandar
A cooperativa de recicláveis, as pessoas e os números desta cena são fictícios.

Tadeu planeja as rotas dos caminhões. Precisa decidir se a cooperativa aluga um terceiro, por R\$ 9 mil ao mês. Pediu aos três galpões "uma linha por coleta, com quem coletou, a rua e a hora". Dois mandaram. Iracema, que coordena o do Norte, mandou uma linha por dia: "segunda, 1.240 quilos".

Tadeu escreveu que com aquilo não dava para trabalhar. Iracema respondeu que era o dado que havia. Yara, que cuida da tabela, sabia que não era: o aplicativo do Norte registra cada saco.

Havia uma história por trás. Dois anos antes, uma lista com o peso por pessoa foi parar na parede do refeitório. As últimas da lista eram duas mulheres que faziam as ruas de escada e separavam vidro, que pesa pouco no saco e corta a mão. Uma delas saiu da cooperativa. Iracema não estava escondendo ineficiência. Estava cumprindo uma promessa que fez naquela semana, e não contou a Tadeu por achar que ele não perguntaria.

E Tadeu tinha razão no que dizia. De um total por dia, ninguém descobre em que rua o caminhão enche. Veja uma viagem, com um caminhão que leva 600 quilos:

```sql rodar
CREATE TABLE paradas AS SELECT * FROM (VALUES
  (1, 'Rua do Porto', 210), (2, 'Largo da Feira', 260),
  (3, 'Rua Nova', 90), (4, 'Ladeira Alta', 170),
  (5, 'Travessa do Sino', 80)) AS t(ordem, rua, kg);

SELECT ordem, rua, kg,
       sum(kg) OVER (ORDER BY ordem) AS no_caminhao,
       greatest(0, sum(kg) OVER (ORDER BY ordem) - 600) AS sobra
FROM paradas ORDER BY ordem;

SELECT sum(kg) AS total_do_dia FROM paradas;
```

Ele enche na quarta parada, e a Ladeira Alta fica com saco na calçada. O total, 810, esconde isso. Repare, porém, no que a tabela **não** tem. Nenhuma coluna diz quem coletou, e a pergunta do caminhão foi respondida.

Yara levou aos dois três grãos possíveis, e não três opiniões:

| Uma linha é | O que responde | O que custa |
|---|---|---|
| uma coleta, com a pessoa | tudo, inclusive o que ninguém perguntou | existe de novo um arquivo que vira lista na parede com dois cliques |
| um dia do galpão | quanto entrou | R\$ 9 mil por mês decididos no escuro |
| uma parada do caminhão, com a hora cheia | onde e quando lota | não diz se o esforço está bem dividido entre as pessoas |

Ficaram com a terceira. Iracema pediu mais duas coisas, e as duas entraram no texto: a hora vai sem os minutos, porque com a escala na mão os minutos entregam quem estava lá; e uma pergunta nova sobre pessoas volta para uma conversa com o grupo, e não para uma coluna.

O preço chegou em três meses. A cooperativa quis saber se o peso carregado estava machucando alguém, e a tabela não sabia. Foi preciso medir de novo, por duas semanas, com o acordo de quem carrega. Tadeu tinha avisado que isso aconteceria, e disse isso sem gentileza. Ele estava certo sobre o custo. Iracema estava certa sobre a lista.

### Medir o grupo já foi testado
Ethan Bernstein pôs à prova algo parecido em uma fábrica de celulares na China. Quatro linhas de produção, sorteadas entre 32, ganharam uma cortina em volta. A produção de peças boas por hora subiu nelas e ficou parada nas outras [@bernstein2012, p. 22-27 do manuscrito]. Antes da cortina, quando havia supervisão por perto, as pessoas escondiam os truques que aceleravam o trabalho e faziam do jeito oficial, mais lento [@bernstein2012, p. 11 do manuscrito]. Cada turno conta como uma linha. Os números e o desenho do estudo estão em [aula:metricaspessoas].

O detalhe que interessa aqui é de grão. A produção continuou medida o tempo todo, **por linha**. O que a cortina tirou foi a visão sobre cada pessoa. O grupo seguiu responsável por um número, sem que o número tivesse nome.

Há outra escolha de grão no mesmo artigo. Ele tinha a produção de 32 linhas, hora a hora, por meses. Para o teste mais cauteloso, juntou tudo em dois valores por linha, um de antes e um de depois, porque horas seguidas da mesma linha não são provas independentes [@bernstein2012, p. 26-27 do manuscrito]. O grão fino serviu para ver. O grosso serviu para não se enganar sobre quanta evidência havia.

É uma fábrica, em um país, e a cortina não é uma tabela. A ponte até a cooperativa é desta aula. O estudo também não autoriza o contrário do que Tadeu queria: não mostra que o dado individual é inútil. Se alguém está carregando o dobro, o total do grupo esconde justamente quem precisa de ajuda.

::: exercicio Escreva o grão que responde
Uma rede de cantinas escolares joga comida fora. A empresa que fornece as refeições pede "uma linha por criança e refeição, com nome, turma e o que sobrou no prato". A nutricionista oferece o total do mês. Você cuida da tabela. Escreva a sua proposta de grão e a mensagem às duas, em até oito linhas.
:::
::: solucao
Uma versão: "A pergunta é *qual prato sobra, em que escola e em que dia*. Proponho **uma linha por escola, dia e prato servido**, com porções feitas e quilos que voltaram. Com isso a empresa muda o cardápio e a quantidade. O nome da criança não muda nenhuma dessas decisões, então não entra. O total do mês também não serve: ele não separa o dia do peixe do dia do macarrão. O que perdemos: não saberemos se uma criança come pouco todos os dias. Isso é cuidado de saúde, quem vê é a escola, e não passa por esta tabela. Começamos com duas escolas por três semanas, e a nutricionista confere a pesagem."

**Correção, de 0 a 5.** Escreve a pergunta antes do grão (1). A frase "uma linha é..." está completa e pode ser testada (1). Recusa o nome por falta de finalidade, e não por acusar a empresa (1). Explica por que o total também não serve (1). Diz o que se perde e quem cuida disso (1).
:::

**Um degrau acima.** Uma principal lê "é o dado que há" como um sinal, e não como uma mentira: pergunta o que aconteceu na última vez que aquele dado circulou. Depois transforma a saída em regra, com a pergunta escrita ao lado de cada tabela que fala de gente. Quem dirige olha para trás. Alguém pôs a lista na parede, ninguém a tirou naquele dia, e nenhuma pessoa da direção disse à equipe que aquilo não se repetiria. Iracema protegeu o grupo com o único recurso que tinha, que era o grão.

::: limite O que esta aula não garante
Os experimentos com sorteio usam colunas independentes e valores igualmente prováveis. Dados reais têm colunas ligadas, e nelas as repetições aparecem antes. As parcelas de pessoas únicas valem para as 600 inventadas aqui. Não encontramos, nesta busca, um estudo que meça com que frequência a documentação de tabelas analíticas erra o grão. A história da clínica é plausível e não é estatística.
:::

# agora
## Exercícios do básico ao de qualificação
::: exercicio Complete a frase
Para cada tabela, escreva "uma linha é..." e o identificador: (a) presença em aula, com estudante, disciplina e data; (b) temperatura de um forno, medida a cada dez minutos; (c) multas de uma biblioteca, em que o mesmo livro pode atrasar duas vezes.
:::
::: solucao
(a) "A presença de um estudante em uma disciplina em um dia", identificada pelos três. Se a disciplina tiver duas aulas no mesmo dia, falta o horário. (b) "Uma medição de um forno em um instante", identificada por forno e instante. Com um forno só, o instante é suficiente hoje, e deixa de ser no dia em que comprarem o segundo. (c) "Um atraso na devolução de um empréstimo", identificada pelo empréstimo. Livro e pessoa não servem, porque a mesma pessoa pode atrasar o mesmo livro de novo.
:::

::: exercicio Ache a linha que quebra a frase
A tabela diz "uma linha por turma e semana". Escreva uma consulta que devolva só as turmas e semanas que quebram a frase, com o número de linhas de cada uma.
:::
::: solucao
```sql rodar
CREATE TABLE treinos AS SELECT * FROM (VALUES
  ('A', 1, 20), ('A', 2, 22), ('B', 1, 15), ('B', 1, 3),
  ('B', 2, 14)) AS t(turma, semana, presentes);

SELECT turma, semana, count(*) AS linhas,
       list(presentes ORDER BY presentes) AS valores
FROM treinos
GROUP BY turma, semana
HAVING count(*) > 1;
```
A lista de valores ajuda a investigar. Dois valores iguais sugerem carga repetida. Aqui, 3 e 15 sugerem duas coisas diferentes: talvez um treino extra. Nesse caso o erro está na frase, e não no dado.
:::

::: exercicio Trimestre e semana
A diretoria quer vendas por trimestre, e a operação, por semana. Quantas linhas por loja tem o grão mais grosso que serve às duas em 2026? Responda com uma conta e depois confira.
:::
::: solucao
Há 53 semanas e três viradas de trimestre dentro do ano: 1º de abril, 1º de julho e 1º de outubro. Em 2026, nenhuma cai em uma segunda-feira, então cada uma corta uma semana. São 53 + 3 = 56.
```sql rodar
WITH dias AS (
  SELECT unnest(generate_series(DATE '2026-01-01',
    DATE '2026-12-31', INTERVAL 1 DAY))::DATE AS d)
SELECT count(DISTINCT (date_trunc('week', d), quarter(d)))
         AS pedacos,
       count(DISTINCT (date_trunc('week', d), month(d)))
         AS com_mes
FROM dias;
```
O grão de semana e mês, com 63 linhas, também serve ao trimestre, porque cada mês mora em um trimestre só. O contrário não vale.
:::

::: exercicio O frete do pedido
Um pedido tem frete de 30 e três itens, de 100, 50 e 50. A tabela tem uma linha por item. Proponha duas maneiras de guardar o frete e diga, para cada uma, uma pergunta que ela responde mal.
:::
::: solucao
**Repartir pelo valor:** 15, 7,50 e 7,50. A soma fecha em 30. Responde mal a "quanto custa transportar este item?", porque ninguém mediu isso. Se o item de 100 for uma pena e os de 50 forem halteres, o rateio está de cabeça para baixo.

**Tabela de pedidos, com o frete ali:** o total de frete é exato e nada foi inventado. Responde mal a "qual a margem por produto depois do frete?", que exige repartir. A pessoa que perguntar vai ter de escolher a regra, à vista de todos.

Não há resposta única. Há um dono da regra, e o nome dele deve estar na descrição da coluna.
:::

::: exercicio Quantas linhas até a coincidência
Uma combinação de colunas tem 10 mil valores igualmente prováveis. Com quantas linhas a chance de ela *parecer* um identificador cai para menos da metade?
:::
::: solucao
Queremos $e^{-n(n-1)/(2 \cdot 10000)} < \text{0,5}$. Tomando logaritmos, $n(n-1) > 20000 \ln 2 \approx 13863$, o que dá $n$ perto de 118. O produto exato dá uma linha a mais:
```python rodar
def parece_chave(linhas, valores):
    chance = 1.0
    for i in range(linhas):
        chance *= 1 - i / valores
    return chance


n = 1
while parece_chave(n, 10_000) >= 0.5:
    n += 1
print(n, round(parece_chave(n, 10_000), 3))
```
Uma amostra de cem linhas, que parece generosa, ainda deixa passar uma falsa chave em mais da metade das vezes.
:::

::: exercicio Nível de qualificação: o grão mínimo para um conjunto de perguntas
Uma organização tem perguntas $B_1, \dots, B_m$, cada uma pedindo totais por um grão. (a) Prove que existe um grão mais grosso que serve a todas e diga qual é. (b) Mostre que ele pode ter muito mais linhas do que cada resumo sozinho. (c) Agora some uma restrição: nenhuma linha pode corresponder a menos de cinco pessoas. O que acontece com a existência? Discuta uma decisão defensável.
:::
::: solucao
(a) Um grão $A$ serve a $B_i$ quando é mais fino que $B_i$, pelo teorema da aula: a coisa de $A$ determina a de $B_i$. Servir a todas é determinar a lista $(b_1, \dots, b_m)$. Tome como grão $P$ as listas que de fato ocorrem. $P$ determina cada $b_i$, logo serve a todas. E qualquer $A$ que sirva a todas determina a lista, logo é mais fino que $P$. Portanto $P$ é o mais grosso.

(b) O número de linhas de $P$ é o de listas que ocorrem. Fica entre o maior dos resumos e o produto de todos. Com semana e mês, 63 contra 53. Com bairro, idade, turno e profissão, até 14.400 combinações contra 60 do maior resumo sozinho. Colunas que variam juntas, como semana e mês, custam pouco. Colunas independentes custam o produto.

(c) O grão $P$ pode deixar de ser permitido, e todo grão mais fino também: juntar menos pessoas por linha é o que ele faz. Pode então não existir **nenhum** grão que sirva a todas as perguntas e respeite o limite. As saídas defensáveis são: retirar uma pergunta; engrossar uma delas, com a perda escrita; ou publicar dois resumos separados em vez de um conjunto. A terceira exige cuidado, porque subtrair resumos entre si pode isolar um grupo pequeno. Uma célula com 4 pessoas, escondida, aparece se o total e as outras células forem publicados.

**Correção, de 0 a 10.** Prova que a lista serve (2) e que é a mais grossa (2). Conta as linhas e nota o papel da dependência entre colunas (2). Percebe que a existência falha (2). Defende uma saída dizendo quem perde, e enxerga o risco da subtração (2).
:::

## Uma pesquisa que cabe em três semanas
**Pergunta.** Em que parte das tabelas analíticas da sua organização a frase de grão existe, e em que parte ela é verdadeira?

**Método.** Sorteie 40 tabelas usadas em relatórios. Para cada uma, copie a frase de grão da documentação ou anote "não há". Peça a duas pessoas, sem se falarem, que escrevam a frase a partir da tabela. Teste as três com uma consulta.

**Dado.** Quatro contagens: sem frase; com frase falsa; com frase verdadeira e vazia, do tipo "uma linha por id"; com frase verdadeira e útil. Acrescente quantas vezes as duas pessoas concordaram.

**Ameaças.** As duas podem concordar no erro. Tabelas de relatório não representam o resto. Uma frase verdadeira hoje pode cair amanhã, então repita o teste nos dados de seis meses atrás.

**O que fazer com o resultado.** Não publique a lista por equipe. Publique as frases consertadas.

# lembrar
## O que é prova, o que foi medido e o que é escolha
| Afirmação | De que tipo é |
|---|---|
| Um resumo se calcula do outro se, e somente se, o primeiro é mais fino | provado nesta aula |
| Semana e mês não se alcançam; o par serve aos dois | provado, e contado para 2026 |
| Uma combinação de colunas parece chave por acaso quando há poucas linhas | provado para colunas independentes |
| Quatro pontos de lugar e hora identificam 95% das pessoas | medido em um país, com dados de celular [@montjoye2013] |
| Menos exposição individual, com o grupo medido, rendeu mais | medido em uma fábrica [@bernstein2012] |
| Declarar o grão antes das dimensões | recomendação de quem desenha [@kimballpassos] |
| Guardar o grão mais fino | escolha: ganha perguntas futuras e aumenta a exposição |

**Até onde lemos.** Das 20 obras desta aula, duas foram lidas só no resumo. Seis são páginas curtas do Kimball Group, lidas inteiras: dizem o que o grupo recomenda, e não o que foi medido.

::: debate Sempre o mais fino?
**A favor.** O detalhe responde a perguntas que ainda não existem, e o resumo não volta. É a posição do Kimball Group [@kimballgrain] e também a de Moody e Kortink, que criticam o ponto de partida do método dele [@moody2000, p. 5-11].

**Contra.** Detalhe sobre pessoas é risco guardado, e a lei pede finalidade [@lgpd, art. 6, III]. Detalhe que ninguém entende também custa: a tabela de cliques com nove tipos de evento não tem uma frase de grão que caiba em uma linha.

**O que decidiria.** A pergunta que cada linha responde, escrita, e o que acontece com ela em cinco anos. Para dinheiro e estoque, o fino costuma ganhar. Para gente, quem quer a linha por pessoa é que precisa explicar.
:::

## Perguntas em aberto
::: aberto Achar o grão que a pessoa quis dizer
Os algoritmos acham os identificadores que os dados permitem, às vezes mais de cem mil [@heise2013, p. 310]. Karayannidis sustenta que nenhum procedimento recupera, só do esquema, o grão pretendido [@karayannidis2026, p. 42]. Dá para ordenar os candidatos pela chance de serem o verdadeiro? **Método:** tabelas com o grão declarado por quem as criou, nomes de colunas e um modelo que ordene. **Dado:** catálogos abertos com chaves declaradas. **Ameaça:** chaves declaradas costumam ser `id`, justamente a resposta que não ajuda.
:::

::: aberto Perceber a mudança antes do erro
A razão entre linhas e identificadores acusa a mudança no dia em que ela chega. Há sinal anterior, no texto de uma regra nova ou em uma tela alterada? **Método:** ligar mudanças no sistema de origem às quebras de unicidade nas cargas. **Ameaça:** as quebras são raras, e poucas organizações guardam as duas histórias.
:::

::: aberto Eventos com muitos donos
Os registros ligados a vários objetos evitam escolher um caso, e a adoção em análises reais ainda é pequena [@berti2023, p. 1]. Falta saber se as pessoas somam melhor ou pior quando a ligação fica à mostra. **Método:** as mesmas perguntas sobre os dois formatos, com grupos sorteados. **Ameaça:** quem já conhece tabelas comuns parte na frente em um dos lados.
:::

## Para onde levar isto
- Em [aula:fato], a mesma realidade é guardada em três grãos de tempo: o acontecimento, a foto e o processo.
- Em [aula:scd], a pergunta "uma linha por cliente?" ganha a resposta "uma por versão".
- Em [aula:joindup], a junção muda o grão sem pedir licença, e há um método para calcular o novo.
- Em [aula:confirmarorigem], a conversa com quem registra o dado vira um acordo por escrito.

A frase para guardar é a mesma da parte curta, com uma palavra a mais: antes de criar a tabela, complete "uma linha é..." e pergunte **"quem pode me dizer que isto é falso?"**. Na clínica, era a recepção.
