# ideia
## Uma consulta é uma função de tabelas em tabelas
O texto acima diz que a consulta descreve o resultado. Dá para tornar isso exato. Uma tabela de SQL aceita linhas repetidas, e a quantidade de repetições importa: três vendas iguais são três vendas. O objeto matemático que guarda elementos e quantas vezes cada um aparece se chama **multiconjunto**.

::: definicao Tabela, filtro e projeção
Uma tabela $R$ associa a cada linha possível $t$ um número inteiro $R(t) \ge 0$, a quantidade de cópias de $t$. Escreva $[p(t)]$ para 1 quando a condição $p$ é verdadeira na linha $t$ e 0 quando não é. Então:

$$ \text{filtro:}\quad \sigma_p(R)(t) = R(t)\cdot[p(t)] $$
$$ \text{projeção:}\quad \pi_A(R)(u) = \sum_{t\,:\,t.A = u} R(t) $$

O filtro é o `WHERE`: cada cópia fica ou sai. A projeção é o `SELECT`: linhas que ficam iguais nas colunas escolhidas $A$ somam as suas cópias.
:::

Essa leitura de tabelas como funções que contam cópias foi estudada para álgebras muito gerais. Ela sustenta ferramentas que provam que duas consultas dão sempre o mesmo resultado [@chu2018, p. 1 a 3]. Guagliardo e Libkin escreveram, com multiconjuntos e nulos, a semântica formal do núcleo `SELECT`, `FROM`, `WHERE` e subconsultas. Eles a compararam com bancos reais em um grande número de consultas sorteadas, porque o padrão é escrito em língua natural e admite leituras diferentes [@guagliardo2017, p. 27 e 28].

Aqui há uma armadilha de vocabulário. Na álgebra relacional, **seleção** é o filtro de linhas, ou seja, o `WHERE`. A palavra `SELECT` do SQL faz a **projeção**. Quem lê um livro de teoria depois de aprender SQL costuma tropeçar nisso.

## Conjunto, multiconjunto e lista são três respostas diferentes
Pergunte "de que anos são os livros?" à tabela da aula. Há três respostas defensáveis, e cada uma é um tipo de objeto.

::: experimento Três objetos para a mesma pergunta
Conte as linhas de cada resultado antes de rodar. A tabela tem dois livros de 2015.
```sql rodar
CREATE TABLE livros
  (titulo VARCHAR, ano INTEGER, paginas INTEGER);
INSERT INTO livros VALUES
  ('Rio acima', 2004, 310), ('Horta na janela', 2015, 120),
  ('Mapa do som', 2021, 240), ('Noite de feira', 2010, 180),
  ('Ponte velha', 1998, 420), ('Casa de barro', 2015, 90);

SELECT count(*) AS com_repeticao
FROM (SELECT ano FROM livros);
SELECT count(*) AS sem_repeticao
FROM (SELECT DISTINCT ano FROM livros);
SELECT ano FROM livros ORDER BY ano DESC;
```
:::

| Objeto | Repetição conta? | Posição conta? | Como se pede em SQL |
|---|---|---|---|
| Conjunto | não | não | `SELECT DISTINCT` |
| Multiconjunto | sim | não | `SELECT` |
| Lista | sim | sim | `SELECT` com `ORDER BY` no fim |

A diferença entre as duas primeiras linhas da tabela decide somas e contagens. A diferença entre a segunda e a terceira decide o que `LIMIT` quer dizer. Quase todo defeito desta aula vem de tratar um desses objetos como se fosse outro.

## A ordem saiu do modelo de propósito, e voltou por encomenda
Em 1970, Codd listou três dependências que os sistemas da época impunham aos programas. A primeira era a **dependência da ordem**: o programa contava com a ordem em que as linhas estavam guardadas e tendia a falhar quando ela mudava. Ele observou que os sistemas conhecidos não separavam a ordem de apresentação da ordem de armazenamento [@codd1970, p. 377 e 378]. A solução dele foi radical. Uma relação é um conjunto, e um conjunto não tem primeira linha. Na projeção de Codd, as repetições também somem [@codd1970, p. 383].

O SQL herdou metade disso, e a história aparece nos documentos. Em 1974, Chamberlin e Boyce apresentaram a linguagem, ainda com o nome de SEQUEL, com o bloco `SELECT`, `FROM`, `WHERE` [@chamberlin1974, p. 253 e 254]. Leia a gramática no fim do artigo e duas ausências chamam atenção:
- **Não há `ORDER BY`.** A linguagem não tinha como pedir ordem [@chamberlin1974, p. 262 a 264].
- **As repetições sumiam por padrão.** Elas só eram preservadas quando o resultado ia para uma função como a média [@chamberlin1974, p. 256].

Dois anos depois, o artigo do System R, o protótipo da IBM que executava a linguagem, mostra as duas decisões mudadas. O `ORDER BY` entrou como novidade. A eliminação de repetições deixou de ser automática, com o motivo escrito: ela é cara e nem sempre é necessária [@astrahan1976, p. 104]. O mesmo texto avisa que, sem `ORDER BY`, o resultado sai na ordem que o caminho de acesso escolhido produzir [@astrahan1976, p. 106].

Então o comportamento que você viu hoje, com dois 2015 na lista de anos, é uma escolha de desempenho de 1976 que virou padrão mundial. Ela tem uma vantagem que não era o motivo original: o multiconjunto preserva a distribuição dos dados, e é dela que as contas dependem [@guagliardo2017, p. 27].

## A ordem em que se escreve não é a ordem do sentido
A aula já avisou que o raciocínio começa no `FROM`. A documentação do PostgreSQL descreve o processamento geral nessa linha: primeiro as fontes, depois o filtro, depois os grupos, depois as expressões de saída, e por fim ordenar e limitar [@pgselect].

```svg alt="Cinco partes na ordem escrita, SELECT, FROM, WHERE, ORDER BY e LIMIT, ligadas à ordem do sentido, em que FROM vem primeiro e SELECT vem em terceiro" legenda="Siga a linha amarela: a parte escrita em primeiro lugar é a terceira a fazer sentido. As outras mantêm a ordem entre si."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="95" y="28" fill="#6aaeff" font-size="16" text-anchor="middle" font-weight="700">ordem escrita</text><text x="305" y="28" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">ordem do sentido</text><rect x="25" y="46" width="140" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="95" y="70" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">SELECT</text><rect x="25" y="95" width="140" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="95" y="119" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">FROM</text><rect x="25" y="144" width="140" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="95" y="168" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">WHERE</text><rect x="25" y="193" width="140" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="95" y="217" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">ORDER BY</text><rect x="25" y="242" width="140" height="36" rx="8" fill="#17202c" stroke="#6aaeff" stroke-width="2"/><text x="95" y="266" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">LIMIT</text><rect x="235" y="46" width="140" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="305" y="70" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">1. FROM</text><rect x="235" y="95" width="140" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="305" y="119" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">2. WHERE</text><rect x="235" y="144" width="140" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="305" y="168" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">3. SELECT</text><rect x="235" y="193" width="140" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="305" y="217" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">4. ORDER BY</text><rect x="235" y="242" width="140" height="36" rx="8" fill="#17202c" stroke="#34d399" stroke-width="2"/><text x="305" y="266" fill="#e6edf3" font-size="15" text-anchor="middle" font-weight="700">5. LIMIT</text><path d="M167 64L231 162" stroke="#facc15" stroke-width="2.5" fill="none"/><circle cx="231" cy="162" r="4" fill="#facc15"/><path d="M167 113L231 64" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle cx="231" cy="64" r="4" fill="#a9b7c6"/><path d="M167 162L231 113" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle cx="231" cy="113" r="4" fill="#a9b7c6"/><path d="M167 211L231 211" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle cx="231" cy="211" r="4" fill="#a9b7c6"/><path d="M167 260L231 260" stroke="#a9b7c6" stroke-width="2.5" fill="none"/><circle cx="231" cy="260" r="4" fill="#a9b7c6"/></svg>
```

Isso explica comportamentos que parecem capricho. Um apelido criado no `SELECT` não existe, no padrão, quando o `WHERE` é avaliado, porque o `WHERE` faz sentido antes. No `ORDER BY` ele já existe. O DuckDB é mais permissivo e aceita o apelido também no `WHERE`; em outro banco a mesma consulta pode falhar.

"Ordem do sentido" não é ordem de execução. O banco pode filtrar enquanto lê, ler só parte das colunas ou parar antes do fim. Ele só precisa entregar o que a ordem do sentido entregaria.

::: debate Vale a pena consertar a ordem escrita?
Shute e colegas, do Google, chamam a ordem das partes de rígida, arbitrária e distante do fluxo dos dados. Propõem manter o SQL e acrescentar uma escrita em que cada passo vem depois do anterior, começando pelo `FROM` [@shute2024, p. 4052 e 4054]. Neumann e Leis fazem crítica parecida e tiram outra conclusão: propõem uma linguagem nova, com a mesma base de multiconjuntos [@neumann2024, p. 1]. Os dois grupos concordam que a semântica do SQL é boa e que a sintaxe é o problema. Discordam do remédio. Um aposta na base instalada; o outro, na regularidade.

A favor de quem quer mudar há um dado: de 130.998 consultas enviadas a um site usado sobretudo por estudantes, 38% deram erro, e 39,8% desses erros eram de sintaxe [@neumann2024, p. 1 e 2]. O dado mostra que as pessoas erram a escrita. Não mostra que errariam menos na sintaxe proposta: não encontramos, nos dois artigos, um experimento controlado que compare as duas.
:::

## O que a consulta não é
- **Não é um programa com passos.** Reescrever a consulta em outra ordem de condições não obriga o banco a nada. Volto a isso na parte das linhas.
- **Não é uma fotografia guardada.** Ela roda de novo a cada pedido, e o resultado acompanha a tabela. O que duas pessoas veem ao mesmo tempo é assunto de [aula:mvcc].
- **Não é uma busca por palavra.** `titulo = 'Horta'` compara o texto inteiro, e não acha `Horta na janela`.

