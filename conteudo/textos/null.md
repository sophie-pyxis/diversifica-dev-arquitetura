# ideia
## `NULL` é um marcador, e não um valor
A primeira passada disse que `NULL` quer dizer "não sei". Falta dizer o que não se sabe. Três situações acabam no mesmo campo vazio:
- **Existe e falta.** Choveu alguma quantidade na quarta, e ninguém mediu.
- **Não se aplica.** A tabela tem uma coluna "data de conserto do medidor", e o medidor nunca quebrou.
- **Nem isso se sabe.** A coluna veio de outro sistema, e não há registro do motivo do vazio.

A teoria separou os três faz tempo. Zaniolo é citado como a origem dessa divisão, e antes dele um comitê do ANSI havia listado 14 interpretações possíveis para um nulo [@toussaint2022, p. 2618 e 2622]. O SQL ficou com uma marca só.

Quem usa bancos pensa em todas. Toussaint e colegas ouviram 175 pessoas, quase três quartos delas profissionais. "O valor não existe" foi marcado por 84,4%; "nada se sabe sobre ele", por 64,2%; "o valor existe e pode ser qualquer coisa", por 30,1% [@toussaint2022, figura 4]. Cada pessoa podia marcar várias opções. A amostra foi recrutada em listas e fóruns, então mede quem quis responder, e não a profissão inteira.

Repare na ironia: a interpretação mais estudada pelos teóricos, a do valor que existe e falta, é a menos popular das três. Esta aula usa essa interpretação quando precisa provar alguma coisa, e avisa.

::: definicao Lógica de três valores
Escreva verdadeiro como 1, falso como 0 e desconhecido como ½. Uma comparação em que um dos lados é `NULL` vale ½. Os conectivos são:

$$ p \wedge q = \min(p, q), \qquad p \vee q = \max(p, q), \qquad \neg p = 1 - p $$
:::

Essa é a lógica de Kleene, a que o SQL usa [@guagliardo2017, p. 28]. As duas tabelas que você verá em "Para lembrar" saem inteiras dessas três contas. `false AND NULL` é $\min(0, \tfrac12) = 0$. `true OR NULL` é $\max(1, \tfrac12) = 1$. E `NOT NULL` é $1 - \tfrac12 = \tfrac12$: negar uma dúvida não a resolve.

## A marca chegou depois da linguagem
O artigo de 1974 que apresentou o SQL, então SEQUEL, não trata de valores ausentes. Dois anos depois, o System R já tinha o valor nulo: um campo não informado em uma inserção ficava nulo, e a criação da tabela podia proibir isso coluna por coluna [@astrahan1976, p. 105 e 106]. É o `NOT NULL` de hoje.

A ideia de ir além de três respostas também é antiga, e teve gente trabalhando nela no Brasil. Em 1988, Babatunde Oresotu defendeu na Universidade Federal da Paraíba, no campus de Campina Grande, um sistema com lógica de **quatro** valores. Ele separava "desconhecido" de "possível", para melhorar a resposta dada à pessoa [@oresotu1988, p. 38 a 40]. Voltaremos a saber se valores a mais compensam.

## Uma palavra, quatro regras
O que confunde no SQL não é só a terceira resposta. É que cada parte da linguagem a trata de um jeito. Libkin e Peterfreund apontam três usos diferentes [@libkin2020, p. 1], e as funções de resumo acrescentam um quarto:

| Onde | O que fazem com o nulo | Consequência |
|---|---|---|
| `WHERE`, `ON`, `HAVING` | só passa o verdadeiro | "não sei" conta como não |
| `CHECK`, chave estrangeira | só barra o falso | "não sei" conta como sim |
| `GROUP BY`, `DISTINCT`, `EXCEPT` | dois nulos são iguais | formam um grupo só |
| `sum`, `avg`, `count(coluna)` | pulam o nulo | "não sei" some da conta |

::: experimento As quatro regras em uma tabela só
Preveja cada resultado. A tabela aceita valores maiores que zero e guarda dois nulos.
```sql rodar
CREATE TABLE t (x INTEGER CHECK (x > 0));
INSERT INTO t VALUES (5), (NULL), (NULL);

SELECT count(*) AS passam_no_where FROM t WHERE x > 0;
SELECT count(*) AS aceitas_no_check FROM t;
SELECT count(*) AS grupos FROM (SELECT x FROM t GROUP BY x);
SELECT sum(x) AS soma, count(x) AS contados FROM t;
```
:::

A mesma condição, `x > 0`, deixou entrar três linhas e deixou sair uma. Não é defeito do DuckDB. A documentação do PostgreSQL diz o mesmo: uma restrição `CHECK` é satisfeita quando o resultado é verdadeiro **ou nulo** [@pgconstraints].

```svg alt="Duas portas. Na do WHERE passa só o verdadeiro; na do CHECK passam o verdadeiro e o nulo" legenda="As mesmas três respostas chegam às duas portas. A linha amarela decide a diferença: o WHERE a barra e o CHECK a deixa entrar."
<svg viewBox="0 0 400 250" font-family="system-ui"><rect width="400" height="250" fill="#0f1419"/><text x="100" y="28" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">WHERE</text><rect x="112" y="42" width="8" height="150" fill="#a9b7c6"/><rect x="14" y="49" width="66" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="47" y="72" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">true</text><path d="M84 66H172" stroke="#34d399" stroke-width="3"/><path d="M170 59l13 7-13 7z" fill="#34d399"/><rect x="14" y="99" width="66" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="47" y="122" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">NULL</text><path d="M84 116H106" stroke="#facc15" stroke-width="3" stroke-dasharray="5 4"/><rect x="14" y="149" width="66" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="47" y="172" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">false</text><path d="M84 166H106" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="5 4"/><text x="100" y="222" fill="#a9b7c6" font-size="15" text-anchor="middle">só o true passa</text><text x="300" y="28" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">CHECK</text><rect x="312" y="42" width="8" height="150" fill="#a9b7c6"/><rect x="214" y="49" width="66" height="34" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2.5"/><text x="247" y="72" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">true</text><path d="M284 66H372" stroke="#34d399" stroke-width="3"/><path d="M370 59l13 7-13 7z" fill="#34d399"/><rect x="214" y="99" width="66" height="34" rx="8" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="247" y="122" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">NULL</text><path d="M284 116H372" stroke="#facc15" stroke-width="3"/><path d="M370 109l13 7-13 7z" fill="#facc15"/><rect x="214" y="149" width="66" height="34" rx="8" fill="#17202c" stroke="#fb8b8b" stroke-width="2.5"/><text x="247" y="172" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">false</text><path d="M284 166H306" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="5 4"/><text x="300" y="222" fill="#a9b7c6" font-size="15" text-anchor="middle">só o false é barrado</text><path d="M200 20V235" stroke="#33445a" stroke-width="2"/></svg>
```

## Vizinhos que se passam por nulo
| Vizinho | O que é | Como engana |
|---|---|---|
| `0` | uma medida | entra na média e a puxa para baixo |
| `''`, texto vazio | um texto de tamanho zero | no Oracle ele **é** nulo; em outros bancos, não |
| `NaN` | resultado de conta sem sentido, em ponto flutuante | o DuckDB diz que `NaN = NaN` é verdadeiro; o Python diz que é falso |
| `99.99`, `-9999`, `1900-01-01` | número comum que alguém combinou usar como "falta" | passa em toda conta sem aviso |
| linha que não existe | a quarta-feira nem está na tabela | `IS NULL` não a encontra |

A Oracle documenta que trata o texto vazio como nulo e recomenda não contar com isso, porque pode mudar [@oraclenulls]. O penúltimo caso, o do número combinado, tem nome: **valor sentinela**. Ele merece uma história real, que vem na próxima parte.

# imagine
## O caderno da horta esconde um quarto caso
A cena acerta no essencial: olhar e ver zero não é o mesmo que não olhar. Ela simplifica o motivo do vazio. Na vida real, muita gente deixa em branco justamente porque **não choveu** e achou que não havia o que anotar.

Isso acontece nos dados de chuva do mundo inteiro. O arquivo diário de estações mantido pela NOAA, agência dos Estados Unidos, usa 0 para "sem chuva mensurável" e 99.99 para "falta". A documentação avisa: muitas estações não informam zero nos dias secos, então 99.99 aparece com frequência nesses dias [@noaagsod].

