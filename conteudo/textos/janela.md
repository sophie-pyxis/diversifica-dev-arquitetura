# ideia
## A janela é uma função de três escolhas: partição, ordem e moldura
A aula mostrou o efeito. Falta a definição que permite prever qualquer caso, inclusive os que surpreendem. Ela tem três ingredientes, e cada um responde a uma pergunta diferente.

- **Partição**: quais linhas podem se ver? `PARTITION BY` separa a tabela em grupos que não trocam informação.
- **Ordem**: quem vem antes de quem, dentro do grupo? `ORDER BY` dentro de `OVER` cria uma sequência.
- **Moldura** (*frame*): dessa sequência, qual trecho entra no cálculo da linha atual? É a cláusula que começa com `ROWS`, `RANGE` ou `GROUPS`.

::: definicao Operador de janela
Dada uma tabela $r$, com repetições permitidas, atributos de partição $P$, uma lista de ordem $O$, uma regra de moldura $w$ e uma função $f$. O operador separa $r$ em partições $P_1, \dots, P_m$, uma por valor distinto de $P$. Ordena cada $P_j$ por $O$ e obtém uma sequência $S_j$ de tamanho $n_j$. Para cada posição $i$ de $S_j$, a regra $w$ escolhe um conjunto de posições $w_i(S_j)$. A linha de posição $i$ sai uma vez, com uma coluna a mais: o valor de $f$ sobre as linhas de $S_j$ nas posições $w_i(S_j)$.
:::

A definição segue a de Lindner, Naumann e Lerner, que dividem o operador em seis fases: particionar, ordenar, emoldurar, agregar, emitir e recolher [@lindner2026, p. 3 da versão aberta]. Duas consequências saem dela sem nenhuma conta.

**A contagem de linhas não muda.** Cada linha de entrada pertence a uma partição, ocupa uma posição e é emitida uma vez. Seis entram, seis saem. É a resposta da previsão desta aula, agora com o motivo.

**O resultado não tem ordem.** A fase de recolher devolve uma tabela, e tabela não promete ordem. O `ORDER BY` de dentro de `OVER` ordena o cálculo; o do fim da consulta ordena a tela. A documentação do DuckDB faz o mesmo aviso [@duckdbjanela].

### Por que foi preciso um operador novo
Uma regra central do SQL é que a ordem das linhas entre operadores é indefinida. Ela dá liberdade ao banco e torna difícil escrever perguntas sobre a linha vizinha [@leis2015, p. 1059]. Antes das janelas, um acumulado exigia uma subconsulta para cada linha. Os mesmos autores observam que `GROUP BY` não resolve, porque cada linha define a sua própria janela [@leis2015, p. 1058].

As funções de janela entraram no padrão como um adendo opcional ao SQL:1999 e foram incorporadas por inteiro no SQL:2003. O Oracle as ofereceu em 1999, o DB2 em 2000, o SQL Server em 2005 e o PostgreSQL em 2009 [@leis2015, p. 1067]. O SQL:2011 acrescentou, entre outras coisas, a moldura por grupos, que veremos a seguir [@zemke2012, p. 73].

## Toda janela pode ser escrita como junção da tabela com ela mesma
Bača resume bem o lugar das janelas: elas não aumentam o que o SQL consegue expressar, e sim a facilidade de escrever e de ler [@baca2024, p. 2162]. Vale ver a tradução, porque ela serve de definição executável: quando você duvidar de um resultado, reescreva e compare.

Para a moldura padrão, o acumulado de uma linha $a$ é a soma das linhas $b$ da mesma partição que não vêm depois dela na ordem:

$$ s(a) = \sum_{b \,:\, b.P = a.P \;\wedge\; b.O \le a.O} b.v $$

::: experimento A janela e a subconsulta dão o mesmo número
São 500 linhas inventadas, com 7 partições e muitos empates na ordem. A consulta calcula o acumulado dos dois jeitos e conta em quantas linhas eles concordam.
```sql rodar
CREATE TABLE t AS
  SELECT i AS id, i % 7 AS p, (i * i) % 11 AS o, i % 13 AS v
  FROM range(500) AS r(i);

WITH janela AS (
  SELECT id, sum(v) OVER (PARTITION BY p ORDER BY o) AS s FROM t
), subconsulta AS (
  SELECT a.id, (SELECT sum(b.v) FROM t AS b
                WHERE b.p = a.p AND b.o <= a.o) AS s
  FROM t AS a
)
SELECT count(*) AS linhas,
       count(*) FILTER (WHERE janela.s = subconsulta.s) AS iguais
FROM janela JOIN subconsulta USING (id);
```
:::

O sinal é $\le$, e não $<$, e a comparação usa o valor da ordem, e não a posição. Por isso todas as linhas empatadas recebem a mesma soma, que já inclui as colegas de empate. O salto do acumulado, que a parte "Para lembrar" menciona, está escrito nessa desigualdade.

A tradução tem uma condição. A partição junta os nulos em um grupo só, enquanto `b.p = a.p` nunca é verdadeiro para dois nulos. Com nulo em $P$, a versão com subconsulta precisa de `IS NOT DISTINCT FROM` [@baca2024, p. 2167; @lindner2026, p. 2 da versão aberta]. A aula [aula:null] explica essa diferença de comportamento.

## Três réguas medem a mesma moldura
"A linha atual e a anterior" parece uma frase só. O SQL permite três leituras dela.

| Modo | O que conta | Exige | Risco |
|---|---|---|---|
| `ROWS` | linhas | nada | com empate, o resultado depende da ordem física |
| `RANGE` | distância no valor da ordem | uma só coluna, que aceite soma e subtração | junta mais linhas do que você imaginou |
| `GROUPS` | grupos de linhas empatadas | nada | um "grupo" pode ter muitas linhas |

Zemke, que participou da redação do padrão, descreve a troca: `RANGE` só aceita uma chave de ordem e precisa de um tipo com soma e subtração; `ROWS` aceita qualquer chave, mas pode cortar ao meio um grupo de linhas empatadas, e aí o resultado deixa de ser determinado; `GROUPS` aceita qualquer chave e continua determinado [@zemke2012, p. 73].

::: experimento A mesma frase em três modos
Os dias 1, 2 e 4 têm vendas, o dia 2 tem duas, e o dia 3 não existe na tabela. As três colunas pedem "um antes até o atual". Preveja a última linha antes de rodar.
```sql rodar
CREATE TABLE vendas (dia INTEGER, valor INTEGER);
INSERT INTO vendas VALUES (1, 10), (2, 20), (2, 30), (4, 5);

SELECT dia, valor,
  sum(valor) OVER (ORDER BY dia, valor
    ROWS BETWEEN 1 PRECEDING AND CURRENT ROW) AS linhas,
  sum(valor) OVER (ORDER BY dia
    RANGE BETWEEN 1 PRECEDING AND CURRENT ROW) AS faixa,
  sum(valor) OVER (ORDER BY dia
    GROUPS BETWEEN 1 PRECEDING AND CURRENT ROW) AS grupos
FROM vendas
ORDER BY dia, valor;
```
:::

Na linha do dia 4, cada régua conta uma história. `ROWS` soma a linha de trás: 30 + 5 = 35. `RANGE` procura os dias de 3 a 4, e o dia 3 não existe: 5. `GROUPS` volta um dia *presente* na tabela, o dia 2 inteiro: 20 + 30 + 5 = 55.

```svg alt="Quatro vendas em caixas: dia 1 com 10, dia 2 com 20, dia 2 com 30 e dia 4 com 5, repetidas em três faixas. Em ROWS a moldura cobre 30 e 5. Em RANGE cobre só 5. Em GROUPS cobre 20, 30 e 5" legenda="A linha atual é a do dia 4. A moldura amarela mostra quem entra na soma em cada modo: uma linha para trás, um dia para trás ou um grupo para trás."
<svg viewBox="0 0 400 268" font-family="system-ui"><rect width="400" height="268" fill="#0f1419"/><g font-size="15" text-anchor="middle" fill="#a9b7c6"><text x="140" y="24">dia 1</text><text x="210" y="24">dia 2</text><text x="280" y="24">dia 2</text><text x="350" y="24">dia 4</text></g><g font-size="16" font-weight="700" fill="#6aaeff"><text x="12" y="69">ROWS</text><text x="12" y="147">RANGE</text><text x="12" y="225">GROUPS</text></g><g fill="#17202c" stroke="#6aaeff" stroke-width="1.5"><rect x="112" y="44" width="56" height="38" rx="5"/><rect x="182" y="44" width="56" height="38" rx="5"/><rect x="252" y="44" width="56" height="38" rx="5"/><rect x="322" y="44" width="56" height="38" rx="5"/><rect x="112" y="122" width="56" height="38" rx="5"/><rect x="182" y="122" width="56" height="38" rx="5"/><rect x="252" y="122" width="56" height="38" rx="5"/><rect x="322" y="122" width="56" height="38" rx="5"/><rect x="112" y="200" width="56" height="38" rx="5"/><rect x="182" y="200" width="56" height="38" rx="5"/><rect x="252" y="200" width="56" height="38" rx="5"/><rect x="322" y="200" width="56" height="38" rx="5"/></g><g font-size="17" text-anchor="middle" fill="#e6edf3"><text x="140" y="69">10</text><text x="210" y="69">20</text><text x="280" y="69">30</text><text x="350" y="69">5</text><text x="140" y="147">10</text><text x="210" y="147">20</text><text x="280" y="147">30</text><text x="350" y="147">5</text><text x="140" y="225">10</text><text x="210" y="225">20</text><text x="280" y="225">30</text><text x="350" y="225">5</text></g><g fill="none" stroke="#facc15" stroke-width="3.5"><rect x="245" y="37" width="140" height="52" rx="9"/><rect x="315" y="115" width="70" height="52" rx="9"/><rect x="175" y="193" width="210" height="52" rx="9"/></g><g font-size="15" fill="#facc15" text-anchor="end"><text x="384" y="107">soma 35</text><text x="384" y="185">soma 5</text><text x="384" y="262">soma 55</text></g></svg>
```

### A moldura que você não escreveu
Quando há `ORDER BY` e nenhuma moldura, vale `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW`: do início da partição até a última linha empatada com a atual. Sem `ORDER BY`, todas as linhas são empatadas entre si, e a moldura é a partição inteira. A documentação do PostgreSQL, a do SQLite e a do DuckDB dizem o mesmo [@pgexpressoes; @sqlitejanela; @duckdbjanela].

A confusão entre `RANGE` e `ROWS` alcança até a literatura revisada. O artigo de Leis e colegas descreve o padrão como `RANGE` [@leis2015, p. 1060]; o de Bača diz que a definição implícita é `ROWS` [@baca2024, p. 2164]. As três documentações acima dão razão ao primeiro, e o experimento das 500 linhas também: com `ROWS`, linhas empatadas teriam somas diferentes, e a comparação com $\le$ falharia. O deslize não muda as conclusões do segundo artigo. Ele mostra por que vale escrever a moldura por extenso sempre que a ordem puder empatar.

## Nem toda função olha para a moldura
Há uma divisão que explica várias surpresas. Algumas funções trabalham na **partição** inteira e ignoram a moldura; outras só enxergam a **moldura**.

