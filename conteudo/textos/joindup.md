# ideia
## O total depois da junção é uma soma com pesos
A parte curta mostrou o sintoma: 300 no lugar de 100. A causa cabe em uma fórmula, e a fórmula diz também quando o erro não aparece.

Uma **medida** é uma coluna numérica que alguém vai somar, contar ou tirar a média. O **grão** dela é a coisa que tem um valor só dessa medida: a mão de obra tem um valor por ordem, o preço tem um valor por peça. Chame de $x_g$ o valor da medida na entidade $g$ e de $m_g$ quantas vezes $g$ aparece no resultado da junção.

::: definicao Multiplicidade e grão
Em uma consulta $Q$, a **multiplicidade** $m_g$ é o número de linhas de $Q$ que carregam a entidade $g$. A soma está no grão certo quando $m_g = 1$ para toda entidade que a pergunta quer incluir.
:::

A soma que o banco calcula percorre linhas, e cada entidade entra tantas vezes quantas aparece:

$$ \sum_{\text{linhas}} x = \sum_g m_g \, x_g \qquad\text{e o erro é}\qquad \sum_g (m_g - 1)\, x_g $$

Mahran usa essa conta, de 2026, para definir quando um agregado de SQL está certo: cada entidade no grão da medida aparece uma vez na relação que o agregado lê [@mahran2026, p. 2]. Três situações saem dela:
- $m_g > 1$: o valor foi repetido, e o total cresce (se $x_g$ for positivo).
- $m_g = 0$: a entidade sumiu na junção, e o total encolhe. É o que um `JOIN` faz com a ordem que não usou peça nenhuma.
- As duas coisas ao mesmo tempo: uma ordem repetida e outra perdida. Os erros têm sinais opostos e podem se cancelar.

O terceiro caso é o mais traiçoeiro. Repare no exemplo, com três ordens de 100, 100 e 80.

::: experimento O total certo pelo motivo errado
Antes de rodar, diga quantas linhas a junção devolve e quais ordens estão nela.
```sql rodar
CREATE TABLE ordens AS SELECT * FROM
  (VALUES (1, 100), (2, 100), (3, 80)) AS t(id, mao_de_obra);
CREATE TABLE itens AS SELECT * FROM
  (VALUES (1, 'pneu'), (1, 'cabo'), (3, 'selim'))
    AS t(ordem_id, peca);

SELECT (SELECT sum(mao_de_obra) FROM ordens) AS certo,
       sum(o.mao_de_obra) AS depois,
       count(*) AS linhas,
       count(DISTINCT o.id) AS ordens
FROM ordens AS o JOIN itens AS i ON i.ordem_id = o.id;
```
:::

O total bate: 280 e 280. A contagem de linhas também bate, 3 e 3. Mesmo assim, a ordem 1 entrou duas vezes e a ordem 2 não entrou. Quem agrupar esse resultado por cliente verá dois clientes errados sob um total geral certo. Só a última coluna, 2 ordens distintas onde havia 3, denuncia o problema. Por isso a conferência do desafio, que compara totais, é necessária e não é suficiente: junte a ela a contagem de entidades distintas.

## A teoria chama isso de sumarizabilidade
O assunto tem um nome feio e uma história longa. **Sumarizabilidade** é a propriedade de um total grosso poder ser calculado corretamente a partir de totais mais finos. Segundo a revisão de Hachicha, Kit e Darmont, a noção veio de Rafanelli e Shoshani, em bancos de dados estatísticos, e Lenz e Shoshani a levaram para os armazéns de dados com três condições [@hachicha2013, p. 2-3]:

| Condição | Em palavras | Como a junção a viola |
|---|---|---|
| Disjunção: a hierarquia é estrita | cada parte pertence a um grupo só | uma ordem ligada a três peças entra três vezes |
| Completude | toda parte pertence a algum grupo | a ordem sem peça some no `JOIN` |
| Compatibilidade de tipo | a operação faz sentido para a medida | somar temperatura, ou somar saldo de meses diferentes |

As duas primeiras correspondem a $m_g > 1$ e $m_g = 0$. A terceira é de outra natureza: nenhuma contagem de linhas a detecta, porque o problema é o significado da medida. Italiano descreve essa distinção em uma dissertação da USP com medidas **aditivas**, que se somam em qualquer dimensão, **semiaditivas**, como o saldo, que se soma entre contas e não ao longo do tempo, e **não aditivas**, como uma margem em porcentagem [@italiano2002, p. 33-35]. A aula [aula:fato] trata desse terceiro caso. Aqui ficamos com os dois primeiros.

Pedersen, Jensen e Dyreson escrevem a mesma exigência por outro ângulo, o de quem quer reaproveitar totais já calculados: os caminhos da hierarquia têm de ter o mesmo comprimento, não podem pular níveis, cada filho tem um pai só, e a relação entre fato e dimensão é de muitos para um. E avisam que dados reais costumam violar essas exigências; o caso deles é um hospital, em que um paciente tem vários diagnósticos [@pedersen1999, p. 2 do PDF].

## Quatro escolas, quatro lugares para pôr a regra
Quem estuda o problema concorda sobre o sintoma e discorda sobre onde a garantia deve morar.

| Quem | Onde está a regra | O que a verificação precisa ver |
|---|---|---|
| Pedersen e colegas, 1999 | nos dados: transforme a hierarquia até ela ser bem-comportada | as instâncias da dimensão |
| Simon e colegas, 2021 | em propriedades anotadas em cada coluna, propagadas de consulta em consulta | os metadados e as regras de propagação |
| Karayannidis, 2026 | no tipo da tabela: o grão é declarado e calculado passo a passo | o esquema, sem ler dado nenhum |
| Mahran, 2026 | no dado que a consulta lê, com os filtros dela | as linhas, sem declaração nenhuma |

A discordância é produtiva porque cada escola aponta o ponto cego da anterior. Simon e colegas observam que as condições clássicas supõem que a medida dependa de todas as dimensões da tabela, e isso deixa de valer justamente depois de uma junção que cola uma medida mais grossa ao lado de uma mais fina [@simon2021, p. 7]. Karayannidis critica o teste sobre dados: ele mostra que o defeito existe naqueles dados e nunca que ele está ausente [@karayannidis2026, p. 2]. Mahran responde pelo outro lado: camadas que dependem de declaração não ajudam quem recebe um banco cru, em que ninguém declarou nada [@mahran2026, p. 1 e 4]. Em "Linha a linha" veremos que as duas últimas posições são respostas a perguntas diferentes, e que dá para provar em que ponto elas se encontram.

## Leque, abismo e ponte: três formas do mesmo defeito
O defeito aparece em três desenhos de tabelas.

**Leque** (*fan trap*). Uma medida do lado "um" é somada depois de juntar o lado "muitos". É o caso da aula. A multiplicidade é o número de filhos.

**Abismo** (*chasm trap*). Um pai tem dois tipos de filhos sem relação entre si, e a consulta junta os dois de uma vez. Cada filho de um tipo encontra todos os do outro.

**Ponte.** Uma tabela liga muitos a muitos, como produto e etiqueta. O preço do produto se repete uma vez por etiqueta.

```svg alt="Grade de três peças por dois pagamentos da ordem 1. As seis casas trazem, cada uma, a mão de obra de 100" legenda="Cada casa é uma linha da junção. Conte as casas para saber quantas vezes a mão de obra entra; conte as colunas para saber quantas vezes cada peça entra."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="200" y="24" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">ordem 1: mão de obra 100</text><text x="190" y="56" fill="#c084fc" font-size="16" text-anchor="middle" font-weight="700">pix 90</text><text x="300" y="56" fill="#c084fc" font-size="16" text-anchor="middle" font-weight="700">cartão 70</text><text x="116" y="93" fill="#6aaeff" font-size="16" text-anchor="end" font-weight="700">pneu 30</text><rect x="138" y="68" width="104" height="40" rx="6" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="190" y="94" fill="#34d399" font-size="16" text-anchor="middle">+100</text><rect x="248" y="68" width="104" height="40" rx="6" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="300" y="94" fill="#34d399" font-size="16" text-anchor="middle">+100</text><text x="116" y="139" fill="#6aaeff" font-size="16" text-anchor="end" font-weight="700">freio 20</text><rect x="138" y="114" width="104" height="40" rx="6" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="190" y="140" fill="#34d399" font-size="16" text-anchor="middle">+100</text><rect x="248" y="114" width="104" height="40" rx="6" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="300" y="140" fill="#34d399" font-size="16" text-anchor="middle">+100</text><text x="116" y="185" fill="#6aaeff" font-size="16" text-anchor="end" font-weight="700">cabo 10</text><rect x="138" y="160" width="104" height="40" rx="6" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="190" y="186" fill="#34d399" font-size="16" text-anchor="middle">+100</text><rect x="248" y="160" width="104" height="40" rx="6" fill="#17202c" stroke="#34d399" stroke-width="1.5"/><text x="300" y="186" fill="#34d399" font-size="16" text-anchor="middle">+100</text><text x="200" y="230" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">6 linhas: mão de obra ×6</text><text x="200" y="252" fill="#e6edf3" font-size="15" text-anchor="middle">cada peça ×2, cada pagamento ×3</text></svg>
```

Suponha que a oficina guarde também os pagamentos, e que a ordem 1 tenha sido paga em duas vezes. Três peças e dois pagamentos formam seis linhas. A mão de obra entra seis vezes, cada peça entra duas e cada pagamento entra três. Nenhuma das três medidas sai certa, e nenhuma das duas tabelas de filhos, sozinha, daria pista disso.

Cuidado com os nomes ao ler outros textos. Mahran chama de abismo a multiplicação de dois filhos e lembra que um pai sem um dos filhos some da junção [@mahran2026, p. 3]. Karayannidis reserva a palavra para a perda de dados e chama de leque o caso das duas tabelas de fatos juntadas [@karayannidis2026, p. 1-2]. Os dois descrevem coisas reais. Em uma conversa de trabalho, diga "repete" ou "perde", e diga qual medida: é mais seguro do que o nome da armadilha.

Os três desenhos são parentes da armadilha da conexão, que Codd descreveu em 1970 e que a aula [aula:join] apresenta. Lá, a junção inventava uma *relação* que não existia. Aqui, os pares podem ser todos verdadeiros. O que não existe é o *dinheiro* repetido em cada um.

## O que não é este defeito
Quatro vizinhos produzem um total maior e pedem outro conserto.

| Vizinho | O que acontece | Como distinguir |
|---|---|---|
| Registro duplicado na origem | a mesma ordem foi gravada duas vezes | a repetição existe antes de qualquer junção |
| Mesma coisa com dois códigos | "Oficina Sol" e "Oficina Sol Ltda" | a chave é única, e mesmo assim há duas linhas para uma empresa |
| Medida semiaditiva | saldos de meses diferentes somados | cada linha está certa, e a soma não tem sentido |
| Repetição pedida | "quantas peças por ordem de 100 reais" | a pergunta quer contar peças |

O último é o mais importante. Repetir linhas não é errado em si. Em uma semana de consultas de ferramentas de relatório em uma nuvem comercial, 16% das junções devolveram mais linhas do que a maior das entradas [@szlang2025, p. 5131, tabela 10]. Os autores mediram tamanho, e não correção: o número diz que junções que crescem são rotina, e não que 16% dos relatórios estejam errados. O defeito nasce quando a medida somada mora em um grão mais grosso do que o das linhas.

# imagine
## O recibo grampeado acerta o mecanismo e esconde o original
A cena acerta o principal: a cópia não é dinheiro novo, e a soma das cópias cresce sem que ninguém tenha errado uma conta.

Ela engana em três pontos.

**No papel, dá para reconhecer a cópia.** O original tem tinta, a cópia tem sombra. No resultado de uma junção, as três linhas são idênticas em tudo o que diz respeito à ordem. Não há "a primeira" nem "a verdadeira". Todo conserto que escolhe uma das linhas precisa de uma regra que a consulta não tem, e por isso o conserto bom evita a cópia em vez de tentar reconhecê-la depois.

