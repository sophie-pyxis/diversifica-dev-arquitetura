# ideia
## Um índice é uma cópia ordenada que troca escrita por leitura
A aula mostrou o plano mudando de `SCAN` para `SEARCH`. Falta dizer o que o índice é, quanto ele poupa e quando o banco tem razão em ignorá-lo.

::: definicao Índice secundário
Dada uma tabela e uma lista de colunas $c_1, \dots, c_m$, um índice ordenado é uma estrutura auxiliar com uma entrada por linha. Cada entrada tem os valores dessas colunas e o endereço da linha. As entradas ficam na ordem dos valores: primeiro por $c_1$, depois por $c_2$, e assim por diante. O banco a mantém de acordo com a tabela a cada gravação.
:::

Três partes da definição merecem atenção.

**É redundante.** Tudo o que está no índice também está na tabela. Apagar um índice comum não perde dado, só tempo. A exceção é o índice que garante uma regra, como o de valores únicos: sem ele, a regra some.

**É ordenado, e a ordem é o serviço.** Encontrar um valor, percorrer uma faixa e devolver linhas já em ordem são o mesmo benefício visto de três lados.

**É mantido.** Cada inserção, exclusão ou mudança nas colunas indexadas altera a tabela *e* o índice. Quem lê ganha e quem grava paga.

### Caminho de acesso: a palavra que organiza o assunto
O artigo de Selinger e colegas, de 1979, chama de **caminho de acesso** cada modo de chegar às linhas de uma tabela: a varredura de todas as páginas ou a leitura por um dos índices. O otimizador do System R prevê o custo de cada caminho e fica com o menor. A fórmula cabe em uma linha [@selinger1979, p. 25]:

$$ \text{custo} = \text{páginas lidas} + W \cdot \text{linhas entregues} $$

A primeira parcela mede o disco. A segunda aproxima o processador. $W$ ajusta o peso entre os dois. Os otimizadores atuais têm fórmulas maiores, com a mesma forma. Guarde a unidade: **páginas**, e não linhas. Quase todas as surpresas desta aula vêm daí.

A **página** é o bloco que o banco lê e grava de uma vez, em geral de alguns milhares de bytes, com dezenas ou centenas de linhas. Pedir uma linha custa uma página.

## A árvore B nasceu para um disco lento e ficou
Bayer e McCreight propuseram a árvore B quando trabalhavam nos laboratórios da Boeing, e o artigo saiu em 1972 [@comer1979, p. 123; @bayer1972]. Sete anos depois, Comer já a descrevia como o padrão de fato para organizar arquivos [@comer1979, p. 121]. Ninguém sabe ao certo o que significa o "B": os autores nunca explicaram, e Comer lista palpites como balanceada, larga e Boeing [@comer1979, p. 123].

A ideia é uma árvore de busca com muitos filhos por nó, em que cada nó ocupa uma página. Ler um nó custa uma ida ao disco e descarta quase todo o resto de uma vez. Em uma árvore de ordem $d$, todo nó, menos a raiz, tem de $d$ a $2d$ chaves, e por isso está ao menos meio cheio; e todas as folhas ficam na mesma profundidade [@comer1979, p. 124].

A variante que os bancos usam é a **árvore B+**: todas as chaves ficam nas folhas, e os andares de cima são um mapa para chegar a elas. As folhas são ligadas em sequência, o que torna barato ler uma faixa [@comer1979, p. 129]. Quando alguém diz "índice" sem mais nada, quase sempre fala dela. A pesquisa de Graefe, de 2011, reúne as muitas técnicas acrescentadas em quarenta anos, de transações a operações de manutenção [@graefe2011].

## Autores diferentes, definições diferentes
O que é um índice, afinal? A resposta mudou, e cada versão ilumina um lado.

| Quem | O índice é | O que essa visão permite |
|---|---|---|
| Selinger e colegas, 1979 | um caminho de acesso com custo previsto | comparar com a varredura e escolher |
| Athanassoulis e colegas, 2016 | uma troca entre ler, gravar e ocupar espaço | entender por que não existe o melhor |
| Kraska e colegas, 2018 | um modelo que prevê a posição de uma chave | trocar a árvore por uma função aprendida |
| Dittrich, Nix e Schön, 2020 | uma combinação de peças, e não uma coisa única | gerar estruturas de modo automático |

A terceira visão parte de uma observação simples de enunciar: em uma lista ordenada, prever a posição de uma chave é o mesmo que conhecer a fração das chaves menores que ela, isto é, a distribuição acumulada dos dados [@kraska2018, p. 5 da versão aberta]. A quarta provoca: os autores sustentam que "inventar um índice" é um conceito enganoso, porque quase todos são montagens das mesmas peças [@dittrich2020, p. 1 da versão aberta]. Voltaremos às duas no fim.

## Vizinhos com que o índice é confundido
| Vizinho | Em que difere | Erro de quem confunde |
|---|---|---|
| Chave primária | é uma regra; muitos bancos criam um índice para garanti-la | achar que chave estrangeira também ganha índice sozinha |
| Partição | divide a própria tabela em pedaços; não cria cópia ordenada | particionar por uma coluna com milhões de valores |
| Cache | guarda respostas já calculadas; o índice guarda caminhos | esperar que o índice acelere a segunda execução e não a primeira |
| Formato colunar | muda como a tabela é gravada, para ler poucas colunas de muitas linhas | indexar todas as colunas de um relatório que soma a tabela inteira |

A segunda e a quarta linhas são assunto das aulas [aula:particao] e [aula:colunar]. Aqui importa a fronteira: índice serve a quem quer **poucas linhas**.

# imagine
## O livro acerta a busca e esconde a conta das páginas
O índice do livro acerta três coisas: é uma cópia, é ordenado e só ajuda quem procura pelo que ele ordena. Ele também acerta o custo de manutenção, embora de leve.

Ele engana em quatro pontos.

**No livro, cada receita é uma página.** No banco, uma página guarda cem linhas. Se as cinquenta receitas de "sobremesa" estão espalhadas, seguir o índice obriga a abrir quase cinquenta páginas. Se o livro já é dividido por capítulos, as cinquenta estão juntas em uma dúzia. O índice é o mesmo; o preço, não.

**No livro, folhear é tão lento quanto pular.** Em um computador, ler páginas seguidas costuma ser bem mais barato por página do que pular entre elas. Por isso "ler tudo" pode ganhar mesmo lendo mais.

**O índice do livro tem um andar.** Com um bilhão de receitas, o próprio índice teria milhões de páginas, e você precisaria de um índice do índice. É o que a árvore faz.

**O livro não muda.** Uma receita nova no banco pode cair no meio de uma folha cheia do índice, que então precisa ser dividida. O trabalho de quem grava é invisível na metáfora.

# preveja
## Pessoas experientes também erram na escolha
Prever se um índice vai ajudar é difícil até para quem vive disso, e há medidas.

A equipe do Azure SQL comparou índices que já existiam nos bancos dos clientes, supostos obra humana, com os sugeridos por duas ferramentas automáticas. O teste retirava cinco dos vinte índices mais úteis de cada banco e deixava cada concorrente propor até cinco. Na média entre os bancos, a economia de processador foi de cerca de 82% com a ferramenta mais completa, 72% com a mais simples e 35% com os índices dos usuários [@das2019, p. 9-10].

Leia o número com cuidado. A escolha "humana" foi inferida, e não observada: os autores supõem que os índices mais usados foram postos ali para melhorar o desempenho. Os cinco retirados foram sorteados entre os vinte, e não escolhidos por alguém com direito a só cinco. E quem mede é quem oferece a ferramenta.

As máquinas também erram. No mesmo serviço, cerca de 11% das mudanças automáticas eram desfeitas porque a medição posterior mostrava piora. Uma parte vinha de gravações que ficaram mais caras. Outra vinha de leituras em que o otimizador estimou um plano como melhor, e ele era pior na prática [@das2019, p. 10]. Se um serviço que ajusta milhões de bancos erra uma em cada nove vezes, nenhuma pessoa deveria criar índice em produção sem medir depois.

## Quatro intuições que falham
**"O filtro devolve só 1% das linhas, então o índice ajuda."** Depende de quantas páginas esse 1% toca. A próxima parte mostra um caso em que 1% das linhas obriga a ler 63% das páginas.

**"O índice existe, então será usado."** O banco pode ignorá-lo porque a condição não combina com a ordem, porque o filtro é pouco seletivo, porque a tabela é pequena ou porque as estatísticas estão velhas.

**"Dois índices simples valem um composto."** Um índice em `cozinha` e outro em `minutos` podem ser combinados, com trabalho extra. Um índice em `(cozinha, minutos)` vai direto ao trecho. Não são equivalentes.

**"O índice composto serve a qualquer uma das colunas."** Serve bem a quem começa pela esquerda. A parte "Linha a linha" prova por quê.

## Antes de rodar, leia a condição como o banco lê
O System R já separava os predicados que podem ser avaliados junto da leitura, na forma "coluna, comparação, valor", dos que não podem. Os autores os chamavam de argumentos de busca [@selinger1979, p. 25]. O termo em inglês, *sargable*, sobrevive no jargão. A pergunta útil é: **a coluna está sozinha de um lado da comparação, e o índice começa por ela?**