| Enxerga a partição | Enxerga a moldura |
|---|---|
| `row_number`, `rank`, `dense_rank`, `ntile` | `sum`, `avg`, `count`, `min`, `max` |
| `percent_rank`, `cume_dist` | `first_value`, `last_value`, `nth_value` |
| `lag`, `lead` | |

A tabela vale para o padrão, como o descrevem Leis e colegas [@leis2015, p. 1060]. O DuckDB vai além e aceita um `ORDER BY` dentro dos argumentos dessas funções, caso em que elas passam a respeitar a moldura [@duckdbjanela]. É uma extensão: a consulta que a usa não roda em outro banco.

Por que a restrição existe? Vogelsgesang, Neumann, Leis e Kemper argumentam que ela é um limite artificial, mantido provavelmente pela falta de algoritmos paralelos melhores que o quadrático, e propõem removê-la [@vogelsgesang2022]. Voltaremos a isso no debate final.

## Vizinhos com que a janela é confundida
| Vizinho | Em que difere | Erro de quem confunde |
|---|---|---|
| `GROUP BY` | devolve uma linha por grupo; a janela devolve todas | esperar um resumo e receber milhões de linhas |
| Junção com o resumo | mesma resposta quando a moldura é a partição inteira; lê a tabela duas vezes | somar de novo a coluna de total e multiplicar o dinheiro |
| Janela de fluxo | em dados que chegam sem parar, "janela" é um intervalo de tempo que agrupa eventos | achar que `OVER` fecha uma janela e descarta o resto |
| `LIMIT` | corta o resultado final; não sabe o que é grupo | pedir os 3 maiores de cada loja e receber 3 no total |

A terceira linha merece atenção, porque a palavra é a mesma. Na consulta de lote, cada linha tem a sua moldura. No fluxo, a janela é um recipiente com começo e fim, e a pergunta difícil é quando fechá-la. As aulas [aula:tempo] e [aula:marca] tratam disso. Os algoritmos, porém, são parentes próximos, e vamos tomar emprestados alguns deles.

A segunda linha esconde um erro caro. Uma consulta que mostra cada venda ao lado do total da loja repete esse total em cada linha. Quem somar a coluna de novo conta o total tantas vezes quantas são as vendas. É o defeito da aula [aula:joindup] com outra roupa.

# imagine
## A fila acerta a vizinhança e esconde o trabalho
A fila da aula acerta o essencial: ninguém sai do lugar, e cada pessoa recebe um número calculado com os vizinhos. Também acerta que é preciso haver uma ordem para "quem está na frente" fazer sentido.

Ela engana em quatro pontos.

**A fila já estava formada.** Na vida, as pessoas chegaram uma depois da outra. No banco, as linhas estão espalhadas, e alguém precisa formar a fila antes de qualquer conta. Essa etapa, ordenar, costuma ser a mais cara, como as medidas da próxima parte mostram.

**Duas pessoas não ocupam o mesmo lugar.** Em uma tabela, ocupam: duas vendas no mesmo dia são empatadas. O que significa "quem veio antes" para uma delas? A resposta depende do modo da moldura, e a fila não tem como mostrar isso.

**Há uma fila só.** Com `PARTITION BY`, são muitas filas ao mesmo tempo, uma por loja ou por pessoa. É isso que permite dividir o trabalho entre vários processadores. Quando não há partição, a fila única atrapalha.

**Olhar para trás é natural; para a frente, também.** A janela pode incluir quem ainda nem foi atendido. Para um relatório do mês passado, isso não incomoda. Para uma previsão, é uma trapaça involuntária, que discutiremos em "Quebre de propósito".

# preveja
## Um roteiro de cinco perguntas prevê o resultado
Antes de rodar uma janela, responda nesta ordem:
1. Quantas linhas entram na etapa da janela? Conte depois do `WHERE`, do `GROUP BY` e do `HAVING`. São as que saem.
2. Quem pode ver quem? Escreva um valor de partição e liste as linhas dele.
3. A ordem empata? Se sim, quais linhas são colegas de empate?
4. Qual é a moldura da primeira linha, de uma do meio e da última? As pontas são onde a intuição falha.
5. A função olha a moldura ou a partição? E o que ela faz com nulo?

A primeira pergunta depende da ordem lógica das cláusulas. As janelas são calculadas depois do agrupamento e do `HAVING`, e antes do `DISTINCT` e da ordenação final [@leis2015, p. 1059].

::: experimento Onde a janela entra na consulta
São quatro perguntas sobre a mesma tabela de cinco linhas. Preveja a coluna `geral` da primeira, a contagem de linhas da segunda e da terceira, e a coluna `n` da quarta.
```sql rodar
CREATE TABLE f (loja VARCHAR, valor INTEGER);
INSERT INTO f VALUES ('a', 1), ('a', 2), ('b', 5),
  ('c', 4), ('c', 4);

SELECT loja, sum(valor) AS total,
       sum(sum(valor)) OVER () AS geral,
       rank() OVER (ORDER BY sum(valor) DESC) AS posicao
FROM f GROUP BY loja HAVING sum(valor) > 3
ORDER BY posicao;

SELECT DISTINCT loja,
  row_number() OVER (ORDER BY loja, valor) AS n
FROM f ORDER BY n;

SELECT DISTINCT loja, dense_rank() OVER (ORDER BY loja) AS n
FROM f ORDER BY n;

SELECT loja, count(*) OVER () AS n FROM f ORDER BY loja LIMIT 2;
```
:::

1. `geral` é 13, e não 16. A loja `a` vende 3, o `HAVING` a retira, e a janela só soma quem sobrou. A expressão `sum(sum(valor)) OVER ()` parece estranha e é legítima: a soma de dentro é a do grupo, e a de fora é a da janela sobre os grupos.
2. `DISTINCT` não retira nada: a numeração torna cada linha única antes de ele agir. Saem 5.
3. Com `dense_rank`, linhas da mesma loja recebem o mesmo número, e saem 3.
4. `n` é 5 nas duas linhas. O `LIMIT` corta depois. É um modo de mostrar uma página de resultados e o total de uma vez, ao custo de calcular tudo.

## O último valor é o erro mais previsível
Peça `last_value(v) OVER (ORDER BY v)` esperando o maior valor. Vem o próprio valor de cada linha. A moldura padrão termina na linha atual, então a "última linha da moldura" é a atual ou uma empatada com ela. A documentação do PostgreSQL avisa que a moldura padrão tende a dar resultado pouco útil para `last_value` e, às vezes, para `nth_value` [@pgjanela].

::: experimento Nulos, empates e o último valor
A tabela tem cinco linhas, um nulo na linha 2 e um empate na posição 3. Preveja as quatro colunas calculadas.
```sql rodar
CREATE TABLE n (i INTEGER, v INTEGER);
INSERT INTO n VALUES (1, 5), (2, NULL), (3, 7), (3, 1), (4, 2);

SELECT i, v,
  count(*) OVER (ORDER BY i) AS linhas,
  count(v) OVER (ORDER BY i) AS valores,
  last_value(v) OVER (ORDER BY i, v) AS ultimo_padrao,
  last_value(v) OVER (ORDER BY i, v
    ROWS BETWEEN UNBOUNDED PRECEDING
             AND UNBOUNDED FOLLOWING) AS ultimo_mesmo
FROM n
ORDER BY i, v;
```
:::

`linhas` salta de 2 para 4, porque as duas linhas de posição 3 entram juntas. `valores` fica parada na linha do nulo: `count(v)` não conta ausência. E só a última coluna responde à pergunta original.

Um cuidado com nulo e média. Em uma média móvel de três linhas, com uma nula, `avg` divide por 2, e não por 3. Isso pode estar certo ou errado, conforme o que o nulo quer dizer: "não medimos" ou "foi zero". O banco não sabe. Mostre ao lado um `count(v)` com a mesma moldura, e quem lê saberá com quantos valores a média foi feita.

## O que se sabe, e o que não se sabe, sobre quem erra
Há bons estudos sobre erros de junção e de agrupamento entre estudantes; a aula [aula:join] discute dois deles. Sobre janelas, não encontramos nesta busca um estudo com participantes que meça a frequência dos erros de moldura. O que se tem são sinais indiretos.

O primeiro é o uso. Bača contou as consultas publicadas no Stack Overflow e viu crescer, ano a ano desde 2008, a fração que usa janelas; numeração e agregados são a maioria [@baca2024, p. 2162 e 2164]. Uma pergunta em um fórum indica interesse e também dificuldade, e a contagem não separa os dois.

O segundo é a produção. Em 667 milhões de consultas enviadas ao Snowflake por ferramentas de painel, em duas semanas, 11% usavam janelas [@szlang2025, p. 5126 e 5128]. É uma população específica, a das consultas geradas por essas ferramentas, e não o SQL em geral.

O terceiro são os avisos nas documentações sobre `last_value` e sobre empates. Eles existem porque alguém tropeçou, mas não dizem quantas pessoas tropeçam. A lista de erros desta aula é, portanto, fruto da semântica e da experiência de quem escreve manuais. Ela não é uma classificação medida.
# rodar
## Quase todo o tempo vai para formar a fila
A consulta da aula tem uma função que parece fazer a conta e um `OVER` que parece um detalhe. O custo está no detalhe.

Leis e colegas mediram uma consulta de `rank` sobre 10 milhões de linhas, em um banco de pesquisa em memória, com 12 linhas de execução. Com 100 partições, a separação levou 32 ms, a ordenação 184 ms e o cálculo da posição 6 ms [@leis2015, p. 1065, tabela 2]. A ordenação responde por 83% do total, e a função que você escreveu, por menos de 3%.

O modelo cabe em uma linha. Para $n$ linhas em $m$ partições de tamanho parecido:

$$ T(n, m) \approx \underbrace{c_1\, n}_{\text{separar}} + \underbrace{c_2\, n \log_2 \frac{n}{m}}_{\text{ordenar}} + \underbrace{c_3\, n \cdot g}_{\text{calcular}} $$

O fator $g$ é o trabalho por linha da função: constante para `rank` e `lag`, e muito variável para agregados com moldura, como veremos agora. Três leituras do modelo:
- Mais partições deixam a ordenação mais barata, porque cada fila é menor.
- Sem `PARTITION BY`, $m = 1$: ordena-se a tabela inteira.
- Uma janela sem `ORDER BY`, como `sum(v) OVER (PARTITION BY p)`, não precisa da parcela do meio. Pode ser resolvida com uma tabela de espalhamento.

A janela também é um **operador bloqueante**: precisa receber toda a entrada antes de devolver a primeira linha, e por isso está entre os que mais usam memória [@duckdbjanela]. Um `LIMIT 10` no fim não evita o trabalho.

## Somar de novo a cada linha custa um quadrado
Falta o fator $g$. Para um agregado com moldura de $f$ linhas, há quatro estratégias, e elas diferem por ordens de grandeza.

1. **Do zero.** Para cada linha, percorra a moldura e some. São $f - 1$ somas por linha.
2. **Acumular com volta.** Some quem entra e subtraia quem sai. São no máximo duas operações por linha, mas é preciso saber desfazer.
3. **Duas pilhas.** Reaproveite somas parciais sem nunca desfazer. Funciona para o máximo, que não tem volta.
4. **Árvore de segmentos.** Guarde a soma de blocos de 2, 4, 8 linhas e combine poucos blocos para cobrir a moldura.