**Só há um tipo de anexo.** A oficina grampeou recibos em peças. Se também grampeasse em cada peça uma cópia de cada comprovante de pagamento, a pilha da ordem 1 teria seis conjuntos. Quem visse seis folhas não saberia dizer se eram seis peças, seis pagamentos ou três vezes dois.

**A cena só soma.** Se a pessoa do fim do mês calculasse a média dos recibos em vez da soma, o resultado seria um número entre 80 e 100, com cara de resposta certa. A próxima parte mostra que esse é o caso em que a intuição mais falha.

# preveja
## Cada agregado reage de um jeito à repetição
Faça a previsão para seis contas: contagem, soma, média, mínimo, mediana e contagem de ordens distintas. Quais mudam quando a tabela de ordens é juntada com a de peças?

```sql rodar
CREATE TABLE ordens (id INTEGER, mao_de_obra INTEGER);
INSERT INTO ordens VALUES (1, 100), (2, 80), (3, 100);
CREATE TABLE itens (ordem_id INTEGER, peca VARCHAR);
INSERT INTO itens VALUES (1, 'pneu'), (1, 'freio'), (1, 'cabo'),
  (2, 'corrente'), (3, 'selim');

SELECT 'antes' AS momento, count(*) AS n, sum(mao_de_obra) AS soma,
  round(avg(mao_de_obra), 2) AS media, min(mao_de_obra) AS minimo,
  median(mao_de_obra) AS mediana, count(DISTINCT id) AS ordens
FROM ordens
UNION ALL
SELECT 'depois', count(*), sum(mao_de_obra),
  round(avg(mao_de_obra), 2), min(mao_de_obra),
  median(mao_de_obra), count(DISTINCT id)
FROM ordens JOIN itens ON ordem_id = id
ORDER BY momento;
```

A contagem e a soma mudaram muito. A média mudou pouco, de 93,33 para 96. O mínimo e a contagem de ordens distintas não mudaram. A mediana ficou igual por sorte: bastaria a ordem 2 ter quatro peças para ela cair.

Yan e Larson separaram os agregados em duas classes ao estudar como adiantar um agrupamento. Os da **classe C** precisam ser multiplicados pela contagem de linhas repetidas, a que chamam de fator de duplicação: `SUM` e `COUNT`. Os da **classe D** são insensíveis a esse fator: `MIN`, `MAX` e os agregados com `DISTINCT` [@yan1995, p. 348]. O artigo põe a média na classe D, e isso só vale quando todas as linhas de um grupo se repetem o mesmo número de vezes. Eich, Fender e Moerkotte, que retomaram a teoria, põem a média entre os sensíveis à duplicação [@eich2017, p. 3 do PDF]. A discordância some quando se olha a condição, e a condição tem uma fórmula.

::: teorema O desvio da média
Sejam $x_1, \dots, x_n$ os valores das entidades e $m_1, \dots, m_n \ge 1$ suas multiplicidades. A média calculada depois da junção é
$$ \bar{x}_{\text{depois}} = \bar{x} + \frac{\operatorname{cov}(m, x)}{\bar{m}} $$
em que $\bar{x}$ e $\bar{m}$ são médias simples sobre as entidades e a covariância divide por $n$.
:::
::: demonstracao
A média depois da junção é $\sum_i m_i x_i \,/ \sum_i m_i$. Divida numerador e denominador por $n$: fica $\overline{mx} / \bar{m}$. Pela definição de covariância, $\overline{mx} = \bar{m}\,\bar{x} + \operatorname{cov}(m, x)$. Substitua e simplifique.
:::

A média só fica errada se a repetição tiver relação com o valor. Se ordens caras costumam ter mais peças, a média sobe. Se têm menos, ela desce. Se o número de peças não tem relação linear nenhuma com o preço, a média sai certa, mesmo com um total absurdo. É um caso em que conferir o total acusa um erro e conferir a média não.

::: experimento A turma média de quem estuda nela
Uma escola tem três turmas, com 10, 20 e 60 estudantes. A média é 30 por turma. Que média sai depois de juntar turmas com matrículas?
```sql rodar
CREATE TABLE turmas AS SELECT * FROM
  (VALUES (1, 10), (2, 20), (3, 60)) AS t(id, alunos);
CREATE TABLE matriculas AS
  SELECT id AS turma_id, n FROM turmas, range(60) AS r(n)
  WHERE n < alunos;

WITH m AS (
  SELECT t.alunos AS x, count(*) AS m
  FROM turmas AS t JOIN matriculas AS a ON a.turma_id = t.id
  GROUP BY t.id, t.alunos
)
SELECT avg(x) AS por_turma,
       round(sum(m * x) / sum(m), 2) AS depois_da_juncao,
       round(avg(x) + covar_pop(m, x) / avg(m), 2) AS pela_formula
FROM m;
```
:::

Nenhum dos dois números é falso. Trinta é a média das turmas. Pouco mais de 45 é a média que uma pessoa sorteada entre os estudantes encontraria ao redor de si. A junção trocou a pergunta sem avisar. O fenômeno é estudado em estatística como **amostragem com viés de tamanho**: Patil e Rao mostram, por exemplo, que perguntar a estudantes quantos irmãos e irmãs têm superestima o tamanho médio das famílias, porque famílias grandes têm mais chance de estar na sala [@patil1978]. Hyde e Fremlin chegam ao mesmo ponto a partir do SQL. Em uma junção de clientes com pedidos, a média de idade pesa cada cliente pelo número de pedidos, e qual média está certa depende do uso que se fará do número [@hyde2024, p. 5-6].

## O número errado raramente parece errado
A história da oficina ajuda quem está começando porque o total triplica. Na prática, a sobra costuma ser discreta. A melhor medida que encontramos vem de uma auditoria de consultas de referência, aquelas escritas por especialistas para servir de gabarito a sistemas que traduzem perguntas em SQL.

Mahran testou, sobre os próprios dados, se as linhas lidas por cada agregado se repetiam. No conjunto BIRD, 4,2% das 1.534 consultas de desenvolvimento tinham o gabarito distorcido por repetição. Nas respostas com um número só, o gabarito errado era, na mediana, 6,3 vezes o certo. No conjunto de treino, a mediana era de 1,6 vez [@mahran2026, p. 4-5]. E em 17% das perguntas estudadas a fundo a sobra mudava a resposta em menos de 10% [@mahran2026, p. 10]. Em um banco de armazém de dados de empresa, com consultas tiradas de registros reais, 22 de 92 gabaritos estavam distorcidos, cerca de 24% [@mahran2026, p. 5-6].

Leia com os limites do estudo. É um trabalho de um autor só, ainda em versão preliminar no arXiv. Quem decidiu se a pergunta queria contar repetições foram dois modelos de linguagem, que concordaram em 95% dos casos [@mahran2026, p. 4]. A amostra de empresa tem dois bancos. Há, porém, uma conferência independente: a equipe do BIRD revisou o conjunto por conta própria, sem usar a auditoria, e mudou a resposta em 44% das perguntas que ela aponta, contra 16% das demais [@mahran2026, p. 5].

O erro de gabarito não é exclusividade da repetição. Jin e colegas, com especialistas humanos na decisão final, acharam algum erro de anotação em 52,8% de uma amostra do mesmo BIRD, somando todas as causas [@jin2026, p. 1-2]. O que importa para esta aula é onde o erro estava: no gabarito de um conjunto que serviu de régua para cem sistemas [@jin2026, p. 3], e não no rascunho de quem está aprendendo.

## Prever com três perguntas
Antes de escrever `sum`, responda:
1. **Uma linha deste resultado é o quê?** Complete a frase, como pede a aula [aula:grao]. Depois de juntar ordens e itens, "uma linha é uma peça usada em uma ordem".
2. **Esta medida tem um valor por quê?** A mão de obra, por ordem. O preço, por peça.
3. **As duas respostas são a mesma coisa?** Se sim, some. Se a linha é mais fina do que a medida, há repetição. Se a linha é mais grossa, alguém já somou antes de você, e é preciso saber como.

A pergunta 2 é a que as pessoas pulam, porque o nome da coluna não responde. `frete` tem um valor por pedido ou por item? Os dois desenhos são comuns. No mesmo estudo, a informação que mais reduziu o erro dos modelos foi exatamente essa: dizer o grão de cada medida e quantas linhas cada junção repete. No conjunto sintético do estudo, avisos genéricos, do tipo "um pedido pode ter muitos itens", não ajudaram mais do que estatísticas simples por coluna [@mahran2026, p. 8 e 11].

# rodar
## Dois tipos de filho erram três totais de uma vez
Volte à oficina e acrescente a tabela de pagamentos. A ordem 1 foi paga em duas vezes, uma no pix e outra no cartão. Os totais verdadeiros são 280 de mão de obra, 150 de peças e 430 de pagamentos, e 280 + 150 = 430: a oficina recebeu tudo o que cobrou.

::: experimento Junte tudo e perca o acerto das contas
Escreva os quatro números que você espera antes de rodar. A ordem 1 tem 3 peças e 2 pagamentos.
```sql rodar
CREATE TABLE ordens (id INTEGER, mao_de_obra INTEGER);
INSERT INTO ordens VALUES (1, 100), (2, 80), (3, 100);
CREATE TABLE itens (ordem_id INTEGER, peca VARCHAR,
  valor INTEGER);
INSERT INTO itens VALUES (1, 'pneu', 30), (1, 'freio', 20),
  (1, 'cabo', 10), (2, 'corrente', 50), (3, 'selim', 40);
CREATE TABLE pagamentos (ordem_id INTEGER, forma VARCHAR,
  pago INTEGER);
INSERT INTO pagamentos VALUES (1, 'pix', 90), (1, 'cartão', 70),
  (2, 'pix', 130), (3, 'pix', 140);

SELECT count(*) AS linhas, sum(o.mao_de_obra) AS mao_de_obra,
       sum(i.valor) AS pecas, sum(p.pago) AS pago
FROM ordens AS o
JOIN itens AS i ON i.ordem_id = o.id
JOIN pagamentos AS p ON p.ordem_id = o.id;
```
:::

A mão de obra passou de 280 para 780, as peças de 150 para 210 e os pagamentos de 430 para 750. Os fatores são diferentes: na ordem 1, a mão de obra foi multiplicada por 6, cada peça por 2 e cada pagamento por 3. Não existe um número único pelo qual dividir o relatório. E a relação que servia de prova real, cobrado igual a recebido, virou 990 contra 750, uma diferença que manda alguém procurar um calote que não houve.

## Quatro consertos que chegam ao mesmo total
Há mais de um caminho certo. O bloco repete a preparação e resolve o problema de quatro modos.

::: experimento Os mesmos 280, 150 e 430, quatro vezes
Compare os textos das consultas, e não só os resultados. Qual delas você entenderia daqui a seis meses?
```sql rodar
CREATE TABLE ordens AS SELECT * FROM
  (VALUES (1, 100), (2, 80), (3, 100)) AS t(id, mao_de_obra);
CREATE TABLE itens AS SELECT * FROM
  (VALUES (1, 'pneu', 30), (1, 'freio', 20), (1, 'cabo', 10),
    (2, 'corrente', 50), (3, 'selim', 40))
    AS t(ordem_id, peca, valor);
CREATE TABLE pagamentos AS SELECT * FROM
  (VALUES (1, 'pix', 90), (1, 'cartão', 70), (2, 'pix', 130),
    (3, 'pix', 140)) AS t(ordem_id, forma, pago);

SELECT 'somar antes' AS jeito, sum(o.mao_de_obra) AS mao_de_obra,
       sum(i.total) AS pecas, sum(p.total) AS pago
FROM ordens AS o
LEFT JOIN (SELECT ordem_id, sum(valor) AS total
  FROM itens GROUP BY ordem_id) AS i ON i.ordem_id = o.id
LEFT JOIN (SELECT ordem_id, sum(pago) AS total
  FROM pagamentos GROUP BY ordem_id) AS p ON p.ordem_id = o.id
UNION ALL
SELECT 'subconsulta', sum(mao_de_obra),
  sum((SELECT sum(valor) FROM itens WHERE ordem_id = o.id)),
  sum((SELECT sum(pago) FROM pagamentos WHERE ordem_id = o.id))
FROM ordens AS o
UNION ALL
SELECT 'empilhar', sum(mao), sum(peca), sum(pago)
FROM (SELECT mao_de_obra AS mao, 0 AS peca, 0 AS pago FROM ordens
      UNION ALL SELECT 0, valor, 0 FROM itens
      UNION ALL SELECT 0, 0, pago FROM pagamentos)
UNION ALL
SELECT 'chave distinta', sum(DISTINCT o.id * 1000 + mao_de_obra)
    - sum(DISTINCT o.id * 1000),
  (SELECT sum(valor) FROM itens),
  (SELECT sum(pago) FROM pagamentos)
FROM ordens AS o JOIN itens AS i ON i.ordem_id = o.id;
```
:::