::: experimento Nove condições, nove planos
A tabela tem um índice em `(cozinha, minutos, prato)` e outro em `(prato)`. Antes de rodar, marque quais das nove consultas vão percorrer a tabela inteira.
```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE r (id INTEGER, prato TEXT, cozinha TEXT, minutos INTEGER)")
banco.execute("CREATE INDEX i ON r (cozinha, minutos, prato)")
banco.execute("CREATE INDEX p ON r (prato)")


def plano(resto):
    linhas = banco.execute("EXPLAIN QUERY PLAN SELECT " + resto)
    return " + ".join(linha[3] for linha in linhas)


for resto in (
    "id FROM r WHERE cozinha = 'x' AND minutos < 20",
    "id FROM r WHERE cozinha > 'x' AND minutos = 20",
    "prato FROM r WHERE cozinha = 'x' AND minutos < 20",
    "id FROM r WHERE cozinha = 'x' ORDER BY minutos",
    "id FROM r WHERE cozinha = 'x' ORDER BY prato",
    "id FROM r WHERE prato GLOB 'pu*'",
    "id FROM r WHERE prato GLOB '*im'",
    "id FROM r WHERE prato || '' = 'pudim'",
    "id FROM r WHERE prato = 'pudim' OR cozinha = 'x'",
):
    print(resto)
    print("   ", plano(resto))
```
:::

Só duas varrem: a que procura o fim da palavra e a que embrulha a coluna em uma expressão. As outras ensinam detalhes finos:
- Na segunda, o plano só mostra `cozinha>?`. A igualdade em `minutos` ficou fora da busca: ela será conferida linha a linha.
- Na terceira, aparece `COVERING INDEX`. Tudo o que a consulta pede está no índice, e a tabela não é visitada.
- Na quarta não há ordenação, porque o índice já entrega os minutos em ordem dentro da cozinha. Na quinta há, e ela aparece como `USE TEMP B-TREE`.
- `GLOB 'pu*'` vira uma faixa: de `pu` até antes de `pv`. O começo da palavra está ordenado; o fim, não.
- O `OR` usa dois índices e junta as respostas.

O texto exato muda entre versões do SQLite, e a documentação avisa que nenhum programa deve depender dele [@sqliteplanos]. Leia a ideia, e não a pontuação.
# rodar
## Três páginas para achar uma linha entre um milhão
O ganho da busca vem de um crescimento muito lento. Cada andar da árvore multiplica o alcance pelo número de filhos.

::: experimento Altura da árvore contra leitura completa
O programa calcula quantas páginas cada caminho lê para achar uma linha. A tabela guarda 100 linhas por página. As colunas de ramo variam quantas chaves cabem em um nó. Antes de rodar, estime a última linha.
```python rodar
def altura(n, folha, ramo):
    niveis, paginas = 1, -(-n // folha)
    while paginas > 1:
        paginas, niveis = -(-paginas // ramo), niveis + 1
    return niveis


print("     linhas  varrer  binaria  ramo 100  ramo 400")
for n in (10**3, 10**6, 10**9):
    varrer = -(-n // 100)
    binaria = altura(n, 1, 2)
    print(f"{n:11} {varrer:7} {binaria:8} {altura(n, 100, 100):9} {altura(n, 400, 400):9}")
```
:::

Com um bilhão de linhas, a varredura lê dez milhões de páginas, e a árvore de ramo 400 lê quatro. A árvore binária precisa de 31, uma chave por vez: é a razão de a árvore B existir. Some uma leitura para buscar a linha na tabela. Na prática, os andares de cima ficam na memória, e o disco só é visitado perto da folha.

Multiplicar a tabela por mil acrescenta um ou dois andares. É por isso que um índice bom envelhece bem, e uma varredura, não.

## Um por cento das linhas pode exigir 63% das páginas
Agora o outro lado. O índice dá a lista de endereços; falta buscar as linhas. Se elas estão espalhadas, quase cada uma está em uma página diferente.

::: teorema Páginas tocadas por linhas espalhadas
Se $k$ linhas são sorteadas de modo independente e uniforme entre as $m$ páginas de uma tabela, o número esperado de páginas diferentes que elas ocupam é

$$ E[X] = m \left( 1 - \left( 1 - \frac{1}{m} \right)^{k} \right) \approx m \left( 1 - e^{-k/m} \right) $$
:::

::: demonstracao
Para cada página $j$, seja $X_j = 1$ se ela contém alguma das $k$ linhas, e 0 se não. A chance de uma linha não cair em $j$ é $1 - 1/m$. Pela independência, a de nenhuma cair é $(1 - 1/m)^k$, e então $E[X_j] = 1 - (1 - 1/m)^k$. O total é $X = \sum_j X_j$, e a esperança de uma soma é a soma das esperanças, mesmo que os $X_j$ dependam uns dos outros. A aproximação usa $(1 - 1/m)^m \approx e^{-1}$ para $m$ grande. $\blacksquare$
:::

A fórmula é atribuída a Cárdenas e foi analisada por Yao em 1977 [@yao1977]. Ela supõe sorteio com reposição. Uma tabela real não repete linhas, e o valor exato é um pouco maior; a diferença é pequena quando cada página tem muitas linhas.

::: experimento Linhas juntas, linhas espalhadas e a fórmula
A tabela tem 100 mil linhas em mil páginas. O programa escolhe $k$ linhas vizinhas e $k$ sorteadas, com semente fixa, e conta as páginas. Preveja a linha de 1.000, que é 1% da tabela.
```python rodar
from random import Random

LINHAS, PAGINAS = 100_000, 1_000
sorteio = Random(7)


def paginas(linhas):
    return len({linha // 100 for linha in linhas})


def formula(k):
    return PAGINAS * (1 - (1 - 1 / PAGINAS) ** k)


print("linhas  juntas  espalhadas  formula")
for k in (10, 100, 500, 1_000, 5_000, 20_000):
    juntas = paginas(range(40_000, 40_000 + k))
    espalhadas = paginas(sorteio.sample(range(LINHAS), k))
    print(f"{k:6} {juntas:7} {espalhadas:11} {formula(k):8.0f}")
```
:::

As mesmas mil linhas custam 10 páginas quando são vizinhas e 630 quando estão espalhadas. O filtro é igual, o índice é igual, o resultado é igual. O que muda é a **correlação** entre a ordem do índice e a ordem física da tabela.

```svg alt="Gráfico da parte das páginas lidas conforme a porcentagem de linhas pedidas, de 0 a 3%. A curva das linhas espalhadas sobe depressa: 63% das páginas com 1% das linhas e 95% com 3%. A das linhas juntas fica quase no chão" legenda="Com 100 linhas por página, 1% de linhas espalhadas já toca 63% das páginas. A reta de baixo mostra as mesmas linhas quando são vizinhas."
<svg viewBox="0 0 400 262" font-family="system-ui"><rect width="400" height="262" fill="#0f1419"/><g stroke="#2b3644" stroke-width="1.5"><path d="M60 115H374M60 30H374"/></g><path d="M60 22V200H374" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M60 200L85.8 162.4L111.7 133.2L163.3 92.6L215 67.9L266.7 53L318.3 43.9L370 38.5" fill="none" stroke="#fb8b8b" stroke-width="4" stroke-linejoin="round"/><path d="M60 200L370 195" stroke="#34d399" stroke-width="4"/><path d="M163.3 92.6V200" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><circle cx="163.3" cy="92.6" r="6" fill="#facc15"/><g font-size="15" fill="#a9b7c6"><text x="52" y="36" text-anchor="end">100%</text><text x="52" y="120" text-anchor="end">50%</text><text x="52" y="205" text-anchor="end">0</text><g text-anchor="middle"><text x="163" y="221">1%</text><text x="267" y="221">2%</text><text x="366" y="221">3%</text><text x="215" y="248">linhas pedidas</text></g><text x="68" y="18">páginas lidas</text></g><text x="176" y="112" fill="#facc15" font-size="16" font-weight="700">63%</text><text x="250" y="84" fill="#fb8b8b" font-size="16" font-weight="700">espalhadas</text><text x="290" y="184" fill="#34d399" font-size="16" font-weight="700">juntas</text></svg>
```

Quando a tabela é gravada na ordem do índice, Selinger e colegas dizem que o índice é **agrupado** (*clustered*). O modelo de custo do System R já tinha fórmulas diferentes para os dois casos: páginas de dados, no agrupado, e até uma página por linha, no outro [@selinger1979, p. 25 e 27, tabela 2].

## O ponto de virada sai da fórmula, e não de uma regra de bolso
Circulam regras como "use índice se o filtro devolver menos de 10% das linhas". O modelo mostra por que elas não podem estar certas em geral.

Chame de $\rho$ o preço de uma página avulsa dividido pelo de uma página lida em sequência. Ignore o processador e a descida na árvore. O índice compensa enquanto $\rho \cdot m(1 - e^{-k/m}) < m$. Resolvendo para $k$:

$$ \frac{k}{m} < -\ln\left(1 - \frac{1}{\rho}\right) $$

O lado esquerdo é o número de linhas pedidas *por página da tabela*. Para virar porcentagem, divida pelas linhas que cabem em uma página:

| $\rho$ | linhas por página da tabela | virada com 100 linhas por página | virada com 10 linhas por página |
|---|---|---|---|
| 4 | 0,29 | 0,29% | 2,9% |
| 2 | 0,69 | 0,69% | 6,9% |
| 1,1 | 2,40 | 2,4% | 24% |

