# ideia
## Agrupar é trocar a pergunta que cada linha responde
Antes do `GROUP BY`, uma linha é uma entrega. Depois, é um bairro. A operação tem duas partes, e separá-las ajuda a prever tudo o que vem a seguir: primeiro **repartir** as linhas, depois **resumir** cada parte.

::: definicao Agrupamento
Seja $R$ uma tabela e $A$ uma ou mais colunas. Duas linhas ficam no mesmo grupo quando têm os mesmos valores em $A$, e aqui dois nulos contam como iguais. Um resumo $f$ recebe o multiconjunto de valores de um grupo e devolve um valor só. O resultado tem uma linha por grupo:

$$ \gamma_{A,f}(R) = \{\, (a,\; f(\text{valores das linhas com } A = a)) \;:\; a \text{ aparece em } R \,\} $$
:::

Como os grupos repartem a tabela, sem sobra e sem repetição, três contas de conferência saem de graça:
- o número de linhas do resultado, sem `HAVING`, é o número de valores diferentes de $A$, contando o nulo como um deles;
- a soma dos `count(*)` dos grupos é o número de linhas da tabela;
- a soma das somas dos grupos é a soma geral.

Na tabela da aula: 3 grupos, $3 + 2 + 1 = 6$ entregas, $15 + 12 + 3 = 30$ kg. Com o `HAVING`, a Serra sai e as contas deixam de fechar. Por isso vale rodar a versão sem `HAVING` antes de confiar na outra.

## O `GROUP BY` nasceu com a linguagem; o `HAVING` veio depois
O artigo de 1974 que apresentou o SQL já tem `GROUP BY`. Os autores contam que esse jeito de juntar linhas aparecia muito nas perguntas das pessoas, e por isso ganhou uma escrita própria. A regra que gerou o erro desta aula também já está lá: uma coluna fora do agrupamento só pode aparecer dentro de um resumo [@chamberlin1974, p. 258].

A diferença é o filtro. No exemplo deles, a condição sobre a contagem vinha em um `WHERE` escrito **depois** do `GROUP BY`. Em 1976, a gramática do System R já separa os dois, com o nome `HAVING` [@astrahan1976, p. 131]. Shute e colegas veem nisso um remendo: a mesma operação, filtrar, ganhou palavras diferentes conforme o momento em que acontece [@shute2024, p. 4052]. A crítica ajuda a aprender. `WHERE` e `HAVING` são o mesmo gesto sobre tabelas diferentes: uma de entregas, outra de bairros.

## Três famílias de resumo, e a família decide o que se pode reaproveitar
Você tem a soma de cada dia e quer a do mês: some as somas. Tem a mediana de cada dia e quer a do mês: não há como. Gray e colegas organizaram essa diferença em três famílias [@gray1997, p. 13 da versão aberta].

::: definicao Resumo distributivo, algébrico e holístico
Parta os dados em pedaços quaisquer.
- **Distributivo:** o resumo do todo sai dos resumos dos pedaços. `sum`, `min`, `max` e `count`, em que as contagens são somadas.
- **Algébrico:** sai de uma quantidade fixa de números guardados por pedaço. `avg` precisa de dois, a soma e a contagem.
- **Holístico:** nenhuma quantidade fixa de números por pedaço é suficiente em geral. `median` e `count(DISTINCT ...)`.
:::

```svg alt="Três faixas. Na distributiva, somas 15 e 20 viram 35. Na algébrica, pares de soma e contagem viram 35 dividido por 4. Na holística, 3 pessoas e 1 pessoa não dizem quantas são ao todo" legenda="Em cada faixa, as caixas azuis são o que cada arquivo guardou. À direita, o que se consegue juntando só elas."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><rect x="10" y="14" width="380" height="84" rx="10" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="24" y="40" fill="#34d399" font-size="16" text-anchor="start" font-weight="700">Distributivo</text><text x="376" y="40" fill="#a9b7c6" font-size="15" text-anchor="end">sum, min, max</text><rect x="24" y="54" width="106" height="32" rx="7" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="77" y="76" fill="#e6edf3" font-size="15" text-anchor="middle">soma 15</text><rect x="142" y="54" width="106" height="32" rx="7" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="195" y="76" fill="#e6edf3" font-size="15" text-anchor="middle">soma 20</text><path d="M254 70H278" stroke="#a9b7c6" stroke-width="2.5"/><path d="M276 64l10 6-10 6z" fill="#a9b7c6"/><text x="334" y="76" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">soma 35</text><rect x="10" y="110" width="380" height="84" rx="10" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="24" y="136" fill="#facc15" font-size="16" text-anchor="start" font-weight="700">Algébrico</text><text x="376" y="136" fill="#a9b7c6" font-size="15" text-anchor="end">avg</text><rect x="24" y="150" width="106" height="32" rx="7" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="77" y="172" fill="#e6edf3" font-size="15" text-anchor="middle">15 e 3</text><rect x="142" y="150" width="106" height="32" rx="7" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="195" y="172" fill="#e6edf3" font-size="15" text-anchor="middle">20 e 1</text><path d="M254 166H278" stroke="#a9b7c6" stroke-width="2.5"/><path d="M276 160l10 6-10 6z" fill="#a9b7c6"/><text x="334" y="172" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">35 / 4</text><rect x="10" y="206" width="380" height="84" rx="10" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="24" y="232" fill="#fb8b8b" font-size="16" text-anchor="start" font-weight="700">Holístico</text><text x="376" y="232" fill="#a9b7c6" font-size="15" text-anchor="end">mediana, distintos</text><rect x="24" y="246" width="106" height="32" rx="7" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="77" y="268" fill="#e6edf3" font-size="15" text-anchor="middle">3 pessoas</text><rect x="142" y="246" width="106" height="32" rx="7" fill="#0f1419" stroke="#6aaeff" stroke-width="2"/><text x="195" y="268" fill="#e6edf3" font-size="15" text-anchor="middle">1 pessoa</text><path d="M254 262H278" stroke="#a9b7c6" stroke-width="2.5"/><path d="M276 256l10 6-10 6z" fill="#a9b7c6"/><text x="334" y="268" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">não dá</text></svg>
```

A média é o caso traiçoeiro. Ela **parece** distributiva, e muita planilha tira a média das médias. O que se pode juntar são a soma e a contagem. Quem guarda só a média jogou fora metade do que precisava.

::: experimento O que dá para juntar e o que não dá
As entregas de uma semana estão em dois arquivos. A última coluna de cada linha usa só os resumos dos arquivos.
```sql rodar
CREATE TABLE e (arquivo INTEGER, doador VARCHAR, kg INTEGER);
INSERT INTO e VALUES (1, 'Ana', 10), (1, 'Bia', 2),
  (1, 'Caio', 3),  (2, 'Ana', 20);

WITH p AS (SELECT arquivo, sum(kg) AS s, count(*) AS n,
                  avg(kg) AS media,
                  count(DISTINCT doador) AS pessoas
           FROM e GROUP BY arquivo)
SELECT 'soma' AS resumo, (SELECT sum(kg) FROM e) AS certo,
       sum(s) AS juntando FROM p
UNION ALL SELECT 'media das medias', (SELECT avg(kg) FROM e),
  avg(media) FROM p
UNION ALL SELECT 'soma / contagem', (SELECT avg(kg) FROM e),
  sum(s) / sum(n) FROM p
UNION ALL SELECT 'pessoas',
  (SELECT count(DISTINCT doador) FROM e), sum(pessoas) FROM p;
```
:::

A média das médias dá 12,5 quando a verdadeira é 8,75. Ana foi contada duas vezes no total de pessoas. As duas contas rodam sem reclamar.