| Jeito | Quando serve | O que custa ou arrisca |
|---|---|---|
| Somar antes de juntar | quase sempre; é o conserto padrão | um filtro sobre peças precisa ir para dentro do parêntese |
| Subconsulta por linha | poucas medidas, bancos que a transformam em junção | fica longa e pode ficar lenta |
| Empilhar com `UNION ALL` | juntar fatos sem relação entre si | exige zeros ou nulos nas colunas que não se aplicam |
| Chave dentro do `DISTINCT` | ferramenta que gera SQL e não pode mudar a junção | exige chave única e espaço numérico, como veremos |

O terceiro merece atenção porque resolve um caso que a junção não resolve. Se as peças e os pagamentos só têm em comum o mês, agrupe cada tabela por mês e empilhe, ou junte os dois resumos. Empilhar guarda também o mês que só existe de um lado.

## Quando a pergunta só filtra, não junte
Muitos casos desaparecem com uma observação: a tabela do lado "muitos" muitas vezes entra na consulta só para **escolher** as ordens, e nenhuma coluna dela aparece no resultado. "Quanto foi a mão de obra das ordens que usaram alguma peça de 20 reais ou mais?" não pede dado nenhum sobre peças.

```sql rodar
CREATE TABLE ordens AS SELECT * FROM
  (VALUES (1, 100), (2, 80), (3, 100)) AS t(id, mao_de_obra);
CREATE TABLE itens AS SELECT * FROM
  (VALUES (1, 'pneu', 30), (1, 'freio', 20), (1, 'cabo', 10),
    (2, 'corrente', 50), (3, 'selim', 40))
    AS t(ordem_id, peca, valor);

SELECT sum(o.mao_de_obra) AS com_juncao
FROM ordens AS o JOIN itens AS i ON i.ordem_id = o.id
WHERE i.valor >= 20;

SELECT sum(o.mao_de_obra) AS com_exists FROM ordens AS o
WHERE EXISTS (SELECT 1 FROM itens AS i
  WHERE i.ordem_id = o.id AND i.valor >= 20);
```

`EXISTS` responde sim ou não para cada ordem, e nunca devolve a ordem duas vezes. É a semijunção que a aula [aula:join] define. O defeito aqui é mais difícil de ver do que no resto da aula, porque depende do filtro: com `i.valor >= 25`, nenhuma ordem teria duas peças aprovadas, a junção daria o total certo, e a consulta passaria na revisão. Um dia alguém muda o limite para 20.

## A soma simétrica guarda a chave dentro do número
O quarto conserto parece um truque, e ferramentas de relatório o usam em produção. A documentação do Looker, por exemplo, descreve a ideia: gerar um número grande e único para cada chave primária, somar os distintos de "número mais valor" e subtrair os distintos do número sozinho [@looker]. Funciona porque o `DISTINCT` passa a enxergar a ordem, e não o preço.

::: teorema Quando a soma simétrica é exata
Sejam $k$ a chave da entidade, $x_k$ um inteiro com $0 \le x_k < B$, e $h$ uma função que dá um inteiro diferente a cada chave. Se $H(k) = B \cdot h(k)$, então, para qualquer repetição de linhas,
$$ \sum_{\text{distintos}} \bigl(H(k) + x_k\bigr) - \sum_{\text{distintos}} H(k) = \sum_k x_k $$
:::
::: demonstracao
Falta mostrar que chaves diferentes dão números diferentes nas duas somas. Em $H(k)$, isso vale porque $h$ não repete valores. Suponha $H(k) + x_k = H(j) + x_j$. Dividindo por $B$, o resto dos dois lados é $x_k$ e $x_j$, porque ambos estão entre 0 e $B - 1$, e o quociente é $h(k)$ e $h(j)$. Logo $h(k) = h(j)$, e então $k = j$. Assim, cada soma de distintos tem exatamente uma parcela por chave, e a diferença é a soma dos $x_k$.
:::

As duas hipóteses são condições de uso. Se a chave não é única, duas ordens viram uma. Se o espaço $B$ é menor do que os valores, somas de ordens diferentes colidem.

::: experimento O truque com espaço de menos
O fator 1.000 deixa folga para valores de até 999. O fator 20 não deixa.
```sql rodar
CREATE TABLE ordens AS SELECT * FROM
  (VALUES (1, 100), (2, 80), (3, 100)) AS t(id, mao_de_obra);
CREATE TABLE itens AS SELECT * FROM
  (VALUES (1), (1), (1), (2), (3)) AS t(ordem_id);

SELECT espaco,
       sum(DISTINCT id * espaco + mao_de_obra)
         - sum(DISTINCT id * espaco) AS soma
FROM ordens JOIN itens ON ordem_id = id,
     (VALUES (20), (1000)) AS e(espaco)
GROUP BY espaco ORDER BY espaco;
```
:::

Com espaço 20, a ordem 1 vira 20 + 100 e a ordem 2 vira 40 + 80. As duas dão 120, uma delas some, e o total cai para 160. Com hash no lugar do `id`, a primeira hipótese também deixa de ser certeza e passa a ser probabilidade. Se $h$ espalha $n$ chaves ao acaso por $2^b$ valores, a chance de alguma colisão é de cerca de $1 - e^{-n(n-1)/2^{b+1}}$, a conta do paradoxo do aniversário. Para um milhão de chaves e 32 bits, ela passa de 99,9%. Para um bilhão de chaves e 64 bits, fica perto de 2,7%. Com 128 bits, é desprezível. O preço dos bits é outro: números enormes, que precisam de um tipo decimal largo e estouram com soma longa.

# linhas
## Adiantar a soma está certo por um teorema, e o teorema também acelera
A aula [aula:join] prova, no exercício de qualificação, o caso de uma junção só: somar depois é seguro exatamente quando a chave é única do outro lado e toda linha tem par. Falta o caso com vários filhos, que é o do abismo.

::: teorema Fatores no abismo
Seja $P$ uma tabela com chave $p$ e sejam $S_1, \dots, S_r$ tabelas de filhos, cada uma ligada a $P$ por $p$. Escreva $n_i(p)$ para o número de filhos de $p$ em $S_i$ e $X_i(p)$ para a soma da medida $x$ sobre esses filhos. Então, na junção de todas,
$$ \sum_{\text{linhas}} x_i = \sum_p X_i(p) \prod_{j \ne i} n_j(p) $$
e uma medida $y$ de $P$ tem soma $\sum_p y(p) \prod_j n_j(p)$.
:::
::: demonstracao
Fixe $p$. As linhas da junção com esse pai são todas as escolhas de um filho em cada tabela, isto é, o produto cartesiano dos conjuntos de filhos. Um filho fixo de $S_i$ aparece uma vez para cada escolha dos outros $r - 1$ filhos, e há $\prod_{j \ne i} n_j(p)$ escolhas. Some $x_i$ sobre os filhos de $p$ e depois sobre $p$. Para a medida do pai, a linha dele aparece em todas as escolhas, que são $\prod_j n_j(p)$.
:::

Confira com a ordem 1: $n = (3, 2)$. Mão de obra, $100 \cdot 3 \cdot 2 = 600$. Peças, $60 \cdot 2 = 120$. Pagamentos, $160 \cdot 3 = 480$. Somando as ordens 2 e 3, que têm um filho de cada tipo, chegamos a 780, 210 e 750.

O conserto sai do teorema. Troque cada $S_i$ por um resumo com uma linha por $p$. Agora todo $n_j(p)$ é 1 ou 0, os produtos não multiplicam nada, e cada soma vira $\sum_p X_i(p)$ sobre os pais que têm par. O `LEFT JOIN` cuida dos que não têm.

O mesmo resultado interessa a quem escreve otimizadores, por um motivo que nada tem a ver com relatórios errados. Agrupar antes de juntar **reduz as linhas** que a junção processa. Yan e Larson, e de forma independente Chaudhuri e Shim, mostraram em 1994 e 1995 como mover um agrupamento para baixo da junção sem mudar o resultado [@yan1995, p. 356; @chaudhuri1994, p. 355]. Quando o lado resumido não contém a medida, é preciso guardar a contagem de linhas do grupo e multiplicar a soma por ela [@yan1995, p. 348]: é o $n_j(p)$ do teorema. Em um protótipo de banco comercial, a técnica se aplicou a doze das dezessete consultas de um teste padrão da época e diminuiu o tempo de seis, uma delas por um fator de dez [@yan1995, p. 347].

Eich, Fender e Moerkotte estenderam a ideia às junções externas. Em um exemplo deles, agrupar os dois lados antes de um `FULL JOIN` baixou o tempo de 54.797 para 55 milissegundos em um banco em disco [@eich2017, p. 1 do PDF]. A dificuldade é escolher onde agrupar: uma árvore com $n$ tabelas oferece $2n - 1$ lugares, e o número de combinações cresce exponencialmente [@eich2017, p. 1 do PDF].

Repare no que o otimizador *não* faz. Ele preserva o resultado da consulta que você escreveu. Se ela multiplica a mão de obra por seis, a versão acelerada multiplica por seis mais depressa. Nenhum plano de execução conserta uma pergunta mal feita, porque, para o banco, repetir é exatamente o que foi pedido.

## Por que uns agregados sofrem e outros não: a resposta é algébrica
Há uma razão única por trás das classes C e D. Amsterdamer, Deutch e Tannen a colocam em termos gerais. Cada linha carrega uma anotação, a multiplicidade, e juntar tabelas multiplica anotações. Agregar é combinar pares de "anotação e valor", e isso exige que os valores formem um **monoide comutativo**: uma operação associativa, que ignora a ordem e tem elemento neutro. Soma, produto, mínimo e máximo são os exemplos do artigo [@amsterdamer2011, p. 2-4 do PDF].

Escreva $\oplus$ para a operação e $m \odot x$ para $x \oplus x \oplus \cdots \oplus x$, com $m$ parcelas. Na soma, $m \odot x = mx$. No máximo, $m \odot x = x$.

::: teorema Quem ignora repetição
Um agregado definido por um monoide comutativo $\oplus$ dá o mesmo resultado para quaisquer multiplicidades $m_g \ge 1$ se e somente se $\oplus$ é **idempotente**, isto é, $x \oplus x = x$ para todo $x$.
:::
::: demonstracao
Se $\oplus$ é idempotente, $m \odot x = x$ para todo $m \ge 1$, por indução em $m$. Como a ordem não importa, agrupe as repetições de cada entidade: o resultado é $\bigoplus_g x_g$, sem nenhum $m$.

Na outra direção, tome uma entidade só, com valor $x$. Com $m = 1$ o resultado é $x$. Com $m = 2$ é $x \oplus x$. Se o agregado ignora multiplicidades, os dois são iguais. Como $x$ é qualquer, $\oplus$ é idempotente. A prova é desta aula. O artigo observa o mesmo fato em outra linguagem: um monoide funciona sobre conjuntos, sem contar repetições, se e somente se é idempotente [@amsterdamer2011, p. 4 do PDF].
:::

O teorema classifica agregados que você ainda não encontrou. `bool_or` e `bool_and` são idempotentes, então estão a salvo. Produto não é. Juntar textos com `string_agg` não é. Contar distintos é o tamanho de uma união de conjuntos, e união é idempotente: é por isso que `count(DISTINCT o.id)` sobrevive, e é por isso que ele não pode ser somado depois. A média não é um monoide, e sim um quociente de duas somas; o desvio dela é o do teorema da parte anterior.