O PostgreSQL usa 4 como padrão para esse preço relativo. A documentação explica que o custo real de um acesso aleatório é bem maior em discos mecânicos, e que o valor é baixo porque supõe boa parte das páginas em memória. Recomenda reduzi-lo se os dados cabem na memória [@pgcustos]. A mesma consulta, portanto, tem respostas certas diferentes em máquinas diferentes.

Falta uma variável que quase ninguém considera: quantas consultas rodam ao mesmo tempo. Kester, Athanassoulis e Idreos mostram que, em sistemas analíticos em memória, a escolha depende também da concorrência, além do filtro e da máquina, e que os dois caminhos continuam úteis [@kester2017].

A tabela é um modelo, com as linhas espalhadas ao acaso. Na sua tabela, a correlação pode mudar a virada em dez ou cem vezes. É por isso que o banco guarda estatísticas, e que o plano é o juiz.

### Os bancos têm um caminho do meio
Entre o índice e a varredura há a leitura por **mapa de bits**. O banco percorre o índice, junta os endereços, ordena-os pela posição física e só então lê as páginas, cada uma uma vez. É o `Bitmap Heap Scan` do PostgreSQL [@pgexplain]. Ele não reduz o número de páginas da fórmula, mas troca saltos ao acaso por uma leitura que anda para a frente. O preço é perder a ordem do índice.

Outra linha de pesquisa tenta não ter de escolher. O Smooth Scan começa como leitura por índice e vai se transformando em varredura conforme encontra mais linhas do que o previsto, sem depender de estatística boa [@borovica2015]. A ideia responde a um problema real, o do plano fixado cedo demais por causa de uma estimativa errada, que a aula [aula:join] discute em detalhe.

## Gravar também custa páginas, e o lote muda a conta
Um índice sobre uma chave aleatória, como um identificador sorteado, recebe cada inserção em uma folha qualquer. Quantas páginas são gravadas por linha inserida? É o mesmo teorema, visto pelo outro lado.

::: experimento O lote dilui a gravação do índice
O índice tem 10 mil folhas e recebe 200 mil inserções. O programa conta quantas folhas diferentes são gravadas por inserção, conforme o tamanho do lote acumulado antes de gravar.
```python rodar
from random import Random

FOLHAS, INSERCOES = 10_000, 200_000


def gravacoes(lote):
    sorteio, total = Random(3), 0
    for _ in range(INSERCOES // lote):
        total += len({sorteio.randrange(FOLHAS) for _ in range(lote)})
    return total / INSERCOES


for lote in (1, 100, 10_000, 200_000):
    print(f"lote de {lote:7}: {gravacoes(lote):.2f} paginas gravadas por insercao")
```
:::

Até um lote de 100, nada se ganha: as linhas caem em folhas diferentes. O ganho aparece quando o lote tem tamanho comparável ao número de folhas. Com 200 mil de uma vez, cada folha recebe vinte linhas por gravação.

Essa observação sustenta a **árvore LSM** (*log-structured merge-tree*), de O'Neil e colegas. As inserções se acumulam em uma árvore em memória, e um processo contínuo as intercala, em ordem, com a árvore maior do disco. O artigo aponta dois ganhos: a leitura de várias páginas seguidas sai mais barata por página, e várias entradas chegam juntas a cada folha [@oneil1996, p. 13 da versão aberta]. O custo aparece na leitura, que agora precisa olhar em mais de um lugar. Os próprios autores recomendam a estrutura para cargas com mais inserções do que buscas [@oneil1996, p. 1 da versão aberta].

# linhas
## Por que quatro páginas são suficientes para um milhão de chaves
O experimento da altura supôs páginas cheias. A garantia da árvore B é mais forte: vale no pior caso.

::: teorema Altura máxima da árvore B
Em uma árvore B de ordem $d \ge 2$ com $n \ge 1$ chaves e folhas na profundidade $h$ (raiz na profundidade 0), vale $h \le \log_d \frac{n+1}{2}$.
:::

::: demonstracao
Conte o mínimo de chaves. A raiz tem ao menos uma e, se não é folha, dois filhos. Todo outro nó interno tem ao menos $d + 1 > d$ filhos. Logo, na profundidade $i \ge 1$ há ao menos $2 d^{\,i-1}$ nós, cada um com ao menos $d$ chaves. Somando,

$$ n \ge 1 + d \sum_{i=1}^{h} 2 d^{\,i-1} = 1 + 2d \, \frac{d^h - 1}{d - 1} \ge 1 + 2(d^h - 1) = 2 d^h - 1 $$

A última desigualdade usa $d/(d-1) \ge 1$. Isolando $h$, vem o resultado. $\blacksquare$
:::

A contagem segue a de Comer, que dá o mesmo exemplo: ordem 50 e um milhão de chaves pedem no máximo 4 acessos [@comer1979, p. 127]. Confira: $\log_{50}(500.000{,}5) \approx 3{,}35$, então $h = 3$, e o caminho da raiz à folha tem 4 nós.

Dá para fazer melhor? Não, se o método só compara chaves.

::: teorema Nenhuma busca por comparação lê muito menos
Considere um algoritmo que localiza uma chave entre $n$ chaves ordenadas, lê páginas com até $B$ chaves e só obtém informação comparando a chave procurada com as que leu. No pior caso, ele lê ao menos $\log_{B+1}(n+1)$ páginas.
:::

::: demonstracao
A chave procurada pode estar em qualquer um dos $n + 1$ intervalos entre chaves vizinhas, contando as pontas. Comparar com as $B$ chaves de uma página divide os intervalos ainda possíveis em no máximo $B + 1$ grupos. Um adversário responde sempre de modo a manter o maior grupo, que tem ao menos $1/(B+1)$ dos candidatos. Depois de $t$ páginas restam ao menos $(n+1)/(B+1)^t$ candidatos. O algoritmo só pode responder quando resta um, e isso exige $(B+1)^t \ge n + 1$. $\blacksquare$
:::

Os dois teoremas se encontram: a árvore B gasta, no máximo, um fator constante acima do mínimo. Isso explica por que, em cinquenta anos, ela foi muito ajustada e pouco substituída. Para escapar do limite é preciso sair das hipóteses: calcular a posição em vez de comparar, como fazem a tabela de espalhamento e o índice aprendido, ou aceitar respostas aproximadas.

### Encher, dividir, encher de novo
Quando uma folha cheia recebe mais uma chave, ela se divide em duas, e a chave do meio sobe para o pai. Se o pai também está cheio, a divisão continua para cima. A árvore só cresce em altura quando a raiz se divide [@comer1979, p. 126]. É por isso que todas as folhas ficam no mesmo nível.

::: experimento A ordem de chegada decide o espaço desperdiçado
O programa insere 20 mil chaves em folhas de 100 lugares, dividindo ao meio quando enchem. Uma vez, em ordem crescente; outra, embaralhadas. Qual das duas deixa folhas mais cheias?
```python rodar
from bisect import bisect_right, insort
from random import Random


def ocupacao(chaves, cabem):
    folhas, inicios, divisoes = [[]], [float("-inf")], 0
    for chave in chaves:
        f = bisect_right(inicios, chave) - 1
        insort(folhas[f], chave)
        if len(folhas[f]) > cabem:
            meio = len(folhas[f]) // 2
            nova = folhas[f][meio:]
            folhas[f] = folhas[f][:meio]
            folhas.insert(f + 1, nova)
            inicios.insert(f + 1, nova[0])
            divisoes += 1
    cheia = len(chaves) / (len(folhas) * cabem)
    return divisoes, round(100 * cheia)


crescente = list(range(20_000))
embaralhada = crescente[:]
Random(1).shuffle(embaralhada)
for nome, chaves in (("crescente", crescente), ("embaralhada", embaralhada)):
    divisoes, cheia = ocupacao(chaves, 100)
    print(f"{nome}: {divisoes} divisoes, folhas {cheia}% cheias")
```
:::

A ordem crescente é a pior para esta árvore ingênua: cada folha se divide e a metade da esquerda nunca mais recebe nada. Fica meio vazia para sempre. Os bancos costumam tratar esse caso à parte, dividindo de modo desigual quando a inserção é na ponta direita.

A lição não é "use chaves aleatórias". Com chaves crescentes, as inserções caem todas na última folha, que está em memória, e gravar é barato. Com chaves aleatórias, a ocupação é melhor e cada gravação visita uma folha distante. Espaço e escrita puxam para lados opostos, de novo.

## O índice composto só ajuda quando as linhas formam um trecho contínuo
A regra "da esquerda para a direita" costuma ser ensinada como mandamento. Ela é um teorema sobre ordem de dicionário.

::: teorema Trecho contínuo
Seja um índice em $(c_1, \dots, c_m)$. Se um filtro fixa $c_1 = v_1, \dots, c_j = v_j$ e, opcionalmente, limita $c_{j+1}$ a um intervalo, então as entradas que o satisfazem ocupam posições consecutivas no índice.
:::

::: demonstracao
Tome duas entradas $x$ e $z$ que satisfazem o filtro e uma entrada $y$ entre elas: $x \le y \le z$ na ordem de dicionário. Como $x$ e $z$ têm os mesmos $j$ primeiros valores, $y$ também tem: na primeira coluna em que diferisse, $y$ seria menor que $x$ ou maior que $z$. Com as $j$ primeiras iguais, a comparação passa a ser decidida pela coluna $j+1$, e então $x_{j+1} \le y_{j+1} \le z_{j+1}$. Um intervalo que contém os extremos contém o valor do meio. Logo $y$ satisfaz o filtro. $\blacksquare$
:::