Pare e pense no que isso faz com uma média:
- Quem soma o 99.99 como número inventa uma tempestade. O valor está em polegadas, cerca de dois metros e meio de água em um dia.
- Quem descarta os dias em falta joga fora sobretudo dias secos e conclui que chove mais do que chove.
- Quem troca a falta por zero acerta nas estações que não anotam dia seco e erra nas que tiveram o aparelho quebrado.

Nenhuma das três contas é a certa por princípio. O que decide é saber **por que** o valor falta. Um outro acervo da mesma agência chega a ter um código para "falta, presumido zero" [@noaaghcn].

# preveja
## Até quem trabalha com isso discorda do resultado
Se você respondeu `false`, pensou como em outras linguagens. A pesquisa mostra que a expectativa das pessoas depende do tipo de pergunta. No estudo com 175 participantes, elas viam uma consulta e montavam a resposta que gostariam de receber [@toussaint2022, p. 2619 a 2621]:

| Consulta com nulos | O que as pessoas queriam |
|---|---|
| junções, `IN`, `EXISTS`, sem negação | mais de 90% queriam o mesmo que o SQL, em cada consulta |
| `NOT IN` | 84,5% queriam **mais** linhas do que o SQL devolve |
| `NOT EXISTS` | 78,3% queriam o mesmo que o SQL |
| `GROUP BY` com nulos vindos de uma junção externa | 63,2% prefeririam outra resposta |

Os pesquisadores tentaram prever a preferência de cada pessoa pelo cargo, pela prática com SQL e pelo sentido que ela dá ao nulo. Não conseguiram mais do que o acaso [@toussaint2022, p. 2623]. Ou seja, não adianta procurar "a intuição certa". O jeito é conhecer as regras.

O caso do `NOT IN` está explicado, com a conta, em [aula:join]. Aqui fica o princípio: a negação é o lugar em que "não sei" mais surpreende.

## Um teste de seis perguntas
::: experimento Escreva seis respostas antes de rodar
Cada coluna é uma expressão. As respostas possíveis são verdadeiro, falso, nulo ou um valor.
```sql rodar
SELECT NULL = NULL AS a,
       NULL IS NOT DISTINCT FROM NULL AS b,
       NULL * 0 AS c;
SELECT 5 IN (5, NULL) AS d,
       3 IN (5, NULL) AS e,
       3 NOT IN (5, NULL) AS f;
```
:::

A letra `c` incomoda quem lembra que todo número vezes zero é zero. O SQL aplica uma regra única às operações de conta: se falta um dos lados, falta o resultado. Ele não examina se a conta teria a mesma resposta para qualquer número. Guarde essa preguiça proposital, porque ela explica quase tudo o que vem a seguir.

As letras `d` e `e` mostram o contrário. `5 IN (5, NULL)` quer dizer "5 = 5 ou 5 = NULL", e um verdadeiro decide o `OR`. Já em `e` nenhum lado decide.

## Quatro apostas que falham em silêncio
| Aposta | O que acontece | Regra |
|---|---|---|
| `x = 5` e `x <> 5` cobrem todas as linhas | sobram as de `x` nulo | as duas comparações dão ½ |
| `sum(a) + sum(b)` é igual a `sum(a + b)` | pode ser maior | `a + b` some inteiro se falta um dos dois |
| `UNIQUE` impede repetição | aceita vários nulos, na maioria dos bancos | dois nulos não são iguais para ele |
| `CHECK (x > 0)` garante número positivo | garante positivo **ou** ausente | só o falso é barrado |

# rodar
## Quando o banco diz `true` sobre uma linha, pode confiar
A preguiça do SQL parece um defeito. Ela também dá uma garantia, que vale a pena provar.

Suponha que o nulo signifique "existe um valor, e ele falta". Uma linha com nulos descreve então várias linhas possíveis, uma para cada jeito de preencher os buracos. Chame cada uma de **preenchimento**. Uma condição é **certa** para a linha quando é verdadeira em todos os preenchimentos.

::: teorema O verdadeiro é certo, e o falso também
Tome uma condição feita de comparações entre colunas e constantes, ligadas por `AND`, `OR` e `NOT`, sem `IS NULL`. Se o SQL a avalia como verdadeira em uma linha, ela é verdadeira em todo preenchimento da linha. Se a avalia como falsa, é falsa em todo preenchimento.
:::
::: demonstracao
Por indução no tamanho da condição. **Comparação:** se um lado é nulo, o resultado é ½ e não há nada a provar. Se nenhum é nulo, preencher não muda nada. **Negação:** $\neg p$ vale 1 exatamente quando $p$ vale 0, e $p$ é então falsa em todo preenchimento, por hipótese. O outro caso é igual. **`AND`:** $\min(p, q) = 1$ exige os dois iguais a 1, e ambos são verdadeiros em todo preenchimento. Já $\min(p, q) = 0$ exige um deles igual a 0. Esse é falso em todo preenchimento, e a conjunção também. **`OR`:** troque os papéis de 0 e 1.
:::

A volta não vale, e o contraexemplo é pequeno. `mm = 0 OR mm <> 0` é verdadeira para qualquer chuva que se imagine. Com `mm` nulo, o SQL calcula ½ ou ½ e responde ½. Libkin usa esse exemplo para mostrar que o SQL esconde respostas certas [@libkin2016, p. A:1].

::: experimento Conferir o teorema contra todos os preenchimentos
O programa avalia cinco condições de dois jeitos: com a lógica de três valores, e testando valores de 0 a 5 no lugar do nulo.
```python rodar
MEIO = 0.5


def igual(a, b):
    return MEIO if a is None or b is None else float(a == b)


def nao(p):
    return 1 - p


condicoes = {
    "x = 0": lambda x: igual(x, 0),
    "x = 0 AND 1 = 2": lambda x: min(igual(x, 0), igual(1, 2)),
    "x = 0 OR 1 = 1": lambda x: max(igual(x, 0), igual(1, 1)),
    "x = 0 OR NOT x = 0": lambda x: max(igual(x, 0), nao(igual(x, 0))),
    "x = 0 AND x = 1": lambda x: min(igual(x, 0), igual(x, 1)),
}
nomes = {1: "true", 0: "false", MEIO: "NULL"}
for texto, c in condicoes.items():
    mundos = {c(v) for v in range(6)}
    certo = nomes[mundos.pop()] if len(mundos) == 1 else "depende"
    sql = nomes[c(None)]
    print(f"{texto:20} SQL: {sql:6} todos os casos: {certo}")
```
:::

Nas três primeiras, o SQL acerta: diz `NULL` quando depende e decide quando dá para decidir. Nas duas últimas ele diz "não sei" sobre algo que se sabe. Nunca acontece o pior, que seria dizer `true` ou `false` e estar errado.

```svg alt="Um valor nulo se abre em três preenchimentos, 0, 1 e 8. A condição mm = 0 muda de resposta; a condição mm = 0 ou mm diferente de 0 é sempre verdadeira; o SQL responde nulo nas duas" legenda="Cada linha azul é um preenchimento possível. Na primeira condição a dúvida é real. Na segunda, a resposta é a mesma em todos, e o SQL não percebe."
<svg viewBox="0 0 400 270" font-family="system-ui"><rect width="400" height="270" fill="#0f1419"/><rect x="16" y="108" width="104" height="46" rx="9" fill="#17202c" stroke="#facc15" stroke-width="2.5"/><text x="68" y="137" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">mm = NULL</text><path d="M122 131L158 74" stroke="#a9b7c6" stroke-width="2"/><rect x="160" y="56" width="62" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="191" y="80" fill="#e6edf3" font-size="15" text-anchor="middle">mm = 0</text><text x="264" y="80" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">true</text><text x="350" y="80" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">true</text><path d="M122 131L158 130" stroke="#a9b7c6" stroke-width="2"/><rect x="160" y="112" width="62" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="191" y="136" fill="#e6edf3" font-size="15" text-anchor="middle">mm = 1</text><text x="264" y="136" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">false</text><text x="350" y="136" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">true</text><path d="M122 131L158 186" stroke="#a9b7c6" stroke-width="2"/><rect x="160" y="168" width="62" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="191" y="192" fill="#e6edf3" font-size="15" text-anchor="middle">mm = 8</text><text x="264" y="192" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">false</text><text x="350" y="192" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">true</text><text x="264" y="30" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">mm = 0</text><text x="350" y="22" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">mm = 0 OR</text><text x="350" y="40" fill="#6aaeff" font-size="15" text-anchor="middle" font-weight="700">mm &lt;&gt; 0</text><text x="264" y="232" fill="#facc15" font-size="15" text-anchor="middle" font-weight="700">depende</text><text x="350" y="232" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">certa</text><text x="100" y="232" fill="#a9b7c6" font-size="15" text-anchor="middle">o que é, na verdade:</text><text x="100" y="256" fill="#a9b7c6" font-size="15" text-anchor="middle">o que o SQL diz:</text><text x="264" y="256" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">NULL</text><text x="350" y="256" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">NULL</text></svg>
```