# imagine
## O balcão acerta na descrição e esconde a negociação
A cena da biblioteca acerta em dois pontos. Você descreve o que quer e não o caminho. E o pedido tem partes com papéis diferentes: quais informações, quais livros, em que ordem, quantos.

Ela esconde três coisas:
- **A pessoa do balcão usa bom senso; o banco, não.** Se dois livros empatam no segundo lugar, a pessoa pergunta ou entrega os dois. O banco entrega um deles, sem avisar que havia outro.
- **A pessoa conhece a estante; o banco faz contas.** Ele mantém estatísticas sobre as tabelas e estima qual caminho custa menos. Pode errar, e a consulta continua certa, só que lenta. É o tema de [aula:indice].
- **No balcão, "livro" tem um sentido só.** Na tabela, uma linha pode ser um título, um exemplar ou uma edição. A consulta não corrige essa dúvida. A aula [aula:grao] trata dela.

# preveja
## Errar o filtro é o erro que mais sobra
Se você previu Ponte velha, aplicou a ordenação antes do filtro. A pesquisa sobre quem aprende SQL mostra que descrever as linhas certas é mesmo a parte difícil.

Presler-Marshall, Heckman e Stolee juntaram as consultas erradas de estudantes de computação de uma universidade dos Estados Unidos, em duas fases. Entre as consultas que rodavam mas davam resultado errado, 72% tinham condições erradas no `WHERE`, 1.234 casos. Faltar ou sobrar um operador como `DISTINCT` ou `GROUP BY` vinha depois, com 28,6% [@presler2021, tabela IV]. Entre os erros de escrita, 15,5% eram aspas em textos, o defeito que esta aula conserta mais adiante [@presler2021, tabela III].

Leia esses números com cuidado. As pessoas eram poucas, com dados aproveitados de 12 na primeira fase e 52 na segunda, e cada uma podia errar muitas vezes o mesmo exercício. O estudo descreve essa amostra. Ele não diz com que frequência profissionais erram.

## Um erro que não avisa é pior do que um que avisa
Junte os dois estudos desta aula. Neumann e Leis contaram consultas que o banco recusou. Presler-Marshall e colegas olharam também as que o banco aceitou. A segunda classe é a perigosa: nenhuma mensagem aparece, e o número segue para um relatório.

::: experimento Quatro previsões sobre os mesmos seis livros
Escreva a sua resposta para cada uma antes de abrir a saída.
```sql rodar
CREATE TABLE livros
  (titulo VARCHAR, ano INTEGER, paginas INTEGER);
INSERT INTO livros VALUES
  ('Rio acima', 2004, 310), ('Horta na janela', 2015, 120),
  ('Mapa do som', 2021, 240), ('Noite de feira', 2010, 180),
  ('Ponte velha', 1998, 420), ('Casa de barro', 2015, 90);

-- 1. Quantas linhas?
SELECT count(*) AS n1
FROM livros WHERE ano > 2010 OR paginas > 300;
-- 2. E com AND?
SELECT count(*) AS n2
FROM livros WHERE ano > 2010 AND paginas > 300;
-- 3. O AND amarra mais forte que o OR: qual conta sai daqui?
SELECT count(*) AS n3 FROM livros
WHERE ano = 2004 OR ano = 2015 AND paginas > 100;
-- 4. Qual texto vem primeiro?
SELECT x FROM (VALUES ('9'), ('10'), ('100')) AS t(x) ORDER BY x;
```
:::

A terceira costuma enganar. O `AND` é avaliado antes do `OR`, como a multiplicação antes da soma. A condição quer dizer "de 2004, ou então de 2015 com mais de 100 páginas". Parênteses custam dois caracteres e tiram a dúvida de quem lê.

A quarta mostra que a ordem depende do **tipo**. Como textos, `'10'` vem antes de `'9'`, porque a comparação para no primeiro caractere diferente. Um número guardado como texto ordena errado sem nenhuma mensagem.

## Quatro crenças e a regra que cada uma ignora
| Crença | O que vale | Regra ignorada |
|---|---|---|
| `LIMIT 2` devolve "as duas primeiras" | devolve duas quaisquer, se não houver ordem | multiconjunto não tem posição |
| `SELECT ano` lista os anos | lista um ano por livro | a projeção soma cópias |
| o filtro só pode usar colunas mostradas | usa qualquer coluna da tabela | o `WHERE` faz sentido antes do `SELECT` |
| a consulta deu certo no teste, então está certa | ela concordou em um conjunto de dados | equivalência é sobre todas as tabelas possíveis |

A última linha merece uma teoria, e ela vem na parte das linhas.

# rodar
## Os dois primeiros não exigem ordenar todo mundo
O passo a passo mostra a tabela sendo ordenada e depois cortada. Para seis livros, tanto faz. Para um bilhão de linhas, ordenar tudo para jogar quase tudo fora seria um desperdício. Por isso muitos bancos juntam `ORDER BY` e `LIMIT` em uma operação só, chamada de **top-k**: guardar os $k$ melhores vistos até agora.

A estrutura usada costuma ser um **monte** (em inglês, *heap*), que mantém à mão o pior dos $k$ guardados. Cada linha nova é comparada com ele. Se perde, é descartada na hora. Se ganha, entra no lugar dele. Carey e Kossmann descreveram o método em 1998, com esse limite que vai apertando, e notaram o seu limite prático: ele serve enquanto os $k$ guardados cabem na memória [@carey1998, p. 159 e 160].

Quantas linhas chegam a entrar no monte? Muito menos do que parece.

::: teorema Entradas no monte
Se $n$ linhas de valores todos diferentes chegam em ordem sorteada, com todas as ordens igualmente prováveis, o número esperado de entradas em um monte de tamanho $k \le n$ é

$$ E(n, k) = k + \sum_{i=k+1}^{n} \frac{k}{i} = k\,(1 + H_n - H_k), \qquad H_m = \sum_{i=1}^{m} \frac{1}{i} $$
:::
::: demonstracao
As $k$ primeiras linhas sempre entram. Tome a linha de número $i > k$. Ela entra se, e só se, está entre as $k$ melhores das $i$ primeiras. Em uma ordem sorteada, a posição dela no pódio dessas $i$ linhas é igualmente provável entre 1 e $i$. Logo, a probabilidade de estar entre as $k$ melhores é $k/i$. A esperança de uma soma é a soma das esperanças, mesmo que os eventos não sejam independentes. Somando de $k+1$ a $n$, sai a fórmula.
:::

Como $H_n$ cresce como o logaritmo de $n$, multiplicar a tabela por dez soma cerca de $2{,}3\,k$ entradas, e não multiplica nada. A leitura das $n$ linhas continua necessária. O que quase desaparece é o trabalho de guardar.

```svg alt="Curva que sobe devagar: 56 entradas com mil linhas, 102 com cem mil e 125 com um milhão" legenda="No eixo de baixo, cada passo multiplica as linhas. A quantidade de entradas só soma um pouco a cada multiplicação."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M52 24V206H384" stroke="#a9b7c6" stroke-width="2" fill="none"/><polyline points="52.0,192.8 60.2,189.2 68.5,185.5 76.8,181.8 85.0,178.1 93.2,174.3 101.5,170.5 109.8,166.8 118.0,163.0 126.2,159.2 134.5,155.4 142.8,151.6 151.0,147.8 159.2,144.1 167.5,140.3 175.8,136.5 184.0,132.7 192.2,128.9 200.5,125.1 208.8,121.3 217.0,117.5 225.2,113.7 233.5,109.9 241.8,106.1 250.0,102.3 258.2,98.5 266.5,94.7 274.8,90.9 283.0,87.1 291.2,83.3 299.5,79.5 307.8,75.7 316.0,71.9 324.2,68.1 332.5,64.3 340.8,60.5 349.0,56.7 357.2,52.9 365.5,49.1 373.8,45.3 382.0,41.5" fill="none" stroke="#34d399" stroke-width="3"/><circle cx="184.0" cy="132.7" r="5" fill="#facc15"/><text x="184.0" y="120.7" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">56</text><circle cx="316.0" cy="71.9" r="5" fill="#facc15"/><text x="316.0" y="59.9" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">102</text><circle cx="382.0" cy="41.5" r="5" fill="#facc15"/><text x="382.0" y="29.5" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">125</text><text x="52.0" y="226" fill="#a9b7c6" font-size="15" text-anchor="middle">10</text><text x="184.0" y="226" fill="#a9b7c6" font-size="15" text-anchor="middle">mil</text><text x="316.0" y="226" fill="#a9b7c6" font-size="15" text-anchor="middle">100 mil</text><text x="382.0" y="226" fill="#a9b7c6" font-size="15" text-anchor="middle">1 mi</text><text x="60" y="20" fill="#a9b7c6" font-size="15" text-anchor="start">entradas no monte</text><text x="218" y="250" fill="#a9b7c6" font-size="15" text-anchor="middle">linhas lidas (cada passo multiplica)</text></svg>
```

::: experimento A fórmula contra o monte de verdade
O programa sorteia ordens com semente fixa e conta as entradas. Nas duas últimas linhas, a ordem não é sorteada: é a melhor e a pior possível.
```python rodar
import heapq, random


def entradas(valores, k):
    monte, total = [], 0
    for v in valores:
        if len(monte) < k:
            heapq.heappush(monte, v)
            total += 1
        elif v > monte[0]:
            heapq.heapreplace(monte, v)
            total += 1
    return total


def media(n, k, vezes=20):
    soma = 0
    for semente in range(vezes):
        r = random.Random(semente)
        soma += entradas((r.random() for _ in range(n)), k)
    return soma / vezes


def formula(n, k):
    return k * (1 + sum(1 / i for i in range(k + 1, n + 1)))


for n, k in ((1_000, 10), (100_000, 10), (100_000, 1_000)):
    print(n, k, "medido", media(n, k), "formula", round(formula(n, k), 1))
print("decrescente", entradas(range(100_000, 0, -1), 10))
print("crescente", entradas(range(100_000), 10))
```
:::