## Vizinhos do agrupamento
| Vizinho | Em que difere |
|---|---|
| Resumo sem `GROUP BY` | a tabela inteira é um grupo só, e sai sempre uma linha, mesmo com a tabela vazia |
| `DISTINCT` | reparte e não resume: é um `GROUP BY` sem funções |
| Função de janela | resume e **não** junta: cada linha continua lá, com o total ao lado; veja [aula:janela] |
| `ORDER BY` | põe iguais lado a lado e não junta nada |
| Tabela cruzada | é o agrupamento por duas colunas, com uma delas virada para o lado |

A primeira linha esconde um caso que quebra programas. Sobre uma tabela vazia, `SELECT count(*), sum(kg)` devolve uma linha, com zero e nulo. Com `GROUP BY bairro`, a mesma consulta devolve nenhuma linha: sem dados, não há bairros. A documentação do DuckDB registra que só o `count` dá zero em um grupo vazio; os outros dão nulo [@duckagg].

# imagine
## Os caixotes acertam na separação e escondem o que se perde
A cena dos caixotes acerta no ponto central: depois de separar, a pergunta é sobre o caixote. Acerta também na sacola sem peso, que conta como sacola e não entra na soma.

Ela esconde três coisas:
- **O caixote guarda as sacolas; o resultado da consulta, não.** Depois do resumo, as entregas não estão mais ali. Quem recebe só os totais não consegue refazer a conta de outro jeito.
- **Só existe caixote para quem mandou sacola.** Um bairro sem nenhuma entrega não aparece com zero. Ele não aparece.
- **Os caixotes não têm o mesmo tamanho.** Comparar a média de um caixote com 3 sacolas e a de outro com 3.000 trata como iguais duas medidas de confiança muito diferente.

Cada um desses pontos volta mais adiante como um erro real.

# preveja
## A mensagem do `GROUP BY` está entre as mais comuns
Se a sua previsão foi 1 ou 2, você contou grupos ou pessoas. É a dúvida certa: `count` muda de sentido conforme o que está dentro dos parênteses.

Neumann e Leis reuniram consultas enviadas a um site usado sobretudo por estudantes. Entre 50.683 que deram erro, 9% paravam na mensagem de que a coluna precisa aparecer no `GROUP BY`. Era a terceira mais frequente. Outros 1,9% punham o resumo em um lugar proibido, como o `WHERE` [@neumann2024, tabela 1 e p. 3]. O dado é de quem estudava para uma prova em 2019, e só enxerga erros que o banco recusa. Os que ele aceita, como a média das médias, ficam de fora.

Há um segundo tipo de surpresa. Na pesquisa de Toussaint e colegas sobre nulos, agrupar por uma coluna com nulos vindos de uma junção externa foi o ponto de maior discordância: 63,2% prefeririam outro resultado [@toussaint2022, p. 2621]. O SQL junta todos os nulos em um grupo só, embora diga que `NULL = NULL` não é verdadeiro. A aula [aula:null] explica as quatro regras.

::: experimento Cinco contagens sobre as mesmas seis entregas
Escreva cinco números antes de rodar.
```sql rodar
CREATE TABLE doacoes (bairro VARCHAR, doador VARCHAR, kg INTEGER);
INSERT INTO doacoes VALUES
  ('Centro', 'Ana', 10), ('Centro', 'Bia', NULL),
  ('Centro', 'Ana', 5),
  ('Lago', 'Caio', 8), ('Lago', 'Davi', 4), ('Serra', 'Eva', 3);

SELECT count(*) AS linhas, count(kg) AS pesadas,
       count(DISTINCT doador) AS pessoas,
       count(DISTINCT bairro) AS bairros,
       count(kg > 5) AS armadilha
FROM doacoes;
```
:::

A última coluna pega muita gente. `kg > 5` é verdadeiro, falso ou nulo, e `count` conta tudo o que não é nulo, inclusive os falsos. Para contar as sacolas acima de 5 kg, escreva `count(*) FILTER (WHERE kg > 5)`.

## Quatro apostas que rodam e erram
| Aposta | O que acontece | Regra |
|---|---|---|
| a média das médias é a média | só quando os grupos têm o mesmo tamanho, ou por coincidência | `avg` é algébrica, não distributiva |
| somar os distintos dá o total de distintos | conta duas vezes quem aparece em dois grupos | `count(DISTINCT)` é holística |
| bairro sem entrega aparece com 0 | não aparece | só existe grupo com linha |
| `HAVING` e `WHERE` são trocáveis | só para condições sobre as colunas do grupo | um filtra linhas, o outro filtra grupos |

# rodar
## O banco não separa as linhas em caixotes: ele mantém um placar
A palavra "agrupar" sugere juntar as linhas iguais e só depois somar. Na prática, o jeito mais usado lê cada linha uma vez e atualiza um placar: uma **tabela de dispersão**, em que cada chave de grupo leva direto ao seu acumulado. Para `sum` e `count`, o placar guarda dois números por grupo. As linhas passam e são esquecidas.

A consequência é um modelo de custo simples: o trabalho cresce com o número de **linhas**, e a memória cresce com o número de **grupos**. Agrupar um bilhão de vendas por estado cabe em poucos kilobytes. Agrupar por número da venda exige guardar um bilhão de entradas.

A alternativa é ordenar pela chave. Com as linhas em ordem, os grupos chegam inteiros, um depois do outro, e só é preciso lembrar do grupo atual. Do, Graefe e Naughton resumem a escolha: dispersão é ideal quando o resultado cabe na memória; ordenar compensa quando entrada e saída são grandes e a ordem ainda será usada. Eles propõem um algoritmo por ordenação que afirmam nunca ser pior que os dois tradicionais, em uso no Google [@do2020, p. 1].

## Quando a memória acaba, alguns bancos caem de um penhasco
Se os grupos não cabem, o banco precisa usar o disco. Kuiper, Boncz e Mühleisen mostram que muitos sistemas analíticos abortam a consulta ou trocam para um método bem mais lento, e uma linha a mais pode ser a diferença. O trabalho deles, no DuckDB, faz o desempenho piorar aos poucos, com o mesmo algoritmo dentro e fora da memória [@kuiper2024, p. 1 e 2]. A tese de Kuiper, de 2026, estende a ideia a ordenações e junções [@kuiper2026].

A lição para quem escreve consultas vem antes do banco: conte os grupos. `SELECT count(DISTINCT chave)` diz o tamanho do placar. Se ele for quase igual ao número de linhas, o agrupamento não está resumindo nada, e talvez a pergunta esteja errada.

## Resumir por partes: quanto se poupa antes de viajar
Com várias máquinas, ou vários núcleos, cada um faz um placar parcial do seu pedaço, e os placares são juntados. É aqui que as famílias de Gray viram dinheiro: resumos distributivos e algébricos permitem mandar o placar em vez das linhas.

::: teorema Linhas que sobram depois do resumo parcial
Se cada uma das $m$ linhas de uma máquina tem uma chave sorteada por igual entre $G$ grupos, de forma independente, o número esperado de linhas do placar parcial é

$$ G\left(1 - \left(1 - \frac{1}{G}\right)^{m}\right) $$
:::
::: demonstracao
Um grupo dado **não** aparece em nenhuma das $m$ linhas com probabilidade $(1 - 1/G)^m$. Ele aparece com a probabilidade complementar. O número de grupos que aparecem é a soma, sobre os $G$ grupos, de indicadores que valem 1 com essa probabilidade. A esperança da soma é a soma das esperanças.
:::

::: experimento Quando vale a pena resumir antes
Uma máquina com 100 mil linhas, para quatro quantidades de grupos. A última coluna diz que parte das linhas ainda precisa viajar.
```python rodar
import random


def parcial(m, grupos, semente=1):
    r = random.Random(semente)
    return len({r.randrange(grupos) for _ in range(m)})


def formula(m, g):
    return g * (1 - (1 - 1 / g) ** m)


m = 100_000
for g in (27, 5_000, 100_000, 10_000_000):
    n = parcial(m, g)
    print(f"{g:>10} grupos: medido {n:>6}", f"formula {formula(m, g):>9.1f} viaja {n / m:.2%}")
```
:::