A volta mostra o limite. Um intervalo em $c_1$ com igualdade em $c_2$ não forma trecho: entre `(brasil, 20)` e `(china, 20)` há `(brasil, 90)`, que não serve. O banco lê o trecho inteiro do intervalo e descarta o que não combina. A documentação do PostgreSQL diz o mesmo em forma de regra: igualdades nas primeiras colunas e desigualdades na primeira coluna sem igualdade limitam o trecho lido; as demais condições são conferidas dentro do índice, sem reduzir necessariamente o trecho [@pgcolunas].

```svg alt="Doze entradas de um índice por cozinha e minutos, em quatro cozinhas com 10, 20 e 90 minutos. À esquerda, o filtro cozinha igual a b e minutos até 20 marca duas entradas vizinhas. À direita, o filtro minutos igual a 20 marca quatro entradas separadas" legenda="O mesmo índice, dois filtros. À esquerda, as entradas pedidas formam um trecho, e a busca para no fim dele. À direita, elas se espalham, e a ordem não ajuda."
<svg viewBox="0 0 400 300" font-family="system-ui"><rect width="400" height="300" fill="#0f1419"/><text x="105" y="24" fill="#34d399" font-size="15" text-anchor="middle" font-weight="700">cozinha b, até 20</text><text x="295" y="24" fill="#fb8b8b" font-size="15" text-anchor="middle" font-weight="700">minutos = 20</text><g fill="#17202c" stroke="#3b4a5c" stroke-width="1.5"><rect x="45" y="36" width="120" height="250" rx="6"/><rect x="235" y="36" width="120" height="250" rx="6"/></g><g fill="#34d399" opacity=".38"><rect x="47" y="101" width="116" height="40" rx="4"/></g><g fill="#fb8b8b" opacity=".38"><rect x="237" y="59" width="116" height="20" rx="4"/><rect x="237" y="121" width="116" height="20" rx="4"/><rect x="237" y="183" width="116" height="20" rx="4"/><rect x="237" y="245" width="116" height="20" rx="4"/></g><g font-size="15" fill="#e6edf3" text-anchor="middle"><g><text x="105" y="54">a 10</text><text x="105" y="75">a 20</text><text x="105" y="95">a 90</text><text x="105" y="116">b 10</text><text x="105" y="137">b 20</text><text x="105" y="157">b 90</text><text x="105" y="178">c 10</text><text x="105" y="199">c 20</text><text x="105" y="219">c 90</text><text x="105" y="240">d 10</text><text x="105" y="261">d 20</text><text x="105" y="281">d 90</text></g><g><text x="295" y="54">a 10</text><text x="295" y="75">a 20</text><text x="295" y="95">a 90</text><text x="295" y="116">b 10</text><text x="295" y="137">b 20</text><text x="295" y="157">b 90</text><text x="295" y="178">c 10</text><text x="295" y="199">c 20</text><text x="295" y="219">c 90</text><text x="295" y="240">d 10</text><text x="295" y="261">d 20</text><text x="295" y="281">d 90</text></g></g></svg>
```

Daí sai um roteiro para a ordem das colunas: primeiro as comparadas por igualdade, depois a do intervalo ou da ordenação, e por fim as que só precisam estar presentes para evitar a visita à tabela. É um ponto de partida, e não uma lei. Se duas consultas disputam o mesmo índice, a frequência de cada uma pesa.

### Quando o banco pula a primeira coluna
O desafio da aula mostrou que o filtro só por minutos faz `SCAN`. O desenho sugere uma saída: se há poucas cozinhas, dá para fazer uma busca em cada uma. É o **salto de prefixo** (*skip scan*).

::: experimento A estatística destrava o salto
São 8 mil receitas em 4 cozinhas. O programa pede o plano antes e depois de `ANALYZE`, o comando que mede os dados. A consulta e o índice são os mesmos.
```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE r (id INTEGER, cozinha TEXT, minutos INTEGER)")


def linhas(quantas):
    for n in range(quantas):
        yield n, "abcd"[n % 4], n * 7 % 1000


banco.executemany("INSERT INTO r VALUES (?, ?, ?)", linhas(8000))
banco.execute("CREATE INDEX i ON r (cozinha, minutos)")
pergunta = "EXPLAIN QUERY PLAN SELECT id FROM r WHERE minutos = 20"
print(banco.execute(pergunta).fetchone()[3])
banco.execute("ANALYZE")
print(banco.execute(pergunta).fetchone()[3])
```
:::

`ANY(cozinha)` quer dizer uma busca por cozinha existente. Sem medir, o SQLite supõe dez repetições por valor da primeira coluna; o salto só passa a compensar perto de 18, e por isso ele nunca é usado em um banco não analisado [@sqliteotimizador]. O PostgreSQL recente tem a mesma otimização, e a documentação dá o mesmo critério: poucos valores distintos na coluna que falta [@pgcolunas].

Guarde o que aconteceu aqui: **ninguém mexeu na consulta nem no índice, e o plano mudou.** Um plano é uma decisão tomada com a informação disponível. Quando ele surpreende, pergunte primeiro o que o banco sabia.

## O que o banco supõe quando não sabe
Para comparar caminhos, o otimizador precisa estimar quantas linhas o filtro devolve. Com estatística, usa o número de valores distintos. Sem ela, usa constantes. As do System R ficaram famosas: 1/10 para uma igualdade e 1/3 para uma comparação aberta. Sobre a segunda, os autores escrevem que o número não tem significado especial, além de ser menos seletivo que o palpite da igualdade e menor que a metade [@selinger1979, p. 26].

Os bancos atuais guardam histogramas e listas de valores frequentes, e ainda erram, sobretudo com colunas que dependem uma da outra. A aula [aula:join] mostra como esses erros se multiplicam. Para escolher um índice, a consequência é direta: compare, no `EXPLAIN ANALYZE`, as linhas **estimadas** e as **reais** de cada nó. Se elas diferem por dez vezes ou mais, o problema talvez não seja a falta de índice.

## Ler só o índice, e por que nem sempre dá certo
Um índice que contém todas as colunas da consulta dispensa a visita à tabela. Pelo teorema das páginas, isso elimina a parte mais cara. A documentação do SQLite estima que a consulta fique até duas vezes mais rápida, por trocar duas buscas por uma [@sqliteotimizador]; com muitas linhas espalhadas, o modelo daqui sugere ganhos maiores.

No PostgreSQL há uma condição a mais. O índice não sabe se uma linha é visível para a sua transação. Essa informação mora na tabela, e um mapa auxiliar diz quais páginas têm só linhas visíveis a todos. Onde o mapa não garante, a tabela é visitada do mesmo jeito. Por isso, a leitura só pelo índice rende em tabelas que mudam pouco [@pgsoindice]. A aula seguinte, [aula:mvcc], explica de onde vem essa questão da visibilidade.

O mesmo texto recomenda cautela ao pôr colunas extras no índice: elas o engordam, e um índice maior tem mais páginas para ler e para manter.

## Nem todo índice é uma árvore
A árvore B serve a igualdade, faixa e ordem. Outras perguntas pedem outras estruturas. A tabela resume os tipos do PostgreSQL [@pgtipos].

| Tipo | Boa para | Não serve para |
|---|---|---|
| Árvore B | `=`, `<`, `BETWEEN`, ordenar, começo de texto | fim ou meio de texto |
| Espalhamento | só `=` | faixa e ordenação |
| GIN (invertido) | listas, palavras de um texto | ordenar |
| GiST e SP-GiST | formas, mapas, vizinho mais próximo | depende da classe escolhida |
| BRIN (faixas de blocos) | colunas que seguem a ordem física, como a data de chegada | colunas embaralhadas |

O último é o mais curioso, porque quase não ocupa espaço: guarda o menor e o maior valor de cada grupo de páginas. Ele não diz onde a linha está. Diz onde ela **não** está.

::: experimento O resumo por bloco depende da ordem física
São 100 mil valores em 100 blocos. Procuramos a faixa de 42.000 a 42.999 e contamos os blocos que não podem ser descartados.
```python rodar
from random import Random


def faixas(valores, por_bloco):
    blocos = [valores[i : i + por_bloco] for i in range(0, len(valores), por_bloco)]
    return [(min(b), max(b)) for b in blocos]


def ler(resumo, de, ate):
    return sum(1 for menor, maior in resumo if maior >= de and menor <= ate)


em_ordem = list(range(100_000))


def atrasar(valores):
    sorteio = Random(2)
    return [v + sorteio.randrange(500) for v in valores]


misturado = em_ordem[:]
Random(5).shuffle(misturado)
for nome, valores in (
    ("em ordem", em_ordem),
    ("quase em ordem", atrasar(em_ordem)),
    ("misturado", misturado),
):
    blocos = ler(faixas(valores, 1000), 42_000, 42_999)
    print(f"{nome:14}: ler {blocos} de 100 blocos")
```
:::

Cem pares de números fazem o trabalho de cem mil entradas quando os dados chegaram em ordem, e não fazem nada quando estão misturados. A mesma ideia reaparece nos arquivos analíticos, que guardam mínimos e máximos por bloco. É por ela que ordenar um arquivo antes de gravar pode valer mais do que criar um índice.

## Um índice que aprende a posição das chaves
Se as chaves são 1000, 1003, 1006 e assim por diante, ninguém precisa de árvore: a posição é $(chave - 1000)/3$. Kraska e colegas propuseram, em 2018, levar isso a dados reais: aprender uma função que prevê a posição e corrigir o erro com uma busca curta [@kraska2018, p. 1-2 da versão aberta]. Ferragina e Vinciguerra deram à ideia uma forma com garantia, usando pedaços de reta com erro máximo escolhido [@ferragina2019, p. 1 e 5 da versão aberta].