## Com uma tabela inteira, a garantia pode se perder
O teorema fala de uma linha e uma condição. Quando a consulta subtrai uma tabela de outra, o SQL pode afirmar o que não é certo.

::: experimento Uma linha que o SQL devolve sem poder garantir
Uma cooperativa quer saber que lotes ainda não foram vistoriados. Um registro de vistoria está com o lote em branco.
```sql rodar
CREATE TABLE lotes (lote INTEGER);
CREATE TABLE vistorias (lote INTEGER);
INSERT INTO lotes VALUES (1);
INSERT INTO vistorias VALUES (NULL);

SELECT lote AS sem_vistoria FROM lotes
EXCEPT SELECT lote FROM vistorias;

SELECT lote AS sem_vistoria FROM lotes l
WHERE NOT EXISTS
  (SELECT 1 FROM vistorias v WHERE v.lote = l.lote);
```
:::

As duas consultas afirmam que o lote 1 está sem vistoria. Mas o registro em branco pode ser justamente dele. Libkin descreve a causa: dentro da subconsulta, "não sei" e "falso" viram a mesma coisa, linha ausente. Quando o `NOT` inverte o resultado, os dois viram verdadeiro [@libkin2016, p. A:3].

Guagliardo e Libkin foram medir se isso acontece fora do papel. Pegaram quatro consultas com negação, inspiradas em um conjunto de testes conhecido, e puseram nulos ao acaso nos dados. Com 2% de nulos, entre 1,5% e 20% das linhas devolvidas eram afirmações sem garantia. Em uma das consultas, quase 100% eram [@guagliardo2016, p. 2]. Os nulos eram sorteados, e em dados reais eles se concentram em algumas colunas, o que pode melhorar ou piorar o número.

### O `NOT IN` que todo mundo evita é o único que não mente
A mesma pergunta admite três escritas, e agora dá para julgá-las com um critério. Chame de **certa** a linha que está na resposta em todos os preenchimentos das duas tabelas.

::: teorema Quando "não está na outra tabela" é certo
Sejam $R$ e $S$ tabelas de uma coluna, e $r$ um valor não nulo de $R$. A linha $r$ está em $R - S$ em todo preenchimento se, e só se, nenhum valor de $S$ é igual a $r$ e $S$ não tem nulos.
:::
::: demonstracao
Se algum valor de $S$ é igual a $r$, a linha some em todo preenchimento. Se $S$ tem um nulo, preencha-o com $r$: nesse preenchimento ela some. Nos outros casos, $S$ não muda ao preencher e não contém $r$, enquanto $r$ continua em $R$.
:::

Essa é, palavra por palavra, a condição em que `r NOT IN (SELECT ... FROM S)` dá verdadeiro. Para esta pergunta, com o nulo lido como valor que falta, o `NOT IN` devolve exatamente as linhas certas. `NOT EXISTS` e `EXCEPT` devolvem as que **parecem** ausentes.

Então por que 84,5% das pessoas da pesquisa queriam mais linhas? Porque elas queriam outra coisa: a lista do que ninguém registrou, mesmo com registros duvidosos no meio. Para essa lista, vale a recomendação de [aula:join]: use `NOT EXISTS`. As duas são úteis. Mostre-as separadas:

```sql rodar
CREATE TABLE lotes (lote INTEGER);
CREATE TABLE vistorias (lote INTEGER);
INSERT INTO lotes VALUES (1), (2), (3);
INSERT INTO vistorias VALUES (2), (NULL);

SELECT l.lote,
       CASE WHEN EXISTS (SELECT 1 FROM vistorias v
                         WHERE v.lote = l.lote) THEN 'vistoriado'
            WHEN EXISTS (SELECT 1 FROM vistorias v
                         WHERE v.lote IS NULL) THEN 'talvez falte'
            ELSE 'falta' END AS situacao
FROM lotes l ORDER BY l.lote;
```

Com uma vistoria sem lote, nenhum lote pode ser dado como "falta". Quando alguém preencher o registro em branco, a resposta melhora sozinha.

## Uma condição divide a tabela em três, e isso acha defeitos em bancos
Se toda condição responde verdadeiro, falso ou nulo, três filtros cobrem a tabela sem sobra e sem repetição:

$$ R = \sigma_{p}(R) \;\cup\; \sigma_{\neg p}(R) \;\cup\; \sigma_{p\ \text{IS NULL}}(R) $$

A união aqui soma as cópias. É a versão correta da aposta que falha, a de que `x = 5` e `x <> 5` bastariam.

::: experimento Três partes que somam o todo
```sql rodar
CREATE TABLE chuva (dia INTEGER, mm INTEGER);
INSERT INTO chuva VALUES (1, 12), (2, 0), (3, NULL), (4, 8);

SELECT count(*) AS total,
       count(*) FILTER (WHERE mm > 5) AS sim,
       count(*) FILTER (WHERE NOT (mm > 5)) AS nao,
       count(*) FILTER (WHERE (mm > 5) IS NULL) AS nao_sei
FROM chuva;
```
:::

Rigger e Su transformaram essa identidade em ferramenta. O programa deles sorteia uma tabela e uma condição, roda a consulta inteira e as três partes, e compara. Se não batem, o banco tem um defeito, e ninguém precisou saber qual era a resposta certa. Acharam 175 defeitos em bancos muito usados, 77 deles do tipo que devolve resultado errado sem avisar [@rigger2020, p. 1 e 3].

A lição serve para o seu trabalho. Ao dividir uma tabela por uma condição, some as partes e compare com o total. Se faltarem linhas, procure os nulos.

# linhas
## Por que o SQL não tenta acertar sempre
O teorema da parte anterior deixou uma pergunta. Se `mm = 0 OR mm <> 0` é sempre verdadeira, por que o banco não percebe? Porque perceber, em geral, é caro demais.

::: teorema Decidir se uma condição é certa é coNP-completo
Dadas uma linha com nulos e uma condição com comparações, `AND`, `OR` e `NOT`, decidir se a condição é verdadeira em todos os preenchimentos é coNP-completo no tamanho da condição.
:::
::: demonstracao
**É difícil.** Tome uma fórmula da lógica proposicional com variáveis $v_1, \dots, v_n$. Crie uma linha com $n$ colunas inteiras $x_1, \dots, x_n$, todas nulas, e troque cada $v_i$ por `x_i = 1`. Preencher a coluna com 1 faz $v_i$ verdadeira, e com outro número, falsa. Os preenchimentos percorrem todas as combinações de valores das variáveis. A condição é certa se, e só se, a fórmula é verdadeira em todas as combinações, isto é, se é uma tautologia. Decidir tautologias é coNP-completo.

**Não é pior que isso.** Para mostrar que a condição **não** é certa, um preenchimento em que ela falha serve de prova, e conferi-lo é rápido. Esse preenchimento pode usar números pequenos: um valor por região entre as constantes da condição, pelo mesmo argumento do lema do teste finito em [aula:select], com espaço extra para as comparações entre duas colunas.
:::

Para consultas inteiras, com subtração de tabelas, o problema continua coNP-difícil mesmo quando a consulta é fixa e só os dados crescem. Já a avaliação do SQL cabe em uma classe de problemas muito baratos. As duas coisas não podem coincidir, e daí sai uma conclusão inevitável: o SQL precisa esconder respostas certas ou devolver respostas incertas [@libkin2016, p. A:2]. Ele faz as duas coisas.