A última linha é o aviso. Se a tabela já está em ordem crescente e você pede os maiores, toda linha nova ganha de todas as anteriores, e o monte é mexido cem mil vezes. A hipótese da ordem sorteada faz parte do teorema. Em uma tabela que cresce por data, pedir "os mais recentes" cai justamente no caso ruim, se a leitura começar pelo começo.

## O pior dos guardados também evita leitura
O limite do monte serve para mais do que descartar linhas. Bancos analíticos guardam as linhas em blocos e anotam, para cada bloco, o menor e o maior valor de cada coluna. Se o maior valor de um bloco já perde para o pior dos guardados, nenhuma linha dele interessa. O bloco inteiro pode ser pulado, sem abrir.

::: experimento Pular blocos muda com a ordem de visita
São oito blocos inventados de quatro livros. A conta é a mesma nos dois casos; só muda por qual bloco se começa.
```python rodar
import heapq

blocos = [
    [90, 120, 95, 110],
    [180, 210, 150, 160],
    [240, 100, 130, 220],
    [310, 280, 300, 290],
    [420, 80, 85, 70],
    [200, 205, 190, 215],
    [60, 75, 65, 55],
    [330, 340, 170, 175],
]


def ler(ordem, k):
    monte, lidos = [], 0
    for b in ordem:
        if len(monte) == k and max(b) <= monte[0]:
            continue
        lidos += 1
        for v in b:
            if len(monte) < k:
                heapq.heappush(monte, v)
            elif v > monte[0]:
                heapq.heapreplace(monte, v)
    return sorted(monte, reverse=True), lidos


print("na ordem guardada", ler(blocos, 2))
melhor = sorted(blocos, key=max, reverse=True)
print("maior maximo antes", ler(melhor, 2))
```
:::

O resultado é igual, e o trabalho cai de seis blocos para dois. No segundo caso há uma pechincha a mais: quando um bloco é pulado, todos os seguintes também são, porque os máximos só diminuem.

Isso é medido em produção. Zimmerer e colegas descrevem a técnica no Snowflake. Nas varreduras em que ela se aplicou, cerca de 77% das partições foram puladas, em média, e começar pelos maiores máximos melhorou bastante a poda em relação à ordem sorteada [@zimmerer2025, p. 8 e 9]. O estudo é de pessoas da própria empresa ou que trabalharam nela, e fala daquela plataforma.

## Quando a nota junta várias colunas, ainda dá para parar cedo
"Os 10 livros com maior soma de avaliação e procura" não tem uma coluna pronta para ordenar. Suponha que existam duas listas já ordenadas, uma por avaliação e outra por procura. Fagin, Lotem e Naor analisaram um método que desce as listas ao mesmo tempo, busca a nota completa de cada item que aparece e sabe quando parar [@fagin2002, p. 1 e 2].

::: teorema O limiar permite parar sem olhar o resto
Seja a nota total uma função que nunca diminui quando uma das notas aumenta. Depois de descer até a mesma profundidade em todas as listas, chame de $\tau$ a nota total que teria um item com o último valor visto em cada uma. Se já há $k$ itens vistos com nota total pelo menos $\tau$, os $k$ melhores entre os vistos são uma resposta certa.
:::
::: demonstracao
Um item ainda não visto em lista nenhuma está abaixo do ponto atual em todas. Então cada nota dele é no máximo o último valor visto naquela lista. Como a nota total não diminui quando uma nota aumenta, a dele é no máximo $\tau$. Já existem $k$ itens com pelo menos isso, e nenhum item escondido supera algum deles.
:::

::: experimento Dez mil itens, poucas linhas lidas
As notas são sorteadas com semente fixa. No segundo caso, quem vai bem em uma lista vai mal na outra.
```python rodar
import random


def limiar(a, b, k):
    n = len(a)
    la = sorted(range(n), key=lambda i: -a[i])
    lb = sorted(range(n), key=lambda i: -b[i])
    total = {}
    for fundo in range(n):
        for i in (la[fundo], lb[fundo]):
            total[i] = a[i] + b[i]
        tau = a[la[fundo]] + b[lb[fundo]]
        melhores = sorted(total.values(), reverse=True)[:k]
        if len(melhores) == k and melhores[-1] >= tau:
            break
    somas = (x + y for x, y in zip(a, b))
    certo = sorted(somas, reverse=True)[:k]
    return fundo + 1, melhores == certo


def notas(n):
    r = random.Random(7)
    a = [r.random() for _ in range(n)]
    b = [r.random() for _ in range(n)]
    return a, b, [1 - x + r.random() / 100 for x in a]


a, b, oposto = notas(10_000)
print("notas sem relacao", limiar(a, b, 10))
print("notas opostas", limiar(a, oposto, 10))
```
:::

O primeiro número de cada linha é a profundidade alcançada, e `True` confirma que a resposta é a mesma da ordenação completa. Com notas opostas, quase nada é poupado: é preciso descer até o meio. Os autores provam que, no modelo de custo deles, nenhum algoritmo que sempre acerta e só consulta itens já encontrados nas listas ganha por mais do que um fator constante, em qualquer base de dados [@fagin2002, teorema 6.1]. Ou seja, no segundo caso a culpa é dos dados, e não do método.

## O que as pessoas pedem de verdade
O mesmo artigo sobre o Snowflake classificou os comandos `SELECT` de três dias de novembro de 2024 em toda a plataforma, pela forma do texto [@zimmerer2025, tabela 1 e figura 6]:

| Forma da consulta | Parte dos `SELECT` |
|---|---|
| `LIMIT` sem `ORDER BY` | 2,60% |
| `ORDER BY` com `LIMIT` | 5,55% |

Entre as consultas com limite maior que zero, 97% pedem no máximo 10.000 linhas.

A primeira linha da tabela surpreende depois de tudo o que esta aula disse contra `LIMIT` sem ordem. O artigo dá usos legítimos: olhar uma amostra de uma tabela desconhecida, ou uma ferramenta que acrescenta um limite por conta própria. Há até `LIMIT 0`, usado para descobrir os nomes das colunas sem buscar linha nenhuma [@zimmerer2025, p. 6]. A regra fica mais precisa: `LIMIT` sem ordem serve para **olhar**, e não para **responder**.

Vale guardar outro dado do estudo. O `WHERE` é onde mora a economia: em 36% das consultas com filtro, a poda por mínimo e máximo eliminou perto de 90% das partições ou mais [@zimmerer2025, p. 5]. A aula [aula:particao] mostra como organizar os arquivos para isso acontecer.

## Páginas pulando linhas custam cada vez mais
Um site mostra 20 livros por página com `LIMIT 20 OFFSET 40`, isto é, pule 40 e mostre 20. A documentação do PostgreSQL avisa que as linhas puladas precisam ser calculadas do mesmo jeito [@pglimit]. A página de número $i$ exige produzir $20\,i$ linhas. Ler as $P$ primeiras páginas de tamanho $k$ produz

$$ \sum_{i=1}^{P} k\,i = \frac{k\,P\,(P+1)}{2} $$

linhas. Com mil páginas de 20, são 10.010.000 linhas produzidas para mostrar 20.000. O crescimento é quadrático. Há um conserto que também corrige um defeito de resultado, e ele está na parte do que quebra.

# linhas
## `SELECT`: quando dá para trocar a ordem de duas partes
O filtro da aula usa `ano`, que não aparece no resultado. Se a projeção viesse antes, `ano` já teria sumido. Em outros casos a troca é possível, e o banco a usa para carregar menos dados.

::: teorema Filtro e projeção trocam de lugar
Se a condição $p$ só usa colunas de $A$, então $\sigma_p(\pi_A(R)) = \pi_A(\sigma_p(R))$ para toda tabela $R$, com repetições e tudo.
:::
::: demonstracao
Conte as cópias de uma linha $u$ nos dois lados. À esquerda, $[p(u)] \cdot \sum_{t.A=u} R(t)$. À direita, $\sum_{t.A=u} R(t)\cdot[p(t)]$. Em toda linha $t$ com $t.A = u$, a condição $p$ olha só para as colunas de $A$, então $[p(t)] = [p(u)]$. Esse fator sai da soma, e os dois lados ficam iguais.
:::

A prova é curta porque a definição por contagem faz o trabalho. É essa a vantagem de tratar a tabela como função: uma regra de reescrita vira uma identidade de soma e produto. Chu e colegas automatizaram esse tipo de prova e verificaram 62 de 68 regras corretas de reescrita, tiradas de artigos e de um otimizador de código aberto [@chu2018, p. 2].

Com `LIMIT` a troca falha, e isso define o que ele é. Filtrar os dois mais longos não é o mesmo que pegar os dois mais longos entre os filtrados.

```sql rodar
CREATE TABLE livros
  (titulo VARCHAR, ano INTEGER, paginas INTEGER);
INSERT INTO livros VALUES
  ('Rio acima', 2004, 310), ('Horta na janela', 2015, 120),
  ('Mapa do som', 2021, 240), ('Noite de feira', 2010, 180),
  ('Ponte velha', 1998, 420), ('Casa de barro', 2015, 90);

-- filtra e depois corta: a consulta da aula
SELECT titulo FROM livros WHERE ano >= 2010
ORDER BY paginas DESC LIMIT 2;

-- corta e depois filtra
SELECT count(*) AS sobram FROM
  (SELECT * FROM livros ORDER BY paginas DESC LIMIT 2)
WHERE ano >= 2010;
```

Os dois livros mais longos da tabela inteira são de 1998 e 2004. Nenhum passa no filtro.

## `WHERE`: a ordem das condições é do banco, não sua
Quem vem de uma linguagem de programação lê `x > 0 AND 10 / x > 1` da esquerda para a direita e conclui que a primeira condição protege a segunda. Em SQL essa garantia não existe. A documentação do PostgreSQL diz que a ordem de avaliação das partes de uma expressão não é definida e usa quase esse exemplo para avisar do perigo. Recomenda `CASE` quando a ordem é essencial, ou melhor ainda, reescrever a conta para que a divisão não exista [@pgexpr].