```svg alt="Barras para quatro quantidades de grupos: com 27 grupos viaja 0,03 por cento das linhas; com 5 mil, 5; com 100 mil, 63; com 10 milhões, 99,5" legenda="Cada barra parte das mesmas 100 mil linhas. O azul é o que resta mandar depois do placar parcial: a poupança some quando há tantos grupos quanto linhas."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><text x="112" y="62" fill="#e6edf3" font-size="15" text-anchor="end">27</text><rect x="122" y="44" width="190" height="26" rx="5" fill="#17202c" stroke="#33445a"/><rect x="122" y="44" width="2" height="26" rx="4" fill="#6aaeff"/><text x="320" y="62" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">0,03%</text><text x="112" y="104" fill="#e6edf3" font-size="15" text-anchor="end">5 mil</text><rect x="122" y="86" width="190" height="26" rx="5" fill="#17202c" stroke="#33445a"/><rect x="122" y="86" width="9" height="26" rx="4" fill="#6aaeff"/><text x="320" y="104" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">5%</text><text x="112" y="146" fill="#e6edf3" font-size="15" text-anchor="end">100 mil</text><rect x="122" y="128" width="190" height="26" rx="5" fill="#17202c" stroke="#33445a"/><rect x="122" y="128" width="120" height="26" rx="4" fill="#6aaeff"/><text x="320" y="146" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">63%</text><text x="112" y="188" fill="#e6edf3" font-size="15" text-anchor="end">10 milhões</text><rect x="122" y="170" width="190" height="26" rx="5" fill="#17202c" stroke="#33445a"/><rect x="122" y="170" width="189" height="26" rx="4" fill="#6aaeff"/><text x="320" y="188" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">99,5%</text><text x="112" y="28" fill="#a9b7c6" font-size="15" text-anchor="end">grupos</text><text x="217" y="28" fill="#a9b7c6" font-size="15" text-anchor="middle">linhas que ainda viajam</text></svg>
```

Com 27 grupos, viajam 27 linhas em vez de 100 mil. Com dez milhões, viaja quase tudo, e o placar parcial só custou trabalho. A hipótese do sorteio igual é pessimista em um sentido: se poucas chaves concentram as linhas, o resumo parcial poupa mais.

O que os sistemas fazem hoje é partir as chaves entre os núcleos, depois de um resumo parcial. Xue e Marcus questionaram o costume em 2025. Com uma tabela única, partilhada por todos os núcleos e desenhada só para agrupar, igualaram ou superaram o método dominante na maior parte dos testes. A exceção foi o caso de muitos grupos com algumas chaves muito repetidas e muitos núcleos [@xue2025, p. 1 e 9]. Os próprios autores avisam que não mostram um vencedor. Os dados eram sintéticos.

# linhas
## Linha 1: quando uma coluna solta é permitida
O banco recusou `doador` porque o grupo do Centro tem dois nomes. E se a coluna tivesse sempre um valor só por grupo? A ideia tem nome: $B$ **depende funcionalmente** de $A$ quando duas linhas com o mesmo $A$ têm sempre o mesmo $B$. O número do pedido determina a data do pedido.

::: teorema Uma coluna sem resumo é bem definida só com dependência
O valor de $B$ no resultado de `GROUP BY A` é único, em todos os grupos, se, e só se, $B$ depende funcionalmente de $A$ na tabela.
:::
::: demonstracao
Um grupo é o conjunto das linhas com um dado valor de $A$. Se $B$ depende de $A$, todas elas têm o mesmo $B$, e o valor é um só. Se não depende, existem duas linhas com o mesmo $A$ e valores diferentes de $B$. Elas estão no mesmo grupo, que então tem pelo menos dois candidatos.
:::

Cada banco lida com isso à sua maneira:
- O PostgreSQL aceita a coluna solta quando o grupo é a chave primária da tabela, porque aí a dependência está garantida pelo esquema [@pggroup, seção 7.2.3].
- O SQLite não faz a verificação e mostra o valor de uma linha escolhida arbitrariamente, com um caso especial para `min` e `max` [@sqlitequirks, seção 6].
- O DuckDB recusa, como você viu.

Se você quer **um** nome qualquer, diga isso com `any_value(doador)`. Se quer o nome de quem deu a maior sacola, use `arg_max(doador, kg)`. As duas formas contam a intenção a quem lê.

```sql rodar
CREATE TABLE doacoes (bairro VARCHAR, doador VARCHAR, kg INTEGER);
INSERT INTO doacoes VALUES
  ('Centro', 'Ana', 10), ('Centro', 'Bia', NULL),
  ('Centro', 'Ana', 5),
  ('Lago', 'Caio', 8), ('Lago', 'Davi', 4), ('Serra', 'Eva', 3);

SELECT bairro, arg_max(doador, kg) AS maior_sacola_de,
       max(kg) AS kg
FROM doacoes GROUP BY bairro ORDER BY bairro;
```

## Linha 3: por que contar diferentes é caro
`count(*)` precisa de um número por grupo. `count(DISTINCT doador)` precisa lembrar de todo mundo que já passou. Não é falta de esperteza do banco.

::: teorema Contar distintos com exatidão exige memória proporcional
Seja um programa sem sorteio que lê uma sequência uma vez, com valores tirados de um conjunto de $n$ possíveis, e sempre acerta quantos valores diferentes viu. Ele precisa de pelo menos $n$ bits de memória.
:::
::: demonstracao
Há $2^n$ subconjuntos dos $n$ valores. Suponha que a memória tenha menos de $n$ bits, e portanto menos de $2^n$ estados. Então dois subconjuntos diferentes, $S$ e $T$, lidos um elemento de cada vez, deixam o programa no mesmo estado. Como a resposta sai do estado, ela é igual para os dois, e $|S| = |T|$. Sendo diferentes e do mesmo tamanho, existe $x$ em $S$ que não está em $T$. Faça o programa ler $x$ em seguida, nos dois casos. Ele parte do mesmo estado, lê o mesmo valor e termina no mesmo estado, com a mesma resposta. Mas as respostas certas são $|S|$ e $|T| + 1$, que são diferentes. O programa erra em um dos casos.
:::

Alon, Matias e Szegedy provaram algo mais forte: mesmo uma aproximação razoável exige memória proporcional se o programa não puder sortear. Com sorteio **e** aproximação juntos, a memória cai para a ordem do logaritmo de $n$ [@alon1999, p. 15 e 16 da versão aberta]. São precisas as duas concessões.

A ideia que explora isso cabe em uma frase. Passe cada valor por uma função que o espalha entre 0 e 1 como se fosse sorteado; repetidos caem no mesmo ponto. Quanto mais valores diferentes, mais perto de zero fica o menor deles.

::: lema O menor de n pontos sorteados
Se $n$ pontos são sorteados por igual entre 0 e 1, de forma independente, o menor vale em média $1/(n+1)$.
:::
::: demonstracao
O menor passa de $x$ quando todos passam, o que tem probabilidade $(1-x)^n$. A média de uma quantidade não negativa é a integral da probabilidade de ela passar de $x$: $\int_0^1 (1-x)^n\,dx = 1/(n+1)$.
:::

Um ponto só varia demais. Guardando os $k$ menores, a posição do maior deles dá uma estimativa mais firme: $(k-1)/x_{(k)}$.

::: experimento Estimar 50 mil com poucos números guardados
São 200 mil linhas com 50 mil valores diferentes. O programa guarda só os $k$ menores pontos.
```python rodar
import hashlib
import heapq


def ponto(valor):
    b = hashlib.sha256(str(valor).encode()).digest()[:8]
    return int.from_bytes(b, "big") / 2**64


def estimar(valores, k):
    menores = heapq.nsmallest(k, {ponto(v) for v in valores})
    return round((k - 1) / menores[-1])


for k in (16, 256, 1024):
    e = estimar((i % 50_000 for i in range(200_000)), k)
    print(f"k = {k:>4}: {e} ({e / 50_000 - 1:+.1%})")
```
O conjunto dentro de `estimar` guarda tudo, para o código ficar curto. Uma versão de verdade mantém só os $k$ menores enquanto lê.
:::