## Dá para jogar fora o terceiro valor sem perder nada
Se o `WHERE` só deixa passar o verdadeiro, será que a terceira resposta era necessária? Não.

::: teorema Todo filtro cabe em verdadeiro e falso
Para cada condição $\varphi$ existe uma condição $\varphi^+$, de tamanho proporcional ao de $\varphi$, que nunca dá nulo e é verdadeira exatamente nas linhas em que $\varphi$ é verdadeira.
:::
::: demonstracao
Construa duas condições ao mesmo tempo: $\varphi^+$, que testa "$\varphi$ é verdadeira", e $\varphi^-$, que testa "$\varphi$ é falsa". Trate `x = NULL`, isolada, como falsa. Escreva $N(a, b)$ para `a IS NOT NULL AND b IS NOT NULL`.

- Comparação `a = b`: $\varphi^+$ é `a = b AND` $N(a,b)$, e $\varphi^-$ é `a <> b AND` $N(a,b)$. As outras comparações seguem igual.
- $\neg\varphi$: troque as duas. $(\neg\varphi)^+ = \varphi^-$ e $(\neg\varphi)^- = \varphi^+$.
- $\varphi \wedge \psi$: $(\varphi \wedge \psi)^+ = \varphi^+ \wedge \psi^+$ e $(\varphi \wedge \psi)^- = \varphi^- \vee \psi^-$.
- $\varphi \vee \psi$: o mesmo, com os papéis trocados.

Cada linha da lista copia a conta de $\min$, $\max$ e $1-p$ para os casos 1 e 0. Por indução, as duas condições fazem o que prometem. Cada comparação da condição original aparece uma vez só no resultado, o que dá o tamanho proporcional.
:::

Guagliardo e Libkin provaram isso para o núcleo do SQL, com subconsultas [@guagliardo2017, p. 27 e 28]. Libkin e Peterfreund estenderam a resumos, agrupamento e recursão [@libkin2020, p. 2]. E foram além: em 120 das 121 consultas de dois conjuntos de teste famosos, a resposta é a mesma com duas ou com três respostas lógicas [@libkin2020, p. 8]. Quem escreve com cuidado já evita a diferença.

E valores a mais, como os quatro de Oresotu? O mesmo artigo prova que nenhuma lógica razoável com mais valores deixa o SQL dizer algo que ele já não diga [@libkin2020, p. 9]. O ganho de um quarto valor, se existe, está na resposta que a pessoa lê, e não no poder da linguagem.

## O teste finito volta com um ponto a mais
Em [aula:select], duas condições com constantes podiam ser comparadas por um número pequeno de linhas de teste, desde que não houvesse nulos. Agora dá para tirar a ressalva.

::: lema Um ponto por região, e mais o nulo
Tome condições montadas com `AND`, `OR`, `NOT`, `IS NULL` e comparações de coluna com constante. Acrescente o nulo aos pontos de teste de cada coluna. Duas condições dão o mesmo resultado, entre verdadeiro, falso e nulo, em todas as linhas possíveis se, e só se, concordam nas combinações desses pontos.
:::
::: demonstracao
Uma linha qualquer tem, em cada coluna, um nulo ou um valor em alguma região. Troque cada valor pelo representante da região e deixe os nulos. Cada comparação e cada `IS NULL` mantém o resultado, e os conectivos dependem só desses resultados. Logo, as condições valem na linha trocada o mesmo que na original.
:::

::: experimento Quais reescritas sobrevivem ao nulo?
O programa testa quatro pares, com uma constante. Na última coluna, a pergunta é mais fraca: se os dois escolhem as mesmas linhas em um `WHERE`.
```python rodar
def op(f):
    return lambda a, b: None if None in (a, b) else f(a, b)


igual, dif = op(lambda a, b: a == b), op(lambda a, b: a != b)
nao = lambda p: None if p is None else not p


def ou(p, q):
    if p is True or q is True:
        return True
    return None if p is None or q is None else False


pares = {
    "NOT x = 5 / x <> 5": (lambda x: nao(igual(x, 5)), lambda x: dif(x, 5)),
    "x = x / true": (lambda x: igual(x, x), lambda x: True),
    "x = x / x IS NOT NULL": (lambda x: igual(x, x), lambda x: x is not None),
    "x = 5 OR x <> 5 / true": (lambda x: ou(igual(x, 5), dif(x, 5)), lambda x: True),
}
for nome, (f, g) in pares.items():
    testes = [(f(x), g(x)) for x in (4, 5, 6, None)]
    iguais = all(a is b for a, b in testes)
    no_where = all((a is True) == (b is True) for a, b in testes)
    print(f"{nome:24} sempre: {iguais!s:6} no WHERE: {no_where}")
```
:::

O terceiro par é o mais instrutivo. `x = x` e `x IS NOT NULL` escolhem as mesmas linhas em um filtro, mas não são a mesma condição: a primeira dá nulo onde a segunda dá falso. Trocar uma pela outra dentro de um `NOT` ou de um `CHECK` muda o resultado.

## Quando o mesmo buraco aparece duas vezes
Dois campos vazios no SQL são sempre dois "não sei" independentes. Às vezes se sabe mais. Ana e Bia dividem o mesmo medidor de chuva: não sabemos quanto ele marcou, mas sabemos que o número é o mesmo para as duas.

A teoria resolve isso com **nulos marcados**: cada buraco ganha um nome, e o mesmo nome em dois lugares quer dizer o mesmo valor desconhecido. Oresotu usava a notação `#1` para isso [@oresotu1988, p. 19 e 20]. Com a marca, `#1 = #1` é verdadeiro, e a condição `ana.mm = bia.mm` é certa, embora ninguém conheça o valor. O nulo do SQL não consegue nem reconhecer a si mesmo: em uma tabela com uma linha, `WHERE b = b` não devolve a linha se `b` é nulo [@libkin2016, p. A:4].

O remendo possível no SQL é guardar a marca como dado. Em vez de deixar `mm` vazio nas duas linhas, as duas apontam para a mesma leitura, em uma tabela de leituras, e é a leitura que tem o valor ausente. A junção pela leitura funciona, e quando o número aparecer ele é escrito em um lugar só. Boa parte do trabalho de modelar, em [aula:rel] e [aula:normal], é achar essas coisas que mereciam um nome.

## Linha 2 e linha 3: o preço de cada pergunta
As duas perguntas da consulta parecem do mesmo tipo e não são. `mm = 0` precisa do valor. `mm IS NULL` precisa só da marca, que pode ficar guardada à parte. O PostgreSQL, por exemplo, reserva um mapa com um bit por coluna no começo de cada linha que tem algum nulo [@pgpage]. Com a marca à parte, o tipo do dado não muda. Já na biblioteca pandas, com os tipos herdados do NumPy, uma coluna inteira com ausência vira ponto flutuante, porque a marca é um número especial [@pandasna].

`IS NOT DISTINCT FROM` fica no meio: compara valores e, se os dois faltam, responde verdadeiro. Use quando a pergunta for "estes dois campos estão iguais?", como ao comparar a versão antiga e a nova de um registro. Não use para juntar pessoas: dois "não sei" não são a mesma pessoa.

## Onde os nulos vão parar em uma ordenação
A linha 5 ordena pelo dia, que está sempre preenchido. Se ordenasse por `mm`, onde ficaria o dia 3? O padrão deixa cada banco escolher, e eles escolhem diferente.

```sql rodar
CREATE TABLE chuva (dia INTEGER, mm INTEGER);
INSERT INTO chuva VALUES (1, 12), (2, 0), (3, NULL), (4, 8);

SELECT string_agg(coalesce(mm::VARCHAR, 'NULL'), ' '
  ORDER BY mm DESC) AS decrescente FROM chuva;
SELECT string_agg(coalesce(mm::VARCHAR, 'NULL'), ' '
  ORDER BY mm DESC NULLS FIRST) AS com_pedido FROM chuva;
```

No DuckDB os nulos vão para o fim nos dois sentidos. No PostgreSQL, eles se ordenam como se fossem maiores que tudo: na ordem decrescente, vêm primeiro [@pgorder]. Um relatório de "maiores chuvas" com `LIMIT 10` pode sair cheio de dias sem medida quando troca de banco. Escreva `NULLS LAST` e a dúvida acaba.