O banco se reserva essa liberdade porque ela vale muito. Imagine três condições sobre fotos de capas: comparar o ano, procurar uma palavra no título e reconhecer um rosto na imagem. A última pode custar mil vezes mais que a primeira. Rodá-la primeiro seria um desastre, mesmo que tenha sido escrita primeiro.

Suponha que a condição $i$ custe $c_i > 0$ por linha e deixe passar uma fração $s_i$ das linhas, e que as frações sejam independentes. Avaliar na ordem $1, 2, \dots, m$, parando na primeira que falha, custa por linha, em média:

$$ C = c_1 + s_1 c_2 + s_1 s_2 c_3 + \dots + s_1 s_2 \cdots s_{m-1}\, c_m $$

::: teorema A melhor ordem sai de uma única nota por condição
O custo $C$ é mínimo quando as condições são avaliadas em ordem crescente de

$$ \text{nota}_i = \frac{s_i - 1}{c_i} $$
:::
::: demonstracao
Tome duas condições vizinhas, $i$ e depois $j$, e chame de $F$ a fração das linhas que chega até elas. O par custa $F(c_i + s_i c_j)$. Trocando as duas, custa $F(c_j + s_j c_i)$. O que vem antes não muda. O que vem depois também não, porque recebe a mesma fração $F s_i s_j$. A ordem $i, j$ é melhor ou igual quando

$$ c_i + s_i c_j \le c_j + s_j c_i \iff c_j (s_i - 1) \le c_i (s_j - 1) \iff \frac{s_i - 1}{c_i} \le \frac{s_j - 1}{c_j} $$

em que o último passo divide por $c_i c_j > 0$. Agora parta de qualquer ordem. Enquanto houver vizinhas fora da ordem das notas, troque-as: nenhuma troca aumenta o custo, e depois de um número finito delas a lista está ordenada pela nota. Logo, a ordem pela nota custa no máximo o mesmo que a de partida, qualquer que ela fosse.
:::

O resultado vem de Smith, em 1956, no problema de ordenar tarefas em uma máquina. Hellerstein e Stonebraker o trouxeram para os filtros de consultas, com o nome de *rank*, e estenderam a ideia a consultas com junções [@hellerstein1993, p. 5]. A nota diz algo que a intuição erra: não vence a condição mais barata nem a que elimina mais, e sim a que elimina mais **por unidade de custo**.

::: exemplo Três condições e seis ordens
Com números inventados: ano custa 1 e deixa passar 0,5; título custa 20 e deixa passar 0,1; foto custa 1.000 e deixa passar 0,01. As notas são $-0{,}5$, $-0{,}045$ e $-0{,}00099$. A ordem ano, título, foto custa $1 + 0{,}5 \cdot 20 + 0{,}05 \cdot 1000 = 61$ por linha. A ordem foto, título, ano custa $1000 + 0{,}01 \cdot 20 + 0{,}001 \cdot 1 = 1000{,}201$. A pior é mais de 16 vezes a melhor, com o mesmo resultado.
:::

A hipótese frágil é a independência. Se todos os livros de 2015 têm "horta" no título, a segunda condição não elimina nada depois da primeira, e a nota mente. Estimar a combinação de condições é um problema difícil e antigo; a aula [aula:indice] mostra onde ele aparece no plano.

## `ORDER BY`: empate é uma resposta que você não deu
A ordenação compara linhas por uma chave. Duas linhas com a mesma chave são **equivalentes** para ela, e nada foi dito sobre qual vem antes. A documentação do DuckDB lembra que o seu `ORDER BY` pode não ser estável, isto é, pode trocar a ordem original das linhas empatadas [@duckorder].

::: teorema Quantas respostas um `LIMIT` admite
Ordene $n$ linhas diferentes por uma chave e fique com as $k \le n$ primeiras. Seja $c$ a chave da $k$-ésima posição, $a$ o número de linhas com chave estritamente anterior a $c$ e $m$ o número de linhas com chave igual a $c$. Então os conjuntos de linhas que a consulta pode devolver são exatamente

$$ \binom{m}{k - a} $$

e a resposta é única se, e só se, $k - a = m$.
:::
::: demonstracao
As $a$ linhas anteriores ocupam as posições de 1 a $a$ em qualquer ordenação válida, e $a < k$, porque a posição $k$ tem chave $c$. Logo, todas entram. As linhas com chave posterior a $c$ vêm depois das $m$ empatadas, e $a + m \ge k$, então nenhuma entra. Sobram $k - a$ vagas para as $m$ empatadas. Qualquer escolha é possível, porque toda permutação das empatadas é uma ordenação válida. O número de escolhas é o binomial. Como $1 \le k - a \le m$, ele vale 1 apenas quando $k - a = m$.
:::

```svg alt="Seis anos em ordem; o corte do LIMIT 4 passa entre os dois livros de 2015" legenda="Os verdes entram em qualquer execução. O corte atravessa o grupo amarelo: há uma vaga para dois livros iguais aos olhos da ordenação."
<svg viewBox="0 0 400 230" font-family="system-ui"><rect width="400" height="230" fill="#0f1419"/><rect x="22" y="70" width="52" height="62" rx="8" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="48" y="107" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">1998</text><rect x="82" y="70" width="52" height="62" rx="8" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="108" y="107" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">2004</text><rect x="142" y="70" width="52" height="62" rx="8" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="168" y="107" fill="#34d399" font-size="16" text-anchor="middle" font-weight="700">2010</text><rect x="202" y="70" width="52" height="62" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="228" y="107" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">2015</text><rect x="262" y="70" width="52" height="62" rx="8" fill="#17202c" stroke="#facc15" stroke-width="3"/><text x="288" y="107" fill="#facc15" font-size="16" text-anchor="middle" font-weight="700">2015</text><rect x="322" y="70" width="52" height="62" rx="8" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="348" y="107" fill="#6b7785" font-size="16" text-anchor="middle" font-weight="700">2021</text><path d="M258 46V156" stroke="#fb8b8b" stroke-width="3" stroke-dasharray="6 5"/><text x="258" y="36" fill="#fb8b8b" font-size="16" text-anchor="middle" font-weight="700">LIMIT 4</text><path d="M22 150H190" stroke="#34d399" stroke-width="3"/><text x="106" y="172" fill="#34d399" font-size="15" text-anchor="middle">entram sempre</text><path d="M202 164H314" stroke="#facc15" stroke-width="3"/><text x="258" y="186" fill="#facc15" font-size="15" text-anchor="middle">empate</text><text x="200" y="216" fill="#a9b7c6" font-size="15" text-anchor="middle">1 vaga para 2 livros: 2 respostas</text></svg>
```

O remédio sai do teorema. Acrescente ao fim do `ORDER BY` uma coluna, ou um grupo de colunas, que não se repita. Então $m = 1$, e a resposta é única para qualquer $k$. Foi o que a solução do desafio fez com o título, supondo que não haja títulos iguais. A documentação do PostgreSQL pede o mesmo: com `LIMIT`, use uma ordem que determine uma sequência única [@pglimit].

Há outra saída honesta, que é devolver todos os empatados. O padrão tem `FETCH FIRST 4 ROWS WITH TIES`, aceito pelo PostgreSQL [@pgselect]. O DuckDB da aula não aceita essa escrita, mas a posição de cada linha resolve. A função `rank()` é explicada em [aula:janela].

::: experimento Todas as respostas possíveis de um corte
O programa gera todas as ordenações válidas dos anos da aula, pega as quatro primeiras e conta os conjuntos diferentes. Depois compara com a fórmula.
```python rodar
from itertools import permutations
from math import comb

livros = [
    ("Rio acima", 2004),
    ("Horta na janela", 2015),
    ("Mapa do som", 2021),
    ("Noite de feira", 2010),
    ("Ponte velha", 1998),
    ("Casa de barro", 2015),
]


def respostas(k):
    vistas = set()
    for p in permutations(livros):
        anos = [ano for _, ano in p]
        if anos == sorted(anos):
            vistas.add(frozenset(titulo for titulo, _ in p[:k]))
    return len(vistas)


def formula(k):
    anos = sorted(ano for _, ano in livros)
    c = anos[k - 1]
    return comb(anos.count(c), k - sum(a < c for a in anos))


for k in range(1, 7):
    print(k, respostas(k), formula(k))
```
:::

Só o corte em quatro é ambíguo. É por isso que esse defeito demora a aparecer: ele depende do valor de $k$ e dos dados do dia.

## Uma ordem com várias colunas vira uma comparação de bytes
`ORDER BY ano DESC, titulo` pede uma comparação com regras diferentes por coluna: sentido, tipo, posição dos nulos. Avaliar essas regras a cada par de linhas é lento. Os bancos usam um truque antigo, que Kuiper e Mühleisen remontam ao System R: transformar a chave inteira em uma sequência de bytes cuja ordem é a ordem pedida [@kuiper2023, p. 7]. Depois disso, comparar duas linhas é comparar bytes da esquerda para a direita.

O truque tem três peças. O número é escrito com o byte mais importante na frente. Para inverter o sentido, todos os bits são trocados. O texto ganha um marcador de fim menor que qualquer letra, para que o mais curto venha antes.

::: experimento Uma chave de bytes no lugar de três regras
Para textos com acento, a chave guardaria os pesos da colação. Aqui usamos textos simples.
```python rodar
livros = [
    ("Rio acima", 2004),
    ("Horta na janela", 2015),
    ("Mapa do som", 2021),
    ("Noite de feira", 2010),
    ("Ponte velha", 1998),
    ("Casa de barro", 2015),
]


def chave(titulo, ano):
    numero = ano.to_bytes(4, "big")
    invertido = bytes(255 - b for b in numero)
    return invertido + titulo.encode() + b"\x00"


por_bytes = sorted(livros, key=lambda x: chave(*x))
por_regras = sorted(livros, key=lambda x: (-x[1], x[0]))
print(por_bytes == por_regras)
for titulo, ano in por_bytes[:3]:
    print(chave(titulo, ano)[:8].hex(" "), ano, titulo)
```
:::