::: lema Quantas retas são necessárias, no máximo
Sejam $n$ chaves ordenadas e distintas e um erro permitido $\varepsilon \ge 1$ inteiro. Existem no máximo $\lceil n / (2\varepsilon + 1) \rceil$ retas, cada uma cobrindo um trecho seguido de chaves, que preveem toda posição com erro de no máximo $\varepsilon$.
:::

::: demonstracao
Divida as chaves em trechos de $2\varepsilon + 1$ seguidas; o último pode ser menor. Em cada trecho, use a reta horizontal na posição do meio. As posições do trecho distam dela no máximo $\varepsilon$. $\blacksquare$
:::

A reta horizontal é a pior solução possível, e já serve de teto. Com inclinação livre, o número costuma ser muito menor.

::: experimento Retas no lugar de folhas
O programa cobre 20 mil chaves com retas, de modo guloso: estica cada uma até o erro passar do limite. A conferência no fim refaz todas as previsões. Compare com as 200 folhas de uma árvore com 100 chaves por folha.
```python rodar
from random import Random


def segmentos(chaves, erro):
    partes, i = [], 0
    while i < len(chaves):
        x0, j = chaves[i], i + 1
        baixo, alto = 0.0, float("inf")
        while j < len(chaves):
            dx, dy = chaves[j] - x0, j - i
            b = max(baixo, (dy - erro) / dx)
            a = min(alto, (dy + erro) / dx)
            if b > a:
                break
            baixo, alto, j = b, a, j + 1
        meio = 0.0 if j == i + 1 else (baixo + alto) / 2
        partes.append((x0, i, meio))
        i = j
    return partes


def pior_erro(chaves, partes):
    pior, s = 0, 0
    for posicao, chave in enumerate(chaves):
        while s + 1 < len(partes) and partes[s + 1][0] <= chave:
            s += 1
        x0, inicio, inclina = partes[s]
        previsto = inicio + inclina * (chave - x0)
        pior = max(pior, abs(previsto - posicao))
    return pior


def medir(nome, chaves):
    for erro in (8, 64):
        partes = segmentos(chaves, erro)
        assert pior_erro(chaves, partes) <= erro + 1e-6
        print(f"{nome}, erro ate {erro}: {len(partes)} retas")


def quadrados(n):
    return [i * i for i in range(n)]


def sorteadas(n):
    return sorted(Random(4).sample(range(10**9), n))


medir("regular", range(1000, 61_000, 3))
medir("quadrados", quadrados(20_000))
medir("sorteadas", sorteadas(20_000))
```
:::

```svg alt="Gráfico com chaves na horizontal e posições na vertical. Os pontos sobem em degraus irregulares, uma reta passa entre eles, e uma faixa clara em volta da reta contém todos os pontos. Uma marca mostra a chave procurada e o pequeno trecho da faixa onde ela pode estar" legenda="A reta prevê a posição. A faixa é o erro garantido. A busca só precisa olhar o pedaço amarelo, e não a lista inteira."
<svg viewBox="0 0 400 260" font-family="system-ui"><rect width="400" height="260" fill="#0f1419"/><path d="M50 20V215H384" fill="none" stroke="#a9b7c6" stroke-width="2"/><path d="M60 182L374 34V72L60 220Z" fill="#6aaeff" opacity=".18"/><path d="M60 201L374 53" stroke="#6aaeff" stroke-width="3"/><g fill="#e6edf3"><circle cx="70" cy="204" r="4.5"/><circle cx="92" cy="192" r="4.5"/><circle cx="104" cy="180" r="4.5"/><circle cx="118" cy="168" r="4.5"/><circle cx="150" cy="156" r="4.5"/><circle cx="184" cy="144" r="4.5"/><circle cx="212" cy="132" r="4.5"/><circle cx="228" cy="120" r="4.5"/><circle cx="246" cy="108" r="4.5"/><circle cx="262" cy="96" r="4.5"/><circle cx="296" cy="84" r="4.5"/><circle cx="330" cy="72" r="4.5"/><circle cx="358" cy="60" r="4.5"/></g><path d="M246 215V131" stroke="#facc15" stroke-width="2" stroke-dasharray="5 5"/><path d="M246 94.3V132.3" stroke="#facc15" stroke-width="7" stroke-linecap="round"/><g font-size="15"><text x="246" y="234" fill="#facc15" text-anchor="middle">chave procurada</text><text x="60" y="28" fill="#a9b7c6">posição</text><text x="380" y="252" fill="#a9b7c6" text-anchor="end">chaves</text><text x="290" y="150" fill="#6aaeff" font-weight="700">reta e erro</text></g></svg>
```

As chaves regulares pedem uma reta só. As sorteadas, que parecem o pior caso, também se comprimem muito, porque um sorteio uniforme é regular quando visto de longe. O que atrapalha é a mudança brusca de densidade. Os limites dessa promessa ficam para a próxima parte.

## O índice que se forma enquanto as consultas chegam
Criar índice exige saber de antemão o que será perguntado e ter tempo livre para construí-lo. A **rachadura** (*database cracking*) dispensa as duas coisas: cada consulta reorganiza só o pedaço que tocou, e a coluna vai ficando ordenada onde há interesse [@schuhknecht2013, p. 97].

::: experimento Cada pergunta deixa a próxima mais barata
A coluna tem 100 mil valores embaralhados. Cada consulta pede uma faixa de 1% e separa os valores nas duas pontas da faixa. O programa conta quantos valores ela visitou. Quanto deve custar a milésima?
```python rodar
from random import Random


def rachar(coluna, cortes, valor):
    antes = max((c for c in cortes if c <= valor), default=None)
    depois = min((c for c in cortes if c > valor), default=None)
    if antes == valor:
        return 0
    i = cortes[antes] if antes is not None else 0
    j = cortes[depois] if depois is not None else len(coluna)
    pedaco = coluna[i:j]
    menores = [x for x in pedaco if x < valor]
    coluna[i:j] = menores + [x for x in pedaco if x >= valor]
    cortes[valor] = i + len(menores)
    return j - i


def consultar(coluna, cortes, de, ate):
    visitadas = rachar(coluna, cortes, de) + rachar(coluna, cortes, ate)
    return visitadas, coluna[cortes[de] : cortes[ate]]


def rodar(n, consultas):
    sorteio, cortes = Random(9), {}
    coluna = list(range(n))
    sorteio.shuffle(coluna)
    custos = []
    for _ in range(consultas):
        de = sorteio.randrange(n - n // 100)
        ate = de + n // 100
        visitadas, achadas = consultar(coluna, cortes, de, ate)
        assert sorted(achadas) == list(range(de, ate))
        custos.append(visitadas)
    return custos


custos = rodar(100_000, 1000)
for i in (1, 2, 10, 100, 1000):
    print(f"consulta {i:4}: {custos[i - 1]:6} valores visitados")
print("media das ultimas 100:", sum(custos[-100:]) // 100)
```
:::

A primeira consulta custa mais do que uma varredura; a milésima, quase nada. É um índice sem `CREATE INDEX`.

Um estudo independente repetiu os trabalhos principais dessa linha e confirmou os resultados, o que é raro o bastante para merecer registro. Também achou os limites. Consultas ao acaso, como as daqui, são o melhor caso; pedidos em sequência fazem o método reler grandes trechos. E ordenar tudo de uma vez, com um bom algoritmo, compensa antes de mil consultas [@schuhknecht2013, p. 107-108]. Na Universidade Federal do Paraná, Nerone estendeu a ideia a filtros com várias colunas, em que o número de índices possíveis cresce ainda mais, e relata tempo total melhor ou comparável ao das alternativas adaptativas testadas [@nerone2018].
# quebre
## Sete defeitos comuns, e o sinal de cada um
O exemplo da aula, uma função sobre a coluna, é um caso de uma família. O sinal quase sempre está no plano.

| Defeito | Sinal | Saída |
|---|---|---|
| Função ou conta sobre a coluna | varredura, com o filtro aplicado linha a linha | índice sobre a expressão, ou passar a conta para o outro lado |
| Tipos diferentes na comparação | varredura, às vezes só em um banco | comparar com o tipo da coluna |
| Texto procurado pelo meio | varredura | índice invertido ou busca textual |
| Ordem errada das colunas | o plano usa só o começo da condição | igualdades primeiro |
| Estatística velha | linhas estimadas muito longe das reais | medir de novo (`ANALYZE`) |
| Filtro pouco seletivo | o banco ignora o índice, com razão | aceitar a varredura ou cobrir a consulta |
| Índice repetido | nenhum: as leituras continuam bem | listar e retirar |

O último é o mais traiçoeiro, porque nada fica lento na leitura. A conta chega em cada gravação, no espaço e no tempo das cópias de segurança.