# quebre
## O mesmo descuido em lugares que não parecem um `WHERE`
A consulta com `= NULL` devolve zero linhas, e um dia alguém estranha. Os parentes dela são mais discretos, porque a resposta tem cara de normal.

::: experimento Três respostas plausíveis e erradas
```sql rodar
CREATE TABLE feira
  (barraca INTEGER, manha INTEGER, tarde INTEGER);
INSERT INTO feira VALUES (1, 10, 20), (2, 30, NULL), (3, NULL, 5);

-- a soma das somas perde a barraca que faltou em um turno
SELECT sum(manha) + sum(tarde) AS por_turno,
       sum(manha + tarde) AS por_barraca
FROM feira;

-- o rótulo do CASE manda o "não sei" para o ELSE
SELECT barraca,
       CASE WHEN tarde >= 15 THEN 'boa' ELSE 'fraca' END AS tarde
FROM feira ORDER BY barraca;

-- UNIQUE aceita dois nulos
CREATE TABLE medidores (serie INTEGER UNIQUE);
INSERT INTO medidores VALUES (NULL), (NULL);
SELECT count(*) AS cadastrados FROM medidores;
```
:::

A segunda consulta é a mais perigosa das três. A barraca 2 não informou a tarde e recebeu o rótulo "fraca". Um `ELSE` quer dizer "falso ou não sei". Se a diferença importa, escreva a linha `WHEN tarde IS NULL THEN 'sem dado'` antes das outras.

No caso do `UNIQUE`, a documentação do PostgreSQL informa que o padrão deixa a escolha para cada banco, e que `NULLS NOT DISTINCT` muda o comportamento dele [@pgconstraints]. A página do SQLite, em um levantamento antigo com vários bancos, já mostrava produtos dos dois lados [@sqlitenulls].

### A chave estrangeira pela metade
Uma chave estrangeira de duas colunas promete que o par existe na outra tabela. Se uma das duas é nula, a promessa não é cobrada, nem para a parte preenchida. A documentação do PostgreSQL diz isso e oferece `MATCH FULL`, que recusa a mistura [@pgconstraints].

```sql rodar
CREATE TABLE salas (predio INTEGER, sala INTEGER,
  PRIMARY KEY (predio, sala));
CREATE TABLE reservas (predio INTEGER, sala INTEGER,
  FOREIGN KEY (predio, sala) REFERENCES salas (predio, sala));

INSERT INTO reservas VALUES (99, NULL);
SELECT count(*) AS reservas_sem_predio FROM reservas;
```

O prédio 99 não existe em lugar nenhum. O remédio costuma ser declarar as duas colunas `NOT NULL`.

### Ao atravessar uma API, o nulo pode virar uma ordem
Em um documento JSON, "o campo veio nulo" e "o campo não veio" são coisas diferentes, e há um padrão da internet que usa a diferença. No formato de atualização parcial da RFC 7396, um campo nulo manda **remover** o valor, e um campo ausente manda deixar como está [@rfc7396, seção 1]. Um programa que lê uma linha do banco e envia tudo, inclusive os nulos, pode apagar do outro lado o que só ele não sabia. Antes de ligar dois sistemas, escreva em uma frase o que o nulo quer dizer em cada um.

### A coluna nova nasce com um passado vazio
Quando se acrescenta uma coluna, as linhas antigas ficam nulas nela. O System R já fazia assim em 1976 [@astrahan1976, p. 107]. Esse nulo não quer dizer "a pessoa não respondeu", e sim "ainda não se perguntava". Uma taxa de preenchimento calculada sobre a tabela toda mistura os dois. Conte só a partir da data em que a coluna passou a existir.

## Trocar por zero é escolher o pior caso
`coalesce(mm, 0)` parece neutro. Uma conta curta mostra o que ele faz com a média.

::: teorema Limites da média com valores ausentes
Suponha que todo valor, visto ou não, esteja entre $L$ e $U$. Se uma fração $\pi$ foi observada, com média $m$, a média verdadeira $\mu$ satisfaz

$$ \pi m + (1-\pi)L \;\le\; \mu \;\le\; \pi m + (1-\pi)U $$

e nenhum limite mais apertado vale sem outra hipótese.
:::
::: demonstracao
A média de tudo é $\pi m + (1-\pi) f$, em que $f$ é a média dos ausentes. Como cada ausente está entre $L$ e $U$, $f$ também está. Os dois extremos acontecem de verdade quando todos os ausentes valem $L$ ou todos valem $U$, e os dados observados não distinguem esses casos.
:::

Na tabela da aula, três dias em quatro foram medidos, com média 20/3. Se nenhum dia pode passar de 100 mm, a média verdadeira está entre 5 e 30. Trocar por zero dá exatamente 5: `coalesce(mm, 0)` não é um meio-termo, é o **limite inferior**. E `avg(mm)`, que dá 6,67, supõe que os dias sem medida se parecem com os outros.

```svg alt="Régua de 0 a 30 milímetros com uma faixa azul de 5 a 30; a média sem o ausente fica em 6,67, perto do começo" legenda="Trocar a ausência por zero cai na ponta esquerda da faixa. Os dados não dizem em que ponto da faixa a média está."
<svg viewBox="0 0 400 200" font-family="system-ui"><rect width="400" height="200" fill="#0f1419"/><path d="M30 110H380" stroke="#a9b7c6" stroke-width="2"/><path d="M30 104V116" stroke="#a9b7c6" stroke-width="2"/><text x="30" y="136" fill="#a9b7c6" font-size="15" text-anchor="middle">0</text><path d="M130 104V116" stroke="#a9b7c6" stroke-width="2"/><text x="130" y="136" fill="#a9b7c6" font-size="15" text-anchor="middle">10</text><path d="M230 104V116" stroke="#a9b7c6" stroke-width="2"/><text x="230" y="136" fill="#a9b7c6" font-size="15" text-anchor="middle">20</text><path d="M330 104V116" stroke="#a9b7c6" stroke-width="2"/><text x="330" y="136" fill="#a9b7c6" font-size="15" text-anchor="middle">30</text><rect x="80" y="98" width="250" height="24" rx="5" fill="#6aaeff" opacity=".35"/><path d="M80 48V110" stroke="#fb8b8b" stroke-width="2"/><circle cx="80" cy="110" r="6" fill="#fb8b8b"/><text x="80" y="40" fill="#fb8b8b" font-size="15" text-anchor="start" font-weight="700">5: trocar por 0</text><path d="M97 76V110" stroke="#facc15" stroke-width="2"/><circle cx="97" cy="110" r="6" fill="#facc15"/><text x="97" y="68" fill="#facc15" font-size="15" text-anchor="start" font-weight="700">6,67: avg</text><path d="M330 48V110" stroke="#fb8b8b" stroke-width="2"/><circle cx="330" cy="110" r="6" fill="#fb8b8b"/><text x="372" y="40" fill="#fb8b8b" font-size="15" text-anchor="end" font-weight="700">30: teto</text><text x="205" y="168" fill="#6aaeff" font-size="15" text-anchor="middle">a média verdadeira está na faixa azul</text><text x="205" y="190" fill="#a9b7c6" font-size="15" text-anchor="middle">milímetros por dia, teto de 100 no dia 3</text></svg>
```

```sql rodar
CREATE TABLE chuva (dia INTEGER, mm INTEGER);
INSERT INTO chuva VALUES (1, 12), (2, 0), (3, NULL), (4, 8);

SELECT avg(coalesce(mm, 0)) AS minimo,
       round(avg(mm), 2) AS so_medidos,
       avg(coalesce(mm, 100)) AS maximo,
       count(mm) / count(*) AS fracao_medida
FROM chuva;
```

Publicar as quatro colunas é honesto e custa uma linha. A largura da faixa é $(1-\pi)(U-L)$: ela só depende de quanto falta e de quanto o valor pode variar. Nenhum volume de dados a encolhe. A estatística chama isso de identificação parcial, e a pesquisa atual procura hipóteses fracas que apertem a faixa sem fingir certeza [@daly2023].

## O zero de quem não tem como reclamar
A horta da aula cresceu e virou uma rede de quatro. A prefeitura, que paga a manutenção, pediu um quadro por trimestre com as queixas sobre a água. O quadro mostrou: Norte, 6; Leste, 0; Sul, 0; Oeste, 0. A prefeitura quis saber o que havia de errado com a Norte.