No DuckDB, essa ideia faz parte de um ordenador que trabalha com linhas, embora o banco guarde colunas. Nos testes dos autores, ordenar linhas foi quase sempre mais eficiente, mesmo pagando a conversão de ida e volta [@kuiper2023, p. 1]. Os testes usaram inteiros gerados e um conjunto de dados sintético, e os dois autores trabalham no próprio DuckDB.

## A ordem dos textos depende de quem lê
Para números, "menor" tem um sentido só. Para textos, não. A comparação mais simples olha os números dos caracteres, e neles toda letra maiúscula sem acento vem antes de toda minúscula, e as letras acentuadas vêm depois das duas. A regra que diz como comparar textos se chama **colação**.

```sql rodar
CREATE TABLE palavras AS
  SELECT unnest(['ação', 'Zebra', 'abacate', 'Ábaco', 'azul'])
  AS p;

SELECT string_agg(p, ' ' ORDER BY p) AS por_codigo FROM palavras;
SELECT string_agg(p, ' ' ORDER BY p COLLATE NOCASE.NOACCENT)
  AS sem_acento
FROM palavras;
```

A primeira ordem não serve para uma lista de pessoas. A norma técnica do Unicode sobre colação mostra que nem existe uma ordem certa universal: em sueco, `z` vem antes de `ö`; em alemão, `ö` vem antes de `z`. Na mesma língua, dicionário e lista telefônica podem discordar [@uts10, tabela 1].

Isso traz um risco de operação. O banco guarda índices já ordenados por uma colação. Se uma atualização do sistema operacional ou de uma biblioteca muda a regra, a ordem guardada deixa de valer. Por isso o PostgreSQL registra a versão da colação e avisa quando ela muda, para que os objetos dependentes sejam reconstruídos [@pgcoll].

A mesma norma desfaz uma confusão comum. Fazer a comparação nunca empatar é uma coisa; fazer a ordenação ser estável é outra. A primeira é propriedade da comparação e a segunda, do algoritmo [@uts10, apêndice A].

## Saber se duas consultas são iguais vai do rotineiro ao impossível
Você reescreveu uma consulta para ficar mais clara. Ela ainda diz o mesmo? "Deu o mesmo resultado aqui" só prova que as duas concordam **nesta** tabela. Duas consultas são **equivalentes** quando concordam em todas as tabelas possíveis. A dificuldade de decidir isso depende do que a consulta pode usar.

::: lema Filtros com constantes têm um teste completo e finito
Considere condições montadas com `AND`, `OR` e `NOT` a partir de comparações entre uma coluna inteira e uma constante, sem nulos. Para cada coluna, ponha as constantes usadas em ordem e escolha pontos de teste: cada constante, um inteiro de cada intervalo não vazio entre constantes vizinhas, um menor que todas e um maior que todas. Duas condições são equivalentes se, e só se, concordam em todas as combinações desses pontos.
:::
::: demonstracao
Se são equivalentes, concordam em particular nos pontos de teste. Para a volta, tome uma linha qualquer. Troque o valor de cada coluna pelo ponto de teste da mesma região: a própria constante, se for igual a ela, ou o representante do intervalo. Nenhuma comparação com constante muda de resultado, porque dentro de uma região o valor está sempre do mesmo lado de cada constante. Logo, cada condição dá na linha original o mesmo que dá na linha trocada. Como as duas concordam na trocada, concordam na original.
:::

::: experimento Testar poucas linhas e concluir sobre todas
A primeira reescrita está certa. A segunda é o tropeço clássico de quem distribui o `NOT` sem trocar o `OR`.
```python rodar
from itertools import product

original = lambda ano, pag: ano > 2010 or pag > 300
certa = lambda ano, pag: not (ano <= 2010 and pag <= 300)
errada = lambda ano, pag: not (ano <= 2010 or pag <= 300)

anos, paginas = (2009, 2010, 2011), (299, 300, 301)
for nome, outra in (("certa", certa), ("errada", errada)):
    falhas = [(a, p) for a, p in product(anos, paginas) if original(a, p) != outra(a, p)]
    print(nome, len(falhas), falhas[:3])
```
:::

Nove linhas provam a primeira equivalência para todos os livros do mundo. O preço aparece quando as colunas aumentam: com uma constante em cada uma de $d$ colunas são $3^d$ combinações. E o lema para de valer se houver nulos, porque a comparação ganha uma terceira resposta. É o assunto de [aula:null].

Quando a consulta passa a juntar tabelas, a dificuldade sobe. Chame de **conjuntiva** uma consulta que só usa igualdades ligadas por `AND`, junções e projeção sem repetição. O teorema do homomorfismo, de Chandra e Merlin, diz que uma dessas consultas está contida em outra se, e só se, existe um jeito de levar as variáveis da segunda nas da primeira que preserva as tabelas citadas e o resultado. Isso dá um algoritmo. Mas decidir a equivalência de duas consultas conjuntivas é **NP-completo** no tamanho delas [@abiteboul1995, p. 115 a 120]. Ninguém conhece um método rápido para todos os casos.

Com negação e todos os recursos da lógica de primeira ordem, o problema deixa de ter solução.

::: teorema Não existe um verificador geral
Nenhum algoritmo recebe duas consultas quaisquer do cálculo relacional e decide sempre, corretamente, se são equivalentes [@abiteboul1995, p. 125, corolário 6.3.2].
:::
::: demonstracao A redução, supondo um resultado anterior
Um teorema anterior do mesmo capítulo, no espírito do resultado de Trakhtenbrot para estruturas finitas, afirma que nenhum algoritmo decide se uma consulta do cálculo devolve alguma linha em alguma tabela finita. Suponha que existisse um verificador de equivalência. Escreva a consulta $q_\emptyset$, que nunca devolve nada, por exemplo pedindo que uma coluna seja diferente dela mesma. Então $q$ não devolve linha em tabela nenhuma se, e só se, $q$ é equivalente a $q_\emptyset$. O verificador decidiria a pergunta impossível. Logo, ele não existe.
:::

A consequência prática é tripla. Nenhum otimizador encontra sempre a melhor escrita de uma consulta qualquer. Nenhum corretor automático pode garantir que a sua reescrita está certa em todos os casos. E testes com dados variados continuam sendo necessários: eles acham diferenças, embora não provem a ausência delas.

## Contar repetições reabre um problema de trinta anos
O resultado de Chandra e Merlin vale quando as repetições são descartadas. O SQL as mantém, e a diferença muda o problema.

```sql rodar
CREATE TABLE livros (titulo VARCHAR, ano INTEGER);
INSERT INTO livros VALUES
  ('Rio acima', 2004), ('Horta na janela', 2015),
  ('Mapa do som', 2021), ('Casa de barro', 2015);

SELECT 'direta' AS consulta, count(*) AS linhas,
  count(DISTINCT titulo) AS titulos
FROM livros
UNION ALL
SELECT 'com par do mesmo ano', count(*), count(DISTINCT a.titulo)
FROM livros a JOIN livros b ON a.ano = b.ano
ORDER BY consulta DESC;
```

Como conjuntos de títulos, as duas consultas dizem o mesmo em qualquer tabela sem anos nulos: todo livro faz par ao menos consigo. Como multiconjuntos, não: os dois livros de 2015 aparecem duas vezes cada um. A aula [aula:join] explica a conta.

Agora a pergunta geral. Dadas duas consultas conjuntivas, a primeira devolve sempre, no máximo, tantas cópias de cada linha quanto a segunda? Com conjuntos, sabemos decidir. Com multiconjuntos, **ninguém sabe se existe algoritmo**. Marcinkowski e Orda lembram que a questão está aberta há trinta anos e provam que versões um pouco mais gerais dela são indecidíveis [@marcinkowski2025, p. 1 e 2]. Pelo outro lado, um preprint de dezembro de 2026 mostra que o problema é NP-completo quando a consulta contida tem uma forma restrita, chamada hierárquica. Quando a restrição está na consulta que contém, ele equivale a uma pergunta sobre desigualdades da teoria da informação, cuja decidibilidade também não se conhece [@comer2026, p. 1 e 2].

Vale parar um instante nisso. A forma mais comum de consulta, com a regra de repetição mais comum, leva a uma pergunta de sim ou não que a pesquisa não sabe responder em geral.

# quebre
## A tolerância com aspas transforma um erro em resultado errado
No DuckDB, o nome entre aspas duplas que não existe gera erro, e isso protege você. Nem todo banco faz assim. O SQLite aceita como texto um nome entre aspas duplas que não corresponda a nenhuma coluna. A própria documentação chama isso de recurso infeliz, mantido porque muitos programas dependem dele. Ela descreve a consequência: um nome de coluna digitado errado vira texto, em vez de virar erro [@sqlitequirks, seção 8].

Pense em `WHERE "anno" >= 2010`, com um `n` a mais. Com a tolerância, a condição compara a palavra `anno` com um número, linha após linha, e a resposta nada tem a ver com os anos. A mensagem de erro que incomodou você era a parte boa.

## Pular linhas perde e repete quando a tabela muda
A conta da parte anterior mostrou que `OFFSET` fica caro. O defeito mais sério é outro. O pulo conta **posições**, e posições mudam quando alguém insere ou apaga uma linha entre uma página e a seguinte. Winand descreve o caso e o conserto: em vez de dizer quantas linhas pular, diga qual foi a última que você viu [@winand2014].