::: experimento Contar combinações em vez de segundos
O programa conta quantas vezes dois valores são combinados, para 4.096 linhas e quatro tamanhos de moldura. Contar passos dá o mesmo número em qualquer máquina. Antes de rodar, tente estimar a coluna `do zero` para a moldura de 256.
```python rodar
def ingenuo(v, f):
    return sum(min(i + 1, f) - 1 for i in range(len(v)))


def com_volta(v, f):
    passos, soma, saida = 0, 0, []
    for i, x in enumerate(v):
        soma, passos = soma + x, passos + 1
        if i >= f:
            soma, passos = soma - v[i - f], passos + 1
        saida.append(soma)
    return passos, saida


def vira(tras, junta):
    passos, frente = 0, []
    while tras:
        y = tras.pop()[0]
        if frente:
            passos += 1
            frente.append((y, junta(y, frente[-1][1])))
        else:
            frente.append((y, y))
    return passos, frente


def duas_pilhas(v, f, junta):
    passos, frente, tras, saida = 0, [], [], []
    for i, x in enumerate(v):
        if i >= f:
            if not frente:
                custo, frente = vira(tras, junta)
                passos += custo
            frente.pop()
        if tras:
            passos += 1
            tras.append((x, junta(tras[-1][1], x)))
        else:
            tras.append((x, x))
        r = tras[-1][1]
        if frente:
            passos, r = passos + 1, junta(frente[-1][1], r)
        saida.append(r)
    return passos, saida


def arvore(v, f, junta):
    n, passos = len(v), len(v) - 1
    t = [None] * n + list(v)
    for i in range(n - 1, 0, -1):
        t[i] = junta(t[2 * i], t[2 * i + 1])
    saida = []
    for i in range(n):
        a, b = max(0, i - f + 1) + n, i + 1 + n
        nos = []
        while a < b:
            if a % 2:
                nos, a = nos + [t[a]], a + 1
            if b % 2:
                nos, b = nos + [t[b - 1]], b - 1
            a, b = a // 2, b // 2
        r = nos[0]
        for no in nos[1:]:
            r, passos = junta(r, no), passos + 1
        saida.append(r)
    return passos, saida


def soma(a, b):
    return a + b


def dados(n):
    return [(7 * i * i + 3) % 101 for i in range(n)]


v = dados(4096)
print("moldura   do zero   volta  pilhas  arvore")
for f in (2, 16, 256, 4096):
    s1, r1 = com_volta(v, f)
    s2, r2 = duas_pilhas(v, f, soma)
    s3, r3 = arvore(v, f, soma)
    assert r1 == r2 == r3
    print(f"{f:7} {ingenuo(v, f):9} {s1:7} {s2:7} {s3:7}")
s2, r2 = duas_pilhas(v, 256, max)
s3, r3 = arvore(v, 256, max)
print("maximo com moldura 256:", s2, s3, r2 == r3)
```
:::

Leia a tabela por coluna. `do zero` cresce com a moldura até 8,4 milhões; é o quadrado, pois $4096 \cdot 4095 / 2 = 8.386.560$. `volta` e `pilhas` ficam abaixo de três passos por linha em qualquer tamanho. `arvore` paga mais, até uns oito por linha, e não é a melhor em nenhuma linha desta tabela.

Então por que alguém usaria a árvore? Porque aqui a moldura anda para a frente sem voltar. Quando os limites mudam muito de uma linha para a outra, como em `ROWS BETWEEN x PRECEDING AND y FOLLOWING` com `x` e `y` vindos de colunas, subtrair e acrescentar volta a ser quadrático, e as duas pilhas não se aplicam. A árvore mantém $O(\log n)$ por linha em todos os casos [@leis2015, p. 1064, tabela 1].

Há também o limite contrário. Para molduras de menos de 10 linhas, o método do zero foi muito bem nas medidas de Leis e colegas, e a árvore ficou um pouco atrás, por causa da construção [@leis2015, p. 1066]. A média móvel de duas semanas da aula não precisa de nada sofisticado.

### O que cada banco faz
Os detalhes mudam por versão, e a documentação é o lugar para conferir. O PostgreSQL usa a segunda estratégia quando o agregado oferece uma função inversa; sem ela, recalcula do zero sempre que o começo da moldura anda, com tempo proporcional ao número de linhas vezes o tamanho médio da moldura [@pgmovel]. O SQLite pede a mesma função inversa a quem cria um agregado de janela [@sqlitejanela]. O operador do DuckDB segue o desenho de Leis e colegas e usa uma árvore de segmentos para dividir o trabalho entre molduras que se sobrepõem [@lindner2026, p. 8 da versão aberta].

## Duas janelas podem custar uma ordenação só
A consulta da aula tem duas janelas com a mesma partição e a mesma ordem, e uma terceira diferente. Quantas ordenações são necessárias? A pergunta foi o começo da pesquisa sobre otimizar janelas.

Cao, Chan, Li e Tan observaram que uma tabela já ordenada pode atender várias janelas. Se as linhas estão em ordem de (loja, dia), então a janela "por loja, em ordem de dia" pode ser calculada em uma passada, e a janela "por loja, sem ordem" também [@cao2012, p. 1246, teorema 1]. Em geral, uma ordenação serve a uma janela quando *começa* pelas colunas da partição, em qualquer arranjo, seguidas pelas colunas da ordem.

::: experimento O menor número de ordenações para quatro janelas
O programa testa todos os conjuntos de ordenações e devolve o menor que atende às quatro janelas. A janela `d` não tem partição e ordena por loja e dia.
```python rodar
from itertools import combinations, permutations

janelas = {
    "a": (("loja",), ("dia",)),
    "b": (("loja", "produto"), ("dia",)),
    "c": (("loja",), ()),
    "d": ((), ("loja", "dia")),
}


def chaves(nome):
    parte, ordem = janelas[nome]
    return {p + ordem for p in permutations(parte)}


def atende(ordenacao, nome):
    return any(ordenacao[: len(k)] == k for k in chaves(nome))


def menor_plano():
    todas = sorted(set().union(*(chaves(j) for j in janelas)))
    for n in range(1, len(janelas) + 1):
        for escolha in combinations(todas, n):
            cobre = {o: [j for j in janelas if atende(o, j)] for o in escolha}
            if set(sum(cobre.values(), [])) == set(janelas):
                return cobre


for ordenacao, nomes in menor_plano().items():
    print(" > ".join(ordenacao), "atende:", ", ".join(nomes))
```
:::

Duas ordenações atendem quatro janelas. O programa tenta tudo, e isso só é viável com poucas janelas. O problema completo, que também escolhe *como* reordenar entre uma janela e a seguinte, é NP-difícil: os autores o provam por redução do caixeiro-viajante e propõem uma heurística [@cao2012, p. 1248, teorema 3].

Para quem escreve a consulta, a lição é barata. Use a cláusula `WINDOW` para dar nome a uma janela e reaproveitá-la: a leitura melhora, e a documentação do DuckDB diz que as funções passam a dividir a mesma arrumação dos dados [@duckdbjanela]. E desconfie de uma janela com ordem *quase* igual à outra, como `ORDER BY dia` e `ORDER BY dia DESC`. Muitas vezes, a diferença é descuido, e ela pode custar uma ordenação a mais.

# linhas
## A ordem entre filtro e janela muda o número
A parte "Quebre de propósito" mostra que o `WHERE` não aceita função de janela. Há um erro mais discreto, sem mensagem: um filtro comum colocado no lugar errado.

::: experimento Três posições para o mesmo filtro
Queremos cada mês de 2025 a partir de março, ao lado da média do **ano**. Preveja qual das três consultas erra.
```sql rodar
CREATE TABLE m (ano INTEGER, mes INTEGER, preco INTEGER);
INSERT INTO m VALUES
  (2024, 1, 10), (2024, 7, 20),
  (2025, 1, 30), (2025, 3, 60), (2025, 9, 90);

SELECT * FROM (
  SELECT *, avg(preco) OVER (PARTITION BY ano) AS media FROM m)
WHERE ano = 2025 AND mes >= 3 ORDER BY mes;

SELECT *, avg(preco) OVER (PARTITION BY ano) AS media
FROM m
WHERE ano = 2025 AND mes >= 3 ORDER BY mes;

SELECT * FROM (
  SELECT *, avg(preco) OVER (PARTITION BY ano) AS media
  FROM m WHERE ano = 2025)
WHERE mes >= 3 ORDER BY mes;
```
:::

A segunda erra: a média passa de 60 para 75, porque janeiro saiu antes da conta. A terceira filtra o ano por dentro e o mês por fora, e acerta. Por que o filtro do ano pode entrar e o do mês não?

::: teorema Integridade da partição
Seja $W$ uma janela com partição $P$ e seja $\sigma_c$ um filtro sobre colunas da tabela original. Se, em toda partição, a condição $c$ vale para todas as linhas ou para nenhuma, então filtrar antes ou depois da janela dá o mesmo resultado: $\sigma_c(W(r)) = W(\sigma_c(r))$.
:::

::: demonstracao
Tome uma partição $P_j$ de $r$. Há dois casos. Se $c$ é falsa em todas as linhas de $P_j$, à esquerda essas linhas são calculadas e depois descartadas, e à direita nem entram: nos dois lados, $P_j$ não contribui. Se $c$ é verdadeira em todas, $P_j$ chega inteira à janela da direita. O operador trata cada partição sem olhar para as outras, então a sequência $S_j$, as molduras e os valores são os mesmos dos dois lados, e à esquerda o filtro mantém todas as linhas. Reunindo as partições, os resultados coincidem. Quando a ordem tem empates, a igualdade vale para cada escolha de desempate, feita igual nos dois lados. $\blacksquare$
:::

A ideia de só permitir o que mantém ou elimina partições inteiras é de Lindner, Naumann e Lerner, que a chamam de integridade da partição [@lindner2026, p. 4 e 6 da versão aberta]. `ano = 2025` depende da coluna da partição e cumpre a condição. `mes >= 3` corta a partição ao meio.

O mesmo artigo mostra um passo adiante. Se o filtro é `data >= '2025-03-10'` e a partição é o ano, o banco não pode empurrar o filtro, mas pode empurrar um mais fraco, `ano >= 2025`, e aplicar o original no fim [@lindner2026, p. 6-7 da versão aberta]. É exatamente o que a terceira consulta faz à mão. Se o seu banco não faz sozinho, você já sabe escrever, e o plano mostra se ele fez.

## Toda posição é uma contagem
As funções de posição parecem uma coleção para decorar. Todas são contagens de linhas que vêm antes, com três respostas para o empate. Para a linha $i$, em uma partição de $n$ linhas:

| Função | Conta | Fórmula |
|---|---|---|
| `row_number` | linhas antes, com empate decidido de algum modo | $1 + a_i$ |
| `rank` | linhas estritamente antes | $1 + m_i$ |
| `dense_rank` | valores diferentes estritamente antes | $1 + d_i$ |
| `percent_rank` | `rank` levado para a escala de 0 a 1 | $m_i / (n - 1)$ |
| `cume_dist` | linhas antes ou empatadas | $e_i / n$ |

Duas identidades caem de graça. Como cada linha é menor, igual ou maior que a atual, as estritamente maiores são $n - e_i$. Logo, a posição na ordem decrescente sai da ordem crescente:

$$ \mathrm{rank}_{\downarrow}(i) = n - n \cdot \mathrm{cume\_dist}_{\uparrow}(i) + 1 $$