Não havia nada de errado com a Norte. Ela tinha um caderno de queixas na entrada, e a Leste também. Sul e Oeste nunca tiveram onde reclamar. Os dados são inventados.

```sql rodar
CREATE TABLE hortas AS SELECT *
  FROM (VALUES ('Norte', true, 6), ('Leste', true, 0),
    ('Oeste', false, NULL), ('Sul', false, NULL))
    AS t(horta, tem_caderno, queixas);

SELECT horta, coalesce(queixas, 0) AS quadro_antigo,
       CASE WHEN tem_caderno THEN queixas::varchar
            ELSE 'ainda não medido' END AS quadro_novo
FROM hortas ORDER BY horta;

SELECT count(queixas) AS medidas, count(*) AS hortas
FROM hortas;
```

O `coalesce` transformou "não sei" em "tudo bem". Na prática da autora, que é experiência e não pesquisa, um indicador combinado que ainda não pode ser medido **continua no quadro**, com três coisas: a palavra "ainda não medido", o motivo e o que destrava. Zero parece resultado. Sumir com a linha parece esquecimento, ou esperteza.

As instituições que publicam tabelas resolveram isso faz tempo. As normas do IBGE têm um sinal para cada situação [@ibge1993, p. 18]:

| Sinal | O que quer dizer |
|---|---|
| `-` | O número é zero de verdade, e não por arredondamento |
| `..` | Não se aplica |
| `...` | O dado não está disponível |
| `x` | Existe e foi omitido para não identificar ninguém |

O traço surpreende: em muitos quadros de empresa ele quer dizer "não temos", e na norma do IBGE quer dizer zero. Se você usar um sinal, escreva a legenda embaixo. Por extenso é melhor.

Agora as pessoas. Luana monta o quadro. Zeca coordena a horta Sul e pediu a ela, com educação, que deixasse o zero: "Se aparecer 'não medido', vão achar que eu escondo alguma coisa". Ele não escondia. Sabia que a prefeitura compara as hortas, e que explicação de rodapé ninguém lê. Irene, da Norte, ligou no mesmo dia: "Eu ponho um caderno na porta, e sou eu que fico com cara de problema?".

Os dois pedidos eram justos e puxavam para lados opostos. O zero protegia Zeca e **punia Irene por ter perguntado**. Se nada mudasse, o caderno da Norte sumiria até o fim do ano, e a rede passaria a ter zero queixas em todas as hortas.

Luana não achava que Zeca tivesse má intenção, e a pesquisa sugere que o silêncio engana mesmo sem ela. Ginger Zhe Jin, Michael Luca e Daniel Martin montaram um jogo em que uma pessoa sabia um número e podia mostrá-lo ou calar. Quem tinha número bom mostrava; quem tinha número ruim calava. E quem recebia o silêncio, em muitos casos, desconfiava menos do que deveria [@jin2021]. Lemos o resumo. No jogo, calar era uma escolha, e na horta Sul não era. O efeito sobre quem lê é o que nos importa: **a pessoa do outro lado não vai adivinhar que o zero é um silêncio.** Alguém precisa escrever.

Ela tinha duas saídas honestas. Tirar o indicador do quadro até as quatro hortas terem caderno: ninguém passaria vergonha, e a queixa real da Norte, um cano com ferrugem, sumiria junto. Ou publicar com as palavras certas e aguentar a conversa. Escolheu a segunda e mudou a ordem do quadro. A primeira linha passou a ser "**2 de 4 hortas têm onde reclamar**". Abaixo, Sul e Oeste: "ainda não medido; falta o caderno, que chega em 10 de maio". A data foi Zeca quem deu.

O preço caiu sobre Luana. A prefeitura perguntou por que o quadro anterior dizia zero, e ela respondeu que tinha sido um erro dela: trocar o vazio por zero para a conta não falhar. Foi uma manhã ruim. Em julho, com os quatro cadernos, a Sul apareceu com 4 queixas. Zeca foi o primeiro a mandar o número.

::: exercicio Responda a Zeca
Ele escreve: "Põe zero, por favor. Ninguém reclamou mesmo". Responda em até quatro linhas.
:::

::: solucao
"Zeca, pode ser que ninguém tenha reclamado, e pode ser que não tenham achado onde. Com zero, a prefeitura vai concluir que a água aí está boa, e eu não consigo garantir isso. Vou escrever 'ainda não medido: falta o caderno' e, ao lado, a data em que ele chega. Me diz que data posso pôr? Assim fica claro que não é descuido seu."

**Critérios.** Dá a ele o benefício da dúvida? Explica o que o zero faria outra pessoa concluir? Mantém a palavra certa mesmo com o pedido? Oferece algo que resolve a preocupação dele, que é parecer negligente? Uma resposta que diz "o banco não permite" foge da conversa, e nem é verdade.
:::

Um degrau acima, quem é principal muda a origem: a tabela ganha a coluna `tem_caderno`, e o quadro deixa de depender da memória de Luana. Quem dirige olha para Irene. A forma mais rápida de acabar com as más notícias é tratar mal quem as traz primeiro.

## O viés tem uma fórmula, e ela explica quando a média engana
Quando é seguro ignorar os ausentes? Rubin deu em 1976 a classificação que se usa até hoje [@pereira2014, p. 13]:
- **Falta por acaso completo** (em inglês, MCAR): a ausência não tem relação com nada. O caderno molhou.
- **Falta por acaso, dado o que se vê** (MAR): a ausência depende de algo registrado. Ninguém mede no dia de folga, e a escala está na tabela.
- **Falta por causa do próprio valor** (MNAR): a ausência depende do que não se viu. A chuva forte derrubou o medidor.

::: teorema Tamanho do erro ao usar só os observados
Seja $Y$ o valor de uma linha sorteada e $R$ igual a 1 se ele foi observado e 0 se não, com $\pi = \Pr[R=1] > 0$. Então

$$ E[Y \mid R=1] - E[Y] = \frac{\operatorname{Cov}(Y, R)}{\pi} $$
:::
::: demonstracao
Como $R$ só vale 0 ou 1, $E[YR] = \pi\,E[Y \mid R=1]$. Pela definição de covariância, $\operatorname{Cov}(Y,R) = E[YR] - E[Y]\,\pi$. Substitua o primeiro no segundo e divida por $\pi$.
:::

O erro só some quando estar presente não tem relação com o valor. E note o que não aparece na fórmula: o tamanho da tabela.

::: experimento Três causas, a mesma quantidade de nulos
São 200 mil dias simulados, com semente fixa. Nos três casos falta perto de um quinto dos dias. No segundo, um dia em cada cinco é de folga, chove mais nele por construção, e é nele que se deixa de medir.
```python rodar
import random


def simular(n=200_000):
    r = random.Random(3)
    dias = []
    for i in range(n):
        folga = i % 5 == 0
        tipica = 12 if folga else 6
        dias.append((folga, r.expovariate(1 / tipica)))
    corte = sorted(mm for _, mm in dias)[int(0.8 * n)]
    acaso = [mm for _, mm in dias if r.random() > 0.2]
    na_folga = [mm for folga, mm in dias if not folga]
    na_chuva_forte = [mm for _, mm in dias if mm < corte]
    media = lambda v: round(sum(v) / len(v), 1)
    return [media([mm for _, mm in dias]), media(acaso), media(na_folga), media(na_chuva_forte)]


nomes = ("verdadeira", "falta por acaso", "falta na folga", "falta na chuva forte")
for nome, valor in zip(nomes, simular()):
    print(f"{nome:22}{valor}")
```
:::

Os três `avg` rodam sem erro e não avisam nada. No caso da folga pode haver conserto dentro da tabela, se alguns dias de folga tiverem medida.

::: teorema O conserto por grupos
Seja $G$ uma coluna sempre preenchida. Se, dentro de cada grupo, estar presente não tem relação com o valor, e todo grupo tem alguma observação, então