```svg alt="Três filas de letras: a página 1 mostra A, B e C; entra N no começo; a página 2 mostra C, D e E" legenda="O pulo conta posições, e a chegada de N empurrou todas. C, já lida, ocupa a quarta posição e volta a aparecer."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><text x="20" y="24" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Página 1: pule 0, mostre 3</text><rect x="20" y="34" width="44" height="40" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="42" y="60" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">A</text><rect x="72" y="34" width="44" height="40" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="94" y="60" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">B</text><rect x="124" y="34" width="44" height="40" rx="7" fill="#17202c" stroke="#6aaeff" stroke-width="3"/><text x="146" y="60" fill="#6aaeff" font-size="17" text-anchor="middle" font-weight="700">C</text><rect x="176" y="34" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="198" y="60" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">D</text><rect x="228" y="34" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="250" y="60" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">E</text><rect x="280" y="34" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="302" y="60" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">F</text><text x="20" y="104" fill="#f472b6" font-size="15" text-anchor="start" font-weight="700">Chega a linha N no começo</text><rect x="20" y="114" width="44" height="40" rx="7" fill="#17202c" stroke="#f472b6" stroke-width="3"/><text x="42" y="140" fill="#f472b6" font-size="17" text-anchor="middle" font-weight="700">N</text><rect x="72" y="114" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="94" y="140" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">A</text><rect x="124" y="114" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="146" y="140" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">B</text><rect x="176" y="114" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="198" y="140" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">C</text><rect x="228" y="114" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="250" y="140" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">D</text><rect x="280" y="114" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="302" y="140" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">E</text><rect x="332" y="114" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="354" y="140" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">F</text><text x="20" y="184" fill="#e6edf3" font-size="15" text-anchor="start" font-weight="700">Página 2: pule 3, mostre 3</text><rect x="20" y="194" width="44" height="40" rx="7" fill="#17202c" stroke="#f472b6" stroke-width="3"/><text x="42" y="220" fill="#f472b6" font-size="17" text-anchor="middle" font-weight="700">N</text><rect x="72" y="194" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="94" y="220" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">A</text><rect x="124" y="194" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="146" y="220" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">B</text><rect x="176" y="194" width="44" height="40" rx="7" fill="#17202c" stroke="#fb8b8b" stroke-width="3"/><text x="198" y="220" fill="#fb8b8b" font-size="17" text-anchor="middle" font-weight="700">C</text><rect x="228" y="194" width="44" height="40" rx="7" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="250" y="220" fill="#34d399" font-size="17" text-anchor="middle" font-weight="700">D</text><rect x="280" y="194" width="44" height="40" rx="7" fill="#17202c" stroke="#34d399" stroke-width="3"/><text x="302" y="220" fill="#34d399" font-size="17" text-anchor="middle" font-weight="700">E</text><rect x="332" y="194" width="44" height="40" rx="7" fill="#17202c" stroke="#6b7785" stroke-width="3"/><text x="354" y="220" fill="#6b7785" font-size="17" text-anchor="middle" font-weight="700">F</text><path d="M198 238V252" stroke="#fb8b8b" stroke-width="3"/><text x="198" y="270" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">C aparece de novo</text></svg>
```

::: experimento A mesma lista, duas formas de virar a página
Entre a página 1 e a página 2, chega um livro novo no topo da lista.
```sql rodar
CREATE TABLE avisos (id INTEGER, dia INTEGER);
INSERT INTO avisos VALUES (1, 10), (2, 11),
  (3, 11), (4, 12), (5, 13), (6, 13);

-- página 1: os três mais recentes
SELECT id, dia FROM avisos ORDER BY dia DESC, id DESC LIMIT 3;

INSERT INTO avisos VALUES (7, 14);

-- página 2 contando posições
SELECT id, dia FROM avisos ORDER BY dia DESC, id DESC
LIMIT 3 OFFSET 3;

-- página 2 a partir do último visto, que foi (dia 12, id 4)
SELECT id, dia FROM avisos WHERE (dia, id) < (12, 4)
ORDER BY dia DESC, id DESC LIMIT 3;
```
:::

A segunda página por posição repete o aviso 4. A outra continua de onde parou. `(dia, id) < (12, 4)` compara primeiro o dia e só usa o `id` para desempatar, na mesma lógica do `ORDER BY`.

::: teorema Continuar da última chave não perde nem repete
Suponha que cada linha tenha uma chave de ordenação única que nunca muda. A leitura pede sempre as $k$ primeiras linhas com chave maior que a última vista, até receber menos de $k$. Mesmo que outras linhas sejam inseridas ou apagadas no meio, toda linha que existe durante a leitura inteira aparece exatamente uma vez.
:::
::: demonstracao
Seja $v_i$ a maior chave da página $i$ e $v_0$ um valor menor que todas as chaves. A página $i$ só contém chaves maiores que $v_{i-1}$ e no máximo iguais a $v_i$. Essas faixas não se sobrepõem, então nenhuma linha aparece duas vezes.

Tome uma linha presente o tempo todo, com chave $x$. Se $x$ não passa da chave final, existe um único $i$ com $v_{i-1} < x \le v_i$. Quando a página $i$ foi calculada, a linha estava na tabela e satisfazia a condição. A página traz as menores chaves depois de $v_{i-1}$, e chegou até $v_i \ge x$. Logo, incluiu $x$. Se $x$ passa de todas as chaves vistas até a penúltima página, a última página, que veio com menos de $k$ linhas, contém todas as que restavam, inclusive ela.
:::

As hipóteses são o contrato. Se a chave pode mudar, por exemplo ordenar por "número de curtidas", uma linha pode atravessar a fronteira e ser perdida ou repetida. Aí o caminho é ler tudo de uma mesma versão da tabela, assunto de [aula:mvcc]. E a técnica tem um custo de uso: não dá para saltar direto para a página 57.

## As primeiras linhas não são uma amostra
`LIMIT 1000` é um jeito rápido de olhar uma tabela, e um jeito ruim de estimar qualquer coisa. As linhas que chegam primeiro são as que estavam mais à mão, muitas vezes as mais antigas.

::: experimento Média das primeiras contra média de um sorteio
A tabela tem 100 mil medidas inventadas que crescem com o tempo. O terceiro valor sorteia 1% das linhas com semente fixa e só diz se ficou perto da média certa.
```sql rodar
CREATE TABLE medidas AS
  SELECT i, i / 1000 AS valor FROM range(100000) t(i);

SELECT round(avg(valor), 1) AS todas FROM medidas;
SELECT round(avg(valor), 1) AS primeiras FROM
  (SELECT valor FROM medidas ORDER BY i LIMIT 1000);
SELECT avg(valor) BETWEEN 45 AND 55 AS sorteio_perto FROM
  (SELECT valor FROM medidas
   TABLESAMPLE bernoulli(1%) REPEATABLE (42));
```
:::

O padrão tem um pedido próprio para isso, `TABLESAMPLE`. Atenção a um detalhe que a documentação do PostgreSQL destaca: o sorteio acontece **antes** do `WHERE` [@pgselect]. Sortear 1% e depois filtrar um bairro raro pode devolver zero linhas.

## `SELECT *` amarra a consulta ao dia de hoje
O asterisco pede "as colunas que existirem quando rodar". Em uma exploração isso é o que você quer. Dentro de um programa, uma coluna nova muda o resultado sem que ninguém tenha mexido na consulta, e uma coluna larga pode multiplicar os bytes lidos, porque bancos analíticos guardam cada coluna separada, como mostra [aula:colunar].

O hábito é comum. A ferramenta SQLCheck, que procura maus padrões em SQL, apontou 12.313 usos do asterisco em repositórios públicos do GitHub [@dintyala2020, tabela 3]. É uma contagem de alertas, e não de defeitos: a ferramenta não sabe se aquele uso era uma exploração inofensiva.

## O empate atrapalha até quem mede inteligência artificial
Sistemas que traduzem perguntas para SQL são avaliados comparando o resultado da consulta gerada com o de uma consulta de referência. Pourreza e Rafiei examinaram as referências e acharam o defeito desta aula: 16% das consultas de desenvolvimento de dois conjuntos muito usados, Spider e BIRD, usam `LIMIT 1` de um jeito que pode esconder um empate [@pourreza2023, tabela 1]. Uma resposta que devolve os dois empatados é marcada como errada.

Eles reescreveram as referências para devolver todos os empatados e corrigiram agrupamentos ambíguos, o que mexeu em 16% a 20% das consultas. Comparadas com as originais, as próprias referências corrigidas não chegaram a 100% de acerto: ficaram em 92,3% no Spider e 96,87% no BIRD [@pourreza2023, tabela 2]. Isso é um teto artificial: um sistema perfeito perderia pontos.

O problema maior apareceu depois. Uma auditoria de 2026 encontrou erros de anotação em 52,8% dos exemplos de uma parte do BIRD e em 62,8% dos exemplos de uma parte do Spider 2.0. Ao corrigir 100 exemplos sorteados e avaliar de novo 16 sistemas, a classificação deles mudou em até nove posições [@jin2026, p. 1 e 2]. O trabalho ainda é um preprint, e a mesma equipe definiu o que conta como erro. O recado vale mesmo com esse desconto: dizer se uma consulta responde à pergunta é difícil até para especialistas.

::: limite Do laboratório para o seu banco
No Spider 2.0, com esquemas grandes e consultas longas de empresas, o melhor sistema testado na publicação resolveu 21,3% das tarefas, contra 91,2% no Spider original [@lei2024, p. 1]. Na dissertação de Nascimento, na PUC-Rio, trocar o esquema original por visões com nomes claros melhorou bastante a precisão em um banco real, medida em 100 perguntas [@nascimento2024, p. 67 a 71]. Esses números envelhecem depressa, porque os modelos mudam. O que envelhece devagar é a causa: nomes obscuros e perguntas ambíguas atrapalham pessoas e máquinas do mesmo jeito.
:::

## Quando `ORDER BY` com `LIMIT` é a pergunta errada
Ordenar exige que toda preferência caiba em uma fila. "Quero um livro curto e recente" não cabe: um livro de 90 páginas de 2015 e um de 240 de 2021 não têm vencedor. Somar pesos inventados cria uma fila, mas esconde a escolha.

Há uma linha de pesquisa que põe preferências dentro da consulta. Pereira, na Universidade Federal de Uberlândia, implementou no núcleo do PostgreSQL uma extensão em que se escrevem preferências condicionais, do tipo "se for romance, prefiro o curto", e a consulta devolve as linhas que nenhuma outra supera [@pereira2011, p. 15 e 17 do PDF]. A ideia não entrou no uso comum do SQL. Ela serve como lembrete: antes do `LIMIT 1`, pergunte se existe mesmo um primeiro lugar.

## A lista do diretor e a lista da consulta
Trocar uma coluna no `ORDER BY` muda quem fica em primeiro. Às vezes, muda também uma promessa que alguém já fez. A companhia de água, as pessoas e os números desta cena são fictícios.