E `cume_dist` é a função de distribuição empírica da estatística: a fração dos dados até aquele valor. O menor valor com `cume_dist` de pelo menos 0,5 é a mediana inferior. Uma janela faz, em uma passada, o que um livro de estatística apresenta como gráfico.

::: experimento Notas empatadas e quatro grupos
Oito notas, com empates. A última coluna divide a turma em quatro grupos com `ntile(4)`. Procure duas pessoas com a mesma nota em grupos diferentes.
```sql rodar
CREATE TABLE notas (nome VARCHAR, nota INTEGER);
INSERT INTO notas VALUES ('Ari', 9), ('Bia', 8), ('Caio', 8),
  ('Dora', 8), ('Eli', 6), ('Fábio', 6), ('Gil', 4), ('Hana', 2);

SELECT nome, nota,
  rank() OVER (ORDER BY nota DESC) AS posicao,
  (8 - 8 * cume_dist() OVER (ORDER BY nota) + 1)::INTEGER
    AS pela_identidade,
  dense_rank() OVER (ORDER BY nota DESC) AS densa,
  round(percent_rank() OVER (ORDER BY nota DESC), 2) AS relativa,
  ntile(4) OVER (ORDER BY nota DESC, nome) AS grupo
FROM notas
ORDER BY nota DESC, nome;
```
:::

Bia e Caio têm nota 8 e caem em grupos diferentes, porque `ntile` promete grupos de tamanho parecido e não promete tratar iguais do mesmo jeito. Se o grupo decide bolsa, bônus ou limite de crédito, isso é uma injustiça criada pela ordem alfabética do desempate. Nesses casos, defina os grupos por faixas de valor ou por `cume_dist`, em que empatados ficam sempre juntos.

## Por dentro da árvore: poucos blocos cobrem qualquer moldura
O experimento contou os passos. Falta provar que o número de blocos é sempre pequeno.

::: teorema Cobertura por blocos
Seja uma sequência de $n = 2^h$ valores, com $h \ge 1$, e uma árvore em que cada nó de nível $k$ guarda o agregado de um bloco de $2^k$ valores vizinhos, começando em um múltiplo de $2^k$. Todo intervalo de posições pode ser escrito como união de no máximo $2h$ blocos separados.
:::

::: demonstracao
Trabalhe de baixo para cima com um intervalo $[a, b)$ de blocos do nível $k$, começando em $k = 0$. Se $a$ é ímpar, o bloco $a$ é o filho direito do seu pai, e o pai começa fora do intervalo. Use o bloco $a$ e avance para $a + 1$. Se $b$ é ímpar, o bloco $b - 1$ é um filho esquerdo cujo irmão está fora; use-o e recue para $b - 1$. Agora $a$ e $b$ são pares, e o que resta é uma união exata de blocos do nível $k + 1$, o intervalo $[a/2, b/2)$. Repita até o intervalo ficar vazio.

Cada nível contribui com no máximo dois blocos. Falta contar os níveis. No nível $h$ existe um bloco só, a raiz, e ela só é usada quando o intervalo é a sequência inteira; nesse caso, nenhum nível abaixo usou blocos, e o total é 1. Nos outros casos, os blocos vêm dos níveis de 0 a $h - 1$, e o total é no máximo $2h$. $\blacksquare$
:::

```svg alt="Árvore de segmentos sobre oito valores: 5, 7, 3, 10, 6, 2, 8 e 4. Os blocos de dois somam 12, 13, 8 e 12; os de quatro somam 25 e 20; a raiz soma 45. Para a moldura da segunda à sétima posição, estão destacados o 7, o bloco 13, o bloco 8 e o 8" legenda="A moldura vai da segunda à sétima posição. Quatro blocos destacados em amarelo a cobrem: 7 + 13 + 8 + 8 = 36. Os seis valores não precisam ser somados um a um."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><g stroke="#64748b" stroke-width="2"><path d="M200 42L108 86M200 42L292 86M108 106L62 150M108 106L154 150M292 106L246 150M292 106L338 150M62 170L39 208M62 170L85 208M154 170L131 208M154 170L177 208M246 170L223 208M246 170L269 208M338 170L315 208M338 170L361 208"/></g><g fill="#17202c" stroke="#6aaeff" stroke-width="1.5"><rect x="176" y="18" width="48" height="28" rx="5"/><rect x="84" y="82" width="48" height="28" rx="5"/><rect x="268" y="82" width="48" height="28" rx="5"/><rect x="40" y="146" width="44" height="28" rx="5"/><rect x="316" y="146" width="44" height="28" rx="5"/><rect x="21" y="206" width="36" height="28" rx="5"/><rect x="113" y="206" width="36" height="28" rx="5"/><rect x="159" y="206" width="36" height="28" rx="5"/><rect x="205" y="206" width="36" height="28" rx="5"/><rect x="251" y="206" width="36" height="28" rx="5"/><rect x="343" y="206" width="36" height="28" rx="5"/></g><g fill="#3b3413" stroke="#facc15" stroke-width="3"><rect x="67" y="206" width="36" height="28" rx="5"/><rect x="132" y="146" width="44" height="28" rx="5"/><rect x="224" y="146" width="44" height="28" rx="5"/><rect x="297" y="206" width="36" height="28" rx="5"/></g><g font-size="16" fill="#e6edf3" text-anchor="middle"><text x="200" y="38">45</text><text x="108" y="102">25</text><text x="292" y="102">20</text><text x="62" y="166">12</text><text x="154" y="166">13</text><text x="246" y="166">8</text><text x="338" y="166">12</text><text x="39" y="226">5</text><text x="85" y="226">7</text><text x="131" y="226">3</text><text x="177" y="226">10</text><text x="223" y="226">6</text><text x="269" y="226">2</text><text x="315" y="226">8</text><text x="361" y="226">4</text></g><path d="M67 246H333" stroke="#facc15" stroke-width="4" stroke-linecap="round"/></svg>
```

A prova só usou uma propriedade do agregado: juntar blocos vizinhos na ordem dá o resultado do trecho todo. É a **associatividade**. Soma, contagem, mínimo e máximo têm. A média não tem diretamente, mas o par (soma, contagem) tem, e a divisão fica para o fim.

Na prática, a árvore não usa blocos de 2. Com blocos de 16, a memória extra medida caiu de 50% para 3,3% do tamanho dos dados, e foi a escolha recomendada pelos autores [@leis2015, p. 1067].

## Duas pilhas dão o máximo móvel sem nunca desfazer
O máximo não tem volta. Se o maior valor sai da moldura, nenhuma subtração revela o segundo maior. Tangwongsan e colegas classificam os agregados por essa propriedade: soma, contagem, média e desvio são **invertíveis**; máximo, mínimo e vários resumos aproximados não são [@tangwongsan2020, p. 1, tabela 1].

O truque das duas pilhas trata a moldura como uma fila. Quem chega entra na pilha de trás. Quem sai deixa a pilha da frente. Cada item guarda, junto com o valor, o agregado de tudo o que está abaixo dele na própria pilha. O agregado da moldura é a combinação dos dois topos. Quando a pilha da frente esvazia, a de trás é virada sobre ela, de uma vez.

```svg alt="Duas pilhas deitadas lado a lado. A da frente guarda 6, 2 e 5 com os máximos 6, 5 e 5. A de trás guarda 3 e 4 com os máximos 3 e 4. Os topos, 6 e 4, se combinam no máximo 6" legenda="A moldura é 6, 2, 5, 3, 4. Embaixo de cada valor está o máximo dali até a base da pilha, no centro. O maior entre os dois topos, 6 e 4, é a resposta: 6."
<svg viewBox="0 0 400 236" font-family="system-ui"><rect width="400" height="236" fill="#0f1419"/><text x="110" y="28" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">pilha da frente</text><text x="290" y="28" fill="#c084fc" font-size="16" text-anchor="middle" font-weight="700">pilha de trás</text><g fill="#17202c" stroke-width="2"><g stroke="#34d399"><rect x="24" y="48" width="54" height="70" rx="6"/><rect x="82" y="48" width="54" height="70" rx="6"/><rect x="140" y="48" width="54" height="70" rx="6"/></g><g stroke="#c084fc"><rect x="206" y="48" width="54" height="70" rx="6"/><rect x="264" y="48" width="54" height="70" rx="6"/></g></g><path d="M200 42V126" stroke="#a9b7c6" stroke-width="3"/><g font-size="19" font-weight="700" fill="#e6edf3" text-anchor="middle"><text x="51" y="74">6</text><text x="109" y="74">2</text><text x="167" y="74">5</text><text x="233" y="74">3</text><text x="291" y="74">4</text></g><g font-size="15" fill="#facc15" text-anchor="middle"><text x="51" y="106">máx 6</text><text x="109" y="106">máx 5</text><text x="167" y="106">máx 5</text><text x="233" y="106">máx 3</text><text x="291" y="106">máx 4</text></g><path d="M51 122V170H170M291 122V170H230" fill="none" stroke="#facc15" stroke-width="2.5"/><rect x="160" y="152" width="80" height="36" rx="8" fill="#3b3413" stroke="#facc15" stroke-width="2.5"/><text x="200" y="176" fill="#e6edf3" font-size="17" text-anchor="middle" font-weight="700">máx 6</text><text x="24" y="218" fill="#a9b7c6" font-size="15">sai por aqui</text><text x="376" y="218" fill="#a9b7c6" font-size="15" text-anchor="end">entra por aqui</text></svg>
```

::: teorema Custo das duas pilhas
Em uma sequência de $n$ linhas com uma moldura que só avança, o método das duas pilhas faz no máximo $3n$ combinações, qualquer que seja o tamanho da moldura.
:::

::: demonstracao
Cobre cada combinação de uma linha. Ao entrar na pilha de trás, a linha é combinada no máximo uma vez, com o topo. Quando a pilha é virada, ela é combinada no máximo mais uma vez, ao chegar à da frente. Ela só passa por isso uma vez na vida, porque da frente só sai. E a resposta de cada linha exige no máximo uma combinação, entre os dois topos. São até três por linha, e $3n$ no total. $\blacksquare$
:::

Confira no experimento: para a moldura de 256, foram 11.730 combinações, abaixo de $3 \cdot 4096 = 12.288$. O custo é baixo *em média*. Uma linha isolada pode pagar a virada inteira. Em um relatório, ninguém nota. Em um sistema que responde evento por evento, é um pico de espera, e foi para eliminá-lo que os mesmos autores criaram uma variante com custo constante no pior caso [@tangwongsan2020, p. 1-2].

## Desfazer uma soma com decimais pode destruir o resultado
A estratégia de somar e subtrair é a mais barata para somas, e tem uma armadilha. Números de ponto flutuante guardam uma quantidade fixa de algarismos. Somar um valor enorme apaga os pequenos, e subtrair o enorme depois não os traz de volta.

::: experimento Um valor gigante que passa pela moldura
A moldura tem duas linhas. Um valor de $10^{16}$ entra e, duas linhas depois, sai. Preveja o que sobra em cada método.
```python rodar
def com_volta(v, f):
    soma, saida = 0, []
    for i, x in enumerate(v):
        soma += x
        if i >= f:
            soma -= v[i - f]
        saida.append(soma)
    return saida


def do_zero(v, f):
    saida = []
    for i in range(len(v)):
        saida.append(sum(v[max(0, i - f + 1) : i + 1]))
    return saida


reais = [0.1, 1e16, 0.1, 0.1, 0.1]
print("com volta:", com_volta(reais, 2))
print("do zero:  ", do_zero(reais, 2))
centavos = [10, 10**18, 10, 10, 10]
iguais = com_volta(centavos, 2) == do_zero(centavos, 2)
print("inteiros iguais?", iguais)
```
:::