::: experimento Achar índices que sobram
Pelo teorema do trecho contínuo, um índice em `(cliente)` não faz nada que `(cliente, dia)` não faça, a menos que ele garanta uma regra. O programa pergunta ao próprio banco quais colunas cada índice tem.
```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")
banco.executescript("""
CREATE TABLE pedido (id INTEGER, cliente INTEGER, dia TEXT,
                     situacao TEXT);
CREATE INDEX i1 ON pedido (cliente);
CREATE INDEX i2 ON pedido (cliente, dia);
CREATE INDEX i3 ON pedido (dia);
CREATE UNIQUE INDEX i4 ON pedido (id);
CREATE INDEX i5 ON pedido (id, situacao);
""")


def indices(tabela):
    achados = {}
    for _, nome, unico, *_ in banco.execute(f"PRAGMA index_list({tabela})"):
        colunas = banco.execute(f"PRAGMA index_info({nome})")
        achados[nome] = ([c[2] for c in colunas], bool(unico))
    return achados


achados = indices("pedido")
for a, (curto, unico) in sorted(achados.items()):
    for b, (longo, _) in sorted(achados.items()):
        if a != b and longo[: len(curto)] == curto:
            nota = "mas garante unicidade" if unico else "sobra"
            print(f"{a} {curto} cabe em {b} {longo}: {nota}")
```
:::

A documentação do SQLite dá a mesma recomendação: um esquema não deveria ter dois índices em que um é prefixo do outro [@sqlitebusca]. Há uma exceção de tamanho: se o índice longo é muito mais largo, o curto ainda pode ser mais barato de percorrer por inteiro. Meça antes de retirar.

O problema é comum. No Azure SQL, em outubro de 2018, o serviço automático tinha cerca de 250 mil recomendações abertas para criar índices e 3,4 milhões para retirar [@das2019, p. 10]. Os autores relatam muitos bancos com índices duplicados, de colunas idênticas na mesma ordem [@das2019, p. 8].

### Retirar também quebra
"Ninguém usa, então apague" parece seguro e não é. O mesmo artigo lista três armadilhas. Um relatório mensal pode depender do índice e não aparecer na semana medida. Uma consulta pode citar o índice pelo nome, e então ela para de funcionar. E entre duplicados nem sempre é indiferente qual fica [@das2019, p. 8]. Antes de retirar, cubra um ciclo completo do negócio, inclusive o fechamento, e guarde o comando que recria o índice.

## O índice que ajuda a auditoria e atrasa a cancela
Criar e retirar índice têm mais uma dificuldade, que não aparece em plano nenhum: quem ganha com a leitura quase nunca é quem paga a gravação. A concessionária de pedágio, as pessoas e os números desta cena são fictícios.

Olga coordena a auditoria. Três vezes por dia, a equipe dela procura passagens cobradas errado, e cada busca varre a tabela por 40 minutos. Ela pediu três índices: por dia, por praça e por situação. Ramiro cuida das cancelas. No pico, passam 40 carros por segundo, e cada passagem precisa ser gravada antes de a cancela subir. Hoje isso leva 180 milissegundos no pior caso comum. A partir de 250, o carro freia, e a fila começa.

Benício administra o banco. Mediu em uma cópia, com carga de pico: com os três índices, 290 milissegundos. Ramiro disse não. Olga respondeu que o "não" custa duas horas por dia de três pessoas, e que os erros que ela acha são dinheiro devolvido a motoristas. Os dois estavam certos, e a reunião tinha virado um cabo de guerra sobre a palavra "índice".

Benício trocou a pergunta. Em vez de "pode ou não pode?", quis ver **as consultas**. Eram três, e duas delas sempre diziam a praça ou a situação.

```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")
banco.executescript("""
CREATE TABLE passagem (id INTEGER, praca INTEGER, dia TEXT,
                       situacao TEXT, valor INTEGER);
CREATE INDEX praca_dia ON passagem (praca, dia);
CREATE INDEX contestadas ON passagem (dia)
  WHERE situacao = 'contestada';
""")
for filtro in (
    "praca = 3 AND dia = '2026-12-01'",
    "situacao = 'contestada' AND dia = '2026-12-01'",
    "dia = '2026-12-01'",
):
    linhas = banco.execute("EXPLAIN QUERY PLAN SELECT id, valor FROM passagem WHERE " + filtro)
    busca = "SEARCH" in linhas.fetchone()[3]
    print("busca " if busca else "varre ", filtro)

for nome, por_carro in [("hoje", 2), ("três a mais", 5), ("um e um parcial", 3 + 0.004)]:
    print(f"{nome:<16}{40 * por_carro:4.0f} folhas por segundo")
```

A segunda parte é uma conta grosseira: uma folha por índice em cada passagem, com dois índices já existentes e 4 contestadas a cada mil. O índice parcial quase não pesa, porque quase nenhuma passagem entra nele. Com esse par, a medida na cópia foi de 215 milissegundos.

### O acordo tem data para acabar
| Caminho | Quem ganha | Quem paga |
|---|---|---|
| Os três índices | auditoria, nas três buscas | quem está na fila do pedágio |
| Nenhum | cancelas | três pessoas, duas horas por dia, e motoristas cobrados errado |
| O composto e o parcial | auditoria, em duas das três | cancelas, 35 milissegundos; e Olga, com a terceira busca igual |
| Uma cópia só para a auditoria | as duas áreas | o orçamento, e alguém para manter a cópia |

Ficou o terceiro caminho, com um papel de uma página. Ele diz para que serve cada índice, quem pediu, o limite de 250 milissegundos que faz Benício retirá-lo sem reunião, o comando que o recria e a data da revisão: 60 dias, para pegar dois fechamentos de mês. Sem o papel, em um ano ninguém saberia por que aquele índice existe, e ele viraria um dos que "sobram".

Olga perdeu a busca por dia em todas as praças, que continua em 40 minutos. Ela a passou para as cinco da manhã. Ramiro cedeu parte da folga que guardava para o feriado, e disse isso em voz alta. Benício ficou com uma promessa cara: olhar a medida toda semana. A saída da cópia não foi recusada. Volta à mesa se a revisão mostrar que as duas cargas seguem crescendo, assunto de [aula:oltp].

### Quem trabalha e quem se beneficia
Em 1994, Jonathan Grudin listou oito motivos de fracasso de programas feitos para grupos. O primeiro da lista é este descompasso: o programa pede trabalho a mais de gente que não vê ganho para si [@grudin1994, p. 97]. Ele falava de agendas e sistemas de reunião, e a passagem para índices é nossa. O que se transporta é a previsão: quem só paga vai resistir, e a resistência não é atraso nem má vontade.

Duas ressalvas. A conta de Ramiro também tem ganho escondido: cobrança errada que a auditoria acha cedo é briga a menos na cabine. E medir antes não garante o depois. No serviço do Azure que você viu na parte "Preveja", uma em cada nove mudanças automáticas foi desfeita por piorar o que devia melhorar [@das2019, p. 10]. É por isso que o acordo tem limite e data, e não só a assinatura das duas áreas.

::: exercicio O pedido chega na sua mesa
A equipe de marketing de uma loja virtual pede um índice na tabela de pedidos, para uma lista que roda uma vez por semana e leva 25 minutos. A equipe de pagamentos grava nessa tabela o dia todo. Escreva a resposta ao marketing em até seis frases. Você ainda não mediu nada.
:::
::: solucao
Uma versão: "Oi, Tomé. Antes de criar o índice, me manda a consulta e a hora em que a lista precisa estar pronta. Cada índice novo é gravado a cada pedido, então quem paga por ele é a finalização da compra. Para algo semanal, talvez rodar às 4h resolva, sem custo para ninguém. Se não resolver, meço em uma cópia o efeito sobre os pagamentos e levo o número a vocês dois. Respondo até quinta."

**Correção, de 0 a 5.** Pede a consulta em vez de discutir o índice (1). Diz quem paga pela gravação (1). Oferece uma saída mais barata, ligada à frequência do uso (1). Promete medir antes de decidir, sem adiantar o resultado (1). Põe a outra equipe na conversa e dá uma data (1).
:::

**Um degrau acima.** Uma principal cria a regra que faltava: índice em tabela quente entra com dono, limite e data, e o orçamento de 250 milissegundos é público, para que cada área saiba quanto da folga está gastando. Uma diretora nota que a auditoria só conseguiu ser ouvida quando pediu algo que ameaçava a cancela. Se achar cobrança errada importa, ela paga a cópia, em vez de deixar duas gerências dividirem 70 milissegundos.

## O caso em que o índice parcial some do plano
Muitas tabelas têm uma fatia pequena e quente: pedidos abertos, tarefas pendentes. Um **índice parcial** guarda só essa fatia e fica minúsculo.

::: experimento A consulta precisa provar que cabe no índice
O índice guarda só os pedidos abertos. Preveja o plano dos três filtros.
```python rodar
import sqlite3

banco = sqlite3.connect(":memory:")
banco.execute("CREATE TABLE pedido (id INTEGER, situacao TEXT, dia TEXT)")
banco.execute("CREATE INDEX abertos ON pedido (dia) WHERE situacao = 'aberto'")
for filtro in (
    "situacao = 'aberto' AND dia = '2026-12-26'",
    "dia = '2026-12-26'",
    "situacao = 'pago' AND dia = '2026-12-26'",
):
    plano = banco.execute("EXPLAIN QUERY PLAN SELECT id FROM pedido WHERE " + filtro)
    print(filtro, "->", plano.fetchone()[3])
```
:::

No segundo caso o índice não pode ser usado: faltariam os pedidos já pagos. O banco só o escolhe quando o filtro da consulta *implica* o do índice. Quem retira a condição `situacao = 'aberto'` por achá-la supérflua derruba o desempenho sem errar o resultado.