A condição $m_g \ge 1$ não é detalhe. Nenhum agregado, nem `MAX`, se protege da linha que sumiu. O mínimo da mão de obra "de todas as ordens", calculado depois de um `JOIN` com itens, é o mínimo das ordens com itens.

## Somar sobre uma junção sem montá-la
O teorema do abismo e o monoide são dois pedaços de uma ideia maior. Troque cada tabela por uma **função**: para cada combinação de chaves, ela devolve um peso, e devolve "zero" quando a linha não existe. Uma linha da junção combina um peso de cada tabela, e o agregado combina as linhas. São duas operações, e a relação entre elas decide tudo.

::: definicao Semianel e consulta de agregação funcional
Um **semianel comutativo** tem duas operações, $\oplus$ e $\otimes$, ambas associativas e comutativas, com neutros $0$ e $1$, em que $a \otimes (b \oplus c) = (a \otimes b) \oplus (a \otimes c)$ e $a \otimes 0 = 0$. Dadas as funções $\psi_1, \dots, \psi_m$, cada uma sobre algumas das variáveis $x_1, \dots, x_n$, a consulta é
$$ \bigoplus_{x_1} \cdots \bigoplus_{x_n} \; \psi_1 \otimes \psi_2 \otimes \cdots \otimes \psi_m $$
:::

Abo Khamis, Ngo e Rudra chamam a forma geral, que admite uma operação de agregação diferente para cada variável, de **FAQ**, sigla em inglês de consulta de agregação funcional. Eles mostram que ela cobre problemas de bancos de dados, de lógica, de matrizes e de modelos probabilísticos [@faq2015, p. 2-3 e 7]. Mudar de pergunta é mudar de semianel:

| Pergunta sobre a junção | $\oplus$ | $\otimes$ | Peso de uma linha |
|---|---|---|---|
| Quantas linhas? | soma | produto | 1 |
| Existe alguma? | ou | e | verdadeiro |
| Qual a combinação mais barata? | mínimo | soma | o preço |
| Qual a soma da medida? | soma de pares | produto de pares | o par (1, valor) |