O gigante já foi embora, e a soma com volta continua em zero para sempre. O erro não se corrige sozinho. A documentação do PostgreSQL traz um exemplo do mesmo tipo e, por isso, desaconselha a função inversa para somas de ponto flutuante [@pgmovel]. Com inteiros, a conta é exata.

A consequência prática é dupla. Dinheiro vai em inteiro de centavos ou em `DECIMAL`, e não em ponto flutuante. E, quando for preciso somar decimais em sequência, existe a soma compensada de Kahan, que guarda o erro de cada passo e o devolve no seguinte; Goldberg mostra que ela reduz a perturbação de cada parcela de algo proporcional a $n$ para cerca de duas unidades de arredondamento [@goldberg1991, teorema 8]. Ela melhora a soma; não torna segura qualquer subtração.

## Quando a fila não cabe na memória, a ordenação vai e volta do disco
O modelo da parte "Rode e observe" supôs que tudo cabe na memória. Quando não cabe, o banco ordena pedaços, grava-os e depois os intercala. Com $B$ blocos de dados, $M$ blocos de memória e intercalação de $F$ pedaços por vez, Cao e colegas estimam o custo de disco da ordenação completa assim [@cao2012, p. 1247]:

$$ 2B \left( \left\lceil \log_F \frac{B}{2M} \right\rceil + 1 \right) $$

O logaritmo anda aos saltos. Em uma tabela de 14,3 GB com 72 milhões de linhas, o número de passadas de intercalação caiu de 6 para 1 quando a memória passou de 10 para 150 MB [@cao2012, p. 1252]. Um pouco mais de memória pode não mudar nada, ou cortar uma passada inteira.

Os autores propõem separar antes as linhas por espalhamento da partição e ordenar cada balde sozinho. O tempo fica quase estável com pouca memória, e perde um pouco quando a memória sobra, porque separar custa ao menos uma ida ao disco [@cao2012, p. 1252]. Há uma terceira situação, a melhor de todas. Se a tabela já chega agrupada pela partição, ordena-se um grupo por vez, e o custo cai de $n \log n$ para $n \log (n/k)$, com $k$ grupos [@cao2012, p. 1248]. É um motivo concreto para gravar os dados já arrumados pela coluna que as janelas usam, tema da aula [aula:particao].

Os números são de 2012, em uma máquina com 4 GB de memória e disco magnético. O formato da curva continua útil; os tempos, não.

## Agregados que não se resumem exigem outra memória
Soma e máximo cabem em um número por bloco. Mediana, moda e contagem de distintos não: nenhum resumo de tamanho fixo permite combinar dois blocos com exatidão. Wesley e Xu os chamam, como a literatura de cubos, de **holísticos** [@wesley2016, p. 1222-1223]. A aula [aula:groupby] trata dessa classificação no agrupamento; aqui interessa o que muda quando a moldura anda.

A ideia deles é carregar o estado de uma moldura para a próxima. Para contar distintos, mantém-se uma tabela "valor, quantas vezes": quem entra soma um, quem sai subtrai um, e a resposta é o número de valores com contagem positiva. O ganho relatado sobre recomeçar do zero é, em geral, de cerca de 10 vezes [@wesley2016, p. 1221].

Há uma sutileza que só aparece com dados reais. Quando a contagem de um valor chega a zero, apaga-se a entrada ou guarda-se o lugar? Depende da relação entre o valor e a ordem. Cidades de entrega ao longo do ano voltam sempre: guarde. Datas de envio ao longo do ano nunca voltam: apague, senão a tabela cresce sem parar [@wesley2016, p. 1224-1225]. O algoritmo certo depende de uma correlação que o texto da consulta não mostra. É mais um caso em que o banco precisa observar os dados enquanto trabalha.

## Os três primeiros de cada grupo não exigem ordenar tudo
"Os três maiores de cada loja" é uma das perguntas mais comuns com janela. Escrita com `row_number` e filtro, a consulta ordena todas as linhas e joga fora quase todas. Dá para evitar.

::: lema Poda segura
Fixe uma partição e um inteiro $k$. Se, ao ler as linhas em qualquer ordem, já foram vistas $k$ linhas que vêm antes de $x$ na ordem da janela, então `row_number` de $x$ será maior que $k$, e $x$ pode ser descartada.
:::

::: demonstracao
O número de $x$ é 1 mais a quantidade de linhas da partição que vêm antes dela. As linhas que ainda serão lidas só podem aumentar essa quantidade. Se já há $k$, o número final é no mínimo $k + 1$. E descartar $x$ não altera quem é aprovado: as $k$ linhas que a precedem continuam presentes, ou foram descartadas por haver outras $k$ antes delas. $\blacksquare$
:::

Um **monte** (*heap*) com as $k$ melhores linhas vistas até agora aplica o lema com um teste por linha.

::: experimento Quantas linhas chegam a entrar no monte
Os valores estão embaralhados por uma regra fixa. O programa compara o custo aproximado de ordenar com o de manter as três maiores.
```python rodar
import heapq
from math import ceil, log2


def comparacoes_ordenar(n):
    return n * ceil(log2(n))


def poda(valores, k):
    monte, entradas = [], 0
    for v in valores:
        if len(monte) < k:
            heapq.heappush(monte, v)
            entradas += 1
        elif v > monte[0]:
            heapq.heapreplace(monte, v)
            entradas += 1
    return sorted(monte, reverse=True), entradas


def misturados(n):
    return [(i * 7919) % 10007 for i in range(n)]


for n in (100, 1000, 10000):
    v = misturados(n)
    melhores, entradas = poda(v, 3)
    assert melhores == sorted(v, reverse=True)[:3]
    print(
        f"{n:6} linhas: ordenar ~{comparacoes_ordenar(n):7}"
        f"  poda: {n - 3} testes, {entradas} entradas"
    )
```
:::

Em 10 mil linhas, 22 entram no monte. O trabalho cai de $n \log n$ para perto de $n$.

Lindner, Naumann e Lerner puseram essa poda dentro do operador de janela do DuckDB. O ganho máximo foi de 9 vezes, com 100 milhões de linhas e 10 partições. Com partições minúsculas, a manutenção dos montes custa mais do que poupa, e a versão sem freio passou de três vezes o tempo original; por isso a versão final estima o número de partições durante a execução e desliga a poda quando ela não compensa [@lindner2026, p. 9-10 da versão aberta]. Eles também dão nome à propriedade que autoriza o corte: um filtro que, uma vez falso na ordem da janela, continua falso até o fim da partição. `rank() <= 3` tem essa propriedade; um acumulado de valores não negativos menor que um teto, também [@lindner2026, p. 7-8 da versão aberta].

Com `rank` há um detalhe: empatados na posição 3 passam todos, e o monte precisa guardar os empates.

## Sem partição, a fila única precisa ser quebrada de outro jeito
Com muitas partições, cada processador cuida de algumas. Sem `PARTITION BY`, ou com uma partição gigante, essa divisão é insuficiente. Leis e colegas criaram dados em que metade das linhas estava em uma partição, um quarto em outra, e assim por diante. Dividindo só por partição, a aceleração foi de 1,9 vez; dividindo também por dentro das grandes, 5,9 vezes, em uma máquina de 6 núcleos [@leis2015, p. 1066].

Dividir por dentro um acumulado parece impossível, já que cada valor depende do anterior. A associatividade resolve de novo. Corte a fila em blocos, some cada bloco em paralelo, acumule os totais dos blocos e, por fim, percorra cada bloco em paralelo começando do total dos anteriores:

$$ s_i = \underbrace{\sum_{b < B(i)} T_b}_{\text{blocos anteriores}} \;+\; \underbrace{\sum_{j \in B(i),\ j \le i} v_j}_{\text{dentro do bloco}} $$

Lê-se tudo duas vezes, e quase tudo pode ser feito ao mesmo tempo. O Oracle descreveu em 2013 uma solução do mesmo espírito para muitas máquinas: calcular a janela em pedaços e juntar em uma segunda etapa. A empresa relata ganhos de até 20 vezes nos seus testes, sobre consultas escolhidas por ela [@bellamkonda2013, p. 1106 e 1112].

## Ilhas e sessões: duas receitas que saem da definição
Uma sequência de dias seguidos de presença é uma **ilha**; o vazio entre duas é uma lacuna. Achar ilhas sem janela é penoso. Com `row_number`, há uma igualdade que faz o trabalho.

::: lema O deslocamento marca a ilha
Sejam $d_1 < d_2 < \dots < d_n$ dias inteiros, sem repetição. Então $d_i - i$ nunca diminui quando $i$ cresce, e dois dias têm o mesmo valor de $d_i - i$ exatamente quando não há dia faltando entre eles.
:::

::: demonstracao
A diferença entre dois vizinhos é $(d_{i+1} - (i+1)) - (d_i - i) = d_{i+1} - d_i - 1$. Como os dias são inteiros e crescentes, ela é 0 se os dias são seguidos e positiva se há lacuna. Somando ao longo de um trecho, o valor em $j$ é igual ao de $i$ se e somente se todas as parcelas entre eles são zero, isto é, se nenhum dia falta. $\blacksquare$
:::

::: experimento Dias seguidos e visitas de até 30 minutos
A primeira consulta usa o lema. A segunda divide cliques em sessões: uma sessão nova começa quando passam mais de 30 minutos sem clique.
```sql rodar
CREATE TABLE presenca (pessoa VARCHAR, dia INTEGER);
INSERT INTO presenca VALUES ('Nara', 1), ('Nara', 2), ('Nara', 3),
  ('Nara', 6), ('Nara', 7), ('Teo', 2), ('Teo', 4), ('Teo', 5);

WITH marcados AS (
  SELECT *, dia - row_number()
    OVER (PARTITION BY pessoa ORDER BY dia) AS ilha
  FROM presenca
)
SELECT pessoa, min(dia) AS inicio, max(dia) AS fim,
       count(*) AS dias
FROM marcados GROUP BY pessoa, ilha ORDER BY pessoa, inicio;

CREATE TABLE cliques (quem VARCHAR, minuto INTEGER);
INSERT INTO cliques VALUES ('Iara', 0), ('Iara', 5), ('Iara', 20),
  ('Iara', 60), ('Iara', 62), ('Bento', 10), ('Bento', 45);

WITH inicios AS (
  SELECT *, CASE WHEN minuto - lag(minuto) OVER w <= 30
                 THEN 0 ELSE 1 END AS nova
  FROM cliques WINDOW w AS (PARTITION BY quem ORDER BY minuto)
), sessoes AS (
  SELECT *, sum(nova) OVER (PARTITION BY quem
                            ORDER BY minuto) AS sessao
  FROM inicios
)
SELECT quem, sessao, count(*) AS cliques,
       max(minuto) - min(minuto) AS duracao
FROM sessoes GROUP BY quem, sessao ORDER BY quem, sessao;
```
:::