Uma única rodada não mostra a precisão. O erro típico deste método é perto de $1/\sqrt{k}$ [@heule2013, p. 1]: 25% para 16 pontos, 6% para 256 e 3% para 1.024. O resultado com 16 foi sorte, e o com 256 foi um pouco pior que o típico. Um método mais econômico, o HyperLogLog, trabalha com padrões de bits em vez do menor ponto. Seu erro típico é de cerca de $1{,}04/\sqrt{m}$ com $m$ registros, e 1,5 kB já dão perto de 2% para mais de um bilhão de valores [@flajolet2007, p. 127]. E ele resolve o problema das famílias: dois registros de HyperLogLog se juntam pelo máximo, posição a posição. A **aproximação** da contagem distinta é reaproveitável, embora a contagem exata não seja.

### Repartir duas vezes evita guardar conjuntos
Dentro do banco, contar distintos por grupo costuma ser reescrito como dois agrupamentos: um que elimina repetições e outro que conta.

```sql rodar
CREATE TABLE doacoes (bairro VARCHAR, doador VARCHAR);
INSERT INTO doacoes VALUES ('Centro', 'Ana'), ('Centro', 'Bia'),
  ('Centro', 'Ana'), ('Lago', 'Caio'), ('Lago', 'Davi');

SELECT bairro, count(DISTINCT doador) AS direto
FROM doacoes GROUP BY bairro ORDER BY bairro;

SELECT bairro, count(doador) AS em_duas_etapas
FROM (SELECT bairro, doador FROM doacoes GROUP BY bairro, doador)
GROUP BY bairro ORDER BY bairro;
```

As duas formas coincidem porque o primeiro agrupamento deixa cada par de bairro e pessoa uma vez só. A segunda etapa conta com `count(doador)`, e não com `count(*)`, para que um doador nulo continue fora, como em `count(DISTINCT)`. A reescrita divide bem entre máquinas: os pares iguais vão para o mesmo lugar, e a etapa final é distributiva. A memória não some, muda de forma: agora são muitos grupos pequenos, que podem ir para o disco.

## Linha 4: a soma pode mudar com a ordem das linhas
Para inteiros, somar em qualquer ordem dá o mesmo. Para números de ponto flutuante, não, porque cada soma é arredondada.

```sql rodar
SELECT sum(x) AS uma_ordem
FROM (VALUES (1, 1e16::DOUBLE), (2, 1.0), (3, -1e16)) AS t(i, x);

SELECT sum(x) AS outra_ordem
FROM (VALUES (1, 1e16::DOUBLE), (2, -1e16), (3, 1.0)) AS t(i, x);
```

Os mesmos três números, dois totais. Com vários núcleos, a ordem da soma pode mudar entre execuções. Müller e colegas mostram o caso em um banco conhecido, em que alterar uma coluna sem relação com a soma mudou o resultado, e lembram que um `HAVING` com limite pode então incluir ou excluir um grupo sem motivo visível. A solução deles garante o mesmo total, bit a bit, com custo de 2,7% na consulta inteira nos testes, embora o agrupamento sozinho fique cerca de duas vezes mais lento [@muller2018, p. 1 e 2].

Para dinheiro, a saída é outra: use `DECIMAL`, que soma centavos inteiros. O ponto flutuante serve a medidas, em que o último algarismo já não tinha sentido.

## Apagar uma linha separa a soma do máximo
Guardar resumos prontos e atualizá-los é mais barato do que recalcular tudo. Para linhas que **chegam**, `sum`, `count` e `max` são iguais: compare com o guardado e ajuste. Para linhas que **saem**, não.

::: teorema O máximo guardado não resiste a uma exclusão
Existe forma de atualizar `sum` e `count` de um grupo após uma exclusão conhecendo só o resumo guardado e o valor excluído. Para `max`, não existe.
:::
::: demonstracao
Se o resumo é $(s, n)$ e sai um valor $v$ não nulo, o novo resumo é $(s - v, n - 1)$. Para `max`, tome os grupos $\{5, 9\}$ e $\{7, 9\}$. Os dois guardam 9. Exclua o 9 dos dois. As respostas certas são 5 e 7, mas quem só conhece "o máximo era 9" e "saiu um 9" vê a mesma situação nos dois casos, e só pode dar uma resposta.
:::

Gray e colegas já descreviam `max` assim: tranquilo para consultar e inserir, e holístico para excluir [@gray1997, p. 15 da versão aberta]. A classe de um resumo depende da operação, e não só da função. Quem recebe correções e cancelamentos, como em [aula:cdc], precisa pensar nisso antes de guardar um "maior valor do mês". O ponto flutuante atrapalha até a soma: subtrair o que foi somado nem sempre volta ao número de antes.

## Linhas 5 a 7: o que `WHERE` pode fazer no lugar do `HAVING`
O `WHERE` descarta linhas antes de montar o placar. O `HAVING` descarta grupos com o placar pronto. Quando os dois são possíveis, o primeiro poupa trabalho.

::: teorema Uma condição sobre a chave pode descer
Se a condição $p$ usa só as colunas de agrupamento $A$, filtrar os grupos por $p$ depois dá o mesmo que filtrar as linhas por $p$ antes.
:::
::: demonstracao
Todas as linhas de um grupo têm o mesmo valor de $A$. Então $p$ dá o mesmo resultado em todas elas e na linha do grupo. Filtrar antes mantém o grupo inteiro, quando $p$ é verdadeira, ou o remove inteiro. Os grupos mantidos têm exatamente as mesmas linhas, e portanto os mesmos resumos.
:::

Com `sum(kg) > 5` não há como descer: nenhuma linha sozinha sabe a soma do bairro. E o par `WHERE kg > 5` e `HAVING sum(kg) > 5` responde a duas perguntas. A primeira joga fora sacolas pequenas; a segunda, bairros com pouco peso. No Lago, as sacolas de 8 e 4 somam 12. Com o `WHERE`, sobraria só a de 8.

## Quando a média das médias acerta
Agora dá para dizer exatamente o tamanho do erro.

::: teorema Média das médias e média geral
Sejam $K$ grupos, com $n_g$ valores e média $m_g$ cada um. Escreva $\bar{n}$ e $\bar{m}$ para as médias simples dos $n_g$ e dos $m_g$. Então

$$ \underbrace{\frac{\sum_g n_g m_g}{\sum_g n_g}}_{\text{média geral}} = \bar{m} + \frac{\operatorname{Cov}(n, m)}{\bar{n}} $$

com a covariância calculada entre os $K$ grupos, dividindo por $K$.
:::
::: demonstracao
Divida numerador e denominador por $K$. O denominador vira $\bar{n}$. O numerador vira a média dos produtos $n_g m_g$, que é $\bar{n}\,\bar{m} + \operatorname{Cov}(n, m)$, pela definição de covariância. Dividindo por $\bar{n}$, sai o resultado.
:::

As duas médias coincidem quando o tamanho do grupo não tem relação com a média dele. Tamanhos iguais são um caso. Se os bairros maiores doam sacolas mais leves, a média das médias exagera. É a mesma conta do viés de quem falta, em [aula:null], com o tamanho do grupo no papel da presença.

Nenhuma das duas é "a errada" por natureza. "Quanto pesa, em média, uma sacola?" pede a geral. "Como é, em média, um bairro?" pede a das médias, e nela a Serra vale tanto quanto o Centro. O erro é responder a uma com a outra.