$$ E[Y] = \sum_g \Pr[G=g]\; E[Y \mid G=g, R=1] $$
:::
::: demonstracao
Sempre vale $E[Y] = \sum_g \Pr[G=g]\,E[Y \mid G=g]$. Dentro do grupo $g$, a covariância entre $Y$ e $R$ é zero por hipótese. Pelo teorema anterior aplicado ao grupo, $E[Y \mid G=g] = E[Y \mid G=g, R=1]$.
:::

Em SQL são duas etapas: a média dos presentes em cada grupo, e depois a média ponderada pela quantidade de **linhas**, com ou sem medida.

```sql rodar
CREATE TABLE dias (folga BOOLEAN, mm INTEGER);
INSERT INTO dias VALUES (false, 6), (false, 4), (false, 5),
  (false, 5), (true, 12), (true, NULL), (true, NULL),
  (true, NULL);

SELECT avg(mm) AS direta FROM dias;

SELECT sum(media * linhas) / sum(linhas) AS por_grupo
FROM (SELECT folga, avg(mm) AS media, count(*) AS linhas
      FROM dias GROUP BY folga);
```

A média direta dá 6,4 e a corrigida, 8,5. A segunda confia em uma única medida de folga para representar quatro dias: a correção troca viés por incerteza, e as duas coisas devem ser ditas. Na simulação nem isso resta, porque nenhuma folga foi medida.

No terceiro caso, os dados sozinhos não resolvem. Olhar só para a tabela, em geral, também não separa o terceiro caso do segundo, já que a diferença está justamente no que não foi visto.

Uma revisão recente observa que a maior parte dos métodos de preenchimento é estudada para o primeiro caso, que é o mais tratável, enquanto os outros dois são menos compreendidos [@zhou2024, p. 1 e 2].

## Antes de qualquer conta, procure os nulos disfarçados
Nenhuma regra desta aula protege contra o 99.99, porque para o banco ele é um número. Uma consulta de inspeção ajuda: valores que se repetem demais e ficam longe do resto merecem uma pergunta ao dono do dado.

```sql rodar
CREATE TABLE leituras AS
  SELECT i AS dia, CASE WHEN i % 7 = 0 THEN 99.99
                        ELSE (i * 13 % 50) / 10 END AS polegadas
  FROM range(1, 71) t(i);

SELECT polegadas, count(*) AS vezes,
       round(polegadas - (SELECT max(polegadas) FROM leituras
                          WHERE polegadas < l.polegadas), 2)
       AS salto
FROM leituras l
GROUP BY polegadas
ORDER BY vezes DESC, polegadas LIMIT 2;

SELECT round(avg(polegadas), 2) AS com_disfarce,
       round(avg(nullif(polegadas, 99.99)), 2) AS sem_disfarce
FROM leituras;
```

`nullif(a, b)` devolve nulo quando os dois são iguais, e é o caminho de volta: transforma o sentinela em ausência declarada. Faça isso o mais cedo possível, na entrada dos dados, e anote. Só aplique a colunas em que o número combinado não pode ser uma medida de verdade.

## Preencher é uma decisão de quem analisa, e não de quem guarda
Preencher ausências por estimativa se chama **imputação**. No Brasil, há trabalho direto sobre o assunto desta aula. A tese de Valiana Teodoro, na USP, comparou formas de preencher séries de chuva diária, com modelos que usam mês, ano e dados de chuva em grade [@teodoro2019]. A dissertação de Edna Pereira, na UnB, tratou do mesmo problema em provas: uma questão em branco pode ser falta de tempo ou falta de conhecimento, e contar como erro mistura as duas [@pereira2014, p. 13].

A regra prática para uma tabela compartilhada é guardar o nulo, guardar o motivo em outra coluna quando ele for conhecido, e preencher só na consulta ou em uma coluna nova, com nome que conte a verdade, como `mm_estimado`. Quem apaga o nulo na origem tira de todos os outros a chance de fazer diferente.

::: limite O que muda de banco para banco
Tudo o que rodou aqui é DuckDB. Três diferenças documentadas costumam morder em migrações. O Oracle trata texto vazio como nulo [@oraclenulls]. O SQL Server tem uma opção antiga em que `= NULL` funciona como `IS NULL`, fora do padrão [@mssqlnulls]. E a posição dos nulos na ordenação varia. Teste as três antes de trocar de banco.
:::

# agora
## Exercícios do básico ao de qualificação
::: exercicio Calcular sem rodar
Com `a` nulo e `b` igual a 3, diga o valor de: (a) `a > 1 OR b = 3`; (b) `a > 1 AND b = 4`; (c) `NOT (a > 1 AND b = 3)`; (d) `a = a`; (e) `coalesce(a, b) = 3`.
:::
::: solucao
Troque por números. (a) $\max(\tfrac12, 1) = 1$: verdadeiro. (b) $\min(\tfrac12, 0) = 0$: falso. (c) $1 - \min(\tfrac12, 1) = \tfrac12$: nulo. (d) nulo, embora qualquer valor seja igual a si mesmo: é uma resposta certa que o SQL não enxerga. (e) `coalesce` devolve 3, e a comparação é verdadeira.
:::

::: exercicio Fechar a conta
Uma tabela de 1.000 pessoas tem 620 com `idade >= 18` e 310 com `idade < 18`. Um relatório diz "38% são menores". O que houve, e quais são o menor e o maior percentual possível de menores?
:::
::: solucao
Faltam 70 pessoas, as de idade ausente. O relatório contou todas como menores: $(310 + 70)/1000 = 38\%$. O percentual verdadeiro está entre $310/1000 = 31\%$, se nenhuma das 70 for menor, e $38\%$, se todas forem. Entre as que informaram, é $310/930 = 33{,}3\%$. Um texto honesto diz: "31% declararam ser menores; 7% não informaram".
:::

::: exercicio Uma regra que barre o que você quer barrar
Uma tabela de pagamentos tem `metodo` e `numero_cheque`. A regra do negócio: se o método é cheque, o número é obrigatório. Alguém escreveu `CHECK (metodo <> 'cheque' OR numero_cheque > 0)`. Mostre uma linha errada que passa e conserte.
:::
::: solucao
Com método cheque e número nulo, a condição é "falso ou nulo", que dá nulo, e o `CHECK` aceita. O conserto faz a pergunta sobre ausência de forma explícita, e também impede método nulo.
```sql rodar
CREATE TABLE antes (metodo VARCHAR, numero INTEGER,
  CHECK (metodo <> 'cheque' OR numero > 0));
INSERT INTO antes VALUES ('cheque', NULL);
SELECT count(*) AS entrou_errado FROM antes;

CREATE TABLE depois (metodo VARCHAR NOT NULL, numero INTEGER,
  CHECK (metodo <> 'cheque'
         OR (numero IS NOT NULL AND numero > 0)));
INSERT INTO depois VALUES ('pix', NULL), ('cheque', 7);
SELECT count(*) AS entraram_certas FROM depois;
```
Com a segunda tabela, inserir `('cheque', NULL)` dá erro.
:::

::: exercicio Traduzir para duas respostas
Escreva a condição $\varphi^+$ para `NOT (mm > 5 AND vento = 0)`, usando a construção da parte das linhas. Confira em que linhas ela difere de `mm <= 5 OR vento <> 0`.
:::
::: solucao
$(\neg(p \wedge q))^+ = (p \wedge q)^- = p^- \vee q^-$. Então: `(mm <= 5 AND mm IS NOT NULL) OR (vento <> 0 AND vento IS NOT NULL)`. Como filtro de `WHERE`, ela escolhe as mesmas linhas que `mm <= 5 OR vento <> 0`: nas duas, é suficiente uma das partes ser verdadeira, e uma comparação com nulo nunca é. A diferença aparece fora do `WHERE`. Negue as duas de novo: a primeira nunca dá nulo, e a negação dela passa a valer nas linhas em que não se sabe.
:::

::: exercicio Medir um viés
Em uma pesquisa, 80% responderam a renda, com média 3.000. Quem não respondeu tem, na verdade, média 5.000. Calcule a média verdadeira, o erro de usar só os respondentes e $\operatorname{Cov}(Y, R)$. Confira o teorema.
:::
::: solucao
Média verdadeira: $0{,}8 \cdot 3000 + 0{,}2 \cdot 5000 = 3400$. Erro: $3000 - 3400 = -400$. Covariância: $E[YR] - E[Y]\,\pi = 0{,}8 \cdot 3000 - 3400 \cdot 0{,}8 = 2400 - 2720 = -320$. Dividindo por $\pi$: $-320/0{,}8 = -400$. Confere. O sinal negativo diz que estar presente anda junto com renda menor.
:::