```svg alt="Gráfico com o número da linha na horizontal e o dia na vertical. Os dias 1, 2 e 3 ficam em uma diagonal; os dias 6 e 7 ficam em outra diagonal, dois dias acima" legenda="Dias seguidos sobem um por linha e ficam na mesma diagonal. Uma lacuna empurra os seguintes para outra diagonal. O valor dia menos linha diz qual é ela: 0 para a primeira ilha de Nara, 2 para a segunda."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><path d="M62 20V222H380" fill="none" stroke="#a9b7c6" stroke-width="2"/><g font-size="15" fill="#a9b7c6"><g text-anchor="end"><text x="54" y="203">1</text><text x="54" y="175">2</text><text x="54" y="147">3</text><text x="54" y="119">4</text><text x="54" y="91">5</text><text x="54" y="63">6</text><text x="54" y="35">7</text></g><g text-anchor="middle"><text x="100" y="242">1</text><text x="160" y="242">2</text><text x="220" y="242">3</text><text x="280" y="242">4</text><text x="340" y="242">5</text><text x="220" y="263">número da linha</text></g><text x="70" y="22">dia</text></g><path d="M85 205L235 135" stroke="#34d399" stroke-width="26" stroke-linecap="round" opacity=".28"/><path d="M266 65L354 24" stroke="#f472b6" stroke-width="26" stroke-linecap="round" opacity=".28"/><g fill="#34d399"><circle cx="100" cy="198" r="8"/><circle cx="160" cy="170" r="8"/><circle cx="220" cy="142" r="8"/></g><g fill="#f472b6"><rect x="272" y="50" width="16" height="16"/><rect x="332" y="22" width="16" height="16"/></g><text x="200" y="196" fill="#34d399" font-size="16" font-weight="700">dia - linha = 0</text><text x="130" y="60" fill="#f472b6" font-size="16" font-weight="700">dia - linha = 2</text></svg>
```

O padrão da segunda consulta vale guardar: marque com 1 o começo de cada trecho, e some as marcas. O acumulado vira o número do trecho. A primeira linha de cada pessoa não tem anterior, `lag` devolve nulo, a comparação não é verdadeira, e o `ELSE` a marca como começo. Aqui o nulo ajudou, mas de propósito, e isso merece um comentário no código real. Quando o padrão procurado tem várias etapas, como "três quedas e uma alta", a aula [aula:cep] mostra ferramentas próprias.
# quebre
## Seis defeitos que não geram mensagem
O erro da aula, janela dentro do `WHERE`, é o mais gentil: o banco recusa. Os seguintes devolvem uma tabela com cara de certa.

| Defeito | O que se vê | Defesa |
|---|---|---|
| Desempate ausente em `row_number` | a linha escolhida muda entre execuções | acrescentar uma coluna única à ordem |
| Moldura padrão com empate | o acumulado salta | escrever `ROWS` e desempatar, ou aceitar `RANGE` de propósito |
| `ROWS` com dias faltando | "7 dias" cobre três semanas | usar `RANGE` com intervalo, ou completar o calendário |
| Filtro antes da janela | média ou total calculado sobre parte do grupo | filtrar por fora, salvo pela coluna da partição |
| Total repetido somado de novo | valor multiplicado pelo número de linhas | agregar antes, ou nunca somar a coluna de total |
| Janela que olha o futuro | previsão boa demais no teste | terminar a moldura em `1 PRECEDING` |

### Empate sem desempate é sorteio
`row_number() OVER (PARTITION BY loja ORDER BY dia)` com duas vendas no mesmo dia tem duas respostas corretas. O banco escolhe uma, e a escolha pode mudar com o número de processadores, com a versão ou com a ordem de gravação. Na linguagem de Bača, quando partição e ordem juntas não identificam uma linha, `row_number` não é determinístico; se identificam, `row_number`, `rank` e `dense_rank` dão o mesmo resultado [@baca2024, p. 2166].

Esse defeito é especialmente ruim em cargas que rodam de novo. Uma etapa que tira duplicatas com `row_number() = 1` pode guardar hoje uma versão do registro e amanhã outra, sem que nada tenha mudado na origem. A aula [aula:incremental] usa essa técnica; a ordem dela precisa terminar em uma coluna única.

### Três linhas não são três dias
::: experimento A chuva que não aconteceu junto
O pluviômetro ficou sem registro de 4 a 7 de março. As duas colunas querem "chuva em três dias".
```sql rodar
CREATE TABLE leituras (dia DATE, chuva INTEGER);
INSERT INTO leituras VALUES
  ('2026-03-01', 10), ('2026-03-02', 0), ('2026-03-03', 20),
  ('2026-03-08', 30), ('2026-03-09', 0);

SELECT dia::VARCHAR AS dia, chuva,
  sum(chuva) OVER (ORDER BY dia
    ROWS BETWEEN 2 PRECEDING AND CURRENT ROW) AS tres_linhas,
  sum(chuva) OVER (ORDER BY dia
    RANGE BETWEEN INTERVAL 2 DAYS PRECEDING
              AND CURRENT ROW) AS tres_dias
FROM leituras
ORDER BY dia;
```
:::

No dia 8, a primeira coluna diz 50 mm e a segunda, 30. Se um alerta de alagamento dispara acima de 40, a primeira gera um alarme falso. E a segunda também não é a verdade inteira: ela soma o que foi medido, e os dias 6 e 7 não foram. Uma terceira coluna, com `count(*)` na mesma moldura, mostra que a soma do dia 8 vem de uma leitura só. O número e a cobertura dele andam juntos.

### A janela que conhece o futuro
Modelos de previsão usam janelas para criar colunas, como a média dos últimos meses. Um `OVER ()` ou uma moldura que inclui a linha atual coloca na entrada do modelo parte da resposta.

::: experimento Três médias, uma só honesta para prever
Queremos prever o valor de cada mês com o que se sabia **antes** dele. O mês 4 teve um pico.
```sql rodar
CREATE TABLE s (mes INTEGER, v INTEGER);
INSERT INTO s VALUES (1, 10), (2, 12), (3, 11), (4, 40);

SELECT mes, v,
  avg(v) OVER () AS tudo,
  avg(v) OVER (ORDER BY mes) AS ate_agora,
  avg(v) OVER (ORDER BY mes
    ROWS BETWEEN UNBOUNDED PRECEDING
             AND 1 PRECEDING) AS so_passado
FROM s
ORDER BY mes;
```
:::

`tudo` já sabe do pico no mês 1. `ate_agora` sabe do pico no próprio mês 4. A última é a única que poderia ter sido calculada a tempo, e no primeiro mês ela é nula, o que também é honesto: não havia passado.

A tese de Discola Junior, na Universidade Federal de São Carlos, sobre previsão de explosões solares, mostra a disciplina completa. Cada exemplo tem três trechos separados: a **janela atual**, com os dados de entrada; o **salto**, o intervalo entre o último dado e o período previsto; e a **janela futura**, de onde sai a resposta [@discola2019, p. 102]. O salto é o que equipes costumam esquecer. Se o dado de ontem só fica pronto amanhã, a moldura não pode terminar em `1 PRECEDING`: precisa terminar antes.

## `PARTITION BY` escolhe quem compete com quem
Os defeitos acima são da consulta. Este mora na escolha da partição, e a consulta está certa nos dois casos. A rede de farmácias, as pessoas e os números desta cena são fictícios.

Raul, diretor comercial, quer um ranking das lojas pela venda diária por atendente, em reais, impresso no mural de cada uma. Yara, que cuida dos dados, escreveu a coluna dele e acrescentou outra:

```sql rodar
CREATE TABLE lojas (loja VARCHAR, porte VARCHAR, venda INTEGER);
INSERT INTO lojas VALUES ('Central', 'grande', 900),
  ('Estação', 'grande', 840), ('Shopping', 'grande', 780),
  ('Vila', 'pequena', 610), ('Morro', 'pequena', 570),
  ('Ponte', 'pequena', 520);

SELECT loja, porte, venda,
  rank() OVER (ORDER BY venda DESC) AS geral,
  rank() OVER (PARTITION BY porte ORDER BY venda DESC) AS no_porte
FROM lojas ORDER BY geral;
```

Sidnei gerencia a Vila. Na coluna `geral`, ele é o quarto e nunca passou disso em dois anos. Em `no_porte`, é o primeiro. Perla gerencia a Shopping: terceira de seis em uma coluna, **última do grupo** na outra. Os dois trabalham igual nas duas tabelas. O que mudou foi com quem são comparados.

Sidnei pediu a partição: a loja dele não tem estacionamento nem balcão de cosméticos, e por isso o atendente vende menos. Perla foi contra: "então a Vila vende 610 e é campeã, e eu vendo 780 e sou a pior?". Raul não gosta de duas colunas porque quer uma mensagem que se entenda de longe, e porque desconfia, com alguma razão, de que toda loja vai pedir uma partição em que ganhe. Por bairro, por idade do prédio, por número de vitrines: com seis partições de uma loja, há seis campeãs.

### O critério tem de existir antes do resultado
Yara propôs a Raul uma pergunta para fechar a partição: **o que a gerente não pode mudar, e que mexe com o número?** O porte passa. O bairro também, talvez, e falta medir. A arrumação da vitrine não passa, porque é trabalho dela.

| Caminho | A favor | O que se perde |
|---|---|---|
| Só a coluna geral, no mural | uma mensagem, um primeiro lugar | as três pequenas aprendem que não há o que fazer |
| Só por porte, no mural | compara quem se parece | some que a rede vende mais nas grandes, e alguém passa a ser a última de três |
| Cada gerente recebe a sua posição no porte e a distância até a loja de cima; Raul vê tudo | a informação chega a quem pode agir | não há festa no mural, e quem gosta de disputa perde o jogo |

Ficou a terceira, com o porte definido por metragem e escrito antes de rodar o mês. Raul cedeu contrariado. A equipe da Central, que comemorava o primeiro lugar no café, reclamou da perda, e era uma perda de verdade. Yara também mostrou a ele algo que o ranking escondia: a diferença entre Vila e Morro é de 40 reais por atendente, menor do que a variação da própria Vila entre uma semana e outra. A posição troca, e a loja não mudou. A razão está em [aula:groupby], na parte sobre os extremos do ranking.

### Mostrar a posição ajuda? Depende de quem está olhando
Dois estudos em empresas de verdade apontam para lados opostos.

Jordi Blanes i Vidal e Mareike Nossol acompanharam uma firma que pagava por produção e, a certa altura, passou a contar a cada pessoa a sua posição em salário e produtividade. A produtividade subiu, e a alta durou [@blanes2011]. Lemos o resumo.

Oriana Bandiera, Iwan Barankay e Imran Rasul trabalharam com colhedores de fruta no Reino Unido, em equipes de cinco. Quando a empresa passou a expor o resultado diário de cada equipe, a produtividade média **caiu** 14%, e a queda ficou nas equipes de baixo [@bandiera2013, p. 5 e 7 do PDF]. O ranking mudou com quem as pessoas queriam trabalhar: elas trocaram amigos por gente do mesmo nível, e a ajuda entre amigos se perdeu. Um prêmio em dinheiro, somado ao ranking, elevou a produtividade, e só nas equipes do topo.