## O que o agrupamento não alcança
Com agrupamento e contas, o SQL responde coisas que a álgebra relacional pura não consegue, como "quais bairros têm mais entregas do que a média". Ainda assim há perguntas fora do alcance. "De que estações se chega à Central, com qualquer número de baldeações?" é uma delas. Libkin reuniu os resultados sobre esse limite: sob hipóteses naturais, nenhuma função de resumo e nenhuma conta aritmética acrescentada resolve perguntas de alcance como essa. E, relaxando um pouco as hipóteses, provar o limite fica tão difícil quanto questões abertas antigas da complexidade computacional [@libkin2001, p. 1]. Por isso o SQL ganhou a consulta recursiva, que não é objeto desta aula.

## O grupo que não existe
Se ninguém entregou nada no bairro Porto, ele não está no resultado. Um gráfico feito dali some com o bairro, em vez de mostrar zero. O conserto é partir da lista completa de bairros e juntar as entregas a ela.

```sql rodar
CREATE TABLE bairros (nome VARCHAR);
INSERT INTO bairros VALUES ('Lago'), ('Porto');
CREATE TABLE doacoes (bairro VARCHAR, kg INTEGER);
INSERT INTO doacoes VALUES ('Lago', 8), ('Lago', 4);

SELECT b.nome, count(d.bairro) AS entregas,
       count(*) AS engano, coalesce(sum(d.kg), 0) AS kg
FROM bairros b LEFT JOIN doacoes d ON d.bairro = b.nome
GROUP BY b.nome ORDER BY b.nome;
```

A coluna `engano` mostra o cuidado final: a junção cria uma linha vazia para o Porto, e `count(*)` a conta como entrega. Conte uma coluna da tabela das entregas. Aqui o `coalesce` é honesto, porque ausência de entregas quer mesmo dizer zero quilos entregues. O mesmo vale para dias sem venda em uma série por data: comece por um calendário.

# quebre
## O resumo certo da tabela errada
A mensagem sobre `doador` é o erro bom: ele para a consulta. O pior vem de antes. Se uma junção duplicou as entregas, o `GROUP BY` soma as cópias sem saber. Esse defeito tem uma aula própria, [aula:joindup]. A defesa daqui é a conta de conferência: compare a soma geral com a da tabela original.

Outro engano comum é somar o que não se soma. O saldo de estoque de segunda mais o de terça não é nada. Simon e colegas dão o exemplo da população: dá para somar cidades de um mesmo ano, e não dá para somar anos de uma mesma cidade. Taxas, como a de desemprego, não se somam em direção nenhuma. Eles chamam de problema de **sumarização** esse descompasso entre a medida e a coluna do agrupamento, e propõem que as ferramentas o detectem com propriedades declaradas por coluna [@simon2021, p. 1 a 3]. Enquanto a sua não faz isso, escreva ao lado de cada medida em que direções ela pode ser somada. A aula [aula:fato] classifica as medidas por esse critério.

## Três áreas contam "aluno ativo" e as três acertam
Um resumo pode estar certo, sobre a tabela certa, e ainda assim começar uma briga. O que a provoca é a palavra que dá nome à coluna. A rede de academias, as pessoas e os números desta cena são fictícios.

Leandro, que dirige a rede, perguntou em uma reunião: "quantos alunos ativos temos?". Quitéria, do marketing, disse 9.400. Abel, do financeiro, 7.100. Noêmia, que organiza as aulas, 5.200. Houve um silêncio, e depois cada um explicou por que o dos outros estava errado.

O recorte abaixo tem oito alunos e a mesma forma. Bento treina em duas unidades.

```sql rodar
CREATE TABLE alunos (nome VARCHAR, pagou_no_mes BOOLEAN);
INSERT INTO alunos VALUES ('Alba', true), ('Bento', true),
  ('Cira', true), ('Dário', true), ('Elza', true),
  ('Fábio', false), ('Gal', false), ('Hugo', false);
CREATE TABLE visitas (nome VARCHAR, unidade VARCHAR);
INSERT INTO visitas VALUES ('Alba', 'Norte'), ('Alba', 'Norte'),
  ('Bento', 'Norte'), ('Bento', 'Sul'), ('Fábio', 'Sul');

SELECT count(*) AS matriculados,
       count(*) FILTER (WHERE pagou_no_mes) AS pagantes,
       (SELECT count(DISTINCT nome) FROM visitas) AS frequentes
FROM alunos;

SELECT unidade, count(DISTINCT nome) AS frequentes
FROM visitas GROUP BY unidade ORDER BY unidade;
```

São 8, 5 e 3. E um quarto número espera a vez: somando as unidades, os frequentes viram 4, porque Bento conta em cada uma.

Repare que os grupos nem cabem um dentro do outro. Fábio treina e não pagou. Dário paga e não aparece. Nenhuma consulta decide qual deles é "ativo", porque a resposta depende do que se vai fazer. Quitéria precisa saber a quem escrever. Abel, quanto entra. Noêmia, quantas esteiras e quantos professores às sete da noite: se usasse 9.400, contrataria gente para salas vazias.

Há também o que não foi dito. A meta anual de Quitéria é "9.500 ativos". Abel já apresentou 7.100 ao banco que emprestou para a unidade nova. Trocar a definição mexe com o bônus de uma e com a palavra do outro. Isso não é sujeira na discussão, é parte dela, e precisa ir para a mesa.

### A palavra saiu do painel
Benedita, que mantém o painel, levou três caminhos.

| Caminho | A favor | O que se perde |
|---|---|---|
| Escolher uma das três e chamar de "ativo" | um número só, fácil de repetir | duas áreas passam a calcular o seu por fora, sem contar a ninguém |
| Deixar as três, cada uma no seu relatório | ninguém briga | Leandro ouve três respostas de novo em março |
| Três colunas com três nomes, e "ativo" deixa de existir | cada número diz o que conta | a série histórica se quebra, e a meta de Quitéria precisa ser reescrita |

Ficou a terceira: **matriculados**, **pagantes**, **frequentes**. Abaixo de cada nome, uma frase com a regra e o nome de quem responde por ela. Leandro escolheu qual das três abre a reunião. Escolheu frequentes, porque quem some costuma cancelar, e essa é uma aposta dele, não um fato da tabela.

A conta chegou para Quitéria, e Benedita não fingiu que não. A meta foi convertida pela mesma régua do ano anterior, com as duas versões lado a lado por três meses. Mesmo assim, ela começou o trimestre explicando por que o número dela "caiu" de 9.400 para 5.200, sem que um único aluno tivesse saído. O painel levou essa frase escrita no topo.

### Contar é decidir quem entra
Aryn Martin e Michael Lynch estudaram contagens em lugares diferentes: cromossomos no laboratório, pessoas em uma multidão, votos em uma eleição. Mostram que contar parece elementar e fica difícil no caso concreto, porque antes do número alguém julga **o que vale como um caso**, e esse julgamento pode ser disputado [@martin2009]. Lemos o resumo. O `WHERE` e o `DISTINCT` são o lugar em que esse julgamento mora em uma consulta.

Em empresas, ele costuma ficar escondido. Sean Kandel e colegas entrevistaram 35 analistas, e 17 reclamaram de relatórios que não documentavam as suposições. Havia quem criasse a própria definição quando o conceito não vinha definido. Um deles contou que o chefe olhava os gráficos sem ler a letra miúda [@kandel2012, p. 2923]. O estudo é de 2012 e descreve o que as pessoas contaram. Ele apoia a escolha de Benedita em um ponto: a regra foi para o nome da coluna, e não para o asterisco.

O contrário também tem defesa. Três números cansam, e uma rede pequena pode viver bem com um. Publicar uma definição só, com dono, é o assunto de [aula:semantica]. O teste é o uso: se as três áreas tomam decisões diferentes, uma palavra só vai esconder duas delas.