::: exercicio Nível de qualificação: até onde vai a garantia
Considere consultas feitas com filtro (sem `IS NULL`), projeção e junção, sem repetição, sem subtração, `NOT IN` ou `NOT EXISTS`. Os nulos são valores que existem e faltam. (a) Prove que toda linha **sem nulos** devolvida pelo SQL está na resposta em qualquer preenchimento da base. (b) Mostre que o SQL pode deixar de devolver uma linha certa. (c) Diga em que passo a prova de (a) quebra se a consulta tiver `EXCEPT`.
:::
::: solucao
**(a)** Escreva a consulta como uma projeção de um filtro $\varphi$ sobre a combinação das linhas das tabelas. Seja $u$ uma linha devolvida, sem nulos. Ela vem de linhas $t_1, \dots, t_n$ das tabelas, em que $\varphi$ é verdadeira pela lógica de três valores. Preencha a base com $h$. As linhas $h(t_1), \dots, h(t_n)$ estão na base preenchida. Pelo teorema da parte que roda, aplicado à linha combinada, $\varphi$ é verdadeira nelas. Logo, a consulta devolve a projeção de $h(t_1), \dots, h(t_n)$, que é $h(u)$. Como $u$ não tem nulos, $h(u) = u$. Isso é o que Libkin enuncia para uniões de consultas conjuntivas [@libkin2016, proposição 3.2].

**(b)** Tabela com `id` 1 e `mm` nulo, consulta `SELECT id WHERE mm = 0 OR mm <> 0`. A linha 1 é certa e não sai.

**(c)** A prova usa que linhas devolvidas continuam devolvidas depois de preencher. Com `EXCEPT`, a linha sai porque **não** apareceu do outro lado, e preencher um nulo pode fazê-la aparecer. O experimento dos lotes é exatamente isso.
:::

## Um roteiro de pesquisa que cabe em um mês
**Pergunta.** Em bases públicas brasileiras de um tema, por exemplo saúde ou clima, quantas ausências estão escritas como nulo e quantas como valor sentinela?

1. Escolha dez arquivos do mesmo órgão, com dicionário de dados.
2. Liste para cada coluna numérica os valores mais frequentes e os extremos. Marque como suspeitos os repetidos demais e longe do resto, como 99, 999 e -1.
3. Confira cada suspeito no dicionário. Registre: documentado, não documentado, valor real.
4. Refaça uma estatística publicada tratando os sentinelas como ausência e compare.

**Ameaças à validade.** Dez arquivos de um órgão não representam o governo. Um 99 pode ser idade de verdade. A escolha dos suspeitos depende do seu corte: publique a regra e faça uma segunda pessoa repetir a marcação.

# lembrar
## O que está provado, o que foi medido e o que é escolha
| Afirmação | Tipo | Onde deixa de valer |
|---|---|---|
| Um `true` do SQL em uma linha vale em todo preenchimento | provado nesta aula | com `IS NULL` na condição; se o nulo quer dizer "não se aplica" |
| Achar todas as respostas certas é caro em geral | provado | condições pequenas |
| O terceiro valor não aumenta o poder do SQL | provado por outros | nenhum contraexemplo conhecido, no núcleo estudado |
| `avg` erra por $\operatorname{Cov}(Y,R)/\pi$ | provado nesta aula | nunca; a dificuldade é não conhecer a covariância |
| As pessoas preferem mais linhas no `NOT IN` | medido com até 175 pessoas | amostra voluntária |
| Consultas com negação devolvem linhas sem garantia | medido com nulos sorteados | dados em que os nulos se concentram |
| Declare `NOT NULL` sempre que for verdade | recomendação | quando a ausência é informação |

## Três saídas para o mesmo incômodo
::: debate Proibir, simplificar ou enriquecer?
**Proibir.** Há uma tradição, ligada a Date e Darwen, que recomenda evitar nulos e propõe linguagens sem eles. Libkin e Peterfreund a citam e respondem que, em grandes volumes de dados, a ausência é difícil de evitar [@libkin2020, p. 1]. Os dados dão razão aos dois. Quase 70% dos participantes da pesquisa declaram colunas `NOT NULL` com frequência [@toussaint2022, p. 2618]. E, em um grande serviço de análise, há colunas com mais de 99% de nulos [@vanrenen2024, p. 9 do PDF].

**Simplificar.** A proposta de Libkin e Peterfreund é avaliar comparações com nulo como falsas desde o começo. Em uma consulta a 57 pessoas, as respostas de duas saídas foram preferidas por cerca de três a um nas consultas em que as lógicas divergem. Os próprios autores pedem cautela com esse número [@libkin2020, p. 9]. O preço é silencioso: `NOT (x = 5)` passaria a incluir as linhas de `x` ausente.

**Enriquecer.** Guagliardo e Libkin sugerem um modo opcional que só devolva respostas garantidas. O custo medido ficou abaixo de 4% em algumas consultas e reduziu à metade a velocidade de outra [@guagliardo2016, p. 2]. Mas a pesquisa com usuários aponta o contrário do que essa linha supõe: as pessoas reclamam de receber linhas de menos, e não de mais [@toussaint2022, p. 2622].

A leitura desta aula é que as três respondem a perguntas diferentes. Proibir serve a colunas em que a ausência é erro. Simplificar serve a quem escreve. Enriquecer serve a decisões em que uma linha errada custa caro. Nos bancos citados nesta aula, não encontramos as três.
:::

## Problemas em aberto e como atacá-los
::: aberto O que é uma resposta certa quando há soma e média?
Se um valor falta, nenhuma soma é certa, e quase todas são possíveis. Console, Libkin e Peterfreund mostram que os dois extremos são inúteis para números e propõem tratar cada ausência como uma distribuição de probabilidade. Calcular as probabilidades exatas é intratável, e eles dão aproximações [@console2022, p. 1].

**Pergunta:** uma faixa, como a do teorema dos limites, é mais útil para quem decide do que uma probabilidade? **Método:** a mesma decisão apresentada de três formas a grupos sorteados. **Ameaça:** a decisão fictícia não tem consequência. **O que mudaria a conclusão:** se as pessoas ignorassem a faixa e usassem só o ponto do meio.
:::

::: aberto Consultar levando em conta a causa da falta
Um preprint de 2026, de Bertossi, Toumani e Buron, junta as duas comunidades desta aula. O motivo da ausência entra como um grafo de causas, e a base vira um conjunto de mundos possíveis com pesos. Eles obtêm casos em que a resposta sai em tempo razoável e outros em que é difícil [@bertossi2026, p. 1 a 3].

**O que falta:** os autores deixam de fora, como trabalho separado, descobrir o grafo e verificar se ele combina com os dados [@bertossi2026, p. 2]. **Um passo viável:** com dados simulados em que a causa é conhecida, medir quanto a resposta piora quando o grafo está errado em uma seta. **Ameaça:** simulação própria tende a favorecer o método. **O que mudaria a conclusão:** se um grafo levemente errado fosse pior do que ignorar a causa.
:::

::: aberto Como guardar o motivo sem complicar a consulta
A pesquisa achou mais de vinte combinações de sentidos para o nulo e concluiu que não há solução satisfatória pronta [@toussaint2022, p. 2623].

**Pergunta:** uma coluna de motivo ao lado reduz erros de interpretação? **Método:** duas versões da mesma tabela, com e sem o motivo, e perguntas de análise a pessoas da área. **Dado:** acertos e tempo. **Ameaça:** o motivo chama atenção para o problema durante o teste, o que não aconteceria no dia a dia. **O que mudaria a conclusão:** se a coluna de motivo também viesse nula na maior parte das linhas, o que é provável fora do laboratório.
:::

## Para onde levar isto
A regra de `GROUP BY`, em que dois nulos formam um grupo, continua em [aula:groupby]. A linha nula que nasce de uma junção à esquerda está em [aula:join]. Se a sua ferramenta é o Python, [aula:pandas] mostra as marcas que ela usa. E o costume de contar ausências antes de confiar em um número volta em [aula:dimensoes].