Os desenhos diferem. No primeiro, cada pessoa recebia a própria posição. No segundo, um gráfico ficava à vista de todos, e o grupo se refazia toda semana. Não houve sorteio entre grupos no segundo. Nenhum trata de farmácia. O que sustenta a escolha de Yara é a lição em comum: publicar uma posição é mexer no trabalho, e não um modo neutro de mostrar uma coluna. Quando a linha do ranking é uma pessoa, há ainda a lei. Um caso julgado no Brasil está em [aula:goodhart].

::: exercicio A última linha
Uma escola de idiomas quer publicar as doze professoras por ordem da nota média dada pelos alunos. Uma delas só ensina turmas de iniciantes às seis da manhã. A coordenadora pediu a consulta para hoje. Diga que partição e que coluna a mais você usaria, e escreva o que diria a ela em até quatro frases.
:::
::: solucao
Partição por nível e turno, se houver ao menos algumas turmas em cada casa; com uma professora por casa, a posição não quer dizer nada, e é melhor não numerar. A coluna a mais é `count(*)` de respostas na mesma partição.

Uma versão: "A consulta fica pronta hoje. Sugiro mandar a cada professora a nota dela, o número de respostas e a média do mesmo nível e turno, sem publicar a lista. As seis turmas da manhã têm 9 respostas em média, e com isso duas opiniões mudam três posições. Se a ideia é achar quem precisa de apoio, comece comigo pelas quatro com queda em dois semestres seguidos."

**Correção, de 0 a 5.** A partição usa algo que a professora não controla (1). Reconhece quando o grupo é pequeno demais para numerar (1). Mostra o tamanho ao lado da nota (1). Propõe um destino diferente do mural, com motivo (1). Atende ao que a coordenadora precisa, em vez de só recusar (1).
:::

**Um degrau acima.** Uma principal exige que toda posição publicada traga a partição no título, "3ª de 3 entre as grandes", e que a regra da partição seja escrita antes do mês. Uma diretora pergunta o que vai fazer com a última linha. Se a resposta é "ajudar", ela não precisa de mural. Se é "cobrar", precisa saber primeiro se a gerente tem como mudar o número.

## Quando a janela é o plano errado
A janela virou a recomendação padrão, e por bons motivos. Em 2003, uma equipe da IBM apresentou uma reescrita que troca certas subconsultas correlacionadas por agregação em janela, para eliminar leituras repetidas da mesma tabela [@zuzarte2003]. Durante duas décadas, a literatura caminhou nessa direção.

Bača defendeu o caminho contrário em 2024. Quando um filtro externo deixa passar poucas linhas, calcular a janela para a tabela inteira é desperdício. Uma junção da tabela com ela mesma pode buscar por índice só o necessário. Nos testes dele, em quatro bancos, a junção chegou a ser mais de dez vezes mais rápida [@baca2024, p. 2173].

O mesmo artigo mostra o preço. Uma das formas de junção estourou o limite de cinco minutos em 77% dos testes no PostgreSQL, enquanto a consulta com janela nunca o alcançou [@baca2024, p. 2170, tabela 2]. A janela é *robusta*: raramente é a melhor, raramente é um desastre. A junção é *arriscada*: ótima ou terrível, conforme o filtro e o índice.

Os testes têm limites que o autor declara: dados sintéticos, um ou dez milhões de linhas, tudo em memória e sem nulos. A ausência de nulos não é detalhe.

::: experimento A reescrita que perde linhas com nulo
As duas consultas pedem "a linha de menor `t` em cada `p`", considerando nulo como o menor. Uma usa janela, a outra junta com o mínimo de cada grupo.
```sql rodar
CREATE TABLE z (p INTEGER, t INTEGER, x VARCHAR);
INSERT INTO z VALUES (1, 5, 'a'), (1, 5, 'b'), (1, 9, 'c'),
  (2, NULL, 'd'), (2, 3, 'e'), (NULL, 1, 'f');

SELECT p, t, x FROM (
  SELECT *, rank() OVER (PARTITION BY p
                         ORDER BY t NULLS FIRST) AS r
  FROM z)
WHERE r = 1 ORDER BY x;

SELECT z.p, z.t, z.x
FROM z JOIN (SELECT p, min(t) AS t FROM z GROUP BY p) AS m
  ON z.p = m.p AND z.t = m.t
ORDER BY x;
```
:::

A junção troca `d` por `e`, porque `min` ignora nulo, e perde `f`, porque `NULL = NULL` não é verdadeiro. Quem reescreve por desempenho precisa provar que as colunas não têm nulo ou tratar os dois casos.

## O que as medidas não provam
::: limite Leia os ganhos com o tamanho da amostra
Os números de aceleração desta aula vêm de poucos sistemas, quase sempre com dados sintéticos e consultas escritas para exibir o efeito. Leis e colegas tentaram usar um conjunto de testes padrão e desistiram, porque as junções dominavam o tempo e as janelas eram simples demais [@leis2015, p. 1065]. Isso é uma informação sobre o seu caso também: em uma consulta com junções grandes, melhorar a janela pode não mudar nada que se perceba.

Os 40,7 vezes do artigo de 2026 pertencem a uma moldura de uma linha só, que o otimizador substitui pela própria coluna. Os autores dizem que uma pessoa não escreveria essa consulta, mas um programa pode escrever [@lindner2026, p. 1 e 9 da versão aberta]. Não é o ganho que se deve esperar de uma média móvel.

Quanto isso pesa no mundo? Nos registros de dois clientes grandes da SAP, consultas com janela responderam por até 9,5% do tempo total de execução [@lindner2026, p. 1 da versão aberta]. São dois clientes, escolhidos por quem fez o estudo. No Snowflake, janelas aparecem em 11% das consultas de painel, e são 0,6% dos operadores executados [@szlang2025, p. 5128, tabelas 1 e 2]. As duas porcentagens não se contradizem: a primeira conta consultas, e a segunda conta peças dentro delas.
:::

# agora
## Exercícios do básico ao de qualificação
Tente cada um antes de abrir a solução. As respostas foram conferidas com execução quando há número.

::: exercicio Molduras à mão
Uma partição tem, em ordem, os dias 1, 1, 2, 5 e os valores 4, 6, 10, 3. Sem rodar, dê o resultado de `sum(valor)` com `ORDER BY dia` para: (a) a moldura padrão; (b) `RANGE BETWEEN 1 PRECEDING AND 1 FOLLOWING`; (c) `GROUPS BETWEEN 1 PRECEDING AND 1 FOLLOWING`.
:::
::: solucao
(a) Os dois dias 1 são empatados: 10, 10. Depois 20 e 23.
(b) Dia 1 vê os dias de 0 a 2: 4 + 6 + 10 = 20, nas duas linhas. Dia 2 vê de 1 a 3: 20. Dia 5 vê de 4 a 6: 3.
(c) O grupo do dia 1 vê a si mesmo e o do dia 2: 20, nas duas linhas. O dia 2 vê todos os grupos: 23. O dia 5 vê o do dia 2 e a si mesmo: 13.
```sql rodar
SELECT dia, valor,
  sum(valor) OVER (ORDER BY dia) AS a,
  sum(valor) OVER (ORDER BY dia
    RANGE BETWEEN 1 PRECEDING AND 1 FOLLOWING) AS b,
  sum(valor) OVER (ORDER BY dia
    GROUPS BETWEEN 1 PRECEDING AND 1 FOLLOWING) AS c
FROM (VALUES (1, 4), (1, 6), (2, 10), (5, 3)) AS t(dia, valor)
ORDER BY dia, valor;
```
:::

::: exercicio Participação que fecha em 100%
Uma cooperativa quer cada produto com a sua porcentagem do total da loja, só para produtos que vendem mais de 10. A porcentagem é sobre **todos** os produtos da loja. Onde fica o filtro? E que teste prova que está certo?
:::
::: solucao
O filtro usa o valor, que varia dentro da partição. Pelo teorema da integridade, ele não pode entrar antes da janela. Calcula-se a porcentagem por dentro e filtra-se por fora. O teste: sem o filtro externo, a soma das porcentagens de cada loja é 100. Com o filtro no lugar errado, a soma das linhas *exibidas* é que daria 100, um número bonito e falso.
```sql rodar
CREATE TABLE v (loja VARCHAR, produto VARCHAR, total INTEGER);
INSERT INTO v VALUES
  ('norte', 'mel', 50), ('norte', 'queijo', 40),
  ('norte', 'pão', 10), ('sul', 'mel', 30), ('sul', 'café', 90);

WITH p AS (
  SELECT *, 100.0 * total
              / sum(total) OVER (PARTITION BY loja) AS pct
  FROM v
)
SELECT loja, produto, round(pct, 1) AS pct,
       round((SELECT sum(q.pct) FROM p AS q
              WHERE q.loja = p.loja), 1) AS soma_da_loja
FROM p WHERE total > 10
ORDER BY loja, produto;
```
:::

::: exercicio Qual janela precisa de ordenação?
Para cada expressão, diga se o banco precisa ordenar e por quê: (a) `sum(v) OVER ()`; (b) `sum(v) OVER (PARTITION BY p)`; (c) `rank() OVER (PARTITION BY p ORDER BY v)`; (d) `sum(v) OVER (ORDER BY d ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING)`.
:::
::: solucao
(a) Não. É um total, colado em cada linha. (b) Não. Um total por grupo, com tabela de espalhamento, e depois uma busca por linha. Lindner e colegas registram essa troca como a substituição da janela por agrupamento e junção, vantajosa ou não conforme o número de partições [@lindner2026, p. 5 da versão aberta]. (c) Sim: a resposta é a própria posição. (d) Não precisaria: a moldura é a partição inteira, e a soma não depende da ordem. O `ORDER BY` está ali sem função. Se o seu banco ordena mesmo assim, só o plano dirá.
:::

::: exercicio Contar distintos em uma moldura que anda
Queremos, para cada visita, quantas pessoas **diferentes** apareceram nas últimas 20 visitas. Contar distintos não é um agregado que se combine por blocos: 3 pessoas em um bloco e 4 em outro podem dar de 4 a 7. Prove que o problema vira uma contagem comum e escreva a consulta usando `lag`.
:::
::: solucao
Seja $a(j)$ a posição da visita anterior da mesma pessoa da visita $j$, ou $-\infty$ se não houver. Afirmação: o número de pessoas diferentes em $[l, r]$ é a quantidade de posições $j$ em $[l, r]$ com $a(j) < l$.

Prova. Cada pessoa presente no intervalo tem uma *primeira* visita dentro dele, e só uma. Uma visita $j$ do intervalo é a primeira da sua pessoa ali se e somente se a visita anterior dela está fora, isto é, $a(j) < l$. Contar primeiras visitas é contar pessoas. $\blacksquare$