::: exercicio Uma palavra, dois donos
Em uma livraria, o estoque diz que há 12.000 livros "disponíveis", e as vendas dizem 10.900. O estoque conta o que está no prédio. As vendas descontam o que está reservado. O site precisa mostrar um número. Escreva a proposta que você levaria às duas áreas, em até oito linhas.
:::
::: solucao
Uma versão: "Os dois números estão certos e respondem a perguntas diferentes. Proponho dois nomes: **no prédio** (12.000, regra do estoque) e **à venda** (10.900, regra das vendas, que é o primeiro menos as reservas). O site mostra **à venda**, porque é o que a pessoa pode comprar. O inventário usa **no prédio**. A palavra 'disponível' sai das duas telas em 1º de março. O preço: o relatório antigo do estoque muda de nome, e quem o lê precisa ser avisado antes. A diferença de 1.100 vira uma conferência diária: se não for igual às reservas, alguém investiga."

**Correção, de 0 a 5.** Dá um nome a cada regra, sem chamar uma de errada (1). Escolhe o número do site pelo uso (1). Escreve a regra em uma frase que as duas áreas assinariam (1). Diz o que a mudança custa e a quem (1). Transforma a diferença em conferência (1).
:::

**Um degrau acima.** Uma principal procura onde mais a palavra decide dinheiro: no contrato com o banco, "ativo" continuava sem definição. Quem dirige lembra que a pergunta saiu da sua cadeira. "Quantos ativos?" pedia um número. "Quantos podem cancelar neste mês?" teria pedido uma decisão, e teria chegado à coluna certa sem reunião.

## O total pode dizer o contrário de todas as partes
Uma cooperativa compara entregas no prazo, de bicicleta e de moto. Os números são inventados.

::: experimento A moto ganha nas duas zonas e perde no total
```sql rodar
CREATE TABLE entregas (meio VARCHAR, zona VARCHAR,
  total INTEGER, no_prazo INTEGER);
INSERT INTO entregas VALUES
  ('bicicleta', 'centro', 100, 90), ('bicicleta', 'serra', 20, 6),
  ('moto', 'centro', 20, 19), ('moto', 'serra', 100, 40);

SELECT zona, meio, round(100 * sum(no_prazo) / sum(total)) AS pct
FROM entregas GROUP BY zona, meio ORDER BY zona, meio;

SELECT meio, round(100 * sum(no_prazo) / sum(total)) AS pct
FROM entregas GROUP BY meio ORDER BY meio;
```
:::

É o **paradoxo de Simpson**. Nada está errado nas contas. A moto faz quase todas as entregas da serra, que são difíceis, e o total mistura o desempenho com o lugar.

```svg alt="Barras de entregas no prazo. No centro, bicicleta 90 e moto 95; na serra, 30 e 40; no total, bicicleta 80 e moto 49" legenda="À esquerda da linha tracejada, a moto ganha nas duas zonas. À direita, no total, perde: a maior parte das entregas dela é na serra."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M48 230.0H390" stroke="#33445a" stroke-width="1.5"/><text x="42" y="235.0" fill="#a9b7c6" font-size="15" text-anchor="end">0</text><path d="M48 140.0H390" stroke="#33445a" stroke-width="1.5"/><text x="42" y="145.0" fill="#a9b7c6" font-size="15" text-anchor="end">50</text><path d="M48 50.0H390" stroke="#33445a" stroke-width="1.5"/><text x="42" y="55.0" fill="#a9b7c6" font-size="15" text-anchor="end">100</text><rect x="66" y="68.0" width="36" height="162" rx="4" fill="#6aaeff"/><text x="84" y="61.0" fill="#6aaeff" font-size="16" text-anchor="middle">90</text><rect x="108" y="59.0" width="36" height="171" rx="4" fill="#facc15"/><text x="126" y="52.0" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">95</text><text x="105" y="252" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">centro</text><rect x="178" y="176.0" width="36" height="54" rx="4" fill="#6aaeff"/><text x="196" y="169.0" fill="#6aaeff" font-size="16" text-anchor="middle">30</text><rect x="220" y="158.0" width="36" height="72" rx="4" fill="#facc15"/><text x="238" y="151.0" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">40</text><text x="217" y="252" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">serra</text><rect x="290" y="86.0" width="36" height="144" rx="4" fill="#6aaeff"/><text x="308" y="79.0" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">80</text><rect x="332" y="141.8" width="36" height="88" rx="4" fill="#facc15"/><text x="350" y="134.8" fill="#facc15" font-size="16" text-anchor="middle">49</text><text x="329" y="252" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">total</text><path d="M280 40V256" stroke="#fb8b8b" stroke-width="2" stroke-dasharray="5 5"/><rect x="96" y="268" width="14" height="14" rx="3" fill="#6aaeff"/><text x="116" y="281" fill="#6aaeff" font-size="15" text-anchor="start">bicicleta</text><rect x="226" y="268" width="14" height="14" rx="3" fill="#facc15"/><text x="246" y="281" fill="#facc15" font-size="15" text-anchor="start">moto</text><text x="20" y="24" fill="#a9b7c6" font-size="15" text-anchor="start">% no prazo</text></svg>
```

::: teorema A diferença entre dois totais tem duas parcelas
Sejam dois grupos, 0 e 1. Na zona $z$, o grupo $t$ tem taxa $r_t(z)$ e a parte $w_t(z)$ das suas entregas, com $\sum_z w_t(z) = 1$. A diferença entre os totais é

$$ \sum_z w_0(z)\,[r_1(z) - r_0(z)] \;+\; \sum_z [w_1(z) - w_0(z)]\,r_1(z) $$

A primeira parcela é o desempenho, zona a zona. A segunda é a composição.
:::
::: demonstracao
Abra as duas somas: $\sum w_0 r_1 - \sum w_0 r_0 + \sum w_1 r_1 - \sum w_0 r_1$. O primeiro e o último termo se cancelam. Sobra $\sum w_1 r_1 - \sum w_0 r_0$, que é a diferença entre os totais.
:::

Com a bicicleta como grupo 0 e a moto como grupo 1, o desempenho dá $+5{,}8$ pontos a favor da moto, e a composição dá $-36{,}7$. A soma é $-30{,}8$, a vantagem da bicicleta no total. O paradoxo é a segunda parcela vencendo a primeira.

Para comparar os meios como se fizessem o mesmo trabalho, dê aos dois os **mesmos pesos**. Aqui, os da operação inteira: metade das entregas em cada zona.

```sql rodar
CREATE TABLE entregas (meio VARCHAR, zona VARCHAR,
  total INTEGER, no_prazo INTEGER);
INSERT INTO entregas VALUES
  ('bicicleta', 'centro', 100, 90), ('bicicleta', 'serra', 20, 6),
  ('moto', 'centro', 20, 19), ('moto', 'serra', 100, 40);

WITH peso AS (SELECT zona, sum(total) AS w
              FROM entregas GROUP BY zona),
     taxa AS (SELECT meio, zona, sum(no_prazo) / sum(total) AS r
              FROM entregas GROUP BY meio, zona)
SELECT meio, round(100 * sum(r * w) / sum(w), 1) AS pct_mesmo_peso
FROM taxa JOIN peso USING (zona)
GROUP BY meio ORDER BY meio;
```

Agora a moto aparece com 67,5% e a bicicleta, com 60%. O número depende dos pesos escolhidos: diga quais foram. E, se um meio nunca foi a uma das zonas, falta a taxa dele ali, e nenhuma ponderação a inventa.

Salimi, Gehrke e Suciu mostram o fenômeno em dados reais de voos: em quatro aeroportos, a companhia com menos atrasos no total tinha **mais** atrasos em cada um deles. A ferramenta deles procura colunas que expliquem a diferença e reescreve a consulta para comparar iguais com iguais [@salimi2018, p. 2 a 4]. O caso clássico é o das admissões em Berkeley, em 1973. O total mostrava homens admitidos com mais frequência. A mesma ferramenta encontra a explicação, as mulheres se candidatavam mais a departamentos com taxa de aprovação menor, e uma associação de sentido contrário depois de separar. Os autores avisam que faltam dados, como a qualificação de cada pessoa, para concluir sobre a causa [@salimi2018, p. 30].