A última linha pede explicação. Leve em cada passo um par $(c, s)$, de contagem e soma. Ao juntar dois pedaços, cada linha de um encontra todas as do outro, então as contagens se multiplicam e cada soma é multiplicada pela contagem do vizinho: $(c, s) \otimes (c', s') = (cc',\; cs' + c's)$. É o teorema do abismo escrito como uma operação.

::: lema O par contagem e soma é um semianel
Com a soma feita casa a casa e o produto acima, os pares de números formam um semianel comutativo, com zero $(0, 0)$ e um $(1, 0)$.
:::
::: demonstracao
Escreva $(c, s)$ como o polinômio $c + s\varepsilon$ e combine que $\varepsilon^2 = 0$. Então $(c + s\varepsilon)(c' + s'\varepsilon) = cc' + (cs' + c's)\varepsilon$, que é o produto definido. Polinômios somam e multiplicam de modo associativo, comutativo e distributivo, e descartar os termos com $\varepsilon^2$ respeita as três leis, porque um termo descartado só gera termos que também seriam descartados. Os neutros se conferem direto.
:::

A lei distributiva é o que permite economizar. Em $ab + ac = a(b + c)$, o lado esquerdo faz duas multiplicações e o direito, uma.

::: teorema Eliminar uma variável por vez
Seja $x_n$ uma variável que não aparece em nenhuma função além de $\psi_{m-1}$ e $\psi_m$. Então o resultado da consulta não muda se as duas funções forem trocadas por uma só, $\psi'$, que já vem agregada em $x_n$:
$$ \psi' = \bigoplus_{x_n} \psi_{m-1} \otimes \psi_m $$
Em uma corrente $\psi_1(x_0, x_1), \psi_2(x_1, x_2), \dots, \psi_m(x_{m-1}, x_m)$, repetir a troca de uma ponta à outra calcula o agregado com um número de passos proporcional à soma dos tamanhos das tabelas.
:::
::: demonstracao
Fixe os valores das outras variáveis. O produto $A = \psi_1 \otimes \cdots \otimes \psi_{m-2}$ não depende de $x_n$, então a lei distributiva, aplicada a todos os valores de $x_n$, dá $\bigoplus_{x_n} A \otimes \psi_{m-1} \otimes \psi_m = A \otimes \bigoplus_{x_n} \psi_{m-1} \otimes \psi_m$. Agregar os dois lados nas demais variáveis conserva a igualdade.

Na corrente, comece pela última tabela e agregue em $x_m$: sobra uma função de uma variável só, $f(x_{m-1})$, obtida com um passo por linha. Multiplique cada linha de $\psi_{m-1}(x_{m-2}, x_{m-1})$ por $f(x_{m-1})$ e agregue em $x_{m-1}$: de novo uma função de uma variável, com um passo por linha. Cada tabela é percorrida uma vez.
:::

::: experimento Um laço, quatro perguntas
Uma viagem de cinco dias passa por oito cidades. A cada dia há ônibus entre alguns pares, cada um com um preço. Quantos roteiros existem, quanto custa o mais barato e quanto custa o roteiro médio? A função `eliminar` não sabe qual pergunta responde.
```python rodar
from operator import add, mul


def eliminar(dias, somar, vezes):
    adiante, passos = None, 0
    for dia in reversed(dias):
        novo = {}
        for (sai, chega), peso in dia.items():
            passos += 1
            if adiante is not None:
                if chega not in adiante:
                    continue
                peso = vezes(peso, adiante[chega])
            if sai in novo:
                peso = somar(novo[sai], peso)
            novo[sai] = peso
        adiante = novo
    total = None
    for peso in adiante.values():
        total = peso if total is None else somar(total, peso)
    return total, passos


def montar_tudo(dias):
    roteiros = list(dias[0].items())
    for dia in dias[1:]:
        roteiros = [
            ((sai, fim), custo + p)
            for (sai, meio), custo in roteiros
            for (de, fim), p in dia.items()
            if de == meio
        ]
    return [custo for _, custo in roteiros]


def criar_dia(t):
    return {
        (a, b): 20 + (3 * a + 5 * b + t) % 7 * 10
        for a in range(8)
        for b in range(8)
        if (a + b + t) % 4
    }


def trocar_peso(dias, peso):
    return [{k: peso(v) for k, v in dia.items()} for dia in dias]


def soma_pares(x, y):
    return x[0] + y[0], x[1] + y[1]


def vezes_pares(x, y):
    return x[0] * y[0], x[0] * y[1] + x[1] * y[0]


dias = [criar_dia(t) for t in range(5)]
custos = montar_tudo(dias)
print("montando:", len(custos), min(custos), sum(custos))
uns = trocar_peso(dias, lambda v: 1)
print("quantos:", eliminar(uns, add, mul))
print("mais barato:", eliminar(dias, min, add))
pares = trocar_peso(dias, lambda v: (1, v))
print("os dois:", eliminar(pares, soma_pares, vezes_pares))
```
:::

Montar a junção cria 62.208 roteiros. Eliminar percorre as 240 passagens e dá as mesmas respostas. A cada dia a mais, a primeira conta é multiplicada por seis, e a segunda cresce 48.

Isto completa a história do conserto "some antes de juntar". Ele não é um truque para evitar um erro, e sim um caso da lei distributiva: agrupar as peças por ordem é eliminar a variável "peça" antes de encontrar os pagamentos. Yan e Larson, com o agrupamento antecipado, e Yannakakis, com a limpeza por semijunção vista em [aula:join], descobriram pedaços do mesmo mapa. Os autores da FAQ dizem isso do segundo: é eliminação de variáveis no semianel "ou, e" [@faq2015, p. 4].

O mapa tem fronteiras.
- **Agregados diferentes não trocam de lugar à vontade.** Se $\psi(1,1) = \psi(2,2) = 1$ e o resto é zero, somar em $y$ e tomar o máximo em $x$ dá 1; tomar o máximo em $x$ e somar em $y$ dá 2. "O maior total por cliente" e "o total dos maiores" são perguntas distintas. Decidir que ordens de eliminação são equivalentes é a contribuição técnica central do artigo [@faq2015, p. 5-6].
- **Ciclos custam mais.** Em uma corrente ou em uma árvore, cada mensagem tem uma variável. Em um triângulo, eliminar uma cria uma função das outras duas, que pode ser grande. O custo passa a $N^{w}$, em que $w$ é uma largura que depende da forma da consulta, e achar a melhor ordem é NP-difícil no tamanho da consulta [@faq2015, p. 4-5].
- **Nem todo agregado cabe.** A mediana não é a soma de um semianel com peso de tamanho fixo que conheçamos, e a contagem de distintos exige carregar o conjunto inteiro.

## A junção pode ser guardada sem repetir ninguém
Se o total não precisa da junção montada, a própria junção pode ser escrita de um modo que não repete valores. Bakibayev e colegas chamam isso de **banco fatorado**: a relação vira uma expressão de uniões e produtos, e pôr em evidência o que se repete é, outra vez, a lei distributiva [@bakibayev2013, p. 1 e 3].

```svg alt="Árvore da ordem 1. A raiz é um produto de três ramos: a mão de obra de 100, a união das peças 30, 20 e 10 e a união dos pagamentos 90 e 70" legenda="O sinal × combina cada valor de um ramo com todos dos outros; o sinal ∪ põe alternativas lado a lado. Some dentro de um ramo para ter o total certo; multiplique pelas contagens dos outros ramos para ter o total da junção."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M200 62L60 112" stroke="#a9b7c6" stroke-width="2"/><path d="M200 62L202 112" stroke="#a9b7c6" stroke-width="2"/><path d="M200 62L353 112" stroke="#a9b7c6" stroke-width="2"/><path d="M202 146L136 190" stroke="#a9b7c6" stroke-width="2"/><path d="M202 146L202 190" stroke="#a9b7c6" stroke-width="2"/><path d="M202 146L268 190" stroke="#a9b7c6" stroke-width="2"/><path d="M353 146L330 190" stroke="#a9b7c6" stroke-width="2"/><path d="M353 146L376 190" stroke="#a9b7c6" stroke-width="2"/><rect x="125.0" y="30" width="150" height="32" rx="7" fill="#17202c" stroke="#facc15" stroke-width="2"/><text x="200" y="51" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">ordem 1: ×</text><rect x="10.0" y="112" width="100" height="32" rx="7" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="60" y="133" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">mão 100</text><rect x="152.0" y="112" width="100" height="32" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="202" y="133" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">peças: ∪</text><rect x="297.0" y="112" width="96" height="32" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="345" y="133" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">pagos: ∪</text><rect x="115.0" y="190" width="42" height="32" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="136" y="211" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">30</text><rect x="181.0" y="190" width="42" height="32" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="202" y="211" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">20</text><rect x="247.0" y="190" width="42" height="32" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="268" y="211" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">10</text><rect x="310.0" y="190" width="40" height="32" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="330" y="211" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">90</text><rect x="356.0" y="190" width="40" height="32" rx="7" fill="#17202c" stroke="#c084fc" stroke-width="2"/><text x="376" y="211" fill="#c084fc" font-size="15" text-anchor="middle" font-weight="700">70</text><text x="200" y="252" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">6 valores guardados, cada um uma vez</text><text x="200" y="274" fill="#a9b7c6" font-size="15" text-anchor="middle">forma plana: 1 × 3 × 2 = 6 linhas</text></svg>
```

Na forma plana, a ordem 1 ocupa seis linhas. Na fatorada, ela é um produto: a mão de obra, vezes a união de três peças, vezes a união de dois pagamentos. Cada valor aparece uma vez.

::: teorema Agregar custa o tamanho da expressão
Seja $E$ uma expressão feita de valores, uniões de partes disjuntas e produtos de partes com colunas diferentes. A contagem de linhas e a soma de uma coluna da relação que $E$ representa podem ser calculadas visitando cada nó de $E$ uma vez. Para um pai com $n_1, \dots, n_r$ filhos de $r$ tipos, $E$ tem da ordem de $n_1 + \cdots + n_r$ valores, e a relação plana tem $n_1 \cdots n_r$ linhas.
:::
::: demonstracao
Calcule em cada nó o par $(c, s)$, de baixo para cima. Um valor $v$ da coluna somada dá $(1, v)$, e um valor de outra coluna dá $(1, 0)$. Em uma união de partes disjuntas, as linhas se juntam sem se misturar, e os pares se somam. Em um produto, cada linha de uma parte encontra todas as das outras, e os pares se multiplicam pela regra do lema. Por indução na altura, cada nó recebe o par da relação que representa, e a raiz recebe o resultado. O tamanho de $E$ é uma parcela por filho mais as do pai; o número de linhas é o do produto cartesiano dos filhos.
:::

A regra para a soma em um produto está no artigo: soma da parte que tem a coluna, vezes o produto das contagens das outras [@bakibayev2013, p. 5].

::: experimento O total da junção e o total verdadeiro na mesma árvore
Repare no segundo cálculo. Ele lê a mesma estrutura e esquece as contagens dos vizinhos.
```python rodar
oficina = [
    {"mao": 100, "pecas": [30, 20, 10], "pago": [90, 70]},
    {"mao": 80, "pecas": [50], "pago": [130]},
    {"mao": 100, "pecas": [40], "pago": [140]},
]


def na_juncao(partes, coluna):
    linhas = 1
    for filhos in partes.values():
        linhas *= len(filhos)
    return sum(partes[coluna]) * linhas // len(partes[coluna])


valores = planos = 0
partes = [{c: v if isinstance(v, list) else [v] for c, v in ordem.items()} for ordem in oficina]
for p in partes:
    valores += sum(len(f) for f in p.values())
    planos += 3 * len(p["pecas"]) * len(p["pago"])
print("valores guardados: fatorada", valores, "plana", planos)
for coluna in ("mao", "pecas", "pago"):
    junto = sum(na_juncao(p, coluna) for p in partes)
    certo = sum(sum(p[coluna]) for p in partes)
    print(f"{coluna:6} na junção {junto:>4} certo {certo:>4}")
```
:::

A forma fatorada guarda 12 valores onde a plana guarda 24, e a distância cresce com o número de filhos. Mais interessante é o segundo resultado. Na estrutura fatorada, **os dois totais estão à mão**, e a diferença entre eles é multiplicar ou não pelas contagens dos irmãos. A forma plana apagou essa informação: nela só resta o total repetido.

Quanto isso vale na prática? Olteanu e Závodný provaram limites justos para o tamanho das formas fatoradas e mostram que elas podem ser exponencialmente menores do que o resultado plano [@olteanu2012, p. 1]. Em um experimento de Bakibayev e colegas, uma junção de 280 milhões de linhas coube em 4,2 milhões de valores [@bakibayev2013, p. 10]. O mesmo artigo traz a ressalva mais útil para quem usa bancos comuns: com os dados de entrada em tabelas normais e planos reescritos à mão para agregar antes, os bancos tradicionais tiveram desempenho parecido com o do protótipo [@bakibayev2013, p. 10]. O ganho estava em agregar cedo, e isso está ao seu alcance em qualquer SQL.

A mesma conta alimenta aprendizado de máquina. Para ajustar uma regressão linear sobre a junção de cinco tabelas, Schleich e colegas precisaram de 814 somas de produtos, e as calcularam sem montar a tabela de treino, que pode ser dez vezes maior do que os dados de origem [@schleich2019, p. 1 e 3]. O preço de não perceber a repetição, ali, é treinar um modelo em que o cliente com mais pedidos vale mais. Às vezes é o que se quer. A pergunta "uma linha é o quê?" vale também para o conjunto de treino.

## O grão se calcula: a chave da medida precisa determinar todas as outras
Até aqui, a multiplicidade foi medida nos dados. Dá para saber, só pelo esquema, se ela pode passar de 1?

Dá, com **dependências funcionais**. Escrevemos $A \to B$ quando o valor de $A$ determina o de $B$: o `id` da ordem determina a mão de obra. Em uma junção valem as dependências de cada tabela e, para cada igualdade $a = b$ do `ON`, também $a \to b$ e $b \to a$. A tese de Paulley, na Universidade de Waterloo, prova como cada operação do SQL conserva ou acrescenta dependências, com nulos e junções externas incluídos, e dá um algoritmo de tempo polinomial para acompanhá-las [@paulley2000, p. vii e 75-76]. O **fecho** de um conjunto de colunas é tudo o que se obtém aplicando as regras até não sair nada novo.

::: teorema Teste do grão pelo esquema
Considere uma junção interna de $R_1, \dots, R_r$ por igualdades, cada $R_i$ com chave $K_i$ e sem outra informação além das chaves. Uma linha de $R_i$ nunca se repete no resultado, para quaisquer dados, se e somente se o fecho de $K_i$ contém todas as chaves $K_1, \dots, K_r$.
:::
::: demonstracao
**Suficiente.** Sejam $t$ e $u$ duas linhas do resultado vindas da mesma linha de $R_i$. Elas concordam em $K_i$. Cada regra aplicada preserva a concordância: se concordam em $A$ e $A \to B$ vale, concordam em $B$. Logo concordam em todo o fecho, inclusive em cada $K_j$. Então vieram da mesma linha de cada $R_j$, e são a mesma combinação.

**Necessária.** Suponha que alguma chave não esteja no fecho $F$ de $K_i$. Construa duas linhas do resultado, $t$ e $u$, iguais nas colunas de $F$ e diferentes em todas as outras: 0 em $t$ e 1 em $u$. Ponha em cada $R_j$ o pedaço de $t$ e o de $u$ que lhe cabe. As chaves são respeitadas: se os dois pedaços concordam em $K_j$, então $K_j$ está em $F$, a regra $K_j \to R_j$ põe todas as colunas de $R_j$ em $F$, e os pedaços são a mesma linha. As igualdades do `ON` também: $a$ e $b$ estão os dois em $F$ ou os dois fora. Assim, $t$ e $u$ estão no resultado. São diferentes, porque há uma chave fora de $F$, e vêm da mesma linha de $R_i$, porque $K_i$ e o que ela determina estão em $F$. Essa linha se repete.
:::

A prova é curta porque a ideia é antiga: é o argumento usual de duas linhas da teoria das dependências, aplicado à pergunta desta aula. O resultado cabe em um programa.

::: experimento Um verificador de grão em vinte linhas
Ele recebe as chaves e as igualdades e diz de quais tabelas as medidas podem ser somadas. Não lê dado nenhum.
```python rodar
def fecho(colunas, regras):
    conhecidas, mudou = set(colunas), True
    while mudou:
        mudou = False
        for de, para in regras:
            if de <= conhecidas and not para <= conhecidas:
                conhecidas |= para
                mudou = True
    return conhecidas


def somaveis(chaves, igualdades):
    regras = [({a}, {b}) for a, b in igualdades]
    regras += [({b}, {a}) for a, b in igualdades]
    todas = set().union(*chaves.values())
    return [t for t, k in chaves.items() if todas <= fecho(k, regras)]


ordens = {"ordens": {"o.id"}}
itens = {"itens": {"i.ordem", "i.peca"}}
pagos = {"pagos": {"p.ordem", "p.forma"}}
oi, op = ("o.id", "i.ordem"), ("o.id", "p.ordem")

print("ordens e itens:", somaveis(ordens | itens, [oi]))
print("mais pagamentos:", somaveis(ordens | itens | pagos, [oi, op]))
resumo_i = {"itens": {"i.ordem"}}
resumo_p = {"pagos": {"p.ordem"}}
print("itens resumidos:", somaveis(ordens | resumo_i | pagos, [oi, op]))
print("tudo resumido:", somaveis(ordens | resumo_i | resumo_p, [oi, op]))
```
:::

Leia as quatro linhas como um diagnóstico. Com ordens e itens, só o preço das peças é seguro. Com as três tabelas, **nada** é seguro, e o programa sabe disso sem ver uma ordem. Resumir as peças salva os pagamentos. Resumir os dois salva tudo.

```svg alt="Dois percursos. Da chave da peça se chega à chave da ordem, e a medida é segura. Da chave da ordem se chega só a parte da chave da peça, e a medida pode se repetir" legenda="Siga as setas a partir da tabela dona da medida. Se elas alcançam a chave inteira de todas as outras, a linha não se repete."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><text x="200" y="24" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">partindo da peça</text><rect x="8" y="38" width="120" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="68.0" y="59" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">peça</text><text x="68.0" y="79" fill="#e6edf3" font-size="15" text-anchor="middle">ordem, peça</text><rect x="168" y="38" width="92" height="50" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="214.0" y="59" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">ordem</text><text x="214.0" y="79" fill="#e6edf3" font-size="15" text-anchor="middle">id</text><path d="M128 63H160" stroke="#34d399" stroke-width="2.5"/><path d="M158 57l10 6-10 6z" fill="#34d399"/><circle class="pulso" r="5" fill="#facc15"><animateMotion dur="2.4s" repeatCount="indefinite" path="M128 63H164"/></circle><text x="274" y="60" fill="#e6edf3" font-size="15" text-anchor="start">alcança tudo:</text><text x="274" y="80" fill="#34d399" font-size="15" text-anchor="start" font-weight="700">pode somar</text><path d="M12 124H388" stroke="#33445a"/><text x="200" y="152" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">partindo da ordem</text><rect x="8" y="166" width="120" height="50" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="68.0" y="187" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">ordem</text><text x="68.0" y="207" fill="#e6edf3" font-size="15" text-anchor="middle">id</text><rect x="168" y="166" width="92" height="50" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2"/><text x="214.0" y="187" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">peça</text><text x="214.0" y="207" fill="#e6edf3" font-size="15" text-anchor="middle">ordem, ?</text><path d="M128 191H160" stroke="#fb8b8b" stroke-width="2.5" stroke-dasharray="5 4"/><path d="M158 185l10 6-10 6z" fill="#fb8b8b"/><text x="274" y="188" fill="#e6edf3" font-size="15" text-anchor="start">falta a peça:</text><text x="274" y="208" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">pode repetir</text><text x="200" y="252" fill="#a9b7c6" font-size="15" text-anchor="middle">a chave da medida precisa alcançar todas</text></svg>
```

O teorema tem três limites que vale dizer em voz alta. Ele fala do que *pode* acontecer: na prática, talvez toda ordem tenha sido paga de uma vez só, e a soma esteja certa hoje. Ele não vê a perda, $m_g = 0$, que depende de toda linha ter par. E acredita na chave que você declarou. Filtros ajudam: `WHERE p.forma = 'pix'` fixa a forma, o que equivale à regra "nada determina `p.forma`", e então a chave de pagamentos passa a ser só a ordem.

O teste é barato porque a pergunta é estreita. Nas hierarquias de dimensões da literatura clássica, em que níveis podem faltar e as regras são mais ricas, decidir se um total pode ser reaproveitado é um problema coNP-completo [@hachicha2013, p. 1]. Isso significa que não se conhece método rápido para todos os casos.

É aqui que as escolas da primeira parte se encontram. Karayannidis decide pelo esquema, em tempo proporcional ao tamanho do encadeamento de consultas, se o grão que sai é o que se queria [@karayannidis2026, p. 4]. Mahran mede nos dados, com os filtros da consulta, se a repetição ocorreu [@mahran2026, p. 4]. A primeira resposta vale para sempre e pode acusar um risco que nunca se realiza. A segunda é exata hoje e pode mudar amanhã. Um processo sério usa as duas: a do esquema quando alguém escreve a consulta, a dos dados toda vez que ela roda.

## Relação de muitos para muitos: ou se reparte, ou se avisa
Há um caso em que nenhum rearranjo de consulta resolve, porque a dificuldade está na pergunta. Uma ordem de 100 reais foi feita por duas mecânicas. Quanto cada uma faturou? Se cada uma recebe 100, a soma por pessoa dá 200. Se alguém recebe 50, foi preciso decidir isso.

O Kimball Group recomenda, para esses casos, uma tabela ponte e adverte que agrupar pela dimensão de vários valores conta demais, a não ser que cada linha da ponte tenha um **peso** de rateio [@kimball166]. A condição que o peso precisa cumprir é exata.

::: lema Rateio que fecha
Seja $w_{ig}$ o peso do fato $i$ no grupo $g$. O total por grupo, somado sobre os grupos, é igual ao total dos fatos para quaisquer valores $x_i$ se e somente se $\sum_g w_{ig} = 1$ para todo fato $i$.
:::
::: demonstracao
$\sum_g \sum_i w_{ig} x_i = \sum_i x_i \sum_g w_{ig}$. Se cada soma interna é 1, o resultado é $\sum_i x_i$. Se para algum $i$ ela não é 1, tome $x_i = 1$ e os outros valores iguais a 0: os dois totais diferem.
:::

A condição inclui o fato sem grupo nenhum, para o qual a soma dos pesos é zero. Ele precisa de um grupo "não informado", ou o total encolhe.

Há ainda os centavos. Repartir 100,00 por três e arredondar dá três parcelas de 33,33, e um centavo some. A saída é repartir em inteiros e distribuir o resto.

```python rodar
def repartir(centavos, partes):
    cota, resto = divmod(centavos, partes)
    return [cota + (i < resto) for i in range(partes)]


ingenua = [round(10000 / 3 / 100, 2)] * 3
print("arredondando:", ingenua, "soma", round(sum(ingenua), 2))
exata = repartir(10000, 3)
print("com o resto:", exata, "soma", sum(exata))
```

Quem recebe o centavo a mais é uma regra arbitrária, e por isso deve ser escrita e repetível: ordene pela identificação da pessoa, nunca pela ordem em que as linhas chegaram.

A outra saída é não repartir. "Ordens em que Ana trabalhou" e "ordens em que Bia trabalhou" são duas perguntas legítimas, cada uma com resposta 100. O erro é somá-las. Um relatório assim deve trazer o total verdadeiro calculado à parte, sem a ponte, e um aviso de que as linhas se sobrepõem. Rateio é uma decisão de negócio disfarçada de coluna. Se ninguém da área sabe dizer de onde veio o peso, prefira o aviso.

## Linhas repetidas também fabricam certeza
Quem usa o resultado da junção em um teste estatístico herda um segundo problema, que não aparece em nenhum total. O erro padrão de uma média diminui com a raiz do número de observações. Se cada observação foi copiada, o programa acredita que há mais evidência do que há.

::: teorema Quanto o erro padrão encolhe
Se cada uma das $n$ observações aparece $m$ vezes, o erro padrão calculado sobre as $mn$ linhas é o erro padrão correto multiplicado por
$$ \sqrt{\frac{n - 1}{mn - 1}} \approx \frac{1}{\sqrt{m}} $$
:::
::: demonstracao
A média não muda. Seja $Q = \sum_i (x_i - \bar{x})^2$. O quadrado do erro padrão correto é $\frac{Q}{n-1} \cdot \frac{1}{n}$. Com as cópias, a soma de quadrados é $mQ$, há $mn$ linhas, e o quadrado do erro padrão é $\frac{mQ}{mn - 1} \cdot \frac{1}{mn} = \frac{Q}{n(mn-1)}$. A razão entre os dois é $\frac{n-1}{mn-1}$. Tire a raiz.
:::

::: experimento Alarmes falsos fabricados por uma junção
Não há efeito nenhum nos dados: são números sorteados com média zero. O teste deveria acusar um efeito em cerca de 5% das vezes.
```python rodar
import random
from math import sqrt
from statistics import mean, stdev


def alarmes(copias, testes=2000, n=30):
    sorteio = random.Random(8)
    falsos = 0
    for _ in range(testes):
        reais = [sorteio.gauss(0, 1) for _ in range(n)]
        linhas = reais * copias
        erro = stdev(linhas) / sqrt(len(linhas))
        falsos += abs(mean(linhas) / erro) > 1.96
    return falsos / testes


for copias in (1, 2, 4, 9):
    print(f"{copias} por linha: {alarmes(copias):.0%} de alarmes")
```
:::

```svg alt="Colunas com a parcela de alarmes falsos: 5% com 1, 18% com 2, 34% com 4, 53% com 9 linhas por observação" legenda="A linha tracejada é a taxa prometida pelo teste. A primeira coluna fica perto dela; as outras mostram quanto a repetição, sozinha, engana."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><text x="12" y="24" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">testes que acusam um efeito inexistente</text><rect x="52" y="193" width="54" height="13" rx="4" fill="#34d399"/><text x="79" y="185" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">5%</text><text x="79" y="227" fill="#e6edf3" font-size="16" text-anchor="middle">1</text><rect x="138" y="159" width="54" height="47" rx="4" fill="#fb8b8b"/><text x="165" y="151" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">18%</text><text x="165" y="227" fill="#e6edf3" font-size="16" text-anchor="middle">2</text><rect x="224" y="118" width="54" height="88" rx="4" fill="#fb8b8b"/><text x="251" y="110" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">34%</text><text x="251" y="227" fill="#e6edf3" font-size="16" text-anchor="middle">4</text><rect x="310" y="68" width="54" height="138" rx="4" fill="#fb8b8b"/><text x="337" y="60" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">53%</text><text x="337" y="227" fill="#e6edf3" font-size="16" text-anchor="middle">9</text><path d="M40 206H390" stroke="#a9b7c6"/><path d="M40 193H390" stroke="#facc15" stroke-width="2" stroke-dasharray="6 5"/><text x="8" y="198" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">5%</text><text x="200" y="250" fill="#a9b7c6" font-size="15" text-anchor="middle">vezes que cada observação foi copiada</text></svg>
```

Com nove itens por pedido, mais da metade dos testes anuncia um efeito que não existe. Com uma linha por observação, a taxa fica perto dos 5% prometidos.

Hurlbert deu nome a isso em ecologia, em 1984: **pseudorreplicação**, tratar como independentes medidas que não são. Ele examinou 176 estudos experimentais e a encontrou em 27% deles, ou em 48% dos que usavam estatística inferencial [@hurlbert1984, p. 187]. O caso dele é o de dez amostras do mesmo lago tratadas como dez lagos. O da junção é mais extremo, porque as cópias são idênticas. A pergunta a fazer é a mesma: quantas unidades independentes existem aqui? É o número de ordens, e não o de linhas.

# quebre
## Um caso público: 1,3 milhão de testes a mais
Em 2020, o governo britânico tinha a meta de cem mil testes de covid por dia. Em carta a uma comissão do Parlamento, no ano seguinte, o presidente da autoridade estatística do país contou depois como a meta foi atingida: somaram-se os testes *enviados* aos testes *concluídos*. Segundo ele, a contagem dupla era previsível e foi enorme: cerca de 1,3 milhão de testes acabaram retirados dos números em agosto [@norgrove2021, p. 2].

Não sabemos que consulta produziu aquele número, e a carta não fala em junção. O caso está aqui pela estrutura, que é a desta aula. Um mesmo teste tinha duas linhas, uma ao sair e outra ao voltar, e a soma tratou as linhas como testes. A carta também mede uma consequência que não cabe em planilha: o dano à confiança no número, que o autor considera talvez o mais importante e que, na avaliação dele, provavelmente continuaria a minar a credibilidade das estatísticas [@norgrove2021, p. 2].

Repare que a palavra "teste" não mudou. Mudou o grão. Quem lia o total não tinha como saber.

## A linha repetida já tinha ido à diretoria
O caso britânico mostra o efeito de longe. De perto, o mesmo defeito tem uma manhã, um telefone e uma assinatura marcada. A cooperativa de fretes, as pessoas e os números desta cena são fictícios.

Heitor, gerente comercial, apresentou à diretoria o faturamento de março: R\$ 1,84 milhão, recorde. Com esse número, Dalva, a diretora, aprovou o aluguel de dois caminhões, e o contrato seria assinado na sexta. Na quarta, Samara foi conferir por que um cliente aparecia dobrado. O frete tinha duas notas fiscais, e a consulta juntava fretes com notas.

```sql rodar
CREATE TABLE fretes AS SELECT * FROM
  (VALUES (1, 9000), (2, 7000), (3, 4000)) AS t(id, valor);
CREATE TABLE notas AS SELECT * FROM
  (VALUES (1, 'A-10'), (1, 'A-11'), (2, 'A-12'), (3, 'A-13'))
    AS t(frete_id, nota);

SELECT sum(f.valor) AS relatado,
       (SELECT sum(valor) FROM fretes) AS certo
FROM fretes AS f JOIN notas AS n ON n.frete_id = f.id;

SELECT f.id, count(*) AS notas,
       (count(*) - 1) * f.valor AS sobra
FROM fretes AS f JOIN notas AS n ON n.frete_id = f.id
GROUP BY f.id, f.valor HAVING count(*) > 1;
```

Na tabela inteira, 46 fretes tinham duas notas, e a sobra era de R\$ 320 mil. Março tinha fechado em R\$ 1,52 milhão: um mês comum. A consulta era de Breno, tinha dois anos e tinha funcionado, porque até fevereiro cada frete saía com uma nota só. A regra fiscal de um cliente mudou, e o grão mudou junto.

Procure o culpado e não vai achar um bom. Breno escreveu algo certo para os dados que existiam. Heitor confiou em um relatório que nunca tinha falhado. Samara, que achou o defeito, tinha aprovado o painel em janeiro. E um recorde é o tipo de notícia que ninguém confere, assunto da cena de [aula:join].

### Quem ouve primeiro, e até que horas
| Caminho | A favor | O preço |
|---|---|---|
| Corrigir no fechamento de abril, com uma nota | um só ajuste, sem alarme | na sexta, a cooperativa assina um contrato apoiada em um número que Samara sabe errado |
| Escrever já para Dalva | é quem decide, e há prazo | Heitor fica sabendo pela diretora que apresentou um dado errado |
| Falar com Heitor agora e avisar que o texto vai a Dalva às 15h | ele chega à conversa sabendo, e o prazo não depende dele | quatro horas em que alguém pode pedir "espera um pouco" |

Samara escolheu a terceira porque a assinatura era na sexta. Se a assinatura fosse ao meio-dia de quarta, a segunda seria a certa.

Heitor pediu mesmo para esperar: "deixa eu entender antes, senão parece que inventei". Era um pedido humano. Ela respondeu: "Às 15h vai o que já sabemos, com o seu nome entre quem conferiu. O que você descobrir depois entra na segunda mensagem". Ele achou duro. Às 14h, foi ele quem mandou a lista dos 46 fretes.

A mensagem para Dalva tinha cinco linhas:

"**O faturamento de março foi R\$ 1,52 milhão, e não 1,84.** A consulta contou duas vezes 46 fretes que saíram com duas notas. Isso começou em março; antes disso, conferi três meses e os totais batem. O contrato dos caminhões, na sexta, usou o número errado: a decisão pode continuar boa, mas a conta precisa ser refeita. Ainda não sei se a comissão de março foi paga sobre ele. Respondo até amanhã às 11h. Samara, com Heitor e Breno."

Dalva adiou a assinatura e alugou um caminhão em vez de dois. A reserva do segundo custou R\$ 6 mil, que não voltaram. A comissão, sim, tinha sido paga a mais para quatro pessoas. Decidir se elas devolvem não era conta de Samara, e ela disse isso: foi para o financeiro e o jurídico.

### Erro e má-fé não custam o mesmo
Karen Hennes, Andrew Leone e Brian Miller estudaram empresas que precisaram refazer balanços já publicados. Separaram os casos de engano dos casos com sinal de intenção. Quando o anúncio saía, as ações caíam 2% nos enganos e 14% nos outros [@hennes2008]. Lemos o resumo.

São investidores diante de empresas dos Estados Unidos, e não uma diretora diante de uma analista. A ponte é nossa, e é modesta: quem ouve uma correção tenta descobrir de qual tipo ela é. Causa, data de início e o que ainda não se sabe são o que permite responder. Um número que muda em silêncio deixa essa pergunta sem resposta, e cada um completa como quiser. Os dois por cento também contam: o engano honesto sai mais barato, e não de graça.

::: exercicio O primeiro parágrafo
Uma rede de cinemas anunciou à diretoria 210 mil ingressos em julho. Você descobriu que quem comprou pipoca junto aparece duas vezes, e que o certo é 176 mil. A diretora fala com o patrocinador amanhã às 9h, e são 16h. Escreva o primeiro parágrafo da mensagem e diga a quem você telefona antes.
:::
::: solucao
Antes, telefone a quem apresentou o número, e diga a hora em que a mensagem sai, por exemplo 16h30. Com a reunião às 9h, não há tarde inteira para esperar.

Uma versão: "Foram **176 mil ingressos em julho, e não 210 mil**. O relatório contou duas vezes quem comprou ingresso e pipoca na mesma compra. O número errado está no material da reunião com o patrocinador, amanhã às 9h; a página corrigida vai em anexo. Ainda não conferi junho, e digo até as 20h se ele também muda."

**Correção, de 0 a 5.** O certo e o errado estão na primeira frase (1). A causa cabe em uma frase, sem nome de culpado (1). Diz qual decisão usa o número, com a hora (1). Diz o que não sabe e quando saberá (1). Quem apresentou é avisado antes, sem poder de segurar a mensagem (1).
:::

**Um degrau acima.** Uma principal põe a conta de sobra, aquela da segunda consulta, como teste que roda antes de o painel atualizar, e pergunta quantos outros relatórios juntam fretes com notas. Uma diretora repara no próprio gesto: aprovou dois caminhões com um mês recorde e uma fonte só. Ela passa a pedir, junto do número que sustenta um contrato, o segundo número que deveria bater com ele. No mesmo dia, agradece a Samara diante de Heitor, e a Heitor diante dos outros.

## Remendos que trocam um erro por outro
O `DISTINCT` da aula é o remendo mais comum. Há uma família deles.

| Remendo | Por que parece funcionar | O que estraga |
|---|---|---|
| `sum(DISTINCT valor)` | o total volta a ter a ordem de grandeza certa | junta entidades diferentes com valor igual |
| `SELECT DISTINCT` no fim | as linhas repetidas somem da tela | não desfaz uma soma que já aconteceu |
| Dividir o total pelo número médio de cópias | acerta no exemplo testado | só vale se toda entidade se repete igual |
| Trocar `sum` por `max` dentro do grupo | acerta com uma ordem por grupo | com duas ordens no grupo, perde uma |
| Numerar as linhas e ficar com a primeira | cada ordem aparece uma vez | descarta peças, e a soma delas passa a errar |
| Trocar `LEFT JOIN` por `JOIN` | "limpa os nulos" | acrescenta a perda à repetição |

O segundo já apareceu em uma ferramenta. Mahran relata um sistema de geração de SQL que detecta muitas linhas repetidas no *resultado* e acrescenta `DISTINCT` à consulta externa. Um total inflado é uma linha só, então passa por essa proteção sem ser notado [@mahran2026, p. 4].

O quarto merece uma frase a mais, porque aparece em código bom. `max(o.mao_de_obra)` agrupado por `o.id` é correto: dentro da ordem, todas as cópias têm o mesmo valor. O erro começa quando alguém muda o agrupamento para cliente e mantém o `max`. A versão segura agrupa duas vezes: primeiro por ordem, com `max` ou `any_value`, e depois por cliente, com `sum`.

## O defeito que troca a ordem da lista
Nem toda repetição termina em um total. Consultas do tipo "os cinco maiores" ordenam por um agregado e cortam. Se o agregado foi inflado, a lista muda, e a coluna que denunciaria o erro talvez nem apareça na tela.

```sql rodar
CREATE TABLE ordens AS SELECT * FROM
  (VALUES (1, 'Ana', 90), (2, 'Bia', 200), (3, 'Caio', 150))
    AS t(id, cliente, mao_de_obra);
CREATE TABLE itens AS SELECT * FROM
  (VALUES (1, 'pneu'), (1, 'freio'), (1, 'cabo'), (2, 'corrente'),
    (3, 'selim'), (3, 'pedal')) AS t(ordem_id, peca);

SELECT o.cliente FROM ordens AS o
JOIN itens AS i ON i.ordem_id = o.id
GROUP BY o.cliente ORDER BY sum(o.mao_de_obra) DESC LIMIT 1;

SELECT cliente FROM ordens
GROUP BY cliente ORDER BY sum(mao_de_obra) DESC LIMIT 1;
```

Bia foi quem mais pagou, 200. A junção põe Caio no topo, com 300, e até Ana passa Bia, com 270. Em uma campanha para os melhores clientes, o prêmio vai para quem trocou mais peças.

## Testes que passam e não provam
A conferência do desafio compara o total antes e depois. Três situações fazem um teste assim passar com o defeito presente.

**Os dados de teste são pequenos demais.** Com uma peça por ordem, a junção é de um para um, e o total bate. Karayannidis insiste nesse ponto: em amostras pequenas e bem-comportadas, o fator de duplicação é um, e o defeito fica invisível [@karayannidis2026, p. 2].

**Os dados de teste são uma amostra.** Esta é a falha menos intuitiva, e tem conta.

::: teorema Amostras escondem duplicatas
Uma tabela tem $d$ chaves repetidas, cada uma com exatamente duas linhas. Tome uma amostra em que cada linha entra com probabilidade $f$, de modo independente. O número esperado de chaves repetidas *visíveis na amostra* é $d f^2$, e a chance de não ver nenhuma é $(1 - f^2)^d$.
:::
::: demonstracao
Uma repetição só é visível se as duas linhas entrarem, o que tem probabilidade $f^2$. Some sobre as $d$ chaves para obter o valor esperado. As chaves envolvem linhas diferentes, então os eventos são independentes, e a chance de falhar em todas é o produto.
:::

Com mil chaves repetidas e uma amostra de 1%, espera-se ver 0,1 repetição, e a chance de não ver nenhuma é de 90%. A amostra que serve para estimar médias é péssima para procurar chaves repetidas, porque a visibilidade cai com o quadrado da fração. Para testar unicidade, amostre **chaves**, e não linhas: sorteie algumas chaves e traga todas as linhas de cada uma. Assim, cada chave repetida sorteada é vista inteira.

**O defeito depende do filtro.** Uma consulta com `WHERE` pode reduzir cada ordem a uma peça hoje e a duas amanhã. O teste precisa rodar com os filtros da consulta, como faz a auditoria de Mahran [@mahran2026, p. 4], e toda vez que o dado mudar. A aula [aula:dbtteste] mostra onde pendurar esse teste.

::: limite O que os números desta aula não dizem
As taxas de gabaritos distorcidos vêm de conjuntos feitos para avaliar tradução de linguagem natural em SQL. Eles não são uma amostra dos relatórios de empresas, e não encontramos nesta busca um estudo que meça a frequência do defeito em relatórios em produção. A maior taxa, de 24%, vem de 92 consultas de um único armazém. Os ganhos de tempo de Yan e Larson são de 1995, em um protótipo. O que não depende de contexto são os teoremas: o fator de cada medida, a condição do rateio e o teste do grão valem em qualquer banco que siga o SQL.
:::

# agora
## Exercícios do básico ao de qualificação
::: exercicio Prever sem rodar
Um curso tem 4 turmas. A turma A tem 2 docentes e 3 horários; a B, 1 e 2; a C, 1 e 1; a D, nenhum docente e 2 horários. Cada turma tem um custo de sala: 50, 40, 30 e 20. Alguém junta turmas, docentes e horários com `JOIN` e soma o custo. Quanto dá? Quanto deveria dar?
:::
::: solucao
As multiplicidades são os produtos: A, $2 \cdot 3 = 6$; B, $1 \cdot 2 = 2$; C, 1; D, $0 \cdot 2 = 0$. A soma é $6 \cdot 50 + 2 \cdot 40 + 30 + 0 = 410$. O certo é $50 + 40 + 30 + 20 = 140$. A turma D some por falta de docente, então a contagem de turmas distintas também acusa: 3 em vez de 4.
:::

::: exercicio Média que sobe, média que desce
Três pedidos têm frete 10, 20 e 30. Dê números de itens, de 1 a 4 por pedido, para que o frete médio depois da junção (a) fique igual ao verdadeiro, com pelo menos um pedido repetido; (b) seja o maior possível. Use a fórmula do desvio.
:::
::: solucao
**(a)** A covariância entre itens e frete precisa ser zero. Com $m = (2, 1, 2)$, a média de $m$ é $5/3$ e a de $mx$ é $(20 + 20 + 60)/3 = 100/3$. Então $\operatorname{cov} = 100/3 - (5/3) \cdot 20 = 0$, e a média continua 20. Qualquer $m$ simétrico em volta do frete do meio serve, e $m$ constante também.

**(b)** A média depois da junção é uma média com pesos $m$. Para subir, dê o maior peso ao maior valor e o menor peso aos outros: $m = (1, 1, 4)$ dá $(10 + 20 + 120)/6 = 25$. Dar peso 2 ao pedido de 20 resultaria em $170/7 \approx 24{,}3$, menos do que 25, porque 20 está abaixo da média atual. Em geral, aumente o peso de um valor só se ele estiver acima da média já obtida.
:::

::: exercicio Escrever o detector
Escreva uma consulta que receba a junção de ordens com itens e devolva uma linha com quatro números: entidades na origem, entidades na junção, maior multiplicidade e sobra em dinheiro. Ela deve denunciar tanto a repetição quanto a perda, mesmo quando os totais se cancelam.
:::
::: solucao
```sql rodar
CREATE TABLE ordens AS SELECT * FROM
  (VALUES (1, 100), (2, 100), (3, 80)) AS t(id, mao_de_obra);
CREATE TABLE itens AS SELECT * FROM
  (VALUES (1, 'pneu'), (1, 'cabo'), (3, 'selim'))
    AS t(ordem_id, peca);

SELECT count(*) AS na_origem,
       count(*) FILTER (vezes > 0) AS na_juncao,
       max(vezes) AS maior_multiplicidade,
       sum((vezes - 1) * mao_de_obra) AS sobra,
       sum(abs(vezes - 1) * mao_de_obra) AS sobra_sem_cancelar
FROM (
  SELECT o.id, o.mao_de_obra, count(i.ordem_id) AS vezes
  FROM ordens AS o LEFT JOIN itens AS i ON i.ordem_id = o.id
  GROUP BY o.id, o.mao_de_obra
);
```
A `sobra` é zero, porque a ordem repetida e a perdida valem 100 cada uma. A quinta coluna toma o módulo antes de somar e mostra 200. Use `count(i.ordem_id)`, e não `count(*)`: para a ordem sem peça, o `LEFT JOIN` devolve uma linha com nulos, e `count(*)` a contaria como presença. A regra de aprovação é: as duas contagens iguais e a maior multiplicidade igual a 1.
:::

::: exercicio O grão com um filtro
Na junção de ordens, itens e pagamentos, a consulta tem `WHERE i.peca = 'pneu' AND p.forma = 'pix'`. A chave de itens é (ordem, peça) e a de pagamentos é (ordem, forma). De quais tabelas as medidas podem ser somadas? E se a chave de itens for só o número da linha do item?
:::
::: solucao
O filtro fixa `i.peca` e `p.forma`, então as duas colunas entram em qualquer fecho, até no do conjunto vazio. O fecho de `o.id` ganha `i.ordem` e `p.ordem` pelas igualdades. Com a peça e a forma já dentro, ele contém as três chaves: a mão de obra pode ser somada. Pelo mesmo raciocínio, `i.ordem` leva a `o.id` e a `p.ordem`, e as medidas dos itens e dos pagamentos também podem.

Se a chave de itens for o número da linha, nada garante que uma ordem tenha um pneu só. O fecho de `o.id` não contém esse número, e a mão de obra pode se repetir. As medidas dos itens continuam seguras, porque o número da linha determina a ordem, que determina o pagamento em pix. As dos pagamentos passam a correr o mesmo risco da mão de obra. Falta aqui a completude: ordens sem pneu ou sem pix somem, e isso o fecho não mostra. Neste caso é o que a pergunta pediu.
:::

::: exercicio Quebrar a soma simétrica
A equipe usa $h(k) = k \bmod 1000$ e $B = 10^6$, com valores até 999.999. Dê o menor número de ordens com que o método falha e calcule o erro. Depois proponha um teste que detecte a falha sem conhecer o total verdadeiro.
:::
::: solucao
Duas ordens são suficientes: as de número 1 e 1.001 têm o mesmo $h$. Se os valores são 30 e 50, a primeira soma tem duas parcelas distintas, $B + 30$ e $B + 50$, e a segunda tem uma só, $B$. A diferença é $2B + 80 - B = 1.000.080$, um erro de um milhão. Se os valores são iguais, 30 e 30, a primeira soma também perde uma parcela, e o resultado é 30 em vez de 60. O mesmo defeito erra para mais ou para menos conforme o dado.

O teste compara duas contagens na própria junção: `count(DISTINCT k)` e `count(DISTINCT h(k))`. Se diferem, houve colisão. Ele custa uma contagem a mais, e é exato para a hipótese do teorema sobre $h$.
:::

::: exercicio Variância sem montar a junção
Queremos a variância do custo dos roteiros da viagem, sem montar os 62.208. O par $(c, s)$ não é suficiente. Acrescente a soma dos quadrados, $q$, e ache a regra do produto de duas triplas, supondo que o custo da linha juntada é a soma dos custos dos dois pedaços. Confira que a regra é distributiva.
:::
::: solucao
Um pedaço tem as linhas de custo $u$, com $c = \sum 1$, $s = \sum u$ e $q = \sum u^2$. O outro tem as de custo $v$, com $c', s', q'$. Cada $u$ encontra cada $v$, e $\sum_{u,v} (u + v)^2 = \sum_{u,v} (u^2 + 2uv + v^2) = c'q + 2ss' + cq'$. A regra é
$$ (c, s, q) \otimes (c', s', q') = (cc',\; cs' + c's,\; cq' + 2ss' + c'q) $$
Cada casa do produto é linear em $(c, s, q)$ quando o outro lado está fixo, e a soma é feita casa a casa. Linearidade é exatamente a lei distributiva. A comutatividade se vê trocando os lados. A associatividade segue do significado: as duas ordens calculam as mesmas três somas sobre as combinações dos três pedaços.

A variância é $q/c - (s/c)^2$. Uma tripla de números em cada cidade substitui a lista de roteiros. Com esta regra e as somas de produtos entre pares de colunas, ajusta-se uma regressão linear.
:::

::: exercicio Nível de qualificação: quando a divisão conserta
Uma consulta sobre a junção $J$ de $P$ com os filhos $S_1, \dots, S_r$ tenta corrigir a soma de uma medida $y$ de $P$ com janelas: soma $y / c$, em que $c$ é o número de linhas de $J$ com o mesmo $p$. Prove que o resultado é exato sobre os pais presentes em $J$, para quaisquer dados. Depois mostre que a mesma ideia falha para a medida $x$ de $S_1$ se $c$ for calculado com `count(DISTINCT ...)` sobre uma coluna de $S_2$ que não seja chave, e diga qual é a condição exata.
:::
::: solucao
**Pai.** Fixe $p$ presente em $J$. Há $c(p) \ge 1$ linhas com esse pai, e em todas $y$ vale $y(p)$. A soma de $y/c$ sobre elas é $c(p) \cdot y(p)/c(p) = y(p)$. Some sobre $p$. Nada foi suposto sobre os filhos, e o argumento vale também com filtros, desde que $c$ seja contado **depois** deles. As contas devem usar decimais exatos ou frações, porque a divisão em ponto flutuante pode deixar um resíduo.

**Filho.** Pelo teorema do abismo, cada filho de $S_1$ aparece $\prod_{j \ge 2} n_j(p)$ vezes. Com $r = 2$, o divisor certo é $n_2(p)$. Contar valores distintos de uma coluna $z$ de $S_2$ dá $n_2(p)$ se e somente se $z$ não tem valores repetidos nem nulos entre os filhos de $p$ em $S_2$. Contraexemplo: dois pagamentos em pix na mesma ordem. `count(DISTINCT forma)` dá 1, cada peça aparece duas vezes, e a soma das peças sai dobrada.

**Condição.** A divisão é exata, para quaisquer valores de $x$, se e somente se, para todo $p$ com filhos nas duas tabelas, $z$ é uma chave de $S_2$ dentro de $p$. A ida é a conta acima. A volta: se para algum $p$ a contagem de distintos é $d \ne n_2(p)$, tome $x = 1$ em um filho de $p$ e 0 nos demais. A soma dá $n_2(p)/d \ne 1$, ou nem existe, se todos os valores de $z$ são nulos e $d = 0$.

A moral é a da aula. Dividir é um conserto que depende de conhecer a chave do lado que multiplica. Quem conhece a chave poderia ter resumido a tabela antes, com menos risco.
:::

## Uma pesquisa de três semanas na sua equipe
A pergunta: *que fração das consultas da nossa equipe soma uma medida em grão errado, e de que tamanho é o erro?* Não encontramos nesta busca uma resposta publicada para relatórios em produção.

1. **População.** Liste as consultas agendadas que alimentam painéis. Sorteie 60. Não escolha as suspeitas: a taxa só vale se a amostra for ao acaso.
2. **Grão declarado.** Para cada medida somada, duas pessoas escrevem, sem conversar, "um valor por ___". Registre em quantas elas discordam. Essa discordância já é um resultado.
3. **Medida.** Para cada soma, calcule a sobra com e sem cancelamento, com os filtros da própria consulta, usando o detector do exercício.
4. **Classificação.** Leque, abismo, ponte, perda ou nenhum. Anote se havia chave declarada e se havia teste de unicidade.
5. **Análise.** Dê a proporção com intervalo de confiança. Com 60 consultas e 6 defeituosas, a proporção de 10% tem intervalo de 95% de aproximadamente 5% a 20%. Diga isso, e não "10%".

As ameaças à validade: quem classifica conhece quem escreveu a consulta, então esconda a autoria; painéis abandonados pesam tanto quanto os lidos, então registre o número de acessos; e uma sobra igual a zero hoje não prova correção, então separe "sem repetição nos dados" de "sem repetição possível pelo esquema".

# lembrar
## O que é prova, o que é medida e o que é escolha
| Afirmação | Tipo | O que a derrubaria |
|---|---|---|
| A soma depois da junção é $\sum_g m_g x_g$ | prova | nada |
| Um agregado de monoide ignora repetição só se for idempotente | prova | nada |
| Contagem, soma e mínimo sobre uma junção em corrente custam a soma dos tamanhos das tabelas | prova | ciclo na consulta, ou agregado que não é de semianel |
| O fecho da chave decide se pode haver repetição | prova | outras regras declaradas, que mudam o fecho |
| 4,2% dos gabaritos do BIRD estão distorcidos | medida, em um conjunto | outro critério para "o que a pergunta queria" |
| Junções que crescem são 16% das junções | medida, em uma nuvem e uma semana | outro conjunto de clientes |
| Some antes de juntar | recomendação | uma linguagem em que a medida já carregue o seu grão |

::: debate Declarar, medir ou mudar a linguagem?
**Declarar.** Karayannidis defende que o grão seja parte do tipo e que o erro seja recusado antes de qualquer execução. O ponto forte é a certeza. O ponto fraco ele mesmo reconhece: o grão é uma declaração sobre o mundo, que não se lê nas colunas [@karayannidis2026, p. 3]. Alguém precisa escrevê-lo, e mantê-lo.

**Medir.** Mahran tira o grão e a multiplicidade dos dados. O ponto forte é funcionar em bancos sem documentação, que são muitos: ele cita 14 projetos públicos em que o grão de 463 de 765 junções é desconhecido para a ferramenta de verificação [@mahran2026, p. 4]. O ponto fraco é que a medida responde sobre hoje.

**Mudar a linguagem.** Hyde e Fremlin propõem que o SQL tenha **medidas**, colunas que sabem se agregar. Uma medida fica presa ao grão da tabela em que foi definida, e juntar outra tabela não a conta em dobro, como costuma acontecer com agregados comuns [@hyde2024, p. 4]. O ponto forte é que a pessoa que consulta não precisa saber nada. O ponto fraco é a adoção: a proposta existe em dois sistemas [@hyde2024, p. 1], e não no padrão que os outros seguem.

As três posições não se excluem. Quem define a medida declara o grão, quem opera mede se ele se mantém, e a linguagem pode tirar de quem consulta a chance de errar. A aula [aula:semantica] trata da primeira parte como trabalho de equipe.
:::

## Perguntas em aberto e como atacá-las
::: aberto Avisar sobre esta consulta, e não sobre a tabela
Dar a um modelo de linguagem o grão de cada tabela reduziu os erros de repetição de 18,4% para cerca de 13% das execuções, e não os eliminou [@mahran2026, p. 1 e 9]. O autor aponta como próximo passo informar o efeito das junções *da própria consulta*, combinando dependências por regras [@mahran2026, p. 11].

*Pergunta:* um aviso calculado para a consulta que a pessoa acabou de escrever reduz o erro mais do que um aviso sobre as tabelas? *Método:* experimento com três grupos, usando o verificador de fecho desta aula para gerar o aviso. *Dado:* consultas de estudantes ou de analistas, com grão conhecido. *Ameaça:* o aviso ensina, e o efeito pode vir do aprendizado; por isso, varie a ordem das tarefas. *O que mudaria a conclusão:* o mesmo ganho com um aviso genérico.
:::

::: aberto Verificar a perda, e não só a repetição
O cálculo do grão decide se pode haver repetição. Karayannidis avisa que a perda de linhas é uma falha dos dados, que a teoria dele localiza e não decide [@karayannidis2026, p. 1 e 4].

*Pergunta:* que parte das perdas pode ser excluída só com chaves estrangeiras obrigatórias? *Método:* estender o fecho com regras de existência, "toda ordem tem ao menos um item", e medir em esquemas reais quantas junções ficam garantidas. *Dado:* esquemas públicos com restrições declaradas. *Ameaça:* bancos analíticos muitas vezes não declaram restrições, e a amostra de esquemas públicos pode ser mais cuidadosa do que a realidade. *O que mudaria a conclusão:* descobrir que a maioria das perdas vem de filtros, e não de falta de par.
:::

::: aberto Quanto do progresso é imitar o gabarito
Mesmo com toda a ajuda, a exatidão geral dos modelos no conjunto real subiu cerca de três pontos, porque muitos erros têm outras causas e porque as dicas do próprio conjunto às vezes mandam contar repetido [@mahran2026, p. 2 e 10]. Jin e colegas mostram que corrigir gabaritos muda a posição de sistemas em até nove lugares [@jin2026, p. 2].

*Pergunta:* quanto do progresso relatado em tradução para SQL é progresso em imitar gabaritos errados? *Método:* reavaliar sistemas antigos e novos em gabaritos corrigidos por auditoria de dados. *Dado:* os conjuntos corrigidos que os dois trabalhos publicaram. *Ameaça:* quem corrige também erra, e usa modelos parecidos com os avaliados. *O que mudaria a conclusão:* a mesma ordem entre sistemas antes e depois da correção.
:::

## Como continuar
Leia nesta ordem. A seção 2 de Mahran, de duas páginas, para a condição e os seis desenhos de armadilha. As cinco primeiras páginas de Simon e colegas, que mostram uma sessão de análise errando de três modos com dados de cidades. O artigo de Yan e Larson, para ver a mesma álgebra a serviço da velocidade, e as cinco primeiras páginas do de Bakibayev e colegas, que a levam ao limite com um exemplo de pizzaria. E o capítulo 3 da tese de Paulley, se você quiser saber o que acontece com o fecho quando entram nulos e junções externas.

Ribeiro, em uma dissertação da UFSCar, segue outro caminho a partir do mesmo obstáculo: em vez de juntar várias tabelas de fatos, propõe uma técnica para procurar padrões nelas em conjunto [@ribeiro2004]. É um lembrete útil. Às vezes a resposta não é uma junção melhor.

Depois volte às suas consultas com uma pergunta só: esta medida tem um valor por quê?