Renato dirige a operação. Em uma assembleia de moradores, disse que as três ruas em pior estado ganhariam cano novo, e que as três ficavam na Vila Nova. Na segunda-feira, pediu a Jussara, que cuida dos dados: "me tira a lista para eu anexar". Ela escreveu duas consultas, porque "pior estado" cabia em duas colunas.

```sql rodar
CREATE TABLE ruas (rua VARCHAR, bairro VARCHAR,
  queixas INTEGER, perda_m3 INTEGER);
INSERT INTO ruas VALUES
  ('Acácias', 'Vila Nova', 41, 120), ('Ipês', 'Vila Nova', 38, 95),
  ('Jasmins', 'Vila Nova', 35, 110), ('Cais', 'Porto Velho', 6, 640),
  ('Olaria', 'Porto Velho', 4, 580), ('Trilhos', 'Engenho', 9, 510),
  ('Mirante', 'Engenho', 12, 130);

SELECT rua, bairro, queixas FROM ruas
ORDER BY queixas DESC, rua LIMIT 3;

SELECT rua, bairro, perda_m3 FROM ruas
ORDER BY perda_m3 DESC, rua LIMIT 3;
```

As duas listas não têm uma rua em comum. A primeira confirma Renato. A segunda diz que as ruas dele perdem 325 metros cúbicos por semana, e que outras três perdem 1.730.

A leitura mais pobre desta cena é "o chefe errou, e o dado provou". Renato ouviu gente que abre a torneira e não tem água, e 41 queixas são pessoas reais. Ele também sabe algo que a tabela não diz: a Vila Nova já aceitou fechar as ruas para a obra, e os outros bairros ainda não foram consultados. Já Jussara sabe que queixa mede duas coisas, o cano e o hábito de reclamar. A Vila Nova tem associação e aplicativo. No Porto Velho, o telefone do posto está quebrado desde maio. Quatro queixas ali podem querer dizer "está tudo bem" ou "ninguém atende".

### Três modos de entregar a resposta
| Caminho | A favor | O preço |
|---|---|---|
| Mandar só a lista pedida | é o que foi pedido, e chega na hora | Jussara sabe de algo que muda a decisão e não contou |
| Mostrar as duas na reunião de quinta | todos veem ao mesmo tempo | Renato descobre em público que prometeu sobre metade da história, e vai defender a promessa |
| Levar as duas a ele antes, com uma proposta | ele pode mudar de ideia sem plateia | se ele mandar guardar a segunda lista, Jussara terá um problema maior |

Ela escolheu a terceira e pediu dez minutos. Começou pelo que ele tinha certo: "Pela contagem de queixas, as três são da Vila Nova, como o senhor disse. Pela água perdida, são outras três, e perdem cinco vezes mais. Preciso saber qual das duas perguntas o anexo responde. Se ajudar, dá para fazer as Acácias agora, porque a promessa foi pública, e trocar as outras duas por Cais e Olaria".

Renato não agradeceu. Perguntou por que ela não tinha dito antes da assembleia. A pergunta era justa, e a resposta também: ninguém tinha pedido a lista. No fim, ele aceitou a troca e voltou à Vila Nova para explicar. A obra do Cais começaria um mês mais tarde, à espera dos moradores de lá, e duas ruas da Vila Nova esperariam seis. Jussara foi junto e ouviu a reclamação das Jasmins, que tinha 35 queixas e razão. A melhor saída tirou obra de quem contava com ela.

E se ele tivesse dito "manda só a primeira"? O anexo levaria, então, o título verdadeiro: "três ruas com mais queixas". Escrever o critério no nome da lista não acusa ninguém, e impede que ela responda a outra pergunta.

### O que a pesquisa ajuda a enxergar
Samir Passi e Steven Jackson acompanharam por seis meses a equipe de dados de uma empresa. Em uma apresentação, a diretoria de dados perguntou se os resultados batiam com a intuição do pessoal do negócio. Batiam, e isso pesou mais do que a medida de acerto, citada uma vez em uma hora de reunião [@passi2018, p. 11]. Para os autores, a intuição serve de teste de realidade e também pode esconder o que não se esperava achar [@passi2018, p. 13]. Vale nos dois sentidos aqui: a de Renato pegou a política da obra; a de Jussara, o telefone quebrado.

E por que alguém que manda recebe mal uma informação útil? Nathanael Fast, Ethan Burris e Caroline Bartel compararam gestores. Os que se sentiam menos capazes de cumprir o que o cargo pede solicitavam menos opinião. Em um experimento, provocar essa sensação fez as pessoas avaliarem pior quem falava [@fast2014]. Lemos o resumo. O estudo compara grupos, e não autoriza ninguém a diagnosticar o próprio chefe. O que ele sugere é um cuidado de forma: uma lista que chega como "o senhor errou" ameaça, e a mesma lista com uma saída pronta dá o que fazer. O fato continua inteiro nas duas.

::: exercicio A segunda lista
Uma diretora de escola pediu "as cinco turmas com mais faltas", para chamar as famílias. Você viu que, em **proporção** de alunos, são outras cinco, e que duas da lista dela estão lá por serem turmas grandes. Escreva o que dizer antes da reunião, em até cinco frases.
:::
::: solucao
Uma versão: "Diretora, aqui estão as cinco turmas com mais faltas no total. Duas delas são as maiores da escola, e em proporção faltam menos que a média. Se a ideia é chamar as famílias, sugiro a lista por proporção, que vai junto, com o número de alunos ao lado. O 7º B está nas duas, e eu começaria por ele. O que a senhora viu nas outras que a tabela não mostra?"

**Correção, de 0 a 5.** Entrega o que foi pedido (1). Diz a diferença com um fato, sem adjetivo (1). Liga cada lista ao uso que terá (1). Oferece um próximo passo que ela pode aceitar já (1). Pergunta o que ela sabe e a tabela não sabe (1). Trocar a lista por conta própria e avisar no rodapé perde dois pontos: a escolha era dela.
:::

**Um degrau acima.** Uma principal deixa de discutir a lista e discute a regra: critério escrito antes de cada rodada de obras, com queixa e perda lado a lado, e o número de canais de atendimento de cada bairro. Uma diretora repara que Renato prometeu primeiro e pediu o dado depois. Se a ordem for sempre essa, a consulta só pode confirmar ou incomodar, e quem trabalha com dados aprende depressa qual das duas é bem recebida.

# agora
## Exercícios do básico ao de qualificação
Os três primeiros se resolvem com papel. Tente antes de abrir a solução.

::: exercicio Ler na ordem do sentido
Na tabela da aula, diga quantas linhas e quantas colunas saem de `SELECT ano, paginas FROM livros WHERE titulo > 'N' ORDER BY paginas LIMIT 10`. Os títulos são Rio acima, Horta na janela, Mapa do som, Noite de feira, Ponte velha e Casa de barro.
:::
::: solucao
Primeiro o filtro. Em ordem alfabética, passam os títulos depois de `N`: Noite de feira, Ponte velha e Rio acima. `Noite` passa porque `'Noite'` é maior que `'N'`: quando um texto é começo do outro, o mais curto vem antes. São 3 linhas. O `LIMIT 10` não aumenta nada. Saem 3 linhas e 2 colunas, das 180 às 420 páginas.
:::

::: exercicio Contar respostas possíveis
Uma tabela de inscrições tem as notas 9, 8, 8, 8, 7, 7, 5. Quantos conjuntos diferentes de linhas `ORDER BY nota DESC LIMIT k` pode devolver para $k = 1, 2, 3, 4, 5$? Para quais $k$ a resposta é única?
:::
::: solucao
Use $\binom{m}{k-a}$. Para $k=1$: a chave é 9, $a=0$, $m=1$, dá 1. Para $k=2$: a chave é 8, $a=1$, $m=3$, dá $\binom{3}{1}=3$. Para $k=3$: $\binom{3}{2}=3$. Para $k=4$: $\binom{3}{3}=1$. Para $k=5$: a chave é 7, $a=4$, $m=2$, dá $\binom{2}{1}=2$. É única para $k=1$ e $k=4$, os cortes que caem entre grupos de notas.
:::

::: exercicio Ordenar condições pelo rendimento
A condição A custa 2 e deixa passar 0,9. A condição B custa 10 e deixa passar 0,2. A condição C custa 4 e deixa passar 0,5. São independentes. Qual é a melhor ordem, quanto ela custa por linha, e quanto se perde rodando a mais barata primeiro e as outras na melhor ordem?
:::
::: solucao
As notas são $A = -0{,}1/2 = -0{,}05$, $B = -0{,}8/10 = -0{,}08$ e $C = -0{,}5/4 = -0{,}125$. Da menor para a maior: C, B, A.

Custo de C, B, A: $4 + 0{,}5 \cdot 10 + 0{,}5 \cdot 0{,}2 \cdot 2 = 4 + 5 + 0{,}2 = 9{,}2$.

Custo de A, C, B: $2 + 0{,}9 \cdot 4 + 0{,}9 \cdot 0{,}5 \cdot 10 = 2 + 3{,}6 + 4{,}5 = 10{,}1$. A mais barata, A, quase não elimina linhas, e colocá-la na frente custa quase 10% a mais.
:::

::: exercicio Virar a página com sentidos misturados
Uma lista usa `ORDER BY ano DESC, titulo ASC`. A última linha vista foi `(2015, 'Casa de barro')`. Escreva a condição da próxima página. Por que `(ano, titulo) < (2015, 'Casa de barro')` está errada?
:::
::: solucao
A comparação de pares usa o mesmo sentido para as duas colunas, e aqui o ano desce enquanto o título sobe. Escreva por extenso: ou o ano é menor, ou é igual e o título vem depois.
```sql rodar
CREATE TABLE livros (titulo VARCHAR, ano INTEGER);
INSERT INTO livros VALUES
  ('Rio acima', 2004), ('Horta na janela', 2015),
  ('Mapa do som', 2021), ('Noite de feira', 2010),
  ('Ponte velha', 1998), ('Casa de barro', 2015);

SELECT titulo, ano FROM livros
WHERE ano < 2015 OR (ano = 2015 AND titulo > 'Casa de barro')
ORDER BY ano DESC, titulo LIMIT 2;
```
A versão com pares pediria títulos **menores** que Casa de barro em 2015 e perderia Horta na janela. O par (ano, título) precisa ser único. Se houver dois livros iguais nos dois, acrescente um identificador.
:::