::: debate Então é só separar por mais colunas?
Não, e aqui a consulta sozinha não decide. Separar por zona é certo se a zona veio **antes** da escolha do meio: a serra é difícil para qualquer um. Seria errado se a coluna fosse **efeito** da escolha. Se a moto estraga embalagens, separar por "embalagem danificada" esconderia parte do que ela causa.

Salimi e colegas dizem isso em termos de causa: um agrupamento mede associação, e quem decide quer o efeito [@salimi2018, p. 3]. Yang e colegas atacam outro lado: em dados com muitas colunas há paradoxos demais, e em alguns conjuntos reais entre 20% e 48% são repetições uns dos outros [@yang2025, p. 2]. Procurar todas as inversões sem uma hipótese produz uma lista, e não uma resposta. A escolha das colunas depende de conhecer o processo, e isso não está na tabela.
:::

## O que vale para grupos pode não valer para pessoas
Suponha que os bairros com mais idosos doem mais. Isso não diz que os idosos doam mais: podem ser os vizinhos deles. Concluir sobre pessoas a partir de médias de grupos se chama **falácia ecológica**. O alerta clássico é de Robinson, em 1950. Ao comentar a reedição daquele artigo, Wakefield é direto: dados agregados estimam associações individuais só em situações muito raras, e sozinhos nem permitem saber se há viés. A saída é juntar algum dado individual [@wakefield2009].

Para quem projeta dados, isso é um argumento para guardar o grão fino. O resumo não pode ser desfeito.

## Os extremos do ranking são dos grupos pequenos
Ordene escolas, lojas ou bairros por uma média e olhe o topo. Costuma haver grupos pequenos. Olhe o fim da lista: também.

::: experimento Todo mundo igual, e ainda assim há campeões
São 2.000 grupos simulados. Em todos, a chance verdadeira é 50%. Só muda o tamanho: 5, 50 ou 500 pessoas.
```python rodar
import random
from collections import Counter


def ranking(quantos=2_000, semente=5):
    r = random.Random(semente)
    grupos = []
    for _ in range(quantos):
        n = r.choice([5, 50, 500])
        sim = sum(r.random() < 0.5 for _ in range(n))
        grupos.append((sim / n, n))
    grupos.sort()
    return grupos


g = ranking()
print("todos ", sorted(Counter(n for _, n in g).items()))
print("20 piores ", Counter(n for _, n in g[:20]))
print("20 melhores", Counter(n for _, n in g[-20:]))
```
:::

Os vinte primeiros e os vinte últimos são todos grupos de 5. A causa é a conta da variação: a média de $n$ valores independentes, com desvio $\sigma$, varia com desvio $\sigma/\sqrt{n}$. Grupos cem vezes menores oscilam dez vezes mais. Mostre o tamanho ao lado da média, sempre. E não troque isso por um `HAVING count(*) >= 30` silencioso: diga quantos grupos ficaram de fora.

## Grupos pequenos também revelam pessoas
"Média de salário por setor e cargo" parece anônima até um setor ter uma pessoa. Esconder os grupos pequenos ajuda e não resolve, porque dois totais podem ser subtraídos.

```sql rodar
CREATE TABLE folha
  (pessoa VARCHAR, setor VARCHAR, salario INTEGER);
INSERT INTO folha VALUES
  ('Ana', 'loja', 3000), ('Bia', 'loja', 3200),
  ('Caio', 'loja', 2900), ('Davi', 'loja', 3100),
  ('Eva', 'caixa', 5200);

SELECT setor, count(*) AS n, sum(salario) AS total
FROM folha GROUP BY setor HAVING count(*) >= 3;

SELECT count(*) AS n, sum(salario) AS total FROM folha;
```

O setor `caixa` foi escondido. O total geral, publicado ao lado, entrega: $17.400 - 12.200 = 5.200$, o salário de Eva.

Em escala, o ataque é real. O censo dos Estados Unidos simulou a reconstrução dos registros de 2010 a partir das tabelas já publicadas e obteve, em mais de 65% dos quarteirões censitários, uma cópia perfeita dos dados que geraram as tabelas [@abowd2023, p. 8]. Os autores trabalham no próprio órgão e defendem a mudança de método que veio depois. Proteger tabelas de verdade exige pensar no **conjunto** do que se publica, e não em cada consulta. A aula [aula:lgpd] trata do que a lei brasileira pede.

# agora
## Exercícios do básico ao de qualificação
::: exercicio Contas de conferência
Uma tabela tem 1.200 vendas em 8 lojas. A coluna `loja` está nula em 15 delas. (a) Quantas linhas devolve `GROUP BY loja`? (b) Quanto dá a soma dos `count(*)`? (c) E a soma dos `count(loja)`?
:::
::: solucao
(a) 9: as oito lojas e o grupo dos nulos. (b) 1.200, porque os grupos repartem a tabela. (c) 1.185: no grupo dos nulos, `count(loja)` dá zero.
:::

::: exercicio Que resumos guardar
Você vai guardar um resumo por dia e, depois, calcular valores por mês. Diga o que guardar para: total, média, maior valor, desvio padrão, mediana, clientes diferentes.
:::
::: solucao
Total: a soma. Média: soma e contagem. Maior: o máximo do dia. Desvio padrão: contagem, soma e soma dos quadrados, porque a variância é a média dos quadrados menos o quadrado da média. É algébrico, com três números. Mediana: não há quantidade fixa que sirva; guarde os valores, um histograma, ou aceite aproximação. Clientes diferentes: a lista de clientes do dia, ou um registro como o do HyperLogLog, que se junta pelo máximo.
:::

::: exercicio Corrigir uma média das médias
Três turmas têm 10, 20 e 70 pessoas, com notas médias 9, 8 e 6. Calcule a média das médias, a média geral e confira o teorema com a covariância.
:::
::: solucao
Média das médias: $23/3 \approx 7{,}667$. Média geral: $(90 + 160 + 420)/100 = 6{,}7$. Tamanho médio: $100/3$. Média dos produtos: $670/3$. Covariância: $670/3 - (100/3)(23/3) = (2010 - 2300)/9 \approx -32{,}22$. Dividida pelo tamanho médio: $-32{,}22/33{,}33 \approx -0{,}967$. E $7{,}667 - 0{,}967 = 6{,}7$. A covariância negativa diz que as turmas maiores têm notas menores.
:::

::: exercicio Subtotais em uma consulta só
Usando as doações da aula, mostre o peso por bairro e o total geral no mesmo resultado, e faça a linha do total não ser confundida com um bairro nulo.
:::
::: solucao
`GROUPING SETS` calcula vários agrupamentos de uma vez. A linha do total traz nulo na coluna do bairro, o que se confunde com um bairro ausente. A função `grouping` diferencia os dois. Gray e colegas já previam a confusão e propuseram essa função [@gray1997, p. 11 da versão aberta].
```sql rodar
CREATE TABLE doacoes (bairro VARCHAR, kg INTEGER);
INSERT INTO doacoes
VALUES ('Centro', 15), ('Lago', 12), (NULL, 3);

SELECT CASE WHEN grouping(bairro) = 1 THEN 'TOTAL'
            ELSE coalesce(bairro, '(sem bairro)') END AS linha,
       sum(kg) AS kg
FROM doacoes
GROUP BY GROUPING SETS ((bairro), ())
ORDER BY grouping(bairro), linha;
```
:::

::: exercicio Separar desempenho de composição
A loja A vendeu a 60% dos 100 visitantes da manhã e a 20% dos 300 da noite. A loja B, a 50% dos 300 da manhã e a 10% dos 100 da noite. Calcule os totais e as duas parcelas, com B como grupo 0 e A como grupo 1.
:::
::: solucao
A: $(60 + 60)/400 = 30\%$. B: $(150 + 10)/400 = 40\%$. Diferença: $-10$ pontos. Pesos de B: 0,75 e 0,25. Desempenho: $0{,}75 \cdot 0{,}10 + 0{,}25 \cdot 0{,}10 = +10$ pontos. Composição: $(0{,}25 - 0{,}75) \cdot 0{,}60 + (0{,}75 - 0{,}25) \cdot 0{,}20 = -0{,}30 + 0{,}10 = -20$ pontos. Soma: $-10$. A loja A converte melhor nos dois turnos e recebe mais gente no turno difícil.
:::