A consulta calcula $a(j)$ com `lag` e conta com uma junção. A segunda parte confere com o `count(DISTINCT ...)` móvel, que o DuckDB oferece.
```sql rodar
CREATE TABLE visitas AS
  SELECT i AS n, (i * i * i + i // 7) % 23 AS pessoa
  FROM range(1, 201) AS r(i);

WITH a AS (
  SELECT n, pessoa, coalesce(lag(n) OVER (
      PARTITION BY pessoa ORDER BY n), -100) AS antes
  FROM visitas
), primeiras AS (
  SELECT x.n, count(*) AS d
  FROM a AS x JOIN a AS y
    ON y.n BETWEEN x.n - 19 AND x.n AND y.antes < x.n - 19
  GROUP BY x.n
), direto AS (
  SELECT n, count(DISTINCT pessoa) OVER (ORDER BY n
    ROWS BETWEEN 19 PRECEDING AND CURRENT ROW) AS d
  FROM visitas
)
SELECT count(*) AS linhas,
       count(*) FILTER (WHERE p.d = q.d) AS iguais,
       min(p.d) AS menor, max(p.d) AS maior
FROM primeiras AS p JOIN direto AS q USING (n);
```
A junção faz até 20 comparações por linha. Um algoritmo melhor vê cada visita como um ponto $(j, a(j))$ e cada moldura como uma pergunta "quantos pontos com $l \le j \le r$ e $a(j) < l$", que uma árvore com listas ordenadas responde em tempo polilogarítmico. Outra saída, a de Wesley e Xu, mantém uma tabela com a contagem de cada valor e a atualiza quando a moldura anda [@wesley2016, p. 1224].
:::

::: exercicio Reaproveitar o mínimo de uma janela menor
Um painel mostra o mínimo a cada 20, 30 e 40 minutos. Quando o mínimo de 40 pode ser montado a partir do de 20? E o de 30? Isso vale para a soma? E para a mediana?
:::
::: solucao
O bloco de 40 minutos é a união de dois blocos de 20, sem sobra e sem sobreposição: o mínimo de 40 é o menor dos dois mínimos, e o mesmo vale para a soma. O de 30 não é união de blocos de 20 com os mesmos cortes. Mas os três podem ser montados de blocos de 10, que ninguém pediu. Wu, Bernstein, Raizman e Pavlopoulou chamam essas janelas auxiliares de janelas-fator, escolhem quais criar por custo e relatam até 16,8 vezes mais vazão [@wu2020, p. 1]. Para o mínimo, blocos podem até se sobrepor, pois contar um valor duas vezes não muda o menor; para a soma, não. A mediana não se monta de medianas: 1, 2, 9 e 3, 4, 5 têm medianas 2 e 4, e a mediana dos seis é 3,5, mas 2, 2, 2 e 4, 4, 90 também têm medianas 2 e 4, e a dos seis é 3.
:::

::: exercicio Nível de qualificação: numerar é tão difícil quanto ordenar
Considere algoritmos que só descobrem algo sobre a coluna `v` comparando dois valores. (1) Prove que calcular `row_number() OVER (ORDER BY v)` para $n$ valores distintos exige, no pior caso, ao menos $\log_2 (n!)$ comparações. (2) Conclua que nenhuma poda melhora a ordem de grandeza quando todas as linhas são pedidas. (3) Explique por que isso não contradiz a poda para "os três primeiros".
:::
::: solucao
(1) Um algoritmo de comparações é uma árvore de decisão: cada nó pergunta "$v_i < v_j$?", e cada folha dá uma resposta. A resposta é a lista das posições, isto é, uma permutação de $1, \dots, n$. Para cada permutação existe uma entrada que a tem como resposta correta: use os próprios números. Logo há ao menos $n!$ folhas com respostas diferentes. Uma árvore binária de altura $h$ tem no máximo $2^h$ folhas, então $2^h \ge n!$ e $h \ge \log_2(n!)$.

(2) Metade dos fatores de $n!$ é maior ou igual a $n/2$, então $\log_2(n!) \ge \frac{n}{2}\log_2\frac{n}{2}$, que cresce como $n \log n$. A ordenação por intercalação faz $O(n \log n)$ comparações. A numeração completa está presa entre os dois.

(3) Na pergunta filtrada, a resposta não é uma permutação. É um conjunto de 3 linhas com a sua ordem, e há $n(n-1)(n-2) < n^3$ possibilidades. O mesmo argumento só exige $3 \log_2 n$ comparações, aproximadamente. Outro argumento dá o piso certo: toda linha fora das três precisa perder ao menos uma comparação, senão não há como descartá-la, e isso já custa $n - 3$. A poda com monte faz uma comparação para cada linha descartada de imediato, mais as poucas entradas no monte. O limite inferior muda porque a *pergunta* mudou. O filtro na posição é informação que o otimizador pode usar, e é essa a brecha que o artigo de 2026 explora.

O limite também depende do modelo. Com inteiros pequenos, a ordenação por dígitos não compara valores entre si e escapa dele.
:::

## Um roteiro de pesquisa que cabe em quatro semanas
**Pergunta.** Em um conjunto real de consultas da sua equipe, quantas janelas com `ORDER BY` têm empate possível e moldura implícita?

**Por que interessa.** Não encontramos medida publicada da frequência desse defeito. Um número, mesmo local, já é novo.

**Método.**
1. Semana 1: reúna as consultas versionadas de um projeto. Extraia cada `OVER` com um analisador de SQL, e não com busca de texto. Registre partição, ordem, moldura e função.
2. Semana 2: para cada janela, teste nos dados se partição mais ordem identificam a linha. Uma consulta com `GROUP BY` e `HAVING count(*) > 1` responde.
3. Semana 3: onde houver empate, rode a versão original e uma com `ROWS` e desempate. Conte linhas com valor diferente.
4. Semana 4: mostre os casos a quem escreveu e pergunte qual resultado era o desejado, sem dizer antes qual é qual.

**Ameaças.** Uma equipe não representa as outras. Empate ausente hoje pode aparecer amanhã. E consulta corrigida antes de entrar no repositório não aparece, o que leva a contar de menos.

**O que mudaria a conclusão.** Se quase todos os autores quiserem o resultado com empates somados juntos, a moldura padrão está certa para eles, e o conselho desta aula deveria ser mais brando.

# lembrar
## O que está provado, o que foi medido e o que é escolha
- **Provado aqui:** a janela preserva a contagem de linhas; filtros que respeitam partições inteiras podem entrar antes; qualquer moldura é coberta por poucos blocos; o máximo móvel custa até três combinações por linha; numerar tudo é tão difícil quanto ordenar.
- **Provado por outros:** achar o plano mais barato para um conjunto de janelas é NP-difícil [@cao2012, p. 1248].
- **Medido:** a ordenação domina o tempo; a poda por partição ajuda muito com partições grandes e atrapalha com minúsculas. Vale para os sistemas e dados testados.
- **Escolha do padrão:** a moldura implícita com `RANGE`; o nulo como mais um valor na partição.
- **Opinião desta aula:** escreva a moldura e o desempate sempre. Custa uma linha e elimina duas classes de defeito.

::: debate Janela ou junção: quem decide?
**Pela janela.** Uma passada, tempo previsível, texto curto. A linha que vai da reescrita da IBM em 2003 à poda de 2026 melhora o operador e mantém a consulta como a pessoa a escreveu [@zuzarte2003; @lindner2026].

**Pela junção.** Com um filtro seletivo e um índice, ler tudo é desperdício, e o operador de janela não tem como evitar isso sozinho [@baca2024, p. 2162].

**Onde concordam.** A decisão deve ser do otimizador, por custo. Bača testou a ideia deixando o próprio banco estimar os dois planos e escolher o menor, e obteve em média ao menos um terço de economia no tempo total [@baca2024, p. 2173]. Lindner e colegas propõem o contrário para parte das regras: aplicar sem estimar custo as que nunca pioram, e reservar a comparação para as demais [@lindner2026, p. 4 da versão aberta].

**Leitura da aula.** Escreva com janela, por clareza. Olhe o plano quando a consulta filtra poucas linhas de uma tabela grande. É a hora em que a reescrita pode valer, e em que um índice faz diferença. Como ler esse plano é o assunto da próxima aula, [aula:indice].
:::

## Problemas em aberto e como atacá-los
::: aberto Moldura para qualquer função
O padrão não permite emoldurar mediana, contagem de distintos ou posição. Vogelsgesang e colegas propõem retirar a proibição e apresentam algoritmos para todas as funções do SQL:2011, com exceção de `dense_rank` [@vogelsgesang2022].

A teoria sugere que o custo não é o obstáculo. Gfeller e Sanders calculam $k$ medianas de intervalos de uma lista de $n$ itens em tempo $O(n \log k + k \log n)$ [@gfeller2009, p. 1]. Com uma moldura por linha, $k = n$, e o total é $O(n \log n)$: a mesma ordem da ordenação que a janela já paga. Essa conta é inferência da aula, e as constantes podem mudar o quadro. Para a moda, o valor mais frequente, a situação parece pior: as estruturas de Krizanc, Morin e Smid trocam espaço quase quadrático por resposta rápida [@krizanc2003, p. 1-2].

**Como investigar.** Implemente a mediana móvel por três métodos em um banco aberto e meça com molduras fixas e muito variáveis. **Ameaça:** dados já quase ordenados favorecem quem reaproveita a moldura anterior. **O que mudaria a conclusão:** um método cujo custo fique dentro de duas vezes o da ordenação em todos os casos tiraria o argumento de desempenho contra a mudança no padrão.
:::

::: aberto Que regras de álgebra ainda faltam?
A tabela de equivalências de 2026 tem 14 regras. Os autores dizem que não pretendem ser completos e que esperam encontrar muitas outras do tipo que elimina colunas redundantes [@lindner2026, p. 4 da versão aberta]. A poda dentro da ordenação foi construída para funções de posição; estendê-la a acumulados com teto é apresentada como possível, a um custo maior [@lindner2026, p. 8 da versão aberta].

**Como investigar.** Gere consultas ao acaso com janelas, aplique uma regra candidata e compare os resultados em tabelas pequenas, com nulos e empates. A execução refuta, mas não prova; o que sobreviver merece demonstração. **Ameaça:** o gerador pode nunca produzir o caso que quebra a regra.
:::

::: aberto Manter janelas atualizadas quando uma linha muda
Inserir uma venda no meio da história altera todos os acumulados seguintes. Recalcular tudo é caro. O DBSP, uma teoria de manutenção incremental, cobre consultas com `OVER` por meio de um operador de janela sobre dados com carimbo de tempo, com memória limitada quando o relógio só avança [@budiu2023, p. 1611]. Para agregados associativos, uma árvore atualiza um valor em tempo logarítmico e serve também a dados fora de ordem [@tangwongsan2015, p. 702]. A tese de Traub organiza o campo pelas características da carga: tipo de janela, medida, função e ordem de chegada; nenhuma técnica anterior cobria todas [@traub2019, p. 104-105].

**O que segue difícil** é a *saída*. Mesmo que o cálculo seja rápido, um acumulado sobre um milhão de linhas tem um milhão de respostas a corrigir quando a primeira muda. É uma consequência da definição, e não do algoritmo. **Como investigar.** Meça, em um caso real, quantas linhas publicadas mudam por correção, e compare com guardar totais por bloco e somar na leitura. A aula [aula:microbatch] discute a versão prática dessa troca.
:::

## Como continuar estudando
Leia nesta ordem: a seção 2 de Leis e colegas, três páginas que explicam a semântica melhor do que muitos manuais; a tabela de equivalências de Lindner e colegas, tentando provar duas linhas por conta própria; o artigo de Tangwongsan e colegas sobre as duas pilhas, com lápis e papel; e o de Bača, como exercício de ler com espírito crítico, procurando onde os experimentos favorecem a tese.

Depois, volte ao gráfico desta aula, em que Raí passa Lia na terceira semana. Você agora sabe dizer o que foi preciso para desenhá-lo: duas partições, uma ordem sem empates, uma moldura que cresce e seis linhas que continuaram sendo seis.