::: exercicio Quantos blocos abrir
Você quer os 3 maiores valores. Há cinco blocos de 100 linhas, com (mínimo, máximo): (10, 50), (40, 90), (85, 99), (5, 30), (60, 88). Todos os valores são diferentes. Começando pelo maior máximo, quais blocos com certeza não serão abertos, sem conhecer mais nada?
:::
::: solucao
Abra primeiro (85, 99). Ele tem 100 linhas, todas com pelo menos 85, então o pior dos três guardados é maior que 85. Os blocos com máximo até 85 estão descartados: (10, 50) e (5, 30). Sobre (60, 88) e (40, 90) não dá para afirmar: depende de o terceiro maior do primeiro bloco passar ou não de 88 e de 90. Na prática quase sempre passa, mas "quase sempre" não é garantia. Zimmerer e colegas usam esse mesmo raciocínio, com o mínimo de blocos que atendem inteiros ao filtro, para começar já com um limite antes de abrir o primeiro [@zimmerer2025, p. 9].
:::

::: exercicio Nível de qualificação: dividir o top-k entre máquinas
As linhas estão repartidas em $m$ máquinas, com chaves todas diferentes. Escreva $\text{top}_k(X)$ para as $k$ melhores linhas de $X$, ou todas, se houver menos de $k$. (a) Prove que $\text{top}_k(X \cup Y) = \text{top}_k(\text{top}_k(X) \cup \text{top}_k(Y))$ para $X$ e $Y$ sem linhas em comum. (b) Quantas linhas viajam até a máquina que junta tudo? (c) Prove que nenhuma máquina pode mandar com segurança menos de $k$ linhas, sem saber nada das outras. (d) A identidade vale se antes do corte houver um `WHERE`?
:::
::: solucao
**(a)** Seja $r$ uma linha de $\text{top}_k(X \cup Y)$, e suponha que ela venha de $X$. Menos de $k$ linhas de $X \cup Y$ a superam, então menos de $k$ linhas de $X$ a superam, e $r$ está em $\text{top}_k(X)$. O mesmo vale para $Y$. Logo, toda linha do lado esquerdo está em $Z = \text{top}_k(X) \cup \text{top}_k(Y)$. Como $Z$ é parte de $X \cup Y$, as linhas que superam $r$ em $Z$ são no máximo as que a superam no todo, menos de $k$, e $r$ está em $\text{top}_k(Z)$. Isso prova que a esquerda está contida na direita. Os dois lados têm o mesmo tamanho: se $|X \cup Y| \ge k$, então $|Z| \ge k$ e ambos têm $k$ linhas; se não, nada foi cortado e ambos são o conjunto inteiro. Contido e do mesmo tamanho, é igual.

**(b)** Repetindo a identidade, cada máquina manda no máximo $k$ linhas: $m\,k$ no total, seja qual for o tamanho da tabela.

**(c)** Suponha que uma máquina com pelo menos $k$ linhas mande só $k-1$. Uma das suas $k$ melhores ficou para trás. Se todas as linhas das outras máquinas forem piores que as dela, essa linha faz parte da resposta e se perdeu. A máquina não tem como excluir esse caso.

**(d)** Vale se cada máquina filtrar **antes** do seu corte, porque aí $X$ e $Y$ são as partes já filtradas. Não vale se o filtro vier depois: é a troca que a parte das linhas mostrou ser falsa.
:::

## Um roteiro de pesquisa que cabe em três semanas
**Pergunta.** Em um projeto de código aberto que use SQL, quantas consultas com `LIMIT` têm resposta única?

1. Escolha de 3 a 5 projetos com esquema publicado e extraia as consultas com `LIMIT`.
2. Classifique cada uma: sem `ORDER BY`; com ordem que não contém uma chave única declarada; com ordem que contém.
3. Para o segundo grupo, use o teorema: com dados de exemplo do próprio projeto, meça em quantos valores de $k$ o corte atravessa um empate.
4. Separe por finalidade: amostra, paginação, "o maior". Duas pessoas classificam sem ver a resposta uma da outra, e você relata a concordância.

**Ameaças à validade.** Projetos abertos não representam sistemas de empresas. Uma unicidade que existe no negócio e não foi declarada no esquema fará a consulta parecer ambígua. Dados de exemplo têm menos empates que os reais, ou mais. Declare isso junto do número.

# lembrar
## O que está provado, o que foi medido e o que é escolha
| Afirmação | Tipo | Onde deixa de valer |
|---|---|---|
| Filtro e projeção trocam quando o filtro usa só colunas projetadas | provado nesta aula | com `LIMIT` no meio |
| Uma chave única no fim do `ORDER BY` fixa a resposta | provado nesta aula | se a "chave única" não for mesmo única |
| A melhor ordem das condições é a da nota $(s-1)/c$ | provado | condições que dependem umas das outras |
| O monte recebe perto de $k \ln(n/k)$ entradas novas | provado | tabela já ordenada no sentido ruim |
| Não há verificador geral de equivalência | provado | filtros com constantes, que têm teste finito |
| Pular partições no top-k poupa cerca de 77% | medido em uma plataforma, em 2024 | dados sem agrupamento útil, outros sistemas |
| 72% das consultas erradas falham no `WHERE` | medido em poucas dezenas de estudantes | profissionais, outros exercícios |
| Evite `SELECT *` dentro de programas | recomendação | exploração |

## O banco pode prometer mais do que o padrão, e isso é uma decisão sua
A regra desta aula é não contar com a ordem sem `ORDER BY`. Ela é a posição do PostgreSQL, que avisa que a ordem real depende do plano e do disco [@pgorder]. O DuckDB, em que os exemplos rodam, promete mais. A documentação lista as partes que preservam a ordem original, entre elas `WHERE` e `LIMIT` sobre uma única tabela. Diz também que junções e agrupamentos não preservam, e que uma configuração desliga a garantia [@duckorder].

::: debate Usar ou não uma promessa do produto?
Quem escreve para um banco só pode usar a promessa, com ganho de tempo e memória. Quem precisa trocar de banco, ou não controla a configuração, deve escrever o `ORDER BY`. O argumento de Codd contra a dependência da ordem era justamente esse: programas que se aproveitam dela falham quando ela precisa mudar [@codd1970, p. 378]. A leitura desta aula é que o `ORDER BY` é barato quando os dados já estão em ordem, e que o esquecimento sai caro quando deixam de estar. Se decidir usar a promessa, escreva ao lado da consulta que depende dela.
:::

## Problemas em aberto e como atacá-los
::: aberto Quando duas respostas diferentes estão certas
A avaliação de sistemas que geram SQL supõe uma resposta de referência. Empates e perguntas ambíguas quebram a suposição, e a auditoria de 2026 mostra que o efeito muda classificações [@pourreza2023; @jin2026].

**Pergunta:** dá para avaliar contra o conjunto de respostas aceitáveis, e não contra uma? **Método:** para as consultas com `LIMIT`, gerar todas as respostas que o teorema admite e aceitar qualquer uma. **Dado:** a parte do BIRD já corrigida. **Ameaça:** isso resolve o empate, que é ambiguidade da consulta, e não a ambiguidade da pergunta. **O que mudaria a conclusão:** se poucos sistemas ganhassem pontos com a troca, o empate seria um problema pequeno na prática.
:::

::: aberto Conter com repetição
Existe um algoritmo que decide se uma consulta conjuntiva está contida em outra quando as repetições contam? A pergunta está aberta há três décadas [@marcinkowski2025; @comer2026].

**Como se investiga:** por dois lados. De um, alargar as classes em que há algoritmo, como a hierárquica. Do outro, enfraquecer aos poucos as generalizações já provadas indecidíveis. **Dado:** não há; o trabalho é de prova. **O que uma pessoa pode fazer em um mês:** programar a busca por contraexemplos em tabelas pequenas e ver em quais pares de consultas ela demora a achar. **Limite:** não achar contraexemplo não prova nada.
:::

::: aberto Cortar cedo quando nenhum bloco serve inteiro
Zimmerer e colegas conseguem parar cedo em um `LIMIT` com filtro quando existe um bloco em que todas as linhas passam. Quando não existe, dizem que ainda há bastante oportunidade de melhora [@zimmerer2025, p. 7].

**Pergunta:** com histogramas pequenos por bloco, quantos blocos a menos se abrem? **Método:** simular em dados públicos com três níveis de agrupamento. **Ameaça:** estimativas supõem independência entre colunas. **O que mudaria a conclusão:** se o custo de manter os histogramas nas gravações superasse a leitura poupada.
:::

::: aberto A ordem das partes atrapalha mesmo quem aprende?
As propostas de sintaxe nova se apoiam em análise da linguagem e em contagem de erros [@shute2024; @neumann2024]. Não encontramos, nesta busca, um experimento controlado que compare as duas escritas com as mesmas pessoas e as mesmas perguntas.

**Método:** sortear estudantes iniciantes em dois grupos, com o mesmo conteúdo e só a sintaxe diferente. **Medida:** acerto do resultado, e não só ausência de erro de escrita, mais o acerto depois de um mês. **Ameaça:** quem já viu SQL carrega o hábito, e a novidade pode animar o grupo. **O que mudaria a conclusão:** se os erros de `WHERE` continuassem iguais, a sintaxe explicaria pouco do problema.
:::

## Para onde levar isto
A próxima aula, [aula:null], acrescenta a terceira resposta de uma comparação e quebra o lema do teste finito. Em [aula:groupby], a pergunta "o que é uma linha do resultado?" passa a valer para grupos. [aula:join] usa a mesma contagem de cópias para prever o tamanho de uma junção. Quando a consulta estiver certa e lenta, vá para [aula:indice].