::: exercicio Nível de qualificação: a mediana não cabe em poucos números
Prove que `median` é holística. Precisamente: não existe programa sem sorteio que resuma cada pedaço em uma mensagem de no máximo $b$ bits, com $b$ fixo, e depois calcule a mediana exata da união de dois pedaços só pelas duas mensagens. Dica: use pedaços de tamanho ímpar $2k+1$ com valores inteiros diferentes, e escolha o segundo pedaço para "apontar" para uma posição do primeiro.
:::
::: solucao
Fixe $k$ e considere os subconjuntos $S$ de $\{1, \dots, N\}$ com $2k+1$ elementos. Suponha que dois deles, $S \ne T$, geram a mesma mensagem. Ordene os dois. Existe uma posição $j$ em que os elementos diferem: $s_j \ne t_j$.

Construa o segundo pedaço $Q$ para que a mediana da união com $S$ seja $s_j$. Ponha em $Q$ cópias de um valor menor que todos, 0, e de um valor maior que todos, $N+1$. A união com $a$ zeros e $c$ valores $N+1$ tem $2k+1+a+c$ elementos, e o elemento da posição $a + j$ é $s_j$. Ela é a posição central quando $a + j = (2k + 2 + a + c)/2$, isto é, $c = a + 2j - 2k - 2$. Escolha $a = 2k+2$, e então $c = 2j \ge 0$. O total, $2k+1+a+c$, é ímpar, como precisa ser.

Com o mesmo $Q$, a mediana da união com $T$ é $t_j$. As mensagens de $S$ e $T$ são iguais, e a de $Q$ é a mesma. O programa responde igual nos dois casos, mas $s_j \ne t_j$. Contradição. Logo, subconjuntos diferentes precisam de mensagens diferentes, e o número de mensagens é pelo menos $\binom{N}{2k+1}$. Com $N$ grande, isso passa de $2^b$ para qualquer $b$ fixo.
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Em painéis públicos de um governo ou de uma organização, com que frequência a conclusão do total se inverte ao separar por uma coluna razoável?

1. Escolha vinte comparações publicadas entre dois grupos, com dados abertos.
2. **Antes** de olhar os dados, escreva para cada uma as colunas que vêm antes da comparação e fazem sentido como controle. Registre a lista com data.
3. Calcule as duas parcelas do teorema para cada coluna.
4. Conte inversões e também mudanças grandes sem inversão. Relate todas as comparações, inclusive as sem mudança.

**Ameaças à validade.** Vinte painéis escolhidos por você não representam os demais. Testar muitas colunas acha inversões por acaso; a lista prévia reduz isso. Grupos pequenos oscilam: publique os tamanhos.

# lembrar
## O que está provado, o que foi medido e o que é escolha
| Afirmação | Tipo | Onde deixa de valer |
|---|---|---|
| Os `count(*)` dos grupos somam o total de linhas | provado | com `HAVING`, ou com subtotais no mesmo resultado |
| Distintos exatos exigem memória proporcional | provado nesta aula | se aceitar sorteio e aproximação juntos |
| A média das médias erra por $\operatorname{Cov}(n,m)/\bar{n}$ | provado nesta aula | nunca; é zero quando tamanho e média não se relacionam |
| Condição sobre a chave pode ir para o `WHERE` | provado nesta aula | condição sobre um resumo |
| Tabela partilhada iguala a repartida | medido com dados sintéticos | muitas chaves com algumas muito repetidas |
| Tabelas publicadas permitem reconstruir registros | medido pelo censo dos Estados Unidos | publicações pequenas e isoladas, em outro grau |
| Mostre o tamanho do grupo ao lado da média | recomendação | nenhum caso que conheçamos |

## Duas discussões que continuam
::: debate Exato ou aproximado?
Um painel com "1.204.331 visitantes" passa confiança. Com HyperLogLog, o número teria erro típico perto de 2% e poderia ser juntado por dia, semana ou região. Heule, Nunkesser e Hall contam que, no Google, parte das consultas de distintos nem terminava por falta de memória, e que a versão aproximada foi implementada em um dos sistemas, com melhorias para contagens pequenas [@heule2013, p. 1 e 9].

O critério desta aula: se alguém vai **pagar** ou **ser cobrado** pelo número, exato. Se vai **decidir uma tendência**, aproximado e com o erro escrito ao lado. O pior é o aproximado que se apresenta como exato.
:::

::: debate Quem deve impedir a soma errada?
Simon e colegas querem que a ferramenta saiba que não se somam taxas [@simon2021]. Isso exige que alguém declare as propriedades de cada coluna. Outra resposta é tirar a conta das mãos de quem consulta e publicar medidas prontas, com nome e fórmula, como em [aula:camadasemantica]. A primeira protege consultas livres e custa anotação. A segunda custa governança e protege só o que foi previsto. A leitura desta aula é que as duas dependem do mesmo trabalho: escrever o que a medida significa.
:::

## Problemas em aberto e como atacá-los
::: aberto Avisar do paradoxo na hora da consulta
Simon e colegas deixam fora do seu método a interpretação causal, e citam o paradoxo de Simpson entre as perspectivas de trabalho futuro [@simon2021, p. 57]. Salimi e colegas o tratam, com testes de independência que pedem hipóteses [@salimi2018, p. 4].

**Pergunta:** um aviso de que "a conclusão muda ao separar por zona" melhora decisões ou só confunde? **Método:** a mesma análise com e sem aviso, para pessoas da área sorteadas em dois grupos. **Medida:** decisão correta, em casos com resposta conhecida por construção. **Ameaça:** avisos demais são ignorados, e o laboratório não mostra esse cansaço. **O que mudaria a conclusão:** se as pessoas separassem por qualquer coluna sugerida, inclusive as que são efeito.
:::

::: aberto Escolher o algoritmo sem saber quantos grupos há
O número de grupos decide entre dispersão, ordenação, tabela partilhada ou repartida, e a estimativa costuma falhar. Do e colegas respondem com um algoritmo único [@do2020]; Xue e Marcus, com recomendações por situação [@xue2025, p. 9].

**Método viável:** com um conjunto de consultas reais ou de um teste público, registrar o número de grupos estimado e o verdadeiro, e calcular quanto se perderia com cada escolha fixa. **Ameaça:** os tempos dependem da máquina; conte também linhas movidas. **O que mudaria a conclusão:** se uma escolha fixa perdesse pouco em quase tudo, adaptar não valeria o esforço.
:::

::: aberto Perguntar em português e receber o agrupamento certo
Traduzir "média por bairro" para SQL exige achar o resumo, a chave e o filtro de grupo. Novello construiu, na PUC-Rio, um módulo para acrescentar agregações a sistemas que não as tratavam, e lista dificuldades como ambiguidade, escalas de tempo e resumos dentro de resumos [@novello2021, p. 6]. Pourreza e Rafiei acharam que as próprias consultas de referência erram bastante no `GROUP BY` [@pourreza2023, p. 8 do PDF].

**Pergunta:** o sistema deveria devolver, junto do número, a frase "cada linha é um bairro"? **Método:** medir se a frase ajuda pessoas a perceber respostas erradas. **Ameaça:** se o próprio sistema erra a frase, ela dá falsa confiança. **O que mudaria a conclusão:** se as pessoas não lessem a frase.
:::

## Para onde levar isto
A pergunta "o que é uma linha?" vira método em [aula:grao]. [aula:join] e [aula:joindup] mostram como uma junção muda a contagem antes de você agrupar. Quando precisar do total sem perder as linhas, vá para [aula:janela]. E para publicar um número com dono e fórmula, [aula:semantica].