## Otimizar os três lados ao mesmo tempo não dá
Athanassoulis e colegas propuseram um modo de pensar os índices por três sobrecustos: de leitura, de atualização e de memória. A **conjectura RUM** diz que um método de acesso que limita dois deles impõe um piso ao terceiro [@athanassoulis2016, p. 463].

```svg alt="Triângulo com os vértices ler pouco, gravar pouco e ocupar pouco. Perto de ler pouco está a árvore B e a tabela de espalhamento. Perto de gravar pouco está a árvore LSM. Perto de ocupar pouco estão o resumo por bloco e a tabela sem índice" legenda="Cada estrutura escolhe um lugar no triângulo. Aproximar-se de um canto afasta de outro. As posições são ilustrativas, e ajustes movem cada ponto."
<svg viewBox="0 0 400 290" font-family="system-ui"><rect width="400" height="290" fill="#0f1419"/><path d="M200 44L58 236H342Z" fill="#17202c" stroke="#a9b7c6" stroke-width="2.5" stroke-linejoin="round"/><g font-size="16" font-weight="700" text-anchor="middle"><text x="200" y="30" fill="#6aaeff">ler pouco</text><text x="70" y="262" fill="#f472b6">gravar pouco</text><text x="326" y="262" fill="#34d399">ocupar pouco</text></g><g font-size="15" fill="#e6edf3"><circle cx="186" cy="110" r="6" fill="#6aaeff"/><text x="200" y="115">hash</text><circle cx="172" cy="142" r="6" fill="#6aaeff"/><text x="186" y="147">árvore B</text><circle cx="112" cy="196" r="6" fill="#f472b6"/><text x="126" y="201">LSM</text><circle cx="232" cy="184" r="6" fill="#34d399"/><text x="246" y="189">BRIN</text><circle cx="254" cy="218" r="6" fill="#34d399"/><text x="190" y="223" text-anchor="start">varrer</text></g></svg>
```

Os autores mostram o que acontece em cada extremo com um caso mínimo, uma lista de inteiros. Ler com custo ideal exige um vetor enorme e quase vazio. Gravar com custo ideal exige só acrescentar ao fim, e então ler piora sem parar. Ocupar o mínimo obriga a varrer [@athanassoulis2016, p. 463].

Repare na palavra *conjectura*. Os extremos foram argumentados com exemplos; a afirmação geral não foi demonstrada no artigo. Ela é útil como pergunta para fazer a quem vende uma estrutura nova: "e qual dos três piorou?".

## Índices aprendidos: o que os testes independentes acharam
O artigo de 2018 relatou, em trabalho que os próprios autores chamam de exploratório, até 70% mais velocidade que árvores B ajustadas para a memória cache, com uma ordem de grandeza menos memória [@kraska2018, p. 1 da versão aberta]. O que sobrou depois de testar?

**Em memória e só leitura, a vantagem se confirmou.** Marcus e colegas compararam três índices aprendidos com concorrentes bem ajustados em quatro conjuntos de dados reais: os aprendidos ofereceram as melhores combinações de velocidade e tamanho. Eles também corrigiram uma explicação. O artigo original atribuía o ganho a menos erros de previsão de desvio; os testes apontaram as falhas de cache como o fator que mais explica [@marcus2020, p. 1-2 e 13 da versão aberta]. Um dos autores, Kraska, assina também a proposta de 2018. Isso não invalida o teste, que é aberto, mas deve ser dito.

**Com gravações, surgiu uma segunda geração.** O ALEX deixa espaços vazios e adapta os nós; os autores relatam até 4,1 vezes a velocidade da árvore B+ em cargas mistas, sem perder em nenhuma das testadas [@ding2019, p. 1 da versão aberta].

**Em disco, o quadro se inverteu.** Lan, Bao, Culpepper e Borovica-Gajic levaram quatro índices aprendidos atualizáveis para o disco. Cada um ganhou em alguma carga, mas nenhum foi competitivo com a árvore B+ no conjunto delas, e a árvore teve latência mais estável [@lan2023, p. 139:2 e 139:20].

**Contra um adversário, há perda.** Bachfischer e colegas inseriram chaves escolhidas para estragar o ajuste e mediram queda de até 20% [@bachfischer2022, p. 1 da versão aberta]. A árvore B tem garantia de pior caso, que o teorema da altura demonstra; a reta aprendida depende dos dados.

::: limite O que estes números não dizem
"Mais rápido em memória, lista ordenada, chaves inteiras, só leitura" é um caso estreito. Bancos de operação têm texto, gravações, disco e transações. Quem lê "índice aprendido ganha da árvore B" deve perguntar em qual dessas condições. A dissertação de Silva, na PUC do Rio Grande do Sul, parte dessa lacuna: observa que a maioria indexa inteiros e propõe tratar chaves compostas [@silva2024].
:::

# agora
## Exercícios do básico ao de qualificação
::: exercicio Trecho ou não
O índice é `(cidade, bairro, preco)`. Diga, para cada filtro, qual parte limita o trecho lido: (a) `cidade = 'X' AND preco < 100`; (b) `cidade = 'X' AND bairro = 'Y' AND preco < 100`; (c) `bairro = 'Y'`; (d) `cidade > 'M' AND bairro = 'Y'`; (e) `cidade = 'X' ORDER BY bairro, preco`.
:::
::: solucao
(a) Só `cidade`. O preço é conferido entrada por entrada, porque `bairro` está no meio sem valor fixo. (b) As três. É a forma do teorema: duas igualdades e um intervalo. (c) Nenhuma, salvo se o banco saltar por cidade, o que compensa com poucas cidades. (d) Só `cidade > 'M'`. (e) `cidade`, e a ordenação sai de graça, porque dentro da cidade as entradas já estão em ordem de bairro e preço.
:::

::: exercicio Vale a pena?
Uma tabela tem 2 milhões de linhas, 50 por página. O filtro devolve 0,5% delas, espalhadas ao acaso. Uma página avulsa custa 4 vezes uma página em sequência. Índice ou varredura? E se o filtro devolver 1%?
:::
::: solucao
São $m = 40.000$ páginas. Com $k = 10.000$ linhas, $k/m = 0{,}25$, e o índice toca $40.000(1 - e^{-0{,}25}) \approx 8.848$ páginas, que custam 35.392 contra 40.000. Ganha por pouco. Com $k = 20.000$, são 15.739 páginas, custo de 62.955: varrer é melhor. A virada fica em 0,58%.
```python rodar
from math import exp, log


def paginas(linhas, por_pagina, fracao):
    m = linhas / por_pagina
    return m, m * (1 - exp(-linhas * fracao / m))


for fracao in (0.005, 0.01):
    m, lidas = paginas(2_000_000, 50, fracao)
    print(f"{fracao:.1%}: {lidas:.0f} paginas, custo {4 * lidas:.0f} contra {m:.0f}")
print(f"virada: {-log(1 - 1 / 4) / 50:.2%}")
```
Uma diferença de 13%, como a do primeiro caso, está dentro do erro do modelo. Nessa zona, qualquer dos planos serve, e o que se deve temer é uma estimativa ruim.
:::

::: exercicio A chave larga cobra em andares
Uma página de índice tem 8.192 bytes, e cada entrada ocupa a chave mais 8 bytes de endereço. Compare a altura para um bilhão de linhas com chave de 8 bytes (um inteiro) e de 64 bytes (um texto), com páginas cheias. Onde mais a chave larga pesa?
:::
::: solucao
Cabem $8192/16 = 512$ entradas no primeiro caso e $\lfloor 8192/72 \rfloor = 113$ no segundo. As alturas são $\lceil \log_{512} 10^9 \rceil = \lceil 3{,}32 \rceil = 4$ e $\lceil \log_{113} 10^9 \rceil = \lceil 4{,}38 \rceil = 5$. Um andar a mais incomoda pouco. O que pesa é o tamanho: as folhas ocupam 4,5 vezes mais, competem por memória e tornam cada leitura de faixa mais longa. Alguns bancos encurtam as chaves dos andares de cima, que só precisam separar vizinhos; Comer já descrevia essa técnica [@comer1979, p. 130].
:::

::: exercicio Escolher índices com espaço limitado
Há espaço para 4 unidades. No caso 1, um índice largo ocupa 3 e poupa 60; dois outros ocupam 2 e poupam 45 cada. No caso 2, um mini ocupa 1 e poupa 25, e um grande ocupa 4 e poupa 90. Mostre que nem "maior ganho primeiro" nem "maior ganho por espaço primeiro" acerta os dois.
:::
::: solucao
```python rodar
from itertools import combinations


def valor(escolha, indices):
    return sum(indices[i][1] for i in escolha)


def espaco(escolha, indices):
    return sum(indices[i][0] for i in escolha)


def guloso(indices, limite, nota):
    escolha = []
    for i in sorted(indices, key=nota, reverse=True):
        if espaco(escolha + [i], indices) <= limite:
            escolha.append(i)
    return escolha


def melhor(indices, limite):
    todas = [
        c
        for n in range(len(indices) + 1)
        for c in combinations(indices, n)
        if espaco(c, indices) <= limite
    ]
    return max(todas, key=lambda c: valor(c, indices))


casos = {
    "caso 1": {"largo": (3, 60), "a": (2, 45), "b": (2, 45)},
    "caso 2": {"mini": (1, 25), "grande": (4, 90)},
}
for nome, ind in casos.items():
    por_ganho = guloso(ind, 4, lambda i: ind[i][1])
    por_razao = guloso(ind, 4, lambda i: ind[i][1] / ind[i][0])
    otimo = melhor(ind, 4)
    print(
        nome,
        "ganho:",
        valor(por_ganho, ind),
        "| razao:",
        valor(por_razao, ind),
        "| melhor:",
        valor(otimo, ind),
    )
```
O primeiro critério perde o caso 1, e o segundo, o caso 2. E o problema real é mais difícil: aqui os ganhos se somam, enquanto o valor de um índice de verdade depende de quais outros existem [@kossmann2020, p. 2382].
:::

::: exercicio Nível de qualificação: escolher índices é NP-difícil
Considere o problema: dada uma tabela, um conjunto de consultas de filtro, um número $k$ e um custo $C$, existe um conjunto de até $k$ índices com o qual o custo total das consultas é no máximo $C$? Prove que ele é NP-difícil, mesmo com índices compostos permitidos.
:::
::: solucao
Redução a partir da cobertura de conjuntos: dado um universo $U$, conjuntos $S_1, \dots, S_r$ e um número $k$, existem $k$ conjuntos cuja união é $U$? Esse problema é NP-completo clássico. Suponha que todo $u$ pertence a algum $S_i$; senão a resposta é "não" de imediato.

**Construção.** Crie uma tabela com colunas $c_1, \dots, c_r$, todas sem valores repetidos. Para cada $u \in U$, crie uma consulta com igualdades em todas as colunas $c_i$ tais que $u \in S_i$, unidas por `AND`. Uma consulta custa 1 se existe um índice cuja primeira coluna aparece nela, pois o valor é único e a busca chega a uma linha. Senão, custa $N > 1$, a varredura. Pergunte se até $k$ índices levam o custo total a no máximo $C = |U|$.

**Ida.** Se $S_{i_1}, \dots, S_{i_k}$ cobrem $U$, crie índices em $c_{i_1}, \dots, c_{i_k}$. Toda consulta $u$ tem um conjunto que a cobre, logo um índice cuja coluna aparece nela, e custa 1. O total é $|U|$.

**Volta.** Se o total é no máximo $|U|$, toda consulta custa 1, e cada uma contém a primeira coluna de algum índice. Tome os conjuntos correspondentes às primeiras colunas: são no máximo $k$, e cada $u$ pertence a um deles. As colunas seguintes de um índice composto não ajudam, porque o teorema do trecho só limita a busca quando a primeira coluna está fixada.

A construção é polinomial. $\blacksquare$

O modelo ignora gravações e o salto de prefixo. Este último não atrapalha: com valores únicos, saltar por cada valor custa tanto quanto varrer. O resultado é conhecido desde os anos 1980, e a literatura recente o cita como motivo para usar heurísticas [@kossmann2020, p. 2385; @yadav2026, p. 1 da versão aberta].
:::

## Um roteiro de pesquisa que cabe em quatro semanas
**Pergunta.** Em uma carga real, com que frequência o plano escolhido pelo otimizador fica a mais de duas vezes do melhor plano entre índice e varredura?

**Método.**
1. Semana 1: restaure uma cópia anonimizada de um banco em uma máquina de teste. Selecione 50 consultas de filtro simples, das que mais consomem.
2. Semana 2: para cada uma, registre linhas estimadas, linhas reais e páginas lidas no plano escolhido.
3. Semana 3: force o plano alternativo e meça de novo, com memória fria e quente, cinco vezes cada, em ordem sorteada.
4. Semana 4: relacione a distância ao melhor com o erro de estimativa e com a correlação entre a coluna e a ordem física.

**Ameaças.** Uma cópia restaurada tem linhas mais bem arrumadas que a original, o que favorece o índice. A memória quente esconde o custo de página. Cinquenta consultas de um sistema não representam outros.

**O que mudaria a conclusão.** Se a distância não tiver relação com o erro de estimativa, o problema está nos preços do modelo, como o da página avulsa, e o remédio é calibrar, e não medir mais.

# lembrar
## O que está provado, o que foi medido e o que é escolha
- **Provado aqui:** a altura da árvore B cresce como um logaritmo, no pior caso; nenhuma busca por comparação lê muito menos; filtros formam trecho contínuo com igualdades à esquerda e um intervalo no fim; escolher índices é NP-difícil.
- **Provado sob hipótese:** a fórmula das páginas, com linhas ao acaso. Dados reais têm correlação.
- **Medido:** índices aprendidos ganham em memória e perdem no disco, nas condições testadas; ferramentas automáticas acertam muito e erram cerca de uma em nove mudanças.
- **Conjectura:** a troca entre ler, gravar e ocupar.
- **Escolha:** o preço da página avulsa que o seu banco usa.

::: debate Quem deve escolher os índices?
**Uma pessoa.** Ela sabe que o relatório anual existe, que a tabela vai dobrar e que a gravação da madrugada não pode atrasar. A carga medida não conta nada disso.

**Uma ferramenta que pergunta ao otimizador.** Desde 1997, a proposta do AutoAdmin é simular índices que não existem, pedir ao otimizador o custo de cada consulta e procurar a melhor combinação [@chaudhuri1997, p. 146 e 152]. No Brasil, Salles levou a ideia ao PostgreSQL em 2004, com um agente que cria e retira índices sozinho; a conclusão dele é que a abordagem compensa mais quanto mais tempo a carga fica estável [@salles2004, p. 105]. Kossmann e colegas compararam oito algoritmos e não acharam um vencedor: a melhor escolha depende da carga, do espaço e do tempo disponível [@kossmann2020, p. 2393].

**Um modelo de linguagem.** Pesquisadores da Microsoft testaram a ideia no SQL Server em 2026. Em cinco tentativas por consulta, a melhor sugestão do modelo superou a da ferramenta tradicional em pelo menos 20% de tempo em 31% dos casos. O problema é a variação entre tentativas: as piores foram muito inferiores, e os autores desaconselham adotar as sugestões sem validação [@wang2026, p. 1-2 da versão aberta].

**Onde concordam.** Toda proposta séria termina em medir depois. O serviço da Microsoft compara antes e depois e desfaz [@das2019, p. 10]. O da Meta promete não deixar piorar, e para isso testa em ambiente parecido com o de produção e continua vigiando [@yadav2026, p. 1 e 11 da versão aberta].

**Leitura da aula.** A ferramenta gera candidatos, a pessoa traz o contexto, e a medição decide. Quem tem só um dos três está adivinhando.
:::

## Problemas em aberto e como atacá-los
::: aberto Otimizar com o custo errado
Quase todas as ferramentas confiam no custo estimado, e ele erra. Pedrozo mostrou, na sua tese na PUC do Paraná, que o modelo de custo do PostgreSQL não distinguia bem discos mecânicos e de estado sólido em um ambiente misto, e propôs alterá-lo por dentro [@pedrozo2019, p. xviii]. Um dado da mesma tese merece destaque: no disco mecânico, com a carga completa, nenhuma das três ferramentas comparadas, inclusive a dele, trouxe vantagem [@pedrozo2019, p. 99].

**Como investigar.** Meça o preço relativo da página avulsa em três máquinas e veja quantos planos mudam ao usar o valor medido. **Ameaça:** a memória do sistema esconde o disco. **O que mudaria a conclusão:** se poucos planos mudarem, o erro que importa é o de contagem de linhas, e não o de preço.
:::

::: aberto Um índice aprendido que substitua a árvore no disco
Lan e colegas terminam com a pergunta aberta e quatro princípios de projeto: árvore mais baixa, operações de manutenção mais leves, varredura mais eficiente e melhor arrumação no disco [@lan2023, p. 139:1 e 139:20].

**Como investigar.** Use os dados e o código abertos do estudo e acrescente texto e chaves compostas. **Ameaça:** comparar com uma árvore B mal ajustada, erro que Marcus e colegas apontam em trabalhos anteriores [@marcus2020, p. 1 da versão aberta].
:::

::: aberto Validar sem atrapalhar a produção
Criar um índice para testá-lo ocupa espaço e trava recursos. Os autores do estudo com modelos de linguagem apontam a validação mais eficiente e menos invasiva como direção de pesquisa [@wang2026, p. 2 da versão aberta]. Ramificações rápidas do banco são um caminho.

**Como investigar.** Compare a decisão tomada em uma amostra de 10% dos dados com a da tabela inteira. O teorema das páginas ajuda a prever onde a amostra engana: a fração de páginas tocadas depende de linhas por página, e não do tamanho da tabela, mas a altura e a memória mudam. **Ameaça:** a amostra destrói a correlação física.
:::

::: aberto Demonstrar ou refutar a conjectura RUM
O enunciado depende de definir com precisão os três sobrecustos e o que conta como "limitar". **Como investigar.** Fixe um modelo de páginas, prove o piso para uma família de estruturas e procure um contraexemplo nas que usam cálculo em vez de espaço, que os próprios autores citam como modo de aliviar a troca [@athanassoulis2016, p. 462].
:::

## Como continuar estudando
Comece por Comer: são dezessete páginas de 1979 que explicam a árvore B melhor do que a maioria dos textos posteriores. Depois, leia a seção 4 de Selinger e colegas e reconheça nela o `EXPLAIN` que você usou hoje. Siga com o artigo do Azure, que mostra o que acontece quando a teoria encontra milhões de bancos. Termine com o estudo de Lan e colegas, um bom modelo de como testar uma promessa.

E volte ao livro de receitas. Você já sabe por que o índice leva direto ao pudim. Agora sabe também por que, para somar os minutos de todas as receitas, o melhor plano é ler o livro da primeira à última página.
